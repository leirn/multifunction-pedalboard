/*
  Pédalier multifonction — ESP32-S3-DevKitC-1 N16R8
  https://github.com/leirn/multifunction-pedalboard

  Au démarrage, l'écran demande le mode :
    SW1 = USB MIDI + Bluetooth (Gig Performer, DAW…)
    SW2 = Katana (prise FOOT CONTROL)
    SW3 = Calibration des pédales d'expression
  Dans tous les modes, SW10 maintenu 3 s ramène au menu.

  Réglages Arduino IDE et câblage : voir README.md et docs/.
*/

#include "config.h"
#include "banks.h"
#include "buttons.h"
#include "display.h"
#include "leds.h"
#include "midi_out.h"
#include "expression.h"
#include "katana_fc.h"

enum class Mode : uint8_t { Menu, Pc, Katana, Calibration };

Mode mode = Mode::Menu;
bool dirty = true;
uint32_t lastCalDraw = 0;
uint32_t lastActivity = 0;
bool dimmed = false;
Buttons buttons;
BtnEvent events[NUM_SWITCHES];

const Display::MenuItem MENU[] = {
  {"SW1", "USB MIDI + BT", COL_BLUE},
  {"SW2", "KATANA", COL_ORANGE},
  {"SW3", "CALIBRATION", COL_VIOLET},
};
constexpr uint8_t MENU_SIZE = sizeof(MENU) / sizeof(MENU[0]);

// SW10 (SW_FN) agit au relâchement (appui court), car son appui long a d'autres usages.
bool shortPress(uint8_t i) {
  if (i == SW_FN) return events[i] == BtnEvent::Release && !buttons.wasLong(i);
  return events[i] == BtnEvent::Press;
}

// ======================= Mode USB MIDI + Bluetooth =======================
uint8_t bankIdx = 0;
bool active[NB_BANKS][NUM_SWITCHES] = {};
const char* lastLabel = nullptr;   // dernière action, affichée en gros

void pcPress(uint8_t i) {
  const Bank& b = BANKS[bankIdx];
  const Pad& p = b.pads[i];
  bool* st = active[bankIdx];
  lastLabel = p.label;
  switch (p.kind) {
    case PC:
      for (uint8_t j = 0; j < NUM_SWITCHES; j++) if (b.pads[j].kind == PC) st[j] = false;
      st[i] = true;
      MidiOut::pc(b.channel, p.num);
      break;
    case CC_TOGGLE:
      st[i] = !st[i];
      MidiOut::cc(b.channel, p.num, st[i] ? 127 : 0);
      break;
    case CC_MOMENT:
      st[i] = true;
      MidiOut::cc(b.channel, p.num, 127);
      break;
    case CC_RADIO:
      for (uint8_t j = 0; j < NUM_SWITCHES; j++)
        if (j != i && st[j] && b.pads[j].kind == CC_RADIO && b.pads[j].group == p.group) {
          st[j] = false;
          MidiOut::cc(b.channel, b.pads[j].num, 0);
        }
      st[i] = true;
      MidiOut::cc(b.channel, p.num, 127);
      break;
  }
}

void pcRelease(uint8_t i) {
  const Bank& b = BANKS[bankIdx];
  if (b.pads[i].kind == CC_MOMENT && active[bankIdx][i]) {
    active[bankIdx][i] = false;
    MidiOut::cc(b.channel, b.pads[i].num, 0);
  }
}

void handlePc() {
  for (uint8_t i = 0; i < NUM_SWITCHES; i++) {
    if (i == SW_FN) {
      if (events[i] == BtnEvent::LongPress) { bankIdx = (bankIdx + 1) % NB_BANKS; lastLabel = nullptr; dirty = true; }
      if (shortPress(i)) { pcPress(i); pcRelease(i); }
    } else {
      if (events[i] == BtnEvent::Press) pcPress(i);
      if (events[i] == BtnEvent::Release) pcRelease(i);
    }
  }
  for (uint8_t e = 0; e < NUM_EXP; e++) {
    uint8_t v;
    if (Expression::consume(e, v)) MidiOut::cc(EXP_CHANNEL, EXP_CC[e], v);
  }
  if (MidiOut::consumeChanged()) dirty = true;
}

void renderPc() {
  const Bank& b = BANKS[bankIdx];
  bool states[NUM_SWITCHES];
  for (uint8_t i = 0; i < NUM_SWITCHES; i++) {
    states[i] = active[bankIdx][i];
    Leds::set(i, kindColor(b.pads[i].kind), states[i]);
  }
  char title[24];
  snprintf(title, sizeof(title), "%s %u/%u", b.name, bankIdx + 1, NB_BANKS);
  Display::drawStatus(title, MidiOut::usbConnected(), MidiOut::bleConnected(),
                      lastLabel ? lastLabel : "---", states, MidiOut::lastMessage());
}

// ======================= Mode Katana (prise FOOT CONTROL) =======================
// SW1 = bascule BANK A/B, SW2 = bascule CH1/CH2 (servent aussi à se resynchroniser)
// SW6..SW9 = sélection directe A1, A2, B1, B2 ; SW10 = touche de fonction uniquement
void handleKatana() {
  const uint8_t direct[4][2] = {{0, 0}, {0, 1}, {1, 0}, {1, 1}};
  for (uint8_t i = 0; i < NUM_SWITCHES; i++) {
    if (!shortPress(i)) continue;
    if (i == 0) KatanaFC::toggleBank();
    else if (i == 1) KatanaFC::toggleChannel();
    else if (i >= 5 && i <= 8) KatanaFC::select(direct[i - 5][0], direct[i - 5][1]);
    else continue;
    dirty = true;
  }
}

void renderKatana() {
  static const char* names[4] = {"A1", "A2", "B1", "B2"};
  uint8_t sel = KatanaFC::bank() * 2 + KatanaFC::channel();
  bool states[NUM_SWITCHES] = {};
  for (uint8_t i = 0; i < NUM_SWITCHES; i++) {
    states[i] = (i >= 5 && i <= 8 && i - 5 == sel);
    if (i < 2)                Leds::set(i, COL_BLUE, false);    // bascules BANK / CH
    else if (i >= 5 && i <= 8) Leds::set(i, COL_ORANGE, states[i]);
    else                      Leds::setLevel(i, 0, 0);          // SW3-5 et SW10 inutilisés
  }
  Display::drawStatus("KATANA", false, false, names[sel], states, "1:BANK 2:CH 6-9:direct");
}

// ======================= Mode calibration =======================
void handleCalibration() {
  if (events[0] == BtnEvent::Press) { Expression::calSave(); mode = Mode::Menu; dirty = true; }
  else if (shortPress(SW_FN))         { Expression::calCancel(); mode = Mode::Menu; dirty = true; }
  else if (millis() - lastCalDraw > 66) dirty = true;   // ~15 images/s
}

void renderCalibration() {
  lastCalDraw = millis();
  Leds::clear();
  Leds::set(0, COL_GREEN, true);
  Leds::set(SW_FN, COL_RED, true);
  Display::drawCalibration();
}

// ======================= Menu =======================
void enterMode(Mode m) {
  mode = m;
  dirty = true;
  if (m == Mode::Pc) MidiOut::begin();
  if (m == Mode::Calibration) Expression::calStart();
}

void handleMenu() {
  if (events[0] == BtnEvent::Press) enterMode(Mode::Pc);
  else if (events[1] == BtnEvent::Press) enterMode(Mode::Katana);
  else if (events[2] == BtnEvent::Press) enterMode(Mode::Calibration);
}

void renderMenu() {
  Leds::clear();
  for (uint8_t i = 0; i < MENU_SIZE; i++) Leds::set(i, MENU[i].color, true);
  Display::drawMenu(MENU, MENU_SIZE);
}

// ======================= Setup / loop =======================
void setup() {
  buttons.begin();
  Leds::begin();
  Display::begin();
  Expression::begin();
  KatanaFC::begin();
}

void loop() {
  buttons.update(events);
  Expression::update();

  // Veille de l'écran OLED après quelques minutes sans appui (évite le marquage)
  bool activity = false;
  for (uint8_t i = 0; i < NUM_SWITCHES; i++) if (events[i] != BtnEvent::None) activity = true;
  if (activity) {
    lastActivity = millis();
    if (dimmed) { dimmed = false; Display::setDim(false); }
  } else if (!dimmed && mode != Mode::Calibration && millis() - lastActivity > OLED_DIM_AFTER_MS) {
    dimmed = true;
    Display::setDim(true);
  }
  KatanaFC::update();

  // SW_FN maintenu 3 s : retour au menu. Redémarrage complet, l'USB ne pouvant pas changer de rôle à chaud.
  if (mode != Mode::Menu && buttons.heldMs(SW_FN) >= MENU_HOLD_MS) ESP.restart();

  switch (mode) {
    case Mode::Menu:        handleMenu(); break;
    case Mode::Pc:          handlePc(); break;
    case Mode::Katana:      handleKatana(); break;
    case Mode::Calibration: handleCalibration(); break;
  }

  if (dirty) {
    dirty = false;
    switch (mode) {
      case Mode::Menu:        renderMenu(); break;
      case Mode::Pc:          renderPc(); break;
      case Mode::Katana:      renderKatana(); break;
      case Mode::Calibration: renderCalibration(); break;
    }
    Leds::show();
  }
  delay(1);
}

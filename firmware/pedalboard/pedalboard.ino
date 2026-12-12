/*
  Pédalier multifonction — ESP32-S3-DevKitC-1 N16R8
  https://github.com/leirn/multifunction-pedalboard

  Façade : écran en haut à gauche, FN1 et FN2 dessous, bloc d'action 4 x 2 à droite.

  Au démarrage, l'écran demande le mode :
    FN1 = défiler, FN2 = valider (ou raccourcis : SW1 / SW2 / SW3)
    - USB MIDI + Bluetooth (Gig Performer, DAW…)
    - Katana (prise FOOT CONTROL)
    - Calibration des pédales d'expression
  En mode MIDI : FN1 = page A / page B, FN2 = banque suivante (maintenu 0,6 s : précédente).
  Dans tous les modes, FN2 maintenu 3 s ramène au menu.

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
uint8_t menuSel = 0;

// FN2 agit au relâchement (appui court), car son maintien ramène au menu.
// Tous les autres switches agissent à l'appui.
bool shortPress(uint8_t i) {
  if (i == SW_FN2) return events[i] == BtnEvent::Release && !buttons.wasLong(i);
  return events[i] == BtnEvent::Press;
}

// Témoins sous l'écran
void setStatusLeds() {
  switch (mode) {
    case Mode::Pc:
      Leds::set(LED_USB, MidiOut::usbConnected() ? COL_GREEN : COL_RED, true);
      if (MidiOut::bleConnected()) Leds::set(LED_BT, COL_BLUE, true);
      else                         Leds::setLevel(LED_BT, 0, 0);
      break;
    case Mode::Katana:   // orange faible = liaison jack, flash vif à chaque impulsion
      Leds::set(LED_USB, COL_ORANGE, KatanaFC::pulsing());
      Leds::setLevel(LED_BT, 0, 0);
      break;
    default:
      Leds::setLevel(LED_USB, 0, 0);
      Leds::setLevel(LED_BT, 0, 0);
      break;
  }
}

void setFnLeds() {
  Leds::set(SW_FN1, COL_WHITE, false);
  Leds::set(SW_FN2, COL_WHITE, false);
}

// ======================= Mode USB MIDI + Bluetooth =======================
// Deux pages : A = banques normales (BANKS), B = banques de la page B (BANKS_B, ex. looper).
// FN1 bascule A ↔ B ; FN2 court = banque suivante, FN2 long (0,6 s) = banque précédente, dans la page en cours.
uint8_t page = 0;
uint8_t bankIdx[2] = {0, 0};
bool activeA[NB_BANKS][NUM_ACTION] = {};
bool activeB[NB_BANKS_B][NUM_ACTION] = {};
const char* lastLabel = nullptr;   // dernière action, affichée en gros

const Bank& curBank() { return page ? BANKS_B[bankIdx[1]] : BANKS[bankIdx[0]]; }
bool* curState() { return page ? activeB[bankIdx[1]] : activeA[bankIdx[0]]; }
uint8_t pageSize() { return page ? NB_BANKS_B : NB_BANKS; }

void pcPress(uint8_t i) {
  const Bank& b = curBank();
  const Pad& p = b.pads[i];
  bool* st = curState();
  lastLabel = p.label;
  switch (p.kind) {
    case PC:
      for (uint8_t j = 0; j < NUM_ACTION; j++) if (b.pads[j].kind == PC) st[j] = false;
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
      for (uint8_t j = 0; j < NUM_ACTION; j++)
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
  const Bank& b = curBank();
  bool* st = curState();
  if (b.pads[i].kind == CC_MOMENT && st[i]) {
    st[i] = false;
    MidiOut::cc(b.channel, b.pads[i].num, 0);
  }
}

// Avant de quitter une banque ou une page : relâcher les CC momentanés encore enfoncés
void releaseMomentary() {
  for (uint8_t i = 0; i < NUM_ACTION; i++) pcRelease(i);
}

void changeBank(int delta) {
  releaseMomentary();
  uint8_t n = pageSize();
  bankIdx[page] = (bankIdx[page] + n + delta) % n;
  lastLabel = nullptr;
  dirty = true;
}

void togglePage() {
  releaseMomentary();
  page ^= 1;
  lastLabel = nullptr;
  dirty = true;
}

void handlePc() {
  for (uint8_t i = 0; i < NUM_ACTION; i++) {
    if (events[i] == BtnEvent::Press) pcPress(i);
    if (events[i] == BtnEvent::Release) pcRelease(i);
  }
  if (shortPress(SW_FN1)) togglePage();
  if (shortPress(SW_FN2)) changeBank(+1);
  if (events[SW_FN2] == BtnEvent::LongPress) changeBank(-1);
  for (uint8_t e = 0; e < NUM_EXP; e++) {
    uint8_t v;
    if (Expression::consume(e, v)) MidiOut::cc(EXP_CHANNEL, EXP_CC[e], v);
  }
  if (MidiOut::consumeChanged()) dirty = true;
}

void renderPc() {
  const Bank& b = curBank();
  bool* st = curState();
  bool states[NUM_ACTION];
  for (uint8_t i = 0; i < NUM_ACTION; i++) {
    states[i] = st[i];
    Leds::set(i, kindColor(b.pads[i].kind), states[i]);
  }
  // FN1 : blanc atténué en page A, orange vif en page B
  if (page) Leds::set(SW_FN1, COL_ORANGE, true);
  else      Leds::set(SW_FN1, COL_WHITE, false);
  Leds::set(SW_FN2, COL_WHITE, false);
  char title[24];
  if (page) snprintf(title, sizeof(title), "B:%s %u/%u", b.name, bankIdx[1] + 1, NB_BANKS_B);
  else      snprintf(title, sizeof(title), "%s %u/%u", b.name, bankIdx[0] + 1, NB_BANKS);
  Display::drawStatus(title, MidiOut::usbConnected(), MidiOut::bleConnected(),
                      lastLabel ? lastLabel : "---", states, MidiOut::lastMessage());
}

// ======================= Mode Katana (prise FOOT CONTROL) =======================
// SW1 = bascule BANK A/B, SW2 = bascule CH1/CH2 (servent aussi à se resynchroniser)
// SW5..SW8 = sélection directe A1, A2, B1, B2
void handleKatana() {
  const uint8_t direct[4][2] = {{0, 0}, {0, 1}, {1, 0}, {1, 1}};
  for (uint8_t i = 0; i < NUM_ACTION; i++) {
    if (events[i] != BtnEvent::Press) continue;
    if (i == 0) KatanaFC::toggleBank();
    else if (i == 1) KatanaFC::toggleChannel();
    else if (i >= 4) KatanaFC::select(direct[i - 4][0], direct[i - 4][1]);
    else continue;
    dirty = true;
  }
}

void renderKatana() {
  static const char* names[4] = {"A1", "A2", "B1", "B2"};
  uint8_t sel = KatanaFC::bank() * 2 + KatanaFC::channel();
  bool states[NUM_ACTION] = {};
  for (uint8_t i = 0; i < NUM_ACTION; i++) {
    states[i] = (i >= 4 && i - 4 == sel);
    if (i < 2)       Leds::set(i, COL_BLUE, false);    // bascules BANK / CH
    else if (i < 4)  Leds::setLevel(i, 0, 0);          // SW3 et SW4 inutilisés
    else             Leds::set(i, COL_ORANGE, states[i]);
  }
  Leds::setLevel(SW_FN1, 0, 0);
  Leds::set(SW_FN2, COL_WHITE, false);
  Display::drawStatus("KATANA", false, false, names[sel], states, "1:BANK 2:CH 5-8:direct");
}

// ======================= Mode calibration =======================
void handleCalibration() {
  if (shortPress(SW_FN2))      { Expression::calSave(); mode = Mode::Menu; dirty = true; }
  else if (shortPress(SW_FN1)) { Expression::calCancel(); mode = Mode::Menu; dirty = true; }
  else if (millis() - lastCalDraw > 66) dirty = true;   // ~15 images/s
}

void renderCalibration() {
  lastCalDraw = millis();
  Leds::clear();
  Leds::set(SW_FN1, COL_RED, true);
  Leds::set(SW_FN2, COL_GREEN, true);
  Display::drawCalibration();
}

// ======================= Menu =======================
void enterMode(uint8_t item) {
  dirty = true;
  switch (item) {
    case 0: mode = Mode::Pc; MidiOut::begin(); break;
    case 1: mode = Mode::Katana; break;
    case 2: mode = Mode::Calibration; Expression::calStart(); break;
  }
}

void handleMenu() {
  for (uint8_t i = 0; i < MENU_SIZE; i++)            // raccourcis SW1..SW3
    if (events[i] == BtnEvent::Press) { enterMode(i); return; }
  if (events[SW_FN1] == BtnEvent::Press) { menuSel = (menuSel + 1) % MENU_SIZE; dirty = true; }
  if (shortPress(SW_FN2)) enterMode(menuSel);
}

void renderMenu() {
  Leds::clear();
  for (uint8_t i = 0; i < MENU_SIZE; i++) Leds::set(i, MENU[i].color, i == menuSel);
  setFnLeds();
  Display::drawMenu(MENU, MENU_SIZE, menuSel);
}

// ======================= Setup / loop =======================
void setup() {
  buttons.begin();
  Leds::begin();
  Display::begin();
  Display::drawSplash();
  Expression::begin();
  KatanaFC::begin();
  delay(SPLASH_MS);
}

void loop() {
  buttons.update(events);
  Expression::update();
  KatanaFC::update();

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

  // FN2 maintenu 3 s : retour au menu. Redémarrage complet, l'USB ne pouvant pas changer de rôle à chaud.
  if (mode != Mode::Menu && buttons.heldMs(SW_FN2) >= MENU_HOLD_MS) ESP.restart();

  switch (mode) {
    case Mode::Menu:        handleMenu(); break;
    case Mode::Pc:          handlePc(); break;
    case Mode::Katana:      handleKatana(); break;
    case Mode::Calibration: handleCalibration(); break;
  }

  // Flash du témoin à chaque impulsion envoyée au Katana
  static bool lastPulse = false;
  if (mode == Mode::Katana && KatanaFC::pulsing() != lastPulse) {
    lastPulse = KatanaFC::pulsing();
    setStatusLeds();
    Leds::show();
  }

  if (dirty) {
    dirty = false;
    switch (mode) {
      case Mode::Menu:        renderMenu(); break;
      case Mode::Pc:          renderPc(); break;
      case Mode::Katana:      renderKatana(); break;
      case Mode::Calibration: renderCalibration(); break;
    }
    setStatusLeds();
    Leds::show();
  }
  delay(1);
}

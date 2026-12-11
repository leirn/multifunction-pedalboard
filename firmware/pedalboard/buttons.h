// Lecture anti-rebond des 8 footswitches, avec détection d'appui long.
#pragma once
#include "config.h"

enum class BtnEvent : uint8_t { None, Press, Release, LongPress };

class Buttons {
public:
  void begin() {
    for (uint8_t i = 0; i < NUM_SWITCHES; i++) {
      pinMode(SW_PINS[i], INPUT_PULLUP);
      // Un switch tenu à la mise sous tension ne déclenche rien.
      s_[i].raw = s_[i].stable = digitalRead(SW_PINS[i]);
      s_[i].longFired = true;
    }
  }

  // À appeler à chaque tour de boucle ; remplit un événement par switch.
  void update(BtnEvent ev[NUM_SWITCHES]) {
    uint32_t now = millis();
    for (uint8_t i = 0; i < NUM_SWITCHES; i++) {
      State& s = s_[i];
      ev[i] = BtnEvent::None;
      bool r = digitalRead(SW_PINS[i]);            // LOW = appuyé
      if (r != s.raw) { s.raw = r; s.changedAt = now; }
      if (now - s.changedAt >= DEBOUNCE_MS && r != s.stable) {
        s.stable = r;
        if (!r) { s.pressedAt = now; s.longFired = false; ev[i] = BtnEvent::Press; }
        else    { ev[i] = BtnEvent::Release; }
      } else if (!s.stable && !s.longFired && now - s.pressedAt >= LONG_PRESS_MS) {
        s.longFired = true;
        ev[i] = BtnEvent::LongPress;
      }
    }
  }

  bool isDown(uint8_t i) const { return !s_[i].stable; }
  bool wasLong(uint8_t i) const { return s_[i].longFired; }
  uint32_t heldMs(uint8_t i) const { return isDown(i) ? millis() - s_[i].pressedAt : 0; }

private:
  struct State { bool stable = true, raw = true, longFired = true; uint32_t changedAt = 0, pressedAt = 0; };
  State s_[NUM_SWITCHES];
};

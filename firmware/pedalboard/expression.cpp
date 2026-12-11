#include "expression.h"
#include <Preferences.h>

namespace {
  constexpr uint16_t SAMPLE_MS = 5;
  constexpr int RAW_HYSTERESIS = 16;

  struct Pedal {
    float filt = 0;
    uint16_t min = 0, max = 0;          // calibration enregistrée
    uint16_t calMin = 4095, calMax = 0; // calibration en cours
    int lastSent = -1;
    int rawAtLastSent = 0;
  };
  Pedal pedals[NUM_EXP];
  uint32_t lastSample = 0;
  bool calibrating = false;
  Preferences prefs;

  void key(char prefix, uint8_t i, char* buf) { buf[0] = prefix; buf[1] = '0' + i; buf[2] = 0; }
}

namespace Expression {
  void begin() {
    analogReadResolution(12);
    prefs.begin("exp", true);
    char k[3];
    for (uint8_t i = 0; i < NUM_EXP; i++) {
      key('n', i, k); pedals[i].min = prefs.getUShort(k, 0);
      key('x', i, k); pedals[i].max = prefs.getUShort(k, 0);
      pedals[i].filt = analogRead(EXP_PINS[i]);
    }
    prefs.end();
  }

  void update() {
    uint32_t now = millis();
    if (now - lastSample < SAMPLE_MS) return;
    lastSample = now;
    for (uint8_t i = 0; i < NUM_EXP; i++) {
      Pedal& p = pedals[i];
      p.filt += (analogRead(EXP_PINS[i]) - p.filt) * 0.125f;   // lissage exponentiel
      if (calibrating) {
        uint16_t r = (uint16_t)p.filt;
        if (r < p.calMin) p.calMin = r;
        if (r > p.calMax) p.calMax = r;
      }
    }
  }

  uint16_t raw(uint8_t i) { return (uint16_t)pedals[i].filt; }
  bool calibrated(uint8_t i) { return pedals[i].max > pedals[i].min + EXP_MIN_RANGE; }

  bool consume(uint8_t i, uint8_t& value) {
    Pedal& p = pedals[i];
    if (!calibrated(i)) return false;
    int r = (int)p.filt;
    int span = p.max - p.min;
    int lo = p.min + span / 50, hi = p.max - span / 50;       // zones mortes de 2 % aux extrémités
    int v = r <= lo ? 0 : r >= hi ? 127 : (r - lo) * 127 / (hi - lo);
    if (v == p.lastSent) return false;
    bool edge = (v == 0 || v == 127);
    if (!edge && p.lastSent >= 0 && abs(r - p.rawAtLastSent) < RAW_HYSTERESIS) return false;
    p.lastSent = v;
    p.rawAtLastSent = r;
    value = (uint8_t)v;
    return true;
  }

  void calStart() {
    calibrating = true;
    for (auto& p : pedals) { p.calMin = 4095; p.calMax = 0; }
  }
  uint16_t calMin(uint8_t i) { return pedals[i].calMin; }
  uint16_t calMax(uint8_t i) { return pedals[i].calMax; }
  bool calValid(uint8_t i) { return pedals[i].calMax > pedals[i].calMin + EXP_MIN_RANGE; }

  void calSave() {
    prefs.begin("exp", false);
    char k[3];
    for (uint8_t i = 0; i < NUM_EXP; i++) {
      Pedal& p = pedals[i];
      if (calValid(i)) { p.min = p.calMin; p.max = p.calMax; }
      else             { p.min = 0; p.max = 0; }           // pédale absente : désactivée
      key('n', i, k); prefs.putUShort(k, p.min);
      key('x', i, k); prefs.putUShort(k, p.max);
      p.lastSent = -1;
    }
    prefs.end();
    calibrating = false;
  }

  void calCancel() { calibrating = false; }
}

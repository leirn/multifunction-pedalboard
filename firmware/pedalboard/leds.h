// LEDs WS2812 : une au-dessus de chaque footswitch, plus 2 témoins (USB, BT) sous l'écran.
#pragma once
#include <Arduino.h>

namespace Leds {
  void begin();
  void set(uint8_t i, uint32_t rgb, bool on);   // on = pleine intensité, sinon veille
  void setLevel(uint8_t i, uint32_t rgb, uint8_t level);
  void clear();
  void show();
}

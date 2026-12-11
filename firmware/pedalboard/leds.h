// LEDs WS2812 au-dessus des footswitches.
#pragma once
#include <Arduino.h>

namespace Leds {
  void begin();
  void set(uint8_t i, uint32_t rgb, bool on);   // on = pleine intensité, sinon veille
  void setLevel(uint8_t i, uint32_t rgb, uint8_t level);
  void clear();
  void show();
}

#include "leds.h"
#include "config.h"
#include <Adafruit_NeoPixel.h>

namespace {
  Adafruit_NeoPixel strip(NUM_SWITCHES, PIN_LEDS, LED_TYPE);

  uint32_t scale(uint32_t rgb, uint8_t level) {
    uint8_t r = ((rgb >> 16) & 0xFF) * level / 255;
    uint8_t g = ((rgb >> 8) & 0xFF) * level / 255;
    uint8_t b = (rgb & 0xFF) * level / 255;
    return Adafruit_NeoPixel::Color(r, g, b);
  }
}

namespace Leds {
  void begin() { strip.begin(); strip.clear(); strip.show(); }
  void setLevel(uint8_t i, uint32_t rgb, uint8_t level) { strip.setPixelColor(LED_CHAIN_POS[i], scale(rgb, level)); }
  void set(uint8_t i, uint32_t rgb, bool on) { setLevel(i, rgb, on ? LED_LEVEL_ON : LED_LEVEL_OFF); }
  void clear() { strip.clear(); }
  void show() { strip.show(); }
}

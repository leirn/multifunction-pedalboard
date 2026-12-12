// Remplace la classe Arduino de U8g2 par la bibliothèque C, tampon en mémoire.
#pragma once
#include "u8g2.h"
void emu_capture(u8g2_t* u);
static uint8_t emu_byte_cb(u8x8_t*, uint8_t, uint8_t, void*) { return 1; }
static uint8_t emu_gpio_cb(u8x8_t*, uint8_t, uint8_t, void*) { return 1; }
class U8G2_SSD1309_128X64_NONAME0_F_4W_HW_SPI {
  u8g2_t u;
 public:
  U8G2_SSD1309_128X64_NONAME0_F_4W_HW_SPI(const u8g2_cb_t*, uint8_t, uint8_t, uint8_t) {
    u8g2_Setup_ssd1309_128x64_noname0_f(&u, U8G2_R0, emu_byte_cb, emu_gpio_cb);
  }
  void begin() {}
  void setContrast(uint8_t) {}
  void clearBuffer() { u8g2_ClearBuffer(&u); }
  void sendBuffer() { emu_capture(&u); }
  void setFont(const uint8_t* f) { u8g2_SetFont(&u, f); }
  void setDrawColor(uint8_t c) { u8g2_SetDrawColor(&u, c); }
  int drawStr(int x, int y, const char* s) { return u8g2_DrawStr(&u, x, y, s); }
  int getStrWidth(const char* s) { return u8g2_GetStrWidth(&u, s); }
  void drawHLine(int x, int y, int w) { u8g2_DrawHLine(&u, x, y, w); }
  void drawVLine(int x, int y, int h) { u8g2_DrawVLine(&u, x, y, h); }
  void drawBox(int x, int y, int w, int h) { u8g2_DrawBox(&u, x, y, w, h); }
  void drawFrame(int x, int y, int w, int h) { u8g2_DrawFrame(&u, x, y, w, h); }
  void drawXBMP(int x, int y, int w, int h, const uint8_t* b) { u8g2_DrawXBMP(&u, x, y, w, h, b); }
};

#include "display.h"
#include "splash.h"
#include "expression.h"
#include <SPI.h>
#include <U8g2lib.h>

namespace {
  // Si l'image est décalée de quelques pixels, essayer la variante NONAME2.
  U8G2_SSD1309_128X64_NONAME0_F_4W_HW_SPI oled(OLED_FLIP ? U8G2_R2 : U8G2_R0,
                                               PIN_OLED_CS < 0 ? U8X8_PIN_NONE : PIN_OLED_CS,
                                               PIN_OLED_DC, PIN_OLED_RST);

  void centered(const char* s, int y) {
    oled.drawStr((128 - oled.getStrWidth(s)) / 2, y, s);
  }
}

namespace Display {
  void begin() {
    SPI.begin(PIN_OLED_SCLK, -1, PIN_OLED_MOSI, PIN_OLED_CS);
    oled.begin();
    oled.setContrast(OLED_CONTRAST);
  }

  void drawSplash() {
    oled.clearBuffer();
    oled.drawXBMP(0, 0, SPLASH_W, SPLASH_H, SPLASH_XBM);
    oled.setFont(u8g2_font_4x6_tr);
    const char* v = "v" FW_VERSION;
    oled.drawStr(128 - oled.getStrWidth(v), 63, v);
    oled.sendBuffer();
  }

  void setDim(bool dim) { oled.setContrast(dim ? OLED_CONTRAST_DIM : OLED_CONTRAST); }

  void drawMenu(const MenuItem* items, uint8_t n, uint8_t selected) {
    oled.clearBuffer();
    oled.setFont(u8g2_font_6x10_tf);
    oled.drawStr(0, 9, "Choisir le mode");
    oled.setFont(u8g2_font_5x7_tf);
    oled.drawStr(128 - oled.getStrWidth("v" FW_VERSION), 8, "v" FW_VERSION);
    oled.drawHLine(0, 11, 128);
    oled.setFont(u8g2_font_7x13B_tf);
    for (uint8_t i = 0; i < n; i++) {
      int y = 24 + i * 13;
      if (i == selected) { oled.drawBox(0, y - 11, 128, 13); oled.setDrawColor(0); }
      oled.drawStr(2, y, items[i].sw);
      oled.drawStr(32, y, items[i].label);
      oled.setDrawColor(1);
    }
    oled.setFont(u8g2_font_5x7_tf);
    oled.drawStr(0, 63, "FN1 defiler  FN2 valider");
    oled.sendBuffer();
  }

  void drawStatus(const char* title, bool usb, bool bt, const char* big,
                  const bool states[NUM_ACTION], const char* footer) {
    oled.clearBuffer();

    // En-tête : banque + connexions
    oled.setFont(u8g2_font_6x10_tf);
    oled.drawStr(0, 9, title);
    oled.setFont(u8g2_font_5x7_tf);
    if (bt)  oled.drawStr(128 - oled.getStrWidth("BT"), 8, "BT");
    if (usb) oled.drawStr(128 - oled.getStrWidth("USB BT") , 8, "USB");
    oled.drawHLine(0, 11, 128);

    // Action en gros
    oled.setFont(u8g2_font_logisoso22_tr);
    centered(big, 38);

    // État des switches : rangée arrière en haut, rangée avant en bas
    const int w = 128 / ACTION_PER_ROW;
    for (uint8_t i = 0; i < NUM_ACTION; i++) {
      int x = (i % ACTION_PER_ROW) * w + 1, y = (i < ACTION_PER_ROW) ? 50 : 43;
      if (states[i]) oled.drawBox(x, y, w - 2, 5);
      else           oled.drawFrame(x, y, w - 2, 5);
    }

    oled.setFont(u8g2_font_5x7_tf);
    oled.drawStr(0, 63, footer);
    oled.sendBuffer();
  }

  void drawCalibration() {
    oled.clearBuffer();
    oled.setFont(u8g2_font_6x10_tf);
    oled.drawStr(0, 9, "CALIBRATION");
    oled.drawHLine(0, 11, 128);

    oled.setFont(u8g2_font_5x7_tf);
    for (uint8_t i = 0; i < NUM_EXP; i++) {
      int y = 17 + i * 17;
      char buf[8];
      snprintf(buf, sizeof(buf), "EXP%u", i + 1);
      oled.drawStr(0, y + 7, buf);
      const int bx = 26, bw = 80, bh = 9;
      oled.drawFrame(bx, y, bw, bh);
      uint16_t lo = Expression::calMin(i), hi = Expression::calMax(i), r = Expression::raw(i);
      if (hi > lo) {                                   // course déjà parcourue
        int x0 = bx + (long)lo * (bw - 1) / 4095, x1 = bx + (long)hi * (bw - 1) / 4095;
        for (int x = x0; x <= x1; x += 2) oled.drawVLine(x, y + 2, bh - 4);
      }
      int xr = bx + (long)r * (bw - 1) / 4095;      // position actuelle
      oled.drawBox(max(bx, xr - 1), y - 2, 3, bh + 4);
      oled.drawStr(112, y + 7, Expression::calValid(i) ? "OK" : "--");
    }
    oled.drawStr(0, 63, "FN2 enregistrer  FN1 annuler");
    oled.sendBuffer();
  }
}

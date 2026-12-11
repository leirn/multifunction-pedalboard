#include "display.h"
#include "expression.h"
#include <SPI.h>
#include <Adafruit_GFX.h>
#include <Adafruit_ST7789.h>

namespace {
  constexpr int W = 320, H = 170;
  Adafruit_ST7789 tft(&SPI, PIN_TFT_CS, PIN_TFT_DC, PIN_TFT_RST);
  GFXcanvas16* canvas = nullptr;            // tampon complet : pas de scintillement

  void text(const char* s, int x, int y, uint8_t size, uint32_t color) {
    canvas->setTextSize(size);
    canvas->setTextColor(rgb565(color));
    canvas->setCursor(x, y);
    canvas->print(s);
  }

  void textCentered(const char* s, int cx, int y, uint8_t size, uint32_t color) {
    int w = strlen(s) * 6 * size - size;
    text(s, cx - w / 2, y, size, color);
  }

  void flush() { tft.drawRGBBitmap(0, 0, canvas->getBuffer(), W, H); }
}

namespace Display {
  void begin() {
    ledcAttach(PIN_TFT_BL, 5000, 8);
    ledcWrite(PIN_TFT_BL, TFT_BACKLIGHT);
    SPI.begin(PIN_TFT_SCLK, -1, PIN_TFT_MOSI, PIN_TFT_CS);
    tft.init(170, 320);                       // gère le décalage du 1,9" 170x320
    tft.setSPISpeed(40000000);
    tft.setRotation(TFT_ROTATION);
    canvas = new GFXcanvas16(W, H);
    canvas->setTextWrap(false);
  }

  void drawMenu(const MenuItem* items, uint8_t n) {
    canvas->fillScreen(0);
    text("Choisir le mode", 4, 4, 2, COL_WHITE);
    text("v" FW_VERSION, W - 40, 8, 1, COL_GREY);
    canvas->drawFastHLine(0, 22, W, rgb565(COL_GREY));
    for (uint8_t i = 0; i < n; i++) {
      int y = 30 + i * 46;
      canvas->drawRoundRect(2, y, W - 4, 40, 6, rgb565(items[i].color));
      text(items[i].sw, 12, y + 13, 2, items[i].color);
      text(items[i].label, 70, y + 13, 2, COL_WHITE);
    }
    flush();
  }

  void drawGrid(const char* title, bool usb, bool bt, const Cell cells[NUM_SWITCHES], const char* footer) {
    canvas->fillScreen(0);
    text(title, 4, 4, 2, COL_WHITE);
    text("USB", 262, 8, 1, usb ? COL_GREEN : COL_GREY);
    text("BT", 292, 8, 1, bt ? COL_BLUE : COL_GREY);
    canvas->drawFastHLine(0, 22, W, rgb565(COL_GREY));

    for (uint8_t i = 0; i < NUM_SWITCHES; i++) {
      const Cell& c = cells[i];
      int x = (i % 4) * 80 + 1, y = (i < 4) ? 92 : 26, w = 78, h = 62;
      uint16_t col = rgb565(c.color);
      if (c.active) canvas->fillRoundRect(x, y, w, h, 6, col);
      else          canvas->drawRoundRect(x, y, w, h, 6, col);
      textCentered(c.label, x + w / 2, y + 16, 2, c.active ? 0x000000 : COL_WHITE);
      textCentered(c.info, x + w / 2, y + 42, 1, c.active ? 0x000000 : c.color);
    }
    text(footer, 4, 160, 1, 0xB8B8B8);
    flush();
  }

  void drawCalibration() {
    canvas->fillScreen(0);
    text("CALIBRATION", 4, 4, 2, COL_WHITE);
    canvas->drawFastHLine(0, 22, W, rgb565(COL_GREY));
    text("Parcourir toute la course de chaque pedale", 4, 30, 1, 0xB8B8B8);

    for (uint8_t i = 0; i < NUM_EXP; i++) {
      int y = 50 + i * 50;
      char buf[32];
      snprintf(buf, sizeof(buf), "EXP%u", i + 1);
      text(buf, 4, y + 4, 2, COL_WHITE);
      // Barre 0..4095
      int bx = 60, bw = 200, bh = 20;
      canvas->drawRect(bx, y, bw, bh, rgb565(COL_GREY));
      uint16_t lo = Expression::calMin(i), hi = Expression::calMax(i), r = Expression::raw(i);
      bool valid = Expression::calValid(i);
      if (hi > lo) {
        int x0 = bx + (long)lo * bw / 4095, x1 = bx + (long)hi * bw / 4095;
        canvas->fillRect(x0, y + 1, max(1, x1 - x0), bh - 2, rgb565(valid ? 0x005020 : 0x403000));
      }
      int xr = bx + (long)r * bw / 4095;
      canvas->fillRect(xr - 1, y - 3, 3, bh + 6, rgb565(COL_WHITE));
      text(valid ? "OK" : "--", 270, y + 4, 2, valid ? COL_GREEN : COL_GREY);
      snprintf(buf, sizeof(buf), "min %u  max %u  val %u", hi > lo ? lo : 0, hi, r);
      text(buf, bx, y + 26, 1, 0xB8B8B8);
    }
    text("SW1 : enregistrer", 4, 152, 1, COL_GREEN);
    text("SW8 : annuler", 4, 162, 1, COL_RED);
    text("Pedale absente = desactivee", 140, 157, 1, COL_GREY);
    flush();
  }
}

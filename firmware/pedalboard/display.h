// Écran ST7789 320x170 : menu de démarrage, grille des 8 switches, calibration.
#pragma once
#include <Arduino.h>
#include "config.h"

namespace Display {
  struct Cell {
    const char* label;   // 6 caractères max
    char info[10];       // ligne secondaire (ex. "CC20")
    uint32_t color;
    bool active;
  };

  struct MenuItem { const char* sw; const char* label; uint32_t color; };

  void begin();
  void drawMenu(const MenuItem* items, uint8_t n);
  // Grille 2 x 4 : SW5-8 en haut, SW1-4 en bas, comme sur le pédalier.
  void drawGrid(const char* title, bool usb, bool bt, const Cell cells[NUM_SWITCHES], const char* footer);
  void drawCalibration();
}

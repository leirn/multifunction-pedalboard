// Écran OLED 2,42" SSD1309 128x64 : menu de démarrage, état, calibration.
#pragma once
#include <Arduino.h>
#include "config.h"

namespace Display {
  struct MenuItem { const char* sw; const char* label; uint32_t color; };

  void begin();
  void drawSplash();       // « Benji's pedalboard » + version en bas à droite
  void drawMenu(const MenuItem* items, uint8_t n, uint8_t selected);
  // title : banque / mode ; big : action en gros, lisible de loin ;
  // states : état des 8 switches du bloc (2 rangées comme sur le pédalier) ; footer : détail
  void drawStatus(const char* title, bool usb, bool bt, const char* big,
                  const bool states[NUM_ACTION], const char* footer);
  void drawCalibration();
  void setDim(bool dim);   // veille anti-marquage
}

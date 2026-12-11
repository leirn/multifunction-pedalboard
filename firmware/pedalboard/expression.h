// Pédales d'expression : lecture lissée, calibration mémorisée en flash (NVS).
#pragma once
#include <Arduino.h>
#include "config.h"

namespace Expression {
  void begin();                       // charge la calibration
  void update();                      // à appeler à chaque tour de boucle
  uint16_t raw(uint8_t i);            // valeur lissée 0..4095
  bool calibrated(uint8_t i);
  bool consume(uint8_t i, uint8_t& value);  // vrai si une nouvelle valeur 0..127 est à envoyer

  // Calibration : parcourir toute la course de chaque pédale, puis enregistrer.
  void calStart();
  uint16_t calMin(uint8_t i);
  uint16_t calMax(uint8_t i);
  bool calValid(uint8_t i);
  void calSave();
  void calCancel();
}

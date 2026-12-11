// Pilotage d'un Boss Katana par sa prise FOOT CONTROL (émulation FS-6/FS-7 en mode FS-5L).
// Contact A (Tip) : bascule BANK A / BANK B. Contact B (Ring) : bascule CH1 / CH2.
// L'ampli ne renvoie pas son état : le pédalier le suit en supposant BANK A / CH1 au démarrage.
#pragma once
#include <Arduino.h>

namespace KatanaFC {
  void begin();
  void update();                          // génère les impulsions sans bloquer
  void toggleBank();                      // impulsion brute, sert aussi à se resynchroniser
  void toggleChannel();
  void select(uint8_t bank, uint8_t ch);  // bank 0 = A, 1 = B ; ch 0 = CH1, 1 = CH2
  uint8_t bank();
  uint8_t channel();
  bool pulsing();                         // vrai pendant une impulsion vers l'ampli
}

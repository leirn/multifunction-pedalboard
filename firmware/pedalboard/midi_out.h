// Sortie MIDI simultanée sur USB (port natif) et Bluetooth LE MIDI.
#pragma once
#include <Arduino.h>

namespace MidiOut {
  void begin();                                        // démarre l'USB et le Bluetooth
  void cc(uint8_t channel, uint8_t cc, uint8_t value); // canal 1..16
  void pc(uint8_t channel, uint8_t program);
  bool usbConnected();
  bool bleConnected();
  const char* lastMessage();
  bool consumeChanged();                               // vrai si l'état ou le dernier message a changé
}

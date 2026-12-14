#include "midi_out.h"
#include "config.h"
#include "USB.h"
#include "USBMIDI.h"
#include <BLE.h>

#if ARDUINO_USB_MODE
#error "Régler Outils > USB Mode sur 'USB-OTG (TinyUSB)'"
#endif

namespace {
  USBMIDI usbMidi(DEVICE_NAME);   // nom du port MIDI (sinon « TinyUSB MIDI »)
  volatile bool usbUp = false, bleUp = false, changed = true;
  char lastMsg[24] = "Pret";

  void usbEvent(void*, esp_event_base_t base, int32_t id, void*) {
    if (base != ARDUINO_USB_EVENTS) return;
    if (id == ARDUINO_USB_STARTED_EVENT || id == ARDUINO_USB_RESUME_EVENT) usbUp = true;
    if (id == ARDUINO_USB_STOPPED_EVENT || id == ARDUINO_USB_SUSPEND_EVENT) usbUp = false;
    changed = true;
  }

  // BLE MIDI (spécification Apple / MMA) avec la bibliothèque BLE du core esp32 4.x.
  const char* MIDI_SERVICE_UUID = "03b80e5a-ede8-4b33-a751-6ce34ec4c700";
  const char* MIDI_CHAR_UUID    = "7772e5db-3868-4112-a1a9-0353e8d3b6d7";
  BLEServer bleServer;
  BLEService bleService;
  BLECharacteristic midiChar;
  BLEAdvertising bleAdv;
  bool bleStarted = false;

  void bleSend(uint8_t status, uint8_t d1, int d2 = -1) {
    if (!bleUp || !bleStarted) return;
    uint16_t t = millis() & 0x1FFF;                    // horodatage 13 bits
    uint8_t pkt[5] = { (uint8_t)(0x80 | (t >> 7)), (uint8_t)(0x80 | (t & 0x7F)), status, d1, 0 };
    uint8_t len = 4;
    if (d2 >= 0) { pkt[4] = (uint8_t)d2; len = 5; }
    midiChar.setValue(pkt, len);
    midiChar.notify();
  }

  void beginBle() {
    BLE.begin(DEVICE_NAME);
    bleServer = BLE.createServer();
    bleServer.onConnect([](BLEServer&, const BLEConnInfo&) { bleUp = true; changed = true; });
    bleServer.onDisconnect([](BLEServer&, const BLEConnInfo&, uint8_t) { bleUp = false; changed = true; });
    bleServer.advertiseOnDisconnect(true);
    bleService = bleServer.createService(BLEUUID(MIDI_SERVICE_UUID));
    midiChar = bleService.createCharacteristic(BLEUUID(MIDI_CHAR_UUID),
        BLEProperty::Read | BLEProperty::WriteNR | BLEProperty::Notify,
        BLEPermission::ReadWriteOpen);
    bleServer.start();
    bleAdv = BLE.getAdvertising();
    bleAdv.addServiceUUID(BLEUUID(MIDI_SERVICE_UUID));
    bleAdv.setScanResponse(true);
    bleAdv.start();
    bleStarted = true;
  }
}

namespace MidiOut {
  void begin() {
    USB.onEvent(usbEvent);
    USB.productName(DEVICE_NAME);
    USB.manufacturerName("leirn");
    usbMidi.begin();
    USB.begin();
    beginBle();
  }

  void cc(uint8_t ch, uint8_t num, uint8_t val) {
    usbMidi.controlChange(num, val, ch);
    bleSend(0xB0 | ((ch - 1) & 0x0F), num, val);
    snprintf(lastMsg, sizeof(lastMsg), "CC%u=%u ch%u", num, val, ch);
    changed = true;
  }

  void pc(uint8_t ch, uint8_t prog) {
    usbMidi.programChange(prog, ch);
    bleSend(0xC0 | ((ch - 1) & 0x0F), prog);
    snprintf(lastMsg, sizeof(lastMsg), "PC%u ch%u", prog, ch);
    changed = true;
  }

  bool usbConnected() { return usbUp; }
  bool bleConnected() { return bleUp; }
  const char* lastMessage() { return lastMsg; }
  bool consumeChanged() { bool c = changed; changed = false; return c; }
}

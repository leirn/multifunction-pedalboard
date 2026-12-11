#include "midi_out.h"
#include "config.h"
#include "USB.h"
#include "USBMIDI.h"
#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLE2902.h>

#if ARDUINO_USB_MODE
#error "Régler Outils > USB Mode sur 'USB-OTG (TinyUSB)'"
#endif

namespace {
  USBMIDI usbMidi;
  volatile bool usbUp = false, bleUp = false, changed = true;
  char lastMsg[24] = "Pret";

  void usbEvent(void*, esp_event_base_t base, int32_t id, void*) {
    if (base != ARDUINO_USB_EVENTS) return;
    if (id == ARDUINO_USB_STARTED_EVENT || id == ARDUINO_USB_RESUME_EVENT) usbUp = true;
    if (id == ARDUINO_USB_STOPPED_EVENT || id == ARDUINO_USB_SUSPEND_EVENT) usbUp = false;
    changed = true;
  }

  // BLE MIDI (spécification Apple / MMA), sans bibliothèque externe.
  const char* MIDI_SERVICE_UUID = "03b80e5a-ede8-4b33-a751-6ce34ec4c700";
  const char* MIDI_CHAR_UUID    = "7772e5db-3868-4112-a1a9-0353e8d3b6d7";
  BLECharacteristic* midiChar = nullptr;

  class ServerCb : public BLEServerCallbacks {
    void onConnect(BLEServer*) override { bleUp = true; changed = true; }
    void onDisconnect(BLEServer* s) override { bleUp = false; changed = true; s->startAdvertising(); }
  };

  void bleSend(uint8_t status, uint8_t d1, int d2 = -1) {
    if (!bleUp || !midiChar) return;
    uint16_t t = millis() & 0x1FFF;                    // horodatage 13 bits
    uint8_t pkt[5] = { (uint8_t)(0x80 | (t >> 7)), (uint8_t)(0x80 | (t & 0x7F)), status, d1, 0 };
    uint8_t len = 4;
    if (d2 >= 0) { pkt[4] = (uint8_t)d2; len = 5; }
    midiChar->setValue(pkt, len);
    midiChar->notify();
  }

  void beginBle() {
    BLEDevice::init(DEVICE_NAME);
    BLEServer* srv = BLEDevice::createServer();
    srv->setCallbacks(new ServerCb());
    BLEService* svc = srv->createService(MIDI_SERVICE_UUID);
    midiChar = svc->createCharacteristic(MIDI_CHAR_UUID,
        BLECharacteristic::PROPERTY_READ | BLECharacteristic::PROPERTY_WRITE_NR | BLECharacteristic::PROPERTY_NOTIFY);
    midiChar->addDescriptor(new BLE2902());
    svc->start();
    BLEAdvertising* adv = BLEDevice::getAdvertising();
    adv->addServiceUUID(MIDI_SERVICE_UUID);
    adv->setScanResponse(true);
    BLEDevice::startAdvertising();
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

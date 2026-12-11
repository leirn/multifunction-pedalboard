#include "katana_fc.h"
#include "config.h"

namespace {
  constexpr uint8_t QUEUE_SIZE = 8;
  uint8_t queue[QUEUE_SIZE];               // broche à actionner
  uint8_t head = 0, count = 0;
  enum class Phase : uint8_t { Idle, Pulse, Gap } phase = Phase::Idle;
  uint32_t phaseStart = 0;
  uint8_t curBank = 0, curCh = 0;

  void enqueue(uint8_t pin) {
    if (count >= QUEUE_SIZE) return;
    queue[(head + count) % QUEUE_SIZE] = pin;
    count++;
  }
}

namespace KatanaFC {
  void begin() {
    pinMode(PIN_KATANA_A, OUTPUT); digitalWrite(PIN_KATANA_A, LOW);
    pinMode(PIN_KATANA_B, OUTPUT); digitalWrite(PIN_KATANA_B, LOW);
  }

  void update() {
    uint32_t now = millis();
    switch (phase) {
      case Phase::Idle:
        if (count) { digitalWrite(queue[head], HIGH); phase = Phase::Pulse; phaseStart = now; }
        break;
      case Phase::Pulse:
        if (now - phaseStart >= KATANA_PULSE_MS) {
          digitalWrite(queue[head], LOW);
          head = (head + 1) % QUEUE_SIZE; count--;
          phase = Phase::Gap; phaseStart = now;
        }
        break;
      case Phase::Gap:
        if (now - phaseStart >= KATANA_GAP_MS) phase = Phase::Idle;
        break;
    }
  }

  void toggleBank()    { enqueue(PIN_KATANA_A); curBank ^= 1; }
  void toggleChannel() { enqueue(PIN_KATANA_B); curCh ^= 1; }

  void select(uint8_t b, uint8_t c) {
    if (b != curBank) toggleBank();
    if (c != curCh) toggleChannel();
  }

  uint8_t bank() { return curBank; }
  uint8_t channel() { return curCh; }
  bool pulsing() { return phase == Phase::Pulse; }
}

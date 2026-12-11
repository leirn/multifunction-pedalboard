// Configuration matérielle et réglages globaux du pédalier.
#pragma once
#include <Arduino.h>

#define FW_VERSION "0.3.0"

constexpr const char* DEVICE_NAME = "Pedalier S3";   // nom USB et Bluetooth

// ---------- Footswitches (SPST momentanés, entre GPIO et GND) ----------
constexpr uint8_t NUM_SWITCHES = 8;
constexpr uint8_t SW_PINS[NUM_SWITCHES] = {4, 5, 6, 7, 15, 16, 17, 18};
constexpr uint16_t DEBOUNCE_MS   = 15;
constexpr uint16_t LONG_PRESS_MS = 600;    // SW8 maintenu : banque suivante
constexpr uint16_t MENU_HOLD_MS  = 3000;   // SW8 maintenu : retour au menu (redémarrage)

// ---------- Écran Waveshare 1,9" ST7789 170x320 (SPI) ----------
constexpr int8_t  PIN_TFT_MOSI = 11;
constexpr int8_t  PIN_TFT_SCLK = 12;
constexpr int8_t  PIN_TFT_CS   = 10;
constexpr int8_t  PIN_TFT_DC   = 13;
constexpr int8_t  PIN_TFT_RST  = 14;
constexpr int8_t  PIN_TFT_BL   = 21;
constexpr uint8_t TFT_BACKLIGHT = 255;     // 0..255
constexpr uint8_t TFT_ROTATION  = 1;       // 1 = paysage, 3 = paysage retourné

// ---------- LEDs WS2812 (une au-dessus de chaque switch, chaînées) ----------
constexpr uint8_t PIN_LEDS = 40;
#define LED_TYPE (NEO_GRB + NEO_KHZ800)    // passer en NEO_RGB si les couleurs sont inversées
constexpr uint8_t LED_LEVEL_ON  = 90;      // intensité d'une action active (0..255)
constexpr uint8_t LED_LEVEL_OFF = 8;       // intensité « veille »

// ---------- Pédales d'expression (jack TRS : Tip = curseur, Ring = 3V3, Sleeve = GND) ----------
constexpr uint8_t NUM_EXP = 2;
constexpr uint8_t EXP_PINS[NUM_EXP] = {1, 2};   // ADC1
constexpr uint8_t EXP_CC[NUM_EXP]   = {11, 7};  // CC11 expression, CC7 volume
constexpr uint8_t EXP_CHANNEL       = 1;
constexpr uint16_t EXP_MIN_RANGE    = 400;      // course mini (sur 4095) pour considérer une pédale calibrée

// ---------- Katana : prise FOOT CONTROL (émulation FS-6/FS-7 en mode FS-5L) ----------
constexpr uint8_t  PIN_KATANA_A = 41;      // optocoupleur sur Tip  -> BANK A/B
constexpr uint8_t  PIN_KATANA_B = 42;      // optocoupleur sur Ring -> CH1/CH2
constexpr uint16_t KATANA_PULSE_MS = 80;
constexpr uint16_t KATANA_GAP_MS   = 120;

// ---------- Couleurs (RGB 24 bits) ----------
constexpr uint32_t COL_BLUE   = 0x28ACF8;
constexpr uint32_t COL_GREEN  = 0x00FC40;
constexpr uint32_t COL_ORANGE = 0xF88C00;
constexpr uint32_t COL_VIOLET = 0xC800F8;
constexpr uint32_t COL_RED    = 0xF82020;
constexpr uint32_t COL_GREY   = 0x505050;
constexpr uint32_t COL_WHITE  = 0xFFFFFF;

constexpr uint16_t rgb565(uint32_t c) {
  return ((c >> 8) & 0xF800) | ((c >> 5) & 0x07E0) | ((c >> 3) & 0x001F);
}

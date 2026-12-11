// Configuration matérielle et réglages globaux du pédalier.
#pragma once
#include <Arduino.h>

#define FW_VERSION "0.5.1"

constexpr const char* DEVICE_NAME = "Pedalier S3";   // nom USB et Bluetooth

// ---------- Footswitches (SPST momentanés, entre GPIO et GND) ----------
// 2 rangées de 5 : SW1-SW5 à l'avant (gauche → droite), SW6-SW10 à l'arrière.
constexpr uint8_t NUM_SWITCHES = 10;
constexpr uint8_t SW_PER_ROW   = 5;
constexpr uint8_t SW_PINS[NUM_SWITCHES] = {4, 5, 6, 7, 8, 15, 16, 17, 18, 9};
constexpr uint8_t SW_FN = NUM_SWITCHES - 1;   // SW10 : touche de fonction (banque / menu)
constexpr uint16_t DEBOUNCE_MS   = 15;
constexpr uint16_t LONG_PRESS_MS = 600;    // SW10 maintenu : banque suivante
constexpr uint16_t MENU_HOLD_MS  = 3000;   // SW10 maintenu : retour au menu (redémarrage)

// ---------- Écran OLED 2,42" SSD1309 128x64 (SPI) ----------
constexpr int8_t  PIN_OLED_MOSI = 11;      // SDA sur le module
constexpr int8_t  PIN_OLED_SCLK = 12;      // SCL sur le module
constexpr int8_t  PIN_OLED_CS   = -1;      // CS relié à GND sur le module (nappe 6 fils) ; 10 si câblé
constexpr int8_t  PIN_OLED_DC   = 13;
constexpr int8_t  PIN_OLED_RST  = 14;
constexpr bool    OLED_FLIP     = false;   // true = image retournée de 180°
constexpr uint8_t OLED_CONTRAST     = 255; // luminosité normale
constexpr uint8_t OLED_CONTRAST_DIM = 8;   // veille
constexpr uint32_t OLED_DIM_AFTER_MS = 5UL * 60 * 1000;   // veille après 5 min sans appui (anti-marquage)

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


// Banques du mode USB MIDI / Bluetooth. À adapter à ses rackspaces et widgets Gig Performer.
#pragma once
#include "config.h"

enum Kind : uint8_t {
  PC,         // Program Change ; un seul actif à la fois dans la banque
  CC_TOGGLE,  // bascule 127 / 0 à chaque appui
  CC_MOMENT,  // 127 à l'appui, 0 au relâchement (non disponible sur SW10)
  CC_RADIO    // 127 sur le switch, 0 sur les autres switches du même groupe
};

struct Pad  { Kind kind; uint8_t num; uint8_t group; const char* label; };
struct Bank { const char* name; uint8_t channel; Pad pads[NUM_SWITCHES]; };

inline uint32_t kindColor(Kind k) {
  switch (k) {
    case PC:        return COL_BLUE;
    case CC_TOGGLE: return COL_GREEN;
    case CC_RADIO:  return COL_ORANGE;
    default:        return COL_VIOLET;
  }
}

// Ordre : SW1..SW5 (rangée avant), puis SW6..SW10 (rangée arrière). Labels : 6 caractères maximum.
const Bank BANKS[] = {
  // Les 10 rigs Gig Performer (Program Change 0..9)
  { "RACKSPACES", 1, {
    {PC, 0, 0, "METAL"}, {PC, 1, 0, "BODOM"}, {PC, 2, 0, "MOORE"}, {PC, 3, 0, "GREEN"}, {PC, 4, 0, "GNR"},
    {PC, 5, 0, "FLOYD"}, {PC, 6, 0, "OZZY"},  {PC, 7, 0, "PANTRA"}, {PC, 8, 0, "VAI"}, {PC, 9, 0, "VHALEN"} }},
  // Duo : rangée avant = guitare 1, rangée arrière = guitare 2.
  // Clean/Sat/Solo exclusifs, Boost et FX en bascule.
  { "DUO", 1, {
    {CC_RADIO, 20, 1, "G1 CLN"}, {CC_RADIO, 21, 1, "G1 SAT"}, {CC_RADIO, 22, 1, "G1 SOL"}, {CC_TOGGLE, 23, 0, "G1 BST"}, {CC_TOGGLE, 24, 0, "G1 FX"},
    {CC_RADIO, 30, 2, "G2 CLN"}, {CC_RADIO, 31, 2, "G2 SAT"}, {CC_RADIO, 32, 2, "G2 SOL"}, {CC_TOGGLE, 33, 0, "G2 BST"}, {CC_TOGGLE, 34, 0, "G2 FX"} }},
  // Effets
  { "EFFETS", 1, {
    {CC_TOGGLE, 40, 0, "DELAY"}, {CC_TOGGLE, 41, 0, "REVERB"}, {CC_TOGGLE, 42, 0, "CHORUS"}, {CC_MOMENT, 43, 0, "TAP"},    {CC_TOGGLE, 44, 0, "WAH"},
    {CC_TOGGLE, 45, 0, "OCTAVE"}, {CC_TOGGLE, 46, 0, "PHASER"}, {CC_TOGGLE, 47, 0, "BOOST"}, {CC_TOGGLE, 48, 0, "LOOPER"}, {CC_TOGGLE, 49, 0, "MUTE"} }},
};
constexpr uint8_t NB_BANKS = sizeof(BANKS) / sizeof(BANKS[0]);

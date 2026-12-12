// Banques du mode USB MIDI / Bluetooth. À adapter à ses rackspaces et widgets Gig Performer.
#pragma once
#include "config.h"

enum Kind : uint8_t {
  PC,         // Program Change ; un seul actif à la fois dans la banque
  CC_TOGGLE,  // bascule 127 / 0 à chaque appui
  CC_MOMENT,  // 127 à l'appui, 0 au relâchement 
  CC_RADIO    // 127 sur le switch, 0 sur les autres switches du même groupe
};

struct Pad  { Kind kind; uint8_t num; uint8_t group; const char* label; };
struct Bank { const char* name; uint8_t channel; Pad pads[NUM_ACTION]; };

inline uint32_t kindColor(Kind k) {
  switch (k) {
    case PC:        return COL_BLUE;
    case CC_TOGGLE: return COL_GREEN;
    case CC_RADIO:  return COL_ORANGE;
    default:        return COL_VIOLET;
  }
}

// Ordre : SW1..SW4 (rangée avant du bloc), puis SW5..SW8 (rangée arrière). Labels : 6 caractères maximum.
const Bank BANKS[] = {
  // Rigs Gig Performer (Program Change)
  { "RIGS 1", 1, {
    {PC, 0, 0, "METAL"}, {PC, 1, 0, "BODOM"}, {PC, 2, 0, "MOORE"},  {PC, 3, 0, "GREEN"},
    {PC, 4, 0, "GNR"},   {PC, 5, 0, "FLOYD"}, {PC, 6, 0, "OZZY"},   {PC, 7, 0, "PANTRA"} }},
  { "RIGS 2", 1, {
    {PC, 8, 0, "VAI"},   {PC, 9, 0, "VHALEN"}, {PC, 10, 0, "PC10"}, {PC, 11, 0, "PC11"},
    {PC, 12, 0, "PC12"}, {PC, 13, 0, "PC13"},  {PC, 14, 0, "PC14"}, {PC, 15, 0, "PC15"} }},
  // Duo : rangée avant = guitare 1, rangée arrière = guitare 2. Clean/Sat/Solo exclusifs, Boost en bascule.
  { "DUO", 1, {
    {CC_RADIO, 20, 1, "G1 CLN"}, {CC_RADIO, 21, 1, "G1 SAT"}, {CC_RADIO, 22, 1, "G1 SOL"}, {CC_TOGGLE, 23, 0, "G1 BST"},
    {CC_RADIO, 30, 2, "G2 CLN"}, {CC_RADIO, 31, 2, "G2 SAT"}, {CC_RADIO, 32, 2, "G2 SOL"}, {CC_TOGGLE, 33, 0, "G2 BST"} }},
  // Effets
  { "EFFETS", 1, {
    {CC_TOGGLE, 40, 0, "DELAY"}, {CC_TOGGLE, 41, 0, "REVERB"}, {CC_TOGGLE, 42, 0, "CHORUS"}, {CC_MOMENT, 43, 0, "TAP"},
    {CC_TOGGLE, 44, 0, "WAH"},   {CC_TOGGLE, 45, 0, "OCTAVE"}, {CC_TOGGLE, 46, 0, "LOOPER"}, {CC_TOGGLE, 47, 0, "MUTE"} }},
};
constexpr uint8_t NB_BANKS = sizeof(BANKS) / sizeof(BANKS[0]);

// Page B : 8 switches supplémentaires, accessibles depuis n'importe quelle banque par FN1.
// Canal MIDI distinct pour les séparer facilement dans Gig Performer. Plusieurs banques possibles (FN2 pour défiler).
const Bank BANKS_B[] = {
  { "LOOPER", 2, {
    {CC_MOMENT, 60, 0, "REC"},   {CC_MOMENT, 61, 0, "PLAY"},  {CC_MOMENT, 62, 0, "STOP"},  {CC_MOMENT, 63, 0, "UNDO"},
    {CC_RADIO, 64, 3, "TRK 1"},  {CC_RADIO, 65, 3, "TRK 2"},  {CC_RADIO, 66, 3, "TRK 3"},  {CC_MOMENT, 67, 0, "CLEAR"} }},
};
constexpr uint8_t NB_BANKS_B = sizeof(BANKS_B) / sizeof(BANKS_B[0]);

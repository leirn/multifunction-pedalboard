// Stub Arduino minimal pour compiler l'affichage sur PC.
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <algorithm>
using std::max; using std::min;
#define PROGMEM
#define NEO_GRB 0x52
#define NEO_RGB 0x06
#define NEO_KHZ800 0x0000
inline uint32_t millis() { return 0; }

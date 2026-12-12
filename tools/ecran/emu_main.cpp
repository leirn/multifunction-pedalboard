// Émulateur d'écran : appelle le vrai display.cpp et enregistre chaque image en PBM.
#include "u8g2.h"
#include "display.h"
#include "expression.h"
#include <string>

static std::string g_name = "x";
void emu_capture(u8g2_t* u) {
  uint8_t* buf = u8g2_GetBufferPtr(u);
  FILE* f = fopen((g_name + ".pbm").c_str(), "w");
  fprintf(f, "P1\n128 64\n");
  for (int y = 0; y < 64; y++) {
    for (int x = 0; x < 128; x++) fputc((buf[(y / 8) * 128 + x] >> (y % 8)) & 1 ? '1' : '0', f);
    fputc('\n', f);
  }
  fclose(f);
}

// Pédales d'expression simulées
static uint16_t s_lo[2], s_hi[2], s_raw[2]; static bool s_ok[2];
namespace Expression {
  uint16_t calMin(uint8_t i) { return s_lo[i]; }
  uint16_t calMax(uint8_t i) { return s_hi[i]; }
  uint16_t raw(uint8_t i) { return s_raw[i]; }
  bool calValid(uint8_t i) { return s_ok[i]; }
}

static const Display::MenuItem MENU[] = {
  {"SW1", "USB MIDI + BT", COL_BLUE}, {"SW2", "KATANA", COL_ORANGE}, {"SW3", "CALIBRATION", COL_VIOLET}};

static void status(const char* n, const char* title, bool usb, bool bt, const char* big,
                   std::initializer_list<int> on, const char* footer) {
  bool st[NUM_ACTION] = {};
  for (int i : on) st[i] = true;
  g_name = n; Display::drawStatus(title, usb, bt, big, st, footer);
}

int main() {
  Display::begin();
  g_name = "splash"; Display::drawSplash();
  for (int i = 0; i < 3; i++) { g_name = "menu-" + std::to_string(i + 1); Display::drawMenu(MENU, 3, i); }
  status("pc-rigs1",     "RIGS 1 1/4", true, false, "METAL",  {0},          "PC0 ch1");
  status("pc-rigs1-bt",  "RIGS 1 1/4", true, true,  "FLOYD",  {5},          "PC5 ch1");
  status("pc-bt-seul",   "RIGS 1 1/4", false, true, "MOORE",  {2},          "PC2 ch1");
  status("pc-rigs2-vide","RIGS 2 2/4", true, false, "---",    {},           "PC5 ch1");
  status("pc-duo",       "DUO 3/4",    true, false, "G1 SAT", {1, 3, 4},    "CC21=127 ch1");
  status("pc-effets",    "EFFETS 4/4", true, false, "REVERB", {0, 1, 6},    "CC41=127 ch1");
  status("pc-pageb",     "B:LOOPER 1/1", true, false, "TRK 2", {5},         "CC65=127 ch2");
  status("pc-pageb-rec", "B:LOOPER 1/1", true, false, "REC",   {0, 4},      "CC60=127 ch2");
  status("pc-exp",       "EFFETS 4/4", true, false, "WAH",    {4},          "CC11=87 ch1");
  status("katana-a1",    "KATANA", false, false, "A1", {4}, "1:BANK 2:CH 5-8:direct");
  status("katana-b2",    "KATANA", false, false, "B2", {7}, "1:BANK 2:CH 5-8:direct");
  s_lo[0] = 0; s_hi[0] = 0; s_raw[0] = 380; s_ok[0] = false; s_lo[1] = s_hi[1] = s_raw[1] = 0;
  g_name = "calib-debut"; Display::drawCalibration();
  s_lo[0] = 250; s_hi[0] = 3950; s_raw[0] = 2600; s_ok[0] = true;
  s_lo[1] = 400; s_hi[1] = 1700; s_raw[1] = 1700; s_ok[1] = false;
  g_name = "calib-encours"; Display::drawCalibration();
  return 0;
}

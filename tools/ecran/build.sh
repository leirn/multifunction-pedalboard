#!/bin/sh
# Compile l'émulateur d'écran sur PC (U8g2 en C) et produit les captures PBM dans ./out
set -e
cd "$(dirname "$0")"
[ -d u8g2 ] || { git clone -q --depth 1 --filter=blob:none --sparse https://github.com/olikraus/u8g2.git && (cd u8g2 && git sparse-checkout set csrc); }
mkdir -p obj out
for c in u8g2/csrc/*.c; do o=obj/$(basename "$c" .c).o; [ -f "$o" ] || gcc -O1 -c -Iu8g2/csrc "$c" -o "$o"; done
g++ -O1 -std=c++17 -Istub -Iu8g2/csrc -I../../firmware/pedalboard emu_main.cpp ../../firmware/pedalboard/display.cpp obj/*.o -o obj/emu
cd out && ../obj/emu

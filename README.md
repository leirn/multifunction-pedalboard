# Pédalier multifonction

Pédalier DIY à 10 footswitches basé sur un **ESP32-S3**, avec écran OLED, LEDs d'état et deux entrées pour pédales d'expression.

Il sert à :

- piloter **Gig Performer** (ou tout logiciel MIDI) en **USB MIDI** ou en **Bluetooth MIDI** ;
- piloter un **Boss Katana** par sa prise FOOT CONTROL (et, plus tard, par USB) ;
- envoyer des **pédales d'expression** du commerce en MIDI.

![statut](https://github.com/leirn/multifunction-pedalboard/actions/workflows/build.yml/badge.svg)

## Modes

Au démarrage, l'écran demande le mode : **FN1** fait défiler, **FN2** valide (ou raccourcis SW1 à SW3) :

| Raccourci | Mode | Ce qu'il fait |
|---|---|---|
| SW1 | **USB MIDI + BT** | Program Change / Control Change sur USB et Bluetooth en même temps, banques configurables |
| SW2 | **Katana** | Émule un footswitch Boss FS-6/FS-7 sur la prise FOOT CONTROL (BANK A/B, CH1/CH2) |
| SW3 | **Calibration** | Mesure la course des pédales d'expression et l'enregistre en flash |

En mode MIDI, **FN1** bascule entre la page A et la page B (16 switches), **FN2** change de banque. Dans tous les modes, **FN2 maintenu 3 s** ramène au menu.

Manuel d'utilisation complet (PDF) : [docs/manuel/manuel-utilisation.pdf](docs/manuel/manuel-utilisation.pdf) · résumé : [docs/utilisation.md](docs/utilisation.md).

Les vues d'écran du manuel sont produites par le vrai code d'affichage, compilé sur PC (`tools/ecran`). Pour régénérer le manuel : `python3 docs/manuel/src/build.py`.

## Matériel

| Élément | Référence |
|---|---|
| Microcontrôleur | ESP32-S3-DevKitC-1 **N16R8** |
| Footswitches | 10 × SPST momentanés « soft touch » 2 broches : bloc d'action 4 × 2 + FN1/FN2 sous l'écran |
| Écran | OLED 2,42" 128×64, SSD1309, SPI (DIYmore) |
| LEDs | 10 × WS2812D-F5 (5 mm, adressables) |
| Expression | 2 × jack 6,35 mm stéréo |
| Katana | 1 × jack 6,35 mm stéréo + 2 optocoupleurs PC817 |
| Boîtier | structure bois, façade aluminium composite 3 mm, 400 × 200 mm |

Brochage, schémas et nomenclature complète : [docs/materiel.md](docs/materiel.md).
Dimensions et fabrication du boîtier : [docs/boitier.md](docs/boitier.md).

## Compiler et téléverser

Arduino IDE 2 avec le **core esp32 4.x** (Espressif, la bibliothèque BLE a changé en 4.0) :

| Réglage | Valeur |
|---|---|
| Carte | ESP32S3 Dev Module |
| USB Mode | **USB-OTG (TinyUSB)** |
| USB CDC On Boot | Disabled |
| Flash Size | 16MB |
| PSRAM | OPI PSRAM |

Bibliothèques : *U8g2*, *Adafruit NeoPixel*.

Ouvrir `firmware/pedalboard/pedalboard.ino`, **téléverser par le port USB-C « COM »**, puis brancher l'ordinateur sur le port **« USB »** pour jouer.

Chaque push est compilé automatiquement par GitHub Actions.

## Arborescence

```
firmware/pedalboard/   firmware Arduino
  config.h             brochage et réglages
  banks.h              banques du mode USB MIDI (à personnaliser)
docs/                  matériel, boîtier, utilisation
```

## Feuille de route

Les évolutions prévues sont suivies dans les [issues](https://github.com/leirn/multifunction-pedalboard/issues).

# Matériel

Schéma électrique complet : [PDF](schema-electrique.pdf) · [SVG](schema-electrique.svg)

![Schéma électrique](schema-electrique.png)

## Nomenclature

| Qté | Élément | Remarque |
|---|---|---|
| 1 | ESP32-S3-DevKitC-1 N16R8 | 16 Mo flash, 8 Mo PSRAM octale |
| 10 | Footswitch SPST momentané 2 broches « soft touch » | perçage 12 mm (à vérifier) |
| 1 | OLED 2,42" 128×64 SSD1309 (DIYmore) | SPI (configuration d'usine, R4) ; fixation par 4 trous à 67 × 38,5 mm |
| 10 | LED WS2812D-F5 (5 mm, traversante) | + 10 clips de montage 5 mm |
| 10 | Condensateur 100 nF | découplage, un par LED (assortiment en stock) |
| 1 | Condensateur 470–1000 µF / 10 V | entrée alimentation LEDs |
| 1 | Diode Schottky 1N5817 | abaisse l'alim LEDs à ~4,6 V |
| 1 | Résistance 330 Ω | ligne de données LEDs |
| 3 | Embase jack 6,35 mm stéréo (TRS) | 2 expression + 1 Katana |
| 2 | Résistance 1 kΩ | série entrées expression |
| 2 | Résistance 100 kΩ | rappel à la masse, entrées expression |
| 2 | Condensateur 100 nF | filtrage entrées expression |
| 2 | Optocoupleur PC817 | sortie Katana FOOT CONTROL |
| 2 | Résistance 1 kΩ | LED des optocoupleurs |
| 1 | Rallonge USB-C à embase panneau | vers le port « USB » de la carte |
| 5 | Nappes 6 fils avec connecteur IDC 2 × 3 (2,54 mm) + 5 embases mâles 2 × 3 sur la plaque | façade démontable, voir « Nappes » ci-dessous (en stock) |

## Brochage

| Fonction | GPIO | Remarque |
|---|---|---|
| SW1 … SW4 | 4, 5, 6, 7 | bloc d'action, rangée avant (gauche → droite) |
| SW5 … SW8 | 15, 16, 17, 18 | bloc d'action, rangée arrière |
| FN1, FN2 | 8, 9 | sous l'écran : défiler / valider, banque − / + |
| Écran CS | — | relié à GND sur le module (GPIO 10 libre) |
| Écran SDA (MOSI) | 11 | |
| Écran SCL (CLK) | 12 | |
| Écran DC | 13 | |
| Écran RES | 14 | |
| LEDs WS2812 (DIN) | 40 | via 330 Ω |
| Expression 1 | 1 | ADC1 |
| Expression 2 | 2 | ADC1 |
| Katana contact A (Tip) | 41 | via optocoupleur |
| Katana contact B (Ring) | 42 | via optocoupleur |
| Libres | 10, 21, 39, 47 | |

À ne pas utiliser sur la N16R8 : GPIO 26–37 (flash et PSRAM octale), 19–20 (USB natif), 0/3/45/46 (configuration au démarrage). La LED RGB de la carte est sur 38 ou 48 selon la révision.

## Câblage

### Footswitches

Une cosse sur le GPIO, l'autre sur GND. Pull-up interne, pas de résistance.
Au-delà de 30–40 cm de fil, ajouter 100 nF entre le GPIO et GND en cas de déclenchements parasites.

### Écran

OLED 2,42" en SPI (résistance R4 en place, R3/R5 absentes : configuration d'usine).

| Écran | ESP32-S3 |
|---|---|
| GND | GND |
| VCC | 3V3 |
| SCL | GPIO 12 (horloge SPI) |
| SDA | GPIO 11 (données SPI) |
| RES | GPIO 14 |
| DC | GPIO 13 |
| CS | GND (pont sur le module) |

Malgré les noms SCL/SDA sérigraphiés, le module est bien en SPI.
Si l'image est décalée de quelques pixels, remplacer `NONAME0` par `NONAME2` dans `display.cpp` ; si elle est à l'envers, passer `OLED_FLIP` à `true` dans `config.h`.

### LEDs WS2812

```
5V (VBUS) ──►|── +LEDs (≈4,6 V)          1N5817 : anode côté 5V
                │
              470–1000 µF
                │
GND ────────────┴── GND LEDs

GPIO 40 ── 330 Ω ── DIN LED1 → DOUT LED1 ── DIN LED2 → … (10 LEDs)
```

- Chaîne en serpentin pour des fils courts : FN1 → FN2 → SW1 → SW2 → SW3 → SW4 → SW8 → SW7 → SW6 → SW5 (ordre défini par `LED_CHAIN_POS` dans `config.h`).
- Un 100 nF au plus près de chaque LED, entre + et GND.
- Abaisser l'alimentation à ~4,6 V permet au signal 3,3 V de l'ESP32 d'être reconnu de façon fiable.
- Si rouge et vert sont inversés, passer `LED_TYPE` à `NEO_RGB` dans `config.h`.

### Pédales d'expression

```
Jack TRS                     ESP32-S3
Ring   ── 3V3
Tip    ── 1 kΩ ──┬── GPIO 1 (ou 2)
                 ├── 100 nF ── GND
                 └── 100 kΩ ── GND
Sleeve ── GND
```

- Convention Boss/Roland (Tip = curseur). Sur une M-Audio EX-P, régler le sélecteur en conséquence.
- **Jamais de 5 V** sur ces prises.
- Le 100 kΩ maintient l'entrée à 0 quand aucune pédale n'est branchée.

### Katana FOOT CONTROL

```
GPIO 41 ── 1 kΩ ── PC817 #1 (anode)   cathode ── GND
                   PC817 #1 collecteur ── Tip    émetteur ── Sleeve
GPIO 42 ── 1 kΩ ── PC817 #2 (anode)   cathode ── GND
                   PC817 #2 collecteur ── Ring   émetteur ── Sleeve
```

Les optocoupleurs isolent l'ampli du pédalier (pas de masse commune, pas de ronflette).
Sur le Katana, utiliser un câble jack stéréo (TRS) vers la prise FOOT CONTROL.

### Nappes 6 fils (IDC 2 × 3)

Une extrémité reste enfichée sur une embase mâle 2 × 3 de la plaque, l'autre est coupée et soudée côté façade ou panneau. Fil 1 = liseré rouge.

| Nappe | Fil 1 | Fil 2 | Fil 3 | Fil 4 | Fil 5 | Fil 6 |
|---|---|---|---|---|---|---|
| 1 — switches avant gauche | FN1 | FN2 | SW1 | SW2 | SW3 | GND |
| 2 — switches droite | SW4 | SW5 | SW6 | SW7 | SW8 | GND |
| 3 — LEDs | +VLED | +VLED | DATA | GND | GND | — |
| 4 — OLED | GND | VCC (3V3) | SCL | SDA | RES | DC |
| 5 — expression | EXP1 (Tip) | EXP2 (Tip) | +3V3 (Ring) | GND (Sleeve) | — | — |

- LEDs : alimentation et masse doublées (fils de nappe fins, jusqu'à ~400 mA).
- OLED : 7 signaux pour 6 fils, donc **CS relié à GND directement sur le module** (seul périphérique SPI, `PIN_OLED_CS = -1` dans `config.h`).
- Katana : 3 fils séparés soudés (Tip, Ring, Sleeve), isolés du reste par les optocoupleurs ; ne pas les faire passer dans une nappe partagée avec GND.

### USB

- Port **« USB »** (natif, GPIO 19/20) : USB MIDI vers l'ordinateur. Le relier à l'embase USB-C du panneau arrière.
- Port **« COM »** : téléversement et alimentation de secours. Prévoir un accès pour reflasher sans ouvrir.

# Matériel

Schéma électrique complet : [PDF](schema-electrique.pdf) · [SVG](schema-electrique.svg)

Implantation sur plaque à pastilles 2,54 mm (132 × 66 mm, découpée dans une plaque 15 × 20 cm) : [PDF](fabrication/implantation-plaque.pdf)

![Implantation](fabrication/implantation-plaque.png)

![Schéma électrique](schema-electrique.png)

## Nomenclature

| Qté | Élément | Remarque |
|---|---|---|
| 1 | ESP32-S3-DevKitC-1 N16R8 | 16 Mo flash, 8 Mo PSRAM octale |
| 10 | Footswitch SPST momentané 2 broches « soft touch » | perçage 12 mm (à vérifier) |
| 1 | OLED 2,42" 128×64 SSD1309 (DIYmore) | SPI (configuration d'usine, R4) ; fixation par 4 trous à 67 × 38,5 mm |
| 12 | LED WS2812D-F5 (5 mm, traversante) | 10 au-dessus des switches + 2 témoins USB/BT sous l'écran ; + 12 clips de montage 5 mm |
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
| 10 | Nappes 6 fils 30 cm à connecteur IDC 2 × 3 (5 en stock, 5 à acheter) + 11 embases 2 × 3 | une par switch + LED, voir « Liaisons » |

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

- La chaîne passe par la plaque (voir « Liaisons ») : SW1 → … → SW8 → FN1 → FN2 → témoin USB → témoin BT (ordre défini par `LED_CHAIN_POS` dans `config.h`).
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

### Liaisons : une nappe 6 fils par switch

Chaque position de la façade (switch + LED) a **sa propre nappe 6 fils de 30 cm** (IDC 2 × 3). Le côté plaque s'enfiche sur une embase 2 × 3, le côté façade est coupé et soudé sur le switch et la LED. Les 10 nappes sont identiques et interchangeables.

| Fil (1 = liseré rouge) | Signal | Côté façade |
|---|---|---|
| 1 | SWn (GPIO) | cosse 1 du switch |
| 2 | GND | cosse 2 du switch |
| 3 | +VLED (≈ 4,6 V) | VDD de la LED |
| 4 | GND | GND de la LED |
| 5 | DIN | DIN de la LED (arrivée des données) |
| 6 | DOUT | DOUT de la LED (retour des données vers la plaque) |

- Sur la plaque, le **fil 6 d'une embase rejoint le fil 5 de l'embase suivante** : la chaîne de LEDs est refermée sur la plaque, dans l'ordre SW1 → SW8 → FN1 → FN2. Le fil 5 de la première embase reçoit LED_DATA (GPIO 40 via 330 Ω) ; le fil 6 de la dernière reste libre.
- Un **100 nF soudé directement sur les pattes de chaque LED** (VDD–GND), côté façade.
- Le WS2812 régénère le signal à chaque LED : ~60 cm de nappe entre deux LEDs ne pose pas de problème.

Autres liaisons :

| Liaison | Câble | Remarque |
|---|---|---|
| OLED | 6 fils détachés d'une nappe 12 fils + connecteur IDC 2 × 3 serti : GND, VCC (3V3), SCL, SDA, RES, DC | CS relié à GND sur le module |
| EXP1, EXP2 | câbles 4 fils à connecteur (3 fils utilisés : Tip, Ring = +3V3, Sleeve = GND) | courts : plaque près du panneau arrière |
| KATANA | câble 4 fils à connecteur (Tip, Ring, Sleeve) | isolé du reste par les optocoupleurs |
| Témoins USB / BT | câble 4 fils à connecteur : +VLED, GND, DIN (depuis le DOUT de FN2), entre les 2 LEDs un fil soudé DOUT→DIN | juste au-dessus de la plaque |

Embases sur la plaque : **11 × 2 × 3** (10 switches + OLED) et 3 embases pour les câbles des jacks.

### USB

- Port **« USB »** (natif, GPIO 19/20) : USB MIDI vers l'ordinateur. Le relier à l'embase USB-C du panneau arrière.
- Port **« COM »** : téléversement et alimentation de secours. Prévoir un accès pour reflasher sans ouvrir.

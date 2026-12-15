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
| 1 | OLED 2,42" 128×64 SSD1309 (DIYmore) | SPI (configuration d'usine, R4) ; fixation par 4 trous Ø 3 à 68,5 × 38,7 mm (vis M2,5) |
| 12 | LED WS2812D-F5 (5 mm, traversante, sans collerette) | 10 au-dessus des switches + 2 témoins USB/BT au-dessus de l'écran ; montées sans clip, collées dans des perçages Ø 5 |
| 1 | Assortiment de gaines thermo 2:1 (DELOCK 86264 : Ø 1,5 à 13 mm) | isoler les pattes des LEDs (Ø 1,5) et les raccords |
| 10 | Condensateur 100 nF | découplage, un par LED (assortiment en stock) |
| 1 | Condensateur 470–1000 µF / 10 V | entrée alimentation LEDs |
| 1 | Diode Schottky 1N5817 | abaisse l'alim LEDs à ~4,6 V |
| 1 | Résistance 220 Ω (330 Ω conviendrait aussi) | ligne de données LEDs |
| 3 | Embase jack 6,35 mm stéréo Neutrik NRJ6HM-1 (nez fileté métal, pattes à souder) + 3 écrous NR-JNUT (vendus à part) | 2 expression + 1 Katana ; paroi de 3 mm max. : lamage à la Forstner dans le bois |
| 2 | Résistance 1 kΩ | série entrées expression |
| 2 | Résistance 100 kΩ | rappel à la masse, entrées expression |
| 2 | Condensateur 100 nF | filtrage entrées expression |
| 2 | Optocoupleur PC817 | sortie Katana FOOT CONTROL |
| 2 | Résistance 1 kΩ | LED des optocoupleurs |
| 1 | Rallonge USB-C à embase panneau | vers le port « USB » de la carte |
| 6 | Nappes 6 fils 30 cm à connecteur IDC 2 × 3 (10 en stock) + 6 embases 2 × 3 au pas de 2,54 mm (droites, à détrompeur) | switches A et B, OLED, LEDs, EXP1 + EXP2, KATANA : voir « Liaisons » |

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
| LEDs WS2812 (DIN) | 40 | via 220 Ω |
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

GPIO 40 ── 220 Ω ── DIN LED1 → DOUT LED1 ── DIN LED2 → … (10 LEDs)
```

- La chaîne est câblée sur la façade, en serpentin : USB → BT → FN1 → FN2 → SW1 → SW2 → SW3 → SW4 → SW8 → SW7 → SW6 → SW5 (ordre défini par `LED_CHAIN_POS` dans `config.h`).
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

### Plaque à pastilles

Implantation : [PDF](fabrication/implantation-plaque.pdf) · câblage fil à fil : [PDF](fabrication/implantation-cablage.pdf)

![Câblage de la plaque](fabrication/implantation-cablage.png)

### Liaisons

Toutes les liaisons entre la plaque et le reste du boîtier passent par **6 nappes 6 fils** : côté plaque, elles s'enfichent sur des embases 2 × 3 au pas de 2,54 mm ; à l'autre bout, elles sont coupées et les fils soudés. Le fil n de la nappe correspond à la broche n du connecteur IDC (1, 3, 5 sur une rangée ; 2, 4, 6 sur l'autre ; le fil 1 est repéré, souvent en rouge). Sur la fiche, le triangle moulé est sur la face de l'ergot de détrompage, au bout du fil rouge : la broche 1 est donc dans la rangée côté encoche de l'embase. Sur les plans de la plaque, le triangle rouge ◀ marque la broche 1 de chaque embase (à droite de la rangée côté encoche, encoche vers le haut du plan) et la flèche indique le sens de sortie de la nappe. Les câbles 4 fils à connecteur JST de 2 mm ne sont pas utilisés : ils ne vont pas sur une plaque au pas de 2,54 mm.

| Nappe | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| SW A | SW5 | GND | SW1 | SW2 | FN1 | FN2 |
| SW B | SW8 | GND | SW6 | SW7 | SW3 | SW4 |
| OLED | RES | DC | SCL | SDA | GND | VCC (3V3) |
| LEDS | GND | GND | +VLED | +VLED | DIN | — |
| EXP | EXP2 Ring (3V3) | EXP1 Ring (3V3) | EXP2 Sleeve (GND) | EXP1 Sleeve (GND) | EXP2 Tip | EXP1 Tip |
| KATANA | — | Ring | — | Sleeve | — | Tip |

- **LEDS** : l'alimentation et la masse sont doublées (deux fils chacune, reliés sur la plaque et sur la première LED) pour limiter la chute de tension dans la nappe fine.
- **EXP** : une seule nappe pour les deux pédales. Fils impairs vers EXP2, fils pairs vers EXP1. Les deux GND sont reliés sur la plaque, les deux 3V3 aussi.
- **KATANA** : nappe à part, isolée du reste par les optocoupleurs (ses fils ne touchent ni la masse ni le 3V3 du pédalier). Les fils 1, 3 et 5 sont coupés court et isolés aux deux bouts.

**Nappe LEDs, côté façade** : DIN → DIN du témoin USB ; les deux +VLED → VDD de la première LED ; les deux GND → GND de la première LED.

Chaîne sur la façade (fil 3 conducteurs : +VLED, GND, DOUT → DIN suivant, ≈ 75 cm au total) :
**USB → BT → FN1 → FN2 → SW1 → SW2 → SW3 → SW4 → SW8 → SW7 → SW6 → SW5.**

**Nappes switches** : un fil par switch (voir le tableau ci-dessus, GPIO dans le tableau « Brochage »), fil 2 = masse commune.

- Sur chaque switch : une cosse vers son fil de nappe, l'autre sur le **bus de masse** de la façade (un fil nu ou isolé qui passe de switch en switch). Chaque nappe ramène ce GND à la plaque.
- La nappe B va le plus loin (SW8, ≈ 22 cm de la plaque) : séparer les fils en éventail sur les derniers centimètres.
- Un **100 nF soudé directement sur les pattes de chaque LED** (VDD–GND), côté façade.
- **Brochage des WS2812D-F5 reçues** (plan du vendeur) : **1 = DOUT, 2 = VDD, 3 = GND, 4 = DIN**. Beaucoup de WS2812 5 mm commencent par DIN : repérer la broche 1 avant de souder.
- Pattes espacées d'environ 1,25 mm : une gaine thermo Ø 1,5 sur chaque soudure.
- **Tester la chaîne au fur et à mesure du soudage** : une LED morte ou une soudure ratée éteint toutes celles qui suivent.

- **OLED** : broches du module coupées à 2–3 mm, nappe 6 fils soudée dessus à plat (fiche IDC côté plaque seulement) ; CS relié à GND sur le module.
- **Jacks** : nappes EXP et KATANA courtes, la plaque est près du panneau arrière.

Embases sur la plaque : **6 × 2 × 3** (KATANA, EXP, LEDS, OLED, switches A, switches B).

### USB

- Port **« USB »** (natif, GPIO 19/20) : USB MIDI vers l'ordinateur. Le relier à l'embase USB-C du panneau arrière.
- Port **« COM »** : téléversement et alimentation de secours. Prévoir un accès pour reflasher sans ouvrir.

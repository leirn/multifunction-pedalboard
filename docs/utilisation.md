# Utilisation

## Écran

L'OLED affiche en gros la dernière action (lisible depuis la position debout), la banque en haut, l'état des 10 switches en bas (deux rangées, comme sur le pédalier) et le dernier message MIDI.
Après 5 minutes sans appui, la luminosité baisse pour éviter le marquage ; n'importe quel switch la rétablit.

## Menu de démarrage

À la mise sous tension, l'écran affiche les modes et les LEDs de SW1 à SW3 s'allument :

| Switch | Mode |
|---|---|
| SW1 | USB MIDI + Bluetooth |
| SW2 | Katana |
| SW3 | Calibration des pédales d'expression |

**SW10 maintenu 3 s** : retour au menu depuis n'importe quel mode (le pédalier redémarre).

## Mode USB MIDI + Bluetooth

Le pédalier apparaît comme **« Pedalier S3 »** en USB MIDI et en Bluetooth MIDI. Les messages partent sur les deux en même temps.

- Sur macOS, le Bluetooth MIDI s'appaire depuis *Configuration audio et MIDI > Fenêtre MIDI > Configuration Bluetooth*.
- Sous Windows, le Bluetooth MIDI est mal pris en charge : utiliser l'USB.

### Banques

**SW10 maintenu 0,6 s** : banque suivante. SW10 en appui court déclenche son action normale (au relâchement).

| Banque | SW1–SW5 (rangée avant) | SW6–SW10 (rangée arrière) |
|---|---|---|
| RACKSPACES | PC 0–4 (Metallica, Bodom, Gary Moore, Green Day, GNR) | PC 5–9 (Pink Floyd, Ozzy, Pantera, Steve Vai, Van Halen) |
| DUO | Guitare 1 : Clean / Sat / Solo (CC20–22, exclusifs), Boost (CC23), FX (CC24) | Guitare 2 : CC30–32, Boost CC33, FX CC34 |
| EFFETS | Delay, Reverb, Chorus (CC40–42), Tap (CC43, momentané), Wah (CC44) | CC45–49 |

Les banques se modifient dans `firmware/pedalboard/banks.h`.

Types d'action et couleur des LEDs / cases :

| Type | Couleur | Comportement |
|---|---|---|
| `PC` | bleu | Program Change, un seul actif dans la banque |
| `CC_TOGGLE` | vert | 127 / 0 à chaque appui |
| `CC_RADIO` | orange | 127 sur ce switch, 0 sur les autres du même groupe |
| `CC_MOMENT` | violet | 127 à l'appui, 0 au relâchement (pas sur SW10) |

### Gig Performer

- Rackspaces : activer la réponse aux Program Change sur l'entrée MIDI « Pedalier S3 » ; PC 0 = premier rackspace.
- Widgets : clic droit sur un widget > *MIDI Learn*, puis appuyer sur le switch.

### Pédales d'expression

EXP 1 envoie **CC11**, EXP 2 **CC7**, canal 1 (modifiable dans `config.h`). Une pédale non calibrée n'envoie rien.

## Mode Katana

Le pédalier se comporte comme un footswitch Boss FS-6/FS-7 en mode FS-5L, branché sur la prise **FOOT CONTROL** avec un câble jack stéréo.

| Switch | Action |
|---|---|
| SW1 | bascule BANK A / BANK B |
| SW2 | bascule CH1 / CH2 |
| SW6 – SW9 | sélection directe A-CH1, A-CH2, B-CH1, B-CH2 |

L'ampli ne renvoie pas son état. Le pédalier suppose **BANK A / CH1 au démarrage** ; si l'affichage et l'ampli ne correspondent plus, utiliser SW1 / SW2 pour les remettre d'accord.

## Calibration des pédales d'expression

1. Choisir SW3 au démarrage.
2. Amener chaque pédale branchée en butée basse puis en butée haute.
3. **SW1** enregistre, **SW10** annule. Une pédale dont la course n'a pas été parcourue (ou absente) est désactivée.

La calibration est conservée en flash.

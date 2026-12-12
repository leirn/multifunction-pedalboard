# Utilisation

## Écran

L'OLED affiche en gros la dernière action (lisible depuis la position debout), la banque en haut, l'état des 8 switches du bloc en bas (deux rangées, comme sur le pédalier) et le dernier message MIDI.
Après 5 minutes sans appui, la luminosité baisse pour éviter le marquage ; n'importe quel switch la rétablit.

## Démarrage

Au démarrage, l'écran affiche « Benji's pedalboard » et la version du firmware pendant 2 s, puis le menu.

![Écran de démarrage](splash-ecran.png)

L'image est générée par [`sources/splash.py`](sources/splash.py), qui produit aussi `firmware/pedalboard/splash.h`.

## Témoins sous l'écran

| Mode | Témoin 1 (USB) | Témoin 2 (BT) |
|---|---|---|
| Menu, calibration | éteint | éteint |
| USB MIDI + BT | vert = PC connecté, rouge = non connecté | bleu = appareil Bluetooth appairé |
| Katana | orange faible = liaison jack, flash vif à chaque impulsion envoyée à l'ampli | éteint |

## Menu de démarrage

À la mise sous tension, l'écran affiche les modes :

- **FN1** fait défiler, **FN2** valide ;
- raccourcis directs : **SW1** USB MIDI + Bluetooth, **SW2** Katana, **SW3** Calibration.

**FN2 maintenu 3 s** : retour au menu depuis n'importe quel mode (le pédalier redémarre).

## Mode USB MIDI + Bluetooth

Le pédalier apparaît comme **« Pedalier S3 »** en USB MIDI et en Bluetooth MIDI. Les messages partent sur les deux en même temps.

- Sur macOS, le Bluetooth MIDI s'appaire depuis *Configuration audio et MIDI > Fenêtre MIDI > Configuration Bluetooth*.
- Sous Windows, le Bluetooth MIDI est mal pris en charge : utiliser l'USB.

### Banques

- **FN1** : bascule entre la **page A** (banques normales) et la **page B** (8 switches de plus, par défaut le looper). LED de FN1 : blanc atténué en page A, **orange vif en page B** ; le titre de l'écran commence par « B: ».
- **FN2 appui court** : banque suivante, **FN2 maintenu 0,6 s** : banque précédente (dans la page en cours). Maintenu 3 s : retour au menu.
- En changeant de page ou de banque, un CC momentané encore enfoncé est relâché (envoi de 0).

On dispose ainsi de 16 switches sans changer de banque : par exemple les rigs en page A et le looper en page B, un seul appui sur FN1 pour passer de l'un à l'autre.

Page A — les 8 switches du bloc d'action agissent selon la banque :

| Banque | SW1–SW4 (rangée avant) | SW5–SW8 (rangée arrière) |
|---|---|---|
| RIGS 1 | PC 0–3 : Metallica, Bodom, Gary Moore, Green Day | PC 4–7 : GNR, Pink Floyd, Ozzy, Pantera |
| RIGS 2 | PC 8–11 : Steve Vai, Van Halen, libres | PC 12–15 : libres |
| DUO | Guitare 1 : Clean / Sat / Solo (CC20–22, exclusifs), Boost (CC23) | Guitare 2 : CC30–32, Boost CC33 |
| EFFETS | Delay, Reverb, Chorus (CC40–42), Tap (CC43, momentané) | Wah, Octave, Looper, Mute (CC44–47) |

Page B (canal MIDI 2, pour la séparer facilement dans Gig Performer) :

| Banque | SW1–SW4 (rangée avant) | SW5–SW8 (rangée arrière) |
|---|---|---|
| LOOPER | Rec, Play, Stop, Undo (CC60–63, momentanés) | Piste 1–3 (CC64–66, exclusifs), Clear (CC67, momentané) |

Les banques des deux pages se modifient dans `firmware/pedalboard/banks.h` (`BANKS` et `BANKS_B`).

Types d'action et couleur des LEDs / cases :

| Type | Couleur | Comportement |
|---|---|---|
| `PC` | bleu | Program Change, un seul actif dans la banque |
| `CC_TOGGLE` | vert | 127 / 0 à chaque appui |
| `CC_RADIO` | orange | 127 sur ce switch, 0 sur les autres du même groupe |
| `CC_MOMENT` | violet | 127 à l'appui, 0 au relâchement |

La LED de FN2 reste en blanc atténué ; celle de FN1 indique la page.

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
| SW5 – SW8 | sélection directe A-CH1, A-CH2, B-CH1, B-CH2 |

L'ampli ne renvoie pas son état. Le pédalier suppose **BANK A / CH1 au démarrage** ; si l'affichage et l'ampli ne correspondent plus, utiliser SW1 / SW2 pour les remettre d'accord.

## Calibration des pédales d'expression

1. Choisir SW3 au démarrage.
2. Amener chaque pédale branchée en butée basse puis en butée haute.
3. **FN2** enregistre (« sauver »), **FN1** annule. Une pédale dont la course n'a pas été parcourue (ou absente) est désactivée.

La calibration est conservée en flash.

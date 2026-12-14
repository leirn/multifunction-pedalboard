# Benji's Pedalboard — Manuel d'utilisation

<p align="center"><img src="img/ecrans/splash.png" width="420"></p>

Ce manuel décrit l'utilisation du pédalier avec le firmware **v0.9.1**.

Toutes les vues d'écran sont produites par le code d'affichage du firmware lui-même, compilé sur ordinateur (`tools/ecran`). Elles sont donc identiques, pixel pour pixel, à ce qu'affiche l'écran OLED. Pour les régénérer après une modification : `python3 docs/manuel/src/build.py`.

**Conventions.** Les noms des footswitches et des prises sont en gras : **FN1**, **SW5**, **EXP 1**. Les textes de l'écran sont écrits tels qu'affichés : `B:LOOPER`. Un *appui* est un appui bref ; un appui *maintenu* précise toujours sa durée.

## Sommaire

1. [Présentation](#1-présentation)
2. [Mise en route](#2-mise-en-route)
3. [Mode USB MIDI + Bluetooth](#3-mode-usb-midi--bluetooth)
4. [Mode Katana](#4-mode-katana)
5. [Calibration des pédales d'expression](#5-calibration-des-pédales-dexpression)
6. [Gig Performer](#6-gig-performer)
7. [Personnalisation et mise à jour](#7-personnalisation-et-mise-à-jour)
8. [Annexes](#8-annexes) : caractéristiques, messages MIDI, dépannage, aide-mémoire

---

## 1. Présentation

### 1.1 Le pédalier

Le pédalier a dix footswitches. Il ne traite pas le son : il envoie des ordres. Selon le mode choisi au démarrage, il pilote un logiciel MIDI (Gig Performer, un séquenceur, une application iPad) par USB ou en Bluetooth, ou commande un ampli Boss Katana par sa prise FOOT CONTROL.

On peut y brancher deux pédales d'expression du commerce, dont la course est convertie en messages MIDI. Un écran et douze LEDs indiquent en permanence l'état du pédalier, lisibles debout.

| Mode | Usage |
|---|---|
| **USB MIDI + BT** | Program Change et Control Change vers un ordinateur ou une tablette, en USB et en Bluetooth à la fois. 16 switches grâce aux pages A et B, banques configurables. |
| **KATANA** | Remplace un footswitch Boss FS-6 / FS-7 sur la prise FOOT CONTROL de l'ampli : banques A/B et canaux 1/2. |
| **CALIBRATION** | Mesure la course des pédales d'expression et l'enregistre. |

### 1.2 Façade

L'écran et les deux touches de fonction **FN1** et **FN2** sont à gauche. Le bloc d'action de huit footswitches est à droite, sur deux rangées de quatre.

<p align="center"><img src="img/facade-reperes.png" width="720"></p>
<p align="center"><i>Figure 1-1 — Façade (mode MIDI, rig FLOYD sélectionné)</i></p>

1. **Écran OLED** 2,42" : mode, banque, dernière action, état des switches.
2. **Témoin USB** : état de la liaison USB, ou de la liaison avec le Katana.
3. **Témoin BT** : appareil Bluetooth connecté.
4. **FN1** : dans les menus, faire défiler. En mode MIDI, basculer entre page A et page B.
5. **FN2** : dans les menus, valider. En mode MIDI, banque suivante ; maintenu 0,6 s, banque précédente. Maintenu 3 s : retour au menu de démarrage, dans tous les modes.
6. **LED d'état** : une au-dessus de chaque footswitch. Sa couleur indique le type d'action, son intensité son état.
7. **Rangée avant du bloc d'action** : **SW1** à **SW4**, de gauche à droite.
8. **Rangée arrière du bloc d'action** : **SW5** à **SW8**, de gauche à droite.

### 1.3 Panneau arrière

<p align="center"><img src="img/panneau-arriere.png" width="720"></p>
<p align="center"><i>Figure 1-2 — Panneau arrière, vu de l'arrière</i></p>

1. **COM** (USB-C) : alimentation par un chargeur USB, mise à jour du firmware.
2. **USB** (USB-C) : liaison USB MIDI avec l'ordinateur ; alimente aussi le pédalier.
3. **EXP 1** (jack 6,35 stéréo) : pédale d'expression 1.
4. **EXP 2** (jack 6,35 stéréo) : pédale d'expression 2.
5. **KATANA** (jack 6,35 stéréo) : vers la prise FOOT CONTROL du Boss Katana.

> [!NOTE]
> La prise KATANA est isolée électriquement du pédalier par deux optocoupleurs : pas de boucle de masse avec l'ampli.

### 1.4 Écran et LEDs

**Écran.** L'écran de 128 × 64 points affiche le menu de démarrage, puis l'écran propre à chaque mode. Après cinq minutes sans appui, sa luminosité baisse pour éviter le marquage ; le premier appui la rétablit.

**LEDs des footswitches.** Chaque LED a deux intensités : **faible** quand l'action est disponible mais inactive, **vive** quand elle est active (rig sélectionné, effet enclenché). Une LED éteinte signale un switch sans fonction dans le mode en cours.

| Couleur | Mode MIDI | Mode Katana |
|---|---|---|
| 🔵 Bleu | Program Change (rig, preset) | Bascules BANK et CH |
| 🟢 Vert | CC bascule (effet marche / arrêt) | — |
| 🟠 Orange | CC exclusif (un seul actif par groupe) | Sélection directe A1…B2 |
| 🟣 Violet | CC momentané (actif tant que le switch est enfoncé) | — |
| ⚪ Blanc | FN1 en page A, FN2 | FN2 |
| 🟠 Orange vif sur FN1 | Page B active | — |

**Témoins au-dessus de l'écran.**

| Mode | Témoin USB | Témoin BT |
|---|---|---|
| Menu, calibration | éteint | éteint |
| USB MIDI + BT | 🟢 vert : ordinateur connecté<br>🔴 rouge : pas de liaison USB | 🔵 bleu : appareil connecté<br>éteint : aucun |
| Katana | 🟠 orange faible, flash vif à chaque ordre envoyé | éteint |

---

## 2. Mise en route

### 2.1 Alimentation

Le pédalier n'a ni pile ni interrupteur : il démarre dès qu'une de ses prises USB-C est alimentée. Il consomme moins de 300 mA, ce que fournit n'importe quel port USB d'ordinateur.

| Utilisation | Brancher sur |
|---|---|
| Avec un ordinateur (mode MIDI) | **USB**, vers l'ordinateur : un seul câble pour l'alimentation et le MIDI |
| Bluetooth seul, ou mode Katana | **COM**, vers un chargeur USB-C 5 V ou une batterie externe |
| Mise à jour du firmware | **COM**, vers l'ordinateur (voir section 7) |

> [!NOTE]
> Les deux prises peuvent être branchées en même temps, par exemple un chargeur sur COM et l'ordinateur sur USB.

### 2.2 Démarrage

À la mise sous tension, l'écran d'accueil s'affiche deux secondes, avec la version du firmware en bas à droite (voir l'image en tête de ce manuel). Le menu de démarrage apparaît ensuite.

### 2.3 Menu de démarrage

Le mode en surbrillance est celui que lance **FN2**. Les LEDs de **SW1** à **SW3** prennent la couleur du mode qu'elles lancent, en intensité vive pour le mode sélectionné.

<p align="center"><img src="img/ecran-menu.png" width="640"></p>
<p align="center"><i>Figure 2-1 — Menu de démarrage</i></p>

**Choisir un mode avec FN1 et FN2 :**

1. Appuyer sur **FN1** pour faire défiler les modes.
2. Appuyer brièvement sur **FN2** pour lancer le mode en surbrillance.

**Choisir un mode directement :**

1. Appuyer sur **SW1** (USB MIDI + BT), **SW2** (Katana) ou **SW3** (Calibration). Le mode démarre aussitôt.

<p align="center"><img src="img/facade-menu.png" width="560"></p>
<p align="center"><i>Figure 2-2 — Façade au menu de démarrage</i></p>

<table><tr>
<td><img src="img/ecrans/menu-2.png" width="300"></td>
<td><img src="img/ecrans/menu-3.png" width="300"></td>
</tr></table>
<p align="center"><i>Figure 2-3 — Après un et deux appuis sur FN1</i></p>

### 2.4 Retour au menu et veille

**Revenir au menu de démarrage :**

1. Maintenir **FN2** enfoncé 3 secondes, quel que soit le mode.
2. Le pédalier redémarre : écran d'accueil, puis menu.

> [!NOTE]
> Le retour au menu passe par un redémarrage, car la liaison USB ne peut pas changer de nature à chaud. L'ordinateur voit le pédalier se déconnecter puis se reconnecter.

> [!NOTE]
> En mode MIDI, maintenir **FN2** passe d'abord à la banque précédente (à 0,6 s) avant le redémarrage (à 3 s). C'est sans conséquence, puisque le pédalier redémarre.

---

## 3. Mode USB MIDI + Bluetooth

### 3.1 Connexion

Dans ce mode, le pédalier est un périphérique MIDI standard nommé **« Benji's pedalboard »**, sans pilote à installer. Chaque message part à la fois sur l'USB et sur le Bluetooth : il n'y a rien à choisir.

**USB.** Relier la prise **USB** à l'ordinateur (sur iPad, câble USB-C vers USB-C). Le pédalier apparaît dans les entrées MIDI du logiciel et le témoin USB passe au vert.

**Bluetooth.** Le pédalier est visible en Bluetooth MIDI dès que le mode est lancé. L'appairage ne se fait pas dans les réglages Bluetooth généraux, mais depuis l'outil MIDI du système ou de l'application.

**Appairer avec un Mac :**

1. Ouvrir **Configuration audio et MIDI**, puis **Fenêtre > Afficher la fenêtre MIDI**.
2. Cliquer sur l'icône **Bluetooth** de la barre d'outils.
3. Cliquer sur **Se connecter** en face de « Benji's pedalboard ». Le témoin BT s'allume en bleu.

**Appairer avec un iPad :**

1. Lancer le mode USB MIDI + BT sur le pédalier.
2. Dans l'application musicale, ouvrir ses réglages MIDI et choisir **Bluetooth MIDI**.
3. Toucher « Benji's pedalboard ». Le témoin BT s'allume en bleu.

> [!NOTE]
> Windows prend mal en charge le Bluetooth MIDI : sous Windows, utiliser l'USB.

### 3.2 Écran d'état

L'écran est fait pour être lu de loin : la dernière action occupe le centre en grand. Dessous, deux rangées de quatre cases reproduisent la disposition du bloc d'action ; une case pleine signale un switch actif.

<p align="center"><img src="img/ecran-etat.png" width="720"></p>
<p align="center"><i>Figure 3-1 — Écran d'état du mode MIDI</i></p>

Après un changement de banque, la grande zone affiche `---` jusqu'à la prochaine action. `USB` et `BT`, en haut à droite, n'apparaissent que si la liaison correspondante est établie.

<table><tr>
<td><img src="img/ecrans/pc-rigs2-vide.png" width="300"></td>
<td><img src="img/ecrans/pc-bt-seul.png" width="300"></td>
</tr></table>
<p align="center"><i>Figure 3-2 — Après un changement de banque (à gauche) ; liaison Bluetooth seule (à droite)</i></p>

### 3.3 Pages et banques

Les huit switches du bloc d'action changent de rôle selon la **banque** en cours. Les banques sont réparties sur deux **pages** :

- **page A** : les banques de jeu (rigs, sons, effets) ;
- **page B** : des banques toujours à portée de pied, quel que soit le son en cours. Par défaut, le looper.

On dispose ainsi de seize switches sans changer de banque. Chaque page mémorise sa banque : en y revenant, on retrouve celle qu'on avait laissée. La page B utilise le canal MIDI 2, ce qui permet au logiciel de distinguer ses commandes de celles de la page A.

<p align="center"><img src="img/facade-pagea.png" width="560"></p>
<p align="center"><i>Figure 3-3 — Page A, banque RIGS 1 : rig METAL actif</i></p>

**Basculer entre page A et page B :**

1. Appuyer sur **FN1**.
2. En page B, la LED de **FN1** passe à l'orange vif et le titre de l'écran commence par `B:`.
3. Appuyer de nouveau sur **FN1** pour revenir à la page A.

<p align="center"><img src="img/facade-pageb.png" width="560"></p>
<p align="center"><i>Figure 3-4 — Page B, banque LOOPER : enregistrement en cours sur la piste 1</i></p>

**Changer de banque dans la page en cours :**

1. Appuyer brièvement sur **FN2** : banque suivante. Après la dernière, on revient à la première.
2. Maintenir **FN2** 0,6 seconde : banque précédente.

> [!NOTE]
> Si un switch momentané (REC, TAP…) est encore enfoncé au moment d'un changement de page ou de banque, le pédalier envoie son relâchement : aucune commande ne reste bloquée dans le logiciel.

### 3.4 Types d'action

Chaque switch d'une banque a l'un de ces quatre comportements, que la couleur de sa LED indique :

| Type | LED | À l'appui | Au relâchement |
|---|---|---|---|
| **Program Change** | 🔵 bleu | PC n ; ce switch devient le seul actif parmi les PC de la banque | — |
| **CC bascule** | 🟢 vert | CC = 127 puis 0, en alternance | — |
| **CC exclusif** | 🟠 orange | CC = 127 ; les autres switches du même groupe passent à 0 | — |
| **CC momentané** | 🟣 violet | CC = 127 | CC = 0 |

<p align="center"><img src="img/facade-effets.png" width="560"></p>
<p align="center"><i>Figure 3-5 — Banque EFFETS : delay, reverb et looper enclenchés</i></p>

### 3.5 Banques d'origine

Les banques livrées avec le firmware se modifient librement (section 7).

**Page A** (canal MIDI 1) :

| Banque | SW1 – SW4 (rangée avant) | SW5 – SW8 (rangée arrière) |
|---|---|---|
| **RIGS 1** | PC 0 à 3 : METAL, BODOM, MOORE, GREEN | PC 4 à 7 : GNR, FLOYD, OZZY, PANTRA |
| **RIGS 2** | PC 8 à 11 : VAI, VHALEN, libres | PC 12 à 15 : libres |
| **DUO** | Guitare 1 : clean, saturé, solo (CC 20 à 22, exclusifs), boost (CC 23) | Guitare 2 : CC 30 à 32 (exclusifs), boost (CC 33) |
| **EFFETS** | Delay, reverb, chorus (CC 40 à 42), tap tempo (CC 43, momentané) | Wah, octave, looper, mute (CC 44 à 47) |

**Page B** (canal MIDI 2) :

| Banque | SW1 – SW4 (rangée avant) | SW5 – SW8 (rangée arrière) |
|---|---|---|
| **LOOPER** | REC, PLAY, STOP, UNDO (CC 60 à 63, momentanés) | Pistes 1 à 3 (CC 64 à 66, exclusives), CLEAR (CC 67, momentané) |

<table><tr>
<td><img src="img/ecrans/pc-duo.png" width="300"></td>
<td><img src="img/ecrans/pc-pageb.png" width="300"></td>
</tr></table>
<p align="center"><i>Figure 3-6 — Banque DUO (à gauche) ; page B, piste 2 (à droite)</i></p>

### 3.6 Pédales d'expression

Les pédales branchées sur **EXP 1** et **EXP 2** envoient leur position en continu, de 0 à 127, sur le canal 1, dans les deux pages et toutes les banques :

| Prise | Message | Usage courant |
|---|---|---|
| **EXP 1** | CC 11 | Expression, wah |
| **EXP 2** | CC 7 | Volume |

Les extrémités de la course sont légèrement élargies, pour que les butées donnent sûrement 0 et 127.

<p align="center"><img src="img/ecrans/pc-exp.png" width="380"></p>
<p align="center"><i>Figure 3-7 — Mouvement de la pédale EXP 1 : le dernier message s'affiche en bas</i></p>

> [!IMPORTANT]
> Une pédale non calibrée n'envoie rien. Calibrer chaque pédale une fois, à sa première utilisation (section 5). Utiliser des pédales à jack stéréo (TRS).

---

## 4. Mode Katana

### 4.1 Principe et branchement

En mode Katana, le pédalier se comporte comme un footswitch double Boss FS-6 ou FS-7 : il ferme brièvement l'un ou l'autre des deux contacts de la prise FOOT CONTROL, comme un appui sur le footswitch d'origine.

**Brancher le Katana :**

1. Relier la prise **KATANA** du pédalier à la prise **FOOT CONTROL** de l'ampli, avec un câble jack 6,35 **stéréo** (TRS).
2. Alimenter le pédalier par la prise **COM** (chargeur USB ou batterie).
3. Au menu de démarrage, appuyer sur **SW2**.

> [!WARNING]
> Un câble mono (TS) ne transmet qu'un des deux contacts : les changements de canal ne fonctionneraient pas.

### 4.2 Commandes

<p align="center"><img src="img/facade-katana.png" width="560"></p>
<p align="center"><i>Figure 4-1 — Façade en mode Katana : banque A, canal 1</i></p>

| Switch | Action |
|---|---|
| **SW1** | Bascule BANK A / BANK B |
| **SW2** | Bascule CH 1 / CH 2 |
| **SW3**, **SW4** | Sans fonction (LED éteinte) |
| **SW5** à **SW8** | Sélection directe : A1, A2, B1, B2 |
| **FN2** maintenu 3 s | Retour au menu de démarrage |

L'écran affiche en grand la combinaison banque / canal en cours. Le témoin USB, orange faible, flashe en orange vif à chaque ordre envoyé à l'ampli : c'est la confirmation qu'une impulsion est partie.

<table><tr>
<td><img src="img/ecrans/katana-a1.png" width="300"></td>
<td><img src="img/ecrans/katana-b2.png" width="300"></td>
</tr></table>
<p align="center"><i>Figure 4-2 — Écran du mode Katana : A1 (à gauche), B2 (à droite)</i></p>

Pour une sélection directe, le pédalier envoie autant d'impulsions que nécessaire, l'une après l'autre : passer de A1 à B2 en demande deux. Elles sont espacées de quelques dizaines de millisecondes, le changement reste instantané à l'oreille.

### 4.3 Synchronisation avec l'ampli

La prise FOOT CONTROL ne renvoie aucune information : le pédalier ne connaît pas l'état réel de l'ampli. Il suppose **BANK A, CH 1** au démarrage, puis suit ses propres ordres. Si l'ampli a été manipulé directement, l'écran et l'ampli peuvent ne plus correspondre.

**Remettre l'écran et l'ampli d'accord :**

1. Si la banque de l'ampli ne correspond pas à l'écran, appuyer sur **SW1**.
2. Si le canal ne correspond pas, appuyer sur **SW2**.
3. Les sélections directes **SW5** à **SW8** fonctionnent de nouveau normalement.

> [!NOTE]
> Le pilotage du Katana par USB, qui permettra de connaître son état réel et d'accéder à ses effets, est prévu dans une version ultérieure ([issue #1](https://github.com/leirn/multifunction-pedalboard/issues/1)).

---

## 5. Calibration des pédales d'expression

Toutes les pédales d'expression n'ont pas la même course électrique : certaines n'utilisent qu'une partie de leur potentiomètre. La calibration enregistre les butées réelles de chaque pédale, pour que la course complète donne exactement 0 à 127. Elle est conservée hors tension ; il suffit de la refaire quand on change de pédale.

<p align="center"><img src="img/ecran-calib.png" width="720"></p>
<p align="center"><i>Figure 5-1 — Écran de calibration : EXP 1 calibrée, EXP 2 en cours</i></p>

**Calibrer les pédales d'expression :**

1. Brancher les pédales sur **EXP 1** et/ou **EXP 2**, puis mettre le pédalier sous tension.
2. Au menu de démarrage, appuyer sur **SW3**. Les LEDs de **FN1** (rouge) et **FN2** (vert) s'allument.
3. Amener chaque pédale en butée basse, puis en butée haute. La zone hachurée s'étend à mesure que la course est parcourue.
4. Vérifier que `OK` s'affiche en face de chaque pédale branchée.
5. Appuyer sur **FN2** pour enregistrer, ou sur **FN1** pour annuler et garder l'ancienne calibration. Le pédalier revient au menu.

<p align="center"><img src="img/facade-calib.png" width="560"></p>
<p align="center"><i>Figure 5-2 — Façade en calibration</i></p>

> [!NOTE]
> Une pédale dont la course n'a pas été parcourue, ou est trop courte (`--`), est désactivée à l'enregistrement : elle n'enverra rien. C'est aussi le cas d'une prise sans pédale.

<p align="center"><img src="img/ecrans/calib-debut.png" width="380"></p>
<p align="center"><i>Figure 5-3 — À l'entrée en calibration, avant tout mouvement</i></p>

---

## 6. Gig Performer

Le pédalier fonctionne avec tout logiciel MIDI ; cette section prend l'exemple de Gig Performer, pour lequel les banques d'origine ont été conçues. Le principe reste le même ailleurs : Program Change pour changer de son, Control Change pour les commandes.

### 6.1 Rackspaces : Program Change

Les switches bleus des banques RIGS envoient un Program Change. Gig Performer y répond en changeant de rackspace : PC 0 sélectionne le premier rackspace, PC 1 le deuxième, et ainsi de suite.

**Activer le changement de rackspace :**

1. Dans les options MIDI de Gig Performer, vérifier que l'entrée « Benji's pedalboard » est active.
2. Activer le changement de rackspace par Program Change pour cette entrée.
3. Ranger les rackspaces dans l'ordre des switches : METAL en premier (PC 0), BODOM ensuite (PC 1)…

### 6.2 Widgets : MIDI Learn

Les switches verts, orange et violets envoient des Control Change, qu'on associe aux widgets d'un rackspace par apprentissage.

**Associer un switch à un widget :**

1. Passer en mode édition du panneau et sélectionner le widget.
2. Dans l'onglet **MIDI** du widget, cliquer sur **Learn**.
3. Appuyer sur le switch du pédalier : le numéro de CC et le canal s'affichent.
4. Régler le widget en bouton à bascule pour un switch vert, en bouton momentané pour un switch violet.

> [!NOTE]
> Les commandes de la page B arrivent sur le canal 2. Un même numéro de CC peut donc piloter deux widgets différents selon la page, à condition de tenir compte du canal.

### 6.3 Looper et pédales

Les switches de la banque LOOPER (page B) s'associent de la même façon aux commandes du looper. Les pédales d'expression aussi : déplacer la pédale pendant l'apprentissage. Pour une pédale de volume, associer CC 7 (EXP 2) au widget de volume ; pour une wah, CC 11 (EXP 1) au paramètre de la wah.

La ligne du bas de l'écran aide au réglage : elle affiche chaque message envoyé, avec son numéro et son canal.

---

## 7. Personnalisation et mise à jour

### 7.1 Modifier les banques

Les banques sont décrites dans [`firmware/pedalboard/banks.h`](../../firmware/pedalboard/banks.h) : `BANKS` pour la page A, `BANKS_B` pour la page B. Chaque banque a un nom (affiché en titre), un canal MIDI et huit switches, dans l'ordre SW1 à SW8.

```cpp
{ "EFFETS", 1, {
  {CC_TOGGLE, 40, 0, "DELAY"},  {CC_TOGGLE, 41, 0, "REVERB"},
  {CC_TOGGLE, 42, 0, "CHORUS"}, {CC_MOMENT, 43, 0, "TAP"},
  {CC_TOGGLE, 44, 0, "WAH"},    {CC_TOGGLE, 45, 0, "OCTAVE"},
  {CC_TOGGLE, 46, 0, "LOOPER"}, {CC_TOGGLE, 47, 0, "MUTE"} }},
```

| Champ | Valeurs |
|---|---|
| Type | `PC`, `CC_TOGGLE`, `CC_RADIO`, `CC_MOMENT` |
| Numéro | 0 à 127 (programme ou contrôleur) |
| Groupe | pour `CC_RADIO` : switches exclusifs entre eux ; sinon 0 |
| Libellé | 6 caractères au plus, affiché en grand à l'appui |

Le nombre de banques par page est libre : **FN2** les fait toutes défiler.

### 7.2 Autres réglages

Le fichier [`config.h`](../../firmware/pedalboard/config.h) regroupe les autres réglages :

| Réglage | Valeur d'origine | Rôle |
|---|---|---|
| `DEVICE_NAME` | Benji's pedalboard | Nom USB et Bluetooth |
| `EXP_CC`, `EXP_CHANNEL` | 11 et 7, canal 1 | Messages des pédales d'expression |
| `LONG_PRESS_MS` | 600 ms | Appui long de FN2 (banque précédente) |
| `MENU_HOLD_MS` | 3000 ms | Maintien de FN2 pour revenir au menu |
| `SPLASH_MS` | 2000 ms | Durée de l'écran d'accueil |
| `LED_LEVEL_ON`, `LED_LEVEL_OFF` | 90 et 8 | Intensités vive et faible des LEDs |
| `OLED_DIM_AFTER_MS` | 5 min | Délai avant la baisse de luminosité de l'écran |

### 7.3 Mettre à jour le firmware

Le firmware se compile avec l'Arduino IDE 2 et le core ESP32 version 4 d'Espressif, avec les bibliothèques *U8g2* et *Adafruit NeoPixel*.

| Réglage de l'Arduino IDE | Valeur |
|---|---|
| Carte | ESP32S3 Dev Module |
| USB Mode | USB-OTG (TinyUSB) |
| USB CDC On Boot | Disabled |
| Flash Size / PSRAM | 16 MB / OPI PSRAM |

**Charger un nouveau firmware :**

1. Relier la prise **COM** du pédalier à l'ordinateur.
2. Ouvrir `firmware/pedalboard/pedalboard.ino` et choisir le port série du pédalier.
3. Cliquer sur **Téléverser**. Le pédalier redémarre sur le nouveau firmware.
4. Vérifier la version sur l'écran d'accueil ou en haut du menu de démarrage.

> [!WARNING]
> Le téléversement ne fonctionne que par la prise **COM** ; la prise **USB** est réservée au MIDI.

> [!TIP]
> Chaque modification publiée sur GitHub est compilée automatiquement : une erreur dans `banks.h` est signalée avant même le téléversement.

---

## 8. Annexes

### A. Caractéristiques techniques

| Élément | Caractéristique |
|---|---|
| Processeur | ESP32-S3 (DevKitC-1 N16R8), 16 Mo de flash, 8 Mo de PSRAM |
| Footswitches | 10 contacts momentanés : bloc d'action 4 × 2, FN1 et FN2 |
| Écran | OLED 2,42" monochrome, 128 × 64 points (SSD1309) |
| Voyants | 12 LEDs RGB adressables WS2812 : 10 switches, 2 témoins |
| Liaisons MIDI | USB MIDI et Bluetooth LE MIDI, simultanées |
| Entrées | 2 jacks 6,35 stéréo pour pédales d'expression |
| Sortie Katana | Jack 6,35 stéréo, 2 contacts isolés par optocoupleurs |
| Alimentation | 5 V par USB-C (COM ou USB), moins de 300 mA |
| Boîtier | Bois et façade aluminium, 400 × 200 mm, 49 à 59 mm de haut avec les patins (plus environ 20 mm de footswitches) |

### B. Messages MIDI

Le pédalier émet uniquement ; il ne réagit à aucun message reçu. Messages émis avec les banques d'origine :

| Message | Canal | Valeurs | Origine |
|---|---|---|---|
| Program Change | 1 | 0 à 15 | Banques RIGS 1 et RIGS 2 |
| Control Change 20 à 23, 30 à 33 | 1 | 0 / 127 | Banque DUO |
| Control Change 40 à 47 | 1 | 0 / 127 | Banque EFFETS |
| Control Change 60 à 67 | 2 | 0 / 127 | Banque LOOPER (page B) |
| Control Change 11 | 1 | 0 à 127 | Pédale EXP 1 |
| Control Change 7 | 1 | 0 à 127 | Pédale EXP 2 |

### C. Dépannage

| Symptôme | Cause probable | Solution |
|---|---|---|
| Témoin USB rouge en mode MIDI | Câble sur COM, ou câble de charge seule | Prise USB et câble de données |
| Le pédalier n'apparaît pas dans le logiciel | Mode MIDI non lancé | SW1 au menu de démarrage |
| Bluetooth introuvable | Recherche dans les réglages Bluetooth généraux | Appairer depuis l'outil MIDI (3.1) |
| Une pédale n'envoie rien | Pédale non calibrée, ou désactivée à la calibration | Refaire la calibration (5) |
| La pédale n'atteint pas 0 ou 127 | Calibration sans aller en butée | Refaire la calibration en allant bien en butée |
| L'ampli ne suit pas l'écran Katana | Ampli manipulé directement | Resynchroniser avec SW1 / SW2 (4.3) |
| Aucun changement de canal sur le Katana | Câble jack mono | Câble jack stéréo (TRS) |
| Écran faiblement éclairé | Veille après 5 minutes | Appuyer sur un switch |
| Un widget ne réagit pas | Mauvais canal (page B sur le canal 2) | Refaire le MIDI Learn depuis la bonne page |

### D. Aide-mémoire

| Où | Commande | Effet |
|---|---|---|
| Menu | **FN1** | Faire défiler les modes |
| | **FN2** | Lancer le mode sélectionné |
| | **SW1** / **SW2** / **SW3** | Lancer directement MIDI / Katana / Calibration |
| MIDI | **SW1** à **SW8** | Actions de la banque en cours |
| | **FN1** | Page A ↔ page B |
| | **FN2** bref | Banque suivante |
| | **FN2** maintenu 0,6 s | Banque précédente |
| Katana | **SW1** | BANK A ↔ B |
| | **SW2** | CH 1 ↔ 2 |
| | **SW5** à **SW8** | A1, A2, B1, B2 |
| Calibration | **FN2** | Enregistrer |
| | **FN1** | Annuler |
| Partout | **FN2** maintenu 3 s | Retour au menu (redémarrage) |

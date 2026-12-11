# Boîtier

Structure bois, façade en aluminium composite (type Dibond) 3 mm.

## Disposition (façade 400 × 200 mm)

Gabarit de perçage à l'échelle 1:1 : [A3](fabrication/gabarit-facade-A3.pdf) ou [3 × A4 à assembler](fabrication/gabarit-facade-3xA4.pdf).

```
 ┌──────────────────────────────────────────────────────┐  ← arrière
 │  ┌───────────┐                                        │
 │  │ OLED 2,42"│       ○        ○        ○        ○      │  LEDs SW5–8  y = 42
 │  └───────────┘       ●        ●        ●        ●      │  SW5–SW8     y = 60
 │  [plaque électronique]  - - - - traverse bois - - - - - -│              y ≈ 98
 │    ○       ○         ○        ○        ○        ○      │  LEDs        y = 137
 │    ●       ●         ●        ●        ●        ●      │  FN1 FN2 | SW1–SW4  y = 155
 └──────────────────────────────────────────────────────┘  ← avant (y = 200)
   x = 40     105       175      240      305      370
```

- **Bloc d'action 4 × 2 à droite** : 65 mm entre switches, **95 mm entre rangées**.
- **2 témoins (USB, BT)** sous l'écran, y = 76, à x = 57,5 et 87,5.
- **Écran en haut à gauche** (circuit x = 37…108, y = 22…64), **FN1 et FN2 dessous**, alignés sur la rangée avant.
- 70 mm entre FN2 et SW1 pour séparer visuellement les deux groupes.
- LEDs **18 mm** derrière chaque switch.
- Fenêtre d'écran **58 × 30 mm**, centrée 2 mm vers l'avant par rapport aux trous de fixation (estimé d'après photo : connecteur à droite, bande noire large vers l'arrière). **Vérifier avant découpe** : découper la fenêtre dans le papier, présenter le module derrière avec ses vis, contrôler que l'affichage est centré.
- **Plaque électronique** (132 × 66 mm) sous la zone gauche : x = 20…152, y = 66…132, entre l'OLED et les LEDs de FN1/FN2. Rien n'y dépasse sous la façade, contrairement au bloc d'action où les corps des switches descendent de 30–35 mm.
- **Traverse bois** seulement sous le bloc d'action (x ≥ 150) : à gauche, la façade est tenue par le cadre et la plaque reste libre.
- SW8 est à 30 mm du bord droit : avec un cadre de 18 mm, il reste ~2 mm autour du corps du switch.
- **Contrainte : hauteur totale ≤ 80 mm** (rangement sous un meuble), patins et dessus des switches compris.
- Façade à peine inclinée : ~45 mm à l'avant, ~55 mm à l'arrière (hors patins de 4 mm).
- Budget en hauteur à la rangée arrière : patins 4 + caisse ~52 + switch au-dessus de la façade ~22 ≈ 78 mm. **À revérifier avec la hauteur réelle des switches** au-dessus de l'écrou.
- Hauteur intérieure ≥ 40 mm sous la façade (corps + cosses des switches ≈ 30–35 mm, à vérifier).
- Écran : OLED 2,42", partie écran 63 × 40 mm, 4 trous de fixation à **67 × 38,5 mm** d'entraxe, percés Ø 2,5 (vis M2).

## Panneau arrière

Plan coté : [PDF A3 1:1](fabrication/panneau-arriere-A3.pdf)

![Panneau arrière](fabrication/panneau-arriere.png)

Vu de l'arrière, de gauche à droite :

| Prise | Rôle |
|---|---|
Toutes les prises sont regroupées côté plaque électronique (à gauche vu de face, à droite vu de l'arrière) pour des câbles courts.

| EXP 1, EXP 2 | jacks 6,35 stéréo, pédales d'expression |
| KATANA | jack 6,35 stéréo vers la prise FOOT CONTROL de l'ampli |
| USB | USB-C → port « USB » de la carte : USB MIDI vers le PC (plus tard : hôte vers le Katana) |
| COM | USB-C → port « COM » de la carte : alimentation par chargeur, mise à jour du firmware |

- Axe des prises à 25 mm du bas, paroi de 55 mm.
- Bois de 15–18 mm trop épais pour les écrous : lamer Ø 25 côté intérieur en laissant 3 mm, ou insérer une plaque alu de 3 mm.
- Rallonges USB-C **complètes (24 broches)**, sinon certains chargeurs USB-C n'alimentent pas.

## Fabrication

### Façade alu composite

- 3 mm minimum ; ajouter une **traverse bois entre les deux rangées** pour qu'elle ne fléchisse pas.
- Trous de 12 mm au foret étagé, vitesse lente, film de protection laissé en place.
- LEDs : Ø 6 pour les clips 5 mm (à confirmer sur les clips reçus).
- Fenêtre écran : avant-trou, scie sauteuse lame fine, finition à la lime ; plexi 2 mm derrière ; écran fixé par ses 4 trous (vis M2/M2,5 et entretoises) à travers la façade.

### Structure bois

- Côtés en contreplaqué ou tasseau 15–18 mm, coupés en biais.
- Façade vissée (vis fraisées) pour rester démontable.
- Fond en contreplaqué 5 mm, patins caoutchouc.

### Électronique

- ESP32 sur entretoises, **antenne contre une paroi bois**, jamais sous la façade alu (sinon le Bluetooth est atténué).
- Connecteurs entre façade et carte pour démonter sans dessouder.

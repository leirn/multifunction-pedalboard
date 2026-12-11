# Boîtier

Structure bois, façade en aluminium composite (type Dibond) 3 mm.

## Disposition (façade 290 × 222 mm)

Gabarit de perçage à l'échelle 1:1 : [A3](fabrication/gabarit-facade-A3.pdf) ou [2 × A4 à assembler](fabrication/gabarit-facade-2xA4.pdf).

```
 ┌────────────────────────────────────┐  ← arrière
 │           [ OLED 2,42" ]           │  circuit y = 20…62, trous à y = 21,75 et 60,25
 │    ○        ○        ○        ○    │  LEDs 5–8   y = 74
 │    ●        ●        ●        ●    │  SW5–SW8    y = 94
 │ - - - - - - traverse bois - - - - -│             y ≈ 131
 │    ○        ○        ○        ○    │  LEDs 1–4   y = 169
 │    ●        ●        ●        ●    │  SW1–SW4    y = 189
 └────────────────────────────────────┘  ← avant (y = 222)
   x = 40     110      180      250        largeur 290
```

- **70 mm** entre centres de switches sur une rangée (largeur d'une chaussure), **95 mm** entre rangées.
- LEDs **20 mm** derrière chaque switch.
- OLED centré (x = 145), décalé de 20 mm du bord arrière pour laisser passer le cadre bois (18 mm).
- Fenêtre d'écran **58 × 30 mm**, centrée 2 mm vers l'avant par rapport aux trous de fixation (estimé d'après photo : connecteur à droite, bande noire large vers l'arrière). **Vérifier avant découpe** : découper la fenêtre dans le papier, présenter le module derrière avec ses vis, contrôler que l'affichage est centré.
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

# Boîtier

Structure bois, façade en aluminium composite (type Dibond) 3 mm.

## Disposition (façade 400 × 200 mm)

Gabarit de perçage à l'échelle 1:1 : [A3](fabrication/gabarit-facade-A3.pdf) ou [3 × A4 à assembler](fabrication/gabarit-facade-3xA4.pdf).

```
 ┌──────────────────────────────────────────────────────┐  ← arrière
 │    ○       ○         ○        ○        ○        ○      │  USB, BT, LEDs SW5–8  y = 42
 │  ┌───────────┐       ●        ●        ●        ●      │  SW5–SW8     y = 60
 │  │ OLED 2,42"│                                        │  écran       y = 51…93
 │  └───────────┘  - - - - - traverse bois - - - - - - - -│              y ≈ 98
 │    ○       ○         ○        ○        ○        ○      │  LEDs        y = 137
 │    ●       ●         ●        ●        ●        ●      │  FN1 FN2 | SW1–SW4  y = 155
 └──────────────────────────────────────────────────────┘  ← avant (y = 200)
   x = 40     105       175      240      305      370
```

- **Bloc d'action 4 × 2 à droite** : 65 mm entre switches, **95 mm entre rangées**.
- **2 témoins (USB, BT)** au-dessus de l'écran, sur la même ligne que les LEDs de SW5–SW8 (y = 42), à l'aplomb de FN1 et FN2 (x = 40 et 105).
- **Écran à gauche, sous les témoins** (circuit x = 37…108, y = 51…93, fenêtre centrée en y = 74), **FN1 et FN2 dessous**, alignés sur la rangée avant.
- 70 mm entre FN2 et SW1 pour séparer visuellement les deux groupes.
- LEDs **18 mm** derrière chaque switch.
- Fenêtre d'écran **58 × 30 mm**, centrée 2 mm vers l'avant par rapport aux trous de fixation (estimé d'après photo : connecteur à droite, bande noire large vers l'arrière). **Vérifier avant découpe** : découper la fenêtre dans le papier, présenter le module derrière avec ses vis, contrôler que l'affichage est centré.
- **Plaque électronique** (132 × 66 mm) sous la zone gauche : x = 20…152, y = 66…132. L'écran passe **au-dessus de sa partie arrière** (y = 66…93). Module ≈ 5 mm (verre, circuit, nappe souple repliée) **sans sa barrette de broches** : les broches d'origine dépassent de ≈ 1 cm vers l'intérieur, au bout droit du module, juste au-dessus de l'embase OLED. Les couper à 2–3 mm et y souder la nappe à plat (ou dessouder la barrette). Hauteur libre entre le fond de 10 mm et le dessous de l'écran ≈ 32 mm, plaque sur entretoises ≈ 7 mm : il reste ≈ 25 mm au-dessus de la plaque, assez pour des embases droites avec leur fiche (≈ 15 mm). Le DevKit et le 470 µF sont hors de cette zone.
- **Traverse bois** seulement sous le bloc d'action (x ≥ 158, le DevKit arrive à x = 152) : à gauche, la façade est tenue par le cadre et la plaque reste libre.
- SW8 est à 30 mm du bord droit : avec un cadre de 18 mm, il reste 12 mm entre le cadre et l'axe du switch. **Orienter tous les switches avec la face de 13 mm de gauche à droite** (22 mm dans la profondeur) : il reste ≈ 5,5 mm entre le corps de SW8 et le cadre.
- **Contrainte : hauteur totale ≤ 80 mm** (rangement sous un meuble), patins et dessus des switches compris.
- Façade à peine inclinée : ~45 mm à l'avant, ~55 mm à l'arrière (hors patins de 4 mm).
- **Footswitches mesurés** : filetage Ø 12 × 14 mm, bouton qui dépasse de 11 mm au bout du filetage, corps de 14 mm sous le filetage, section ≈ 22 × 13 mm. Perçage Ø 12 (foret étagé).
- Montage de référence : écrou intérieur (≈ 2 mm) contre le corps, façade 3 mm, il reste ≈ 9 mm de filetage au-dessus de la façade → **le switch dépasse de ≈ 20 mm** (9 + 11). Sous la façade : ≈ 16 mm + cosses.
- Budget en hauteur : façade à ≈ 56 mm du sol à la rangée arrière (y = 60), ≈ 51 mm à la rangée avant (y = 155), patins compris → **≈ 76 mm au sommet des switches arrière**, ≈ 71 mm à l'avant. Sous la limite de 80 mm.
- Pour plus de marge, descendre les switches en remontant l'écrou intérieur sur le filetage : jusqu'à ≈ 6 mm (il faut garder ≈ 2,5 mm de filetage au-dessus de la façade pour l'écrou extérieur). Descendus de 4 mm : ≈ 72 mm à l'arrière. La place sous la façade le permet (≥ 34 mm à la rangée avant, ≈ 41 mm à l'arrière).
- Écran (mesuré) : circuit **72,4 × 42,7 mm**, 4 trous Ø 3 à **68,5 × 38,7 mm** d'entraxe (perçage Ø 3, vis M2,5), verre 62,3 mm de large et 2,2 mm d'épaisseur, zone active **57 × 30 mm**, décalée de 1,85 mm vers l'avant (bande noire large vers l'arrière, connecteur à droite vu de face).
- Montage affleurant : **évidement côté intérieur de 63 × 39,5 mm, profond de ≈ 2,7 mm** (on garde la peau alu avant), plexi 1 mm au fond, puis le verre. Fenêtre traversante **58 × 31 mm** dans la peau avant, centrée sur la zone active. Plexi 1 + verre 2,2 = 3,2 mm pour 2,7 mm d'évidement : le circuit reste à ≈ 0,5 mm du dos de la façade, une rondelle de 0,5 mm sous chaque vis. Le meilleur repère : présenter l'écran vissé dans ses 4 trous et tracer le contour réel du verre au dos de la façade avant de creuser. Il reste ≈ 1,2 mm de pleine épaisseur entre l'évidement et chaque trou de vis : creuser cette zone à la lime, pas à la fraise.

## Panneau arrière

Plan coté : [PDF A3 1:1](fabrication/panneau-arriere-A3.pdf)

![Panneau arrière](fabrication/panneau-arriere.png)

Vu de l'arrière, de gauche à droite (entre parenthèses : x vu de face) :

| Prise | Position vue de l'arrière | Rôle |
|---|---|---|
| COM | 242 (158) | USB-C → port « COM » de la carte : alimentation par chargeur, mise à jour du firmware |
| USB | 280 (120) | USB-C → port « USB » de la carte : USB MIDI vers le PC (plus tard : hôte vers le Katana) |
| EXP 1 | 307 (93) | jack 6,35 stéréo, pédale d'expression |
| EXP 2 | 333 (67) | jack 6,35 stéréo, pédale d'expression |
| KATANA | 359 (41) | jack 6,35 stéréo vers la prise FOOT CONTROL de l'ampli |

- Le DevKit est **tourné d'un quart de tour, ports USB vers le panneau arrière** (x ≈ 127…152 vu de face) : les deux USB-C du panneau sont juste derrière lui, à 48 mm des ports de la carte, ce qui laisse la place aux fiches des rallonges. Les jacks sont à côté, au-dessus de leurs connecteurs sur la plaque.
- Axe des prises à 25 mm du bas, paroi de 55 mm.
- Bois de 15–18 mm trop épais pour les écrous : lamer Ø 25 côté intérieur en laissant 3 mm, ou insérer une plaque alu de 3 mm.
- Rallonges USB-C **complètes (24 broches)**, sinon certains chargeurs USB-C n'alimentent pas.

## Fabrication

### Façade alu composite

- 3 mm minimum ; ajouter une **traverse bois entre les deux rangées** pour qu'elle ne fléchisse pas.
- Trous de 12 mm au foret étagé, vitesse lente, film de protection laissé en place.
- LEDs : Ø 5, sans clip. Les WS2812D-F5 n'ont pas de collerette (corps Ø 4,74, rebord Ø 4,96) : elles passent par l'arrière, dépassent de 1 à 2 mm et sont collées côté intérieur (colle chaude ou époxy).
- Fenêtre écran : avant-trou, scie sauteuse lame fine, finition à la lime ; plexi 2 mm derrière ; écran fixé par ses 4 trous (vis M2/M2,5 et entretoises) à travers la façade.

### Structure bois

- Côtés en contreplaqué ou tasseau 15–18 mm, coupés en biais.
- Façade vissée (vis fraisées) pour rester démontable.
- Fond en contreplaqué 5 mm, **364 × 164 mm, logé entre les parois** (au ras du bas), collé et tenu par un **quart de rond de 7 mm** collé à l'intérieur sur le pourtour. **Pas de quart de rond sur la paroi gauche entre y = 60 et 135** (entretoises de la plaque électronique). Patins caoutchouc sous le fond.
- Assemblage : **parois avant et arrière de 400 mm, par-dessus les côtés de 164 mm** (épaisseur 18 mm). Hauteurs (fond compris, façade de 3 mm posée dessus, pente 2,86°, biais coupé à la scie circulaire inclinée à 87°) :

  | Pièce | Longueur | Côté bas | Côté haut |
  |---|---|---|---|
  | Paroi avant | 400 | 42,0 (face extérieure) | 42,9 (face intérieure) |
  | Paroi arrière | 400 | 51,1 (face intérieure) | 52,0 (face extérieure) |
  | Côtés gauche et droit | 164 | 42,9 (bout avant) | 51,1 (bout arrière), dessus en pente droite |
  | Traverse (posée sur le fond) | 224 (x = 158…382) | 41,6 (avant) | 42,6 (arrière) |

### Électronique

- ESP32 sur entretoises, USB vers l'arrière. L'antenne se retrouve sous la façade alu, côté avant : **tester la portée Bluetooth** avant de fermer. Si elle est insuffisante, variante DevKitC-1U (antenne externe sur connecteur U.FL) avec l'antenne collée contre une paroi bois.
- Connecteurs entre façade et carte pour démonter sans dessouder.

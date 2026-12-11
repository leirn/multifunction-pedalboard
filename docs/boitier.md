# Boîtier

Structure bois, façade en aluminium composite (type Dibond) 3 mm.

## Disposition

```
 ┌──────────────────────────────┐
 │        [ OLED 2,42" ]        │  ← zone écran ~50 mm
 │   ○      ○      ○      ○     │  ← LEDs, 25–30 mm au-dessus des switches
 │   ●      ●      ●      ●     │  SW5–SW8
 │                              │  ↕ 90–100 mm
 │   ○      ○      ○      ○     │
 │   ●      ●      ●      ●     │  SW1–SW4
 │                              │  ← 40 mm
 └──────────────────────────────┘
   ←40→ ←70→  ←70→  ←70→ ←40→
        largeur ≈ 300 mm, profondeur ≈ 190 mm
```

- **70 mm** entre centres de switches sur une rangée (largeur d'une chaussure).
- **90–100 mm** entre rangées.
- **Contrainte : hauteur totale ≤ 80 mm** (rangement sous un meuble), patins et dessus des switches compris.
- Façade à peine inclinée : ~45 mm à l'avant, ~55 mm à l'arrière (hors patins de 4 mm).
- Budget en hauteur à la rangée arrière : patins 4 + caisse ~52 + switch au-dessus de la façade ~22 ≈ 78 mm. **À revérifier avec la hauteur réelle des switches** au-dessus de l'écrou.
- Hauteur intérieure ≥ 40 mm sous la façade (corps + cosses des switches ≈ 30–35 mm, à vérifier).
- Écran : OLED 2,42", partie écran **63 × 40 mm**, **4 trous de fixation à 67 × 38,5 mm d'entraxe** (vis à travers la façade).

## Panneau arrière

- 2 × jack 6,35 mm stéréo : EXP 1, EXP 2
- 1 × jack 6,35 mm stéréo : KATANA
- 1 × embase USB-C (port « USB » de la carte)
- accès au port « COM » pour la mise à jour du firmware

## Fabrication

### Façade alu composite

- 3 mm minimum ; ajouter une **traverse bois entre les deux rangées** pour qu'elle ne fléchisse pas.
- Trous de 12 mm au foret étagé, vitesse lente, film de protection laissé en place.
- LEDs : trous de 5 mm (ou au diamètre des clips).
- Fenêtre écran : avant-trou, scie sauteuse lame fine, finition à la lime ; plexi 2 mm derrière ; écran fixé par ses 4 trous (vis M2/M2,5 et entretoises) à travers la façade.

### Structure bois

- Côtés en contreplaqué ou tasseau 15–18 mm, coupés en biais.
- Façade vissée (vis fraisées) pour rester démontable.
- Fond en contreplaqué 5 mm, patins caoutchouc.

### Électronique

- ESP32 sur entretoises, **antenne contre une paroi bois**, jamais sous la façade alu (sinon le Bluetooth est atténué).
- Connecteurs entre façade et carte pour démonter sans dessouder.

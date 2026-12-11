# Boîtier

Structure bois, façade en aluminium composite (type Dibond) 3 mm.

## Disposition

```
 ┌──────────────────────────────┐
 │        [ écran 1,9" ]        │  ← zone écran ~50 mm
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
- Hauteur : ~40 mm à l'avant, 65–70 mm à l'arrière (façade inclinée).
- Hauteur intérieure ≥ 40 mm sous la façade (corps + cosses des switches ≈ 30–35 mm, à vérifier).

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
- Fenêtre écran : avant-trou, scie sauteuse lame fine, finition à la lime ; plexi 2 mm collé derrière ; écran fixé par ses 4 trous sur entretoises.

### Structure bois

- Côtés en contreplaqué ou tasseau 15–18 mm, coupés en biais.
- Façade vissée (vis fraisées) pour rester démontable.
- Fond en contreplaqué 5 mm, patins caoutchouc.

### Électronique

- ESP32 sur entretoises, **antenne contre une paroi bois**, jamais sous la façade alu (sinon le Bluetooth est atténué).
- Connecteurs entre façade et carte pour démonter sans dessouder.

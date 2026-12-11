"""Plan d'implantation sur plaque à pastilles 2,54 mm (vue côté composants). Unité : pas de 2,54 mm."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

COLS, ROWS = 52, 26           # 132 x 66 mm
fig, ax = plt.subplots(figsize=(15, 8.6))
ax.set_xlim(-2, COLS + 1); ax.set_ylim(ROWS + 3.5, -4.5); ax.set_aspect("equal"); ax.axis("off")

# Pastilles
for x in range(COLS):
    for y in range(ROWS):
        ax.plot(x, y, "o", ms=2.2, color="#c9a227", zorder=1)
ax.add_patch(Rectangle((-0.6, -0.6), COLS + 0.2, ROWS + 0.2, fill=False, lw=1.5, ec="#2e7d32"))

def part(x0, y0, w, h, label, fc, sub=None, fs=8):
    ax.add_patch(FancyBboxPatch((x0 - 0.4, y0 - 0.4), w - 0.2, h - 0.2, boxstyle="round,pad=0.05,rounding_size=0.3",
                                fc=fc, ec="black", lw=0.8, alpha=0.85, zorder=2))
    ax.text(x0 + (w - 1) / 2, y0 + (h - 1) / 2 - (0.35 if sub else 0), label, ha="center", va="center", fontsize=fs, weight="bold", zorder=3)
    if sub:
        ax.text(x0 + (w - 1) / 2, y0 + (h - 1) / 2 + 0.55, sub, ha="center", va="center", fontsize=6.3, zorder=3)

def pins(x0, y0, n, horiz=True, color="black"):
    for i in range(n):
        ax.plot(x0 + (i if horiz else 0), y0 + (0 if horiz else i), "s", ms=4, color=color, zorder=4)

# ESP32-S3 DevKitC-1 (barrettes femelles 22 broches)
part(2, 2, 25, 10, "ESP32-S3-DevKitC-1 N16R8", "#90caf9", "sur 2 barrettes femelles 22 broches (écartement à relever sur la carte)", fs=10)
pins(4, 2, 22); pins(4, 11, 22)
ax.text(4, 1.0, "J3 : GND TX RX 1 2 42 41 40 39 … 21 20 19 GND GND (ordre à vérifier sur la sérigraphie)", fontsize=6.3)
ax.text(4, 12.9, "J1 : 3V3 3V3 RST 4 5 6 7 15 16 17 18 8 3 46 9 10 11 12 13 14 5V GND", fontsize=6.3)
ax.annotate("ports USB / COM\n→ vers rallonges\npanneau arrière", (1.6, 7), (-1.8, 7), fontsize=6.5, ha="right", va="center",
            arrowprops=dict(arrowstyle="<-", lw=0.6))
ax.text(28.0, 7, "antenne →\n(rien de métallique\nau-dessus)", fontsize=6.3, va="center", color="#1565c0")

# Embases 2x3 pour les nappes
for cx, n, col in ((3, "LEDS", "#ffe082"), (9, "SW A", "#ffe082"), (15, "SW B", "#ffe082"), (21, "OLED", "#ce93d8")):
    part(cx, 16, 3, 2, n, col, fs=7)
    pins(cx, 16, 3); pins(cx, 17, 3)
ax.text(3, 20.2, "Embases 2 × 3 (détrompeur vers le bas).\n"
                 "LEDS : 1-2 +VLED · 3-4 GND · 5 DIN (GPIO40 via 330 Ω) · 6 libre\n"
                 "SW A : FN1 FN2 SW1 SW2 SW5 GND   ·   SW B : SW3 SW4 SW6 SW7 SW8 GND\n"
                 "Chaîne LED câblée sur la façade : USB → BT → FN1 → FN2 → SW1…SW4 → SW8…SW5", fontsize=6.8, va="top", bbox=dict(fc="white", ec="none", alpha=0.9), zorder=5)

# Alimentation LEDs
part(35, 2.5, 5, 1, "1N5817", "#bdbdbd", fs=6.5)
part(41, 2.5, 2, 2, "470µF", "#80cbc4", fs=6)
part(35, 5, 5, 1, "330 Ω", "#bdbdbd", fs=6.5)
ax.text(44, 4.0, "+5V → diode → +VLED\nGPIO40 → 330 Ω → embase LEDS", fontsize=6.3, va="center")

# Katana : optocoupleurs
for i, x in enumerate((36, 42)):
    part(x, 8, 2, 4, f"PC817\n#{i+1}", "#ef9a9a", fs=6.5)
    part(x + 2.4, 8, 1, 4, "1k", "#bdbdbd", fs=5.5)
ax.text(35, 12.6, "1 kΩ sur chaque anode (GPIO41, GPIO42)", fontsize=6.3)

# Filtres pédales d'expression
for i, y in enumerate((18, 21)):
    part(38, y, 4, 1, "1 kΩ", "#bdbdbd", fs=6)
    part(43, y, 1, 2, "100n", "#80cbc4", fs=5)
    part(45, y, 4, 1, "100 kΩ", "#bdbdbd", fs=6)
    ax.text(50.2, y, f"EXP{i+1}", fontsize=6.5, va="center")
ax.text(38, 23.4, "100 nF entre GPIO et GND après le 1 kΩ ; 100 kΩ vers GND", fontsize=6.3, va="top")

# Connecteurs des jacks (bord arrière de la plaque)
for i, (x, n) in enumerate(((35, "EXP1"), (40, "EXP2"), (45, "KATANA"))):
    part(x, 0, 4, 1, n, "#a5d6a7", fs=6.5)
ax.text(35, -1.4, "câbles 4 fils vers les jacks du panneau arrière ↑", fontsize=6.5)

# Rails
ax.plot([0, COLS - 2], [13.8, 13.8], color="#1e88e5", lw=1.2, ls=(0, (4, 2)))
ax.text(COLS - 1.6, 13.8, "GND", color="#1e88e5", fontsize=7, va="center")

ax.text(-1, -4.0, "PLAQUE — 52 × 26 trous (132 × 66 mm) à découper dans la plaque 15 × 20 cm · vue côté composants · haut = arrière du boîtier",
        fontsize=9, weight="bold")
fig.savefig("./implantation-plaque.png", dpi=130, bbox_inches="tight", facecolor="white")
fig.savefig("./implantation-plaque.pdf", bbox_inches="tight")
print("ok")

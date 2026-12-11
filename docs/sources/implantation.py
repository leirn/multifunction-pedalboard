"""Plan d'implantation sur plaque à pastilles 2,54 mm (vue côté composants). Unité : pas de 2,54 mm.
Haut du dessin = arrière du boîtier. DevKit tourné d'un quart de tour : ports USB vers le panneau arrière."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

COLS, ROWS = 52, 26           # 132 x 66 mm (x = 20…152, y = 66…132 sur la façade)
fig, ax = plt.subplots(figsize=(15, 9.4))
ax.set_xlim(-3, COLS + 7); ax.set_ylim(ROWS + 4.5, -7.5); ax.set_aspect("equal"); ax.axis("off")

for x in range(COLS):
    for y in range(ROWS):
        ax.plot(x, y, "o", ms=2.2, color="#c9a227", zorder=1)
ax.add_patch(Rectangle((-0.6, -0.6), COLS + 0.2, ROWS + 0.2, fill=False, lw=1.5, ec="#2e7d32"))

def part(x0, y0, w, h, label, fc, sub=None, fs=8, rot=0):
    ax.add_patch(FancyBboxPatch((x0 - 0.4, y0 - 0.4), w - 0.2, h - 0.2, boxstyle="round,pad=0.05,rounding_size=0.3",
                                fc=fc, ec="black", lw=0.8, alpha=0.85, zorder=2))
    ax.text(x0 + (w - 1) / 2, y0 + (h - 1) / 2 - (0.6 if sub else 0), label, ha="center", va="center", fontsize=fs,
            weight="bold", zorder=3, rotation=rot)
    if sub:
        ax.text(x0 + (w - 1) / 2, y0 + (h - 1) / 2 + 0.9, sub, ha="center", va="center", fontsize=6.3, zorder=3, rotation=rot)

def pins(x0, y0, n, horiz=True, color="black"):
    for i in range(n):
        ax.plot(x0 + (i if horiz else 0), y0 + (0 if horiz else i), "s", ms=4, color=color, zorder=4)

# ---- ESP32-S3 DevKitC-1, tourné : USB vers l'arrière (haut), antenne vers l'avant
JL, JR, R0 = 42, 51, 3        # barrettes en colonnes 42 et 51 (22,86 mm), rangées 3…24
part(JL - 0.6, R0 - 2.6, JR - JL + 2.2, 25.2, "ESP32-S3\nDevKitC-1", "#90caf9", fs=8.5)
ax.text((JL + JR) / 2, R0 + 19.5, "antenne\n(vers l'avant)", ha="center", fontsize=6.5, zorder=5)
pins(JL, R0, 22, horiz=False); pins(JR, R0, 22, horiz=False)
for dx, n in ((-0.4, "USB"), (5.2, "COM")):
    ax.add_patch(Rectangle((JL + 2 + dx, R0 - 3.4), 2.4, 1.6, fc="#9e9e9e", ec="black", lw=0.6, zorder=3))
    ax.text(JL + 3.2 + dx, R0 - 4.2, n, ha="center", fontsize=6, zorder=3)
J3 = ["GND", "TX", "RX", "1", "2", "42", "41", "40", "39", "38", "37", "36", "35", "0", "45", "48", "47", "21", "20", "19", "GND", "GND"]
J1 = ["3V3", "3V3", "RST", "4", "5", "6", "7", "15", "16", "17", "18", "8", "3", "46", "9", "10", "11", "12", "13", "14", "5V", "GND"]
for i in range(22):           # ordre côté module (avant) → côté USB (arrière)
    r = R0 + 21 - i
    ax.text(JL - 0.9, r, J3[i], ha="right", va="center", fontsize=5.2, zorder=5)
    ax.text(JR + 0.9, r, J1[i], ha="left", va="center", fontsize=5.2, zorder=5)
ax.text(JL - 0.9, R0 + 22.4, "J3", ha="right", fontsize=6.5, weight="bold")
ax.text(JR + 0.9, R0 + 22.4, "J1", ha="left", fontsize=6.5, weight="bold")
ax.text(JR + 3.2, 13, "ordre des broches\nà vérifier sur la\nsérigraphie avant\nde souder", fontsize=6.3, va="center", color="#c62828")

# ---- connecteurs des jacks, sous leur prise du panneau arrière (KATANA x=41, EXP2 x=67, EXP1 x=93)
for c, n in ((8, "KATANA"), (18, "EXP2"), (28, "EXP1")):
    part(c - 1.5, 0, 4, 1, n, "#a5d6a7", fs=6.5)
ax.text(0, -1.5, "câbles 4 fils vers les jacks du panneau arrière ↑", fontsize=6.5)

# ---- Katana : optocoupleurs près de son connecteur
for i, x in enumerate((3, 9)):
    part(x, 3, 2, 4, f"PC817\n#{i+1}", "#ef9a9a", fs=6.5)
    part(x + 2.4, 3, 1, 4, "1k", "#bdbdbd", fs=5.5)
ax.text(2.6, 7.6, "1 kΩ sur chaque anode (GPIO41, 42)", fontsize=6.3)

# ---- filtres pédales d'expression, près de leurs connecteurs
for i, y in enumerate((3, 6)):
    part(17, y, 4, 1, "1 kΩ", "#bdbdbd", fs=6)
    part(22, y, 1, 2, "100n", "#80cbc4", fs=5)
    part(24, y, 4, 1, "100 kΩ", "#bdbdbd", fs=6)
    ax.text(29, y, f"EXP{2 - i}", fontsize=6.5, va="center")
ax.text(16.6, 8.6, "100 nF GPIO–GND après le 1 kΩ ; 100 kΩ vers GND", fontsize=6.3)

# ---- embase OLED, côté écran (connecteur du module vers x ≈ 104, derrière la plaque)
part(34, 3, 3, 2, "OLED", "#ce93d8", fs=7); pins(34, 3, 3); pins(34, 4, 3)

# ---- alimentation et données LEDs + embase LEDS
part(3, 11, 5, 1, "1N5817", "#bdbdbd", fs=6.5)
part(9, 10.5, 2, 2, "470µF", "#80cbc4", fs=6)
part(12, 11, 5, 1, "330 Ω", "#bdbdbd", fs=6.5)
part(19, 10.5, 3, 2, "LEDS", "#ffe082", fs=7); pins(19, 10.5, 3); pins(19, 11.5, 3)
ax.text(3, 13.4, "+5V → diode → +VLED ; GPIO40 → 330 Ω → LEDS fil 5", fontsize=6.3)

# ---- embases switches, vers l'avant
part(27, 19, 3, 2, "SW A", "#ffe082", fs=7); pins(27, 19, 3); pins(27, 20, 3)
part(33, 19, 3, 2, "SW B", "#ffe082", fs=7); pins(33, 19, 3); pins(33, 20, 3)

# ---- rail GND
ax.plot([0, 39], [16, 16], color="#1e88e5", lw=1.2, ls=(0, (4, 2)))
ax.text(0, 15.4, "GND", color="#1e88e5", fontsize=7)

ax.text(0, 18.6, "Embases 2 × 3 (détrompeur vers l'avant)\n"
                 "LEDS : 1-2 +VLED · 3-4 GND · 5 DIN · 6 libre\n"
                 "SW A : FN1 FN2 SW1 SW2 SW5 GND\n"
                 "SW B : SW3 SW4 SW6 SW7 SW8 GND\n"
                 "Liaisons vers J1 / J3 par fils côté soudures.", fontsize=6.6, va="top",
        bbox=dict(fc="white", ec="none", alpha=0.9), zorder=5)

ax.text(-1, -6.4, "PLAQUE — 52 × 26 trous (132 × 66 mm) · vue côté composants · haut = arrière du boîtier · DevKit tourné, USB vers l'arrière",
        fontsize=9, weight="bold")
ax.text(-1, -5.0, "Ports USB à 48 mm de la paroi arrière : place pour les fiches des rallonges USB-C. Traverse bois décalée à x ≥ 158 (le DevKit arrive à x = 152).",
        fontsize=7)
fig.savefig("./implantation-plaque.png", dpi=130, bbox_inches="tight", facecolor="white")
fig.savefig("./implantation-plaque.pdf", bbox_inches="tight")
print("ok")

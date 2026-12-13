"""Plan de câblage de la plaque à pastilles (vue côté composants). Unité : pas de 2,54 mm.
Même implantation que implantation.py, avec chaque liaison dessinée. Haut = arrière du boîtier."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from matplotlib.lines import Line2D

COLS, ROWS = 52, 26
def render(WIRES):
    global ax
    fig, ax = plt.subplots(figsize=(17, 11))
    ax.set_xlim(-3, COLS + 8); ax.set_ylim(ROWS + 3.5, -7); ax.set_aspect("equal"); ax.axis("off")

    for x in range(COLS):
        for y in range(ROWS):
            ax.plot(x, y, "o", ms=2.0, color="#d8bf5a", zorder=1)
    ax.add_patch(Rectangle((-0.6, -0.6), COLS + 0.2, ROWS + 0.2, fill=False, lw=1.5, ec="#2e7d32"))

    C = {"gnd": "#212121", "5v": "#e53935", "3v3": "#fb8c00", "led": "#c0ca33", "sw": "#1e88e5",
         "oled": "#8e24aa", "kat": "#d81b60", "exp": "#00897b", "jump": "#757575"}

    def body(x0, y0, x1, y1, label, fc, fs=7, rot=0):
        ax.add_patch(FancyBboxPatch((x0 - 0.42, y0 - 0.42), x1 - x0 + 0.84, y1 - y0 + 0.84,
                                    boxstyle="round,pad=0,rounding_size=0.3", fc=fc, ec="black", lw=0.7, alpha=0.55, zorder=2))
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, label, ha="center", va="center", fontsize=fs, weight="bold", zorder=6, rotation=rot)

    def pad(x, y, color="black", s=4):
        ax.plot(x, y, "s", ms=s, color=color, zorder=5)

    def lead2(a, b, label, fc, fs=5.5):     # composant à 2 pattes (résistance, diode, condensateur)
        (x0, y0), (x1, y1) = a, b
        ax.plot([x0, x1], [y0, y1], color="0.35", lw=1.0, zorder=3)
        vert = x0 == x1
        if vert:
            body(x0 - 0.15, y0 + 0.7, x0 + 0.15, y1 - 0.7, label, fc, fs, rot=90)
        else:
            body(min(x0, x1) + 0.7, y0 - 0.15, max(x0, x1) - 0.7, y0 + 0.15, label, fc, fs)
        pad(x0, y0, "0.2", 3.4); pad(x1, y1, "0.2", 3.4)

    def wire(pts, kind, lw=1.6):
        if not WIRES: return
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=C[kind], lw=lw, zorder=4, solid_capstyle="round", solid_joinstyle="round", alpha=0.9)
        for p in (pts[0], pts[-1]):
            if float(p[0]).is_integer() and float(p[1]).is_integer():
                ax.plot(*p, "o", ms=3.6, mfc="white", mec=C[kind], mew=1.2, zorder=7)

    def rail(pts):
        if not WIRES: return
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=C["gnd"], lw=4.5, alpha=0.35, zorder=3, solid_capstyle="round")
        ax.plot(xs, ys, color=C["gnd"], lw=1.0, zorder=4)

    # ---------------------------------------------------------------- DevKit (contour) et brochage
    JL, JR = 42, 51
    row_of = lambda i: 24 - i
    J3 = ["GND", "TX", "RX", "1", "2", "42", "41", "40", "39", "38", "37", "36", "35", "0", "45", "48", "47", "21", "20", "19", "GND", "GND"]
    J1 = ["3V3", "3V3", "RST", "4", "5", "6", "7", "15", "16", "17", "18", "8", "3", "46", "9", "10", "11", "12", "13", "14", "5V", "GND"]
    ax.add_patch(FancyBboxPatch((JL - 1.4, -0.9), JR - JL + 2.8, 26.0, boxstyle="round,pad=0,rounding_size=0.6",
                                fill=False, ec="#1565c0", lw=1.2, ls=(0, (5, 3)), zorder=2))
    ax.text((JL + JR) / 2, 24.9, "ESP32-S3-DevKitC-1 (au-dessus)", ha="center", va="center",
            fontsize=6.3, color="#1565c0", weight="bold", zorder=2)
    for dx, n in ((-1.1, "USB ?"), (4.3, "COM ?")):
        ax.add_patch(Rectangle((JL + 2.6 + dx, -2.4), 2.4, 1.4, fc="#bdbdbd", ec="black", lw=0.6, zorder=3))
        ax.text(JL + 3.8 + dx, -2.9, n, ha="center", fontsize=6)
    USED = {"GND": "gnd", "1": "exp", "2": "exp", "40": "led", "41": "kat", "42": "kat", "3V3": "3v3", "5V": "5v",
            "4": "sw", "5": "sw", "6": "sw", "7": "sw", "15": "sw", "16": "sw", "17": "sw", "18": "sw", "8": "sw", "9": "sw",
            "11": "oled", "12": "oled", "13": "oled", "14": "oled"}
    for i in range(22):
        for col, lst, ha, dx in ((JL, J3, "left", 0.55), (JR, J1, "left", 0.75)):
            n = lst[i]
            k = USED.get(n)
            pad(col, row_of(i), C[k] if k else "0.55", 4.2)
            ax.text(col + dx, row_of(i), n, ha=ha, va="center", fontsize=5.4, zorder=6,
                    color=C[k] if k else "0.45", weight="bold" if k else "normal")
    ax.text(JL, 25.9, "J3", ha="center", fontsize=7, weight="bold"); ax.text(JR, 25.9, "J1", ha="center", fontsize=7, weight="bold")

    # ---------------------------------------------------------------- connecteurs
    def embase(c, r, name, labels, fc="#ffe082", out="up"):
        body(c, r, c + 2, r + 1, "", fc)
        # capot de l'embase, avec son encoche de détrompage côté broches 1-3-5 (rangée r)
        x0, x1, y0, y1 = c - 0.62, c + 2.62, r - 0.62, r + 1.62
        ax.plot([x0, c + 0.55, c + 0.55, c + 1.45, c + 1.45, x1, x1, x0, x0],
                [y0, y0, y0 + 0.28, y0 + 0.28, y0, y0, y1, y1, y0], color="black", lw=1.1, zorder=7)
        ax.fill([c + 2.95, c + 2.68, c + 2.95], [r - 0.18, r, r + 0.18], color="#c62828", zorder=8)   # ◀ broche 1
        dy = -1 if out == "up" else 1                   # sortie de la nappe (embase coudée)
        ya = (y0 if out == "up" else y1)
        ax.annotate("", xy=(c + 1, ya + dy * 1.1), xytext=(c + 1, ya), zorder=8,
                    arrowprops=dict(arrowstyle="-|>", color="#c62828", lw=0.9, mutation_scale=6))
        if r < 10:
            ax.text(c - 0.8, r - 0.4, name, ha="right", va="center", fontsize=6.5, weight="bold")
        else:
            ax.text(c - 0.6, r + 2.15, name, ha="left", va="center", fontsize=6.5, weight="bold")
        # labels : signaux par trou, de gauche à droite (rangée encoche, autre rangée) ; numéro IDC recalculé :
        # vue de dessus, encoche vers le haut du plan, la broche 1 est à DROITE de la rangée côté encoche
        for k, l in enumerate(labels):
            x, y = c + k // 2, r + k % 2
            n = (2 - k // 2) * 2 + k % 2 + 1
            pad(x, y, s=5 if n == 1 else 4)
            ax.text(x + 0.2, y + 0.45, f"{n} {l}", fontsize=3.9, zorder=8, color="0.15")
    embase(8, 0, "KATANA", ["–", "T", "–", "S", "–", "R"], "#a5d6a7")
    embase(21, 4, "EXP", ["EXP2", "EXP1", "GND", "GND", "3V3", "3V3"], "#a5d6a7")
    embase(34, 3, "OLED", ["GND", "VCC", "SCL", "SDA", "RES", "DC"], "#ce93d8")
    embase(20, 10, "LEDS", ["DIN", "–", "+V", "+V", "GND", "GND"])
    embase(32, 22, "SW A", ["FN1", "FN2", "SW1", "SW2", "SW5", "GND"], out="down")
    embase(36, 22, "SW B", ["SW3", "SW4", "SW6", "SW7", "SW8", "GND"], out="down")

    # ---------------------------------------------------------------- composants
    for c, n in ((3, "#1"), (11, "#2")):
        body(c, 3, c + 1, 6, f"PC817\n{n}", "#ef9a9a", fs=6)
        for (x, y), l in (((c, 6), "A"), ((c + 1, 6), "K"), ((c + 1, 3), "E"), ((c, 3), "C")):
            pad(x, y); ax.text(x + 0.22, y + (0.55 if y == 6 else -0.3), l, fontsize=4.8, zorder=8)
        ax.plot(c - 0.3, 6.3, "o", ms=2.5, color="black", zorder=8)      # repère broche 1
    lead2((3, 8), (3, 12), "1 kΩ", "#bdbdbd")
    lead2((11, 8), (11, 12), "1 kΩ", "#bdbdbd")
    for r1k, rpd in ((17, 15), (25, 27)):                                 # filtres EXP2 (15…17) et EXP1 (25…27, retourné)
        lead2((r1k, 3), (r1k, 7), "1 kΩ", "#bdbdbd")
        lead2((16 if r1k == 17 else 26, 3), (16 if r1k == 17 else 26, 7), "100n", "#80cbc4")
        lead2((rpd, 3), (rpd, 7), "100 kΩ", "#bdbdbd")
    lead2((25, 15), (21, 15), "1N5817 →", "#9e9e9e")
    ax.text(25.3, 15.55, "A", fontsize=4.8); ax.text(20.4, 15.55, "K", fontsize=4.8)
    lead2((21, 13), (23, 13), "470µF", "#80cbc4", fs=4.6)
    ax.text(20.6, 13.65, "+", fontsize=6, weight="bold"); ax.text(23.1, 13.65, "–", fontsize=6, weight="bold")
    lead2((18, 14), (18, 17), "220", "#bdbdbd", fs=4.6)

    # ---------------------------------------------------------------- masse
    rail([(14, 1), (41, 1), (41, 3), (42, 3)])
    rail([(2, 25), (42, 25), (42, 24)])
    for p in ((22, 4), (15, 3), (16, 3), (26, 3), (27, 3), (34, 3)):
        wire([p, (p[0], 1)], "gnd", lw=1.3)
    for top in ((4, 6), (12, 6), (23, 13), (34, 23), (38, 23)):
        wire([top, (top[0], 25)], "gnd", lw=1.3)
    wire([(22, 11), (22, 12), (23, 12), (23, 13)], "gnd", lw=1.3)                          # GND LEDs → − du 470 µF
    wire([(22, 10), (22, 11)], "gnd", lw=1.3); wire([(22, 4), (22, 5)], "gnd", lw=1.3)       # GND doublés (LEDS, EXP)

    # ---------------------------------------------------------------- alimentations
    wire([(51, 4), (50.5, 4.5), (30.5, 4.5), (30.5, 15), (25, 15)], "5v")                # 5V → diode
    wire([(21, 15), (21, 13)], "5v")                                                       # +VLED → 470 µF
    wire([(21, 13), (21, 11)], "5v"); wire([(21, 10), (21, 11)], "5v", lw=1.3)             # +VLED → embase (doublé)
    wire([(51, 23), (50.5, 23.5), (40.5, 23.5), (40.5, 2), (23, 2)], "3v3")                # 3V3
    wire([(23, 2), (23, 4)], "3v3", lw=1.3); wire([(23, 4), (23, 5)], "3v3", lw=1.3)       # 3V3 → embase EXP (doublé)
    wire([(33.5, 2), (33.5, 4), (34, 4)], "3v3", lw=1.3)

    # ---------------------------------------------------------------- LEDs
    wire([(42, row_of(7)), (18, 17)], "led")                                              # GPIO40 → 220 Ω
    wire([(18, 14), (18, 10), (20, 10)], "led")                                           # 220 Ω → DIN

    # ---------------------------------------------------------------- Katana
    wire([(3, 6), (3, 8)], "kat", lw=1.3); wire([(11, 6), (11, 8)], "kat", lw=1.3)
    wire([(42, row_of(6)), (3, 18), (3, 12)], "kat")                                      # GPIO41
    wire([(42, row_of(5)), (11, 19), (11, 12)], "kat")                                    # GPIO42
    wire([(3, 3), (3, 1), (8, 1)], "kat")                                                  # C1 → Tip (broche 2)
    wire([(11, 3), (11, 1), (10, 1)], "kat")                                               # C2 → Ring (broche 6), croise le bus
    wire([(4, 3), (4, 2), (12, 2), (12, 3)], "kat"); wire([(9, 2), (9, 1)], "kat")         # émetteurs → Sleeve (broche 4)

    # ---------------------------------------------------------------- pédales d'expression
    wire([(21, 4), (21, 3), (17, 3)], "exp")                                              # EXP2 Tip (broche 1) → 1 kΩ
    wire([(21, 5), (21, 6), (24, 6), (24, 3), (25, 3)], "exp")                            # EXP1 Tip (broche 2) → 1 kΩ
    for base, tip, gpio_i in ((15, 17, 4), (25, 27, 3)):                                  # EXP2 ← GPIO2, EXP1 ← GPIO1
        wire([(base, 7), (base + 2, 7)], "exp", lw=1.3)
        r = row_of(gpio_i)
        wire([(42, r), (base + 2, r), (base + 2, 7)], "exp")

    # ---------------------------------------------------------------- OLED (depuis J1, demi-rangées)
    wire([(51, 5), (50.5, 5.5), (37, 5.5), (37, 3), (36, 3)], "oled")       # GPIO14 → RES
    wire([(51, 6), (50.5, 6.5), (36, 6.5), (36, 4)], "oled")                # GPIO13 → DC
    wire([(51, 7), (50.5, 7.5), (35.5, 7.5), (35.5, 2.5), (35, 2.5), (35, 3)], "oled")   # GPIO12 → SCL
    wire([(51, 8), (50.5, 8.5), (35, 8.5), (35, 4)], "oled")                # GPIO11 → SDA

    # ---------------------------------------------------------------- footswitches (depuis J1, demi-rangées)
    SWMAP = [((32, 22), 13), ((32, 23), 10), ((33, 22), 21), ((33, 23), 20), ((34, 22), 17),
             ((36, 22), 19), ((36, 23), 18), ((37, 22), 16), ((37, 23), 15), ((38, 22), 14)]
    for (px, py), r in SWMAP:
        lane = px if py == 22 else px + 0.5
        pts = [(51, r), (50.5, r + 0.5), (lane, r + 0.5), (lane, py)]
        if py == 23:
            pts.append((px, 23))
        wire(pts, "sw", lw=1.4)

    # ---------------------------------------------------------------- légende et notes
    items = [("gnd", "GND (rails : fil nu épais)"), ("5v", "+5 V / +VLED"), ("3v3", "+3,3 V"), ("led", "données LEDs (GPIO40)"),
             ("sw", "footswitches"), ("oled", "écran OLED"), ("kat", "Katana (optos)"), ("exp", "pédales d'expression")]
    ax.legend([Line2D([0], [0], color=C[k], lw=2.5) for k, _ in items], [t for _, t in items], loc="upper left",
              bbox_to_anchor=(0.0, 0.06), ncol=4, fontsize=7.5, frameon=False)
    ax.text(-1, -6.2, ("CÂBLAGE" if WIRES else "IMPLANTATION") + " DE LA PLAQUE — vue côté composants · haut = arrière du boîtier · DevKit tourné, USB vers l'arrière",
            fontsize=10, weight="bold")
    ax.text(-1, -4.9, "Fils isolés côté soudures (rails de masse en fil nu). Les fils de J1 passent sous le DevKit, entre les pastilles (demi-rangées). "
                      "Les croisements se font fil isolé par-dessus. L'écran passe au-dessus des rangées 0 à 10 (embases droites : ≈ 15 mm avec la fiche).\n"
                      "ATTENTION : en retournant la plaque pour souder, la gauche et la droite s'inversent. Ordre des broches J1/J3 et côté USB/COM à vérifier sur la sérigraphie.\n"
                      "Embases IDC : ◀ rouge = broche 1 (fil rouge de la nappe, triangle moulé sur la fiche côté ergot) ; encoche du capot côté broches 1-3-5 ; flèche = sortie de la nappe.",
            fontsize=7, va="top")

    if WIRES:
        fig.savefig("./implantation-cablage.png", dpi=140, bbox_inches="tight", facecolor="white")
        fig.savefig("./implantation-cablage.pdf", bbox_inches="tight")
    else:
        fig.savefig("./implantation-plaque.png", dpi=140, bbox_inches="tight", facecolor="white")
        fig.savefig("./implantation-plaque.pdf", bbox_inches="tight")
    plt.close(fig)

for WIRES in (True, False):
    render(WIRES)
print("ok")

"""Gabarit de perçage 1:1 de la façade du pédalier (unités : mm, origine = coin arrière gauche, y vers l'avant)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle

W, D = 400, 200                       # façade
FN_COLS = [40, 105]                   # FN1, FN2 sous l'écran
COLS = [175, 240, 305, 370]           # bloc d'action, entraxe 65
ROW_BACK, ROW_FRONT = 60, 155         # entraxe des rangées 95
LED_OFF = 18                          # LED 18 mm derrière chaque switch
SW_D, LED_D, SCREW_D, OLED_D = 12, 5, 3.5, 3

# OLED 2,42" (mesuré) : circuit 72,4 x 42,7 ; trous Ø3 à 68,5 x 38,7 ; verre 62,3 large, 2,2 épais ;
# zone active 57 x 30, décalée de 1,85 mm vers l'avant
OLED_C = (72.5, 72)            # circuit de y=51 à 93, sous la ligne des LEDs arrière, au-dessus de la plaque
OLED_HOLES = [(OLED_C[0] + sx * 34.25, OLED_C[1] + sy * 19.35) for sx in (-1, 1) for sy in (-1, 1)]
WIN_C = (OLED_C[0], OLED_C[1] + 1.85)
POCKET_W, POCKET_H = 63, 39.5            # évidement côté intérieur (verre + jeu), profondeur ≈ 2,7
STATUS_Y = 42                          # 2 LEDs témoins (USB, BT) au-dessus de l'écran, alignées sur les LEDs SW5–SW8
WIN_W, WIN_H = 58, 31

FACADE_SCREWS = [(8, 8), (W - 8, 8), (8, D - 8), (W - 8, D - 8), (8, D / 2), (W - 8, D / 2), (150, 8), (270, 8), (150, D - 8), (270, D - 8)]
TRAVERSE_Y = (ROW_BACK + ROW_FRONT - LED_OFF) / 2
TRAVERSE_SCREWS = [(207.5, TRAVERSE_Y), (272.5, TRAVERSE_Y), (337.5, TRAVERSE_Y)]
BOARD = (20, 66, 132, 66)               # plaque électronique sous la façade (x, y, l, p)

def cross(ax, x, y, d, label=None, lw=0.4, c="black", lab_dy=None, size=6):
    r = d / 2
    ax.add_patch(Circle((x, y), r, fill=False, lw=lw, color=c))
    e = r + 2.5
    ax.plot([x - e, x + e], [y, y], lw=0.25, color=c)
    ax.plot([x, x], [y - e, y + e], lw=0.25, color=c)
    if label:
        ax.text(x + r + 1.2, y + (lab_dy if lab_dy is not None else -r - 0.8), label, fontsize=size, color=c, va="bottom")

def dim_h(ax, x0, x1, y, txt):
    ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", lw=0.35, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y - 0.8, txt, ha="center", va="bottom", fontsize=6)

def dim_v(ax, x, y0, y1, txt):
    ax.annotate("", (x, y0), (x, y1), arrowprops=dict(arrowstyle="<->", lw=0.35, shrinkA=0, shrinkB=0))
    ax.text(x + 1, (y0 + y1) / 2, txt, ha="left", va="center", fontsize=6, rotation=90)

def draw(ax):
    ax.add_patch(Rectangle((0, 0), W, D, fill=False, lw=0.8))
    ax.text(W / 2, -3, "ARRIÈRE (côté écran, prises jack et USB)", ha="center", fontsize=7)
    ax.text(W / 2, D + 6, "AVANT (côté pied)", ha="center", fontsize=7, va="top")

    # Switches et LEDs
    sws = [(f"SW{i + 1}", x, ROW_FRONT) for i, x in enumerate(COLS)] + \
          [(f"SW{i + 5}", x, ROW_BACK) for i, x in enumerate(COLS)] + \
          [(f"FN{i + 1}", x, ROW_FRONT) for i, x in enumerate(FN_COLS)]
    for name, x, y in sws:
        cross(ax, x, y, SW_D, f"{name}  Ø{SW_D}", lw=0.6)
        cross(ax, x, y - LED_OFF, LED_D, f"LED {name} Ø{LED_D}", size=5)

    # OLED
    ax.add_patch(Rectangle((OLED_C[0] - 36.2, OLED_C[1] - 21.35), 72.4, 42.7, fill=False, lw=0.35, ls=(0, (2, 2)), color="0.4"))
    ax.add_patch(Rectangle((OLED_C[0] - POCKET_W / 2, OLED_C[1] - POCKET_H / 2), POCKET_W, POCKET_H, fill=False, lw=0.5, ls=(0, (4, 1.5)), color="#1f6fc4"))
    ax.text(OLED_C[0] + 43, OLED_C[1] - 16, "circuit OLED 72,4×42,7\n(derrière la façade)\n\névidement côté\nintérieur 63×39,5\nprof. 2,7 (tirets bleus)", fontsize=5, color="0.4", va="top")
    ax.add_patch(Rectangle((WIN_C[0] - WIN_W / 2, WIN_C[1] - WIN_H / 2), WIN_W, WIN_H, fill=True, fc="0.88", lw=0.8, ec="black"))
    ax.text(WIN_C[0], WIN_C[1] - 3, f"FENÊTRE À DÉCOUPER\n{WIN_W} × {WIN_H}", ha="center", va="center", fontsize=6.5, weight="bold")
    ax.text(WIN_C[0], WIN_C[1] + 7.5, "connecteur à droite, bande noire large vers l'arrière", ha="center", va="center", fontsize=4.6)
    for (x, y) in OLED_HOLES:
        cross(ax, x, y, OLED_D)
    ax.text(OLED_HOLES[0][0] - 2, OLED_HOLES[0][1] - 1.5, f"4 × Ø{OLED_D} (vis M2,5)", fontsize=5, ha="right")
    for name, x in (("USB", FN_COLS[0]), ("BT", FN_COLS[1])):
        cross(ax, x, STATUS_Y, LED_D, f"témoin {name} Ø{LED_D}", size=5)

    # Vis de façade (fraisées) et traverse
    for (x, y) in FACADE_SCREWS:
        cross(ax, x, y, SCREW_D, c="0.3")
    ax.text(8 + 3, 8 + 4.5, f"vis de façade Ø{SCREW_D} fraisées", fontsize=5, color="0.3")
    ax.plot([150, W], [TRAVERSE_Y, TRAVERSE_Y], lw=0.3, ls=(0, (6, 3)), color="0.5")
    bx, by, bw, bh = BOARD
    ax.add_patch(Rectangle((bx, by), bw, bh, fill=False, lw=0.4, ls=(0, (1, 2)), color="0.45"))
    ax.text(bx + 2, by + bh - 3, "emplacement de la plaque électronique (sous la façade, 132 × 66)", fontsize=4.8, color="0.45")
    ax.text(W - 3, TRAVERSE_Y - 1.5, "axe de la traverse bois", fontsize=5, color="0.5", ha="right")
    for (x, y) in TRAVERSE_SCREWS:
        cross(ax, x, y, SCREW_D, c="0.3")

    # Cotes
    xs = [0] + FN_COLS + COLS + [W]
    for a, b in zip(xs, xs[1:]):
        dim_h(ax, a, b, D - 14, f"{b - a:g}")
    dim_v(ax, 140, ROW_BACK, ROW_FRONT, f"{ROW_FRONT - ROW_BACK}")
    dim_v(ax, 140, ROW_FRONT, D, f"{D - ROW_FRONT}")
    dim_v(ax, 130, ROW_BACK - LED_OFF, ROW_BACK, f"{LED_OFF}")
    dim_h(ax, OLED_HOLES[0][0], OLED_HOLES[2][0], OLED_C[1] - 25, "68,5")
    dim_v(ax, 140, 0, ROW_BACK, f"{ROW_BACK}")
    dim_v(ax, 24, 0, OLED_HOLES[0][1], f"{OLED_HOLES[0][1]:g}".replace(".", ","))
    dim_v(ax, OLED_C[0] + 41, OLED_HOLES[0][1], OLED_HOLES[1][1], "38,7")

def scale_bar(fig, pw, ph, x, y):
    ax = fig.add_axes([x / pw, y / ph, 102 / pw, 8 / ph]); ax.set_xlim(-1, 101); ax.set_ylim(0, 8); ax.axis("off")
    ax.plot([0, 100], [2, 2], lw=0.8, color="black")
    for t in range(0, 101, 10):
        ax.plot([t, t], [2, 4 if t % 50 else 5], lw=0.5, color="black")
    ax.text(50, 6, "contrôle : ce trait doit mesurer 100 mm", ha="center", fontsize=6)

def page(pdf, pw, ph, x0, x1, title, ox, oy):
    """Affiche la portion [x0, x1] de la façade, coin (x0, 0) placé à (ox, oy) mm du coin haut gauche de la page."""
    fig = plt.figure(figsize=(pw / 25.4, ph / 25.4))
    vw, vh = (x1 - x0), D + 24
    ax = fig.add_axes([ox / pw, 1 - (oy + vh) / ph, vw / pw, vh / ph])
    ax.set_xlim(x0, x1); ax.set_ylim(D + 16, -8); ax.axis("off")
    draw(ax)
    for t in ax.texts + [c for c in ax.get_children() if hasattr(c, 'arrow_patch')]:
        t.set_clip_on(True)
    fig.text(ox / pw, 1 - 6 / ph, title, fontsize=9, weight="bold", va="top")
    fig.text(ox / pw, 1 - 11 / ph, "Imprimer à 100 % (« taille réelle »). Pointer chaque centre avant de percer. Ø12 (switches) à confirmer ; Ø5 pour les LEDs (collées par l'arrière).",
             fontsize=6.5, va="top")
    scale_bar(fig, pw, ph, ox, 8)
    pdf.savefig(fig); plt.close(fig)

with PdfPages("./gabarit-facade-A3.pdf") as pdf:
    page(pdf, 420, 297, -3, W + 3, "Gabarit de façade 1:1 — pédalier 10 switches, écran à gauche (A3 paysage)", 7, 30)

with PdfPages("./gabarit-facade-3xA4.pdf") as pdf:
    page(pdf, 210, 297, -3, 120, "Gabarit 1:1 — feuille 1/3 · recouvrement : colonne FN2", 7, 34)
    page(pdf, 210, 297, 95, 255, "Gabarit 1:1 — feuille 2/3 · superposer FN2 et SW2/SW6", 7, 34)
    page(pdf, 210, 297, 230, W + 3, "Gabarit 1:1 — feuille 3/3 · recouvrement : colonne SW2/SW6", 7, 34)
print("ok")

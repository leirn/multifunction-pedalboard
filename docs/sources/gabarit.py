"""Gabarit de perçage 1:1 de la façade du pédalier (unités : mm, origine = coin arrière gauche, y vers l'avant)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle

W, D = 400, 200                       # façade
COLS = [50, 125, 200, 275, 350]       # entraxe 75
ROW_BACK, ROW_FRONT = 86, 171         # entraxe des rangées 85
LED_OFF = 18                          # LED 18 mm derrière chaque switch
SW_D, LED_D, SCREW_D, OLED_D = 12, 6, 3.5, 2.5

# OLED 2,42" : trous 67 x 38,5 ; circuit ~71 x 42 ; fenêtre décalée de 2 mm vers l'avant
OLED_C = (200, 41)            # circuit de y=20 à 62, hors du cadre bois arrière (18 mm)
OLED_HOLES = [(OLED_C[0] + sx * 33.5, OLED_C[1] + sy * 19.25) for sx in (-1, 1) for sy in (-1, 1)]
WIN_C = (OLED_C[0], OLED_C[1] + 2.0)
WIN_W, WIN_H = 58, 30

FACADE_SCREWS = [(8, 8), (W - 8, 8), (8, D - 8), (W - 8, D - 8), (8, D / 2), (W - 8, D / 2), (W / 2, D - 8), (100, 8), (300, 8), (100, D - 8), (300, D - 8)]
TRAVERSE_Y = (ROW_BACK + ROW_FRONT - LED_OFF) / 2
TRAVERSE_SCREWS = [(87.5, TRAVERSE_Y), (162.5, TRAVERSE_Y), (237.5, TRAVERSE_Y), (312.5, TRAVERSE_Y)]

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
    for i, x in enumerate(COLS):
        for row_y, num in ((ROW_FRONT, i + 1), (ROW_BACK, i + 6)):
            cross(ax, x, row_y, SW_D, f"SW{num}  Ø{SW_D}", lw=0.6)
            cross(ax, x, row_y - LED_OFF, LED_D, f"LED{num} Ø{LED_D}", size=5)

    # OLED
    ax.add_patch(Rectangle((OLED_C[0] - 35.5, OLED_C[1] - 21), 71, 42, fill=False, lw=0.35, ls=(0, (2, 2)), color="0.4"))
    ax.text(OLED_C[0] + 37, OLED_C[1] - 21, "circuit OLED ~71×42\n(derrière la façade)", fontsize=5, color="0.4", va="top")
    ax.add_patch(Rectangle((WIN_C[0] - WIN_W / 2, WIN_C[1] - WIN_H / 2), WIN_W, WIN_H, fill=True, fc="0.88", lw=0.8, ec="black"))
    ax.text(WIN_C[0], WIN_C[1] - 3, f"FENÊTRE À DÉCOUPER\n{WIN_W} × {WIN_H}", ha="center", va="center", fontsize=6.5, weight="bold")
    ax.text(WIN_C[0], WIN_C[1] + 7.5, "connecteur à droite, bande noire large vers l'arrière", ha="center", va="center", fontsize=4.6)
    for (x, y) in OLED_HOLES:
        cross(ax, x, y, OLED_D)
    ax.text(OLED_HOLES[0][0] - 2, OLED_HOLES[0][1] - 1.5, f"4 × Ø{OLED_D} (vis M2)", fontsize=5, ha="right")

    # Vis de façade (fraisées) et traverse
    for (x, y) in FACADE_SCREWS:
        cross(ax, x, y, SCREW_D, c="0.3")
    ax.text(8 + 3, 8 + 4.5, f"vis de façade Ø{SCREW_D} fraisées", fontsize=5, color="0.3")
    ax.plot([0, W], [TRAVERSE_Y, TRAVERSE_Y], lw=0.3, ls=(0, (6, 3)), color="0.5")
    ax.text(W - 3, TRAVERSE_Y - 1.5, "axe de la traverse bois", fontsize=5, color="0.5", ha="right")
    for (x, y) in TRAVERSE_SCREWS:
        cross(ax, x, y, SCREW_D, c="0.3")

    # Cotes
    for a, b in zip([0] + COLS, COLS + [W]):
        dim_h(ax, a, b, D - 14, f"{b - a:g}")
    dim_v(ax, 385, ROW_BACK, ROW_FRONT, f"{ROW_FRONT - ROW_BACK}")
    dim_v(ax, 385, ROW_FRONT, D, f"{D - ROW_FRONT}")
    dim_v(ax, 385, ROW_BACK - LED_OFF, ROW_BACK, f"{LED_OFF}")
    dim_h(ax, OLED_HOLES[0][0], OLED_HOLES[2][0], OLED_C[1] - 25, "67")
    dim_v(ax, 22, 0, ROW_BACK, f"{ROW_BACK}")
    dim_v(ax, 151, 0, OLED_HOLES[0][1], f"{OLED_HOLES[0][1]:g}".replace(".", ","))
    dim_v(ax, OLED_C[0] - 44, OLED_HOLES[0][1], OLED_HOLES[1][1], "38,5")

def scale_bar(fig, pw, ph, x, y):
    ax = fig.add_axes([x / pw, y / ph, 102 / pw, 8 / ph]); ax.set_xlim(-1, 101); ax.set_ylim(0, 8); ax.axis("off")
    ax.plot([0, 100], [2, 2], lw=0.8, color="black")
    for t in range(0, 101, 10):
        ax.plot([t, t], [2, 4 if t % 50 else 5], lw=0.5, color="black")
    ax.text(50, 6, "contrôle : ce trait doit mesurer 100 mm", ha="center", fontsize=6)

def page(pdf, pw, ph, x0, x1, title, ox, oy):
    """Affiche la portion [x0, x1] de la façade, coin (x0, 0) placé à (ox, oy) mm du coin haut gauche de la page."""
    fig = plt.figure(figsize=(pw / 25.4, ph / 25.4))
    vw, vh = (x1 - x0), D + 16
    ax = fig.add_axes([ox / pw, 1 - (oy + vh) / ph, vw / pw, vh / ph])
    ax.set_xlim(x0, x1); ax.set_ylim(D + 16, 0); ax.axis("off")
    draw(ax)
    for t in ax.texts + [c for c in ax.get_children() if hasattr(c, 'arrow_patch')]:
        t.set_clip_on(True)
    fig.text(ox / pw, 1 - 6 / ph, title, fontsize=9, weight="bold", va="top")
    fig.text(ox / pw, 1 - 11 / ph, "Imprimer à 100 % (« taille réelle »). Pointer chaque centre avant de percer. Ø12 (switches) et Ø6 (clips LED) à confirmer sur tes pièces.",
             fontsize=6.5, va="top")
    scale_bar(fig, pw, ph, ox, 8)
    pdf.savefig(fig); plt.close(fig)

with PdfPages("./gabarit-facade-A3.pdf") as pdf:
    page(pdf, 420, 297, -3, W + 3, "Gabarit de façade 1:1 — pédalier 10 switches (A3 paysage)", 7, 30)

with PdfPages("./gabarit-facade-3xA4.pdf") as pdf:
    page(pdf, 210, 297, -3, 135, "Gabarit 1:1 — feuille 1/3 · recouvrement : colonne SW2/SW7", 7, 34)
    page(pdf, 210, 297, 120, 285, "Gabarit 1:1 — feuille 2/3 · superposer SW2/SW7 et SW4/SW9", 7, 34)
    page(pdf, 210, 297, 265, W + 3, "Gabarit 1:1 — feuille 3/3 · recouvrement : colonne SW4/SW9", 7, 34)
print("ok")

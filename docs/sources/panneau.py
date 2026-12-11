"""Panneau arrière (vu de l'arrière) à l'échelle 1:1 sur A3, unités mm."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch

W, H = 290, 55          # paroi arrière, hors patins
YC = 25                 # axe des prises depuis le bas
JACK_D = 9.5
JACKS = [(35, "EXP 1", "pédale d'expression"), (65, "EXP 2", "pédale d'expression"), (100, "KATANA", "FOOT CONTROL")]
USBS = [(215, "USB", "PC / Katana USB"), (255, "COM", "alimentation\nmise à jour")]

def draw(ax):
    ax.add_patch(Rectangle((0, 0), W, H, fill=True, fc="#f3ead9", ec="black", lw=0.9))
    ax.plot([0, W], [5, 5], lw=0.3, ls=(0, (3, 2)), color="0.5")
    ax.text(W - 2, 6, "fond 5 mm", fontsize=5, color="0.5", ha="right")
    for x, name, sub in JACKS:
        ax.add_patch(Circle((x, YC), JACK_D / 2, fill=False, lw=0.8))
        ax.add_patch(Circle((x, YC), 12.5, fill=False, lw=0.3, ls=(0, (2, 2)), color="0.5"))
        ax.plot([x - 8, x + 8], [YC, YC], lw=0.25, color="black"); ax.plot([x, x], [YC - 8, YC + 8], lw=0.25, color="black")
        ax.text(x, YC + 15.5, name, ha="center", fontsize=7, weight="bold")
        ax.text(x, YC - 16.5, sub, ha="center", fontsize=4.8, va="top")
    for x, name, sub in USBS:
        ax.add_patch(FancyBboxPatch((x - 5, YC - 2), 10, 4, boxstyle="round,pad=0,rounding_size=2", fill=False, lw=0.8))
        for sx in (-1, 1):
            ax.add_patch(Circle((x + sx * 14, YC), 1.5, fill=False, lw=0.6))
        ax.plot([x - 8, x + 8], [YC, YC], lw=0.25, color="black"); ax.plot([x, x], [YC - 6, YC + 6], lw=0.25, color="black")
        ax.text(x, YC + 15.5, name, ha="center", fontsize=7, weight="bold")
        ax.text(x, YC - 8, sub, ha="center", fontsize=4.8, va="top")
    # cotes horizontales
    def dh(x0, x1, y, t):
        ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", lw=0.35, shrinkA=0, shrinkB=0))
        ax.text((x0 + x1) / 2, y + 0.8, t, ha="center", fontsize=5.5)
    xs = [0] + [j[0] for j in JACKS] + [u[0] for u in USBS] + [W]
    for a, b in zip(xs, xs[1:]):
        dh(a, b, -6, f"{b - a:g}")
    ax.annotate("", (W + 6, 0), (W + 6, YC), arrowprops=dict(arrowstyle="<->", lw=0.35, shrinkA=0, shrinkB=0))
    ax.text(W + 7, YC / 2, f"{YC}", fontsize=5.5, va="center")
    ax.annotate("", (W + 12, 0), (W + 12, H), arrowprops=dict(arrowstyle="<->", lw=0.35, shrinkA=0, shrinkB=0))
    ax.text(W + 13, H / 2, f"{H}", fontsize=5.5, va="center")
    ax.text(W / 2, H + 4, "PANNEAU ARRIÈRE — vu de l'arrière (gauche/droite inversées par rapport à la façade)",
            ha="center", fontsize=7.5, weight="bold")
    notes = ("Jacks 6,35 stéréo (TRS) : perçage Ø 9,5 (à confirmer sur les embases). Cercle pointillé = lamage intérieur Ø 25.\n"
             "USB-C : lumière 10 × 4 + 2 trous Ø 3 à 28 mm d'entraxe, À ADAPTER à l'embase de rallonge choisie (prendre une USB-C complète, 24 broches).\n"
             "Bois de 15–18 mm trop épais pour les écrous : lamer à la mèche Forstner Ø 25 côté intérieur en laissant 3 mm, ou insérer une plaque alu de 3 mm.\n"
             "USB → port « USB » de la carte (USB MIDI vers le PC ; plus tard, hôte vers le Katana). COM → port « COM » (alimentation, téléversement).")
    ax.text(0, -12, notes, fontsize=5.5, va="top", linespacing=1.6)

def page(path, pw, ph, ox, oy, dpi=None):
    fig = plt.figure(figsize=(pw / 25.4, ph / 25.4))
    x0, x1, y0, y1 = -5, W + 22, -40, H + 10
    ax = fig.add_axes([ox / pw, oy / ph, (x1 - x0) / pw, (y1 - y0) / ph])
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.axis("off"); ax.set_aspect("equal")
    draw(ax)
    if dpi: fig.savefig(path, dpi=dpi, facecolor="white")
    else:
        fig.text(ox / pw, 1 - 10 / ph, "Imprimer à 100 % (taille réelle). Contrôle : la paroi mesure 290 mm.", fontsize=7)
        fig.savefig(path)
    plt.close(fig)

page("./panneau-arriere-A3.pdf", 420, 297, 45, 100)
page("./panneau-arriere.png", 340, 110, 2, 2, dpi=170)
print("ok")

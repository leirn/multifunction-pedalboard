"""Figures du manuel : façade avec LEDs et écran (captures de l'émulateur), panneau arrière, écrans annotés.
Usage : python3 figures.py <dossier des captures png> <dossier de sortie>"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch
from PIL import Image

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
BLUE = "#1f6fc4"

SW = {"SW1": (175, 155), "SW2": (240, 155), "SW3": (305, 155), "SW4": (370, 155),
      "SW5": (175, 60), "SW6": (240, 60), "SW7": (305, 60), "SW8": (370, 60),
      "FN1": (40, 155), "FN2": (105, 155)}
STAT = {"USB": (40, 42), "BT": (105, 42)}
SCR = (72.5, 74)                      # centre de la fenêtre d'écran
COL = {"blue": "#28acf8", "green": "#00fc40", "orange": "#f88c00", "violet": "#c800f8",
       "red": "#ff2020", "white": "#ffffff"}

def led(ax, x, y, state):
    """state = None (éteinte) ou (couleur, vif:bool)"""
    ax.add_patch(Circle((x, y), 4.2, fc="#202022", ec="#0c0c0c", lw=0.8, zorder=3))
    if state is None:
        ax.add_patch(Circle((x, y), 2.6, fc="#3a3a3e", ec="#555", lw=0.4, zorder=4))
        return
    c, bright = state
    c = COL[c]
    if bright:
        for r, a in ((9, 0.10), (6.5, 0.22), (4.5, 0.4)):
            ax.add_patch(Circle((x, y), r, fc=c, ec="none", alpha=a, zorder=4))
        ax.add_patch(Circle((x, y), 2.7, fc=c, ec="white", lw=0.6, zorder=5))
    else:
        ax.add_patch(Circle((x, y), 2.7, fc=c, ec="none", alpha=0.45, zorder=5))

def facade(name, leds, screen, callouts=None, labels=True, title=None):
    fig, ax = plt.subplots(figsize=(8, 4.1))
    ax.set_xlim(-8, 408); ax.set_ylim(212, -12); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 0), 400, 200, boxstyle="round,pad=0,rounding_size=3",
                                fc="#c9ccd1", ec="#6d7076", lw=1.2, zorder=1))
    for (vx, vy) in ((9, 9), (200, 9), (391, 9), (9, 191), (200, 191), (391, 191), (9, 100), (391, 100)):
        ax.add_patch(Circle((vx, vy), 2.2, fc="#9a9da3", ec="#6d7076", lw=0.5, zorder=2))
    # écran
    ax.add_patch(Rectangle((SCR[0] - 31, SCR[1] - 17), 62, 34, fc="#050506", ec="#222", lw=1, zorder=2))
    if screen:
        im = Image.open(os.path.join(SRC, screen + ".png"))
        ax.imshow(im, extent=(SCR[0] - 29, SCR[0] + 29, SCR[1] + 15.3, SCR[1] - 15.3), zorder=3, interpolation="nearest")
    # switches
    for n, (x, y) in SW.items():
        ax.add_patch(Circle((x, y), 9.5, fc="#d9dbe0", ec="#7b7e84", lw=1, zorder=3))
        ax.add_patch(Circle((x, y), 6.2, fc="#eceef1", ec="#9a9da3", lw=0.8, zorder=4))
        ax.add_patch(Circle((x, y), 4.4, fc="#f6f7f9", ec="#b6b9be", lw=0.5, zorder=5))
        led(ax, x, y - 18, leds.get(n))
        if labels:
            ax.text(x, y + 16, n, ha="center", va="center", fontsize=7.5, color="#1b1b1d",
                    family="DejaVu Sans Condensed", weight="bold", zorder=6)
    for n, (x, y) in STAT.items():
        led(ax, x, y, leds.get(n))
        if labels:
            ax.text(x, y + 8.5, n, ha="center", va="center", fontsize=5.8, color="#1b1b1d",
                    family="DejaVu Sans Condensed", weight="bold", zorder=6)
    if callouts:
        for num, (tx, ty), (px, py) in callouts:
            ax.plot([tx, px], [ty, py], color="black", lw=0.7, zorder=7)
            ax.add_patch(Circle((px, py), 1.2, fc="black", zorder=8))
            ax.add_patch(Circle((tx, ty), 6, fc="white", ec="black", lw=0.9, zorder=8))
            ax.text(tx, ty, str(num), ha="center", va="center", fontsize=8, zorder=9, family="DejaVu Sans")
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=220, bbox_inches="tight", pad_inches=0.08, facecolor="white")
    plt.close(fig)

dimall = lambda c: {n: (c, False) for n in SW}

# 1-1 façade avec repères
facade("facade-reperes", {"FN1": ("white", False), "FN2": ("white", False),
       **{f"SW{i}": ("blue", False) for i in range(1, 9)}, "SW6": ("blue", True), "USB": ("green", True), "BT": ("blue", True)},
       "pc-rigs1-bt",
       callouts=[(1, (-2, 100), (50, 80)), (2, (25, -4), (40, 36)), (3, (120, -4), (105, 36)),
                 (4, (40, 204), (40, 166)), (5, (105, 204), (105, 166)), (6, (212, 14), (237, 40)),
                 (7, (140, 118), (167, 148)), (8, (140, 24), (167, 54))])
# menu
m = {"SW1": ("blue", True), "SW2": ("orange", False), "SW3": ("violet", False),
     "FN1": ("white", False), "FN2": ("white", False)}
facade("facade-menu", m, "menu-1")
# MIDI page A
a = {**dimall("blue"), "SW1": ("blue", True), "FN1": ("white", False), "FN2": ("white", False), "USB": ("green", True)}
facade("facade-pagea", a, "pc-rigs1")
# MIDI page B looper
b = {"SW1": ("violet", True), "SW2": ("violet", False), "SW3": ("violet", False), "SW4": ("violet", False),
     "SW5": ("orange", True), "SW6": ("orange", False), "SW7": ("orange", False), "SW8": ("violet", False),
     "FN1": ("orange", True), "FN2": ("white", False), "USB": ("green", True)}
facade("facade-pageb", b, "pc-pageb-rec")
# effets
e = {"SW1": ("green", True), "SW2": ("green", True), "SW3": ("green", False), "SW4": ("violet", False),
     "SW5": ("green", False), "SW6": ("green", False), "SW7": ("green", True), "SW8": ("green", False),
     "FN1": ("white", False), "FN2": ("white", False), "USB": ("green", True)}
facade("facade-effets", e, "pc-effets")
# Katana
k = {"SW1": ("blue", False), "SW2": ("blue", False), "SW5": ("orange", True), "SW6": ("orange", False),
     "SW7": ("orange", False), "SW8": ("orange", False), "FN2": ("white", False), "USB": ("orange", False)}
facade("facade-katana", k, "katana-a1")
# calibration
facade("facade-calib", {"FN1": ("red", True), "FN2": ("green", True)}, "calib-encours")

# panneau arrière (vu de l'arrière)
def rear():
    fig, ax = plt.subplots(figsize=(8, 1.9))
    ax.set_xlim(-6, 406); ax.set_ylim(80, -16); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 400, 55, fc="#c79a63", ec="#7a5a33", lw=1.2))
    for i in range(0, 55, 4):
        ax.plot([0, 400], [i + 1.5, i + 1.2], color="#a87f4d", lw=0.4, alpha=0.6)
    ax.add_patch(Rectangle((0, 50), 400, 5, fc="#b98d58", ec="#7a5a33", lw=0.8))
    items = [(242, "COM", "usb"), (280, "USB", "usb"), (307, "EXP 1", "jack"), (333, "EXP 2", "jack"), (359, "KATANA", "jack")]
    for n, (x, lab, kind) in enumerate(items, 1):
        if kind == "usb":
            ax.add_patch(FancyBboxPatch((x - 11, 25 - 6), 22, 12, boxstyle="round,pad=0,rounding_size=4", fc="#151515", ec="#000"))
            ax.add_patch(FancyBboxPatch((x - 4.4, 25 - 1.6), 8.8, 3.2, boxstyle="round,pad=0,rounding_size=1.5", fc="#bbb", ec="#555", lw=0.5))
            for sx in (-14, 14):
                ax.add_patch(Circle((x + sx, 25), 1.5, fc="#999", ec="#444", lw=0.5))
        else:
            ax.add_patch(Circle((x, 25), 7.5, fc="#d0d0d0", ec="#555", lw=1))
            ax.add_patch(Circle((x, 25), 5.8, fc="#e5e5e5", ec="#888", lw=0.6))
            ax.add_patch(Circle((x, 25), 3.3, fc="#111", ec="#000"))
        ax.text(x, 12, lab, ha="center", fontsize=6.3, family="DejaVu Sans Condensed", weight="bold", color="#2b1d0e")
        ax.plot([x, x], [33 if kind == "jack" else 31, 64], color="black", lw=0.7)
        ax.add_patch(Circle((x, 70), 5, fc="white", ec="black", lw=0.9))
        ax.text(x, 70, str(n), ha="center", va="center", fontsize=7.5)
    ax.annotate("", xy=(20, -8), xytext=(80, -8), arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax.text(50, -11, "côté droit vu de face", ha="center", fontsize=6, style="italic")
    fig.savefig(os.path.join(OUT, "panneau-arriere.png"), dpi=220, bbox_inches="tight", pad_inches=0.08, facecolor="white")
    plt.close(fig)
rear()

# écrans annotés
def annotated(name, screen, notes, left=False):
    im = Image.open(os.path.join(SRC, screen + ".png"))
    w, h = im.size
    fig, ax = plt.subplots(figsize=(7.2, 3.3))
    ax.imshow(im, extent=(0, 128, 64, 0), interpolation="nearest")
    ax.set_xlim(-62, 190); ax.set_ylim(70, -6); ax.set_aspect("equal"); ax.axis("off")
    for num, (px, py), side, ty, text in notes:
        tx = 136 if side == "r" else -8
        ax.plot([px, tx], [py, ty], color=BLUE, lw=0.8)
        ax.add_patch(Circle((px, py), 0.9, fc=BLUE, ec="none", zorder=5))
        ax.text(tx + (2 if side == "r" else -2), ty, text, ha="left" if side == "r" else "right", va="center",
                fontsize=8, family="Liberation Sans Narrow", color="#111")
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=220, bbox_inches="tight", pad_inches=0.08, facecolor="white")
    plt.close(fig)

annotated("ecran-etat", "pc-rigs1-bt", [
    (1, (20, 5), "l", 4, "Page et banque (n° / total)"),
    (2, (110, 4.5), "r", 4, "Connexions actives (USB, BT)"),
    (3, (64, 25), "r", 18, "Dernière action, en grand"),
    (4, (95, 45), "r", 40, "Rangée arrière : SW5 à SW8"),
    (5, (95, 52), "r", 52, "Rangée avant : SW1 à SW4"),
    (6, (18, 60), "l", 60, "Dernier message MIDI envoyé"),
    (7, (45, 45), "l", 46, "Case pleine = switch actif"),
])
annotated("ecran-calib", "calib-encours", [
    (1, (60, 21), "r", 8, "Course déjà parcourue (hachures)"),
    (2, (85, 21), "r", 20, "Position actuelle de la pédale"),
    (3, (118, 21), "r", 30, "OK : course suffisante"),
    (4, (118, 38), "r", 42, "-- : pédale absente ou course trop courte"),
    (5, (20, 60), "l", 60, "Commandes FN1 / FN2"),
])
annotated("ecran-menu", "menu-1", [
    (1, (40, 5), "l", 4, "Titre du menu"),
    (2, (112, 4), "r", 4, "Version du firmware"),
    (3, (64, 18), "r", 18, "Mode sélectionné (surligné)"),
    (4, (12, 31), "l", 31, "Raccourci direct"),
    (5, (30, 60), "l", 60, "Aide des touches"),
])
print("ok")

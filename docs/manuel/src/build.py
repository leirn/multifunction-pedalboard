"""Construit le manuel d'utilisation (PDF A5).

  python3 build.py

1. compile l'émulateur d'écran (tools/ecran) et capture tous les écrans du vrai firmware ;
2. dessine les figures (façade, panneau arrière, écrans annotés) ;
3. génère les onglets latéraux et le logo ;
4. met en page manuel.html en PDF avec WeasyPrint.
"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
GEN = os.path.join(HERE, "gen")
os.makedirs(GEN, exist_ok=True)
ECRAN = os.path.join(ROOT, "tools/ecran")

def run(*cmd, cwd=None):
    subprocess.run(cmd, cwd=cwd, check=True)

# 1. captures d'écran
run("sh", os.path.join(ECRAN, "build.sh"))
run(sys.executable, os.path.join(ECRAN, "render.py"), os.path.join(ECRAN, "out"), os.path.join(GEN, "ecrans"))

# 2. figures
run(sys.executable, os.path.join(HERE, "figures.py"), os.path.join(GEN, "ecrans"), os.path.join(GEN, "fig"))

# 3. onglets et logo
CHAPS = ["PRÉSENTATION", "MISE EN ROUTE", "MODE MIDI", "MODE KATANA", "CALIBRATION",
         "GIG PERFORMER", "PERSONNA-\nLISATION", "ANNEXES"]
BLUE, PALE, INK = "#1f6fc4", "#d7e3f2", "#1f6fc4"
TAB_H, GAP, W_MM, H_MM, TAB_W = 21.0, 1.6, 16.0, 8 * 21.0 + 7 * 1.6, 8.5

def tabs_svg(active, side):
    x = W_MM - TAB_W if side == "R" else 0
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_MM}mm" height="{H_MM}mm" viewBox="0 0 {W_MM} {H_MM}">']
    for i, name in enumerate(CHAPS):
        y = i * (TAB_H + GAP)
        on = i == active
        parts.append(f'<rect x="{x}" y="{y}" width="{TAB_W}" height="{TAB_H}" fill="{BLUE if on else PALE}"/>')
        lines = name.split("\n")
        cx, cy = x + TAB_W / 2, y + TAB_H / 2
        rot = 90 if side == "R" else -90
        for j, line in enumerate(lines):
            off = (j - (len(lines) - 1) / 2) * 2.7
            parts.append(f'<text x="0" y="0" transform="translate({cx + off * (-1 if side == "R" else 1):.2f},{cy:.2f}) rotate({rot})" '
                         f'text-anchor="middle" dominant-baseline="central" font-family="Liberation Sans Narrow" font-weight="bold" '
                         f'font-size="2.5" fill="{"#ffffff" if on else INK}">{line}</text>')
    parts.append("</svg>")
    return "\n".join(parts)

os.makedirs(os.path.join(GEN, "tabs"), exist_ok=True)
for i in range(len(CHAPS)):
    for side in "LR":
        open(os.path.join(GEN, "tabs", f"c{i+1}-{side}.svg"), "w").write(tabs_svg(i, side))

def logo():
    anton = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf", 120)
    arch = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf", 38)
    im = Image.new("RGBA", (900, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((0, -10), "BENJI'S", font=anton, fill=(20, 20, 22, 255))
    w = d.textlength("BENJI'S", font=anton)
    x = w + 22
    d.text((x, 30), "P E D A L B O A R D", font=arch, fill=(20, 20, 22, 255))
    # pastille bleue : un footswitch vu de dessus
    d.ellipse((x, 92, x + 30, 122), fill=(31, 111, 196, 255))
    d.ellipse((x + 9, 101, x + 21, 113), fill=(255, 255, 255, 255))
    d.rectangle((x + 42, 104, x + 42 + d.textlength("P E D A L B O A R D", font=arch) - 42, 110), fill=(31, 111, 196, 255))
    im = im.crop(im.getbbox())
    im.save(os.path.join(GEN, "logo.png"))
logo()
open(os.path.join(GEN, "note.svg"), "w").write(
    '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40">'
    '<circle cx="20" cy="20" r="19" fill="#1f6fc4"/><circle cx="20" cy="20" r="15.5" fill="none" stroke="#fff" stroke-width="1.6"/>'
    '<path d="M12 21 l6 6 l11 -13" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
open(os.path.join(GEN, "warn.svg"), "w").write(
    '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40">'
    '<path d="M20 2 L38 36 L2 36 Z" fill="#e0a100" stroke="#7a5600" stroke-width="1.5" stroke-linejoin="round"/>'
    '<rect x="18" y="13" width="4" height="13" rx="1.5" fill="#1b1b1b"/><circle cx="20" cy="31" r="2.4" fill="#1b1b1b"/></svg>')

# version du firmware
cfg = open(os.path.join(ROOT, "firmware/pedalboard/config.h")).read()
version = re.search(r'FW_VERSION "([^"]+)"', cfg).group(1)

# 4. mise en page
from weasyprint import HTML
html = open(os.path.join(HERE, "manuel.html"), encoding="utf-8").read().replace("{{VERSION}}", version)
out = os.path.join(HERE, "..", "manuel-utilisation.pdf")
HTML(string=html, base_url=HERE).write_pdf(out)
print("ok", os.path.abspath(out))

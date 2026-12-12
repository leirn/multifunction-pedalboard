"""Convertit les captures PBM de l'émulateur en images d'écran OLED agrandies (pixels visibles)."""
import glob, os, sys
from PIL import Image, ImageDraw

def load_pbm(p):
    lines = [l for l in open(p).read().split("\n") if l and not l.startswith("#")]
    w, h = map(int, lines[1].split())
    return w, h, [[c == "1" for c in row] for row in lines[2:2 + h]]

def render(p, out, S=6, G=1, B=14):
    w, h, px = load_pbm(p)
    im = Image.new("RGB", (w * S + 2 * B, h * S + 2 * B), (8, 9, 11))
    d = ImageDraw.Draw(im)
    for y in range(h):
        for x in range(w):
            c = (226, 240, 255) if px[y][x] else (17, 19, 24)
            d.rectangle((B + x * S, B + y * S, B + x * S + S - 1 - G, B + y * S + S - 1 - G), fill=c)
    im.save(out)

if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(src, "*.pbm"))):
        render(p, os.path.join(dst, os.path.basename(p)[:-4] + ".png"))
    print("ok")

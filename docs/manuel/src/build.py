"""Régénère les images du manuel (docs/manuel/img).

  python3 build.py

1. compile l'émulateur d'écran (tools/ecran) et capture les écrans du vrai firmware ;
2. dessine les figures (façade avec LEDs, panneau arrière, écrans annotés).
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
IMG = os.path.join(HERE, "..", "img")
ECRAN = os.path.join(ROOT, "tools/ecran")

def run(*cmd):
    subprocess.run(cmd, check=True)

run("sh", os.path.join(ECRAN, "build.sh"))
run(sys.executable, os.path.join(ECRAN, "render.py"), os.path.join(ECRAN, "out"), os.path.join(IMG, "ecrans"))
run(sys.executable, os.path.join(HERE, "figures.py"), os.path.join(IMG, "ecrans"), IMG)
print("ok", os.path.abspath(IMG))

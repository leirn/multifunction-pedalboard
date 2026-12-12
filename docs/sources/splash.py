"""Écran de démarrage 128x64 (1 bit) : génère firmware/pedalboard/splash.h et un aperçu agrandi splash-ecran.png."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=128,64
F=lambda p,s: ImageFont.truetype(p,s)
ANTON='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
ARCH='/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'

TINY={  # police 4x6 (style u8g2_font_4x6)
'v':["....","....","x.x.","x.x.","x.x.",".x.."],
'.':["....","....","....","....","....",".x.."],
'0':[".x..","x.x.","x.x.","x.x.","x.x.",".x.."],'1':[".x..","xx..",".x..",".x..",".x..","xxx."],
'2':[".x..","x.x.","..x.",".x..","x...","xxx."],'3':["xx..","..x.",".x..","..x.","..x.","xx.."],
'4':["x.x.","x.x.","xxx.","..x.","..x.","..x."],'5':["xxx.","x...","xx..","..x.","..x.","xx.."],
'6':[".xx.","x...","xx..","x.x.","x.x.",".x.."],'7':["xxx.","..x.",".x..",".x..","x...","x..."],
'8':[".x..","x.x.",".x..","x.x.","x.x.",".x.."],'9':[".x..","x.x.","x.x.",".xx.","..x.","xx.."]}
def tiny(px, x, y, s):
    for ch in s:
        g=TINY[ch]
        for j,row in enumerate(g):
            for i,c in enumerate(row):
                if c=='x': px[y+j, x+i]=1
        x+=4

def text_mask(txt, font, spacing=0):
    im=Image.new('L',(400,120),0); d=ImageDraw.Draw(im)
    x=0
    for ch in txt:
        d.text((x,0),ch,font=font,fill=255); x+=d.textlength(ch,font=font)+spacing
    bb=im.getbbox(); return im.crop(bb)

def build(version):
    img=np.zeros((H,W),np.uint8)
    # "BENJI'S" — gros, avec ombre décalée
    im=Image.new('1',(200,80),0); d=ImageDraw.Draw(im); d.fontmode="1"
    fnt=F(ANTON,36); x=0
    for ch in "BENJI'S":
        d.text((x,0),ch,font=fnt,fill=1); x+=d.textlength(ch,font=fnt)+2
    im=im.crop(im.getbbox()); a=np.array(im).astype(np.uint8)
    h,w=a.shape; x0=(W-w)//2; y0=3
    # ombre : contour décalé de 2 px en hachures
    sh=np.zeros_like(img); sh[y0+2:y0+2+h, x0+2:x0+2+w]=a
    yy,xx=np.mgrid[0:H,0:W]; sh=sh&(((xx+yy)%2)==0)
    img|=sh
    # lettres pleines avec liseré noir de 1 px pour se détacher de l'ombre
    let=np.zeros_like(img); let[y0:y0+h,x0:x0+w]=a
    dil=let.copy()
    for dy in(-1,0,1):
        for dx in(-1,0,1): dil|=np.roll(np.roll(let,dy,0),dx,1)
    img[dil==1]=0; img|=let
    # ligne de reflet horizontale dans les lettres (effet chromé)
    img[y0+9, :] &= ~let[y0+9,:] | 0
    img[y0+9][let[y0+9]==1]=0
    # "PEDALBOARD" espacé entre deux filets
    m2=text_mask("PEDALBOARD", F(ARCH,11), spacing=2)
    b=(np.array(m2)>120).astype(np.uint8); h2,w2=b.shape
    x2=(W-w2)//2; y2=40
    img[y2:y2+h2, x2:x2+w2]|=b
    img[y2+h2//2, 2:x2-4]=1; img[y2+h2//2, x2+w2+4:W-2]=1
    img[y2+h2//2-1:y2+h2//2+2, x2-4]=1; img[y2+h2//2-1:y2+h2//2+2, x2+w2+3]=1
    # version en bas à droite
    if version:
        vw=4*len(version)-1
        tiny(img, W-vw-1, H-7, version)
    return img

import os, re
HERE=os.path.dirname(os.path.abspath(__file__))
cfg=open(os.path.join(HERE,'../../firmware/pedalboard/config.h')).read()
ver="v"+re.search(r'FW_VERSION "([^"]+)"',cfg).group(1)
# bitmap XBM pour le firmware (sans la version, dessinée à l'exécution en u8g2_font_4x6_tr)
logo=build(None)
rows=[]
for y in range(H):
    for x0 in range(0,W,8):
        rows.append(sum(int(logo[y,x0+b])<<b for b in range(8)))
hdr="// Généré par docs/sources/splash.py — ne pas éditer à la main.\n#pragma once\n#include <Arduino.h>\n\n"
hdr+="constexpr uint8_t SPLASH_W = 128, SPLASH_H = 64;\nstatic const unsigned char SPLASH_XBM[] PROGMEM = {\n"
for i in range(0,len(rows),16):
    hdr+="  "+", ".join(f"0x{v:02x}" for v in rows[i:i+16])+",\n"
hdr+="};\n"
open(os.path.join(HERE,'../../firmware/pedalboard/splash.h'),'w').write(hdr)
img=build(ver)
# rendu OLED agrandi : pixels carrés avec interstice
S=8; G=1
out=Image.new('RGB',(W*S+40,H*S+40),(12,12,14))
d=ImageDraw.Draw(out)
d.rectangle((16,16,W*S+23,H*S+23),fill=(0,0,0))
for y in range(H):
    for x in range(W):
        c=(225,240,255) if img[y,x] else (14,16,20)
        d.rectangle((20+x*S,20+y*S,20+x*S+S-1-G,20+y*S+S-1-G),fill=c)
out.save('./splash-ecran.png')
print("ok", img.sum())

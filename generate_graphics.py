#!/usr/bin/env python3
"""Generate lightweight atmospheric graphics for Sandip Global Journey Atlas."""
from PIL import Image, ImageDraw, ImageFilter
import random, math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'assets'
OUT.mkdir(exist_ok=True)
random.seed(27)
W, H = 1920, 1080
im = Image.new('RGBA', (W, H), (2, 7, 18, 255))
pix = im.load()
# Subtle blue-violet nebula glow, computed with soft radial fields.
for y in range(H):
    for x in range(W):
        a = math.exp(-(((x-W*.72)/(W*.36))**2 + ((y-H*.38)/(H*.52))**2)*2.2)
        b = math.exp(-(((x-W*.18)/(W*.28))**2 + ((y-H*.8)/(H*.38))**2)*2.8)
        pix[x,y] = (int(2+5*a+3*b), int(7+20*a+7*b), int(18+34*a+23*b), 255)
# Star points with varied size and restrained brightness.
d = ImageDraw.Draw(im, 'RGBA')
for _ in range(520):
    x, y = random.randrange(W), random.randrange(H)
    r = random.choices([0,1,2], [0.80,0.18,0.02])[0]
    alpha = random.randint(65,180)
    col = random.choice([(160,205,255,alpha),(130,225,255,alpha),(220,230,255,alpha)])
    d.ellipse((x-r,y-r,x+r,y+r), fill=col)
# A few soft glints.
for x,y in [(310,190),(1480,250),(1710,780),(890,120),(520,850)]:
    d.ellipse((x-2,y-2,x+2,y+2), fill=(190,230,255,210))
    d.line((x-12,y,x+12,y), fill=(120,190,255,65), width=1)
    d.line((x,y-12,x,y+12), fill=(120,190,255,65), width=1)
im.save(OUT/'deep-space-atmosphere.png', optimize=True)

# A transparent fine grain overlay for glass panels.
grain = Image.new('RGBA', (512,512), (255,255,255,0))
gp = grain.load()
for y in range(512):
    for x in range(512):
        v = random.randint(0, 255)
        gp[x,y] = (210,225,255, 10 if v > 128 else 4)
gr = grain.filter(ImageFilter.GaussianBlur(.25))
gr.save(OUT/'glass-grain.png', optimize=True)
print('Generated:', OUT/'deep-space-atmosphere.png', OUT/'glass-grain.png')

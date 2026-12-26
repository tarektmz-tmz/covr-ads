"""Cover: one hero watch, one Rolex logo, bright boutique. python3 cover.py OUT.jpg"""
import sys, build as b
from PIL import Image, ImageFilter, ImageDraw
W, H = b.W, b.H
im = Image.open(b.R + 'backgrounds/rolex/rolex_05_wave_wall.jpg').convert('RGB'); im = im.crop((0, round(im.height * .225), round(im.width * .62), round(im.height * .62)))
s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(4))
cv = b.ImageEnhance.Brightness(im).enhance(1.55).convert('RGBA')
# ONE Rolex logo only (crown + the word ROLEX), big and clear (Tarek 26 Dec)
t = b.txt('FORMER ROLEX EMPLOYEE', b.F(52, 'SemiBold'), b.WHITE, 5); b.paste(cv, t, W / 2, 272)
b.paste(cv, b.plaque(400), W / 2, 455)
# decoy watches, NOT in the reel (Tarek 26 Dec: make people curious)
for n, x, h, a in (('cover_pepsi', 240, 560, 7), ('cover_batman', 840, 560, -7), ('cover_panda', 540, 690, 0)):
    b.paste(cv, b.cut(n, h).rotate(a, expand=True, resample=Image.BICUBIC), x, 950 + (30 if a else 0))
L1, L2 = sys.argv[2:4] if len(sys.argv) > 3 else ('NEVER BUY THESE', 'AT RETAIL')
b.paste(cv, b.fit(L1, 900, 160, b.WHITE, stroke=9), W / 2, 1375)
y = b.box(860, 170, b.YEL + (255,), 18); b.put(y, b.fit(L2, 780, 150, b.INK), y.height / 2); b.paste(cv, y, W / 2, 1555)
cv.convert('RGB').save(sys.argv[1], quality=93)

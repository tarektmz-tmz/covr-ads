"""Cover: one hero watch, Rolex logo + gold crowns around it, bright boutique. python3 cover.py OUT.jpg"""
import sys, build as b
from PIL import Image, ImageFilter, ImageDraw
W, H = b.W, b.H
im = Image.open(b.R + 'backgrounds/rolex/rolex_05_wave_wall.jpg').convert('RGB'); im = im.crop((0, round(im.height * .225), round(im.width * .78), round(im.height * .80)))
s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(4))
cv = b.ImageEnhance.Brightness(im).enhance(1.55).convert('RGBA')
def cr(x, y, w, ang):
    c = b.crownimg(w, (240, 205, 110)).rotate(ang, expand=True, resample=Image.BICUBIC); p = 24
    o = Image.new('RGBA', (c.width + 2 * p, c.height + 2 * p)); a = Image.new('L', o.size, 0); a.paste(c.getchannel('A'), (p + 4, p + 6)); o.putalpha(a.filter(ImageFilter.GaussianBlur(8))); o.alpha_composite(c, (p, p)); b.paste(cv, o, x, y)
for a in ((205, 640, 150, 14), (875, 640, 150, -14), (165, 890, 120, 8), (915, 890, 120, -8), (215, 1120, 150, 14), (865, 1120, 150, -14)): cr(*a)
b.paste(cv, b.plaque(330), W / 2, 420); b.paste(cv, b.cut(b.SC[0][2], 760), W / 2, 905)
t = b.txt('FORMER ROLEX EMPLOYEE', b.F(50, 'SemiBold'), b.WHITE, 5); b.paste(cv, t, W / 2, 278)
b.paste(cv, b.fit('NEVER BUY THESE', 900, 160, b.WHITE, stroke=9), W / 2, 1375)
y = b.box(860, 170, b.YEL + (255,), 18); b.put(y, b.fit('AT RETAIL', 780, 150, b.INK), y.height / 2); b.paste(cv, y, W / 2, 1555)
cv.convert('RGB').save(sys.argv[1], quality=93)

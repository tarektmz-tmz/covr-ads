"""Cover v2 (Tarek 27 Dec: different from the 'never buy at retail' one; 3 blurred watches: a Day-Date + two other sport models). python3 cover.py OUT.jpg"""
import sys, build as b
from PIL import Image, ImageFilter
W, H = b.W, b.H
im = Image.open(b.R + 'backgrounds/rolex/rolex_06_window.jpg').convert('RGB'); im = im.crop((round(im.width * .12), 0, round(im.width * .88), round(im.height * .76)))
s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(7))
cv = b.ImageEnhance.Brightness(im).enhance(.62).convert('RGBA')
def soft(im, r):
    p = im.convert('RGBa').filter(ImageFilter.GaussianBlur(r)).convert('RGBA'); al = p.getchannel('A'); q = b.ImageEnhance.Brightness(p.convert('RGB')).enhance(1.08).convert('RGBA'); q.putalpha(al); return q
b.paste(cv, b.plaque(300), W / 2, 350)
c = b.box(900, 400, b.WHITE, 34); b.put(c, b.fit('6 ROLEX WATCHES', 820, 150, b.INK), 30 + 100)
y = b.box(840, 180, b.RED + (255,), 20, pad=0); b.put(y, b.fit('LOST THEIR VALUE', 780, 150, b.WHITE), 90); b.put(c, y, 30 + 285); b.paste(cv, c, W / 2, 680)
for n, x, h, a in (('cover_starbucks', 240, 610, 9), ('cover_daytona_blue', 840, 610, -9), ('cover_daydate_green_ombre', 540, 700, 0)):
    b.paste(cv, soft(b.cut(n, h).rotate(a, expand=True, resample=Image.BICUBIC), 13), x, 1240 + (15 if a else 0))
b.paste(cv, b.txt('FORMER ROLEX EMPLOYEE', b.F(66), b.YEL, 7), W / 2, 1622)
cv.convert('RGB').save(sys.argv[1], quality=93)

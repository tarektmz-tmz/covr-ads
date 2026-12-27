"""Cover (different from the retail and lost-value ones): bright green boutique, white/green title, 3 blurred watches. python3 cover.py OUT.jpg"""
import sys, build as b
from PIL import Image, ImageFilter
W, H = b.W, b.H
im = Image.open(b.R + 'backgrounds/rolex/rolex_03_green_chairs.jpg').convert('RGB'); s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); x = (im.width - W) // 2
cv = b.ImageEnhance.Brightness(im.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(7))).enhance(.95).convert('RGBA')
def soft(im, r): return im.convert('RGBa').filter(ImageFilter.GaussianBlur(r)).convert('RGBA')
b.paste(cv, b.plaque(270), W / 2, 335)
for n, x, h, a in (('up3_skydweller_green_336934', 235, 600, 9), ('up1_pepsi_126710blro', 845, 600, -9), ('up5_daydate_rose_ombre_228235', 540, 690, 0)):
    b.paste(cv, soft(b.cut(n, h).rotate(a, expand=True, resample=Image.BICUBIC), 13), x, 800 + (15 if a else 0))
c = b.box(900, 400, b.GREEN + (255,), 34); b.put(c, b.fit('5 ROLEX WATCHES', 820, 150, b.WHITE), 30 + 100)
y = b.box(840, 180, b.YEL + (255,), 20, pad=0); b.put(y, b.fit('ALWAYS GOING UP', 640, 150, b.INK), 90, 355)
d = b.ImageDraw.Draw(y); d.line((705, 130, 785, 50), fill=b.GREEN, width=20); d.polygon([(800, 35), (735, 45), (790, 100)], fill=b.GREEN)
b.put(c, y, 30 + 285); b.paste(cv, c, W / 2, 1335); b.paste(cv, b.txt('FORMER ROLEX EMPLOYEE', b.F(66), b.YEL, 7), W / 2, 1622)
cv.convert('RGB').save(sys.argv[1], quality=93)

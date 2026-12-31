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
def soft(im, r):   # premultiplied blur, so the steel stays bright
    p = im.convert('RGBa').filter(ImageFilter.GaussianBlur(r)).convert('RGBA'); al = p.getchannel('A'); q = b.ImageEnhance.Brightness(p.convert('RGB')).enhance(1.12).convert('RGBA'); q.putalpha(al); return q
# watches blurred + red title (Tarek 26 Dec, final cover style)
for n, x, h, a in (('2_skydweller_336938_black_jubilee', 245, 520, 7), ('5_daydate40_228348rbr_black_diamond', 835, 520, -7), ('1_gmt_126715chnr_black', 540, 620, 0)):
    b.paste(cv, b.cut(n, h).rotate(a, expand=True, resample=Image.BICUBIC), x, 905 + (20 if a else 0))
c = b.box(900, 330, b.RED + (255,), 26); b.put(c, b.fit('NEVER BUY THESE', 840, 150, b.WHITE), 30 + 92); b.put(c, b.fit('AT RETAIL', 840, 176, b.WHITE), 30 + 238); b.paste(cv, c, W / 2, 1362)
for t, y in (('YOU LOSE MONEY THE MOMENT YOU', 1578), ('WALK OUT OF THE ROLEX BOUTIQUE', 1646)): b.paste(cv, b.fit(t, 880, 60, b.WHITE, stroke=6), W / 2, y)
cv.convert('RGB').save(sys.argv[1], quality=93)

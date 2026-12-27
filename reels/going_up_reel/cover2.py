"""Professional covers (Tarek 27 Dec): dark boutique, watches rising on steps, clear title '5 WATCHES ALWAYS GOING UP IN VALUE'.
python3 cover2.py OUT.jpg blur|clear"""
import sys, build as b, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
W, H = b.W, b.H; blur = sys.argv[2] == 'blur'; LIME = (84, 214, 140); GOLD = (226, 190, 110)
im = Image.open(b.R + 'backgrounds/rolex/rolex_05_wave_wall.jpg').convert('RGB'); im = im.crop((0, round(im.height * .225), im.width, im.height)); s = max(W / im.width, H / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); x = (im.width - W) // 2; im = im.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(10))
a = np.asarray(im).astype(float) * .62; y = np.arange(H)[:, None, None]; k = np.clip((y - 780) / 420, 0, 1) * .93; k = np.maximum(k, np.clip((330 - y) / 330, 0, 1) * .6)
cv = Image.fromarray((a * (1 - k) + np.array([5, 20, 15]) * k).clip(0, 255).astype(np.uint8)).convert('RGBA')
g = Image.new('L', (W, H)); ImageDraw.Draw(g).ellipse((90, 420, 990, 1140), fill=95); gl = Image.new('RGBA', (W, H), (70, 190, 150, 0)); gl.putalpha(g.filter(ImageFilter.GaussianBlur(130))); cv.alpha_composite(gl)
# rising steps, one watch on each
xs = (225, 540, 855); tops = (1090, 1020, 950)
st = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(st)
for cx, t in zip(xs, tops):
    for yy in range(t, t + 131): d.line((cx - 148, yy, cx + 148, yy), fill=(0, 120, 74, int(235 * (1 - (yy - t) / 130) ** 1.2)))
    d.line((cx - 148, t, cx + 148, t), fill=LIME + (255,), width=5)
cv.alpha_composite(st)
for n, cx, t, h in (('up3_skydweller_green_336934', xs[0], tops[0], 520), ('up2_daytona_panda_126500ln', xs[1], tops[1], 520), ('up5_daydate_rose_ombre_228235', xs[2], tops[2], 520)):
    w = b.cut(n, h)
    if blur: w = w.convert('RGBa').filter(ImageFilter.GaussianBlur(9)).convert('RGBA')
    b.paste(cv, w, cx, t - h / 2 + 6)
b.paste(cv, b.plaque(230), W / 2, 318)
def spaced(t, f, c, sp):
    w = int(sum(f.getlength(ch) + sp for ch in t)); im = Image.new('RGBA', (w, 90)); d = ImageDraw.Draw(im); x = 0
    for ch in t: d.text((x, 0), ch, font=f, fill=c); x += f.getlength(ch) + sp
    return im.crop(im.getbbox())
b.paste(cv, b.fit('5 WATCHES', 880, 190, b.WHITE), W / 2, 1228)
b.paste(cv, b.fit('ALWAYS GOING UP', 880, 190, LIME), W / 2, 1385)
v = b.fit('IN VALUE', 560, 150, b.WHITE); ar = Image.new('RGBA', (480, 480)); q = ImageDraw.Draw(ar); q.line((50, 420, 330, 140), fill=LIME, width=64); q.polygon([(430, 40), (190, 70), (400, 280)], fill=LIME); ar = ar.resize((120, 120), Image.LANCZOS)
tw = v.width + 30 + 120; b.paste(cv, v, W / 2 - tw / 2 + v.width / 2, 1522); b.paste(cv, ar, W / 2 + tw / 2 - 60, 1522)
b.paste(cv, spaced('FORMER ROLEX EMPLOYEE', b.F(40, 'SemiBold'), GOLD, 7), W / 2, 1638)
cv.convert('RGB').save(sys.argv[1], quality=94)

"""AV=<cut-outs> python3 cover.py OUT.jpg : one Rolex logo, blurred watches, red title, him in front."""
import sys, os, reel as X
from PIL import Image, ImageFilter
B = X.B; cv = B.bgload('rolex_05_wave_wall'); a = (cv.width - 1080) // 2; b = (cv.height - 1920) // 2; cv = cv.crop((a, b, a + 1080, b + 1920)).convert('RGBA')
for n, x, h, r in ((X.GW[0], 180, 600, 9), (X.GW[2], 900, 600, -9), (X.GW[1], 540, 680, 0)): B.paste(cv, B.cut(n, h).rotate(r, Image.BICUBIC, expand=True).filter(ImageFilter.GaussianBlur(13)), x, 745)
B.paste(cv, B.plaque(230), 540, 335)
im = Image.open(X.AV + f"{int(os.environ.get('FR', 240)):05d}.png"); im = im.resize((round(im.width * 1.385), round(im.height * 1.385)), Image.LANCZOS); B.paste(cv, im, 540, 482 + im.height / 2)
def pill(t, c, w, s, fg): i = B.fit(t, w, s, fg); q = B.box(i.width + 90, i.height + 60, c + (255,), 28); B.put(q, i, q.height / 2); return q
B.paste(cv, pill('MANY ROLEX', X.WH, 600, 104, X.INK), 540, 1340); B.paste(cv, pill('DROP IN VALUE', X.RED, 740, 128, X.WH), 540, 1484)
B.paste(cv, pill("DON'T RISK YOUR SAVINGS", X.INK, 800, 96, X.WH), 540, 1612)
cv.convert('RGB').save(sys.argv[1], quality=94)

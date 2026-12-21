"""FACE cover template (LEFT grid column): his avatar frame + 2 store watches,
"FORMER ROLEX EMPLOYEE" small on top, bold white headline, key words on a yellow bar.
Usage: python3 build.py frame.png watch1.png watch2.png bg.jpg "LINE 1" "HIGHLIGHT LINE" out.jpg
Watch PNGs: transparent store images (Shopify AVIF -> PNG). 1080x1920, all text in the grid band y 240-1680."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from rembg import new_session, remove

frame, w1, w2, bgp, L1, L2, out = sys.argv[1:8]
W, H = 1080, 1920
OSW = '/home/user/covr-ads/reels/remakes/assets/oswald.ttf'
YEL = (255, 214, 0)

def font(size, weight='Bold'):
    f = ImageFont.truetype(OSW, size)
    try: f.set_variation_by_name(weight)
    except Exception: pass
    return f

# background: brand boutique, darkened + soft blur
bg = Image.open(bgp).convert('RGB').resize((W, H))
bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(6))).enhance(.6)
cv = bg.convert('RGBA')

# him: cut out of the avatar frame
fr = Image.open(frame).convert('RGB').resize((W, H))
m = remove(fr, session=new_session('u2net_human_seg'), only_mask=True)
m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(2))
me = fr.convert('RGBA'); me.putalpha(m)
bb = m.getbbox(); me = me.crop((bb[0], bb[1], bb[2], bb[1] + int((bb[3] - bb[1]) * .62)))  # head + chest
# him SMALL in the bottom-right corner, like his own Face reels; bottom fades into the headline
TW = 460; me = me.resize((TW, round(me.height * TW / me.width)), Image.LANCZOS)
al = np.asarray(me.getchannel('A')).astype(np.float32); n = int(me.height * .2)
al[-n:] *= np.linspace(1, 0, n)[:, None] ** 1.3; me.putalpha(Image.fromarray(al.astype(np.uint8)))
ME_POS = (990 - TW, 1345 - me.height)
# 2 store watches with a soft glow, either side of him
def watch(p, cx, cy, size, ang):
    im = Image.open(p).convert('RGBA'); im = im.crop(im.getbbox())
    im.thumbnail((size, size), Image.LANCZOS); im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    glow = Image.new('RGBA', (W, H), 0); g = Image.new('L', (W, H), 0)
    ImageDraw.Draw(g).ellipse((cx - size * .55, cy - size * .55, cx + size * .55, cy + size * .55), fill=120)
    glow.putalpha(g.filter(ImageFilter.GaussianBlur(70)));
    glow = Image.composite(Image.new('RGBA', (W, H), (255, 236, 170, 255)), glow, g.filter(ImageFilter.GaussianBlur(70)))
    cv.alpha_composite(glow)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').point(lambda a: a * .5).filter(ImageFilter.GaussianBlur(14)))
    cv.alpha_composite(sh, (cx - im.width // 2 + 10, cy - im.height // 2 + 18))
    cv.alpha_composite(im, (cx - im.width // 2, cy - im.height // 2))
watch(w1, 345, 670, 490, 8)
watch(w2, 735, 670, 490, -8)
cv.alpha_composite(me, ME_POS)

# dark gradient behind the headline
gr = np.zeros((H, W), np.float32); a, b = 1080, 1720
gr[a:b] = np.linspace(0, 1, b - a)[:, None] ** 1.3; gr[b:] = 1
cv.alpha_composite(Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (gr * 215).astype(np.uint8)]), 'RGBA'))

d = ImageDraw.Draw(cv)
def fit(txt, maxw, start, weight='Bold'):
    s = start
    while font(s, weight).getlength(txt) > maxw: s -= 2
    return font(s, weight)

# small top line
ft = font(40, 'Medium'); tag = 'FORMER ROLEX EMPLOYEE'
tw = ft.getlength(tag) + 14 * (len(tag) - 1); x = (W - tw) / 2; y = 262
for ch in tag:
    d.text((x + 2, y + 2), ch, font=ft, fill=(0, 0, 0, 160)); d.text((x, y), ch, font=ft, fill=(255, 255, 255)); x += ft.getlength(ch) + 14
d.line(((W - tw) / 2, y + 62, (W + tw) / 2, y + 62), fill=YEL, width=4)

# headline: white line(s), then highlight line on the yellow bar
f1 = fit(L1, 880, 132); f2 = fit(L2, 820, 132)
h1 = f1.getbbox(L1); h2 = f2.getbbox(L2)
y2 = 1395; y1 = y2 - (h1[3] - h1[1]) - 40
d.text((W / 2, y1), L1, font=f1, fill=(255, 255, 255), anchor='mt', stroke_width=2, stroke_fill=(0, 0, 0))
bw = f2.getlength(L2) + 56; bh = (h2[3] - h2[1]) + 40
bx = (W - bw) / 2; by = y2 - 10
d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=10, fill=YEL)
d.text((W / 2, by + bh / 2), L2, font=f2, fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
# round Rolex logo (white circle) under the headline: hook
D = 132; cy0 = int(by + bh + 16)
lg = Image.open('/home/user/covr-ads/reels/engine/ref2/awc-logo3-rolex.png').convert('RGBA'); lg.thumbnail((int(D * .72), int(D * .72)), Image.LANCZOS)
sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).ellipse((W / 2 - D / 2, cy0 + 6, W / 2 + D / 2, cy0 + D + 6), fill=150)
cv.alpha_composite(Image.composite(Image.new('RGBA', (W, H), (0, 0, 0, 255)), Image.new('RGBA', (W, H), 0), sh.filter(ImageFilter.GaussianBlur(10))))
ImageDraw.Draw(cv).ellipse((W / 2 - D / 2, cy0, W / 2 + D / 2, cy0 + D), fill=(255, 255, 255))
cv.alpha_composite(lg, (int(W / 2 - lg.width / 2), int(cy0 + D / 2 - lg.height / 2)))
print('logo y', cy0, '->', cy0 + D)
cv.convert('RGB').save(out, quality=92)
print('saved', out, 'headline y', y1, '->', by + bh)

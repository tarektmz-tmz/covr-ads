"""Knowledge cover (middle column) for the Pepsi 1954 reel: green Rolex boutique bg, Rolex circle top right
(cut from our Saros cover), small Rolex logo above the headline, store photo of the Pepsi, white + mint headline."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D = os.path.dirname(os.path.abspath(__file__)); R = D + '/../..'
W, H = 1080, 1920; MINT = (120, 230, 180)
def osw(s):
    f = ImageFont.truetype(R + '/reels/remakes/assets/oswald.ttf', s)
    try: f.set_variation_by_name('Bold')
    except Exception: pass
    return f
ref = Image.open(R + '/reels/publish/sky_dweller_saros_cover_9x16.jpg').convert('RGB')
bg = Image.open(R + '/reels/backgrounds/rolex/rolex_05_wave_wall.jpg').convert('RGB').resize((W, H))
cv = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(2))).enhance(.62).convert('RGBA')
g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((160, 380, 920, 1140), fill=100)
cv.alpha_composite(Image.composite(Image.new('RGBA', (W, H), (255, 236, 190, 255)), Image.new('RGBA', (W, H), 0), g.filter(ImageFilter.GaussianBlur(90))))
wt = Image.open(D + '/pepsi.png').convert('RGBA'); wt.thumbnail((620, 620), Image.LANCZOS)
sh = Image.new('RGBA', wt.size, 0); sh.putalpha(wt.getchannel('A').point(lambda a: a * .5).filter(ImageFilter.GaussianBlur(16)))
x, y = (W - wt.width) // 2, 780 - wt.height // 2
cv.alpha_composite(sh, (x + 12, y + 22)); cv.alpha_composite(wt, (x, y))
def circ(c, r):  # cut a round badge from the Saros cover
    m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    im = ref.crop((c[0] - r, c[1] - r, c[0] + r, c[1] + r)).convert('RGBA'); im.putalpha(m); return im
cv.alpha_composite(circ((855, 420), 138), (855 - 138, 300 - 138))
logo = np.asarray(ref.crop((450, 1130, 630, 1270))).astype(np.float32)
al = np.clip((logo[..., 0] - logo[..., 2] - 12) * 4, 0, 255).astype(np.uint8)  # keep only the gold logo
lg = Image.fromarray(np.dstack([logo.astype(np.uint8), al]), 'RGBA'); cv.alpha_composite(lg, (450, 1110))
gr = np.zeros((H, W), np.float32); a, b = 1150, 1650; gr[a:b] = np.linspace(0, 1, b - a)[:, None] ** 1.2; gr[b:] = 1
cv.alpha_composite(Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (gr * 190).astype(np.uint8)]), 'RGBA'))
d = ImageDraw.Draw(cv)
def line(t, y, fill, s=104):
    while osw(s).getlength(t) > 860: s -= 2
    d.text((W / 2 + 3, y + 4), t, font=osw(s), fill=(0, 0, 0), anchor='mt'); d.text((W / 2, y), t, font=osw(s), fill=fill, anchor='mt')
line('IN 1954, ROLEX SOLD', 1260, (255, 255, 255)); line('PILOTS A', 1385, (255, 255, 255)); line('RADIOACTIVE BEZEL.', 1510, MINT)
out = R + '/reels/publish/pepsi_1954_cover_9x16.jpg'; cv.convert('RGB').save(out, quality=92); print(out)

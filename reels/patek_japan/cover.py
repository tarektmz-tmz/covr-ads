"""Knowledge cover (middle column) for the Patek in Japan reel: Patek boutique bg, brand circle top right,
watch in the centre, white + mint headline at the bottom. Out: reels/publish/patek_japan_part1_cover_9x16.jpg"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D = os.path.dirname(os.path.abspath(__file__)); R = D + '/../..'
W, H = 1080, 1920; MINT = (120, 230, 180)
OSW = R + '/reels/remakes/assets/oswald.ttf'
def osw(s):
    f = ImageFont.truetype(OSW, s)
    try: f.set_variation_by_name('Bold')
    except Exception: pass
    return f
SER = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', s)
bg = Image.open(R + '/reels/backgrounds/patek/patek_01_salon.jpg').convert('RGB').resize((W, H))
cv = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(2))).enhance(.62).convert('RGBA')
# soft glow + watch
g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((140, 420, 940, 1220), fill=110)
cv.alpha_composite(Image.composite(Image.new('RGBA', (W, H), (255, 236, 190, 255)), Image.new('RGBA', (W, H), 0), g.filter(ImageFilter.GaussianBlur(90))))
wt = Image.open(R + '/stories/video/img/7259887861831.png').convert('RGBA'); wt = wt.crop(wt.getbbox()); wt.thumbnail((760, 760), Image.LANCZOS)
sh = Image.new('RGBA', wt.size, 0); sh.putalpha(wt.getchannel('A').point(lambda a: a * .5).filter(ImageFilter.GaussianBlur(16)))
x, y = (W - wt.width) // 2, 820 - wt.height // 2
cv.alpha_composite(sh, (x + 12, y + 22)); cv.alpha_composite(wt, (x, y))
d = ImageDraw.Draw(cv)
# brand circle top right
cx, cy, r = 880, 330, 105
d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255))
for j, t in enumerate(['PATEK', 'PHILIPPE']):
    f = SER(36); d.text((cx, cy - 22 + j * 44), t, font=f, fill=(25, 25, 25), anchor='mm')
# bottom gradient + headline
import numpy as np
gr = np.zeros((H, W), np.float32); a, b = 1150, 1700; gr[a:b] = np.linspace(0, 1, b - a)[:, None] ** 1.2; gr[b:] = 1
cv.alpha_composite(Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (gr * 200).astype(np.uint8)]), 'RGBA'))
d = ImageDraw.Draw(cv)
def line(t, y, fill, s=112):
    while osw(s).getlength(t) > 860: s -= 2
    d.text((W / 2 + 3, y + 4), t, font=osw(s), fill=(0, 0, 0), anchor='mt'); d.text((W / 2, y), t, font=osw(s), fill=fill, anchor='mt')
line('A SHORT HISTORY OF', 1300, (255, 255, 255)); line('PATEK IN JAPAN', 1430, MINT); line('PART 1 OF 3', 1565, (255, 255, 255), 60)
out = R + '/reels/publish/patek_japan_part1_cover_9x16.jpg'; cv.convert('RGB').save(out, quality=92); print(out)

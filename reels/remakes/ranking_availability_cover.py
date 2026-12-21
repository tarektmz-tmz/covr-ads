import sys
sys.path.insert(0, '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/ref2')
from lib import osw, text_img, paste, glow, load_watch, MINT, WHITE
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import numpy as np
from rembg import new_session, remove
O = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/rm8/'
W, H = 1080, 1920; YEL = (255, 212, 0)
RED = (236, 92, 84); ORANGE = (242, 158, 72); GOLD = (226, 196, 140)
bg = Image.open('/home/user/covr-ads/reels/backgrounds/rolex/rolex_04_green_chairs_sq.jpg').convert('RGB')
s = max(W / bg.width, H / bg.height); bg = bg.resize((round(bg.width * s), round(bg.height * s)))
x0 = (bg.width - W) // 2; y0 = (bg.height - H) // 2; bg = bg.crop((x0, y0, x0 + W, y0 + H))
cv = ImageEnhance.Brightness(bg).enhance(.36).convert('RGBA')
# him
fr = Image.open(O + 'cand/c56.jpg').convert('RGB')
m = remove(fr, session=new_session('u2net_human_seg'), only_mask=True)
ma = np.asarray(m).astype(np.float32); px = np.asarray(fr).astype(np.float32)
R = slice(680, 800)
ma[680:848, 630:760] = 0
reg = ma[R, 360:410]; reg *= ~((px[R, 360:410, 0] - px[R, 360:410, 1]) > 35); ma[R, 360:410] = reg
m = Image.fromarray(ma.astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2))
me = fr.convert('RGBA'); me.putalpha(m); me = me.crop((90, 420, 990, 1920))
me = me.resize((round(me.width * 1.0), round(me.height * 1.0)), Image.LANCZOS)
a = np.asarray(me.getchannel('A')).astype(np.float32); n = int(me.height * .22)
a[-n:] *= np.linspace(1, 0, n)[:, None] ** 1.3; me.putalpha(Image.fromarray(a.astype(np.uint8)))
paste(cv, glow(1100, 1100, 70), W / 2, 1200)
cv.alpha_composite(me, ((W - me.width) // 2, 1920 - me.height + 90))
# watches beside him
for f, x, y, h in (('dd', 170, 1250, 340), ('pepsi', 910, 1250, 340)):
    paste(cv, glow(420, 420, 110), x, y); paste(cv, load_watch(O + f'img/{f}.png', h), x, y)
# top shade for text
g = Image.new('L', (1, H), 0)
for yy in range(H): g.putpixel((0, yy), int(200 * max(0, 1 - yy / 820) ** 1.2))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 255)); sh.putalpha(g.resize((W, H))); cv = Image.alpha_composite(cv, sh)
paste(cv, text_img([('FORMER ROLEX EMPLOYEE', WHITE)], osw(40, b'SemiBold')), W / 2, 300)
paste(cv, text_img([('RANKING ROLEX', WHITE)], osw(118, b'Bold')), W / 2, 420)
f2 = osw(128, b'Bold'); dd_ = ImageDraw.Draw(cv); bb = dd_.textbbox((0, 0), 'AVAILABILITY', font=f2)
tw, th = bb[2] - bb[0], bb[3] - bb[1]; cx, cy = W / 2, 566
dd_.rectangle([cx - tw / 2 - 26, cy - th / 2 - 18, cx + tw / 2 + 26, cy + th / 2 + 18], fill=YEL + (255,))
dd_.text((cx - tw / 2 - bb[0], cy - th / 2 - bb[1]), 'AVAILABILITY', font=f2, fill=(12, 12, 12))
paste(cv, text_img([('AT RETAIL', WHITE)], osw(118, b'Bold')), W / 2, 712)
# tier pills
d = ImageDraw.Draw(cv); x = 291
for name, col in (('IMPOSSIBLE', RED), ('HARD', ORANGE), ('MEDIUM', GOLD), ('EASY', MINT)):
    ti = text_img([(name, (14, 14, 14))], osw(34, b'SemiBold'), shadow=False); w = ti.width + 10
    d.rounded_rectangle([x, 1598, x + w, 1652], radius=14, fill=col + (245,)); cv.alpha_composite(ti, (x + 5, 1598 + (54 - ti.height) // 2)); x += w + 16
print('pills end x', x)
cv.convert('RGB').save(O + 'cover_9x16.jpg', quality=92)

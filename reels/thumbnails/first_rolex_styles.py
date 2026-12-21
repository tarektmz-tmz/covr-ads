"""4 thumbnail style tests for 'Buying your first Rolex? Start here.' (21 Dec 2026).
Same title text in all 4 (Tarek's words); only the visual hook changes. 1080x1920, text inside grid band y 240-1680."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from rembg import new_session, remove
A = sys.argv[1]  # assets dir
OUT = sys.argv[2]
W, H = 1080, 1920
OSW = '/home/user/covr-ads/reels/remakes/assets/oswald.ttf'
INT = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
SER = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
YEL = (255, 214, 0); GRN = (0, 96, 57)
T1, T2 = "BUYING YOUR FIRST ROLEX?", "START HERE"
SUB = "What every first-time buyer should know\nbefore buying their first Rolex"

def osw(s, w='Bold'):
    f = ImageFont.truetype(OSW, s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
def bg(name, bright=.55, blur=6):
    b = Image.open(f'/home/user/covr-ads/reels/backgrounds/rolex/{name}').convert('RGB').resize((W, H))
    return ImageEnhance.Brightness(b.filter(ImageFilter.GaussianBlur(blur))).enhance(bright).convert('RGBA')
def wimg(n, size, ang=0):
    im = Image.open(f'{A}/{n}.png').convert('RGBA'); im.thumbnail((size, size), Image.LANCZOS)
    return im.rotate(ang, expand=True, resample=Image.BICUBIC) if ang else im
def put(cv, im, cx, cy, glow=True):
    if glow:
        g = Image.new('L', (W, H), 0); r = max(im.size) * .55
        ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=110)
        cv.alpha_composite(Image.composite(Image.new('RGBA', (W, H), (255, 236, 170, 255)), Image.new('RGBA', (W, H), 0), g.filter(ImageFilter.GaussianBlur(60))))
    sh = Image.new('RGBA', im.size, 0); sh.putalpha(im.getchannel('A').point(lambda a: a * .5).filter(ImageFilter.GaussianBlur(12)))
    cv.alpha_composite(sh, (int(cx - im.width / 2 + 8), int(cy - im.height / 2 + 16)))
    cv.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
_me = {}
def me(frame, frac):
    if frame not in _me:
        fr = Image.open(f'{A}/{frame}').convert('RGB'); fr = fr.resize((1080, round(fr.height * 1080 / fr.width)))
        m = remove(fr, session=new_session('u2net_human_seg'), only_mask=True).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(2))
        im = fr.convert('RGBA'); im.putalpha(m); _me[frame] = im.crop(m.getbbox())
    im = _me[frame]; return im.crop((0, 0, im.width, int(im.height * frac)))
def fade(im, part=.2):
    al = np.asarray(im.getchannel('A')).astype(np.float32); n = int(im.height * part)
    al[-n:] *= np.linspace(1, 0, n)[:, None] ** 1.3; im.putalpha(Image.fromarray(al.astype(np.uint8))); return im
def ctext(d, y, t, f, fill='white', stroke=0, sc='black', sp=0):
    if sp:
        ws = [d.textlength(c, font=f) for c in t]; tw = sum(ws) + sp * (len(t) - 1); x = (W - tw) / 2
        for c, w in zip(t, ws): d.text((x, y), c, font=f, fill=fill); x += w + sp
        return
    tw = d.textlength(t, font=f); d.text(((W - tw) / 2, y), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
def fit(t, maxw, s0, w='Bold'):
    s = s0
    while osw(s, w).getlength(t) > maxw: s -= 2
    return osw(s, w)
def bar(cv, y, t, f, color=YEL, tc='white', pad=(36, 14)):
    d = ImageDraw.Draw(cv); bb = d.textbbox((0, 0), t, font=f, stroke_width=5)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]; x0 = (W - tw) / 2 - pad[0]
    d.rounded_rectangle((x0, y, x0 + tw + 2 * pad[0], y + th + 2 * pad[1]), 14, fill=color)
    d.text(((W - tw) / 2 - bb[0], y + pad[1] - bb[1]), t, font=f, fill=tc, stroke_width=5, stroke_fill='black')
    return y + th + 2 * pad[1]
def kicker(cv, y):
    d = ImageDraw.Draw(cv); f = osw(40, 'Medium'); ctext(d, y, "FORMER ROLEX EMPLOYEE", f, sp=9)
    tw = sum(d.textlength(c, font=f) for c in "FORMER ROLEX EMPLOYEE") + 9 * 20
    d.rectangle(((W - tw) / 2, y + 56, (W + tw) / 2, y + 61), fill=YEL)
def grad(cv, y0, a=235):
    g = Image.new('L', (1, H), 0)
    for y in range(y0, H): g.putpixel((0, y), min(a, int(a * (y - y0) / 260)))
    cv.alpha_composite(Image.composite(Image.new('RGBA', (W, H), (0, 0, 0, 255)), Image.new('RGBA', (W, H), 0), g.resize((W, H))))
def subline(cv, y, size=36, fill=(235, 235, 235)):
    d = ImageDraw.Draw(cv); f = ImageFont.truetype(INT, size)
    for i, l in enumerate(SUB.split('\n')): ctext(d, y + i * (size + 12), l, f, fill=fill)

# ---------- S1: Face cover style (current, approved) ----------
cv = bg('rolex_05_wave_wall.jpg'); kicker(cv, 300)
put(cv, wimg('dj', 420, 8), 330, 760); put(cv, wimg('panda', 420, -8), 750, 760)
grad(cv, 1050); m = fade(me('green.jpg', .55)); m = m.resize((440, round(m.height * 440 / m.width))); cv.alpha_composite(m, (990 - 440, 1330 - m.height))
d = ImageDraw.Draw(cv); f = fit(T1, 860, 120); ctext(d, 1270, T1, f, stroke=4)
y = bar(cv, 1400, T2, osw(112)); subline(cv, y + 24)
cv.convert('RGB').save(f'{OUT}/style1_face_cover.jpg', quality=92)

# ---------- S2: Staircase entry -> luxury, arrow on #1 ----------
cv = bg('rolex_03_green_chairs.jpg', .45); d = ImageDraw.Draw(cv)
kicker(cv, 270); f = fit(T1, 860, 130); ctext(d, 360, T1, f, stroke=4)
yb = bar(cv, 500, T2, osw(104))
steps = [('dj', 200, 1240), ('sub', 370, 1140), ('batman', 540, 1040), ('panda', 710, 940), ('dd', 875, 840)]
lab = ['ENTRY', '', '', '', 'LUXURY']
for i, (n, x, y) in enumerate(steps):
    put(cv, wimg(n, 225), x, y, glow=(i == 0))
    dd = ImageDraw.Draw(cv); c = YEL if i == 0 else 'white'
    dd.ellipse((x - 30, y + 128, x + 30, y + 188), fill=c)
    dd.text((x - dd.textlength(str(i + 1), font=osw(42)) / 2, y + 131), str(i + 1), font=osw(42), fill='black')
    if lab[i]: dd.text((x - dd.textlength(lab[i], font=osw(34, 'Medium')) / 2, y + 194), lab[i], font=osw(34, 'Medium'), fill=c)
# yellow arrow from the START HERE bar down to watch #1
dd = ImageDraw.Draw(cv); ax = 200
dd.line((ax, yb + 30, ax, 1080), fill=YEL, width=12); dd.polygon([(ax - 34, 1070), (ax + 34, 1070), (ax, 1118)], fill=YEL)
grad(cv, 1380, 210); m = fade(me('green.jpg', .55)); m = m.resize((300, round(m.height * 300 / m.width))); cv.alpha_composite(m, (990 - 300, 1500 - m.height))
subline(cv, 1540, 32)
cv.convert('RGB').save(f'{OUT}/style2_staircase.jpg', quality=92)

# ---------- S3: Big face, one watch, curiosity ----------
cv = bg('rolex_06_window.jpg', .5); m = fade(me('e.jpg', .62), .25); m = m.resize((760, round(m.height * 760 / m.width)))
cv.alpha_composite(m, (W - 760 + 120, 1250 - m.height))
put(cv, wimg('panda', 470, 10), 290, 820)
d = ImageDraw.Draw(cv); kicker(cv, 270)
grad(cv, 1050); f = fit(T1, 860, 130); ctext(d, 1270, T1, f, stroke=4)
y = bar(cv, 1400, T2, osw(112)); subline(cv, y + 24)
cv.convert('RGB').save(f'{OUT}/style3_big_face.jpg', quality=92)

# ---------- S4: Premium guide cover (Rolex green, serif) ----------
cv = Image.new('RGBA', (W, H), GRN + (255,)); g = Image.new('L', (W, H), 0)
ImageDraw.Draw(g).ellipse((-300, 300, W + 300, 1500), fill=120); cv.alpha_composite(Image.composite(Image.new('RGBA', (W, H), (40, 150, 100, 255)), Image.new('RGBA', (W, H), 0), g.filter(ImageFilter.GaussianBlur(160))))
d = ImageDraw.Draw(cv); ctext(d, 280, "FORMER ROLEX EMPLOYEE", osw(40, 'Medium'), fill=(214, 186, 110), sp=9)
fs = ImageFont.truetype(SER, 92); ctext(d, 370, "BUYING YOUR", fs); ctext(d, 480, "FIRST ROLEX?", fs)
fa = ImageFont.truetype(SER, 64); ctext(d, 610, "— START HERE —", fa, fill=(214, 186, 110))
for i, (n, x) in enumerate([('dj', 190), ('sub', 400), ('batman', 610), ('panda', 820)]):
    put(cv, wimg(n, 260), x + 35, 1000, glow=False)
put(cv, wimg('dd', 330), 540, 1330)
subline(cv, 1560, 34, fill=(225, 235, 228))
cv.convert('RGB').save(f'{OUT}/style4_guide_green.jpg', quality=92)

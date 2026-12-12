"""Rolex's Long Game reel (own script, own visuals, store photos). Usage: python3 build.py out.mp4 [stills t1,t2,..]
Layout copies the reference: full-screen visual changes, one big serif word in the middle, presenter (avatar) bottom, switching sides."""
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

L = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/ref9/lg/'
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
BG = '/home/user/covr-ads/reels/backgrounds/rolex/'
W, H, FPS = 1080, 1920, 30
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
OSW = SCR + 'ref2/oswald.ttf'
WHITE = (255, 255, 255); MINT = (120, 230, 190); GOLD = (214, 178, 96); RED = (225, 70, 70); GREY = (170, 170, 170)
AVATAR = os.environ.get('AVATAR')            # later: path to cut-out avatar video frames (RGBA png dir)
PLACEHOLDER = AVATAR is None
AV_N = len(os.listdir(AVATAR)) if AVATAR and os.path.isdir(AVATAR) else 0

words = []
for ln in open(L + 'words.txt'):
    w, s, e = ln.rstrip('\n').split('\t'); words.append((w, float(s), float(e)))
DUR = words[-1][2] + 1.6

def f_osw(s): return ImageFont.truetype(OSW, s)
def f_ser(s): return ImageFont.truetype(SERIF, s)

def text_img(parts, font, shadow=True, pad=16):
    """parts: [(text, colour)] on one line"""
    d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    tw = int(sum(d0.textlength(t, font=font) for t, _ in parts)); asc, desc = font.getmetrics()
    im = Image.new('RGBA', (tw + pad * 2, asc + desc + pad * 2), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh); x = pad
        for t, _ in parts: d.text((x + 3, pad + 4), t, font=font, fill=(0, 0, 0, 230)); x += d.textlength(t, font=font)
        sh = sh.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(sh)
    d = ImageDraw.Draw(im); x = pad
    for t, c in parts: d.text((x, pad), t, font=font, fill=c + (255,)); x += d.textlength(t, font=font)
    return im

def watch(name, h):
    im = Image.open(L + f'img/{name}.png').convert('RGBA'); im = im.crop(im.getbbox())
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

def glow(r, a=90):
    g = Image.new('RGBA', (r * 2, r * 2), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([0, 0, r * 2, r * 2], fill=(255, 255, 255, a))
    return g.filter(ImageFilter.GaussianBlur(r // 3))

def bg_img(path, br=.5, blur=0):
    im = Image.open(path).convert('RGB'); s = max(W * 1.12 / im.width, H * 1.12 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    im = ImageEnhance.Brightness(im).enhance(br)
    a = np.asarray(im).astype(np.float32)
    # darker bottom for the avatar + caption
    yy = np.linspace(0, 1, a.shape[0])[:, None, None]; a *= (1 - .55 * np.clip((yy - .55) / .45, 0, 1) ** 1.2)
    return a.astype(np.uint8)

def dark_bg(c1=(14, 16, 18), c2=(28, 34, 32)):
    yy = np.linspace(0, 1, int(H * 1.12))[:, None]; a = np.zeros((int(H * 1.12), int(W * 1.12), 3), np.float32)
    for i in range(3): a[..., i] = c1[i] + (c2[i] - c1[i]) * yy
    return a.astype(np.uint8)

def card(lines, w=900, fill=(0, 0, 0, 150), size=64, gap=14):
    ims = [text_img(l, f_osw(size), shadow=False) for l in lines]
    h = sum(i.height for i in ims) + gap * (len(ims) - 1) + 60
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle([0, 0, w - 1, h - 1], 28, fill=fill)
    y = 30
    for i in ims: c.alpha_composite(i, ((w - i.width) // 2, y)); y += i.height + gap
    return c

# ---------- scenes: (start, bg array, avatar side, [elements]) ; element = (img, cx, cy, t_in_abs, anim)
def T(word_idx): return words[word_idx][1]
def widx(token, after=0.0):
    for i, (w, s, e) in enumerate(words):
        if s >= after - 1e-3 and w.strip('.,:;"\'').lower() == token.lower(): return i
    raise KeyError(token)
def t(token, after=0.0): return words[widx(token, after)][1]

S = []
def scene(start, bg, side, els, kb=1): S.append(dict(start=start, bg=bg, side=side, els=els, kb=kb))

# 1 hook
title = Image.new('RGBA', (1000, 330), (0, 0, 0, 0))
a = text_img([("Rolex's", WHITE)], f_ser(130)); title.alpha_composite(a, ((1000 - a.width) // 2, 0))
b = text_img([("LONG GAME", WHITE)], f_ser(150)); title.alpha_composite(b, ((1000 - b.width) // 2, 140))
scene(0, bg_img(BG + 'rolex_06_window.jpg', .62), 'left', [(title, 540, 470, 0.0, 'pop'),
      (text_img([('THE END OF THE STEEL SPORTS ERA?', MINT)], f_osw(52)), 540, 700, t('steel'), 'rise')])
# 2 not the end of Sub / Daytona
g = glow(330, 70)
scene(t('Not'), bg_img(BG + 'rolex_02_round_table.jpg', .42), 'right', [
    (g, 300, 640, t('Not'), 'fade'), (g, 780, 640, t('Not'), 'fade'),
    (watch('sub', 640), 300, 640, t('Submariner'), 'rise'), (watch('daytona', 640), 780, 640, t('Daytona'), 'rise'),
    (text_img([('SUBMARINER', WHITE)], f_osw(48)), 300, 1010, t('Submariner'), 'rise'), (text_img([('DAYTONA', WHITE)], f_osw(48)), 780, 1010, t('Daytona'), 'rise')])
# 3 the end of the mania
scene(t('The', 6), dark_bg(), 'left', [(card([[('NOT THE WATCHES.', WHITE)], [('THE ', WHITE), ('MANIA.', MINT)]], size=92), 540, 620, t('The', 6), 'pop')])
# 4 pandemic
scene(t('During'), bg_img(BG + 'rolex_05_wave_wall.jpg', .45), 'right', [
    (text_img([('2020 – 2021', MINT)], f_osw(80)), 540, 330, t('During'), 'rise'),
    (text_img([('THE PANDEMIC WATCH BOOM', WHITE)], f_osw(56)), 540, 420, t('pandemic'), 'rise'),
    (glow(360, 80), 540, 780, t('steel'), 'fade'), (watch('panda', 620), 540, 790, t('steel', 8), 'pop')])
# 5 multiples of retail
scene(t('Daytonas'), bg_img(BG + 'rolex_05_wave_wall.jpg', .38), 'left', [
    (glow(360, 80), 540, 640, t('Daytonas'), 'fade'), (watch('panda', 680), 540, 640, t('Daytonas'), 'fade'),
    (card([[('SOLD FOR', GREY)], [('MULTIPLES OF RETAIL', GOLD)]], w=760, size=70), 540, 1020, t('multiples'), 'pop')])
# 6 impossible to buy
sold = card([[('SOLD OUT', RED)]], w=520, fill=(0, 0, 0, 190), size=90).rotate(-8, expand=True, resample=Image.BICUBIC)
scene(t('Submariners'), bg_img(BG + 'rolex_01_wave_counter.jpg', .4), 'right', [
    (watch('sub', 600), 300, 620, t('Submariners'), 'rise'), (watch('gmt', 600), 780, 620, t('GMTs'), 'rise'),
    (text_img([('SUBMARINER', WHITE)], f_osw(46)), 300, 960, t('Submariners'), 'rise'), (text_img([('GMT-MASTER II', WHITE)], f_osw(46)), 780, 960, t('GMTs'), 'rise'),
    (sold, 540, 600, t('impossible'), 'stamp')])
# 7 market chart (own drawing, shape only)
def chart():
    c = Image.new('RGBA', (960, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    pass
    xs = np.linspace(0, 1, 200); x0, x1, yb, yt = 40, 920, 620, 270
    def v(u):  # 2019 .. 2025, peak spring 2022 (u≈.5), now > 1/3 below peak
        return .18 + .82 * math.exp(-((u - .5) / .16) ** 2) if u <= .5 else .55 + .45 * math.exp(-((u - .5) / .13) ** 2)
    pts = [(x0 + (x1 - x0) * u, yb - (yb - yt) * v(u)) for u in xs]
    d.line([(x0, yb + 6), (x1, yb + 6)], fill=(90, 90, 90), width=3)
    for i, yr in enumerate(['2019', '2020', '2021', '2022', '2023', '2024', '2025']):
        x = x0 + (x1 - x0) * i / 6; d.text((x - 34, yb + 20), yr, font=f_osw(34), fill=GREY)
    return c, pts
ch, pts = chart()
peak = text_img([('PEAK · SPRING 2022', MINT)], f_osw(44))
drop = card([[('MORE THAN ', WHITE), ('1/3 DOWN', RED)]], w=600, size=56)
scene(t('Then'), dark_bg(), 'left', [(text_img([('PRE-OWNED WATCH PRICES', WHITE)], f_osw(56)), 540, 270, t('Then'), 'rise'), (ch, 540, 560, t('Then'), 'fade'), ('LINE', pts, (540, 560), t('market'), t('since') + .3),
      (peak, 790, 420, t('peaked'), 'rise'), (drop, 540, 1020, t('fallen'), 'pop')])
# 8 hype / taste
scene(t('Hype'), bg_img(BG + 'rolex_03_green_chairs.jpg', .4), 'right', [
    (card([[('HYPE ', WHITE), ("DOESN'T LAST.", MINT)]], size=80), 540, 470, t('Hype'), 'pop'),
    (card([[('TASTE ', WHITE), ('CHANGES.', MINT)]], size=80), 540, 680, t('Taste'), 'pop'),
    (text_img([('AND ROLEX KNOWS IT.', GOLD)], f_osw(60)), 540, 890, t('And', 22), 'rise')])
# 9 dressier
def chip(txt, col=WHITE, w=None):
    i = text_img([(txt, col)], f_osw(50), shadow=False); w = w or i.width + 50
    c = Image.new('RGBA', (w, i.height + 24), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle([0, 0, w - 1, c.height - 1], 40, fill=(0, 0, 0, 170), outline=col + (255,), width=3)
    c.alpha_composite(i, ((w - i.width) // 2, 12)); return c
tank = Image.new('RGBA', (220, 300), (0, 0, 0, 0)); ImageDraw.Draw(tank).rounded_rectangle([20, 20, 200, 280], 24, outline=GOLD + (255,), width=10)
scene(t('The', 23.4), bg_img(BG + 'rolex_06_window.jpg', .4), 'left', [
    (text_img([('DRESSIER', WHITE)], f_ser(130)), 540, 330, t('dressier'), 'pop'),
    (glow(300, 70), 540, 700, t('Smaller'), 'fade'), (watch('y1908', 520), 540, 700, t('Smaller'), 'rise'),
    (chip('SMALLER'), 250, 1030, t('Smaller'), 'pop'), (chip('GOLD', GOLD), 540, 1030, t('gold'), 'pop'), (chip('TANK SHAPES'), 830, 1030, t('tank'), 'pop')])
# 10 young buyers
def arrow():
    c = Image.new('RGBA', (820, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    for i in range(7):
        h = 90 + i * 55; x = 40 + i * 108; d.rounded_rectangle([x, 470 - h, x + 76, 470], 10, fill=MINT + (90 + i * 23,))
    return c
scene(t('Young'), dark_bg((12, 18, 16), (20, 40, 34)), 'right', [
    (text_img([('YOUNG BUYERS', WHITE)], f_osw(76)), 540, 320, t('Young'), 'rise'),
    (text_img([('BUY MORE DRESS WATCHES', MINT)], f_osw(64)), 540, 410, t('dress'), 'rise'),
    (arrow(), 540, 780, t('every'), 'grow')])
# 11 1908 2023
scene(t('Rolex', 30.0), bg_img(BG + 'rolex_02_round_table.jpg', .4), 'left', [
    (text_img([('ROLEX NOTICED.', WHITE)], f_osw(70)), 540, 300, t('Rolex', 30.0), 'rise'),
    (glow(330, 80), 540, 700, t('2023'), 'fade'), (watch('y1908', 640), 540, 700, t('2023'), 'pop'),
    (text_img([('2023 · PERPETUAL ', WHITE), ('1908', GOLD)], f_osw(60)), 540, 1050, t('1908'), 'rise')])
# 12 Settimo 2025
scene(t('In', 34.5), bg_img(BG + 'rolex_02_round_table.jpg', .36), 'right', [
    (glow(330, 80), 540, 680, t('In', 34.5), 'fade'), (watch('settimo', 700), 540, 680, t('In', 34.5), 'pop'),
    (text_img([('2025 · NEW GOLD BRACELET', GOLD)], f_osw(60)), 540, 1050, t('brand'), 'rise'),
    (text_img([('SETTIMO', WHITE)], f_osw(52)), 540, 300, t('gold', 36), 'rise')])
# 13 Land-Dweller
scene(t('launched', 37.5), bg_img(BG + 'rolex_03_green_chairs.jpg', .38), 'left', [
    (text_img([('LAND-DWELLER', WHITE)], f_osw(78)), 540, 300, t('Land-Dweller'), 'rise'),
    (glow(320, 80), 540, 660, t('Land-Dweller'), 'fade'), (watch('ld36', 600), 540, 660, t('Land-Dweller'), 'pop'),
    (chip('SLIMMER'), 250, 1030, t('slimmer'), 'pop'), (chip('INTEGRATED', MINT), 560, 1030, t('integrated'), 'pop'), (chip('36 MM', GOLD), 860, 1030, t('36'), 'pop')])
# 14 2025 best performing: not Daytona / GMT
def xed(name):
    w = watch(name, 520); d = ImageDraw.Draw(w); d.line([(20, 40), (w.width - 20, w.height - 40)], fill=RED + (255,), width=22)
    d.line([(w.width - 20, 40), (20, w.height - 40)], fill=RED + (255,), width=22); return w
scene(t('In', 42.5), dark_bg(), 'right', [
    (text_img([('2025 · BEST PERFORMING ROLEX', WHITE)], f_osw(58)), 540, 300, t('In', 42.5), 'rise'),
    (watch('daytona', 520), 300, 650, t('best'), 'rise'), (watch('gmt', 520), 780, 650, t('collections'), 'rise'),
    (xed('daytona'), 300, 650, t('GMT') + .25, 'fade'), (xed('gmt'), 780, 650, t('GMT') + .45, 'fade')])
# 15 bars: Date / Cellini / Datejust (WatchCharts, full-year 2025)
def bars():
    c = Image.new('RGBA', (960, 640), (0, 0, 0, 0)); return c
scene(t('They', 47.0), bg_img(BG + 'rolex_05_wave_wall.jpg', .34), 'left', [
    (text_img([('NOT THE DAYTONA.', WHITE)], f_osw(66)), 540, 280, t('They', 47.0), 'rise'),
    (text_img([('THE "BORING" ONES.', MINT)], f_osw(66)), 540, 360, t('boring'), 'rise'),
    ('BARS', [('DATE', 7.1, t('Date')), ('CELLINI', 6.1, t('Cellini')), ('DATEJUST', 5.2, t('Datejust'))], (540, 760)),
    (text_img([('WATCHCHARTS · FULL YEAR 2025', GREY)], f_osw(34)), 540, 440, t('Date'), 'fade')])
# 16 Bucherer
scene(t('Rolex', 50.6), bg_img(BG + 'rolex_01_wave_counter.jpg', .36), 'right', [
    (card([[('2023', MINT)], [('ROLEX BUYS', WHITE)], [('BUCHERER', GOLD)]], w=760, size=96), 540, 560, t('bought'), 'pop'),
    (text_img([("ONE OF THE WORLD'S BIGGEST WATCH RETAILERS", WHITE)], f_osw(40)), 540, 860, t('one', 52), 'rise'),
    (text_img([('A WINDOW INTO WHAT PEOPLE BUY', MINT)], f_osw(46)), 540, 950, t('see'), 'rise')])
# 17 no shareholders / foundation
scene(t('And', 56.4), dark_bg((16, 14, 10), (36, 30, 18)), 'left', [
    (card([[('NO SHAREHOLDERS', WHITE)]], w=820, size=86), 540, 360, t('shareholders'), 'pop'),
    (text_img([('OWNED BY THE', GREY)], f_osw(50)), 540, 610, t('owned'), 'rise'),
    (text_img([('HANS WILSDORF', GOLD)], f_ser(104)), 540, 720, t('Hans'), 'rise'),
    (text_img([('FOUNDATION', GOLD)], f_ser(104)), 540, 840, t('Foundation'), 'rise')])
# 18 decades
scene(t('Nobody'), dark_bg((16, 14, 10), (36, 30, 18)), 'right', [
    (text_img([('NO "NEXT QUARTER" PRESSURE', WHITE)], f_osw(58)), 540, 330, t('Nobody'), 'rise'),
    (text_img([('2030', GREY)], f_osw(110)), 300, 640, t('decades') - .1, 'pop'), (text_img([('2040', WHITE)], f_osw(110)), 540, 760, t('decades') + .15, 'pop'),
    (text_img([('2050', GOLD)], f_osw(110)), 780, 880, t('decades') + .4, 'pop'),
    (text_img([('THINKS IN DECADES', MINT)], f_osw(62)), 540, 1060, t('think'), 'rise')])
# 19 the long game
scene(t("That's"), bg_img(BG + 'rolex_06_window.jpg', .5), 'left', [(title, 540, 560, t("That's"), 'pop')])
# 20 CTA
scene(t('Land-Dweller', 65.0), bg_img(BG + 'rolex_01_wave_counter.jpg', .42), 'right', [
    (glow(310, 90), 540, 560, t('Land-Dweller', 65.0), 'fade'), (watch('ld40', 600), 540, 560, t('Land-Dweller', 65.0), 'pop'),
    (text_img([('LAND-DWELLER 40  127334', WHITE)], f_osw(60)), 540, 900, t('Land-Dweller', 65.0), 'rise'),
    (text_img([('AED 89,500', MINT)], f_osw(90)), 540, 985, t('89,500'), 'pop'),
    (text_img([('DUBAI, UAE · AVAILABLE NOW', WHITE)], f_osw(48)), 540, 1070, t('Available'), 'rise')])

for i, s in enumerate(S): s['end'] = S[i + 1]['start'] if i + 1 < len(S) else DUR

# ---------- caption words (one big serif word, like the reference)
CAP = {}
def cap_img(w):
    w = w.strip(',.:;')
    if w not in CAP: CAP[w] = np.asarray(text_img([(w, WHITE)], f_ser(92), pad=24))
    return CAP[w]
logo = Image.open(SCR + 'ref2/awc_white.png').convert('RGBA'); logo = logo.crop(logo.getbbox())
logo = np.asarray(logo.resize((150, round(logo.height * 150 / logo.width)), Image.LANCZOS))

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def blend(fr, im, x, y, alpha=1.0):
    h, w = im.shape[:2]; x0, y0 = int(x), int(y); x1, y1 = max(0, x0), max(0, y0); x2, y2 = min(W, x0 + w), min(H, y0 + h)
    if x2 <= x1 or y2 <= y1 or alpha <= 0: return
    src = im[y1 - y0:y2 - y0, x1 - x0:x2 - x0].astype(np.float32); a = src[..., 3:4] / 255 * alpha
    fr[y1:y2, x1:x2] = fr[y1:y2, x1:x2] * (1 - a) + src[..., :3] * a

PREP = {}
def prep(el):
    k = id(el[0])
    if k not in PREP: PREP[k] = np.asarray(el[0])
    return PREP[k]

def draw_line(fr, pts, c, t0, t1, tt):
    p = ease((tt - t0) / (t1 - t0)); n = max(2, int(len(pts) * p))
    ox, oy = c[0] - 480, c[1] - 380
    P = np.array([(x + ox, y + oy) for x, y in pts[:n]], np.int32)
    cv2.polylines(fr, [P], False, MINT, 9, cv2.LINE_AA)
    if p >= 1:
        # peak dot
        k = int(np.argmin([y for _, y in pts])); cv2.circle(fr, (int(pts[k][0] + ox), int(pts[k][1] + oy)), 16, MINT, -1, cv2.LINE_AA)

def draw_bars(fr, data, c, tt):
    base = c[1] + 230; x0 = c[0] - 420
    for i, (name, v, ts) in enumerate(data):
        p = ease((tt - ts) / .6); x = x0 + i * 300; hmax = v * 62; h = int(hmax * p)
        if p <= 0: continue
        cv2.rectangle(fr, (x, base - h), (x + 240, base), GOLD, -1)
        lab = np.asarray(text_img([(f'+{v * p:.1f}%', WHITE)], f_osw(62))); blend(fr, lab, x + 120 - lab.shape[1] / 2, base - h - lab.shape[0] - 4)
        nm = np.asarray(text_img([(name, WHITE)], f_osw(46))); blend(fr, nm, x + 120 - nm.shape[1] / 2, base + 8)

# Owner rule (12 Dec): the avatar stays in ONE corner (best), or moves 2-3 times max in the whole video.
# Sides switch only at scene starts nearest to even splits of the video; scene 'side' values are ignored.
MAX_SIDE_SWITCHES = int(os.environ.get('MAX_SIDE_SWITCHES', 0))  # 0 = stays in one corner (owner's favourite); never more than 3
def _assign_sides():
    starts = [sc['start'] for sc in S]
    cuts = set()
    for k in range(1, MAX_SIDE_SWITCHES + 1):
        target = DUR * k / (MAX_SIDE_SWITCHES + 1)
        i = min(range(1, len(starts)), key=lambda j: abs(starts[j] - target))
        cuts.add(i)
    side = 'left'
    for i, sc in enumerate(S):
        if i in cuts: side = 'right' if side == 'left' else 'left'
        sc['side'] = side
_assign_sides()

def placeholder(fr, side):
    x0 = 50 if side == 'left' else W - 50 - 520; y0, y1 = 1230, 1720
    ov = fr.copy(); cv2.rectangle(ov, (x0, y0), (x0 + 520, y1), (255, 255, 255), -1); fr[:] = (fr * .9 + ov * .1).astype(np.uint8)
    for y in range(y0, y1, 30): cv2.line(fr, (x0, y), (x0, y + 15), (220, 220, 220), 3); cv2.line(fr, (x0 + 520, y), (x0 + 520, y + 15), (220, 220, 220), 3)
    for x in range(x0, x0 + 520, 30): cv2.line(fr, (x, y0), (x + 15, y0), (220, 220, 220), 3); cv2.line(fr, (x, y1), (x + 15, y1), (220, 220, 220), 3)
    lab = np.asarray(text_img([('YOUR AVATAR', (230, 230, 230))], f_osw(44))); blend(fr, lab, x0 + 260 - lab.shape[1] / 2, (y0 + y1) / 2 - 30)

def frame(tt):
    sc = [s for s in S if s['start'] <= tt + 1e-6][-1]
    u = (tt - sc['start']) / max(.5, sc['end'] - sc['start'])
    bg = sc['bg']; z = 1.0 + .06 * u; bh, bw = bg.shape[:2]
    cw, chh = int(W * 1.12 / z), int(H * 1.12 / z); cx, cy = (bw - cw) // 2, (bh - chh) // 2
    fr = cv2.resize(bg[cy:cy + chh, cx:cx + cw], (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    for el in sc['els']:
        if el[0] == 'LINE':
            _, pts, c, t0, t1 = el
            if tt >= t0: draw_line(fr, pts, c, t0, t1, tt)
            continue
        if el[0] == 'BARS': draw_bars(fr, el[1], el[2], tt); continue
        img, cxx, cyy, t0, anim = el
        if tt < t0 - 1e-6: continue
        p = ease((tt - t0) / .35); im = prep(el); h, w = im.shape[:2]; dy = 0; al = p
        if anim in ('pop', 'stamp', 'grow'):
            s = (.85 + .15 * p) if anim == 'pop' else (1.6 - .6 * p if anim == 'stamp' else 1)
            if anim == 'grow':
                cut = int(h * p); sub = im[h - cut:] if cut > 0 else im[:0]
                if cut > 0: blend(fr, sub, cxx - w / 2, cyy + h / 2 - cut, 1)
                continue
            if abs(s - 1) > .01:
                im = cv2.resize(im, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_LINEAR); h, w = im.shape[:2]
        elif anim == 'rise': dy = 40 * (1 - p)
        blend(fr, im, cxx - w / 2, cyy - h / 2 + dy, al)
    # fade-in from previous scene
    if tt - sc['start'] < .18 and sc is not S[0]:
        pass
    fr = np.clip(fr, 0, 255)
    if PLACEHOLDER: placeholder(fr, sc['side'])
    elif os.path.isdir(AVATAR):
        k = min(int(round(tt * FPS)), AV_N - 1)
        if k >= 0:
            av = np.asarray(Image.open(f'{AVATAR}/{k:05d}.png'))
            ax = 10 if sc['side'] == 'left' else W - av.shape[1] - 10
            blend(fr, av, ax, 1790 - av.shape[0])
    # caption word
    cur = [w for w in words if w[1] - .02 <= tt < w[2] + .12]
    if not cur:
        prev = [w for w in words if w[2] <= tt]
        if prev and tt - prev[-1][2] < .25: cur = [prev[-1]]
    if cur and tt < words[-1][2] + .3:
        ci = cap_img(cur[-1][0]); blend(fr, ci, W / 2 - ci.shape[1] / 2, 1195 - ci.shape[0] / 2)
    lx = W / 2 - logo.shape[1] / 2 if PLACEHOLDER else (W - 120 - logo.shape[1] / 2 if sc['side'] == 'left' else 120 - logo.shape[1] / 2)
    blend(fr, logo, lx, 1770)
    return fr.astype(np.uint8)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for s in sys.argv[2].split(','):
            Image.fromarray(frame(float(s))).save(L + f'st_{s}.jpg', quality=85)
        sys.exit()
    n = int(DUR * FPS)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', L + 'voice.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                          '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-t', f'{DUR:.2f}', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 300 == 0: print(i, '/', n, flush=True)
    p.stdin.close(); p.wait(); print('done', out)

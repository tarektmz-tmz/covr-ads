"""Remake: 4 checks before you pay for a Rolex. Same voice/script, new visuals (GMT Pepsi Jubilee, boutique backgrounds).
usage: python3 fc4.py OUT.mp4 [t1,t2,...]   (times -> stills)"""
import sys, os, re, math, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
O = SCR + 'rm5/'
sys.path.insert(0, SCR + 'ref2')
from lib import osw, text_img, paste, glow, load_watch, MINT, WHITE, D, ease_io
W, H, FPS = 1080, 1920, 30
OUT = sys.argv[1]; ONLY = sys.argv[2] if len(sys.argv) > 2 else None
words = []
for l in open(O + 'words.txt'):
    w, s, e_ = l.split('\t'); words.append(dict(w=w, s=float(s), e=float(e_)))
def clean(x): return re.sub(r'[^a-z0-9\-]', '', x.lower())
def at(phrase, n=1):
    p = [clean(x) for x in phrase.split()]; k = 0
    for i in range(len(words) - len(p) + 1):
        if all(clean(words[i + j]['w']) == p[j] for j in range(len(p))):
            k += 1
            if k == n: return words[i]['s']
    raise KeyError(phrase)
T = dict(here=at('Here are'), c1=at('One, the'), card=at('warranty card'), ring=at('inner ring'), c2=at('Two, the'), search=at('Search the'),
         c3=at('Three, make'), repl=at('If anything'), c4=at('Four, check'), box=at('The box'), book=at('the booklets'), wc=at('the warranty card', 2),
         tag=at('green tag'), forget=at('And the one'), inv=at('Get an'), model=at('with the model'), serial=at('the serial number', 2), year=at('the year'),
         save=at('Save this'))
T_LAST = words[-1]['e']; T_CARD = T_LAST + .45; TOTAL = T_LAST + 3.2
GOLD = (226, 196, 140); GREY = (205, 210, 208); RED = (222, 92, 84)
def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS = lambda n: ImageFont.truetype(SERIF, n)

def rr(w, h, r, fill, outline=None, width=3):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=fill, outline=outline, width=width); return im
def pill(txt, col=MINT, size=44, fg=WHITE):
    ti = text_img([(txt, fg)], osw(size, b'SemiBold'), shadow=False)
    w, h = ti.width + 64, ti.height + 30
    im = rr(w, h, h // 2, (10, 14, 12, 215), col + (255,), 3); im.alpha_composite(ti, (32, 15)); return im
def tick(s=56, col=MINT):
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=col + (255,)); d.line([(s * .27, s * .52), (s * .44, s * .68), (s * .74, s * .34)], fill=(12, 18, 15, 255), width=max(3, s // 9), joint='curve')
    return im
def chip(txt, on_t, col=MINT):  # label + tick
    ti = text_img([(txt, WHITE)], osw(40, b'SemiBold'), shadow=False); tk = tick(48, col)
    w, h = ti.width + 48 + 70, 80
    im = rr(w, h, 22, (12, 16, 14, 210), (255, 255, 255, 60), 2); im.alpha_composite(ti, (28, (h - ti.height) // 2)); return im, tk

L = {}
def init():
    L['pepsi'] = load_watch(O + 'img/pepsi.png', 820); L['pepsi_m'] = load_watch(O + 'img/pepsi.png', 640); L['pepsi_s'] = load_watch(O + 'img/pepsi.png', 360)
    L['sub_s'] = load_watch(O + 'img/sub.png', 360); L['panda_s'] = load_watch(O + 'img/panda.png', 360)
    L['gl'] = glow(900, 900, 95); L['gls'] = glow(420, 420, 85); L['bigl'] = glow(1300, 1300, 90)
    src = Image.open(O + 'img/pepsi.png').convert('RGBA').crop((840, 1050, 1080, 1190)).resize((560, 350), Image.LANCZOS)
    lens = Image.new('RGBA', (440, 440), (0, 0, 0, 0)); m = Image.new('L', (440, 440), 0); ImageDraw.Draw(m).ellipse([0, 0, 439, 439], fill=255)
    inner = Image.new('RGBA', (440, 440), (8, 10, 12, 255)); inner.alpha_composite(src, (-60, 45)); lens.paste(inner, (0, 0), m)
    ImageDraw.Draw(lens).ellipse([2, 2, 437, 437], outline=GOLD + (255,), width=7); L['lens'] = lens

HOOK0 = text_img([('A FORMER ROLEX EMPLOYEE\'S CHECKLIST', MINT)], osw(38, b'SemiBold'))
HOOK = [text_img([('DON\'T PAY', WHITE)], FS(116)), text_img([('UNTIL YOU CHECK', WHITE)], FS(84)), text_img([('THESE 4', GOLD)], FS(124))]
HEAD = text_img([('BEFORE YOU PAY FOR A ', GREY), ('ROLEX', MINT)], osw(40, b'SemiBold'))
STEPS = [('SERIAL NUMBER', 'MUST MATCH'), ('BRACELET', 'ALL THE LINKS'), ('EVERY PART', 'ORIGINAL'), ('THE FULL SET', 'WHAT COMES WITH IT')]
SNUM = [text_img([(f'CHECK {i + 1}', MINT), ('  /  4', GREY)], osw(44, b'SemiBold')) for i in range(4)]
STIT = [text_img([(a, WHITE)], FS(92)) for a, b in STEPS]
SSUB = [text_img([(b, GOLD)], FS(64)) for a, b in STEPS]
def ghost(n):
    f = FS(1100); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d0.textbbox((0, 0), str(n), font=f)
    im = Image.new('RGBA', (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20 - bb[0], 20 - bb[1]), str(n), font=f, fill=(255, 255, 255, 12), stroke_width=6, stroke_fill=(255, 255, 255, 120)); return im
GH = [ghost(i + 1) for i in range(4)]
def rchip(txt):
    ti = text_img([(txt, WHITE)], osw(34, b'SemiBold'), shadow=False); w, h = 196, 70
    im = rr(w, h, 20, (12, 16, 14, 210), MINT + (200,), 2); im.alpha_composite(ti, ((w - ti.width) // 2, (h - ti.height) // 2)); return im
ROW = [rchip(x) for x in ('SERIAL', 'LINKS', 'PARTS', 'FULL SET')]

# check 1: warranty card + lens
def wcard():
    im = rr(400, 250, 22, (24, 74, 56, 255), (255, 255, 255, 90), 2); d = ImageDraw.Draw(im)
    t = text_img([('WARRANTY CARD', WHITE)], osw(34, b'SemiBold'), shadow=False); im.alpha_composite(t, (28, 26))
    t2 = text_img([('SERIAL', GREY)], osw(26, b'Medium'), shadow=False); im.alpha_composite(t2, (28, 112))
    bar = Image.new('RGBA', (220, 34), (255, 255, 255, 230)); bar = bar.filter(ImageFilter.GaussianBlur(5)); im.alpha_composite(bar, (150, 108))
    d.rounded_rectangle([28, 178, 230, 196], radius=8, fill=(255, 255, 255, 70)); return im
WCARD = wcard()
RINGLAB = text_img([('INNER RING  ·  6 O\'CLOCK', GOLD)], osw(36, b'SemiBold'))
MATCH = pill('MATCH', MINT, 46)
# check 2: search bar
def sbar(txt, cur):
    im = rr(860, 110, 55, (250, 250, 248, 240)); d = ImageDraw.Draw(im)
    d.ellipse([36, 32, 76, 72], outline=(60, 60, 60, 255), width=5); d.line([(70, 68), (88, 86)], fill=(60, 60, 60, 255), width=6)
    t = text_img([(txt, (30, 30, 30))], osw(42, b'Medium'), shadow=False) if txt else None
    x = 115
    if t: im.alpha_composite(t, (x, (110 - t.height) // 2)); x += t.width + 4
    if cur: d.rectangle([x, 30, x + 4, 80], fill=(30, 30, 30, 255))
    return im
QUERY = 'GMT-MASTER II 126710BLRO  LINKS'
LINKS = text_img([('COUNT ', WHITE), ('EVERY LINK', GOLD)], FS(70))
# check 3
PARTS = [chip(x, 0) for x in ('DIAL', 'HANDS', 'BEZEL', 'CROWN', 'BRACELET')]
REPL = pill('REPLACED?  GENUINE ROLEX PART ONLY', GOLD, 40)
# check 4: icons
def icon(kind):
    s = 200; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if kind == 'box':
        d.rounded_rectangle([20, 70, 180, 175], radius=14, fill=(24, 74, 56, 255), outline=GOLD + (255,), width=4)
        d.rounded_rectangle([12, 45, 188, 82], radius=10, fill=(30, 90, 68, 255), outline=GOLD + (255,), width=4)
    elif kind == 'book':
        for k, c in enumerate(((230, 226, 214), (246, 243, 236))):
            o = k * 22; d.rounded_rectangle([40 + o, 30 + o, 150 + o, 170 + o], radius=8, fill=c + (255,), outline=(120, 110, 90, 255), width=3)
        for j in range(4): d.line([(70 + 22, 92 + 22 + j * 18), (148 + 22 - 20, 92 + 22 + j * 18)], fill=(150, 140, 120, 255), width=4)
    elif kind == 'card':
        d.rounded_rectangle([18, 52, 182, 152], radius=14, fill=(24, 74, 56, 255), outline=(255, 255, 255, 160), width=3)
        d.rounded_rectangle([36, 120, 120, 134], radius=6, fill=(255, 255, 255, 110))
    else:
        d.polygon([(50, 40), (150, 40), (178, 100), (150, 160), (50, 160)], fill=(40, 140, 90, 255))
        d.ellipse([132, 88, 156, 112], fill=(10, 14, 12, 255)); d.line([(150, 100), (196, 60)], fill=(220, 220, 220, 255), width=4)
    return im
SET = [(icon(k), text_img([(n, WHITE)], osw(38, b'SemiBold'))) for k, n in (('box', 'BOX'), ('book', 'BOOKLETS'), ('card', 'WARRANTY CARD'), ('tag', 'GREEN TAG'))]
# forget: invoice
FORG = [text_img([('MOST PEOPLE', WHITE)], FS(88)), text_img([('FORGET THIS', GOLD)], FS(104))]
def invoice():
    im = rr(620, 700, 18, (248, 246, 240, 255)); d = ImageDraw.Draw(im)
    t = text_img([('INVOICE', (20, 20, 20))], FS(72), shadow=False); im.alpha_composite(t, (48, 44))
    d.line([(48, 140), (572, 140)], fill=(200, 190, 170, 255), width=3)
    return im
INV = invoice()
ILAB = [text_img([(x, (40, 40, 40))], osw(40, b'SemiBold'), shadow=False) for x in ('MODEL', 'SERIAL NUMBER', 'YEAR')]
# save + end
SAVE1 = text_img([('SAVE THIS', WHITE)], FS(120)); SAVE2 = text_img([('FOR YOUR NEXT PURCHASE', MINT)], osw(52, b'SemiBold'))
def bookmark():
    im = Image.new('RGBA', (150, 200), (0, 0, 0, 0)); ImageDraw.Draw(im).polygon([(10, 10), (140, 10), (140, 190), (75, 140), (10, 190)], outline=GOLD + (255,), fill=(0, 0, 0, 0), width=8); return im
BMK = bookmark()
TOPC = text_img([('AVAILABLE NOW IN DUBAI', MINT)], osw(56, b'SemiBold'))
CARD2 = text_img([('BRAND NEW  ·  FULL SET  ·  INVOICE', GREY)], osw(38, b'Medium'))
CARD3 = text_img([('DM OR WHATSAPP  ·  LINK IN BIO', WHITE)], osw(42, b'SemiBold'))
LOGO = Image.open(D + 'awc_white.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox())
LOGO_B = LOGO.resize((420, round(LOGO.height * 420 / LOGO.width)), Image.LANCZOS)
LOGO_S = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width)), Image.LANCZOS)
FSER = FS(84); _cw = {}
def capword(w):
    w = w.strip(',.:;?')
    if w not in _cw: _cw[w] = text_img([(w, WHITE)], FSER)
    return _cw[w]

BGD = '/home/user/covr-ads/reels/backgrounds/rolex/'
def bgload(n, br=.32):
    im = Image.open(BGD + n).convert('RGB'); s = max(W * 1.1 / im.width, H * 1.1 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); return ImageEnhance.Brightness(im).enhance(br)
BGS = None
def bgs():
    global BGS
    if BGS is None:
        BGS = [(0, bgload('rolex_05_wave_wall.jpg')), (T['c1'] - .2, bgload('rolex_01_wave_counter.jpg', .28)), (T['c2'] - .2, bgload('rolex_03_green_chairs.jpg')),
               (T['c3'] - .2, bgload('rolex_02_round_table.jpg')), (T['c4'] - .2, bgload('rolex_04_green_chairs_sq.jpg')), (T['forget'] - .2, bgload('rolex_01_wave_counter.jpg', .26)),
               (T['save'] - .2, bgload('rolex_05_wave_wall.jpg', .3))]
    return BGS
def kb(im, u):
    z = 1 + .06 * u; cw, ch = round(im.width / z), round(im.height / z); x0, y0 = (im.width - cw) // 2, (im.height - ch) // 2
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
def bg_at(t):
    B = bgs(); i = max(j for j, (s, _) in enumerate(B) if t >= s); s0 = B[i][0]; s1 = B[i + 1][0] if i + 1 < len(B) else TOTAL
    f = kb(B[i][1], (t - s0) / max(1, s1 - s0))
    if i > 0 and t - s0 < .4:
        p = B[i - 1]; g = kb(p[1], (t - p[0]) / max(1, s0 - p[0])); f = Image.blend(g, f, e((t - s0) / .4))
    return f

AVD = O + 'avm/'; AVN = None; AVS = float(os.environ.get('AVS', '.70')); AVY = int(os.environ.get('AVY', '1345'))
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, AVY))

def hook(cv, t):
    a = 1 - e((t - T['c1'] + .3) / .3)
    if a <= 0: return
    paste(cv, HOOK0, W / 2, 280, alpha=a * e(t / .3))
    for j, (im, y, d) in enumerate(zip(HOOK, (400, 510, 625), (.05, .3, .55))):
        k = e((t - d) / .35); paste(cv, im, W / 2, y, alpha=a * k, scale=.9 + .1 * k)
    kw = e((t - .4) / .6); drift = t * 4
    paste(cv, L['gl'], W / 2, 1010, alpha=a * kw * .85)
    paste(cv, L['pepsi_m'], W / 2, 1010 - drift + (1 - kw) * 60, alpha=a * kw, scale=.82 + .04 * kw)
    xs = [W / 2 - 1.5 * 216 + j * 216 for j in range(4)]
    for j, c in enumerate(ROW):
        tj = T['here'] + .2 + j * .2; k = e((t - tj) / .35)
        if k <= 0: continue
        paste(cv, c, xs[j], 1330 + (1 - k) * 40, alpha=a * k)

def step_frame(cv, i, t, s0, s1):
    a = win(t, s0 - .05, s1 - .1, .3, .3)
    if a <= 0: return None
    paste(cv, HEAD, W / 2, 270, alpha=a)
    kg = e((t - s0) / .6); paste(cv, GH[i], W / 2, 820, alpha=a * kg * .9, scale=1.12 - .12 * kg)
    paste(cv, SNUM[i], W / 2, 352, alpha=a * e((t - s0) / .3))
    paste(cv, STIT[i], W / 2, 455, alpha=a * e((t - s0 - .1) / .35), scale=.92 + .08 * e((t - s0 - .1) / .35))
    paste(cv, SSUB[i], W / 2, 545, alpha=a * e((t - s0 - .3) / .35))
    return a

def c1(cv, t):
    s0, s1 = T['c1'], T['c2']; a = step_frame(cv, 0, t, s0, s1)
    if a is None: return
    kw = e((t - s0 - .3) / .5); dr = (t - s0) * 3
    paste(cv, L['gl'], 300, 930, alpha=a * kw * .8); paste(cv, L['pepsi_m'], 330, 930 - dr, alpha=a * kw, scale=.86)
    kc = e((t - T['card']) / .4); paste(cv, WCARD, 770, 720 + (1 - kc) * 50, alpha=a * kc)
    kl = e((t - T['ring']) / .45); paste(cv, L['lens'], 770, 1075, alpha=a * kl, scale=.6 + .4 * kl)
    paste(cv, RINGLAB, 770, 1315, alpha=a * kl)
    km = e((t - T['ring'] - .9) / .35)
    if km > 0: paste(cv, MATCH, 770, 868, alpha=a * km, scale=.85 + .15 * km)

def c2(cv, t):
    s0, s1 = T['c2'], T['c3']; a = step_frame(cv, 1, t, s0, s1)
    if a is None: return
    kw = e((t - s0 - .3) / .5); dr = (t - s0) * 3
    paste(cv, L['gl'], W / 2, 950, alpha=a * kw * .8); paste(cv, L['pepsi'], W / 2, 960 - dr, alpha=a * kw * (1 - .5 * e((t - T['search']) / .4)), scale=.86)
    kl = e((t - s0 - .8) / .35) * (1 - e((t - T['search']) / .3)); paste(cv, LINKS, W / 2, 1360, alpha=a * kl)
    ks = e((t - T['search']) / .35)
    if ks > 0:
        n = int(len(QUERY) * cl((t - T['search'] - .2) / 1.1)); cur = int(t * 2.5) % 2 == 0
        paste(cv, sbar(QUERY[:n], cur), W / 2, 1300, alpha=a * ks, scale=.95 + .05 * ks)

def c3(cv, t):
    s0, s1 = T['c3'], T['c4']; a = step_frame(cv, 2, t, s0, s1)
    if a is None: return
    kw = e((t - s0 - .3) / .5); dr = (t - s0) * 3
    paste(cv, L['gl'], 330, 940, alpha=a * kw * .8); paste(cv, L['pepsi_m'], 330, 950 - dr, alpha=a * kw, scale=.9)
    span = max(.5, T['repl'] - s0 - .6)
    for j, (c, tk) in enumerate(PARTS):
        tj = s0 + .5 + j * span / 5; k = e((t - tj) / .35)
        if k <= 0: continue
        y = 700 + j * 105; x = 800
        paste(cv, c, x - 30 + (1 - k) * 40, y, alpha=a * k)
        kt = e((t - tj - .25) / .25); paste(cv, tk, x - 30 + c.width / 2 - 40, y, alpha=a * kt, scale=.6 + .4 * kt)
    kr = e((t - T['repl']) / .35); paste(cv, REPL, W / 2, 1330, alpha=a * kr, scale=.9 + .1 * kr)

def c4(cv, t):
    s0, s1 = T['c4'], T['forget']; a = step_frame(cv, 3, t, s0, s1)
    if a is None: return
    ts = [T['box'], T['book'], T['wc'], T['tag']]
    for j, (ic, lab) in enumerate(SET):
        k = e((t - ts[j]) / .35)
        if k <= 0: continue
        x = 290 + (j % 2) * 500; y = 760 + (j // 2) * 330
        paste(cv, L['gls'], x, y, alpha=a * k * .5, scale=.8)
        paste(cv, ic, x, y + (1 - k) * 40, alpha=a * k, scale=.85 + .15 * k)
        paste(cv, lab, x, y + 140, alpha=a * k)
        kt = e((t - ts[j] - .3) / .25); paste(cv, tick(56), x + 95, y - 80, alpha=a * kt, scale=.6 + .4 * kt)

def forget(cv, t):
    s0 = T['forget']; a = win(t, s0 - .05, T['save'] - .1, .3, .3)
    if a <= 0: return
    paste(cv, FORG[0], W / 2, 330, alpha=a * e((t - s0) / .3)); paste(cv, FORG[1], W / 2, 445, alpha=a * e((t - s0 - .2) / .3), scale=.9 + .1 * e((t - s0 - .2) / .3))
    ki = e((t - T['inv']) / .45); dr = (t - s0) * 2
    paste(cv, L['bigl'], W / 2, 920, alpha=a * ki * .5)
    inv = INV.copy()
    for j, tj in enumerate((T['model'], T['serial'], T['year'])):
        k = e((t - tj) / .3)
        if k <= 0: continue
        lab = ILAB[j]; y = 190 + j * 150
        la = lab.copy(); la.putalpha(la.getchannel('A').point(lambda v: int(v * k))); inv.alpha_composite(la, (60, y))
        d = ImageDraw.Draw(inv); d.line([(60, y + 80), (560, y + 80)], fill=(210, 200, 182, int(255 * k)), width=3)
        tk = tick(60); tk.putalpha(tk.getchannel('A').point(lambda v: int(v * k))); inv.alpha_composite(tk, (500, y - 6))
    paste(cv, inv, W / 2, 940 - dr + (1 - ki) * 80, alpha=a * ki, scale=.92 + .08 * ki)

def save(cv, t):
    s0 = T['save']; a = win(t, s0 - .05, T_CARD, .3, .35)
    if a <= 0: return
    k = e((t - s0) / .35)
    paste(cv, BMK, W / 2, 700, alpha=a * k, scale=.7 + .3 * k)
    paste(cv, SAVE1, W / 2, 930, alpha=a * k, scale=.9 + .1 * k); paste(cv, SAVE2, W / 2, 1050, alpha=a * e((t - s0 - .25) / .35))

def endcard(cv, t):
    k = e((t - T_CARD) / .45)
    if k <= 0: return
    paste(cv, TOPC, W / 2, 300, alpha=k)
    paste(cv, L['bigl'], W / 2, 640, alpha=k * .7)
    for j, n in enumerate(('sub_s', 'pepsi_s', 'panda_s')):
        kk = e((t - T_CARD - .1 - j * .1) / .4)
        paste(cv, L[n], 300 + j * 240, 640 - (40 if j == 1 else 0), alpha=kk, scale=(1.18 if j == 1 else 1.02))
    paste(cv, LOGO_B, W / 2, 975, alpha=e((t - T_CARD - .35) / .4))
    paste(cv, CARD2, W / 2, 1175, alpha=e((t - T_CARD - .5) / .4))
    paste(cv, CARD3, W / 2, 1255, alpha=e((t - T_CARD - .65) / .4))

def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 50)))
    hook(cv, t); c1(cv, t); c2(cv, t); c3(cv, t); c4(cv, t); forget(cv, t); save(cv, t); endcard(cv, t)
    avatar(cv, t)
    cw_ = [w for w in words if w['s'] - .02 <= t < w['e'] + .12]
    if not cw_:
        pw = [w for w in words if w['e'] <= t]
        if pw and t - pw[-1]['e'] < .25: cw_ = [pw[-1]]
    if cw_ and t < words[-1]['e'] + .3:
        ci = capword(cw_[-1]['w']); paste(cv, ci, min(330, max(90 + ci.width / 2, 330)), 1585)
    if t < T_CARD: paste(cv, LOGO_S, 120, 1770 + LOGO_S.height / 2)
    return cv.convert('RGB')

def render_chunk(args):
    i0, i1, path = args
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return path

if __name__ == '__main__':
    print({k: round(v, 2) for k, v in T.items()}, 'total', round(TOTAL, 2))
    if ONLY:
        init()
        for s in ONLY.split(','): frame(float(s)).save(O + f'st_{s}.jpg', quality=88)
        sys.exit()
    n = round(TOTAL * FPS); K = 4; step = math.ceil(n / K)
    jobs = [(k * step, min(n, (k + 1) * step), O + f'_part{k}.mp4') for k in range(K)]
    with Pool(K, initializer=init) as p: parts = p.map(render_chunk, jobs)
    open(O + '_parts.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', O + '_parts.txt', '-i', O + 'voice.wav',
                    '-map', '0:v', '-map', '1:a', '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-c:v', 'copy', '-t', f'{TOTAL:.2f}', OUT], check=True)
    print('done', OUT)

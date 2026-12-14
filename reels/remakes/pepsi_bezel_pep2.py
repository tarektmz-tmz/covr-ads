"""How the GMT-Master II works: our own visuals, built from our store photo (126710BLRO).
usage: python3 pep.py OUT.mp4 [t1,t2,...]   (times -> stills)"""
import sys, os, json, re, math, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
S = SCR + 'pepsi/'
O = SCR + 'rm2/'
sys.path.insert(0, SCR + 'ref2')
import lib
lib.FIX.pop('color', None)
from lib import osw, text_img, paste, Captions, background, bg_frame, glow, load_watch, price_pill, MINT, WHITE, D, ease_io
W, H, FPS = 1080, 1920, 30
OUT = sys.argv[1]; ONLY = sys.argv[2] if len(sys.argv) > 2 else None
words = json.load(open(O + 'words.json'))
def clean(x): return re.sub(r'[^a-z0-9\-]', '', x.lower())
def at(phrase, n=1):
    p = [clean(x) for x in phrase.split()]; k = 0
    for i in range(len(words) - len(p) + 1):
        if all(clean(words[i + j]['w']) == p[j] for j in range(len(p))):
            k += 1
            if k == n: return words[i]['s']
    raise KeyError(phrase)
T = dict(stays=at('time stays,'), changes=at('city changes.'), s2=at('This red hand'), around=at('goes around'), reads=at('it reads'),
         s3=at('Say you fly'), sing=at('to Singapore.'), ahead4=at('Singapore is 4'), s4=at('Jump only'), fwd=at('forward 4 hours.'),
         stay=at('The red hand stays'), s5=at('Red half'), blue=at('blue half'), look=at('One look'), s6=at('Now Tokyo.'),
         ahead5=at('Tokyo is 5'), turn5=at('Turn the bezel 5'), clicks=at('5 clicks.'), oneclick=at('One click,'),
         s7=at("The hands don't"), readsT=at('now reads Tokyo'), s8=at('Hands for where'), redh=at('Red hand for home.'),
         bez=at('Bezel for a'), s9=at('Rolex launched'), y1955=at('in 1955'), panam=at('for Pan Am'), s10=at('We have the'), reach=at('Reach out.'))
T_LAST = words[-1]['e']; T_CARD = T['s10'] - .15; TOTAL = T_LAST + 3.0

def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def lerp(a, b, k): return a + (b - a) * k
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))

# ---------------- photo geometry
BCX, BCY = 465.5, 744.5          # bezel centre (photo)
RI, RO = 372, 432
PX, PY = 464.7, 746.3            # hand pivot (photo)
N = 872
X0, Y0 = round(BCX - N / 2), round(BCY - N / 2)     # patch origin in photo
CLICK_TIMES = []                  # filled below (audio)

L = {}
def annulus_mask(n, ri, ro, cx, cy, blur=.8):
    m = Image.new('L', (n, n), 0); d = ImageDraw.Draw(m)
    d.ellipse([cx - ro, cy - ro, cx + ro, cy + ro], fill=255); d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], fill=0)
    return m.filter(ImageFilter.GaussianBlur(blur))
def init():
    cleanp = Image.open(S + 'L_clean.png').convert('RGBA')
    L['clean'] = cleanp
    box = (X0, Y0, X0 + N, Y0 + N)
    L['patch'] = cleanp.crop(box)
    ring = cleanp.crop(box); rc = (463.8 - X0, 744.5 - Y0)        # true centre of the bezel insert
    ring.putalpha(Image.fromarray(np.minimum(np.asarray(annulus_mask(N, 348, 443, *rc)), np.asarray(ring.getchannel('A')))))
    L['ring'] = ring; L['rc'] = rc
    for n in ('hour', 'gmt', 'minute', 'second', 'cap'):
        L[n] = Image.open(S + f'L_{n}.png').convert('RGBA').crop(box)
    top = Image.new('RGBA', (N, N), (0, 0, 0, 0))
    for n in ('minute', 'second', 'cap'): top.alpha_composite(L[n])
    L['top'] = top
    L['pc'] = (PX - X0, PY - Y0)
    for n, col in (('gmt', (255, 40, 40)), ('hour', MINT)):
        a = L[n].getchannel('A').filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(9))
        g = Image.new('RGBA', (N, N), col + (255,)); g.putalpha(a); L[n + '_glow'] = g
    L['dim_ring'] = None
    build_icons()

def build_icons():
    # sun
    s = Image.new('RGBA', (200, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(s); c = 100
    for i in range(12):
        a = math.radians(i * 30); d.line([(c + 52 * math.cos(a), c + 52 * math.sin(a)), (c + 86 * math.cos(a), c + 86 * math.sin(a))], fill=(255, 196, 60, 255), width=10)
    d.ellipse([c - 38, c - 38, c + 38, c + 38], fill=(255, 205, 70, 255))
    g = s.filter(ImageFilter.GaussianBlur(10)); o = Image.new('RGBA', s.size, (0, 0, 0, 0)); o.alpha_composite(g); o.alpha_composite(s); L['sun'] = o.resize((120, 120), Image.LANCZOS)
    # moon
    m = Image.new('L', (200, 200), 0); md = ImageDraw.Draw(m); md.ellipse([30, 30, 170, 170], fill=255); md.ellipse([70, 10, 210, 150], fill=0)
    mo = Image.new('RGBA', (200, 200), (210, 225, 255, 255)); mo.putalpha(m)
    g = mo.filter(ImageFilter.GaussianBlur(10)); o = Image.new('RGBA', mo.size, (0, 0, 0, 0)); o.alpha_composite(g); o.alpha_composite(mo); L['moon'] = o.resize((110, 110), Image.LANCZOS)
    # plane (top view, nose to the right)
    p = Image.new('L', (400, 400), 0); pd = ImageDraw.Draw(p)
    pd.rounded_rectangle([40, 180, 360, 220], radius=20, fill=255)
    pd.polygon([(360, 185), (395, 200), (360, 215)], fill=255)
    pd.polygon([(230, 190), (150, 40), (120, 40), (170, 190)], fill=255)
    pd.polygon([(230, 210), (150, 360), (120, 360), (170, 210)], fill=255)
    pd.polygon([(80, 190), (40, 120), (20, 120), (45, 190)], fill=255)
    pd.polygon([(80, 210), (40, 280), (20, 280), (45, 210)], fill=255)
    pl = Image.new('RGBA', (400, 400), WHITE + (255,)); pl.putalpha(p); L['plane'] = pl.resize((90, 90), Image.LANCZOS)

# ---------------- motion
def spin_bezel(t):
    """counter-clockwise degrees (PIL)."""
    a = 40 * math.sin(math.pi * cl((t - .35) / 2.6)) * (1 if t < 3.1 else 0)
    t0 = T['clicks'] + .05; step = .36
    for i in range(5):
        a += 15 * e((t - (t0 + i * step)) / .16)
    a -= 75 * e((t - (T['s9'] - .6)) / .5)            # back to zero for the ending
    return a
def hour_cw(t):
    t0 = T['fwd'] + .05; step = .2; a = 0
    for i in range(4): a += 30 * e((t - (t0 + i * step)) / .12)
    a -= 120 * e((t - (T['s9'] - .6)) / .5)
    return a
def gmt_cw(t):
    return 360 * e((t - T['around'] - .05) / 1.25)
CLICK_TIMES = [T['clicks'] + .05 + i * .36 + .1 for i in range(5)] + [T['fwd'] + .05 + i * .2 + .08 for i in range(4)]

def cam(t):
    k = lerp(.88, .95, e(t / 3.0))
    k = lerp(k, 1.03, win(t, T['s4'], T['s5'] - .2, .8, .6))
    k = lerp(k, 1.0, win(t, T['s6'] + .3, T['s8'] - .2, .8, .6))
    return k * .84, (540, 860)

def compose_patch(t, glow_gmt=0, glow_hour=0):
    p = L['patch'].copy()
    sp = spin_bezel(t)
    p.alpha_composite(L['ring'].rotate(sp, resample=Image.BICUBIC, center=L['rc']) if abs(sp) > .01 else L['ring'])
    ha = hour_cw(t); pc = L['pc']
    if glow_hour > 0:
        g = L['hour_glow'].rotate(-ha, resample=Image.BILINEAR, center=pc); g.putalpha(g.getchannel('A').point(lambda v: int(v * glow_hour))); p.alpha_composite(g)
    p.alpha_composite(L['hour'].rotate(-ha, resample=Image.BICUBIC, center=pc) if ha else L['hour'])
    ga = gmt_cw(t)
    if glow_gmt > 0:
        g = L['gmt_glow'].rotate(-ga, resample=Image.BILINEAR, center=pc); g.putalpha(g.getchannel('A').point(lambda v: int(v * glow_gmt))); p.alpha_composite(g)
    p.alpha_composite(L['gmt'].rotate(-ga, resample=Image.BICUBIC, center=pc) if ga % 360 else L['gmt'])
    p.alpha_composite(L['top'])
    if glow_hour > 0:           # the hour hand sits under the minute hand at 2:10: keep a soft outline visible on top
        g = L['hour_glow'].rotate(-ha, resample=Image.BILINEAR, center=pc); g.putalpha(g.getchannel('A').point(lambda v: int(v * glow_hour * .45))); p.alpha_composite(g)
    return p

def draw_photo(cv, img, k, bx, by, alpha):
    if alpha <= .003: return
    tlx, tly = bx - BCX * k, by - BCY * k
    x0 = max(0, int((0 - tlx) / k)); y0 = max(0, int((0 - tly) / k))
    x1 = min(img.width, int((W - tlx) / k) + 2); y1 = min(img.height, int((H - tly) / k) + 2)
    if x1 <= x0 or y1 <= y0: return
    c = img.crop((x0, y0, x1, y1)); dw, dh = max(1, round((x1 - x0) * k)), max(1, round((y1 - y0) * k))
    c = c.resize((dw, dh), Image.BILINEAR)
    if alpha < .999: c.putalpha(c.getchannel('A').point(lambda v: int(v * alpha)))
    cv.alpha_composite(c, (round(tlx + x0 * k), round(tly + y0 * k)))

def to_screen(px, py, k, b):
    return b[0] + (px - BCX) * k, b[1] + (py - BCY) * k
def polar(a_cw, r):
    """photo point at clockwise angle from 12 around the bezel centre."""
    t = math.radians(a_cw); return BCX + r * math.sin(t), BCY - r * math.cos(t)

# ---------------- overlays
F_TAG = osw(40, b'SemiBold')
_tc = {}
def pill(txt, col=WHITE, icon=None):
    key = (txt, col, icon)
    if key not in _tc:
        ti = text_img([(txt, col)], F_TAG, shadow=False); iw = 0
        if icon: iw = 62
        w, h = ti.width + 56 + iw, ti.height + 30
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 210), outline=MINT + (255,), width=3)
        if icon:
            ic = L[icon].resize((52, 52), Image.LANCZOS); im.alpha_composite(ic, (22, (h - 52) // 2))
        im.alpha_composite(ti, (28 + iw, 15)); _tc[key] = im
    return _tc[key]
def ring_outline(cv, cx, cy, r0, r1, a, a0=None, a1=None, dim=0):
    """highlight the bezel band; optional PIL-angle arc (a0..a1) and dimming of the rest."""
    if a <= 0: return
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if a0 is None:
        for r in (r0, r1): d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=MINT + (int(255 * a),), width=6)
    else:
        if dim:
            m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
            md.pieslice([cx - r1 - 4, cy - r1 - 4, cx + r1 + 4, cy + r1 + 4], a1, a0 + 360, fill=int(170 * a * dim))
            md.ellipse([cx - r0 + 4, cy - r0 + 4, cx + r0 - 4, cy + r0 - 4], fill=0)
            dk = Image.new('RGBA', (W, H), (0, 0, 0, 255)); dk.putalpha(m); cv.alpha_composite(dk)
        for r in (r0, r1): d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=MINT + (int(255 * a),), width=6)
        for ang in (a0, a1):
            t = math.radians(ang); d.line([(cx + r0 * math.cos(t), cy + r0 * math.sin(t)), (cx + r1 * math.cos(t), cy + r1 * math.sin(t))], fill=MINT + (int(255 * a),), width=6)
    cv.alpha_composite(ov.filter(ImageFilter.GaussianBlur(5))); cv.alpha_composite(ov)
def marker(cv, x, y, r, a):
    if a <= 0: return
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.ellipse([x - r, y - r, x + r, y + r], outline=MINT + (int(255 * a),), width=6)
    cv.alpha_composite(ov.filter(ImageFilter.GaussianBlur(4))); cv.alpha_composite(ov)

F_CITY = osw(44, b'SemiBold'); F_TIME = osw(40, b'Medium')
def flight_card(cv, t, a, left, right, tr, prog, delta, da):
    """left/right city cards with a dashed arc; prog = plane position 0..1; tr = right time alpha."""
    if a <= 0: return
    cw, ch = 900, 190; card = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], radius=36, fill=(10, 14, 12, 215), outline=MINT + (255,), width=3)
    lx, rx, yy = 150, cw - 150, 118
    pts = [(lerp(lx, rx, i / 60), yy - 70 * math.sin(math.pi * i / 60)) for i in range(61)]
    for i in range(0, 60, 4): d.line([pts[i], pts[i + 2]], fill=(170, 180, 176, 255), width=4)
    for x in (lx, rx): d.ellipse([x - 9, yy - 9, x + 9, yy + 9], fill=MINT + (255,))
    for (name, tm), x, al in ((left, lx, 1), (right, rx, 1)):
        ti = text_img([(name, WHITE)], F_CITY, shadow=False); card.alpha_composite(ti, (round(x - ti.width / 2), 18 if False else ch - 62))
    if tr > 0:
        for (name, tm), x in ((left, lx), (right, rx)):
            if not tm: continue
            ti = text_img([(tm, MINT)], F_TIME, shadow=False)
            ti.putalpha(ti.getchannel('A').point(lambda v: int(v * tr))); card.alpha_composite(ti, (round(x - ti.width / 2), 14))
    if prog > 0:
        i = prog * 60; i0 = min(59, int(i)); f = i - i0
        x, y = lerp(pts[i0][0], pts[i0 + 1][0], f), lerp(pts[i0][1], pts[i0 + 1][1], f)
        ang = math.degrees(math.atan2(-(pts[i0 + 1][1] - pts[i0][1]), pts[i0 + 1][0] - pts[i0][0]))
        pl = L['plane'].rotate(ang, resample=Image.BICUBIC, expand=True)
        fo = 1 - cl((prog - .82) / .18)
        if fo < 1: pl.putalpha(pl.getchannel('A').point(lambda v: int(v * fo)))
        card.alpha_composite(pl, (round(x - pl.width / 2), round(y - pl.height / 2)))
    if da > 0:
        ti = text_img([(delta, MINT)], osw(52, b'Bold'), shadow=False)
        ti.putalpha(ti.getchannel('A').point(lambda v: int(v * da))); card.alpha_composite(ti, (round(cw / 2 - ti.width / 2), 58))
    paste(cv, card, W / 2, 405, alpha=a)

HEAD = text_img([('ROLEX ', WHITE), ('GMT-MASTER II "PEPSI"', MINT)], osw(56, b'SemiBold'))
KICKS = [(0, ''), (T['s2'], 'RED HAND  ·  ONE TURN A DAY'), (T['s3'], ''),
         (T['s5'], 'RED HALF DAY  ·  BLUE HALF NIGHT'), (T['s6'], ''), (T['s8'], 'ONE WATCH  ·  THREE CITIES'), (T['s9'], 'BUILT FOR PILOTS  ·  1955')]
KICK_IMG = {k: text_img([(k, (205, 210, 208))], osw(36, b'Medium')) for _, k in KICKS if k}
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
from PIL import ImageFont, ImageEnhance
HOOK = [text_img([('3 TIME ZONES', WHITE)], ImageFont.truetype(SERIF, 88)), text_img([('ON ONE ROLEX', MINT)], ImageFont.truetype(SERIF, 88))]
FSER = ImageFont.truetype(SERIF, 84); _cw = {}
def capword(w):
    w = w.strip(',.:;')
    if w not in _cw: _cw[w] = text_img([(w, WHITE)], FSER)
    return _cw[w]
# boutique backgrounds (switching), darker
BGD = '/home/user/covr-ads/reels/backgrounds/rolex/'
def bgload(n, br=.36):
    im = Image.open(BGD + n).convert('RGB'); s = max(W * 1.1 / im.width, H * 1.1 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); im = ImageEnhance.Brightness(im).enhance(br)
    return im
BGS = None
def bgs():
    global BGS
    if BGS is None:
        BGS = [(0, bgload('rolex_06_window.jpg')), (T['s3'] - .2, bgload('rolex_02_round_table.jpg')), (T['s6'] - .2, bgload('rolex_03_green_chairs.jpg')),
               (T['s9'] - .2, bgload('rolex_05_wave_wall.jpg')), (T_CARD - .1, bgload('rolex_04_green_chairs_sq.jpg', .38))]
    return BGS
def kb(im, u):
    z = 1 + .05 * u; cw, ch = round(im.width / z), round(im.height / z); x0, y0 = (im.width - cw) // 2, (im.height - ch) // 2
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
def bg_at(t):
    B = bgs(); i = max(j for j, (s, _) in enumerate(B) if t >= s); s0 = B[i][0]; s1 = B[i + 1][0] if i + 1 < len(B) else TOTAL
    f = kb(B[i][1], (t - s0) / max(1, s1 - s0))
    if i > 0 and t - s0 < .4:
        p = B[i - 1]; pe = s0; ps = p[0]; g = kb(p[1], (t - ps) / max(1, pe - ps)); f = Image.blend(g, f, e((t - s0) / .4))
    return f
AVD = O + 'av/'; AVN = None; AVS = .72
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, 1790 - im.height))
Y1955 = text_img([('1955', MINT)], osw(230, b'Bold'))
SUB1 = text_img([('THE FIRST GMT-MASTER', WHITE)], osw(52, b'SemiBold'))
SUB2 = text_img([('MADE FOR PAN AM PILOTS', WHITE)], osw(52, b'SemiBold'))

GL = glow(1300, 1300, 90)
LOGO = Image.open(D + 'awc_white.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox()); LOGO = LOGO.resize((380, round(LOGO.height * 380 / LOGO.width)), Image.LANCZOS)
LOGO_S = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width)), Image.LANCZOS)
PHOTO = load_watch(S + 'pepsi.png', 760)
CARD = [text_img([('ROLEX ', WHITE), ('GMT-MASTER II "PEPSI"', MINT)], osw(64, b'SemiBold')),
        text_img([('126710BLRO  ·  Oystersteel  ·  Jubilee  ·  40 mm', (205, 210, 208))], osw(40, b'Medium')),
        price_pill('115,000', '31,314'),
        text_img([('REACH OUT  ·  DM OR WHATSAPP', WHITE)], osw(42, b'SemiBold'))]
TOPC = text_img([('AVAILABLE NOW IN DUBAI', MINT)], osw(56, b'SemiBold'))
def endcard(cv, t):
    k = e((t - T_CARD) / .45)
    if k <= 0: return
    paste(cv, GL, W / 2, 650, alpha=k); paste(cv, PHOTO, W / 2, 650, alpha=k, scale=(.94 + .06 * k) * .82)
    paste(cv, TOPC, W / 2, 290, alpha=e((t - T_CARD - .25) / .35))
    for im, y, d in zip(CARD, (1000, 1072, 1165, 1265), (.15, .25, T['reach'] - T_CARD, T['reach'] - T_CARD + .3)):
        paste(cv, im, W / 2, y, alpha=e((t - T_CARD - d) / .4))

PILL_Y = 1268
_y = np.arange(H, dtype=np.float32)
_f = np.clip((_y - 250) / 230, 0, 1) * (1 - np.clip((_y - 1500) / 230, 0, 1)) * .85 + .15 * (1 - np.clip((_y - 1500) / 230, 0, 1))
_f = np.clip((_y - 250) / 230, 0, 1) * (1 - np.clip((_y - 1270) / 190, 0, 1))
_f = _f ** 0.8
FADE = Image.fromarray((np.repeat(_f[:, None], W, 1) * 255).astype(np.uint8))
def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 60)))
    wa = 1 - e((t - T_CARD) / .4)
    if wa > 0:
        k, b = cam(t)
        g_gmt = max(win(t, T['s2'] + .1, T['s3'], .3, .4), win(t, T['stay'], T['s5'], .3, .4), win(t, T['look'], T['s6'], .3, .3),
                    win(t, T['readsT'], T['s8'], .3, .3), win(t, T['redh'], T['bez'], .2, .2))
        g_hour = max(win(t, T['s4'] + .3, T['s5'] - .1, .3, .3), win(t, T['s8'], T['redh'], .2, .2))
        patch = compose_patch(t, 0, 0)
        full = L['clean'].copy(); full.paste(patch, (X0, Y0))
        dimw = 1 - .7 * win(t, T['s9'], T_CARD, .5, .3)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        paste(lay, GL, b[0], b[1], alpha=.8)
        draw_photo(lay, full, k, *b, 1.0)
        lay.putalpha(ImageChops.multiply(lay.getchannel('A'), FADE))
        a_all = wa * dimw * e(t / .5)
        if a_all < .999: lay.putalpha(lay.getchannel('A').point(lambda v, q=a_all: int(v * q)))
        cv.alpha_composite(lay)
        cx, cy = b; r0, r1 = (RI - 4) * k, (RO + 2) * k
        # 24-hour bezel band
        ring_outline(cv, cx, cy, r0, r1, win(t, T['reads'] + .2, T['s3'] - .1) + win(t, T['bez'], T['s9'] - .1, .2, .3))
        # day / night halves (PIL angles: 0 = 3 o'clock, clockwise) -> red = bottom half
        ring_outline(cv, cx, cy, r0, r1, win(t, T['s5'], T['blue'] - .05, .25, .2), 0, 180, dim=1)
        ring_outline(cv, cx, cy, r0, r1, win(t, T['blue'], T['look'] - .05, .25, .2), 180, 360, dim=1)
        # what the red hand reads on the bezel
        rr = (RI + RO) / 2
        mx, my = to_screen(*polar(152.0, rr), k, b)
        marker(cv, mx, my, 44 * k, win(t, T['stay'] + .3, T['s5']) + win(t, T['readsT'] + .2, T['s8'] - .1))
        # pills
        a = win(t, T['around'], T['reads'])
        if a: paste(cv, pill('1 TURN = 24 HOURS', MINT), 540, PILL_Y, alpha=a)
        a = win(t, T['reads'] + .2, T['s3'] - .1)
        if a: paste(cv, pill('24-HOUR BEZEL'), 540, PILL_Y, alpha=a)
        a = win(t, T['fwd'], T['stay'] - .05)
        if a:
            n = sum(1 for i in range(4) if t >= T['fwd'] + .05 + i * .2 + .06)
            if n: paste(cv, pill(f'HOUR HAND  +{n}H', MINT), 540, PILL_Y, alpha=a)
        a = win(t, T['stay'], T['s5'] - .05)
        if a:
            paste(cv, pill('HOUR HAND: SINGAPORE  14:10'), 540, PILL_Y - 2, alpha=a)
            paste(cv, pill('RED HAND: DUBAI  10:10', MINT), 540, PILL_Y + 88, alpha=e((t - T['stay'] - .35) / .3) * a)
        a = win(t, T['s5'] + .1, T['blue'] - .05)
        if a: paste(cv, pill('DAY', WHITE, 'sun'), 540, cy + r1 + 62, alpha=a)
        a = win(t, T['blue'] + .05, T['look'] - .05)
        if a: paste(cv, pill('NIGHT', WHITE, 'moon'), 540, cy - r1 - 80, alpha=a)
        a = win(t, T['look'] + .1, T['s6'] - .05)
        if a: paste(cv, pill('RED HAND ON RED: DAY IN DUBAI', WHITE, 'sun'), 540, PILL_Y, alpha=a)
        a = win(t, T['clicks'] + .05, T['s7'] - .05)
        if a:
            n = sum(1 for tt in CLICK_TIMES[:5] if t >= tt - .04)
            if n: paste(cv, pill(f'CLICK {n}' if t < T['oneclick'] else '1 CLICK = 1 HOUR', MINT), 540, PILL_Y, alpha=a)
        a = win(t, T['s7'] + .05, T['readsT'] + .1)
        if a: paste(cv, pill("HANDS DON'T MOVE"), 540, PILL_Y, alpha=a)
        a = win(t, T['readsT'] + .2, T['s8'] - .1)
        if a: paste(cv, pill('RED HAND ON BEZEL: TOKYO  15:10', MINT), 540, PILL_Y, alpha=a)
        for i, (key, txt, col) in enumerate((('s8', 'HANDS: SINGAPORE  14:10', WHITE), ('redh', 'RED HAND: DUBAI  10:10', MINT), ('bez', 'BEZEL: TOKYO  15:10', WHITE))):
            a = win(t, T[key] + .05, T['s9'] - .15)
            if a: paste(cv, pill(txt, col), 540, PILL_Y - 176 + i * 88, alpha=a)
        # flight cards
        fa = win(t, T['s3'] + .1, T['s5'] - .1, .35, .35)
        if fa: flight_card(cv, t, fa, ('DUBAI', '10:10'), ('SINGAPORE', '14:10'), e((t - T['ahead4']) / .4), e((t - T['s3'] - .3) / 1.4), '+4 HOURS', e((t - T['ahead4'] - .2) / .4))
        fa = win(t, T['s6'] + .1, T['s8'] - .1, .35, .35)
        if fa: flight_card(cv, t, fa, ('DUBAI', '10:10'), ('TOKYO', '15:10'), e((t - T['readsT']) / .4), e((t - T['s6']) / 1.2), '+5 HOURS', e((t - T['ahead5'] - .2) / .4))
        a = win(t, T['s9'] + .1, T_CARD - .05, .4, .3)
        if a:
            paste(cv, Y1955, 540, 800, alpha=a * e((t - T['y1955'] + .2) / .3), scale=.9 + .1 * e((t - T['y1955'] + .2) / .4))
            paste(cv, SUB1, 540, 980, alpha=a * e((t - T['s9'] - .2) / .4))
            paste(cv, SUB2, 540, 1060, alpha=a * e((t - T['panam']) / .4))
    # header
    ha = 1 - e((t - T_CARD + .2) / .3)
    hk = 1 - e((t - T['s2'] + .3) / .3)
    if hk > 0:
        paste(cv, HOOK[0], W / 2, 290, alpha=hk * e(t / .25), scale=.9 + .1 * e(t / .3)); paste(cv, HOOK[1], W / 2, 390, alpha=hk * e((t - .25) / .3), scale=.9 + .1 * e((t - .25) / .3))
    else:
        paste(cv, HEAD, W / 2, 270, alpha=ha * e((t - T['s2'] + .1) / .3))
        cur = [k_ for s, k_ in KICKS if t >= s - .05][-1]; s0 = [s for s, k_ in KICKS if k_ == cur][0]
        if cur: paste(cv, KICK_IMG[cur], W / 2, 335, alpha=ha * e((t - s0 + .05) / .25))
    endcard(cv, t)
    avatar(cv, t)
    cw_ = [w for w in words if w['s'] - .02 <= t < w['e'] + .12]
    if not cw_:
        pw = [w for w in words if w['e'] <= t]
        if pw and t - pw[-1]['e'] < .25: cw_ = [pw[-1]]
    if cw_ and t < words[-1]['e'] + .3:
        ci = capword(cw_[-1]['w']); paste(cv, ci, min(330, max(90 + ci.width / 2, 330)), 1585)
    paste(cv, LOGO_S, 120, 1770 + LOGO_S.height / 2)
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
    audio = os.environ.get('AUDIO')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', O + '_parts.txt']
    if audio: cmd += ['-i', audio, '-map', '0:v', '-map', '1:a', '-c:a', 'aac']
    else: cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:a', 'aac']
    subprocess.run(cmd + ['-c:v', 'copy', '-t', f'{TOTAL:.2f}', OUT], check=True)
    print('done', OUT)

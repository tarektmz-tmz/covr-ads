"""TRAPS demo reel (silent), our own avatar, 1080x1920 30fps. python3 traps.py out.mp4 [stills]"""
import sys, math, subprocess, functools
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0, '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/ref2')
sys.path.insert(0, '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/traps')
import rig
from lib import osw
W, H, FPS = 1080, 1920, 30
TOTAL = 38.3
MINT = (126, 224, 184); RED = (240, 70, 60); WHITE = (240, 242, 240); SOFT = (170, 175, 180)
INTER = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def fi(sz, b=False): return ImageFont.truetype(INTER_B if b else INTER, sz)

def cl(x): return max(0.0, min(1.0, x))
def ease(x): x = cl(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def win(t, a, b, fi_=.35, fo=.35): return ease((t - a) / fi_) * (1 - ease((t - b) / fo))
def lerp(a, b, k): return a + (b - a) * k

# ---------- background
def make_bg():
    y, x = np.mgrid[:H, :W].astype(np.float32)
    r = np.hypot((x - W / 2) / W, (y - H * .45) / H)
    v = np.clip(1 - r * 1.25, 0, 1)
    base = np.array([30, 31, 35], np.float32); hi = np.array([50, 51, 56], np.float32)
    img = base + (hi - base) * v[..., None]
    img += np.random.default_rng(3).normal(0, 1.2, (H, W, 1))
    return Image.fromarray(img.clip(0, 255).astype(np.uint8)).convert('RGBA')
BG = None

# ---------- figure cache
def q(v, s=.02): return round(v / s) * s
@functools.lru_cache(maxsize=500)
def _fig(key, k, crop):
    P = dict(key); return rig.render(P, k, crop)[0]
def fig(P, k=1.0, crop=(-290, -10, 290, 1400)):
    P = dict(P)
    for kk in ('trap', 'shrug', 'fat', 'slim', 'pump', 'glow', 'musc'):
        if kk in P: P[kk] = q(P[kk])
    key = tuple(sorted((a, tuple(b) if isinstance(b, list) else b) for a, b in P.items()))
    return _fig(key, round(k, 3), crop)

@functools.lru_cache(maxsize=200)
def _ramp(h, n):
    v = np.ones(h, np.float32); v[h - n:] = np.linspace(1, 0, n) ** 1.6; return v
def fade_bottom(im, n=160):
    a = np.asarray(im.getchannel('A')).astype(np.float32) * _ramp(im.height, n)[:, None]
    im = im.copy(); im.putalpha(Image.fromarray(a.astype(np.uint8))); return im
def put(cv, im, x, y, alpha=1.0, anchor='tl'):
    if alpha <= .003 or im is None: return
    if anchor == 'c': x -= im.width / 2; y -= im.height / 2
    elif anchor == 'b': x -= im.width / 2; y -= im.height
    elif anchor == 't': x -= im.width / 2
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    cv.alpha_composite(im, (int(round(x)), int(round(y))))

def shadow(cv, cx, y, w, a=.55):
    if a <= 0: return
    m = Image.new('L', (int(w * 2.4), 90), 0); ImageDraw.Draw(m).ellipse([w * .2, 25, w * 2.2, 65], fill=int(255 * a))
    m = m.filter(ImageFilter.GaussianBlur(14)); lay = Image.new('RGBA', m.size, (0, 0, 0, 0)); lay.putalpha(m)
    put(cv, lay, cx, y, anchor='c')

def person(cv, P, k, cx, feet_y, alpha=1.0, crop=(-290, -10, 290, 1400)):
    im = fig(P, k, crop)
    shadow(cv, cx, feet_y - 4 * k, 150 * k, .5 * alpha)
    put(cv, im, cx - (0 - crop[0]) * k, feet_y - (1386 - crop[1]) * k, alpha)
    return lambda ux, uy: (cx + ux * k, feet_y - (1386 - uy) * k)

# ---------- text
_tc = {}
def txt(s, font, col=WHITE, track=0):
    key = (s, id(font), col, track)
    if key in _tc: return _tc[key]
    d0 = ImageDraw.Draw(Image.new('RGBA', (4, 4)))
    widths = [d0.textlength(c, font=font) for c in s]; wtot = int(sum(widths) + track * (len(s) - 1)) + 8
    asc, desc = font.getmetrics(); im = Image.new('RGBA', (wtot, asc + desc + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 4
    for c, wc in zip(s, widths): d.text((x, 4), c, font=font, fill=col); x += wc + track
    im = im.crop(im.getbbox()); _tc[key] = im; return im

def label(cv, s, x, y, alpha=1.0, col=WHITE, size=30, anchor='c', track=3, bold=False):
    put(cv, txt(s, fi(size, bold), col, track), x, y, alpha, anchor)

def chip(s, col=WHITE, edge=MINT, size=30, fill=(18, 20, 22, 225)):
    t = txt(s, fi(size, True), col, 2); w, h = t.width + 48, t.height + 30
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=14, fill=fill, outline=edge + (255,), width=3)
    im.alpha_composite(t, (24, 15)); return im

def leader(cv, p0, p1, prog, col=MINT, alpha=1.0, w=3):
    if prog <= 0 or alpha <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x = lerp(p0[0], p1[0], prog); y = lerp(p0[1], p1[1], prog)
    a = int(255 * alpha)
    d.line([p0, (x, y)], fill=col + (a,), width=w); d.ellipse([p0[0] - 7, p0[1] - 7, p0[0] + 7, p0[1] + 7], fill=col + (a,))
    cv.alpha_composite(lay)

def dashed(cv, pts, prog, col=WHITE, w=5, dash=16, gap=11, alpha=1.0, glow=False):
    if prog <= 0 or alpha <= 0: return
    seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    L = [math.dist(a, b) for a, b in seg]; tot = sum(L); lim = tot * cl(prog)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pos = 0; on = True; run = 0
    for (a, b), l in zip(seg, L):
        if l == 0: continue
        s0 = 0
        while s0 < l and pos + s0 < lim:
            step = min((dash if on else gap) - run, l - s0, lim - pos - s0)
            if on:
                p = (a[0] + (b[0] - a[0]) * s0 / l, a[1] + (b[1] - a[1]) * s0 / l); q2 = (a[0] + (b[0] - a[0]) * (s0 + step) / l, a[1] + (b[1] - a[1]) * (s0 + step) / l)
                d.line([p, q2], fill=col + (int(255 * alpha),), width=w)
            s0 += step; run += step
            if run >= (dash if on else gap) - 1e-6: on = not on; run = 0
        pos += l
    if glow: cv.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    cv.alpha_composite(lay)

def top_line_px(P, k, crop, ox, oy):
    pts = rig.trap_outline_px(P, k, crop); return [(x + ox, y + oy) for x, y in pts]

def sparkle(cv, x, y, r, alpha):
    if alpha <= 0: return
    lay = Image.new('RGBA', (int(r * 4), int(r * 4)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = r * 2
    pts = []
    for i in range(8):
        a = i * math.pi / 4; rr = r if i % 2 == 0 else r * .22
        pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
    d.polygon(pts, fill=(255, 255, 255, 255))
    lay = Image.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)), lay)
    put(cv, lay, x, y, alpha, 'c')

# ---------- props
def suitcase(cv, x, y, w, h, col, alpha=1):
    lay = Image.new('RGBA', (int(w + 20), int(h + 70)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line([(w * .35 + 10, 6), (w * .35 + 10, 70)], fill=(70, 72, 78, 255), width=5); d.line([(w * .65 + 10, 6), (w * .65 + 10, 70)], fill=(70, 72, 78, 255), width=5)
    d.line([(w * .35 + 10, 6), (w * .65 + 10, 6)], fill=(70, 72, 78, 255), width=7)
    d.rounded_rectangle([10, 60, w + 10, h + 60], radius=14, fill=col + (255,), outline=(20, 20, 22, 255), width=3)
    for i in range(1, 4): d.line([(10 + w * i / 4, 66), (10 + w * i / 4, h + 54)], fill=tuple(int(c * .8) for c in col) + (255,), width=3)
    put(cv, lay, x, y + 4, alpha, 'b')

def door(cv, cx, top, w, h, alpha=1.0, open_=1.0):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, x1 = cx - w / 2, cx + w / 2
    # warm room light inside
    inner = Image.new('L', (W, H), 0); ImageDraw.Draw(inner).rectangle([x0, top, x1, top + h], fill=255)
    glowc = Image.new('RGBA', (W, H), (255, 214, 160, 0)); g = np.zeros((H, W), np.float32)
    yy, xx = np.mgrid[:H, :W]; g = np.clip(1 - np.hypot((xx - cx) / (w * .9), (yy - top - h * .35) / (h * .9)), 0, 1) * .55
    glowc.putalpha(Image.fromarray((g * np.asarray(inner) / 255 * 255 * alpha).astype(np.uint8)))
    base = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(base).rectangle([x0, top, x1, top + h], fill=(22, 20, 19, int(255 * alpha)))
    cv.alpha_composite(base); cv.alpha_composite(glowc)
    fr = (64, 44, 34, int(255 * alpha))
    d.rectangle([x0 - 26, top - 26, x1 + 26, top], fill=fr); d.rectangle([x0 - 26, top, x0, top + h], fill=fr); d.rectangle([x1, top, x1 + 26, top + h], fill=fr)
    # open door panel (perspective) on the left
    pw = w * (1 - .78 * open_)
    d.polygon([(x0, top), (x0 + pw, top + 30 * open_), (x0 + pw, top + h - 20 * open_), (x0, top + h)], fill=(92, 62, 46, int(255 * alpha)))
    d.polygon([(x0 + pw * .2, top + 60), (x0 + pw * .8, top + 70 * open_ + 50), (x0 + pw * .8, top + h * .45), (x0 + pw * .2, top + h * .45)], outline=(70, 46, 34, int(255 * alpha)), width=5)
    cv.alpha_composite(lay)

def spotlight(cv, x, y, spread, length, alpha):
    if alpha <= 0: return
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(x - 30, y), (x + 30, y), (x + spread, y + length), (x - spread, y + length)], fill=int(120 * alpha))
    m = m.filter(ImageFilter.GaussianBlur(30)); lay = Image.new('RGBA', (W, H), (255, 250, 235, 0)); lay.putalpha(m); cv.alpha_composite(lay)
    l2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l2)
    d.chord([x - 70, y - 50, x + 70, y + 40], 0, 180, fill=(250, 250, 245, int(255 * alpha))); d.rectangle([x - 6, y - 140, x + 6, y - 30], fill=(80, 82, 88, int(255 * alpha)))
    cv.alpha_composite(l2)

def circle_frame(inner, r, ring=True):
    im = inner.resize((2 * r, 2 * r), Image.LANCZOS).convert('RGBA')
    m = Image.new('L', (2 * r * 3, 2 * r * 3), 0); ImageDraw.Draw(m).ellipse([0, 0, 6 * r - 1, 6 * r - 1], fill=255); m = m.resize((2 * r, 2 * r), Image.LANCZOS)
    im.putalpha(m); out = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); out.alpha_composite(im, (10, 10))
    if ring:
        d = ImageDraw.Draw(out); n = 60
        for i in range(n):
            if i % 2 == 0: d.arc([4, 4, 2 * r + 15, 2 * r + 15], i * 360 / n, (i + .6) * 360 / n, fill=(235, 238, 236, 255), width=5)
    return out

def clock(cv, x, y, r, t, alpha):
    lay = Image.new('RGBA', (2 * r + 8, 2 * r + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = r + 4
    d.ellipse([4, 4, 2 * r + 4, 2 * r + 4], fill=(240, 240, 238, 255), outline=(30, 30, 32, 255), width=4)
    a1 = t * 2 * math.pi / 4; a2 = t * 2 * math.pi / 48
    d.line([(c, c), (c + r * .75 * math.sin(a1), c - r * .75 * math.cos(a1))], fill=(30, 30, 32, 255), width=4)
    d.line([(c, c), (c + r * .5 * math.sin(a2), c - r * .5 * math.cos(a2))], fill=(30, 30, 32, 255), width=5)
    put(cv, lay, x, y, alpha, 'c')

# ---------- avatar presets
AV = dict(trap=1.0, musc=1.0)
TEE = dict(shirt='tee')
PEOPLE = [dict(head='person', musc=0, trap=.15, shirt='tee', long=True, shirtcol=(84, 98, 72), pants=(66, 88, 120), skin=(222, 180, 148), hair=(70, 48, 32), view='back', fat=.15, slim=.2),
          dict(head='person', musc=0, trap=.1, shirt='tee', long=True, shirtcol=(120, 110, 100), pants=(40, 42, 48), skin=(196, 150, 118), hair=(40, 30, 26), view='back', fat=0, slim=.5),
          dict(head='person', musc=0, trap=.2, shirt='tee', long=True, shirtcol=(110, 128, 120), pants=(70, 80, 96), skin=(230, 192, 160), hair=(110, 80, 52), view='back', fat=.3, slim=0)]
HOODIE = dict(head='person', musc=0, trap=.1, shirt='tee', long=True, shirtcol=(40, 52, 92), pants=(66, 88, 120), skin=(222, 180, 148), hair=(30, 26, 24), view='back', fat=.1)

def shrug_at(t, t0):
    """rep: up 0.9s, hold 1.0s, down 1.9s, rest .6s"""
    u = (t - t0) % 4.4
    if u < .9: return ease(u / .9)
    if u < 1.9: return 1.0
    if u < 3.8: return 1 - ease((u - 1.9) / 1.9)
    return 0.0

# ---------- frame
def frame(t):
    cv = BG.copy()
    # S1 title 0-2.2
    if t < 2.6:
        a = win(t, 0, 2.2, .4, .4)
        dots = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(dots)
        for yy in range(0, H, 36):
            for xx in range(18, W, 36): d.point((xx, yy), fill=(255, 255, 255, int(22 * a)))
        cv.alpha_composite(dots)
        sc = 1 + .04 * t
        im = txt('TRAPS', osw(170, b'SemiBold'), WHITE, 6); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
        put(cv, im, W / 2, 900, a, 'c')
        label(cv, 'THE TOP OF YOUR FRAME', W / 2, 1010, a * eo((t - .3) / .5), MINT, 34, track=6)
    # S2 doorway 2.2-9.2
    if 2.0 < t < 9.6:
        a = win(t, 2.2, 9.2, .4, .4)
        door(cv, W / 2, 300, 560, 1250, a, 1)
        k = .8 + .06 * ease((t - 2.2) / 6.5)
        g = .72 + .28 * math.sin((t - 5.2) * 3.2) if t > 5.2 else 0
        g = g * ease((t - 5.2) / .6)
        person(cv, dict(AV, **TEE, glow=g), k, W / 2, 1548, a)
        if t > 5.4: label(cv, 'TRAPS', W / 2 + 330, 560, a * eo((t - 5.4) / .4), RED, 34, track=5, bold=True)
    # S3 close-up shoulders + dashed top line 9.2-15.8
    if 9.0 < t < 16.2:
        a = win(t, 9.2, 15.8, .4, .4)
        k = 2.25; crop = (-235, -10, 235, 560)
        P = dict(AV, glow=.55 * ease((t - 12.8) / .8))
        im = fade_bottom(fig(P, k, crop), 260); ox, oy = W / 2 - im.width / 2, 520
        put(cv, im, ox, oy, a)
        dashed(cv, top_line_px(P, k, crop, ox, oy), ease((t - 9.9) / 2.4), WHITE, 6, alpha=a, glow=True)
        if t > 12.4: label(cv, 'SHOULDER TO SHOULDER', W / 2, 400, a * eo((t - 12.4) / .5), MINT, 34, track=5, bold=True)
    # S4 first thing a room takes in 15.8-17.9
    if 15.6 < t < 18.3:
        a = win(t, 15.8, 17.9, .35, .35)
        for i, P in enumerate(PEOPLE):
            person(cv, dict(P, view='back'), .56, 150 + i * 150, 1560 + i * 8, a)
        k = 1.45; crop = (-235, -10, 235, 620); P = dict(AV, glow=.7)
        im = fade_bottom(fig(P, k, crop), 220); put(cv, im, 790 - im.width / 2, 700, a)
        sparkle(cv, 790 + 60 * k, 700 + 200 * k, 46 + 10 * math.sin(t * 9), a * eo((t - 16.2) / .4))
        sparkle(cv, 790 - 95 * k, 700 + 160 * k, 26, a * eo((t - 16.5) / .4))
        label(cv, 'FIRST THING A ROOM SEES', W / 2, 420, a, MINT, 34, track=5, bold=True)
    # S5 untrained 17.9-29.3
    if 17.7 < t < 23.4:
        a = win(t, 17.9, 23.1, .4, .35)
        shirt = 'tee' if t > 20.5 else 'none'
        k = .92; P = dict(AV, trap=0.0, shirt=shirt)
        crop = (-290, -10, 290, 1400)
        put_at = person(cv, P, k, W / 2, 1660, a)
        ox, oy = W / 2 - 290 * k, 1660 - 1396 * k
        dashed(cv, top_line_px(P, k, crop, ox, oy), ease((t - 18.6) / 1.5), WHITE, 5, alpha=a)
        label(cv, 'UNTRAINED', W / 2, 280, a, SOFT, 34, track=6, bold=True)
        if t > 19.0:
            p = put_at(140, 236); leader(cv, (p[0] + 6, p[1] - 6), (860, 420), eo((t - 19.0) / .5), MINT, a)
            label(cv, 'FLAT EDGE', 860, 390, a * eo((t - 19.4) / .4), MINT, 30, track=3, bold=True)
        if t > 20.7:
            label(cv, 'DROPS STRAIGHT OFF THE COLLAR', W / 2, 1720, a * eo((t - 20.7) / .5), WHITE, 28, track=3)
    if 22.9 < t < 32.9:
        a = win(t, 23.1, 32.5, .4, .4)
        pan = 60 * ease((t - 23.1) / 9)
        k = .74
        line = [(dict(PEOPLE[0]), 150), (dict(PEOPLE[1]), 610), (dict(PEOPLE[2]), 840), (dict(AV, trap=0.0, shirt='tee', view='back'), 380)]
        for P, x in line:
            person(cv, P, k, x - pan, 1560, a)
        for x in (275, 505, 735, 965): suitcase(cv, x - pan + 20, 1560, 92, 150, (64, 66, 72) if x != 505 else (96, 80, 60), a)
        label(cv, 'UNTRAINED · IN LINE AT THE AIRPORT', W / 2, 330, a * eo((t - 23.4) / .5), SOFT, 30, track=4)
        if t > 29.3:
            P = dict(AV, trap=0.0, shirt='tee', view='back'); crop = (-290, -10, 290, 1400)
            ox, oy = 380 - pan - 290 * k, 1560 - 1396 * k
            dashed(cv, top_line_px(P, k, crop, ox, oy), ease((t - 29.4) / 1.0), WHITE, 5, alpha=a)
            put(cv, chip('NOTHING ON TOP', WHITE, RED, 28), 380 - pan, 470, a * eo((t - 30.0) / .4), 'c')
    # S7 trained lift 32.5-38.3
    if 32.3 < t < 38.7:
        a = win(t, 32.5, 38.3, .4, .4)
        tr = ease((t - 33.6) / 2.2); k = .92; crop = (-290, -10, 290, 1400)
        PL = dict(AV, trap=0.0, shirt='white', view='back'); PR = dict(AV, trap=tr, shirt='white', view='back')
        person(cv, PL, k, 300, 1620, a); person(cv, PR, k, 780, 1620, a)
        for P, cx, col in ((PL, 300, SOFT), (PR, 780, MINT)):
            ox, oy = cx - 290 * k, 1620 - 1396 * k
            dashed(cv, top_line_px(P, k, crop, ox, oy), ease((t - 32.9) / 1.0), col, 5, alpha=a, glow=(col == MINT))
        label(cv, 'UNTRAINED', 300, 1680, a, SOFT, 30, track=5, bold=True)
        label(cv, 'TRAINED', 780, 1680, a, MINT, 30, track=5, bold=True)
        label(cv, 'THE TOP LINE LIFTS', W / 2, 300, a * eo((t - 34.0) / .5), WHITE, 36, track=5, bold=True)
    # S8 inside the outline 38.3-43.5
    if 38.1 < t < 43.9:
        a = win(t, 38.3, 43.5, .4, .4)
        k = .95; P = dict(AV, mode='grey', glow=.85); crop = (-290, -10, 290, 1400)
        pt = person(cv, P, k, W / 2, 1690, a)
        ox, oy = W / 2 - 290 * k, 1690 - 1396 * k
        dashed(cv, top_line_px(P, k, crop, ox, oy), 1.0, WHITE, 4, alpha=a * .8)
        for i, (nm, ux, uy, lx, ly) in enumerate((('CHEST', 60, 330, 930, 520), ('ARMS', 175, 440, 950, 760), ('THE MIDDLE', -30, 500, 140, 880))):
            p = pt(ux, uy); tt = 38.8 + i * .7
            leader(cv, p, (lx, ly), eo((t - tt) / .45), WHITE, a, 2)
            label(cv, nm, lx + (0 if lx > 500 else 0), ly - 28, a * eo((t - tt - .3) / .4), WHITE, 26, track=4)
        label(cv, 'ALL INSIDE THE OUTLINE', W / 2, 270, a * eo((t - 40.6) / .5), MINT, 34, track=5, bold=True)
    # S9 close / light / doing something 43.5-50.4
    if 43.3 < t < 50.8:
        a = win(t, 43.5, 50.4, .4, .4)
        P = dict(AV, shirt='none')
        person(cv, P, .92, 420, 1620, a)
        person(cv, HOODIE, .86, 820, 1640, a * eo((t - 44.0) / .5))
        spotlight(cv, 470, 330, 360, 1300, a * eo((t - 45.6) / .5))
        put(cv, chip('SOMEONE CLOSE', WHITE, MINT, 26), 820, 420, a * eo((t - 44.2) / .4) * (1 - eo((t - 45.5) / .3)), 'c')
        put(cv, chip('THE RIGHT LIGHT', WHITE, MINT, 26), 820, 420, a * eo((t - 45.7) / .4) * (1 - eo((t - 47.6) / .3)), 'c')
        put(cv, chip('DOING SOMETHING', WHITE, MINT, 26), 820, 420, a * eo((t - 47.7) / .4), 'c')
    # S10 silhouette: the shape you cut 50.4-55.6
    if 50.2 < t < 56.0:
        a = win(t, 50.4, 55.6, .4, .4); k = .9; crop = (-290, -10, 290, 1400)
        for P, cx, col, nm in ((dict(trap=0.0), 300, SOFT, 'FLAT'), (dict(trap=1.0), 780, MINT, 'LIFTED')):
            im = fig(dict(P, shirt='tee'), k, crop)
            sil = Image.new('RGBA', im.size, (8, 8, 10, 255)); sil.putalpha(im.getchannel('A'))
            ox, oy = cx - 290 * k, 1650 - 1396 * k
            put(cv, sil, ox, oy, a)
            dashed(cv, top_line_px(dict(P), k, crop, ox, oy), ease((t - 51.0) / 1.0), col, 6, alpha=a, glow=(col == MINT))
            label(cv, nm, cx, 1700, a, col, 30, track=6, bold=True)
        label(cv, 'THE SHAPE YOU CUT', W / 2, 270, a * eo((t - 50.8) / .5), WHITE, 36, track=5, bold=True)
    # S11 circles: pump fades, condition swings, weight moves 55.6-62.2
    if 55.4 < t < 62.6:
        a = win(t, 55.6, 62.2, .4, .4)
        spots = [(540, 600, 'PUMP', dict(AV, pump=1.0)), (300, 1080, 'LEAN', dict(AV, slim=.6)), (780, 1080, 'HEAVY', dict(AV, fat=.8, musc=.6))]
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for i in range(3):
            p0 = spots[i]; p1 = spots[(i + 1) % 3]; pr = eo((t - 56.2 - i * .4) / .5)
            d.line([(p0[0], p0[1]), (lerp(p0[0], p1[0], pr), lerp(p0[1], p1[1], pr))], fill=(235, 238, 236, int(200 * a)), width=5)
        cv.alpha_composite(lay)
        for i, (x, y, nm, P) in enumerate(spots):
            ai = a * eo((t - 55.8 - i * .5) / .4)
            if ai <= 0: continue
            sub = Image.new('RGBA', (600, 600), (46, 48, 54, 255))
            im = fig(P, .5, (-290, -10, 290, 1100)); sub.alpha_composite(im, (300 - im.width // 2, 70))
            cr_ = 2 * 0
            sk = rig.trap_outline_px(P, .5, (-290, -10, 290, 1100))
            dd = ImageDraw.Draw(sub)
            pts = [(px + 300 - im.width // 2, py + 62) for px, py in sk]
            for j in range(0, len(pts) - 1, 2): dd.line([pts[j], pts[j + 1]], fill=MINT + (255,), width=5)
            c = circle_frame(sub, 190)
            put(cv, c, x, y, ai, 'c')
            label(cv, nm, x, y + 235, ai, WHITE, 28, track=5, bold=True)
        clock(cv, 540 + 150, 600 - 150, 42, t * 3, a)
        label(cv, 'THE OUTLINE HOLDS', W / 2, 1460, a * eo((t - 58.5) / .5), MINT, 36, track=5, bold=True)
    # S12 four versions 62.2-73.6
    if 62.0 < t < 74.0:
        a = win(t, 62.2, 73.6, .4, .4)
        vers = [('HEAVIER', dict(AV, fat=.75, musc=.5)), ('LEANER', dict(AV, slim=.55)), ('IN SHAPE', dict(AV)), ('OUT OF SHAPE', dict(AV, fat=.45, musc=.15))]
        k = .66; crop = (-290, -10, 290, 1400)
        for i, (nm, P) in enumerate(vers):
            ai = a * eo((t - 62.4 - i * 1.6) / .5)
            cx = 165 + i * 250; fy = 1500
            person(cv, P, k, cx, fy, ai)
            ox, oy = cx - 290 * k, fy - 1396 * k
            dashed(cv, top_line_px(P, k, crop, ox, oy), ai, MINT, 4, dash=10, gap=7, alpha=ai, glow=True)
            label(cv, nm, cx, fy + 50, ai, WHITE, 24, track=3, bold=True)
        label(cv, 'THE ONE THING THAT STAYS', W / 2, 460, a * eo((t - 69.5) / .5), MINT, 36, track=5, bold=True)
    # S13+ shrug 73.6-109
    if t > 73.4:
        a = ease((t - 73.6) / .5)
        sh = shrug_at(t, 80.0) if t > 80.0 else 0.0
        k = .95; P = dict(AV, dumbbells=t > 75.2, shrug=sh, glow=.25 + .55 * sh)
        crop = (-290, -10, 290, 1400)
        cx = W / 2 + (170 * ease((t - 103.4) / .8) if t > 103.4 else 0)
        pt = person(cv, P, k, cx, 1700, a)
        if 77.1 < t < 80.2:
            aa = win(t, 77.1, 79.9, .3, .3)
            im = txt('HEAVY DB SHRUG', osw(120, b'SemiBold'), WHITE, 4)
            put(cv, im, W / 2, 1000, aa, 'c')
        def call(s, t0, t1, ux, uy, lx, ly, edge=MINT):
            aa = win(t, t0, t1, .35, .3)
            if aa <= 0: return
            p = pt(ux, uy); leader(cv, p, (lx, ly + 24), eo((t - t0) / .4), edge, aa)
            put(cv, chip(s, WHITE, edge, 28), lx, ly, aa, 'c')
        call('HEAVIEST PAIR YOU CAN HOLD', 79.6, 82.4, 160, 780, 540, 290)
        call('ARMS HANG · HOOKS ONLY', 82.5, 85.7, -170, 560, 540, 290)
        call('DRIVE SHOULDERS UP', 85.9, 90.6, 130, 240 - 32 * sh, 760, 290)
        if 90.7 < t < 94.6:
            aa = win(t, 90.7, 94.6, .35, .3); p = pt(150, 260)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = 70
            d.arc([p[0] - r, p[1] - r, p[0] + r, p[1] + r], 200, 520, fill=RED + (int(255 * aa),), width=7)
            d.line([(p[0] - 60, p[1] + 60), (p[0] + 60, p[1] - 60)], fill=RED + (int(255 * aa),), width=8)
            cv.alpha_composite(lay)
            put(cv, chip('NO ROLLING', WHITE, RED, 28), 780, 290, aa, 'c')
        call('HOLD THE TOP · FULL BEAT', 94.6, 97.6, 130, 240 - 32 * sh, 700, 290)
        call('LOWER SLOW', 97.7, 100.6, -130, 240 - 32 * sh, 360, 290)
        call('FEEL THE STRETCH', 100.7, 103.5, 60, 205 - 30 * sh, 540, 290)
        if t > 103.4:
            aa = ease((t - 103.6) / .6)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.rounded_rectangle([70, 300, 470, 860], radius=26, fill=(16, 18, 20, int(225 * aa)), outline=MINT + (int(255 * aa),), width=3)
            cv.alpha_composite(lay)
            put(cv, txt('PROTOCOL', osw(66, b'SemiBold'), WHITE, 4), 270, 370, aa, 'c')
            label(cv, 'TRAPS / DB SHRUGS', 270, 438, aa, MINT, 24, track=4)
            for i, (kk, vv) in enumerate((('SETS', '4'), ('REPS', '10'))):
                ai = aa * eo((t - 104.2 - i * .4) / .4); y = 540 + i * 110
                label(cv, kk, 120, y, ai, SOFT, 28, anchor='tl', track=4)
                put(cv, txt(vv, osw(80, b'SemiBold'), WHITE, 2), 420, y - 18, ai, 'tl' if False else 'c')
            ai = aa * eo((t - 105.2) / .5)
            label(cv, 'GO HEAVIER', 270, 770, ai, MINT, 28, track=4, bold=True)
            label(cv, 'BEFORE LONGER', 270, 808, ai, MINT, 28, track=4, bold=True)
    fade = 1 - ease((t - (TOTAL - .6)) / .6)
    if fade < 1:
        cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * (1 - fade)))))
    return cv.convert('RGB')

def _init():
    global BG
    BG = make_bg()

def _chunk(args):
    i0, i1, path = args
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return path

if __name__ == '__main__':
    out = sys.argv[1]; D = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/traps/'
    if len(sys.argv) > 2:
        _init()
        for s_ in sys.argv[2].split(','): frame(float(s_)).save(D + f'st_{s_}.jpg', quality=85)
        sys.exit()
    n = int(TOTAL * FPS); K = 4; step = math.ceil(n / K)
    jobs = [(i * step, min(n, (i + 1) * step), D + f'_p{i}.mp4') for i in range(K)]
    with Pool(K, initializer=_init) as p: parts = p.map(_chunk, jobs)
    open(D + '_parts.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', D + '_parts.txt', '-c', 'copy', out], check=True)
    print('done', out)

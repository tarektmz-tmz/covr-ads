"""Richard Mille RM 27-04 'hangs on strings' explainer (our own build of the reference's beats).
Light paper background, real RM photos, line drawings (racket, ball, shock rings, cable loupe, court), word-chunk captions.
Usage: python3 rm27.py out.mp4 [stills t1,t2,...]   (timings estimated; real voice: put words.json next to OUT)"""
import sys, os, math, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H, FPS = 1080, 1920, 30
R = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/rm/'
REF = '/home/user/covr-ads/reels/refs/rm27-04/'
LOGO = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/ref2/awc_white.png'
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; IS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
INK = (38, 38, 40); GRN = (22, 112, 68); PAPER = (238, 236, 230)
OUT = sys.argv[1]

SENT = [  # (kicker, sentence with [green] words)
    ("RICHARD MILLE RM 27-04", "Rafael Nadal played tennis wearing a [million-dollar] watch."),
    ("RICHARD MILLE RM 27-04", "So why didn't it [break?]"),
    ("RM 27-04 · MADE FOR NADAL", "It's a Richard Mille built [for him.]"),
    ("30 GRAMS WITH ITS STRAP", "Every shot sends a shock [into the wrist,] and a hit like that can damage the [tiny parts] inside a watch."),
    ("30 GRAMS WITH ITS STRAP", "So how do you [protect] it?"),
    ("THE MOVEMENT FLOATS", "Richard Mille takes the movement, the [engine] of the watch, and hangs it on [strings.]"),
    ("0.27 MM BRAIDED STEEL CABLE", "One steel cable, just [0.27 mm] thick, strung across the case like a [tennis racket.]"),
    ("TESTED TO 12,000 G", "When the ball hits, the strings [absorb the shock] and the movement rides it out."),
    ("AUSTRALIAN OPEN 2022", "He wore it through the whole [Australian Open] and won his [21st] Grand Slam."),
    ("RICHARD MILLE RM 27-04", "A [million-dollar] watch, hanging on [strings.]"),
]


def cl(x): return max(0.0, min(1.0, x))
def e(x): x = cl(x); return x * x * (3 - 2 * x)
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def fnt(p, s): return ImageFont.truetype(p, s)


# ---------- timing: real voice words.json if present, else estimate
def words_timeline():
    toks = []
    for si, (_, s) in enumerate(SENT):
        green = False
        for w in s.split():
            g0 = w.startswith('['); g1 = w.endswith(']') or w.rstrip('?.,').endswith(']')
            if g0: green = True
            toks.append(dict(w=w.replace('[', '').replace(']', ''), g=green, s=si))
            if g1: green = False
    wj = os.path.join(os.path.dirname(os.path.abspath(OUT)), 'words.json')
    if os.path.exists(wj):
        ws = json.load(open(wj))
        for t, x in zip(toks, ws): t['a'], t['b'] = x['start'], x['end']
        return toks, ws[-1]['end'] + 1.6
    t = .35
    for k in toks:
        d = .16 + .042 * len(k['w']); k['a'], k['b'] = t, t + d; t += d
        if k['w'][-1] in '.?': t += .32
        elif k['w'][-1] == ',': t += .16
    return toks, t + 1.6


TOK, TOTAL = words_timeline()
SS = [(min(k['a'] for k in TOK if k['s'] == i), max(k['b'] for k in TOK if k['s'] == i)) for i in range(len(SENT))]


def chunks():   # caption chunks: <=4 words, break after punctuation
    out, cur = [], []
    for k in TOK:
        cur.append(k)
        if k['w'][-1] in '.,?' or len(cur) == 4 or (k is TOK[-1]):
            out.append(cur); cur = []
    return out


CH = chunks()


def cap_img(ch):
    f = fnt(IB, 76); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); sp = d0.textlength(' ', font=f)
    lines, line, wd = [], [], 0
    for k in ch:
        lw = d0.textlength(k['w'], font=f)
        if line and wd + sp + lw > 900: lines.append(line); line, wd = [], 0
        line.append((k, lw)); wd += (sp if len(line) > 1 else 0) + lw
    lines.append(line)
    im = Image.new('RGBA', (W, 96 * len(lines) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for li, ln in enumerate(lines):
        tw = sum(w for _, w in ln) + sp * (len(ln) - 1); x = (W - tw) / 2
        for k, lw in ln: d.text((x, li * 96), k['w'], font=f, fill=GRN if k['g'] else INK); x += lw + sp
    return im


CAPS = [cap_img(c) for c in CH]


def kicker_img(s):
    f = fnt(IS, 30); txt = '  '.join(s); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    s2 = ' '.join(list(s.replace(' ', ' ')))
    w = int(d0.textlength(s2, font=f)) + 10; im = Image.new('RGBA', (w, 44), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), s2, font=f, fill=GRN); return im


KICK = [kicker_img(k) for k, _ in SENT]


# ---------- watch layers
def load_cut(name, src):
    cut = Image.open(R + name).convert('RGBA')
    org = Image.open(REF + src).convert('RGB').resize(cut.size, Image.LANCZOS)
    a = np.array(cut)[:, :, 3].astype(np.float32)
    o = np.array(org).astype(np.float32); dist = np.abs(o - 250).max(2)   # union with "not white" so the orange crown survives
    extra = np.clip((dist - 18) * 8, 0, 255); extra = np.array(Image.fromarray(extra.astype(np.uint8)).filter(ImageFilter.MedianFilter(5)))
    a = np.maximum(a, extra); arr = np.array(cut); arr[:, :, :3] = o.astype(np.uint8); arr[:, :, 3] = a.astype(np.uint8)
    im = Image.fromarray(arr); return im.crop(im.getbbox())


WF = load_cut('w_full.png', '05_front_full.png')
def _fade_ends(im, frac=.07):   # soften the photo's hard strap cuts top and bottom
    a = np.array(im.getchannel('A')).astype(np.float32); n = int(im.height * frac)
    r = np.linspace(0, 1, n)[:, None]; a[:n] *= r; a[-n:] *= r[::-1]
    im.putalpha(Image.fromarray(a.astype(np.uint8))); return im
WF = _fade_ends(WF)
# window (movement) mask on WF: superellipse around the dial opening
def window_mask(im, cx, cy, rx, ry, p=3.2):
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    m = (np.abs((xx - cx) / rx) ** p + np.abs((yy - cy) / ry) ** p) <= 1
    return Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
bb = Image.open(R + 'w_full.png').getbbox()
WCX, WCY = 585 - bb[0], 680 - bb[1]
WMASK = window_mask(WF, WCX, WCY, 255, 305)
INNER = WF.copy(); INNER.putalpha(ImageChops.multiply(WF.getchannel('A'), WMASK))


def watch_layer(jig=(0, 0), lift=0.0):
    if jig == (0, 0) and lift == 0: return WF
    base = WF.copy(); inner = INNER
    if lift:
        sc = 1 + .05 * lift; inner = INNER.resize((round(WF.width * sc), round(WF.height * sc)), Image.LANCZOS)
        ox = round(WCX * sc - WCX); oy = round(WCY * sc - WCY); tmp = Image.new('RGBA', WF.size, (0, 0, 0, 0)); tmp.alpha_composite(inner, (-ox, -oy)); inner = tmp
        sh = Image.new('RGBA', WF.size, (0, 0, 0, 0)); sh.putalpha(WMASK.point(lambda v: int(v * .35 * lift)))
        base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    shifted = Image.new('RGBA', WF.size, (0, 0, 0, 0)); shifted.alpha_composite(inner, (int(jig[0]), int(jig[1])))
    shifted.putalpha(ImageChops.multiply(shifted.getchannel('A'), WMASK)); base.alpha_composite(shifted); return base


SHADOW = None
def paste_watch(cv, img, cx, cy, h, rot=0.0, alpha=1.0):
    global SHADOW
    s = h / img.height; im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    if alpha < 1: im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').point(lambda v: int(v * .28)))
    sh = sh.filter(ImageFilter.GaussianBlur(22)); cv.alpha_composite(sh, (int(cx - im.width / 2 + 18), int(cy - im.height / 2 + 30)))
    cv.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
    return s


# ---------- line drawings (our own)
def racket(scale=1.0, reveal=1.0, strings=True):
    w, h = int(330 * scale), int(760 * scale); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lw = max(3, int(6 * scale)); hx, hy, rx, ry = w / 2, 230 * scale, 150 * scale, 215 * scale
    d.ellipse([hx - rx, hy - ry, hx + rx, hy + ry], outline=INK, width=lw)
    d.ellipse([hx - rx + 14 * scale, hy - ry + 14 * scale, hx + rx - 14 * scale, hy + ry - 14 * scale], outline=INK, width=max(2, lw // 2))
    if strings:
        for i in range(-6, 7):
            x = hx + i * rx / 7.5; yy = ry * math.sqrt(max(0, 1 - ((x - hx) / (rx - 14 * scale)) ** 2)) - 14 * scale
            if yy > 0: d.line([x, hy - yy, x, hy + yy], fill=INK, width=max(1, lw // 3))
            y = hy + i * ry / 7.5; xx = rx * math.sqrt(max(0, 1 - ((y - hy) / (ry - 14 * scale)) ** 2)) - 14 * scale
            if xx > 0: d.line([hx - xx, y, hx + xx, y], fill=INK, width=max(1, lw // 3))
    d.line([hx - 40 * scale, hy + ry - 8, hx - 14 * scale, h - 210 * scale], fill=INK, width=lw)
    d.line([hx + 40 * scale, hy + ry - 8, hx + 14 * scale, h - 210 * scale], fill=INK, width=lw)
    d.rounded_rectangle([hx - 22 * scale, h - 215 * scale, hx + 22 * scale, h - 10], radius=12 * scale, outline=INK, width=lw)
    for k in range(5): y = h - 190 * scale + k * 36 * scale; d.line([hx - 22 * scale, y, hx + 22 * scale, y + 18 * scale], fill=INK, width=max(1, lw // 2))
    if reveal < 1:
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rectangle([0, 0, w, h * reveal], fill=255); im.putalpha(ImageChops.multiply(im.getchannel('A'), m))
    return im


def ball(r=34):
    im = Image.new('RGBA', (2 * r + 8, 2 * r + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = r + 4
    d.ellipse([4, 4, 4 + 2 * r, 4 + 2 * r], fill=(222, 232, 120, 255), outline=INK, width=4)
    d.arc([c - r * 1.6, c - r * .9, c - r * .25, c + r * .9], -60, 60, fill=INK, width=3)
    d.arc([c + r * .25, c - r * .9, c + r * 1.6, c + r * .9], 120, 240, fill=INK, width=3); return im


def rings(k):   # shock / balance-wheel diagram drawn progressively
    im = Image.new('RGBA', (620, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = 310
    for i, r in enumerate((290, 230, 175, 120, 70, 26)):
        q = cl(k * 7 - i)
        if q > 0: d.arc([c - r, c - r, c + r, c + r], -90, -90 + 360 * q, fill=INK, width=5 if i == 0 else 4)
    if k > .75:
        q = cl((k - .75) * 4)
        for a in (90, 210, 330):
            ax, ay = math.cos(math.radians(a)), math.sin(math.radians(a))
            d.line([c + 26 * ax, c + 26 * ay, c + (26 + 264 * q) * ax, c + (26 + 264 * q) * ay], fill=INK, width=5)
        d.ellipse([c - 18, c - 18, c + 18, c + 18], fill=INK)
    return im


def loupe(k):   # magnified braided cable + tag
    r = 210; im = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = r + 10
    d.ellipse([10, 10, 10 + 2 * r, 10 + 2 * r], fill=(250, 249, 245, 255), outline=INK, width=7)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse([18, 18, 2 * r + 2, 2 * r + 2], fill=255)
    cab = Image.new('RGBA', im.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(cab)
    n = cl(k * 1.4); L = 2 * r * n; ux, uy = .7071, -.7071; px, py = -uy, ux
    x0, y0 = c - r * ux, c - r * uy
    for side in (-1, 1):   # cable outline
        dc.line([x0 + side * 34 * px, y0 + side * 34 * py, x0 + L * ux + side * 34 * px, y0 + L * uy + side * 34 * py], fill=INK, width=5)
    s_ = 0
    while s_ < L:          # twisted strands
        ax, ay = x0 + s_ * ux, y0 + s_ * uy
        dc.line([ax - 30 * px, ay - 30 * py, ax + 18 * ux + 30 * px, ay + 18 * uy + 30 * py], fill=INK, width=4)
        dc.line([ax - 22 * px + 8 * ux, ay - 22 * py + 8 * uy, ax + 14 * ux + 22 * px, ay + 14 * uy + 22 * py], fill=(140, 140, 140, 255), width=2)
        s_ += 22
    cab.putalpha(ImageChops.multiply(cab.getchannel('A'), m)); im.alpha_composite(cab); return im


def tag(txt, size=30):
    f = fnt(IS, size); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); lines = txt.split('\n')
    w = int(max(d0.textlength(l, font=f) for l in lines)) + 40; h = int(len(lines) * size * 1.25) + 26
    im = Image.new('RGBA', (w, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line([w / 2, 0, w / 2, 40], fill=INK, width=3); d.ellipse([w / 2 - 6, 0, w / 2 + 6, 12], fill=INK)
    d.rectangle([2, 40, w - 2, 40 + h], fill=(250, 249, 245, 255), outline=INK, width=3)
    for i, l in enumerate(lines): d.text(((w - d0.textlength(l, font=f)) / 2, 52 + i * size * 1.25), l, font=f, fill=INK)
    return im


def court(k, cx, cy):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = eo(k)
    top, bot = cy - 330, cy + 430; tl, tr = cx - 250, cx + 250; bl, br = cx - 470, cx + 470
    segs = [((tl, top), (bl, bot)), ((tr, top), (br, bot)), ((tl, top), (tr, top)), ((bl, bot), (br, bot)),
            ((cx - 190, top), (cx - 360, bot)), ((cx + 190, top), (cx + 360, bot)), ((cx - 215, cy - 60), (cx + 215, cy - 60)), ((cx, cy - 60), (cx, bot))]
    for i, (a, b) in enumerate(segs):
        p = cl(q * 2.2 - i * .15)
        if p > 0: d.line([a, (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)], fill=INK, width=4)
    return im


def paper():
    y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * .5) / H) ** 2)
    base = np.array(PAPER, np.float32)[None, None] * (1 - .16 * r[..., None] ** 1.6)
    base += np.random.default_rng(1).normal(0, 2.2, (H, W, 1)); return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')


BG = paper()
lg = Image.open(LOGO).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg = lg.resize((220, round(lg.height * 220 / lg.width)), Image.LANCZOS)
LOGO_D = Image.new('RGBA', lg.size, INK + (255,)); LOGO_D.putalpha(lg.getchannel('A'))
RACK = racket(1.0); TAG_PRICE = tag('$1.05M\nAT LAUNCH'); TAG_MM = tag('0.27 MM'); TAG_AO = tag('AUSTRALIAN OPEN\n2022')
BALL = ball()
F21 = fnt(IB, 230); FGS = fnt(IS, 34)


def P(cv, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * cl(a))))
    cv.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def sent_at(t):
    for i, (a, b) in enumerate(SS):
        nb = SS[i + 1][0] if i + 1 < len(SS) else TOTAL
        if t < nb: return i, (t - a) / max(.01, b - a)
    return len(SS) - 1, 1.0


def frame(t):
    cv = BG.copy(); si, sp = sent_at(t)
    cx, cy, h, rot, wa = 540, 1110, 980, 0.0, 1.0
    jig, lift = (0, 0), 0.0
    # global gentle push-in
    h *= 1 + .02 * t / TOTAL
    if t < SS[0][0] + .6: q = eo((t - .05) / .6); cy += 60 * (1 - q); wa = q
    if si in (0, 3): cx = 610
    if si == 6: cx = 600
    if si == 1: rot = 7 * math.sin(math.pi * cl(sp)) * math.sin(cl(sp) * 6)
    if si == 3:
        a, b = SS[3]; hit = a + (b - a) * .30
        if t > hit: d = t - hit; jig = (10 * math.exp(-d * 4) * math.sin(d * 45), 0); rot = 2.5 * math.exp(-d * 4) * math.sin(d * 30)
        if sp > .45: wa = 1 - .8 * e((sp - .45) / .1)
    if si == 5: q = e(sp * 1.3); h *= 1 + .3 * q; cy += 120 * q; lift = q
    if si == 6: h *= 1.3; cy += 120; lift = 1.0
    if si == 7:
        h *= 1.3 - .3 * e(sp * 2); cy += 120 * (1 - e(sp * 2)); lift = 1 - e(sp * 2)
        a, b = SS[7]; hit = a + (b - a) * .25
        if t > hit: d = t - hit; jig = (16 * math.exp(-d * 3) * math.sin(d * 38), 10 * math.exp(-d * 3) * math.cos(d * 31))
    if si == 8: h *= .74; cy += 150
    if si == 9: h *= .92; cy += 20
    # behind-watch drawings
    if si == 8: cv.alpha_composite(court((t - SS[8][0]) / 1.2, cx, cy))
    if si == 0:
        k = eo((t - .2) / .9); P(cv, RACK.rotate(18, Image.BICUBIC, expand=True), 250 - 120 * (1 - k), 900, a=k, sc=.9)
    if si == 3 and sp <= .55:
        a, b = SS[3]; hit = a + (b - a) * .30; k = cl((t - a) / max(.01, hit - a))
        P(cv, RACK.rotate(40 - 40 * eo(k), Image.BICUBIC, expand=True), 240, 1000, a=min(1, k * 4) * (1 - e((sp - .45) / .1)), sc=.8)
        if k < 1:
            d = ImageDraw.Draw(cv); bx, by = 250 + (cx - 300 - 250) * k, 760 + (cy - 820) * k - 160 * math.sin(math.pi * k)
            for j in range(0, int(k * 20)): fx = 250 + (cx - 300 - 250) * j / 20; fy = 760 + (cy - 820) * j / 20 - 160 * math.sin(math.pi * j / 20); d.ellipse([fx - 4, fy - 4, fx + 4, fy + 4], fill=INK)
            P(cv, BALL, bx, by)
    wl = watch_layer(jig, lift); s = paste_watch(cv, wl, cx, cy, h, rot, wa)
    # over-watch drawings
    if si == 0 and sp > .45: P(cv, TAG_PRICE, 880, cy - 470, a=eo((sp - .45) / .15))
    if si == 3 and sp > .45: P(cv, rings((sp - .45) / .5), cx, cy, a=e((sp - .45) / .08))
    if si == 6:
        k = cl(sp); P(cv, loupe(k), 330, cy - 40, a=e(k / .08), sc=1.0 - .15 * e((k - .55) / .1))
        if k > .25: P(cv, TAG_MM, 760, cy + 260, a=e((k - .25) / .1))
        if k > .6:
            rk = racket(1.25, 1.0); rk.putalpha(rk.getchannel('A').point(lambda v: int(v * .55)))
            P(cv, rk, cx, cy + 110, a=e((k - .6) / .15))
    if si == 7:
        a, b = SS[7]; hit = a + (b - a) * .25; k = cl((t - a) / max(.01, hit - a))
        if k < 1: P(cv, BALL, W + 60 - (W + 60 - cx) * eo(k), cy - 260 + 200 * k, sc=1.4 - .4 * k)
        elif t - hit < .5:
            d = ImageDraw.Draw(cv); q = (t - hit) / .5
            for j in range(3): d.line([cx + 180 + 30 * j, cy - 120 - 30 * j, cx + 230 + 60 * j * (1 + q), cy - 140 - 40 * j], fill=INK, width=4)
    if si == 8:
        if sp < .55: P(cv, TAG_AO, cx, cy - 420, a=eo(sp / .12))
        else:
            q = eo((sp - .55) / .15); n = Image.new('RGBA', (600, 330), (0, 0, 0, 0)); dn = ImageDraw.Draw(n)
            dn.text((300, 120), '21', font=F21, fill=GRN, anchor='mm'); dn.text((300, 290), 'G R A N D   S L A M S', font=FGS, fill=INK, anchor='mm')
            P(cv, n, cx, cy - 470, a=q, sc=1.15 - .15 * q)
    if t > SS[-1][0] + .3: P(cv, LOGO_D, W / 2, 1660, a=eo((t - SS[-1][0] - .3) / .5))
    # kicker + caption
    P(cv, KICK[si], W / 2, 262)
    ci = None
    for i, ch in enumerate(CH):
        if t >= ch[0]['a'] - .05: ci = i
    if ci is not None:
        ch = CH[ci]; q = eo((t - ch[0]['a'] + .05) / .18)
        cim = CAPS[ci]; P(cv, cim, W / 2, 330 + cim.height / 2 + 8 * (1 - q), a=q)
    return cv.convert('RGB')


if __name__ == '__main__':
    if len(sys.argv) > 2:
        d = os.path.dirname(os.path.abspath(OUT))
        for s in sys.argv[2].split(','): frame(float(s)).save(f'{d}/rm_{s}.jpg', quality=85)
        print('TOTAL', round(TOTAL, 2), [(round(a, 1), round(b, 1)) for a, b in SS]); sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', OUT, round(TOTAL, 2))

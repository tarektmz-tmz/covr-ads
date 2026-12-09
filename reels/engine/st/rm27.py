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
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; IS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; MONO = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
INK = (38, 38, 40); GRN = (150, 117, 56); GOLD = (168, 137, 74); PAPER = (243, 239, 232)   # brand gold (cards #A8894A), deeper for text
OUT = sys.argv[1]

SENT = [  # (kicker, sentence with [green] words) -- reference beats, our wording; facts checked (RM / SJX / Senatus)
    ("RICHARD MILLE RM 27-04", "Rafael Nadal played tennis in a [million-dollar] watch."),
    ("RICHARD MILLE RM 27-04", "How did it not [break?]"),
    ("TOURBILLON  ·  LAUNCHED 2020", "It's a Richard Mille named [after him.]"),
    ("30 GRAMS WITH ITS STRAP", "But every shot [kicks back] into the wrist,"),
    ("30 GRAMS WITH ITS STRAP", "and a knock like that can break the [tiny parts] inside a watch."),
    ("30 GRAMS WITH ITS STRAP", "So how do you [protect] it?"),
    ("HELD BY FIVE TITANIUM HOOKS", "Richard Mille takes the [engine inside,] the movement,"),
    ("HELD BY FIVE TITANIUM HOOKS", "and hangs it on [strings.]"),
    ("0.27 MM BRAIDED STEEL CABLE", "One steel cable, about [0.27 mm] thick,"),
    ("38 PASSES THROUGH THE BEZEL", "weaves through the case [38 times,] strung like a [tennis racket.]"),
    ("RATED OVER 12,000 G BY THE BRAND", "When the ball hits, the strings [absorb the shock] and the movement just [rides it out.]"),
    ("ON HIS WRIST ALL TOURNAMENT", "He wore it through the whole [Australian Open] and won his [21st] Grand Slam in it."),
    ("RICHARD MILLE RM 27-04", "His [million-dollar] watch hangs on [strings.]"),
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
        if k['w'][-1] in '.,?' or len(cur) == 3 or (k is TOK[-1]):
            out.append(cur); cur = []
    return out


CH = chunks()


def cap_img(ch):
    f = fnt(IB, 86); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); sp = d0.textlength(' ', font=f)
    lines, line, wd = [], [], 0
    for k in ch:
        lw = d0.textlength(k['w'], font=f)
        if line and wd + sp + lw > 900: lines.append(line); line, wd = [], 0
        line.append((k, lw)); wd += (sp if len(line) > 1 else 0) + lw
    lines.append(line)
    im = Image.new('RGBA', (W, 104 * len(lines) + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for li, ln in enumerate(lines):
        tw = sum(w for _, w in ln) + sp * (len(ln) - 1); x = (W - tw) / 2
        for k, lw in ln: d.text((x, li * 104), k['w'], font=f, fill=GRN if k['g'] else INK); x += lw + sp
    return im


CAPS = [cap_img(c) for c in CH]


def kicker_img(s):
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); s2 = ' '.join(list(s)); sz = 30
    while d0.textlength(s2, font=fnt(IS, sz)) > 650: sz -= 1
    f = fnt(IS, sz); w = int(d0.textlength(s2, font=f)) + 10; im = Image.new('RGBA', (w, 44), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), s2, font=f, fill=GOLD); return im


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
def racket(scale=1.0, reveal=1.0, strings=True, scol=INK):
    w, h = int(330 * scale), int(760 * scale); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lw = max(3, int(6 * scale)); hx, hy, rx, ry = w / 2, 230 * scale, 150 * scale, 215 * scale
    d.ellipse([hx - rx, hy - ry, hx + rx, hy + ry], outline=INK, width=lw)
    d.ellipse([hx - rx + 14 * scale, hy - ry + 14 * scale, hx + rx - 14 * scale, hy + ry - 14 * scale], outline=INK, width=max(2, lw // 2))
    if strings:
        for i in range(-6, 7):
            x = hx + i * rx / 7.5; yy = ry * math.sqrt(max(0, 1 - ((x - hx) / (rx - 14 * scale)) ** 2)) - 14 * scale
            if yy > 0: d.line([x, hy - yy, x, hy + yy], fill=scol, width=max(1, lw // 3))
            y = hy + i * ry / 7.5; xx = rx * math.sqrt(max(0, 1 - ((y - hy) / (ry - 14 * scale)) ** 2)) - 14 * scale
            if xx > 0: d.line([hx - xx, y, hx + xx, y], fill=scol, width=max(1, lw // 3))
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
RACK = racket(1.0); TAG_PRICE = tag('OVER $1M\nAT LAUNCH'); TAG_MM = tag('0.27 MM'); TAG_AO = tag('AUSTRALIAN OPEN\n2022')
BALL = ball()
F21 = fnt('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 230); FGS = fnt(IS, 34)


def P(cv, im, cx, cy, a=1.0, sc=1.0):
    if sc != 1: im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * cl(a))))
    cv.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def sent_at(t):
    for i, (a, b) in enumerate(SS):
        nb = SS[i + 1][0] if i + 1 < len(SS) else TOTAL
        if t < nb: return i, (t - a) / max(.01, b - a)
    return len(SS) - 1, 1.0



# ---------- background visuals: faint court + net, slow drift
def bg_lines():
    im = Image.new('RGBA', (W, H + 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (60, 60, 60, 26); cx = W / 2
    top, bot = 380, H + 380
    for x0, x1 in ((-60, -700), (60, 700), (-40, -470), (40, 470)):
        d.line([cx + x0 * 4, top, cx + x1 * 1.4, bot], fill=c, width=3)
    for y in (top, top + 520, bot - 10): 
        f = (y - top) / (bot - top); hw = 240 + (980 - 240) * f; d.line([cx - hw, y, cx + hw, y], fill=c, width=3)
    for i in range(0, W + 1, 26): d.line([i, 1500, i, 1640], fill=(60, 60, 60, 14), width=1)   # net mesh band
    for j in range(1500, 1641, 26): d.line([0, j, W, j], fill=(60, 60, 60, 14), width=1)
    d.line([0, 1500, W, 1500], fill=c, width=5)
    return im
BGL = bg_lines()

# ---------- hit physics (movement floats on the cable)
HITS = []   # (sentence, fraction, amplitude)
for si_, fr, A in ((0, .45, 14), (3, .42, 30), (10, .22, 34)): HITS.append((si_, fr, A))
def hit_time(si_, fr): a, b = SS[si_]; return a + (b - a) * fr
def motion(t):
    jx = 3 * math.sin(t * 1.7); jy = 2.5 * math.sin(t * 1.3 + 1); ir = .6 * math.sin(t * 1.1); case = 0.0; bow = 0.0
    for si_, fr, A in HITS:
        th = hit_time(si_, fr); d = t - th
        if 0 <= d < 3:
            k = math.exp(-d * 3.2); jx += A * k * math.sin(d * 34); jy += .6 * A * k * math.cos(d * 27); ir += .12 * A * k * math.sin(d * 22)
            case += .08 * A * math.exp(-d * 6) * math.sin(d * 40); bow = max(bow, A * 1.1 * math.exp(-d * 4) * abs(math.cos(d * 18)))
    return jx, jy, ir, case, bow

# hooks (on the movement), cable mesh, weave path - all in WF coords
HOOKS = [(-150, -185), (150, -205), (-170, 175), (160, 190), (-5, -15)]
def draw_hooks(im, k):
    d = ImageDraw.Draw(im)
    for i, (dx, dy) in enumerate(HOOKS):
        q = eo(k * 5 - i)
        if q <= 0: continue
        x, y = WCX + dx, WCY + dy; r = 26 * q
        d.ellipse([x - r - 6, y - r - 6, x + r + 6, y + r + 6], outline=(250, 249, 245, 255), width=6)
        d.ellipse([x - r, y - r, x + r, y + r], outline=GRN + (255,), width=7)
        d.arc([x - 10 * q, y - 4 * q, x + 10 * q, y + 18 * q], 0, 180, fill=GRN + (255,), width=6)
        d.line([x + 10 * q, y + 7 * q, x + 10 * q, y - 12 * q], fill=GRN + (255,), width=6)

def mesh(k, bow, alpha=200):   # green diagonal strings across the window, bowing on impact
    im = Image.new('RGBA', WF.size, (0, 0, 0, 0)); d = ImageDraw.Draw(im); col = GRN + (alpha,)
    rx, ry = 255, 305
    for sgn in (1, -1):
        for i in range(-9, 10):
            q = cl(k * 22 - (i + 9) * .5 - (0 if sgn > 0 else 4))
            if q <= 0: continue
            pts = []
            for u in np.linspace(0, 1, 24):
                L = 900; px = (u - .5) * L; off = i * 58
                x = WCX + (px + off * sgn) * .7071; y = WCY + (px * sgn * -1 + off) * .7071 * (1 if sgn > 0 else 1)
                b = bow * math.sin(math.pi * u); x += b * .7071; y += b * .7071 * sgn
                pts.append((x, y))
            n = max(2, int(len(pts) * q)); d.line(pts[:n], fill=col, width=5)
    im.putalpha(ImageChops.multiply(im.getchannel('A'), WMASK)); return im

def bound_pt(a, rx=262, ry=312, p=3.2):
    c, s_ = math.cos(a), math.sin(a); r = (abs(c / rx) ** p + abs(s_ / ry) ** p) ** (-1 / p); return WCX + r * c, WCY + r * s_
WEAVE = []
for i in range(38):
    a0 = -math.pi / 2 + i * 2 * math.pi / 38 * 7 % (2 * math.pi); WEAVE.append(bound_pt(a0))
def weave(k):
    im = Image.new('RGBA', WF.size, (0, 0, 0, 0)); d = ImageDraw.Draw(im); n = k * 37
    for i in range(int(n)): d.line([WEAVE[i], WEAVE[i + 1]], fill=GRN + (230,), width=5)
    if n < 37:
        i = int(n); f = n - i; a, b = WEAVE[i], WEAVE[i + 1]; d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=GRN + (255,), width=6)
    for i in range(min(38, int(n) + 1)): x, y = WEAVE[i]; d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(250, 249, 245, 255), outline=GRN + (255,), width=3)
    return im, min(38, int(n) + 1)

DARK = Image.new('RGBA', WF.size, (22, 22, 24, 255))
def watch_layer(t, jx, jy, ir, lift=0.0, hooks=0.0, strings=None, wv=None):
    base = WF.copy()
    mov = INNER.copy()
    if hooks > 0: draw_hooks(mov, hooks)
    if lift > .01:   # exploded: cavity behind, movement lifted out and tilted
        cav = DARK.copy(); cav.putalpha(WMASK.point(lambda v: int(v * .92 * min(1, lift * 2)))); base.alpha_composite(cav)
        sc = 1 + .22 * lift; mv = mov.resize((round(mov.width * sc), round(mov.height * sc)), Image.LANCZOS)
        mv = mv.rotate(-9 * lift + ir, Image.BICUBIC, center=(WCX * sc, WCY * sc))
        ox, oy = WCX * sc - WCX - 60 * lift - jx, WCY * sc - WCY + 230 * lift - jy
        sh = Image.new('RGBA', mv.size, (0, 0, 0, 0)); sh.putalpha(mv.getchannel('A').point(lambda v: int(v * .45 * lift)))
        sh = sh.filter(ImageFilter.GaussianBlur(26)); base.alpha_composite(sh, (int(-ox + 30 * lift), int(-oy + 70 * lift)))
        base.alpha_composite(mv, (int(-ox), int(-oy)))
    else:
        mv = mov.rotate(ir, Image.BICUBIC, center=(WCX, WCY), translate=(jx, jy))
        mv.putalpha(ImageChops.multiply(mv.getchannel('A'), WMASK))
        if abs(jx) + abs(jy) > 1.5:   # shadow gap at the window edge so the float reads
            sh = Image.new('RGBA', WF.size, (0, 0, 0, 0)); sh.putalpha(WMASK.point(lambda v: int(v * .5))); base.alpha_composite(sh)
        base.alpha_composite(mv)
    if strings is not None: base.alpha_composite(strings)
    if wv is not None: base.alpha_composite(wv)
    return base


def sent_at(t):
    for i, (a, b) in enumerate(SS):
        nb = SS[i + 1][0] if i + 1 < len(SS) else TOTAL
        if t < nb: return i, (t - a) / max(.01, b - a)
    return len(SS) - 1, 1.0


def burst(cv, x, y, q):   # impact lines
    d = ImageDraw.Draw(cv)
    for a in range(0, 360, 45):
        ax, ay = math.cos(math.radians(a)), math.sin(math.radians(a)); r0 = 40 + 60 * q; r1 = r0 + 40 * (1 - q)
        d.line([x + r0 * ax, y + r0 * ay, x + r1 * ax, y + r1 * ay], fill=INK, width=5)


def frame(t):
    cv = BG.copy(); si, sp = sent_at(t)
    bga = 1 - e((t - SS[11][0] + .2) / .4) + e((t - SS[12][0]) / .5)
    if bga > 0: P(cv, BGL, W / 2, H / 2 + 200 - (t * 7) % 200 + 100, a=min(1, bga))
    cx, cy, h, rot, wa = 540, 1110, 940, 0.0, 1.0
    jx, jy, ir, case, bow = motion(t)
    lift = hooks = 0.0; strings = wv = None
    h *= 1 + .03 * t / TOTAL
    if t < SS[0][0] + .6: q = eo((t - .05) / .6); cy += 60 * (1 - q); wa = q
    rot += case
    if si in (0, 3): cx = 620
    if si == 1: rot += 8 * math.sin(math.pi * cl(sp * 1.2)) * math.sin(cl(sp) * 7)
    if si == 4: wa = 1 - .85 * e(sp / .12)
    if si == 5: wa = .15 + .85 * e(sp / .25)
    if si == 6:
        q = e(sp / .5); lift = q; hooks = cl((sp - .35) / .6); h *= 1 + .12 * q; cy += 80 * q
    if si == 7:
        q = 1 - e(sp / .45); lift = q; hooks = 1 - e((sp - .5) / .3); h *= 1 + .12 * q; cy += 80 * q
        strings = mesh(cl((sp - .3) / .7), 0)
    if si == 8: h *= 1.25; cy += 120; cx = 620; strings = mesh(1, 0, 120)
    if si == 9:
        h *= 1.25 - .25 * e(sp / .15); cy += 120 * (1 - e(sp / .15))
        wv, n38 = weave(cl((sp - .05) / .55))
        if sp > .62: q = e((sp - .62) / .2); cx = 540 - 170 * q; h *= 1 - .18 * q
    if si == 10: strings = mesh(1, bow); cy += 20
    if si == 11: h *= .74; cy += 150
    if si == 12: h *= .9; cy += 10
    # behind-watch drawings
    if si == 11: cv.alpha_composite(court((t - SS[11][0]) / 1.2, cx, cy))
    if si == 0:
        th = hit_time(0, .45); k = eo((t - .15) / .8)
        sw = 25 - 30 * eo(cl((t - th + .25) / .3))
        P(cv, RACK.rotate(sw, Image.BICUBIC, expand=True), 230 - 120 * (1 - k), 930, a=k, sc=.85)
        bk = (t - (th - .25)) / 1.0
        if 0 < bk < 1: P(cv, BALL, 300 + 700 * bk, 700 - 260 * math.sin(math.pi * bk) * .6 - 80 * bk, a=1 - e((bk - .8) / .2))
        elif bk <= 0: P(cv, BALL, 300, 700, a=k)
    if si == 3:
        th = hit_time(3, .42); a = SS[3][0]; k = cl((t - a) / max(.01, th - a))
        if t < th + .5:
            P(cv, RACK.rotate(45 - 45 * eo(k), Image.BICUBIC, expand=True), 230, 1000, a=min(1, k * 4) * (1 - e((t - th) / .5)), sc=.78)
            d = ImageDraw.Draw(cv); x0, y0, x1, y1 = 260, 760, cx - 220, cy - 120
            for j in range(0, int(k * 22)):
                u = j / 22; fx = x0 + (x1 - x0) * u; fy = y0 + (y1 - y0) * u - 150 * math.sin(math.pi * u); d.ellipse([fx - 4, fy - 4, fx + 4, fy + 4], fill=INK)
            if k < 1: u = k; P(cv, BALL, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 150 * math.sin(math.pi * u))
    wl = watch_layer(t, jx, jy, ir, lift, hooks, strings, wv)
    paste_watch(cv, wl, cx, cy, h, rot, wa)
    # over-watch drawings
    if si == 0 and sp > .55: P(cv, TAG_PRICE, 880, cy - 450, a=eo((sp - .55) / .15))
    if si == 3:
        th = hit_time(3, .42)
        if 0 < t - th < .35: burst(cv, cx - 200, cy - 110, (t - th) / .35)
    if si == 4:
        rk = (sp - .05) / .6; r = rings(rk); jit = 6 * math.exp(-max(0, sp - .1) * 3) * math.sin(t * 50)
        P(cv, r, cx + jit, cy, a=e(sp / .12), sc=1.25)
    if si == 8:
        k = cl(sp * 1.1); P(cv, loupe(k), 320, cy - 20, a=e(k / .08))
        if k > .3: P(cv, TAG_MM, 820, cy + 300, a=e((k - .3) / .1))
    if si == 9:
        if sp < .62:
            tg = tag(f'x {n38}', 40); P(cv, tg, 870, cy - 440, a=e(sp / .08))
        else:
            q = eo((sp - .62) / .2); rk = racket(1.05, 1.0, scol=GRN)
            P(cv, rk.rotate(-14, Image.BICUBIC, expand=True), 860 + 120 * (1 - q), cy + 40, a=q)
    if si == 10:
        th = hit_time(10, .22); a = SS[10][0]; k = cl((t - a) / max(.01, th - a))
        if k < 1: P(cv, BALL, W + 80 - (W + 80 - cx) * eo(k), cy - 330 + 300 * k, sc=1.6 - .6 * k)
        elif t - th < .8:
            q = (t - th) / .8; P(cv, BALL, cx + 560 * eo(q), cy - 30 - 220 * eo(q), sc=1.0 + .5 * q, a=1 - e((q - .7) / .3))
            d = ImageDraw.Draw(cv)
            for j in range(3): d.line([cx + 240 + 40 * j, cy - 60 - 40 * j, cx + 300 + 60 * j * (1 + q), cy - 80 - 50 * j], fill=INK, width=4)
        if 0 < t - th < .3: burst(cv, cx, cy - 30, (t - th) / .3)
    if si == 11:
        if sp < .55: P(cv, TAG_AO, cx, cy - 420, a=eo(sp / .12))
        else:
            q = eo((sp - .55) / .15); n = Image.new('RGBA', (600, 330), (0, 0, 0, 0)); dn = ImageDraw.Draw(n)
            dn.text((300, 120), '21', font=F21, fill=GRN, anchor='mm'); dn.text((300, 290), 'G R A N D   S L A M S', font=fnt(IS, 34), fill=INK, anchor='mm')
            P(cv, n, cx, cy - 470, a=q, sc=1.15 - .15 * q)
    if t > SS[-1][0] + .3: P(cv, LOGO_D, W / 2, 1660, a=eo((t - SS[-1][0] - .3) / .5))
    P(cv, LOGO_S, 925, 262)
    P(cv, KICK[si], 90 + 670 / 2 + 20, 262)
    ci = None
    for i, ch in enumerate(CH):
        if t >= ch[0]['a'] - .05: ci = i
    if ci is not None:
        ch = CH[ci]; q = eo((t - ch[0]['a'] + .05) / .18)
        cim = CAPS[ci]; P(cv, cim, W / 2, 335 + cim.height / 2 + 8 * (1 - q), a=q)
    return cv.convert('RGB')


LOGO_S = LOGO_D.resize((96, round(LOGO_D.height * 96 / LOGO_D.width)), Image.LANCZOS)

if __name__ == '__main__':
    if len(sys.argv) > 2:
        d = os.path.dirname(os.path.abspath(OUT))
        for s in sys.argv[2].split(','): frame(float(s)).save(f'{d}/rm_{s}.jpg', quality=85)
        print('TOTAL', round(TOTAL, 2), [(round(a, 1), round(b, 1)) for a, b in SS]); sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', OUT, round(TOTAL, 2))

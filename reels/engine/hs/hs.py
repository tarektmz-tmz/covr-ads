"""Rolex blue hairspring explainer (Explorer II 226570, calibre 3285). Our own visuals in the Deepsea style:
line-drawn balance wheel and hairspring, phone magnet, tarnish, blue oxide layer, thin-film light diagram,
then our store photo and price.  python3 hs.py out.mp4 [stills]   words from hs/words.txt (word start end)."""
import sys, os, json, re, math, subprocess, random
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from scipy import ndimage as ndi
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
S = SCR + 'hs/'
sys.path.insert(0, SCR + 'ref2')
import lib
from lib import osw, text_img, paste, Captions, background, bg_frame, glow, load_watch, price_pill, MINT, WHITE, D, ease_io
W, H, FPS = 1080, 1920, 30
OUT = sys.argv[1]; ONLY = sys.argv[2] if len(sys.argv) > 2 else None
words = []
for ln in open(S + 'words.txt'):
    w, s, e_ = ln.split(); words.append(dict(w=w, s=float(s), e=float(e_)))
def clean(x): return re.sub(r'[^a-z0-9\-]', '', x.lower())
def at(phrase, n=1):
    p = [clean(x) for x in phrase.split()]; k = 0
    for i in range(len(words) - len(p) + 1):
        if all(clean(words[i + j]['w']) == p[j] for j in range(len(p))):
            k += 1
            if k == n: return words[i]['s']
    raise KeyError(phrase)
T = dict(blue=at('Rolex blue?'), s2=at("That's the"), keeps=at('keeps'), s3=at('Put a'), magnet=at('a magnet,'), phone=at('your phone,'),
         stick=at('stick together.'), s4=at('The watch still'), fast=at('runs fast.'), s5=at('So Rolex made'), y2000=at('first used'),
         barely=at('magnets barely'), s6=at('But over'), film=at('a film'), tarn=at('a kind'), drift=at('could drift.'),
         s7=at('So Rolex gave'), purpose=at('on purpose,'), steady=at('to keep'), s8=at('That layer'), thin=at('so thin'),
         light=at('light bouncing'), back=at('comes back'), s9=at('Rolex Explorer'), avail=at('available'))
T_LAST = words[-1]['e']; T_CARD = T['s9'] - .15; TOTAL = T_LAST + 3.0
BCX, BCY = 504.0, 884.0          # dial centre in ex_c.png
exec(open(SCR + 'dayt/_helpers.py').read())

INK = (236, 238, 234); GOLD = (214, 186, 120); STEEL = (190, 196, 200); BLUE = (70, 120, 255); TARN = (150, 118, 82)
L = {}
def sketch(img):
    a = np.asarray(img).astype(np.float32); al = a[..., 3] / 255; g = (a[..., :3].mean(2) * al + 255 * (1 - al)) / 255
    g1 = ndi.gaussian_filter(g, 1.0); g2 = ndi.gaussian_filter(g, 1.6)
    ed = np.clip(-(g1 - .98 * g2) * 60, 0, 1)
    gx = ndi.sobel(ndi.gaussian_filter(g, 1.2), 1); gy = ndi.sobel(ndi.gaussian_filter(g, 1.2), 0)
    m = np.clip(np.maximum(ed, np.clip(np.hypot(gx, gy) * 2.2, 0, 1) * .85), 0, 1)
    sil = ndi.binary_erosion(al > .5, iterations=2) ^ (al > .5)
    m = np.maximum(m, sil.astype(np.float32)); m = np.where(m > .18, np.clip(m * 1.4, 0, 1), 0)
    out = np.zeros(a.shape, np.uint8); out[..., :3] = INK; out[..., 3] = (m * 255).astype(np.uint8)
    return Image.fromarray(out)

def init():
    src = Image.open(S + 'ex_c.png').convert('RGBA'); L['src'] = src; L['sk'] = sketch(src)

def reveal(img, frac):
    if frac >= 1: return img
    if frac <= 0: return None
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rectangle([0, 0, img.width, int(img.height * frac)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(25)); out = img.copy(); out.putalpha(ImageChops.multiply(img.getchannel('A'), m)); return out
def placed(cv, img, k, cx, cy, alpha=1.0):
    im = img.resize((max(1, round(img.width * k)), max(1, round(img.height * k))), Image.BILINEAR); paste(cv, im, cx, cy, alpha=alpha)
def watch_at(cv, key, k, dx, dy, alpha):
    src = L['src']; placed(cv, key, k, dx + (src.width / 2 - BCX) * k, dy + (src.height / 2 - BCY) * k, alpha=alpha)

def mix(c1, c2, k): return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))
def glowed(cv, ov, blur=6):
    cv.alpha_composite(ov.filter(ImageFilter.GaussianBlur(blur))); cv.alpha_composite(ov)

# ---------------- balance wheel + hairspring (line drawing)
TURNS = 9
def balance(cv, t, a, cx, cy, R, ang, col, stick=0.0, speck=0.0, sheen=0.0, blur=0.0):
    """ang = balance rotation (rad). col = spring colour. stick = coils bunch together on the right.
    speck = tarnish speckle. sheen = blue glow. blur = motion blur of the rim/arms."""
    if a <= 0: return
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    A = lambda c, k=1.0: c + (int(255 * a * k),)
    # spring: Archimedean spiral from r0 to r1, inner end turns with the balance, outer end fixed (stud)
    r0, r1 = R * .16, R * .62; n = 900; pts = []
    for i in range(n + 1):
        q = i / n; th = q * TURNS * 2 * math.pi
        r = r0 + (r1 - r0) * q
        phi = th + ang * (1 - q) - math.pi / 2
        bump = math.exp(-((math.atan2(math.sin(phi), math.cos(phi))) / .55) ** 2)
        r = r + stick * bump * ((r0 + r1) * .55 - r) * .78
        pts.append((cx + r * math.cos(phi), cy + r * math.sin(phi)))
    sw = max(3, int(R / 70))
    d.line(pts, fill=A(col), width=sw, joint='curve')
    # stud + regulator at the outer end
    sx, sy = pts[-1]; d.rectangle([sx - 9, sy - 14, sx + 9, sy + 14], fill=A(INK))
    # rim + arms (they spin with the balance)
    arm = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ad = ImageDraw.Draw(arm)
    reps = 5 if blur > 0 else 1
    for j in range(reps):
        aa = ang + (j - (reps - 1) / 2) * blur * .09; k = 1.0 if reps == 1 else .35
        for i in range(2):
            an = aa + i * math.pi / 2
            ad.line([(cx - R * .93 * math.cos(an), cy - R * .93 * math.sin(an)), (cx + R * .93 * math.cos(an), cy + R * .93 * math.sin(an))], fill=A(GOLD, .45 * k), width=int(R * .045))
        for i in range(4):   # adjustment nuts inside the rim
            an = aa + math.pi / 4 + i * math.pi / 2; nx, ny = cx + R * .84 * math.cos(an), cy + R * .84 * math.sin(an)
            ad.ellipse([nx - R * .07, ny - R * .07, nx + R * .07, ny + R * .07], fill=A(GOLD, .9 * k))
    ov.alpha_composite(arm.filter(ImageFilter.GaussianBlur(2 if blur else 0)))
    d = ImageDraw.Draw(ov)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=A(GOLD), width=int(R * .1))
    d.ellipse([cx - R * .07, cy - R * .07, cx + R * .07, cy + R * .07], fill=A(INK))
    if speck > 0:   # tarnish speckle on the coils
        rng = random.Random(3)
        for p in pts[::4]:
            if rng.random() < .55: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=TARN + (int(200 * a * speck),))
    if sheen > 0:
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g); gd.line(pts, fill=BLUE + (int(110 * a * sheen),), width=sw + 4)
        cv.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))
    glowed(cv, ov, 5)

def bal_angle(t, f=1.25, amp=2.1, t0=0): return amp * math.sin(2 * math.pi * f * (t - t0))

# ---------------- phone with a magnet ring
def phone(cv, a, x, y, sc=1.0, field=0.0, t=0):
    if a <= 0: return
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); c = INK + (int(255 * a),)
    w, h = 300 * sc, 610 * sc
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=int(56 * sc), outline=c, width=8)
    d.rounded_rectangle([x - w / 2 + 26 * sc, y - h / 2 + 26 * sc, x - w / 2 + 150 * sc, y - h / 2 + 150 * sc], radius=int(34 * sc), outline=c, width=6)
    for cx_, cy_ in ((60, 60), (60, 116), (116, 88)):
        px, py = x - w / 2 + cx_ * sc, y - h / 2 + cy_ * sc; d.ellipse([px - 18 * sc, py - 18 * sc, px + 18 * sc, py + 18 * sc], outline=c, width=5)
    mr = 96 * sc
    for i in range(18):
        an = i * 2 * math.pi / 18; px, py = x + mr * math.cos(an), y + 40 * sc + mr * math.sin(an)
        d.ellipse([px - 9 * sc, py - 9 * sc, px + 9 * sc, py + 9 * sc], fill=MINT + (int(255 * a),))
    glowed(cv, ov, 5)
    if field > 0:   # pulsing field arcs towards the left
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for i in range(4):
            p = ((t * .9 + i / 4) % 1); r = 140 * sc + p * 260
            d.arc([x - r, y + 40 * sc - r, x + r, y + 40 * sc + r], 140, 220, fill=MINT + (int(230 * a * field * (1 - p)),), width=6)
        glowed(cv, ov, 4)

# ---------------- small clock (timekeeping)
def clock(cv, a, x, y, r, mins, col=INK, label=None):
    if a <= 0: return
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); c = col + (int(255 * a),)
    d.ellipse([x - r, y - r, x + r, y + r], outline=INK + (int(255 * a),), width=6)
    for i in range(12):
        an = i * math.pi / 6; d.line([(x + (r - 18) * math.cos(an), y + (r - 18) * math.sin(an)), (x + (r - 6) * math.cos(an), y + (r - 6) * math.sin(an))], fill=INK + (int(255 * a),), width=4)
    am = math.radians(mins * 6 - 90); ah = math.radians(mins * .5 - 90)
    d.line([(x, y), (x + r * .55 * math.cos(ah), y + r * .55 * math.sin(ah))], fill=INK + (int(255 * a),), width=8)
    d.line([(x, y), (x + r * .82 * math.cos(am), y + r * .82 * math.sin(am))], fill=c, width=6)
    d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=c)
    glowed(cv, ov, 4)
    if label: paste(cv, text_img([(label, col)], osw(40, b'Bold')), x, y + r + 44, alpha=a)

# ---------------- thin-film diagram
def film(cv, t, a):
    if a <= 0: return
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    x0, x1, ytop, lay, ybot = 150, 930, 980, 34, 1250
    # metal block (hatched)
    ht = Image.new('RGBA', (x1 - x0, ybot - ytop - lay), (0, 0, 0, 0)); hd = ImageDraw.Draw(ht)
    for k in range(-40, 60): hd.line([(k * 26, ht.height), (k * 26 + ht.height, 0)], fill=INK + (int(90 * a),), width=3)
    ov.alpha_composite(ht, (x0, ytop + lay))
    d.rectangle([x0, ytop + lay, x1, ybot], outline=INK + (int(255 * a),), width=7)
    la = e((t - T['s8'] + .1) / .5)
    d.rectangle([x0, ytop, x1, ytop + lay], fill=(200, 225, 255, int(70 * a * la)), outline=MINT + (int(255 * a * la),), width=4)
    cv.alpha_composite(ov)
    paste(cv, text_img([('METAL', (205, 210, 208))], osw(36, b'Medium')), 540, 1160, alpha=a)
    paste(cv, text_img([('CLEAR OXIDE LAYER', MINT)], osw(34, b'Medium')), 800, ytop - 34, alpha=a * la)
    # rays: white in, two reflections (top of layer and metal) come back, blue
    ra = e((t - T['light'] + .2) / .4)
    if ra > 0:
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        sx, sy = 170, 690; hx = 470; q = e((t - T['light'] + .2) / .9)
        def seg(p0, p1, col, k):
            if k <= 0: return
            d.line([p0, (p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k)], fill=col + (int(255 * a),), width=10)
        seg((sx, sy), (hx, ytop), (255, 255, 255), cl(q * 2))
        seg((hx, ytop), (hx + 30, ytop + lay), (255, 255, 255), cl(q * 2 - 1) * 1)
        bq = e((t - T['back'] + .1) / .6)
        seg((hx, ytop), (770, 690), mix((255, 255, 255), BLUE, bq), cl(q * 2 - 1))
        seg((hx + 30, ytop + lay), (810, 710), mix((255, 255, 255), BLUE, bq), cl(q * 2 - 1.2))
        glowed(cv, ov, 8)
    # the balance up top, spring now blue
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for xa in (x0, x1): d.line([(540 + (xa - 540) * .16, 560), (xa, ytop)], fill=INK + (int(60 * a),), width=3)
    cv.alpha_composite(ov)
    balance(cv, t, a, 540, 470, 120, bal_angle(t), BLUE, sheen=.6)

HEAD = text_img([('THE ROLEX ', WHITE), ('EXPLORER II', MINT)], osw(56, b'SemiBold'))
KICKS = [(0, 'CALIBRE 3285'), (T['s2'], 'THE HAIRSPRING'), (T['s3'], 'THE PROBLEM'), (T['s5'], '2000  ·  THE FIX'),
         (T['s6'], 'OVER TIME'), (T['s7'], 'THE BLUE LAYER'), (T['s8'], 'WHY IT LOOKS BLUE')]
KICK_IMG = {k: text_img([(k, (205, 210, 208))], osw(36, b'Medium')) for _, k in KICKS}
BG = background('/home/user/covr-ads/reels/backgrounds/rolex/rolex_05_wave_wall.jpg', 1.1); GL = glow(1300, 1300, 90)
caps = Captions(words, size=86, y=1660)
LOGO = Image.open(D + 'awc_white.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox()); LOGO = LOGO.resize((380, round(LOGO.height * 380 / LOGO.width)), Image.LANCZOS)
WM = Image.open(SCR + 'sky/wm.png').convert('RGBA')
PHOTO = load_watch(S + 'ex_c.png', 760)
CARD = [text_img([('ROLEX ', WHITE), ('EXPLORER II', MINT)], osw(64, b'SemiBold')),
        text_img([('226570  ·  Oystersteel  ·  White dial  ·  42 mm', (205, 210, 208))], osw(40, b'Medium')),
        price_pill('45,000', '12,253'),
        text_img([('REACH OUT  ·  DM OR WHATSAPP', WHITE)], osw(42, b'SemiBold'))]
TOPC = text_img([('AVAILABLE NOW IN DUBAI', MINT)], osw(56, b'SemiBold'))
Y2000 = text_img([('2000', MINT)], osw(230, b'Bold'))
def endcard(cv, t):
    k = e((t - T_CARD) / .45)
    if k <= 0: return
    paste(cv, GL, W / 2, 760, alpha=k); paste(cv, PHOTO, W / 2, 760, alpha=k, scale=.94 + .06 * k)
    paste(cv, TOPC, W / 2, 300, alpha=e((t - T_CARD - .25) / .35))
    for im, y, dl in zip(CARD, (1225, 1300, 1400, 1510), (.15, .25, .6, 1.0)):
        paste(cv, im, W / 2, y, alpha=e((t - T_CARD - dl) / .4))
    paste(cv, LOGO, W / 2, 1680, alpha=e((t - T_LAST - .3) / .4))

PILL_Y = 1450
PILLS = [(T['blue'] - .1, T['s2'] - .1, 'WHY IS IT BLUE?', MINT),
         (T['s2'], T['keeps'] - .05, 'THE HAIRSPRING', MINT), (T['keeps'], T['s3'] - .1, 'IT KEEPS THE TIME', WHITE),
         (T['magnet'], T['phone'] - .05, 'A NORMAL HAIRSPRING', WHITE), (T['phone'], T['stick'] - .05, 'NEAR YOUR PHONE', MINT),
         (T['stick'], T['s4'] - .1, 'THE COILS STICK TOGETHER', MINT),
         (T['s4'], T['fast'] - .05, 'LOOKS FINE', WHITE), (T['fast'], T['s5'] - .1, 'BUT IT RUNS FAST', MINT),
         (T['s5'], T['y2000'] - .05, "ROLEX'S OWN ALLOY", MINT), (T['barely'], T['s6'] - .1, 'MAGNETS BARELY TOUCH IT', MINT),
         (T['film'], T['tarn'] - .05, 'A FILM OF OXIDE', WHITE), (T['tarn'], T['drift'] - .05, 'A KIND OF TARNISH', WHITE),
         (T['drift'], T['s7'] - .1, 'THE WATCH CAN DRIFT', MINT),
         (T['s7'], T['purpose'] - .05, 'ONE THIN LAYER', MINT), (T['purpose'], T['steady'] - .05, 'ON PURPOSE', WHITE),
         (T['steady'], T['s8'] - .1, 'TO KEEP IT STEADY', MINT)]

def frame(t):
    cv = bg_frame(BG, t, TOTAL).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 170)))
    wa = 1 - e((t - T_CARD) / .4)
    if wa > 0:
        # A: our watch draws itself, the dial, then the blue spring appears (0 .. s2)
        aa = win(t, -1, T['blue'] + .15, .3, .35)
        if aa > 0:
            z = e((t - T['blue'] + .35) / .7); k, dx, dy = lerp(.6, 1.5, z), 540, 900
            fr = e(t / 1.3); sk = reveal(L['sk'], fr)
            q = e((t - .9) / .8)
            if q > 0: watch_at(cv, L['src'], k, dx, dy, aa * q)
            if sk is not None: watch_at(cv, sk, k, dx, dy, aa * (1 - q))
            marker(cv, dx, dy, 300 * k, aa * win(t, T['blue'] - .3, 9, .25, .2))
        # B..D: balance wheel scenes (s2 .. s4)
        ab = win(t, T['blue'] + .05, T['s4'] - .1, .35, .3)
        if ab > 0:
            near = e((t - T['magnet']) / .7)
            cx = lerp(540, 400, near); R = lerp(300, 230, near)
            st = e((t - T['stick']) / .5)
            col = mix(BLUE, STEEL, e((t - T['s3']) / .4))
            amp = 2.1 * (1 - .6 * st)
            balance(cv, t, ab, cx, 880, R, bal_angle(t, 1.25 + .9 * st, amp), col, stick=st, sheen=1 - e((t - T['s3']) / .4))
            phone(cv, ab * near, lerp(1250, 830, near), 880, .85, field=e((t - T['phone']) / .4), t=t)
            ca = win(t, T['keeps'] - .1, T['s3'], .3, .3)
            clock(cv, ab * ca, 900, 470, 90, (t - T['keeps']) * 6)
        # E: our watch looks fine, but runs fast (s4 .. s5)
        ae = win(t, T['s4'] - .15, T['s5'] - .1, .35, .3)
        if ae > 0:
            k, dx, dy = .62, 500, 900
            paste(cv, GL, dx, dy, alpha=ae); watch_at(cv, L['src'], k, dx, dy, ae)
            sp = 6 + 140 * e((t - T['fast']) / .5)
            clock(cv, ae * e((t - T['fast'] + .1) / .3), 900, 470, 90, (t - T['s4']) * sp, MINT, '+ FAST')
        # F: 2000, Rolex's own alloy, magnet does nothing (s5 .. s6)
        ay = win(t, T['y2000'] - .1, T['barely'] - .05, .3, .25)
        if ay > 0: paste(cv, Y2000, W / 2, 880, alpha=ay, scale=.9 + .1 * e((t - T['y2000']) / .4))
        af = win(t, T['s5'] - .15, T['s6'] - .1, .35, .3) * (1 - ay * .9)
        if af > 0:
            near = e((t - T['barely']) / .6)
            balance(cv, t, af, lerp(540, 400, near), 880, lerp(300, 230, near), bal_angle(t), STEEL)
            phone(cv, af * near, lerp(1250, 830, near), 880, .85, field=near, t=t)
            ok = e((t - T['barely'] - .5) / .3)
            if ok > 0: clock(cv, af * ok, 900, 470, 90, (t - T['barely']) * 6, MINT, 'ON TIME')
        # G: tarnish over time, the watch drifts (s6 .. s7)
        ag = win(t, T['s6'] - .15, T['s7'] + .5, .35, .3)
        if ag > 0:
            tq = e((t - T['film']) / 1.6)
            col = mix(STEEL, TARN, tq); bl = e((t - T['s7']) / .9)
            balance(cv, t, ag, 540, 880, 300, bal_angle(t), mix(col, BLUE, bl), speck=tq * (1 - bl), sheen=bl)
            da = win(t, T['drift'] - .1, T['s7'] - .05, .3, .25)
            clock(cv, ag * da, 900, 470, 90, (t - T['drift']) * 6 + 7 * math.sin((t - T['drift']) * 3), MINT, 'DRIFTS')
        # H: the blue layer (s7 .. s8)
        ah = win(t, T['s7'] + .4, T['s8'] - .05, .2, .3)
        if ah > 0:
            balance(cv, t, ah, 540, 880, 300, bal_angle(t), BLUE, sheen=1)
            ok = e((t - T['steady']) / .3)
            if ok > 0: clock(cv, ah * ok, 900, 470, 90, (t - T['steady']) * 6, MINT, 'STEADY')
        # I: thin-film diagram (s8 .. card)
        film(cv, t, win(t, T['s8'] - .2, T_CARD + .1, .35, .3))
        for t0, t1, txt, col in PILLS:
            a = win(t, t0, t1, .25, .2)
            if a: paste(cv, pill(txt, col), W / 2, PILL_Y, alpha=a, scale=.92 + .08 * e((t - t0) / .25))
    ha = 1 - e((t - T_CARD + .2) / .3)
    paste(cv, HEAD, W / 2, 205, alpha=ha)
    cur = [k_ for s, k_ in KICKS if t >= s - .05][-1]; s0 = [s for s, k_ in KICKS if k_ == cur][0]
    paste(cv, KICK_IMG[cur], W / 2, 272, alpha=ha * e((t - s0 + .05) / .25))
    if t < T_CARD - .1: caps.draw(cv, t)
    endcard(cv, t)
    paste(cv, WM, W / 2, 1735 + WM.height / 2, alpha=1 - e((t - T_LAST - .2) / .4))
    return cv.convert('RGB')

CLICK_TIMES = []
exec(open(SCR + 'dayt/_main.py').read())

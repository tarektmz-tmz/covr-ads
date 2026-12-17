"""Hidden crown (laser-etched coronet) reel. Our own script, store photos, avatar look A in one corner.
usage: python3 build.py stills            -> preview stills at key times (fake timings)
       python3 build.py render OUT.mp4    -> full render (needs words.json from the voice)"""
import sys, os, re, json, math, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = os.path.dirname(os.path.abspath(__file__)) + '/'
I = D + 'img/'
W, H, FPS = 1080, 1920, 30
MINT = (126, 224, 184); WHITE = (255, 255, 255); SOFT = (214, 222, 218); GOLD = (226, 196, 128)
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
IXB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
ISB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
F = lambda p, n: ImageFont.truetype(p, n)

SCRIPT = ("Look closely at this Rolex: there's a crown hidden in the glass. "
          "Rolex began adding it in the early 2000s to stop counterfeiters. "
          "Look at it straight on and it's almost invisible: it's a pattern of tiny laser dots inside the crystal, right at six o'clock. "
          "So how do you spot it? Take a loupe, and shine a light from the side. "
          "By 2004 it was on nearly every new Rolex. "
          "The exception: the Milgauss with the green crystal never had one, and Rolex has never explained why. "
          "Fakes have it too, but theirs is usually thicker and much easier to see. "
          "So if the crown jumps out at you, look again. On a real one, it hides. "
          "Rolex Submariner No-Date, 51,500 dirhams. Available now in Dubai.")
# caption chunks (spoken order), highlighted word in mint
CHUNKS = ["Look closely", "at this *Rolex:*", "there's a *crown*", "hidden in the *glass.*",
          "Rolex began *adding* it", "in the *early 2000s*", "to stop *counterfeiters.*",
          "Look at it *straight on*", "and it's *almost invisible:*", "it's a pattern of", "tiny *laser dots*",
          "inside the *crystal,*", "right at *six o'clock.*", "So how do you *spot it?*", "Take a *loupe,*",
          "and shine a *light*", "from the *side.*", "By *2004*", "it was on nearly", "every *new Rolex.*",
          "The *exception:*", "the *Milgauss*", "with the *green crystal*", "never had one,", "and Rolex has",
          "never *explained why.*", "*Fakes* have it too,", "but theirs is", "usually *thicker*",
          "and much *easier to see.*", "So if the crown", "*jumps out* at you,", "look *again.*", "On a *real* one,",
          "it *hides.*",
          "Rolex *Submariner No-Date,*", "*51,500* dirhams.", "Available *now*", "in *Dubai.*"]

def words_list():
    p = D + 'words.json'
    if os.path.exists(p): return json.load(open(p))
    out, t = [], .35                      # preview pace ~2.7 words/s
    for w in SCRIPT.split():
        d = .2 + .045 * len(w); out.append({'w': w, 's': t, 'e': t + d}); t += d + (.28 if w[-1] in '.:?' else .06)
    return out
WORDS = words_list()
def clean(x): return re.sub(r'[^a-z0-9]', '', x.lower())
CH = []                                   # (start, end, chunk)
k = 0
for c in CHUNKS:
    n = len(c.replace('*', '').split()); s = WORDS[k]['s']; e = WORDS[k + n - 1]['e']; CH.append([s, e, c]); k += n
assert k == len(WORDS), (k, len(WORDS))
for i in range(len(CH) - 1): CH[i][1] = CH[i + 1][0]
END = WORDS[-1]['e']; TOTAL = END + 1.0; CH[-1][1] = TOTAL
def at(i): return CH[i][0]
# scene starts (chunk index)
SC = dict(intro=0, crown=2, early=4, straight=7, dots=9, six=12, spot=13, loupe=14, y2004=17, milg=20, fakes=26, again=30, end=33)
T = {k: at(v) for k, v in SC.items()}

def cl(x): return max(0., min(1., x))
def ease(x): x = cl(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def win(t, a, b, fi=.35, fo=.3): return ease((t - a) / fi) * (1 - ease((t - b) / fo))
def lerp(a, b, k): return a + (b - a) * k

L = {}
def load(path, h=None, w=None):
    im = Image.open(path).convert('RGBA'); im = im.crop(im.getbbox())
    if h: im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    return im
def rounded(im, r=36, border=None):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    out = im.convert('RGBA'); out.putalpha(m)
    if border:
        ImageDraw.Draw(out).rounded_rectangle([1, 1, im.width - 2, im.height - 2], r, outline=border, width=3)
    return out
def shadow(im, blur=28, off=18, a=150):
    s = Image.new('RGBA', (im.width + 120, im.height + 120), (0, 0, 0, 0))
    m = im.getchannel('A').point(lambda v: v * a // 255)
    s.paste(Image.new('RGBA', im.size, (0, 0, 0, 255)), (60, 60 + off), m)
    return s.filter(ImageFilter.GaussianBlur(blur))
def put(fr, im, cx, cy, alpha=1., scale=1., sh=False):
    if alpha <= 0: return
    if scale != 1: im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    if sh:
        s = shadow(im); fr.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# ---------- dotted coronet (laser-etched crown) ----------
def coronet_pts(w):
    """points of a five-prong crown made of dots, box w x 0.9w, origin top-left"""
    pts = []; h = .9 * w; base_y = h * .82
    for i in range(13): pts.append((w * .14 + i * w * .72 / 12, base_y))             # base band
    for i in range(11): pts.append((w * .18 + i * w * .64 / 10, base_y - h * .1))
    tips = [(.10, .30), (.30, .12), (.50, .04), (.70, .12), (.90, .30)]
    feet = [.24, .37, .50, .63, .76]
    for (tx, ty), fx in zip(tips, feet):
        for j in range(7):
            k = j / 6; pts.append((lerp(fx * w, tx * w, k), lerp(base_y - h * .14, ty * h + h * .06, k)))
        for a in range(8):                                                           # ball at tip
            pts.append((tx * w + math.cos(a * math.pi / 4) * w * .045, ty * h + math.sin(a * math.pi / 4) * w * .045))
    return pts, h
def coronet(w, dot=3., alpha=1., col=(240, 248, 255), solid=False, glowr=0):
    pts, h = coronet_pts(w)
    im = Image.new('RGBA', (int(w + 40), int(h + 40)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if solid:                                                                        # fake: bold, filled strokes
        tips = [(.10, .30), (.30, .12), (.50, .04), (.70, .12), (.90, .30)]; feet = [.24, .37, .50, .63, .76]
        by = h * .82
        d.rounded_rectangle([20 + w * .12, 20 + by - h * .14, 20 + w * .88, 20 + by + 6], 6, fill=col + (int(255 * alpha),))
        for (tx, ty), fx in zip(tips, feet):
            d.line([(20 + fx * w, 20 + by - h * .1), (20 + tx * w, 20 + ty * h + h * .06)], fill=col + (int(255 * alpha),), width=int(w * .07))
            r = w * .07; d.ellipse([20 + tx * w - r, 20 + ty * h - r, 20 + tx * w + r, 20 + ty * h + r], fill=col + (int(255 * alpha),))
        return im
    for x, y in pts:
        d.ellipse([20 + x - dot, 20 + y - dot, 20 + x + dot, 20 + y + dot], fill=col + (int(255 * alpha),))
    if glowr:
        g = im.filter(ImageFilter.GaussianBlur(glowr)); g.alpha_composite(im); im = g
    return im

# ---------- assets ----------
def init():
    bg = Image.open('/home/user/covr-ads/reels/backgrounds/rolex/rolex_05_wave_wall.jpg').convert('RGB').resize((W, H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(14))).enhance(.36)
    v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse([-300, -200, W + 300, H + 200], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220)); dark = Image.new('RGB', (W, H), (4, 10, 8))
    L['bg'] = Image.composite(bg, dark, v).convert('RGBA')
    sub = Image.open(I + 'sub_big.png').convert('RGBA')
    L['sub'] = load(I + 'sub_big.png', h=820)
    full = Image.new('RGBA', sub.size, (10, 12, 12, 255)); full.alpha_composite(sub)
    # 6 o'clock macro crop (dial + rehaut) and position of the coronet in it
    L['six_src'] = full.crop((900, 1860, 1500, 2300))         # 600 x 440
    L['six_xy'] = (300, 343)                                   # coronet centre inside six_src (on the crystal, just above the rehaut)
    L['dt'] = load(I + 'm126500ln-0001_big.png', h=700)
    L['gmt'] = load(I + 'm126710blro-0001_big.png', h=700)
    mg = Image.open(I + 'milgauss.jpg').convert('RGB')
    c = (691, 832); r = 318                                    # dial + green glass ring in the wrist photo (1280 wide)
    sq = mg.crop((c[0] - r, c[1] - r, c[0] + r, c[1] + r)).resize((620, 620), Image.LANCZOS)
    m = Image.new('L', sq.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 619, 619], fill=255)
    sq = sq.convert('RGBA'); sq.putalpha(m.filter(ImageFilter.GaussianBlur(1))); L['milg'] = sq
    av = Image.open(I + 'lookA_cut.png').convert('RGBA')
    av = av.resize((500, round(av.height * 500 / av.width)), Image.LANCZOS).crop((0, 0, 500, 470))
    g = np.ones((av.height, av.width), np.float32); n = 110; g[-n:] = np.linspace(1, 0, n)[:, None] ** 1.3
    av.putalpha(Image.fromarray((np.asarray(av.getchannel('A')) * g).astype(np.uint8))); L['av'] = av
    def ph(name, w, h, c):                                         # cover-crop a reference photo around point c
        im = Image.open(I + name).convert('RGB'); sc = max(w / im.width, h / im.height) * 1.0
        im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        x = min(max(0, c[0] * sc - w / 2), im.width - w); y = min(max(0, c[1] * sc - h / 2), im.height - h)
        im = im.crop((int(x), int(y), int(x) + w, int(y) + h)).filter(ImageFilter.UnsharpMask(2, 60, 2))
        return im.convert('RGBA')
    L['p1'] = ph('ref1_straight.png', 900, 610, (370, 215))
    L['p2'] = ph('ref2_six.png', 760, 760, (140, 141))
    L['p3'] = ph('ref3_dots.png', 900, 580, (300, 160))
    L['p4'] = ph('ref4_light.png', 900, 560, (300, 165))
    L['p5'] = ph('ref5_macro.png', 520, 520, (150, 120))
    L['p6'] = ph('ref6_real.png', 420, 580, (200, 260))
    L['logo'] = load('/home/user/covr-ads/reels/engine/ref2/awc_white.png', h=70)

def six_view(w, crown_a=0., zoom=1., fake=False, light=0., hr=None):
    """macro of the real 6 o'clock with the laser crown drawn on the crystal"""
    src = L['six_src']; cx, cy = L['six_xy']
    cw, ch = src.width / zoom, src.height / zoom
    if hr: ch = cw * hr
    box = (cx - cw / 2, cy - ch * .62, cx + cw / 2, cy + ch * .38)
    im = src.crop(tuple(int(v) for v in box)).resize((w, round(w * ch / cw)), Image.LANCZOS)
    s = w / cw; px, py = (cx - box[0]) * s, (cy - box[1]) * s
    if light > 0:                                                   # side light raking across the crystal
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.polygon([(0, py - 140 * s / 3), (px + 60 * s / 3, py - 10), (px + 60 * s / 3, py + 10), (0, py + 140 * s / 3)], fill=(255, 250, 235, int(70 * light)))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)))
    if crown_a > 0 or fake:
        cw_px = (40 if not fake else 64) * s
        cr = coronet(cw_px, dot=max(1., cw_px * .022), alpha=crown_a if not fake else 1., solid=fake,
                     col=(235, 240, 245) if not fake else (205, 210, 215), glowr=0 if fake else max(1, int(cw_px * .02)))
        im.alpha_composite(cr, (int(px - cr.width / 2), int(py - cr.height / 2)))
    return im

def panel(key, t0, t, z1=1.08, dur=4.):
    im = L[key]; z = lerp(1, z1, ease((t - t0) / dur))
    if z > 1:
        b = im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS)
        x, y = (b.width - im.width) // 2, (b.height - im.height) // 2; im = b.crop((x, y, x + im.width, y + im.height))
    return rounded(im.copy(), 40, border=(255, 255, 255, 60))

def glass_block(t0, t):
    """cross-section of the sapphire crystal with the dots floating inside"""
    w, h = 820, 430; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    top = [(80, 120), (640, 120), (760, 60), (200, 60)]; front = [(80, 120), (640, 120), (640, 330), (80, 330)]
    side = [(640, 120), (760, 60), (760, 270), (640, 330)]
    d.polygon(front, fill=(170, 220, 235, 55)); d.polygon(top, fill=(210, 240, 250, 80)); d.polygon(side, fill=(140, 200, 220, 45))
    for poly in (front, top, side): d.line(poly + [poly[0]], fill=(225, 245, 255, 200), width=3)
    k = eo((t - t0) / .8)
    cr = coronet(150, dot=2.2, alpha=k, glowr=3)
    im.alpha_composite(cr, (360 - cr.width // 2 + 40, 215 - cr.height // 2 - 10))
    lbl = F(ISB, 30); d.text((86, 350), 'SAPPHIRE CRYSTAL', font=lbl, fill=SOFT + (220,))
    return im

def loupe(view, cx, cy, r, mag_src):
    """metal loupe ring with a magnified disc"""
    disc = mag_src.resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new('L', disc.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255); disc.putalpha(m)
    view.alpha_composite(disc, (cx - r, cy - r))
    ring = Image.new('RGBA', (2 * r + 80, 2 * r + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(ring)
    for i, c in enumerate([(60, 62, 66), (205, 208, 212), (150, 152, 158), (235, 236, 238), (90, 92, 98)]):
        d.ellipse([i * 6, i * 6, 2 * r + 80 - i * 6, 2 * r + 80 - i * 6], outline=c + (255,), width=8)
    hl = Image.new('RGBA', ring.size, (0, 0, 0, 0)); ImageDraw.Draw(hl).arc([30, 30, 2 * r + 50, 2 * r + 50], 200, 250, fill=(255, 255, 255, 140), width=14)
    ring.alpha_composite(hl.filter(ImageFilter.GaussianBlur(4)))
    view.alpha_composite(ring, (cx - r - 40, cy - r - 40))

def caption(fr, t):
    for i, (s, e, c) in enumerate(CH):
        if s - .05 <= t < e:
            k = .5 + .5 * eo((t - s) / .15); parts = re.split(r'(\*[^*]+\*)', c); seg = []
            for p in parts:
                if not p: continue
                seg.append((p.strip('*'), MINT if p.startswith('*') else WHITE))
            f = F(IXB, 86); d0 = ImageDraw.Draw(fr)
            tw = sum(d0.textlength(x, font=f) for x, _ in seg)
            if tw > 880: f = F(IXB, int(86 * 880 / tw)); tw = sum(d0.textlength(x, font=f) for x, _ in seg)
            lay = Image.new('RGBA', (W, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x = (W - tw) / 2
            sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
            for txt, col in seg:
                ds.text((x + 2, 44), txt, font=f, fill=(0, 0, 0, 200)); d.text((x, 40), txt, font=f, fill=col); x += d.textlength(txt, font=f)
            sh = sh.filter(ImageFilter.GaussianBlur(7)); sh.alpha_composite(lay)
            put(fr, sh, W / 2, 400 + (1 - k) * 18, alpha=k)
            return

def label(fr, t):
    name = 'ROLEX SUBMARINER'
    if T['y2004'] <= t < T['milg']: name = 'ROLEX'
    elif T['milg'] <= t < T['fakes']: name = 'ROLEX MILGAUSS'
    f = F(ISB, 30); d = ImageDraw.Draw(fr); tw = d.textlength(name, font=f) + 8 * len(name)
    x = (W - tw) / 2
    for ch in name: d.text((x, 300), ch, font=f, fill=MINT); x += d.textlength(ch, font=f) + 8

def tag(fr, txt, cx, cy, a):
    if a <= 0: return
    f = F(IB, 34); d0 = ImageDraw.Draw(fr); tw = d0.textlength(txt, font=f)
    im = Image.new('RGBA', (int(tw + 76), 66), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, 65], 33, fill=(8, 20, 16, 210), outline=MINT + (255,), width=3)
    d.text((38, 12), txt, font=f, fill=WHITE); put(fr, im, cx, cy, alpha=a)

VC = 930   # visual centre y
def frame(t):
    fr = L['bg'].copy(); z = 1 + .04 * t / TOTAL
    if z != 1:
        b = fr.resize((round(W * z), round(H * z)), Image.BILINEAR); x, y = (b.width - W) // 2, (b.height - H) // 2; fr = b.crop((x, y, x + W, y + H))
    put(fr, L['logo'], W / 2, 250)
    label(fr, t)
    # --- scenes ---
    a = win(t, -1, T['straight'])
    if a > 0:                                                       # full Submariner, slow push towards 6 o'clock
        k = ease((t - T['crown']) / 2.2)
        sc = lerp(1, 1.12, k); put(fr, L['sub'], W / 2, VC - 20 * k, alpha=a, scale=sc, sh=True)
        if T['crown'] <= t:                                         # sparkle at 6 o'clock
            s = .5 + .5 * math.sin((t - T['crown']) * 5)
            g = coronet(26, dot=1.2, alpha=.9 * s * a, glowr=3); put(fr, g, W / 2, VC + 152 * sc - 20 * k)
        tag(fr, 'EARLY 2000s', W / 2 - 170, 1250, win(t, T['early'], T['straight']))
    a = win(t, T['straight'], T['dots'] + .3)
    if a > 0:                                                       # straight on: almost invisible (photo)
        put(fr, panel('p1', T['straight'], t), W / 2, VC, alpha=a, sh=True)
    a = win(t, T['dots'] + .3, T['six'])
    if a > 0:                                                       # laser dots (photo)
        put(fr, panel('p3', T['dots'], t, 1.15), W / 2, VC, alpha=a, sh=True); tag(fr, 'LASER DOTS', W / 2, VC + 350, a)
    a = win(t, T['six'], T['loupe'])
    if a > 0:                                                       # right at six o'clock (photo)
        v = panel('p2', T['six'], t, 1.12, 3.); put(fr, v, W / 2, VC, alpha=a, sh=True)
        tag(fr, '6 O\'CLOCK', W / 2, VC - v.height / 2 - 50, a)
    a = win(t, T['loupe'], T['y2004'])
    if a > 0:                                                       # loupe + side light (photos)
        li = eo((t - at(15)) / .8)
        base = L['p4'].copy()
        if li > 0:
            lay = Image.new('RGBA', base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.polygon([(0, 120), (330, 250), (330, 300), (0, 440)], fill=(255, 250, 235, int(60 * li)))
            base.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
        k = eo((t - T['loupe']) / .6); r = 200
        loupe(base, 300 + int((1 - k) * 500), 300, r, L['p5'])
        v = rounded(base, 40, border=(255, 255, 255, 60)); put(fr, v, W / 2, VC, alpha=a, sh=True)
        tag(fr, 'LOUPE + SIDE LIGHT', W / 2, VC - v.height / 2 - 50, win(t, at(15), T['y2004']))
    a = win(t, T['y2004'], T['milg'])
    if a > 0:                                                       # by 2004: Daytona + GMT
        k = eo((t - T['y2004']) / .7)
        put(fr, L['dt'], W / 2 - 215 - (1 - k) * 200, VC, alpha=a, scale=.92, sh=True)
        put(fr, L['gmt'], W / 2 + 215 + (1 - k) * 200, VC, alpha=a, scale=.92, sh=True)
        tag(fr, 'BY 2004', W / 2, 1250, a)
    a = win(t, T['milg'], T['fakes'])
    if a > 0:                                                       # Milgauss, green crystal
        pulse = .55 + .45 * math.sin((t - T['milg']) * 3)
        g = Image.new('RGBA', (820, 820), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([90, 90, 730, 730], outline=(80, 255, 140, int(150 * pulse)), width=40)
        put(fr, g.filter(ImageFilter.GaussianBlur(30)), W / 2, VC, alpha=a)
        put(fr, L['milg'], W / 2, VC, alpha=a, sh=True); tag(fr, 'GREEN CRYSTAL', W / 2 - 170, 1290, win(t, at(23), T['fakes']))
        f = F(ISB, 20); ImageDraw.Draw(fr).text((W / 2 - 150, 1232), 'Photo: Mweavil, CC BY-SA 3.0', font=f, fill=(190, 200, 196, int(170 * a)))
    a = win(t, T['fakes'], T['again'])
    if a > 0:                                                       # fake vs real
        fk = rounded(six_view(420, zoom=2.6, fake=True, hr=580 / 420), 32, border=(255, 120, 110, 160))
        rl = rounded(L['p6'].copy(), 32, border=MINT + (160,))
        k = eo((t - T['fakes']) / .6); k2 = eo((t - at(27)) / .6)
        put(fr, fk, W / 2 - 225, VC, alpha=a * k, sh=True); put(fr, rl, W / 2 + 225, VC, alpha=a * k2, sh=True)
        tag(fr, 'FAKE', W / 2 - 225, VC - 340, a * k); tag(fr, 'REAL', W / 2 + 225, VC - 340, a * k2)
    a = win(t, T['again'], TOTAL + 1)
    if a > 0:                                                       # back to our Submariner + price
        put(fr, L['sub'], W / 2, VC, alpha=a, sh=True)
        if t >= T['end']:
            s = .5 + .5 * math.sin((t - T['end']) * 4); put(fr, coronet(26, dot=1.2, alpha=.8 * s, glowr=3), W / 2, VC + 152)
        p = win(t, T['end'] + .4, TOTAL + 1)
        if p > 0:
            f1 = F(IXB, 44); f2 = F(ISB, 28)
            im = Image.new('RGBA', (560, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rounded_rectangle([0, 0, 559, 129], 28, fill=(8, 20, 16, 225), outline=GOLD + (255,), width=3)
            d.text((30, 18), 'AED 51,500', font=f1, fill=WHITE); d.text((30, 78), 'Submariner 124060 · Dubai', font=f2, fill=SOFT)
            put(fr, im, 370, 1440, alpha=p)
    caption(fr, t)
    put(fr, L['av'], 1010 - L['av'].width / 2, 1715 - L['av'].height / 2)   # avatar, bottom-right, one corner
    return fr.convert('RGB')

if __name__ == '__main__':
    init()
    if sys.argv[1] == 'stills':
        os.makedirs(D + 'stills', exist_ok=True)
        keys = [('01_intro', at(1) + .4), ('02_crown', at(3) + .3), ('03_early', at(5) + .5), ('04_straight', at(8) + .3),
                ('05_dots', at(11) + .4), ('06_six', at(12) + .7), ('07_loupe', at(16) + .5), ('08_2004', at(19) + .3),
                ('09_milgauss', at(23) + .4), ('10_fake_real', at(29) + .3), ('11_end', TOTAL - .5)]
        for n, t in keys: frame(t).save(D + f'stills/{n}.jpg', quality=90)
        print('TOTAL', round(TOTAL, 1))

"""3 new story styles, 7 s (Tarek 27 Dec: faster + new style). A = bright boutique (like his guide reels), B = dark close-up, C = dial colour + giant word.
Everything is on screen by ~3 s, then it holds. 1080x1920, no music, safe zone x 90-990, y 230-1700.
Usage: python3 styles.py A day6_1 OUT.mp4 [still seconds, comma list -> OUT_<t>.jpg]"""
import sys, os, json, math, glob, subprocess, urllib.request, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D = os.path.dirname(os.path.abspath(__file__)); ROOT = D + '/../..'; R = ROOT + '/reels/'
W, H, FPS, SEC = 1080, 1920, 30, 7
WHITE, INK, GREEN, YEL, RED, GOLD = (255,) * 3, (20, 22, 21), (0, 96, 57), (255, 214, 0), (208, 32, 32), (206, 170, 98)
_f = {}
def O(s, w='Bold'):
    if (s, w) not in _f: f = ImageFont.truetype(R + 'remakes/assets/oswald.ttf', s); f.set_variation_by_name(w); _f[s, w] = f
    return _f[s, w]
I = lambda s, w='Bold': _f.setdefault((s, w, 'i'), ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s))
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
cl = lambda x: max(0., min(1., x)); e = lambda x: 1 - (1 - cl(x)) ** 3
def back(x, c=1.6): x = cl(x); return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def txt(t, f, c, sp=0):
    w = sum(f.getlength(ch) + sp for ch in t) if sp else f.getlength(t); b = f.getbbox(t); im = Image.new('RGBA', (int(w) + 8, b[3] - b[1] + 8), tuple(c) + (0,)); d = ImageDraw.Draw(im)
    if sp:
        x = 4
        for ch in t: d.text((x, 4 - b[1]), ch, font=f, fill=c); x += f.getlength(ch) + sp
    else: d.text((4 - b[0], 4 - b[1]), t, font=f, fill=c)
    return im
def fit(t, w, s, c, F, wt='Bold'):
    while F(s, wt).getlength(t) > w: s -= 2
    return txt(t, F(s, wt), c)
def flag(c, h):
    im = Image.new('RGBA', (160, 140)); ImageDraw.Draw(im).text((0, 0), c, font=EMO, embedded_color=True); im = im.crop(im.getbbox()); return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
def card(w, h, fill, r=28, sh=110):
    p = 36; m = Image.new('L', (w + 2 * p, h + 2 * p)); ImageDraw.Draw(m).rounded_rectangle((p, p + 8, p + w, p + h + 8), r, fill=sh); im = Image.new('RGBA', m.size); im.putalpha(m.filter(ImageFilter.GaussianBlur(13)))
    o = Image.new('RGBA', m.size); ImageDraw.Draw(o).rounded_rectangle((p, p, p + w, p + h), r, fill=fill); im.alpha_composite(o); return im
def put(c, im, y, x=None): c.alpha_composite(im, (round((c.width if x is None else 2 * x) - im.width) // 2, round(y - im.height / 2)))
def row(*ims, gap=16):
    im = Image.new('RGBA', (sum(i.width for i in ims) + gap * (len(ims) - 1), max(i.height for i in ims))); x = 0
    for i in ims: im.alpha_composite(i, (x, (im.height - i.height) // 2)); x += i.width + gap
    return im
def at(fr, im, x, y, s=1., a=1., rot=0.):
    """smooth sub-pixel placement (no jitter)"""
    if a <= .01 or s <= .01: return
    c, q = math.cos(math.radians(rot)) / s, math.sin(math.radians(rot)) / s; hw, hh = im.width / 2, im.height / 2
    rx = (abs(hw * math.cos(math.radians(rot))) + abs(hh * math.sin(math.radians(rot)))) * s + 2; ry = (abs(hw * math.sin(math.radians(rot))) + abs(hh * math.cos(math.radians(rot)))) * s + 2
    x0, y0, x1, y1 = max(0, int(x - rx)), max(0, int(y - ry)), min(W, int(x + rx) + 1), min(H, int(y + ry) + 1)
    if x1 <= x0 or y1 <= y0: return
    dx, dy = x0 - x, y0 - y; o = im.transform((x1 - x0, y1 - y0), Image.AFFINE, (c, q, hw + c * dx + q * dy, -q, c, hh - q * dx + c * dy), Image.BICUBIC)
    if a < .99: o.putalpha(o.getchannel('A').point(lambda v: int(v * a)))
    fr.alpha_composite(o, (x0, y0))
class Story:
    def __init__(s, sid):
        c = s.c = next(x for x in json.load(open(ROOT + '/stories/cards/stories.json')) + json.load(open(ROOT + '/stories/video/sold_extra.json')) if f"day{x['day']}_{x['n']}" == sid)
        s.aed = c['aed']; s.usd = round(c['aed'] / 3.6725); s.rolex = c['brand'] == 'Rolex'
        src = f"{D}/img/{c['product_id']}.png"; os.makedirs(D + '/img', exist_ok=True)
        if not os.path.exists(src): raw = src[:-4] + '.avif'; urllib.request.urlretrieve(c['img'], raw); im = Image.open(raw).convert('RGBA'); im.crop(im.getchannel('A').getbbox()).save(src); os.remove(raw)
        im = Image.open(src).convert('RGBA'); s.w = im.crop(im.getchannel('A').getbbox())
        n = c['name'].replace('Rolex ', '').replace('Patek Philippe ', '').replace('AP ', ''); s.nick = n.split('"')[1] if '"' in n else ''; s.model = n.split('"')[0].strip()
        s.facts = ['BRAND NEW', 'BOX & PAPERS'] + (['5-YEAR WARRANTY'] if s.rolex else ['UNWORN'])
        s.key = 'rolex' if s.rolex else 'patek' if 'Patek' in c['brand'] else 'ap'
    def cut(s, h, op=.5, p=80):
        im = s.w.resize((round(s.w.width * h / s.w.height), h), Image.LANCZOS); a = Image.new('L', (im.width + 2 * p, h + 2 * p)); a.paste(im.getchannel('A').point(lambda v: int(v * op)), (p + 8, p + 24)); o = Image.new('RGBA', a.size); o.putalpha(a.filter(ImageFilter.GaussianBlur(20))); o.alpha_composite(im, (p, p)); return o
def awc(h, col='white'): im = Image.open(R + 'howtobuy_template/assets/awc_black.png').convert('RGBA'); im = im.crop(im.getbbox()); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS); x = Image.new('RGBA', im.size, (WHITE if col == 'white' else INK) + (255,)); x.putalpha(im.getchannel('A')); return x

class A(Story):   # bright boutique, green plate, white price cards
    def __init__(s, sid):
        super().__init__(sid); b = sorted(glob.glob(R + f'backgrounds/{s.key}/*.jpg')); b = b[(s.c['day'] + s.c['n']) % len(b)] if s.key != 'rolex' else R + 'backgrounds/rolex/rolex_01_wave_counter.jpg'
        im = Image.open(b).convert('RGB'); k = max(W * 1.12 / im.width, H * 1.12 / im.height); s.bg = ImageEnhance.Brightness(im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))).enhance(1.05).convert('RGBA')
        s.wt = s.cut(820); c = s.plate = card(900, 190, GREEN + (255,)); put(c, fit(s.c['name'].upper(), 830, 92, WHITE, O), 36 + 72); put(c, fit(s.c['ref'], 830, 36, (214, 236, 224), I, 'Medium'), 36 + 148)
        def pr(fl, t): c = card(435, 140, WHITE + (255,), 26); put(c, row(flag(fl, 54), fit(t, 310, 76, INK, O)), 36 + 72); return c
        s.p = [pr('🇦🇪', f'AED {s.aed:,}'), pr('🇺🇸', f'${s.usd:,}')]
        f = O(42, 'SemiBold'); s.ch = []
        for t in s.facts: i = txt(t, f, WHITE); c = card(290, 78, INK + (255,), 39, 70); put(c, i if i.width < 270 else fit(t, 262, 42, WHITE, O, 'SemiBold'), 36 + 39); s.ch.append(c)
        c = s.av = card(620, 116, YEL + (255,), 26); put(c, txt('AVAILABLE NOW', O(82), INK), 36 + 58); s.cta = txt('DM TO ORDER  ·  WHATSAPP IN BIO', O(44, 'SemiBold'), WHITE); c = card(s.cta.width + 60, 74, GREEN + (255,), 37, 70); put(c, s.cta, 36 + 37); s.cta = c; s.lg = awc(70)
    def frame(s, t):
        z = 1.05 + .05 * t / SEC; fr = Image.new('RGBA', (W, H)); at(fr, s.bg, W / 2, H / 2, z / 1.12 * 1.06)
        at(fr, s.wt, W / 2, 890 + 5 * math.sin(t * 1.6) + 900 * (1 - e(t / .55)), .92 + .08 * e(t / .55)); at(fr, s.lg, W / 2, 262)
        at(fr, s.plate, W / 2 - 1000 * (1 - e((t - .35) / .35)), 405)
        for i, c in enumerate(s.p): q = (t - 1.0 - .35 * i) / .3; at(fr, c, (300, 780)[i], 1322, .6 + .4 * back(q), e(q * 1.6))
        for i, c in enumerate(s.ch): q = (t - 1.9 - .18 * i) / .28; at(fr, c, 232 + i * 308, 1452, .6 + .4 * back(q), e(q * 1.6))
        q = (t - 2.6) / .3; at(fr, s.av, W / 2, 1562, (.5 + .5 * back(q)) * (1 + .018 * math.sin(max(0, t - 3) * 5)), e(q * 1.6)); at(fr, s.cta, W / 2, 1668, 1, e((t - 2.9) / .3)); return fr

class B(Story):   # dark luxury: starts on the dial, pulls back, magazine text
    def __init__(s, sid):
        super().__init__(sid); y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((x - 700) / 760) ** 2 + ((y - 860) / 900) ** 2); k = np.clip(1 - r, 0, 1)[..., None] ** 1.3
        s.bg = Image.fromarray((np.array([11, 13, 13]) + k * np.array([70, 74, 70])).clip(0, 255).astype(np.uint8)).convert('RGBA'); s.big = s.cut(1500, .7)
        s.dot = txt('AVAILABLE NOW', I(30, 'SemiBold'), GOLD, 6); s.n1 = fit(s.model, 860, 118, WHITE, I, 'SemiBold'); s.n2 = fit(s.nick, 860, 118, GOLD, I, 'Light') if s.nick else None; s.ref = [fit(x, 400, 34, (205, 207, 205), I, 'Regular') for x in s.c['ref'].split(' · ')]
        s.a = row(flag('🇦🇪', 66), txt(f'{s.aed:,}', I(118), WHITE), gap=24); s.lab = txt('AED', I(40, 'Medium'), GOLD); s.a = row(s.a, s.lab, gap=22); s.u = row(flag('🇺🇸', 40), txt(f'${s.usd:,}', I(58, 'Medium'), (222, 224, 222)))
        s.f = fit('Brand new  ·  Box & papers  ·  5-year warranty' if s.rolex else 'Brand new, unworn  ·  Box & papers', 900, 38, WHITE, I, 'Medium'); c = s.cta = card(900, 96, GOLD + (255,), 48, 0); put(c, txt('DM to order  ·  WhatsApp in bio', I(38), INK), 36 + 48); s.lg = awc(74)
        g = Image.new('L', (1, H)); [g.putpixel((0, i), int(250 * cl((i - 1060) / 260) + 200 * cl((560 - i) / 260) * 1)) for i in range(H)]; s.sh = Image.new('RGBA', (W, H), (11, 13, 13, 255)); s.sh.putalpha(g.resize((W, H)))
    def left(s, fr, im, y, q, x=90):
        k = e(q)
        if q > 0: im2 = im.copy() if k < .99 else im; (im2.putalpha(im2.getchannel('A').point(lambda v: int(v * k))) if k < .99 else 0); fr.alpha_composite(im2, (int(x - 4), int(y + 30 * (1 - k))))
    def frame(s, t):
        fr = s.bg.copy(); q = e((t - .45) / .75); z = 1.75 * (1 - q) + .575 * q + .012 * t; at(fr, s.big, 540 + 215 * q, 960 + 40 * q, z, 1, 12 * q); u = e((t - .7) / .5)
        if u > 0: x = s.sh.copy(); x.putalpha(x.getchannel('A').point(lambda v: int(v * u))) if u < .99 else 0; fr.alpha_composite(x)
        s.left(fr, s.lg, 236, (t - .9) / .3, 990 - s.lg.width); s.left(fr, s.dot, 256, (t - .9) / .3); s.left(fr, s.n1, 330, (t - 1.05) / .3); y = 330 + s.n1.height + 18
        if s.n2: s.left(fr, s.n2, y, (t - 1.15) / .3); y += s.n2.height + 18
        [s.left(fr, x, y + 14 + 50 * j, (t - 1.25 - .07 * j) / .3) for j, x in enumerate(s.ref)]; s.left(fr, s.a, 1268, (t - 1.6) / .3); s.left(fr, s.u, 1408, (t - 1.85) / .3); s.left(fr, s.f, 1508, (t - 2.15) / .3); at(fr, s.cta, W / 2, 1640, 1, e((t - 2.5) / .3)); return fr

class C(Story):   # dial colour + giant word behind the watch + white price sheet
    def __init__(s, sid):
        super().__init__(sid); n = s.w.width; a = np.asarray(s.w.convert('RGBA')).astype(float); hy, hx = s.w.height // 2, int(n * .47); r = int(n * .24); z = a[hy - r:hy + r, hx - r:hx + r, :3].reshape(-1, 3); sat = z.max(1) - z.min(1); z = z[sat > np.percentile(sat, 60)]; m = np.median(z, 0)
        if m.max() - m.min() < 40: m = np.array([24., 78., 58.]) if s.rolex else np.array([32., 52., 92.])
        m = m / m.max(); s.col = tuple(int(v) for v in (m ** 1.25 * 178).clip(8, 255)); y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((x - 540) / 900) ** 2 + ((y - 800) / 1300) ** 2)[..., None]; s.bg = Image.fromarray((np.array(s.col) * (1.35 - .75 * r)).clip(0, 255).astype(np.uint8)).convert('RGBA')
        w = (s.nick or s.model.split()[0]).upper(); i = txt(w, O(400), WHITE); s.word = i.resize((1000, 520), Image.LANCZOS); s.wt = s.cut(850, .55); s.top = fit(s.c['name'], 860, 66, WHITE, I); s.ref = fit(s.c['ref'], 860, 32, (235, 238, 240), I, 'Medium')
        c = s.sheet = card(960, 400, WHITE + (255,), 44); put(c, row(flag('🇦🇪', 64), txt(f'AED {s.aed:,}', O(120), INK), gap=22), 36 + 92); put(c, row(flag('🇺🇸', 44), txt(f'${s.usd:,}', O(66, 'Medium'), (90, 94, 92))), 36 + 196)
        ImageDraw.Draw(c).line((36 + 60, 36 + 252, 36 + 900, 36 + 252), fill=(222, 224, 222), width=3); put(c, fit('  ·  '.join(s.facts), 850, 42, s.col, O, 'SemiBold'), 36 + 290); put(c, txt('DM to order  ·  WhatsApp in bio', I(32), INK), 36 + 354)
        p = Image.new('RGBA', (300, 300)); d = ImageDraw.Draw(p); pts = [(150 + (146 if k % 2 else 130) * math.cos(k * math.pi / 18), 150 + (146 if k % 2 else 130) * math.sin(k * math.pi / 18)) for k in range(36)]; d.polygon(pts, fill=YEL + (255,)); put(p, txt('AVAILABLE', O(52), INK), 122); put(p, txt('NOW', O(76), INK), 188); s.badge = p; s.lg = awc(66)
    def frame(s, t):
        fr = s.bg.copy(); q = (t) / .45; at(fr, s.word, W / 2, 800, 1.25 - .25 * e(q), .95 * e(q * 1.5)); at(fr, s.lg, W / 2, 262)
        q = (t - .3) / .6; at(fr, s.wt, W / 2, 875 - 1300 * (1 - e(q)) + 5 * math.sin(t * 1.7), 1, 1, -28 * (1 - back(q, 2.2)) + 1.2 * math.sin(t * 1.3)); at(fr, s.top, W / 2, 350, 1, e((t - .9) / .3)); at(fr, s.ref, W / 2, 412, 1, e((t - 1.0) / .3))
        q = (t - 1.25) / .45; at(fr, s.sheet, W / 2, 1480 + 700 * (1 - back(q, 1.1)) if q > 0 else 2600); q = (t - 2.0) / .35; at(fr, s.badge, 868, 1165, back(q, 2.4) if q > 0 else 0, 1, 10 + 4 * math.sin(t * 3)); return fr
if __name__ == '__main__':
    st = {'A': A, 'B': B, 'C': C}[sys.argv[1]](sys.argv[2]); out = sys.argv[3]
    if len(sys.argv) > 4: [st.frame(float(x)).convert('RGB').save(f'{out[:-4]}_{x}.jpg', quality=92) for x in sys.argv[4].split(',')]; sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(FPS * SEC): ff.stdin.write(st.frame(i / FPS).convert('RGB').tobytes())
    ff.stdin.close(); ff.wait(); print(out)

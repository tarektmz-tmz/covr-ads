"""Patek Philippe in Japan, part 1 (1850-1967) – our own version of the reference reel's script.
Own visuals only: our Patek boutique backgrounds, our store watch photos, drawn graphics and type.
No Patek archive photos. PREVIEW = silent, timed from word counts; the final is re-timed to his HeyGen voice.
Right-bottom corner (x>620, y>1180) stays clear of key graphics for his avatar cut-out later.
Usage: python3 build.py [out.mp4] [stills t1,t2,...]"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
D = os.path.dirname(os.path.abspath(__file__)); ROOT = D + '/../..'
W, H, FPS = 1080, 1920, 30
INT = '/usr/share/fonts/opentype/inter/Inter-'
def F(w, s): return ImageFont.truetype(f'{INT}{w}.otf', s)
def SER(s, b=False): return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-' + ('Bold' if b else 'Regular') + '.ttf', s)
OSW = lambda s: ImageFont.truetype(ROOT + '/reels/remakes/assets/oswald.ttf', s)
GOLD, CREAM, WHITE = (201, 169, 110), (236, 226, 204), (255, 255, 255)
BG = {k: Image.open(f'{ROOT}/reels/backgrounds/patek/patek_0{i}_{k}.jpg').convert('RGB') for i, k in [(1, 'salon'), (2, 'entrance'), (3, 'storefront')]}
LOGO = Image.open(ROOT + '/reels/remakes/assets/awc_white.png').convert('RGBA'); LOGO = LOGO.resize((round(LOGO.width * 54 / LOGO.height), 54), Image.LANCZOS)
def watch(pid, h):
    im = Image.open(f'{ROOT}/stories/video/img/{pid}.png').convert('RGBA'); im.thumbnail((h, h), Image.LANCZOS); return im
NAUT = watch(7259887861831, 760)

# ---- script: (scene, spoken text). Same script as the reference, his voice; ending per our rules.
LINES = [
    ('title', "A short history of Patek Philippe in Japan. Part one."),
    ('closed', "Until the mid 1850s, Japan was a land of samurai and ancient traditions, and largely closed to the Western world."),
    ('route', "After Japan opened its borders, a Japanese delegation purchased three pocket watches from Patek Philippe in Geneva."),
    ('register', "This is considered to be the first known contact between Patek Philippe and Japan, and it is marked in the Patek Philippe watch register, from 1867."),
    ('iwakura', "In 1873, the Iwakura delegation, led by Tomomi Iwakura, the Japanese Ambassador Extraordinary and Plenipotentiary,"),
    ('patek', "visited the Patek Philippe salon in Geneva, with the manufacture's founder, Antoine Norbert de Patek himself, acting as their guide."),
    ('meiji', "As Japan entered the twentieth century, indications are that Patek Philippe watches were worn by figures whose influence extended far beyond Japan's borders. Notably, the Meiji Emperor."),
    ('y1957', "In 1957, almost a century after Patek Philippe watches were first appreciated in Japan, official distribution into the country began."),
    ('henri', "Henri Stern, owner and president of the manufacture, first travelled to Japan with his wife Elin, to cultivate the market and build relationships with Japanese clients."),
    ('tokyo', "It was the same year Patek Philippe took part in an international trade fair, the first time the manufacture showed its watches in Tokyo."),
    ('philippe', "A few years after his first visit, Henri returned with his son, Philippe Stern. Philippe's first ever visit to Japan."),
    ('watch', "Patek Philippe Nautilus 5712, 800,700 dirhams. Available now in Dubai."),
    ('guide', "I put every watch that makes money, and every one that loses it, in my Rolex Buying Guide. Link in bio."),
]
WPS = 2.75  # words per second for the silent preview
T = []; t = 0
for sc, txt in LINES:
    d = len(txt.split()) / WPS + .35; T.append((sc, txt, t, t + d)); t += d
DUR = t + 1.0
AV = os.environ.get('AV')  # final: his HeyGen voice + faded cut-out bottom right
if AV:
    import json as _j
    S = _j.load(open(D + '/starts.json')) + [89.56 + .4]
    T = [(sc, txt, S[i], S[i + 1]) for i, (sc, txt) in enumerate(LINES)]; DUR = S[-1]
    CUT = os.environ.get('CUT', '/tmp/claude-0/s/761297756048/scratchpad/cut')
    AVW = 540; AVX, AVY = 520, H - round(620 * AVW / 640)

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def kb(name, k, dark=.28):  # ken burns background, darkened
    im = BG[name]; s = 1.06 + .06 * k; w, h = int(W * s), int(H * s)
    im = im.resize((w, h), Image.BICUBIC).crop(((w - W) // 2, int((h - H) * (.35 + .3 * k)), (w - W) // 2 + W, int((h - H) * (.35 + .3 * k)) + H))
    im = im.filter(ImageFilter.GaussianBlur(3)); im = Image.blend(im, Image.new('RGB', im.size, (8, 6, 4)), 1 - dark)
    g = np.linspace(0, 1, H)[:, None, None]; a = np.asarray(im).astype(np.float32) * (1 - .55 * np.clip((g - .55) / .45, 0, 1))
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')
def ctext(d, y, txt, f, fill, a=255, sp=0):
    if sp:
        w = sum(f.getlength(c) for c in txt) + sp * (len(txt) - 1); x = (W - w) / 2
        for c in txt: d.text((x, y), c, font=f, fill=fill + (a,)); x += f.getlength(c) + sp
    else: d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=fill + (a,))
def rule(d, y, w, a): d.line(((W - w) / 2, y, (W + w) / 2, y), fill=GOLD + (a,), width=2)
def namecard(fr, k, label, name, role, y0=560):  # gold label, serif name, role
    d = ImageDraw.Draw(fr); e = ease(k / .6); a = int(255 * e); y = y0 + 30 * (1 - e)
    ctext(d, y, label, F('SemiBold', 26), GOLD, a, 6); rule(d, y + 56, 120 * e, a)
    f = SER(78, True)
    lines = name.split('\n')
    for i, ln in enumerate(lines): ctext(d, y + 84 + i * 88, ln, f, WHITE, a)
    yy = y + 104 + len(lines) * 88
    for i, ln in enumerate(role.split('\n')): ctext(d, yy + i * 46, ln, SER(38), CREAM, int(a * ease((k - .4) / .6)))
def sun(fr, cx, cy, r, a):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=int(200 * a))
    fr.paste((178, 34, 44, 255), mask=m.filter(ImageFilter.GaussianBlur(2)))
def pocket(d, cx, cy, r, a, p=1.0):  # drawn pocket watch icon
    c = GOLD + (a,); d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=5)
    d.ellipse((cx - r * .82, cy - r * .82, cx + r * .82, cy + r * .82), outline=c, width=2)
    d.rectangle((cx - 9, cy - r - 22, cx + 9, cy - r), outline=c, width=4); d.arc((cx - 26, cy - r - 62, cx + 26, cy - r - 18), 200, 340, fill=c, width=5)
    for i in range(12):
        an = i * np.pi / 6; d.line((cx + np.sin(an) * r * .7, cy - np.cos(an) * r * .7, cx + np.sin(an) * r * .78, cy - np.cos(an) * r * .78), fill=c, width=3)
    an = p * 2 * np.pi; d.line((cx, cy, cx + np.sin(an) * r * .6, cy - np.cos(an) * r * .6), fill=c, width=4)
    d.line((cx, cy, cx + np.sin(an / 12 + 2) * r * .42, cy - np.cos(an / 12 + 2) * r * .42), fill=c, width=5)
def glow(fr, cx, cy, r, a):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=int(110 * a))
    fr.paste((230, 200, 140, 255), mask=m.filter(ImageFilter.GaussianBlur(r * .35)))
SKETCH = None
def sketch(im):
    g = ImageOps.grayscale(im.convert('RGB')); e = g.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 38 else 0)
    out = Image.new('RGBA', im.size, GOLD + (0,)); out.putalpha(Image.fromarray(np.minimum(np.asarray(e), np.asarray(im.getchannel('A')))))
    return out

def scene(fr, sc, k, L):
    global SKETCH
    d = ImageDraw.Draw(fr)
    if sc == 'title':
        e = ease(k / .8); fr.alpha_composite(LOGO, ((W - LOGO.width) // 2, 300))
        ctext(d, 520, 'A SHORT HISTORY OF', F('SemiBold', 30), GOLD, int(255 * e), 7)
        for i, ln in enumerate(['Patek Philippe', 'in Japan']): ctext(d, 580 + i * 112 + 20 * (1 - e), ln, SER(104, True), WHITE, int(255 * e))
        rule(d, 840, 260 * ease((k - .4) / .8), 255); ctext(d, 872, 'PART 1  ·  1850 – 1967', F('Medium', 30), CREAM, int(255 * ease((k - .6) / .6)), 5)
    elif sc == 'closed':
        sun(fr, 540, 720, int(150 * ease(k / 1.2)), 1); d = ImageDraw.Draw(fr)
        ctext(d, 450, 'JAPAN · 1850s', F('SemiBold', 30), GOLD, int(255 * ease(k / .6)), 7)
        ctext(d, 930, 'Samurai & ancient traditions', SER(54), WHITE, int(255 * ease((k - .5) / .6)))
        a = int(255 * ease((k - 2.6) / .6)); ctext(d, 1010, 'CLOSED TO THE WESTERN WORLD', F('Bold', 34), CREAM, a, 4)
    elif sc == 'route':
        g = (180, 620); j = (900, 620); p = ease((k - .3) / 1.6)
        for P, n in [(g, 'GENEVA'), (j, 'JAPAN')]:
            d.ellipse((P[0] - 12, P[1] - 12, P[0] + 12, P[1] + 12), fill=GOLD); ctext_x(d, P[0], P[1] + 30, n)
        pts = [(g[0] + (j[0] - g[0]) * s, g[1] - 190 * np.sin(np.pi * s)) for s in np.linspace(0, p, 60)]
        for i in range(0, len(pts) - 1, 2): d.line((pts[i], pts[i + 1]), fill=CREAM, width=4)
        n = min(3, int((k - 1.8) / .5) + 1) if k > 1.8 else 0
        for i in range(n): pocket(d, 300 + i * 240, 950, 82, 255, k * .2)
        if n: ctext(d, 1110, '3 POCKET WATCHES', F('Bold', 40), WHITE, int(255 * ease((k - 1.8) / .5)), 4)
    elif sc == 'register':
        e = ease(k / .7); card = Image.new('RGBA', (760, 520), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((0, 0, 759, 519), 18, fill=(236, 226, 204, 245))
        for y in range(150, 500, 52): cd.line((40, y, 720, y), fill=(180, 160, 120), width=2)
        cd.text((40, 40), 'WATCH REGISTER', font=F('Bold', 34), fill=(90, 70, 40)); cd.text((40, 92), 'from 1867', font=SER(34), fill=(110, 90, 60))
        cd.text((40, 166), 'Japanese delegation', font=SER(44, True), fill=(40, 30, 20))
        cd.text((40, 218), '3 pocket watches  ·  Geneva', font=SER(36), fill=(70, 55, 35))
        card = card.rotate(-3 + 3 * e, Image.BICUBIC, expand=True)
        fr.alpha_composite(card, ((W - card.width) // 2, int(470 + 60 * (1 - e)))); d = ImageDraw.Draw(fr)
        ctext(d, 1080, 'THE FIRST KNOWN CONTACT', F('Bold', 38), GOLD, int(255 * ease((k - 1) / .6)), 4)
    elif sc == 'iwakura':
        big(d, '1873', k); namecard(fr, k - .9, 'THE IWAKURA DELEGATION', 'Tomomi Iwakura', 'Ambassador Extraordinary\nand Plenipotentiary', 650)
    elif sc == 'patek':
        namecard(fr, k, 'THEIR GUIDE IN GENEVA', 'Antoine Norbert\nde Patek', 'Founder of the manufacture')
    elif sc == 'meiji':
        ctext(d, 440, 'THE 20TH CENTURY', F('SemiBold', 30), GOLD, int(255 * ease(k / .6)), 7)
        sun(fr, 540, 640, int(110 * ease(k / 1)), .55)
        namecard(fr, k - 3.5, 'WORN BY', 'The Meiji\nEmperor', '', 800)
    elif sc == 'y1957':
        v = int(1873 + (1957 - 1873) * ease(k / 1.6)); big(d, str(v), 9)
        ctext(d, 900, 'OFFICIAL DISTRIBUTION', F('Bold', 44), WHITE, int(255 * ease((k - 1.6) / .5)), 4)
        ctext(d, 960, 'IN JAPAN BEGINS', F('Bold', 44), WHITE, int(255 * ease((k - 1.8) / .5)), 4)
        ctext(d, 1050, 'almost a century later', SER(42), CREAM, int(255 * ease((k - 2.4) / .6)))
    elif sc == 'henri':
        namecard(fr, k, 'OWNER & PRESIDENT', 'Henri Stern', 'travelled to Japan\nwith his wife Elin')
    elif sc == 'tokyo':
        ctext(d, 520, 'SAME YEAR', F('SemiBold', 30), GOLD, int(255 * ease(k / .6)), 7)
        ctext(d, 590, 'Tokyo', SER(150, True), WHITE, int(255 * ease((k - .3) / .7)))
        ctext(d, 790, 'INTERNATIONAL TRADE FAIR', F('Bold', 40), CREAM, int(255 * ease((k - 1) / .6)), 4)
        ctext(d, 850, 'first time Patek showed watches in Tokyo', SER(40), CREAM, int(255 * ease((k - 1.6) / .6)))
    elif sc == 'philippe':
        namecard(fr, k, 'HIS SON', 'Philippe Stern', "first ever visit to Japan")
    elif sc == 'watch':
        e = ease(k / .8); glow(fr, 540, 760, 360, e)
        if SKETCH is None: SKETCH = sketch(NAUT)
        x0, y0 = (W - NAUT.width) // 2, 400
        rv = ease((k - .6) / 1.2); fr.alpha_composite(SKETCH, (x0, y0))
        if rv > 0:
            ph = NAUT.copy(); ph.putalpha(ph.getchannel('A').point(lambda v: v * rv)); fr.alpha_composite(ph, (x0, y0))
        d = ImageDraw.Draw(fr); a = int(255 * ease((k - 1.4) / .6))
        ctext(d, 1180, 'Patek Philippe Nautilus 5712/1A', SER(50, True), WHITE, a)
        ctext(d, 1250, 'AED 800,700  |  $218,026', F('Bold', 44), GOLD, a)
        ctext(d, 1320, 'DUBAI  ·  AVAILABLE NOW', F('Bold', 34), CREAM, int(255 * ease((k - 2) / .6)), 3)
    elif sc == 'guide':
        e = ease(k / .6); fr.alpha_composite(LOGO, ((W - LOGO.width) // 2, 420))
        ctext(d, 560, 'ROLEX BUYING GUIDE', F('Bold', 54), WHITE, int(255 * e), 4)
        ctext(d, 640, 'what makes money · what loses it', SER(44), CREAM, int(255 * ease((k - .4) / .6)))
        ctext(d, 740, 'LINK IN BIO', F('Bold', 40), GOLD, int(255 * ease((k - .8) / .6)), 6)
def ctext_x(d, cx, y, txt):
    f = F('Bold', 30); d.text((cx - d.textlength(txt, font=f) / 2, y), txt, font=f, fill=WHITE)
def big(d, txt, k):
    a = int(255 * ease(k / .5)); f = OSW(220); ctext(d, 330, txt, f, GOLD, a)
BGS = {'title': 'salon', 'closed': 'entrance', 'route': 'storefront', 'register': 'salon', 'iwakura': 'entrance', 'patek': 'salon',
       'meiji': 'entrance', 'y1957': 'storefront', 'henri': 'salon', 'tokyo': 'storefront', 'philippe': 'entrance', 'watch': 'salon', 'guide': 'storefront'}
def chunks(txt, n=7):
    import re; out = []
    for part in re.split(r'(?<=[,.])\s+', txt):
        w = part.split(); k = max(1, -(-len(w) // n)); m = -(-len(w) // k)
        out += [' '.join(w[i:i + m]) for i in range(0, len(w), m)]
    return out
WST = None
def caption(fr, txt, k, dur, a0=None):
    global WST
    cs = chunks(txt); wc = np.cumsum([len(c.split()) for c in cs]) / len(txt.split())
    p = k / dur
    if AV and a0 is not None:  # follow his real voice (whisper word starts)
        if WST is None: import json as _j; WST = np.array([w[1] for w in _j.load(open(D + '/words.json'))])
        inl = WST[(WST >= a0 - .05) & (WST < a0 + dur - .05)]
        p = (np.sum(inl <= a0 + k) - .5) / max(len(inl), 1)
    i = min(int(np.searchsorted(wc, p, side='right')), len(cs) - 1); s = cs[i]
    d = ImageDraw.Draw(fr); f = F('ExtraBold', 50); y = 1230 if AV else 1450
    lines = []; cur = ''
    for wd in s.split():
        tt = (cur + ' ' + wd).strip()
        if d.textlength(tt, font=f) > 820 and cur: lines.append(cur); cur = wd
        else: cur = tt
    lines.append(cur)
    for j, ln in enumerate(lines):
        x = (W - d.textlength(ln, font=f)) / 2
        for ox, oy in [(3, 3), (0, 3)]: d.text((x + ox, y + j * 64 + oy), ln, font=f, fill=(0, 0, 0, 160))
        d.text((x, y + j * 64), ln, font=f, fill=WHITE, stroke_width=4 if AV else 0, stroke_fill=(0, 0, 0))

# ---- Tarek 22 Dec: use the reference photos (cleaned by clean.py: no Instagram UI, captions or logo)
PH = {i: Image.open(f'{D}/photos/{i:02d}.jpg').convert('RGB') for i in range(1, 12)}
SHOTS = {'title': [(0, 1)], 'closed': [(0, 2)], 'register': [(0, 3)], 'iwakura': [(0, 4)], 'patek': [(0, 5)],
         'meiji': [(0, 6)], 'y1957': [(0, 7)], 'henri': [(0, 8), (.62, 9)], 'philippe': [(0, 10), (.6, 11)]}
TOPG = (1 - np.linspace(0, 1, 640))[:, None] ** .9 * .93
BOTG = np.clip((np.linspace(0, 1, 640)), 0, 1)[:, None] ** 1.2 * .85
def photo_bg(i, p, top=True):
    im = PH[i]; s = 1.0 + .07 * p; w, h = int(W * s), int(H * s)
    im = im.resize((w, h), Image.BICUBIC).crop(((w - W) // 2, int((h - H) * .4), (w - W) // 2 + W, int((h - H) * .4) + H))
    a = np.asarray(im).astype(np.float32)
    if top: a[:640] *= (1 - TOPG)[..., None] if TOPG.ndim == 2 else 1
    a[-640:] *= (1 - BOTG)[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
def toplabel(fr0, k, label, name=None, sub=None, year=None):
    fr = Image.new('RGBA', (W, H), (0, 0, 0, 0)); _toplabel(fr, k, label, name, sub, year)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(fr.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, v * 2)))
    fr0.alpha_composite(sh); fr0.alpha_composite(fr)
def _toplabel(fr, k, label, name=None, sub=None, year=None):
    d = ImageDraw.Draw(fr); e = ease(k / .6); a = int(255 * e); y = 262 + 20 * (1 - e)
    if year: ctext(d, y - 20, year, OSW(150), GOLD, a); y += 165
    if label: ctext(d, y, label, F('SemiBold', 26), GOLD, a, 6); y += 48
    if name: ctext(d, y, name, SER(64, True), WHITE, a); y += 78
    if sub: ctext(d, y, sub, SER(36), CREAM, int(255 * ease((k - .4) / .6)))
LABELS = {
    'closed': lambda fr, k: toplabel(fr, k, 'JAPAN · 1850s', 'Samurai & tradition', 'closed to the Western world'),
    'register': lambda fr, k: toplabel(fr, k, 'WATCH REGISTER · FROM 1867', 'The first known contact'),
    'iwakura': lambda fr, k: toplabel(fr, k, 'THE IWAKURA DELEGATION', 'Tomomi Iwakura', 'Ambassador Extraordinary and Plenipotentiary', '1873'),
    'patek': lambda fr, k: toplabel(fr, k, 'THEIR GUIDE IN GENEVA', 'Antoine Norbert de Patek', 'founder of the manufacture'),
    'meiji': lambda fr, k: toplabel(fr, k, 'WORN BY', 'The Meiji Emperor'),
    'y1957': lambda fr, k: toplabel(fr, k, 'OFFICIAL DISTRIBUTION BEGINS', None, 'almost a century later', '1957'),
    'henri': lambda fr, k: toplabel(fr, k, 'OWNER & PRESIDENT', 'Henri Stern', 'with his wife Elin'),
    'philippe': lambda fr, k: toplabel(fr, k, 'HIS SON', 'Philippe Stern', 'first ever visit to Japan'),
}
def frame(t):
    for i, (sc, txt, a, b) in enumerate(T):
        if a <= t < b or i == len(T) - 1: break
    k = t - a; L = b - a
    if sc in SHOTS:
        j = max(n for n, (st, _) in enumerate(SHOTS[sc]) if k >= st * L); st, pi = SHOTS[sc][j]
        st0 = st * L; en = SHOTS[sc][j + 1][0] * L if j + 1 < len(SHOTS[sc]) else L
        fr = photo_bg(pi, (k - st0) / max(en - st0, 1), top=sc != 'title')
        if sc in LABELS: LABELS[sc](fr, k)
        if j > 0 and k - st0 < .25: fr = Image.blend(Image.new('RGBA', fr.size, (0, 0, 0, 255)), fr, .4 + .6 * (k - st0) / .25)
    elif sc == 'tokyo':
        fr = Image.blend(photo_bg(9, k / L).filter(ImageFilter.GaussianBlur(6)), Image.new('RGBA', (W, H), (8, 6, 4, 255)), .55); scene(fr, sc, k, L)
    else:
        fr = kb(BGS[sc], k / max(L, 1)); scene(fr, sc, k, L)
    if k < .3 and i > 0:  # quick fade from black between scenes
        fr = Image.blend(Image.new('RGBA', fr.size, (0, 0, 0, 255)), fr, .35 + .65 * k / .3)
    if AV:
        fi = min(int(t * 30), NCUT - 1)
        av = Image.open(f'{CUT}/{fi:05d}.png'); av = av.resize((AVW, round(av.height * AVW / av.width)), Image.LANCZOS)
        fr.alpha_composite(av, (AVX, AVY))
    if not (AV and sc == 'watch'): caption(fr, txt, k, b - a, a)
    return fr
if AV: NCUT = len(os.listdir(CUT))
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else D + '/preview.mp4'
    if len(sys.argv) > 2:
        for s in sys.argv[2].split(','): frame(float(s)).convert('RGB').save(f'{D}/st_{s}.jpg', quality=90)
        sys.exit()
    tmp = D + '/_fr'; os.makedirs(tmp, exist_ok=True)
    for f in range(int(DUR * FPS)): frame(f / FPS).convert('RGB').save(f'{tmp}/{f:05d}.jpg', quality=90)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%05d.jpg', *(['-i', D + '/voice.m4a', '-shortest'] if AV else ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest']),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-rf', tmp]); print(out, round(DUR, 1), 's')

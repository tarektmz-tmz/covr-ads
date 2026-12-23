"""Pepsi GMT 1954 history reel (KNOWLEDGE column, no face) – reference script word for word, our own visuals:
our Rolex boutique backgrounds, our store photo of the GMT-Master II Pepsi 126710BLRO Jubilee, drawn graphics and type.
PREVIEW = silent, timed from word counts. Final: VOICE=path.m4a + starts.json (re-timed to his HeyGen voice).
Usage: python3 build.py [out.mp4] [stills t1,t2,...]"""
import sys, os, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
D = os.path.dirname(os.path.abspath(__file__)); ROOT = D + '/../..'
W, H, FPS = 1080, 1920, 30
INT = '/usr/share/fonts/opentype/inter/Inter-'
def F(w, s): return ImageFont.truetype(f'{INT}{w}.otf', s)
def OSW(s):
    f = ImageFont.truetype(ROOT + '/reels/remakes/assets/oswald.ttf', s)
    try: f.set_variation_by_name('Bold')
    except Exception: pass
    return f
GOLD, CREAM, WHITE = (201, 169, 110), (236, 226, 204), (255, 255, 255)
LUME, RED, BLUE = (120, 255, 150), (200, 30, 45), (30, 60, 170)
BGN = ['rolex_01_wave_counter', 'rolex_05_wave_wall', 'rolex_02_round_table', 'rolex_06_window', 'rolex_03_green_chairs']
BG = {n: Image.open(f'{ROOT}/reels/backgrounds/rolex/{n}.jpg').convert('RGB') for n in BGN}
WATCH = Image.open(D + '/pepsi.png').convert('RGBA')
PRICE_AED, PRICE_USD = 115000, round(115000 / 3.6725)

LINES = [
    ('hook', "In 1954, Rolex sold airline pilots a watch with a radioactive bezel."),
    ('panam', "Pan Am crews were crossing oceans faster than their bodies, or their watches could keep up."),
    ('built', "So Rolex built the GMT-Master."),
    ('hand', "A fourth hand circles the dial once a day."),
    ('glance', "Read against a 24-hour bezel, home time and local time, at a glance."),
    ('bakelite', "That bezel was made of Bakelite, an early plastic, and its numbers were painted with radium so pilots could read them in the dark."),
    ('problem', "There was just one problem. Bakelite cracked, and radium is radioactive."),
    ('alu', "Within a few years, Rolex was swapping the bezels out for aluminium."),
    ('colors', "But it kept the colours, red and blue, to tell day from night."),
    ('pepsi', "Collectors called it the Pepsi."),
    ('years', "And 70 years later, it's still the most recognisable bezel in watchmaking."),
    ('ceramic', "Today, it's ceramic, red and blue, in one single piece."),
    ('invent', "Something Rolex had to invent a new process to make."),
    ('watch', "Rolex GMT-Master II Pepsi, 115,000 dirhams. Available now in Dubai."),
    ('guide', "I put every Rolex that makes money, and every one that loses it, in my Rolex Buying Guide. Link in bio."),
]
VOICE = os.environ.get('VOICE')
if VOICE:
    S = json.load(open(D + '/starts.json'))
    T = [(sc, txt, S[i], S[i + 1]) for i, (sc, txt) in enumerate(LINES)]; DUR = S[-1]
else:
    WPS = 2.75; T = []; t = 0
    for sc, txt in LINES:
        d = len(txt.split()) / WPS + .35; T.append((sc, txt, t, t + d)); t += d
    DUR = t + 1.0
CUT = os.environ.get('CUT', '/tmp/claude-0/s/761297756048/scratchpad/cutp'); AVW = 500
NCUT = len(os.listdir(CUT)) if VOICE and os.path.isdir(CUT) else 0
BGS = {sc: BGN[i % len(BGN)] for i, (sc, _) in enumerate(LINES)}

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def kb(name, k, dark=.17):
    im = BG[name]; s = 1.06 + .06 * k; w, h = int(W * s), int(H * s)
    im = im.resize((w, h), Image.BICUBIC).crop(((w - W) // 2, int((h - H) * (.35 + .3 * k)), (w - W) // 2 + W, int((h - H) * (.35 + .3 * k)) + H))
    im = im.filter(ImageFilter.GaussianBlur(4)); im = Image.blend(im, Image.new('RGB', im.size, (4, 8, 6)), 1 - dark)
    return im.convert('RGBA')
def ctext(d, y, txt, f, fill, a=255, sp=0, cx=W / 2):
    a = int(max(0, min(255, a)))
    if sp:
        w = sum(f.getlength(c) for c in txt) + sp * (len(txt) - 1); x = cx - w / 2
        for c in txt: d.text((x, y), c, font=f, fill=fill + (a,)); x += f.getlength(c) + sp
    else: d.text((cx - d.textlength(txt, font=f) / 2, y), txt, font=f, fill=fill + (a,))
def label(d, y, txt, a, col=GOLD): ctext(d, y, txt, F('SemiBold', 28), col, a, 7)
def glow(fr, cx, cy, r, a, col=(230, 200, 140)):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=int(120 * a))
    fr.paste(col + (255,), mask=m.filter(ImageFilter.GaussianBlur(r * .35)))
def put_watch(fr, h, cx, cy, a=1.0, sketch=0.0):
    im = WATCH.copy(); im.thumbnail((h, h), Image.LANCZOS)
    if sketch:
        g = ImageOps.grayscale(im.convert('RGB')).filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 38 else 0)
        sk = Image.new('RGBA', im.size, GOLD + (0,)); sk.putalpha(Image.fromarray(np.minimum(np.asarray(g), np.asarray(im.getchannel('A')))))
        fr.alpha_composite(sk, (int(cx - im.width / 2), int(cy - im.height / 2)))
    if a > 0:
        im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').point(lambda v: int(v * .5)).filter(ImageFilter.GaussianBlur(18)))
        fr.alpha_composite(sh, (int(cx - im.width / 2 + 12), int(cy - im.height / 2 + 24)))
        fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def bezel(d, cx, cy, r, w, a, top=BLUE, bot=RED, rot=0.0, nums=True, num_col=WHITE):
    """24-hour GMT bezel like the real Pepsi: top half 18-6 (night) blue, bottom half 6-18 (day) red."""
    a = int(max(0, min(255, a)))
    box = (cx - r, cy - r, cx + r, cy + r)
    d.arc(box, 180 + rot, 360 + rot, fill=top + (a,), width=w); d.arc(box, rot, 180 + rot, fill=bot + (a,), width=w)
    if nums:
        f = F('Bold', int(w * .42))
        for h in range(0, 24, 2):
            an = np.radians(h * 15 + rot); rr = r - w / 2
            x, y = cx + np.sin(an) * rr, cy - np.cos(an) * rr
            if h == 0: d.polygon([(x, y + w * .3), (x - w * .22, y - w * .2), (x + w * .22, y - w * .2)], fill=num_col + (a,))
            else: d.text((x, y), str(h), font=f, fill=num_col + (a,), anchor='mm')
def dial(d, cx, cy, r, a, gmt_angle, col=WHITE):
    a = int(max(0, min(255, a)))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col + (a,), width=4)
    for i in range(12):
        an = i * np.pi / 6; d.line((cx + np.sin(an) * r * .82, cy - np.cos(an) * r * .82, cx + np.sin(an) * r * .95, cy - np.cos(an) * r * .95), fill=col + (a,), width=5)
    d.line((cx, cy, cx + np.sin(np.radians(60)) * r * .5, cy - np.cos(np.radians(60)) * r * .5), fill=col + (a,), width=9)
    d.line((cx, cy, cx + np.sin(np.radians(300)) * r * .78, cy - np.cos(np.radians(300)) * r * .78), fill=col + (a,), width=6)
    an = np.radians(gmt_angle); ex, ey = cx + np.sin(an) * r * .9, cy - np.cos(an) * r * .9
    d.line((cx, cy, ex, ey), fill=RED + (a,), width=6)
    d.polygon([(ex + np.sin(an) * 26, ey - np.cos(an) * 26), (ex + np.cos(an) * 16, ey + np.sin(an) * 16), (ex - np.cos(an) * 16, ey - np.sin(an) * 16)], fill=RED + (a,))
    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=col + (a,))
def trefoil(fr, cx, cy, r, a, col=LUME):
    m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
    for k in range(3):
        st = -90 - 30 + k * 120; md.pieslice((cx - r, cy - r, cx + r, cy + r), st, st + 60, fill=255)
    md.ellipse((cx - r * .3, cy - r * .3, cx + r * .3, cy + r * .3), fill=0); md.ellipse((cx - r * .2, cy - r * .2, cx + r * .2, cy + r * .2), fill=255)
    m = m.point(lambda v: int(v * a))
    gl = m.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .8)); fr.paste(col + (255,), mask=gl); fr.paste(col + (255,), mask=m)
def plane(d, x, y, ang, s, a, col=WHITE):
    pts = [(0, -1), (.12, -.6), (.12, -.1), (.9, .25), (.9, .4), (.12, .2), (.1, .7), (.35, .9), (.35, 1), (0, .9), (-.35, 1), (-.35, .9), (-.1, .7), (-.12, .2), (-.9, .4), (-.9, .25), (-.12, -.1), (-.12, -.6)]
    c, sn = np.cos(ang), np.sin(ang)
    d.polygon([(x + (px * c - py * sn) * s, y + (px * sn + py * c) * s) for px, py in pts], fill=col + (int(a),))

def scene(fr, sc, k, L):
    d = ImageDraw.Draw(fr)
    if sc == 'hook':
        e = ease(k / .7)
        glow(fr, 540, 770, 330, e * (.7 + .3 * np.sin(k * 4)), LUME); put_watch(fr, 680, 540, 770, e)
        d = ImageDraw.Draw(fr)
        ctext(d, 140, '1954', OSW(200), WHITE, 255 * e); label(d, 395, 'GMT-MASTER  ·  REF. 6542', 255 * ease((k - .6) / .5), CREAM)
        a = 255 * ease((k - 2.2) / .5); f = OSW(150)
        for o in (8, 4): ctext(d, 1110 - o, 'RADIOACTIVE', f, (40, 120, 60), a * .5)
        ctext(d, 1110, 'RADIOACTIVE', f, LUME, a)
    elif sc == 'panam':
        a0, b0 = (170, 820), (910, 820); p = ease((k - .2) / (L * .8))
        for P, n, t in [(a0, 'NEW YORK', '08:00'), (b0, 'PARIS', '14:00')]:
            d.ellipse((P[0] - 12, P[1] - 12, P[0] + 12, P[1] + 12), fill=GOLD)
            ctext(d, P[1] + 34, n, F('Bold', 34), WHITE, 255, 3, P[0]); ctext(d, P[1] + 82, t, OSW(70), GOLD, 255 * ease((k - 1.2) / .6), 0, P[0])
        pts = [(a0[0] + (b0[0] - a0[0]) * s, a0[1] - 300 * np.sin(np.pi * s)) for s in np.linspace(0, p, 80)]
        for i in range(0, len(pts) - 1, 2): d.line((pts[i], pts[i + 1]), fill=CREAM + (220,), width=4)
        if p > 0:
            s = p; x, y = pts[-1]; dy = -300 * np.pi * np.cos(np.pi * s) / (b0[0] - a0[0]); ang = np.arctan2(dy, 1) + np.pi / 2
            plane(d, x, y, ang, 46, 255)
        label(d, 420, 'THE 1950s  ·  JET AGE', 255 * ease(k / .5))
        ctext(d, 1110, 'Oceans crossed in hours', F('Bold', 50), WHITE, 255 * ease((k - 1.8) / .6))
    elif sc == 'built':
        e = ease(k / .6); glow(fr, 540, 820, 380, e); put_watch(fr, 900, 540, 820, 0, sketch=1); d = ImageDraw.Draw(fr)
        label(d, 300, 'SO ROLEX BUILT', 255 * e); ctext(d, 350, 'GMT-MASTER', OSW(150), WHITE, 255 * e)
    elif sc == 'hand':
        e = ease(k / .6); bezel(d, 540, 800, 330, 70, 255 * e); dial(d, 540, 800, 250, 255 * e, (k / L) * 360)
        label(d, 360, 'THE FOURTH HAND', 255 * e)
        ctext(d, 1180, 'ONE TURN EVERY 24 HOURS', F('Bold', 40), WHITE, 255 * ease((k - 1) / .6), 3)
    elif sc == 'glance':
        e = ease(k / .6); label(d, 420, 'ONE GLANCE · TWO TIME ZONES', 255 * e)
        for i, (tag, city, t) in enumerate([('HOME TIME', 'Dubai', '14:00'), ('LOCAL TIME', 'London', '10:00')]):
            ee = ease((k - .4 - i * .9) / .6); y = 600 + i * 300
            d.text((130, y), tag, font=F('SemiBold', 28), fill=GOLD + (int(255 * ee),))
            d.text((130, y + 46), city, font=F('Bold', 72), fill=WHITE + (int(255 * ee),))
            d.text((950, y + 10), t, font=OSW(150), fill=((120, 230, 180) if i else WHITE) + (int(255 * ee),), anchor='ra')
            d.line((130, y + 210, 950, y + 210), fill=GOLD + (int(120 * ee),), width=2)
    elif sc == 'bakelite':
        e = ease(k / .6); half = k > L * .45
        put_watch(fr, 860, 540, 960, e); d = ImageDraw.Draw(fr)
        if not half:
            ctext(d, 200, 'BAKELITE', OSW(160), WHITE, 255 * e); ctext(d, 420, 'an early plastic', F('Medium', 40), CREAM, 255 * ease((k - .5) / .5))
        else:
            kk = k - L * .45; ee = ease(kk / .5)
            ov = Image.new('RGBA', (W, H), (0, 0, 0, int(150 * ee))); fr.alpha_composite(ov); glow(fr, 540, 960, 380, ee, LUME); d = ImageDraw.Draw(fr)
            ctext(d, 200, 'RADIUM', OSW(160), LUME, 255 * ee); ctext(d, 420, 'painted on every number', F('Medium', 40), CREAM, 255 * ease((kk - .4) / .5))
    elif sc == 'problem':
        e = ease(k / .6); label(d, 360, 'THERE WAS JUST ONE PROBLEM', 255 * e)
        half = k > L * .45
        if not half:
            bezel(d, 540, 820, 300, 64, 255 * e, (120, 70, 40), (120, 70, 40), nums=False)
            p = ease((k - .8) / .8); pts = [(540, 520), (560, 600), (525, 660), (565, 740)]
            if p > 0: d.line(pts[:max(2, int(len(pts) * p) + 1)], fill=WHITE + (255,), width=6)
            ctext(d, 1180, 'BAKELITE CRACKED', F('Bold', 52), WHITE, 255 * ease((k - .8) / .5), 3)
        else:
            kk = k - L * .45; trefoil(fr, 540, 760, 240, ease(kk / .5)); d = ImageDraw.Draw(fr)
            ctext(d, 1040, 'RADIOACTIVE', OSW(140), LUME, 255 * ease((kk - .3) / .5))
            ctext(d, 1220, 'RADIUM-226  ·  HALF-LIFE 1,600 YEARS', F('SemiBold', 30), CREAM, 255 * ease((kk - .7) / .5), 3)
    elif sc == 'alu':
        p = ease((k - .6) / 1.4); col = tuple(int((1 - p) * c0 + p * c1) for c0, c1 in zip((120, 70, 40), (170, 175, 180)))
        bezel(d, 540, 800, 300, 64, 255, col, col, nums=False)
        label(d, 360, 'WITHIN A FEW YEARS', 255 * ease(k / .5))
        ctext(d, 1180, 'BAKELITE  →  ALUMINIUM', F('Bold', 50), WHITE, 255 * ease((k - .8) / .6), 2)
    elif sc == 'colors':
        p = ease(k / 1.0); bezel(d, 540, 760, 300, 70, 255 * p)
        sx, sy = 540, 1140; ms = 255 * ease((k - 1) / .6)
        d.ellipse((sx - 40, sy - 40, sx + 40, sy + 40), fill=(255, 200, 80, int(ms)))
        mx, my = 540, 380; d.ellipse((mx - 40, my - 40, mx + 40, my + 40), fill=(220, 225, 240, int(ms))); d.ellipse((mx - 18, my - 52, mx + 58, my + 24), fill=(4, 8, 6, int(ms)))
        ctext(d, 1220, 'BLUE = NIGHT  ·  RED = DAY', F('Bold', 44), WHITE, 255 * ease((k - 1.4) / .6), 3)
    elif sc == 'pepsi':
        e = ease(k / .5); bezel(d, 540, 760, 260, 60, 150, nums=False)
        label(d, 380, 'COLLECTORS CALLED IT', 255 * e)
        for i, (c, col) in enumerate([('PEP', RED), ('SI', BLUE)]): pass
        f = OSW(230); w1 = f.getlength('PEP'); w2 = f.getlength('SI'); x = (W - w1 - w2) / 2
        a = int(255 * ease((k - .3) / .4)); y = 640 + 30 * (1 - ease((k - .3) / .4))
        d.text((x, y), 'PEP', font=f, fill=(230, 50, 60, a), stroke_width=4, stroke_fill=(255, 255, 255, a))
        d.text((x + w1, y), 'SI', font=f, fill=(50, 90, 220, a), stroke_width=4, stroke_fill=(255, 255, 255, a))
    elif sc == 'years':
        v = int(1954 + 70 * ease(k / 1.6)); ctext(d, 520, str(v), OSW(240), WHITE, 255)
        label(d, 450, 'SEVENTY YEARS', 255 * ease(k / .5))
        d.line((140, 860, 140 + 800 * ease(k / 1.6), 860), fill=GOLD + (255,), width=4)
        ctext(d, 940, 'Still the most recognisable', F('Bold', 52), WHITE, 255 * ease((k - 1.8) / .6))
        ctext(d, 1010, 'bezel in watchmaking', F('Bold', 52), WHITE, 255 * ease((k - 2) / .6))
    elif sc == 'ceramic':
        e = ease(k / .7); glow(fr, 540, 980, 400, e); put_watch(fr, 880, 540, 980, e); d = ImageDraw.Draw(fr)
        ctext(d, 200, 'CERACHROM', OSW(150), WHITE, 255 * e); label(d, 410, 'CERAMIC  ·  RED & BLUE  ·  ONE PIECE', 255 * ease((k - .5) / .5))
    elif sc == 'invent':
        e = ease(k / .6); bezel(d, 540, 780, 300, 76, 255 * e, rot=k * 18)
        ctext(d, 1130, 'One piece.', F('Bold', 64), WHITE, 255 * ease((k - .4) / .5))
        ctext(d, 1210, 'Two colours.', F('Bold', 64), WHITE, 255 * ease((k - .8) / .5))
        label(d, 380, 'A NEW PROCESS, INVENTED BY ROLEX', 255 * e)
    elif sc == 'watch':
        e = ease(k / .8); glow(fr, 540, 680, 360, e); rv = ease((k - .6) / 1.2)
        put_watch(fr, 820, 540, 680, rv, sketch=1); d = ImageDraw.Draw(fr); a = 255 * ease((k - 1.2) / .6)
        ctext(d, 1130, 'Rolex GMT-Master II "Pepsi"', F('Bold', 50), WHITE, a)
        ctext(d, 1196, '126710BLRO  ·  Jubilee', F('Medium', 36), CREAM, a)
        ctext(d, 1260, f'AED {PRICE_AED:,}  |  ${PRICE_USD:,}', F('Bold', 46), GOLD, a)
        ctext(d, 1330, 'DUBAI  ·  AVAILABLE NOW', F('Bold', 34), CREAM, 255 * ease((k - 1.8) / .6), 3)
    elif sc == 'guide':
        e = ease(k / .6); ctext(d, 560, 'ROLEX BUYING GUIDE', F('Bold', 60), WHITE, 255 * e, 4)
        ctext(d, 650, 'what makes money · what loses it', F('Medium', 40), CREAM, 255 * ease((k - .4) / .6))
        ctext(d, 760, 'LINK IN BIO', F('Bold', 44), GOLD, 255 * ease((k - .8) / .6), 6)

def chunks(txt, n=6):
    import re; out = []
    for part in re.split(r'(?<=[,.])\s+', txt):
        w = part.split(); k = max(1, -(-len(w) // n)); m = -(-len(w) // k)
        out += [' '.join(w[i:i + m]) for i in range(0, len(w), m)]
    return out
WST = None
def caption(fr, txt, k, dur, a0):
    global WST
    cs = chunks(txt); wc = np.cumsum([len(c.split()) for c in cs]) / len(txt.split()); p = k / dur
    if VOICE:
        if WST is None: WST = np.array([w[1] for w in json.load(open(D + '/words.json'))])
        inl = WST[(WST >= a0 - .05) & (WST < a0 + dur - .05)]; p = (np.sum(inl <= a0 + k) - .5) / max(len(inl), 1)
    s = cs[min(int(np.searchsorted(wc, p, side='right')), len(cs) - 1)]
    d = ImageDraw.Draw(fr); f = F('ExtraBold', 50); y = 1330 if VOICE else 1530
    lines = []; cur = ''
    for wd in s.split():
        tt = (cur + ' ' + wd).strip()
        if d.textlength(tt, font=f) > 820 and cur: lines.append(cur); cur = wd
        else: cur = tt
    lines.append(cur)
    for j, ln in enumerate(lines):
        d.text((W / 2, y + j * 62), ln, font=f, fill=WHITE, anchor='ma', stroke_width=5, stroke_fill=(0, 0, 0))

def frame(t):
    for i, (sc, txt, a, b) in enumerate(T):
        if a <= t < b or i == len(T) - 1: break
    k = t - a; L = b - a
    fr = kb(BGS[sc], k / max(L, 1)); scene(fr, sc, k, L)
    if k < .25 and i > 0: fr = Image.blend(Image.new('RGBA', fr.size, (0, 0, 0, 255)), fr, .35 + .65 * k / .25)
    if VOICE:
        fi = min(int(t * 30), NCUT - 1)
        av = Image.open(f'{CUT}/{fi:05d}.png'); av = av.resize((AVW, round(av.height * AVW / av.width)), Image.LANCZOS)
        fr.alpha_composite(av, (W - AVW - 20, H - av.height))
    if sc not in ('watch', 'guide'): caption(fr, txt, k, L, a)
    return fr

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else D + '/preview.mp4'
    if len(sys.argv) > 2:
        for s in sys.argv[2].split(','): frame(float(s)).convert('RGB').save(f'{D}/st_{s}.jpg', quality=88)
        sys.exit()
    tmp = D + '/_fr'; os.makedirs(tmp, exist_ok=True)
    for f in range(int(DUR * FPS)): frame(f / FPS).convert('RGB').save(f'{tmp}/{f:05d}.jpg', quality=90)
    aud = ['-i', VOICE, '-shortest'] if VOICE else ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%05d.jpg', *aud,
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-rf', tmp]); print(out, round(DUR, 1), 's')

"""'6 Rolex that lost their value' + Rolex Buying Guide pitch after watch 2 (27 Dec). Same look as reels/retail_reel (v4).
Voice only, no face, NO music. usage: python3 build.py OUT.mp4 [t1,t2 stills]"""
import sys, os, re, math, json, subprocess
from multiprocessing import Pool
import screens
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; R = HERE + '../'
W, H, FPS, TOTAL = 1080, 1920, 30, 83.6
WORDS = os.environ.get('WORDS', HERE + 'words_v3.json'); TMP = os.environ.get('TMPD', '/tmp') + '/'
words = [dict(w=a, s=float(b), e=float(c)) for a, b, c in json.load(open(WORDS))]
cln = lambda x: re.sub(r"[^a-z0-9\-']", '', x.lower())
def at(p, after=0.0):
    p = [cln(x) for x in p.split()]
    for i in range(len(words) - len(p) + 1):
        if words[i]['s'] >= after and all(cln(words[i + j]['w']) == p[j] for j in range(len(p))): return words[i]['s']
    raise KeyError(p)
GREEN = (0, 96, 57); GOLD = (163, 126, 44); INK = (22, 24, 23); GREY = (110, 112, 110); RED = (208, 32, 32); WHITE = (255, 255, 255); YEL = (255, 214, 0)
_f = {}
def F(s, wt='Bold'):
    if (s, wt) not in _f:
        f = ImageFont.truetype(R + 'remakes/assets/oswald.ttf', s); f.set_variation_by_name(wt); _f[s, wt] = f
    return _f[s, wt]
cl = lambda x: max(0.0, min(1.0, x))
e = lambda x: 1 - (1 - cl(x)) ** 3
def back(x): x = cl(x); c = 1.4; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def txt(t, f, c, stroke=0, sc=(0, 0, 0)):
    b = f.getbbox(t, stroke_width=stroke); im = Image.new('RGBA', (b[2] - b[0] + 4, b[3] - b[1] + 4))
    ImageDraw.Draw(im).text((2 - b[0], 2 - b[1]), t, font=f, fill=c, stroke_width=stroke, stroke_fill=sc); return im
def fit(t, w, s, c, wt='Bold', **k):
    while F(s, wt).getlength(t) > w: s -= 2
    return txt(t, F(s, wt), c, **k)
def box(w, h, fill, r=26, line=None, pad=30):
    """solid card with a soft drop shadow"""
    im = Image.new('RGBA', (w + 2 * pad, h + 2 * pad)); sh = Image.new('L', im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle((pad, pad + 8, pad + w, pad + h + 8), r, fill=110)
    im.putalpha(sh.filter(ImageFilter.GaussianBlur(11)))
    ov = Image.new('RGBA', im.size); ImageDraw.Draw(ov).rounded_rectangle((pad, pad, pad + w, pad + h), r, fill=fill, outline=line, width=5 if line else 0)
    im.alpha_composite(ov); return im
def put(c, im, cy, cx=None): c.alpha_composite(im, (round((c.width if cx is None else 2 * cx) - im.width) // 2, round(cy - im.height / 2)))
def paste(cv, im, x, y, a=1.0, s=1.0):
    if a <= .01: return
    if abs(s - 1) > .004: im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BILINEAR)
    if a < .99: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    x0, y0 = round(x - im.width / 2), round(y - im.height / 2)
    l, t = max(0, -x0), max(0, -y0); r, b = min(im.width, W - x0), min(im.height, H - y0)
    if r > l and b > t: cv.alpha_composite(im.crop((l, t, r, b)), (x0 + l, y0 + t))

# name on screen, sub line, file, [events]: (kind, spoken words, text...)  L/R = white cards, P = red pill (each new pill replaces the last)
SC = [('AIR-KING', 'STEEL', 'lv1_airking_126900', [('L', '$8,500', 'PEAK IN 2022', '$8,500'), ('R', '$7,600', 'TODAY', '$7,600'),
         ('P', 'No nickname', 'NO NICKNAME'), ('P', 'no waitlist', 'NO WAITLIST'), ('P', 'no collector', 'NO COLLECTORS'), ('P', 'High supply', 'HIGH SUPPLY, NO DEMAND')]),
      ('MILGAUSS', 'STEEL', 'lv2_milgauss_116400gv', [('L', '$22,000', 'PEAK IN 2022', '$22,000'), ('R', 'under $11,000', 'NOW UNDER', '$11,000'),
         ('P', '52% drop', '52% DROP'), ('P', 'no collector', 'NO COLLECTOR INTERESTED')]),
      ('EXPLORER', 'STEEL', 'lv3_explorer_224270', [('L', 'No color', 'COLOR', 'NONE'), ('R', 'no story', 'STORY', 'NONE'),
         ('P', 'no nickname', 'NO NICKNAME'), ('P', 'no hype', 'NO HYPE'), ('P', 'lost its demand', 'LOST ITS DEMAND')]),
      ('SEA-DWELLER', 'TWO-TONE', 'lv4_seadweller_126603', [('L', 'price is higher', 'TWO-TONE PRICE', 'HIGHER'), ('R', 'most collectors', 'COLLECTORS PREFER', 'STEEL'),
         ('P', 'big chunky', 'BIG AND CHUNKY'), ('P', 'no demand', 'NO DEMAND')]),
      ('SKY-DWELLER', 'FULL YELLOW GOLD', '2_skydweller_336938_black_jubilee', [('P', 'big chunky', 'BIG, CHUNKY, FLASHY'), ('P', 'no demand', 'NO DEMAND'),
         ('C', '20 to', 'MARKET VS RETAIL', '-20 TO 30%')]),
      ('DEEPSEA CHALLENGE', 'TITANIUM', 'lv6_deepsea_challenge_126067', [('C', '50 millimeter', 'CASE SIZE', '50 MM'), ('P', 'real challenge', 'HARD TO FIND A BUYER')])]
S = []; k = 5.0
for sc, n in zip(SC, ('One', 'Two', 'Three', 'Four', 'Five', 'Six')): S.append(dict(s=at(n, k))); k = S[-1]['s'] + 1
for sc, x in zip(SC, S):
    k = x['s']; x['ev'] = []
    for ev in sc[3]: x['ev'].append((ev[0], at(ev[1], x['s'])) + tuple(ev[2:]))
P0 = at("If you're wondering"); SEND = at('Now tell me'); POP = words[-1]['e'] + .08; TOTAL = round(POP + 3.15, 2)
P = dict(real=at('real dealers', P0), market=at('We work', P0), edu=at('education system', P0), buy=at('watch to buy', P0), avoid=at('watch to avoid', P0),
         inv=at('invest', P0), cost=at('cost them', P0), want=at('If you want', P0 + 3), com=at('comment', P0))
LST = at('We also have', P0) - .1 if any(w['w'] == 'also' for w in words) else None   # the lists screen, only when the voice names it
ENDS = [S[1]['s'], P0, S[3]['s'], S[4]['s'], S[5]['s'], SEND]

def cut(n, h):
    im = Image.open(R + f'assets/retail-reel/{n}.png').convert('RGBA'); im = im.crop(im.getchannel('A').getbbox())
    im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS); p = 60
    o = Image.new('RGBA', (im.width + 2 * p, h + 2 * p)); a = Image.new('L', o.size, 0); a.paste(im.getchannel('A').point(lambda v: int(v * .55)), (p + 10, p + 20))
    o.putalpha(a.filter(ImageFilter.GaussianBlur(16))); o.alpha_composite(im, (p, p)); return o
LOGO = Image.open(R + 'publish/awc-logo4-rolex.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox())
def plaque(w=215):
    lg = LOGO.resize((w, round(LOGO.height * w / LOGO.width)), Image.LANCZOS); c = box(w + 70, lg.height + 40, WHITE, 20); put(c, lg, c.height / 2); return c
crown = LOGO.crop((0, 0, LOGO.width, round(LOGO.height * .56))); crown = crown.crop(crown.getchannel('A').getbbox())
def crownimg(w, col=None):
    c = crown.resize((w, round(crown.height * w / crown.width)), Image.LANCZOS)
    if col: x = Image.new('RGBA', c.size, col + (255,)); x.putalpha(c.getchannel('A')); return x
    return c
money = lambda v: f'${int(v):,}'

BGN = ['rolex_02_round_table', 'rolex_05_wave_wall', 'rolex_01_wave_counter', 'rolex_03_green_chairs', 'rolex_06_window', 'rolex_02_round_table', 'rolex_04_green_chairs_sq', 'rolex_01_wave_counter', 'rolex_05_wave_wall']
BGT = [0, S[0]['s'], S[1]['s'], P0, S[2]['s'], S[3]['s'], S[4]['s'], S[5]['s'], SEND]
A = {}
def bgload(n):
    im = Image.open(R + f'backgrounds/rolex/{n}.jpg').convert('RGB')
    if n == 'rolex_05_wave_wall': im = im.crop((0, round(im.height * .225), im.width, im.height))   # its own sign would double the logo
    s = max(W * 1.08 / im.width, H * 1.08 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))
    return ImageEnhance.Brightness(im).enhance(1.45 if n == 'rolex_05_wave_wall' else 1.06)
def init():
    A['bg'] = {n: bgload(n) for n in set(BGN)}
    A['w'] = [cut(sc[2], 660) for sc in SC]; pass
    A['plq'] = plaque()
    A['name'] = []
    for i, sc in enumerate(SC):
        c = box(900, 150, GREEN + (255,), 28); n = txt(f'{i + 1}', F(100), YEL); c.alpha_composite(n, (30 + 45, (c.height - n.height) // 2))
        put(c, fit(sc[0], 640, 78, WHITE), 30 + 52, 30 + 510); put(c, fit(sc[1], 640, 38, (214, 236, 224), 'SemiBold'), 30 + 116, 30 + 510)
        A['name'].append(c)
    A['ev'] = []
    for x in S:
        row_ = []
        for ev in x['ev']:
            if ev[0] == 'P': t = fit(ev[2], 780, 72, WHITE); c = box(t.width + 90, 122, RED + (255,), 30); put(c, t, c.height / 2)
            else:
                w = 640 if ev[0] == 'C' else 435; c = box(w, 165, WHITE, 26); put(c, fit(ev[2], w - 50, 34, GREEN if ev[0] == 'L' else RED, 'SemiBold'), 30 + 36)
                put(c, fit(ev[3], w - 50, 88, INK if ev[0] == 'L' else RED), 30 + 108)
            row_.append(c)
        A['ev'].append(row_)
    # hook
    c = box(900, 330, GREEN + (255,), 34); put(c, txt('FROM A FORMER ROLEX EMPLOYEE', F(42, 'SemiBold'), (214, 236, 224)), 30 + 48)
    put(c, fit('6 ROLEX WATCHES', 800, 120, WHITE), 30 + 135); y = box(660, 112, YEL + (255,), 16, pad=0); put(y, fit('LOST THEIR VALUE', 610, 96, INK), 56); put(c, y, 30 + 253); A['hook'] = c
    # pitch cards
    c = box(900, 210, GREEN + (255,), 34); put(c, fit('HOW DO WE KNOW THIS?', 800, 104, WHITE), c.height / 2); A['q'] = c
    def line(t1, t2):
        c = box(900, 250, WHITE, 34); put(c, fit(t1, 800, 112, GREEN), 30 + 95); put(c, txt(t2, F(46, 'SemiBold'), GREY), 30 + 195); return c
    A['real'] = line('WE ARE REAL DEALERS', 'BASED IN DUBAI'); A['mkt'] = line('IN THE MARKET EVERY DAY', 'WE SEE WHAT REALLY SELLS')
    c = box(900, 300, GREEN + (255,), 34); put(c, crownimg(96, (226, 190, 100)), 30 + 62); put(c, fit('ROLEX BUYING GUIDE', 800, 112, WHITE), 30 + 170); put(c, txt('OUR WATCH EDUCATION SYSTEM', F(42, 'SemiBold'), (214, 236, 224)), 30 + 255); A['guide'] = c
    def col(ok, t):
        c = box(435, 230, WHITE, 28); o = GREEN if ok else RED; d = ImageDraw.Draw(c); x, y = 30 + 217, 30 + 72
        d.ellipse((x - 46, y - 46, x + 46, y + 46), fill=o)
        if ok: d.line((x - 21, y + 2, x - 5, y + 19, x + 24, y - 17), fill=WHITE, width=12, joint='curve')
        else: d.line((x - 18, y - 18, x + 18, y + 18), fill=WHITE, width=12); d.line((x - 18, y + 18, x + 18, y - 18), fill=WHITE, width=12)
        put(c, fit(t, 385, 58, o), 30 + 172); return c
    A['c1'] = col(True, 'WHAT TO BUY'); A['c2'] = col(False, 'WHAT TO AVOID'); A['c3'] = col(True, 'MAKES YOU MONEY'); A['c4'] = col(False, 'COSTS YOU MONEY')
    def comment(l1, l2=None, h=400):
        c = box(900, h, WHITE, 40); put(c, txt('WANT ACCESS?', F(52, 'SemiBold'), GREY) if not l2 else crownimg(110), 30 + 72)
        y = box(620, 150, YEL + (255,), 24, pad=0); put(y, fit('COMMENT GUIDE', 560, 110, INK), 75); put(c, y, 30 + 200)
        for j, t in enumerate([l1] + ([l2] if l2 else [])): put(c, fit(t, 830, 52, GREEN, 'SemiBold'), 30 + 325 + 70 * j)
        return c
    A['com'] = comment("AND WE'LL SEND YOU THE LINK"); A['pop'] = comment('TO GET ACCESS TO THE WATCH', 'INVESTING EDUCATION SYSTEM', 470)
    # his guide page (real screenshots of advancewatchco.ae/pages/rolex-buying-guide, 26 Dec) in a phone frame
    def phone(n, h=None):
        im = n if h == 0 else Image.open(R + f'retail_reel/guide/g{n}.png'); im = im.convert('RGB'); im = im.resize((620, round(im.height * 620 / im.width)), Image.LANCZOS).crop((0, 0, 620, h or 1030))
        c = box(620 + 28, im.height + 28, (18, 18, 16), 46); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 34, fill=255); c.paste(im, (44, 44), m); return c
    A['g1'] = phone(1); A['phone'] = phone
    A['g1s'] = phone(1, 560)
    # hook: 5 hidden watches, nothing given away
    c = box(134, 270, WHITE, 24); d = ImageDraw.Draw(c); put(c, txt('?', F(164), GREEN), c.height / 2); A['mys'] = c
    # recap list (text only)
    c = box(900, 640, WHITE, 34)
    for j, sc in enumerate(SC):
        y = 30 + 68 + j * 101; n = txt(str(j + 1), F(56), GREEN); a = txt(('TWO-TONE ' if j == 3 else 'YELLOW GOLD ' if j == 4 else '') + sc[0], F(54, 'SemiBold'), INK)
        c.alpha_composite(n, (30 + 50, y - n.height // 2)); c.alpha_composite(a, (30 + 130, y - a.height // 2))
    A['list'] = c
    c = box(900, 270, RED + (255,), 34); put(c, txt('YOUR TURN', F(50, 'SemiBold'), WHITE), 30 + 58); put(c, fit('WHICH LOST THE MOST HYPE?', 830, 120, WHITE), 30 + 165); A['tot'] = c
    lg = Image.open(R + 'remakes/assets/awc_white.png').convert('RGBA'); lg = lg.crop(lg.getbbox()); lg = lg.resize((130, round(lg.height * 130 / lg.width)), Image.LANCZOS)
    o = Image.new('RGBA', (lg.width + 60, lg.height + 60)); a = Image.new('L', o.size, 0); a.paste(lg.getchannel('A'), (30, 30)); o.putalpha(a.filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(255, v * 3))); o.alpha_composite(lg, (30, 30)); A['awc'] = o

# captions: up to 3 words, the spoken one in yellow
G = []
for i, w in enumerate(words):
    if G and len(G[-1]) < 3 and not re.search(r'[.,?]$', words[i - 1]['w']) and len(' '.join(words[j]['w'] for j in G[-1] + [i])) <= 20: G[-1].append(i)
    else: G.append([i])
def caption(cv, t):
    if t > POP - .05: return
    g = [g for g in G if words[g[0]]['s'] - .03 <= t]
    if not g: return
    g = g[-1]
    if t > words[g[-1]]['e'] + .3: return
    f = F(80); ims = [(txt(words[j]['w'].strip('.,?').upper(), f, YEL if words[j]['s'] - .03 <= t and (j == g[-1] or t < words[j + 1]['s'] - .03) else WHITE, 7), j) for j in g]
    sp = 16; tw = sum(i.width for i, _ in ims) + sp * (len(ims) - 1); x = (W - tw) / 2
    for im, _ in ims: paste(cv, im, x + im.width / 2, 1590); x += im.width + sp

def bg(t):
    i = max(j for j, s in enumerate(BGT) if t >= s - .12 or j == 0); e1 = BGT[i + 1] if i + 1 < len(BGT) else TOTAL
    im = A['bg'][BGN[i]]; u = cl((t - BGT[i]) / (e1 - BGT[i])); z = 1 + .06 * u; cw, ch = W * 1.06 / z, H * 1.06 / z; x, y = (im.width - cw) / 2, (im.height - ch) / 2
    return im.resize((W, H), Image.BILINEAR, box=(x, y, x + cw, y + ch))

def stage(cv, i, t):
    s = S[i]; d = t - s['s']; out = 1 - cl((t - ENDS[i] + .2) / .2)
    if d < -.1 or out <= 0: return
    paste(cv, A['name'][i], W / 2 - (1 - e(d / .35)) * 900, 490, out)
    q = e((d - .1) / .5)
    paste(cv, A['w'][i], W / 2, 905 + (1 - q) * 120 + math.sin(d * 1.3) * 5, out * q, .9 + .1 * q)
    pills = [ev[1] for ev in s['ev'] if ev[0] == 'P']
    for c, ev in zip(A['ev'][i], s['ev']):
        a = (t - ev[1]) / .3
        if a <= 0: continue
        if ev[0] == 'P':
            nx = min([p for p in pills if p > ev[1]], default=999); o = 1 - cl((t - nx) / .12)
            paste(cv, c, W / 2 + 9 * math.sin(a * 22) * (1 - cl(a / 1.6)), 1440, out * o * e(a), 1.35 - .35 * e(a))
        else: paste(cv, c, {'L': 300, 'R': 780, 'C': W / 2}[ev[0]], 1277, out * e(a), .8 + .2 * back(a))

HOOKW = ('lv3_explorer_224270','lv2_milgauss_116400gv','lv4_seadweller_126603')   # Tarek 31 Dec: 3 real watches in the hook, never "?" cards
def row(cv, t, y, a=1.0):
    for j in (0, 2, 1):
        n = HOOKW[j]; A.setdefault('hk' + n, cut(n, 620 if j == 1 else 545)); q = e((t - .08 * j) / .4); paste(cv, A['hk' + n], 540 + (j - 1) * 312, y + 90 + (1 - q) * 140 + 6 * math.sin(t * 2.4 + j), q * a)

def frame(t):
    cv = bg(t).convert('RGBA')
    if t < S[0]['s'] + .1:
        o = 1 - cl((t - S[0]['s'] + .15) / .2); row(cv, t + .25, 1060, o); paste(cv, A['hook'], W / 2, 625, o, .94 + .06 * back(t / .35 + .4))
    for i in range(6): stage(cv, i, t)
    if P0 - .1 <= t < S[2]['s']:
        o = 1 - cl((t - S[2]['s'] + .2) / .2)
        def C(k, y, t0, t1, x=W / 2):
            a = (t - t0) / .3
            if a > 0 and t < t1: paste(cv, A[k], x, y, o * e(a) * (1 - cl((t - t1 + .2) / .2)), .85 + .15 * back(a))
        g = P['edu'] - .5; w = P['com'] - .3 if LST else P['want'] - .05; y = 945
        mk = P['market'] - .15; C('q', 570, P0 - .1, mk); C('real', 860, P['real'] - .1, mk)
        # inside the guide: moving screens, each one matched to the words
        t1, t2, t3 = at('which watch', P0) - .1, at('which watches', P0) - .1, at('which ones', P0) - .1
        for k, a0, a1 in ((lambda u: screens.market(u), mk, g), (None, g, t1), (lambda u: screens.verdict(u, P['buy'] - t1, P['avoid'] - t1), t1, t2), (lambda u: screens.winners(u), t2, t3), (lambda u: screens.losers(u), t3, LST or w)) + (((lambda u: screens.lists(u), LST, w),) if LST else ()):
            if a0 <= t < a1 + .25:
                q = e((t - a0) / .35); z = e((t - a1) / .35)
                paste(cv, A['g1'] if k is None else A['phone'](k(t - a0), 0), W / 2 + (1 - q) * 900 - z * 900, y, o * q * (1 - z), 1 if k else 1 + .012 * (t - a0))
        C('com', 625, w, 999); C('g1s', 1160, w + .15, 999)
    if t >= SEND - .1:
        d = t - SEND + .1; o = 1 - cl((t - POP + .1) / .2)
        paste(cv, A['tot'], W / 2, 590, o * e(d / .3), .85 + .15 * back(d / .3)); paste(cv, A['list'], W / 2, 1100, o * e((d - .15) / .3))
        a = (t - POP) / .3
        if a > 0: paste(cv, A['pop'], W / 2, 665, e(a), .75 + .25 * back(a)); paste(cv, A['g1s'], W / 2, 1235 + (1 - e(a)) * 120, e(a))
    paste(cv, A['plq'], W / 2, 316)
    caption(cv, t); paste(cv, A['awc'], W / 2, 1735)
    return cv.convert('RGB')

def chunk(a):
    i0, i1, p = a
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', p], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__ == '__main__':
    if len(sys.argv) > 2:
        init(); [frame(float(x)).save(TMP + f'rs_{x}.jpg', quality=88) for x in sys.argv[2].split(',')]; sys.exit()
    n = round(TOTAL * FPS); K = 16; st = math.ceil(n / K)
    with Pool(4, initializer=init) as p: parts = p.map(chunk, [(k * st, min(n, (k + 1) * st), TMP + f'rp_{k:02d}.mp4') for k in range(K)], 1)
    open(TMP + 'rp.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', TMP + 'rp.txt', '-i', os.environ.get('VOICE', HERE + 'voice_v3.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'apad',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{TOTAL}', '-movflags', '+faststart', sys.argv[1]], check=True); print('done')

"""Remake: 5 Rolex you should never buy at retail. Same voice/script, new visuals
(price ticker per watch: boutique price, market crash chart, red loss stamp, loss tally that fills up).
usage: python3 never_buy_retail_nb.py OUT.mp4 [t1,t2,...]   (times -> stills)"""
import sys, os, re, math, subprocess
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
O = SCR + 'nb/'
sys.path.insert(0, SCR + 'ref2')
from lib import osw, text_img, paste, glow, load_watch, MINT, WHITE, D, ease_io
W, H, FPS = 1080, 1920, 30
OUT = sys.argv[1]; ONLY = sys.argv[2] if len(sys.argv) > 2 else None
words = []
for l in open(O + 'words.txt'):
    w, s, e_ = l.split('\t'); words.append(dict(w=w, s=float(s), e=float(e_)))
def clean(x): return re.sub(r'[^a-z0-9\-]', '', x.lower())
def at(phrase, n=1, after=-1):
    p = [clean(x) for x in phrase.split()]; k = 0
    for i in range(len(words) - len(p) + 1):
        if words[i]['s'] <= after: continue
        if all(clean(words[i + j]['w']) == p[j] for j in range(len(p))):
            k += 1
            if k == n: return words[i]['s']
    raise KeyError(phrase)
GOLD = (226, 196, 140); GREY = (205, 210, 208); RED = (232, 64, 60)
# start word, kicker, model, img, boutique $, market $, boutique word, market word, loss word, stamp text, tally chip
SC = [('One,', 'FULL ROSE GOLD', 'GMT-MASTER II', 'gmt', 58100, 48500, '$58,100', '$48,500.', '$10,000', 'DOWN  -$10,000', '-$10K'),
      ('Two,', 'FULL GOLD', 'SKY-DWELLER', 'sky', 67200, 55400, '$67,200', '$55,400.', '$12,000', 'LOST  -$12,000', '-$12K'),
      ('Three,', 'FULL YELLOW GOLD', 'SUBMARINER', 'sub', 55640, 44900, '$55,640', '$44,900.', '$11,000.', 'YOU LOSE  -$11,000', '-$11K'),
      ('Four,', 'WHITE GOLD  ·  OYSTERFLEX', 'SKY-DWELLER', 'skyw', 58340, 46600, '$58,340', '$46,600.', '$12,000', 'LOST  -$12,000', '-$12K'),
      ('Five,', 'FULL GOLD  ·  DIAMOND DIAL & BEZEL', 'DAY-DATE', 'dd', 85100, 73480, '$85,100', '$73,480.', '$12,000', 'ALMOST  -$12,000', '≈-$12K')]
S = []
for sc in SC:
    s0 = at(sc[0], after=S[-1]['l'] if S else 2)
    tb = at(sc[6], after=s0); tm = at(sc[7], after=tb); tl = at(sc[8], after=tm)
    S.append(dict(s=s0, b=tb, m=tm, l=tl))
T_DIAM = at('diamond that', after=S[4]['l']); T_SEND = at('Send'); T_NEVER = at('never'); T_RETAIL = at('retail.')
T_LAST = words[-1]['e']; T_CARD = T_LAST + .4; T_GUIDE = T_CARD + 2.4; TOTAL = T_GUIDE + 3.6
for i, x in enumerate(S): x['end'] = S[i + 1]['s'] if i + 1 < len(S) else T_SEND
def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS = lambda n: ImageFont.truetype(SERIF, n)
def rr(w, h, r, fill, outline=None, width=3):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=fill, outline=outline, width=width); return im
def money(v): return f'${int(round(v)):,}'

L = {}
def init():
    for sc in SC:
        L[sc[3]] = load_watch(O + f'img/{sc[3]}.png', 500); L[sc[3] + '_h'] = load_watch(O + f'img/{sc[3]}.png', 270)
    L['gl'] = glow(720, 720, 95); L['bigl'] = glow(1300, 1300, 90); L['sgl'] = glow(300, 300, 110)

# ---- text assets
HOOK0 = text_img([('FROM A FORMER ROLEX EMPLOYEE', MINT)], osw(38, b'SemiBold'))
HOOK = [text_img([("DON'T BUY", WHITE)], FS(124)), text_img([('THESE 5 ROLEX', GOLD)], FS(104)), text_img([('AT THE BOUTIQUE', WHITE)], osw(62, b'SemiBold'))]
def badge(n):
    im = Image.new('RGBA', (96, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([2, 2, 93, 93], fill=(14, 14, 12, 210), outline=GOLD + (255,), width=4)
    t = text_img([(str(n), GOLD)], osw(54, b'Bold'), shadow=False); im.alpha_composite(t, ((96 - t.width) // 2, (96 - t.height) // 2 - 3)); return im
BADGE = [badge(i + 1) for i in range(5)]
KICK = [text_img([(sc[1], MINT)], osw(38 if len(sc[1]) < 26 else 30, b'SemiBold')) for sc in SC]
MODEL = [text_img([(sc[2], WHITE)], FS(96)) for sc in SC]
LB_B = text_img([('ROLEX BOUTIQUE', GREY)], osw(32, b'Medium')); LB_M = text_img([('MARKET', (255, 150, 140))], osw(32, b'Medium'))
F_PRICE = osw(76, b'Bold'); _pc = {}
def price_img(v, col):
    k = (v, col)
    if k not in _pc: _pc[k] = text_img([(money(v), col)], F_PRICE)
    return _pc[k]
def stamp(txt):
    ti = text_img([(txt, WHITE)], osw(70 if len(txt) < 16 else 60, b'Bold'), shadow=False)
    im = rr(ti.width + 70, ti.height + 26, 26, RED + (245,)); im.alpha_composite(ti, (35, 13)); return im
STAMP = [stamp(sc[9]) for sc in SC]
DIAM = text_img([('THE DIAMONDS COST YOU THE MOST', GOLD)], osw(44, b'SemiBold'))
# loss tally (5 chips)
CH_W, CH_H, CH_Y = 158, 70, 1292; CH_X = [130 + i * (CH_W + 22) + CH_W // 2 for i in range(5)]
def chip(i, on):
    if on:
        im = rr(CH_W, CH_H, 18, RED + (240,)); t = text_img([(SC[i][10], WHITE)], osw(38, b'Bold'), shadow=False)
    else:
        im = rr(CH_W, CH_H, 18, (10, 10, 10, 150), (255, 255, 255, 70), 2); t = text_img([(f'#{i + 1}', (170, 170, 170))], osw(34, b'SemiBold'), shadow=False)
    im.alpha_composite(t, ((CH_W - t.width) // 2, (CH_H - t.height) // 2 - 2)); return im
CHIP_OFF = [chip(i, False) for i in range(5)]; CHIP_ON = [chip(i, True) for i in range(5)]
TALLY_L = text_img([('WHAT YOU LOSE AT RETAIL', GREY)], osw(28, b'Medium'))
END = [text_img([('SEND THIS TO SOMEONE', WHITE)], osw(56, b'SemiBold')), text_img([('ABOUT TO', GOLD)], FS(104)), text_img([('OVERPAY', RED)], FS(132))]
CARD1 = text_img([('DUBAI, UAE  ·  AVAILABLE NOW', MINT)], osw(56, b'SemiBold'))
CARD3 = text_img([('DM OR WHATSAPP  ·  LINK IN BIO', WHITE)], osw(42, b'SemiBold'))
LOGO = Image.open(D + 'awc_white.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox())
LOGO_B = LOGO.resize((420, round(LOGO.height * 420 / LOGO.width)), Image.LANCZOS)
LOGO_S = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width)), Image.LANCZOS)
FSER = FS(84); _cw = {}
def capword(w):
    w = w.strip(',.:;?')
    if w not in _cw: _cw[w] = text_img([(w, WHITE)], FSER)
    return _cw[w]

# ---- backgrounds (Rolex boutique only), Ken Burns, cross-fade per scene
BGD = '/home/user/covr-ads/reels/backgrounds/rolex/'
def bgload(n, br=.28):
    im = Image.open(BGD + n).convert('RGB'); s = max(W * 1.1 / im.width, H * 1.1 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); return ImageEnhance.Brightness(im).enhance(br)
BGS = None
def bgs():
    global BGS
    if BGS is None:
        cyc = ['rolex_06_window.jpg', 'rolex_02_round_table.jpg', 'rolex_05_wave_wall.jpg', 'rolex_03_green_chairs.jpg',
               'rolex_01_wave_counter.jpg', 'rolex_04_green_chairs_sq.jpg', 'rolex_02_round_table.jpg', 'rolex_05_wave_wall.jpg']
        starts = [0] + [x['s'] - .2 for x in S] + [T_SEND - .2, T_CARD - .2]
        cache = {}
        def g(n):
            if n not in cache: cache[n] = bgload(n, .24 if ('01' in n or '06' in n) else .28)
            return cache[n]
        BGS = [(st, g(cyc[j % len(cyc)])) for j, st in enumerate(starts)]
    return BGS
def kb(im, u):
    z = 1 + .06 * u; cw, ch = round(im.width / z), round(im.height / z); x0, y0 = (im.width - cw) // 2, (im.height - ch) // 2
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
def bg_at(t):
    B = bgs(); i = max(j for j, (s, _) in enumerate(B) if t >= s); s0 = B[i][0]; s1 = B[i + 1][0] if i + 1 < len(B) else TOTAL
    f = kb(B[i][1], (t - s0) / max(1, s1 - s0))
    if i > 0 and t - s0 < .4:
        p = B[i - 1]; g = kb(p[1], (t - p[0]) / max(1, s0 - p[0])); f = Image.blend(g, f, e((t - s0) / .4))
    return f

AVD = O + 'av/'; AVN = None; AVS = float(os.environ.get('AVS', '.70')); AVY = int(os.environ.get('AVY', '1345'))
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, AVY))

def hook(cv, t):
    a = 1 - e((t - S[0]['s'] + .3) / .3)
    if a <= 0: return
    paste(cv, HOOK0, W / 2, 300, alpha=a * e(t / .3))
    for im, y, d in zip(HOOK, (430, 555, 660), (.05, .3, .55)):
        k = e((t - d) / .35); paste(cv, im, W / 2, y + (1 - k) * 30, alpha=a * k, scale=.9 + .1 * k)
    paste(cv, L['bigl'], W / 2, 960, alpha=a * .5 * e((t - .4) / .5), scale=.9)
    xs = [190, 365, 540, 715, 890]
    for j, sc in enumerate(SC):
        k = e((t - .6 - .12 * j) / .45); y = 960 + abs(j - 2) * 25
        paste(cv, L[sc[3] + '_h'], xs[j], y + (1 - k) * 50 - t * 2, alpha=a * k, scale=.78 if j != 2 else .9)
    # red crash line across the row at "never"
    k = e((t - T_NEVER) / .6)
    if k > 0:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); pts = [(110, 790), (300, 840), (420, 815), (600, 930), (720, 905), (970, 1130)]
        n = len(pts) - 1; upto = k * n; seg = []
        for j in range(n):
            if upto <= j: break
            u = min(1, upto - j); x0, y0 = pts[j]; x1, y1 = pts[j + 1]; seg.append((x0, y0)); seg.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
        if seg:
            d.line(seg, fill=RED + (int(235 * a),), width=12, joint='curve')
            if k >= 1:
                ex, ey = pts[-1]; d.polygon([(ex + 10, ey + 14), (ex - 46, ey - 4), (ex - 16, ey - 46)], fill=RED + (int(235 * a),))
            cv.alpha_composite(lay)

def chart(cv, i, t, a):
    sc = SC[i]; x0, x1, y0, y1 = 540, 975, 700, 850
    kb_ = e((t - S[i]['b']) / .5)
    if kb_ <= 0: return
    # drawn at 2x on its own layer (anti-aliased, real transparency), then composited
    Z = 2; ox, oy = x0 - 20, y0 - 30; lw, lh = (x1 - x0 + 40) * Z, (y1 - y0 + 60) * Z
    lay = Image.new('RGBA', (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    P = lambda x, y: ((x - ox) * Z, (y - oy) * Z)
    # flat, slightly wavy boutique line (60% of the width), then the crash at the market price
    xf = x0 + (x1 - x0) * .58; nf = 24
    flat = [P(x0 + (xf - x0) * u / nf, y0 + 10 + 5 * math.sin(u / nf * 9)) for u in range(nf + 1)]
    d.line(flat[:max(2, int(len(flat) * kb_))], fill=(255, 255, 255, 225), width=6 * Z, joint='curve')
    km = e((t - S[i]['m']) / .8)
    if km > 0:
        px, py = x0 + (xf - x0), y0 + 10 + 5 * math.sin(9)
        crash = [P(px + (x1 - px) * s * km, py + (y1 - py) * (s * km) ** 1.8) for s in [j / 30 for j in range(31)]]
        tx, ty = crash[-1]
        d.polygon(crash + [(tx, (y1 + 4 - oy) * Z), (crash[0][0], (y1 + 4 - oy) * Z)], fill=RED + (70,))
        d.line(crash, fill=RED + (250,), width=7 * Z, joint='curve')
        d.ellipse([tx - 11 * Z, ty - 11 * Z, tx + 11 * Z, ty + 11 * Z], fill=RED + (255,))
    lay = lay.resize((lw // Z, lh // Z), Image.LANCZOS)
    if a < 1: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
    cv.alpha_composite(lay, (ox, oy))

def stage(cv, i, t):
    sc = SC[i]; s0 = S[i]['s']; end = S[i]['end']
    if t < s0 - .05 or t >= end: return
    a = e((t - s0 + .05) / .3) * (1 - e((t - end + .3) / .3))
    paste(cv, BADGE[i], 150, 300, alpha=a, scale=.8 + .2 * e((t - s0) / .3))
    paste(cv, KICK[i], 205 + KICK[i].width / 2, 300, alpha=a * e((t - s0 - .1) / .35))
    km = e((t - s0 - .15) / .35); paste(cv, MODEL[i], W / 2, 400, alpha=a * km, scale=.92 + .08 * km)
    kw = e((t - s0 - .2) / .5)
    paste(cv, L['gl'], 300, 800, alpha=a * kw * .85)
    paste(cv, L[sc[3]], 300, 800 + (1 - kw) * 50 - (t - s0) * 3, alpha=a * kw, scale=.93 + .07 * kw + .02 * cl((t - s0) / 12))
    # price ticker
    kb_ = e((t - S[i]['b']) / .5)
    if kb_ > 0:
        paste(cv, LB_B, 540 + LB_B.width / 2, 565, alpha=a * kb_)
        v = sc[4] * e((t - S[i]['b']) / .7); paste(cv, price_img(int(v / 100) * 100 if v < sc[4] else sc[4], WHITE), 540 + price_img(sc[4], WHITE).width / 2, 635, alpha=a * kb_)
    chart(cv, i, t, a)
    km_ = e((t - S[i]['m']) / .4)
    if km_ > 0:
        paste(cv, LB_M, 540 + LB_M.width / 2, 890, alpha=a * km_)
        u = e((t - S[i]['m']) / .8); v = sc[4] + (sc[5] - sc[4]) * u
        im = price_img(sc[5] if u >= 1 else int(v / 100) * 100, (255, 120, 110)); paste(cv, im, 540 + price_img(sc[5], (255, 120, 110)).width / 2, 958, alpha=a * km_)
    kl = e((t - S[i]['l']) / .28)
    if kl > 0:
        sh = 8 * math.sin((t - S[i]['l']) * 60) * (1 - cl((t - S[i]['l']) / .4))
        paste(cv, STAMP[i], W / 2 + sh, 1128, alpha=a * kl, scale=1.35 - .35 * kl)
    if i == 4:
        kd = e((t - T_DIAM) / .4)
        if kd > 0: paste(cv, DIAM, W / 2, 480, alpha=a * kd, scale=.9 + .1 * kd)

def tally(cv, t):
    a = e((t - S[0]['s']) / .4) * (1 - e((t - T_CARD + .3) / .3))
    if a <= 0: return
    paste(cv, TALLY_L, W / 2, CH_Y - 62, alpha=a)
    for i in range(5):
        on = t >= S[i]['l']; k = e((t - S[i]['l']) / .3)
        paste(cv, CHIP_OFF[i], CH_X[i], CH_Y, alpha=a * (1 - k))
        if on:
            paste(cv, L['sgl'], CH_X[i], CH_Y, alpha=a * .6 * (1 - cl((t - S[i]['l']) / .8)), scale=.9)
            paste(cv, CHIP_ON[i], CH_X[i], CH_Y, alpha=a * k, scale=1.25 - .25 * k)

def ending(cv, t):
    k0 = e((t - T_SEND + .05) / .35) * (1 - e((t - T_CARD + .3) / .3))
    if k0 <= 0: return
    for j, (im, y) in enumerate(zip(END, (520, 650, 790))):
        k = e((t - T_SEND - .25 * j) / .35); paste(cv, im, W / 2, y + (1 - k) * 30, alpha=k0 * k, scale=.9 + .1 * k)
    xs = [190, 365, 540, 715, 890]
    paste(cv, L['bigl'], W / 2, 1020, alpha=k0 * .4, scale=.8)
    for j, sc in enumerate(SC):
        k = e((t - T_SEND - .3 - .08 * j) / .4); paste(cv, L[sc[3] + '_h'], xs[j], 1025 + abs(j - 2) * 20, alpha=k0 * k, scale=.6 if j != 2 else .7)

def endcard(cv, t):
    k = e((t - T_CARD) / .45) * (1 - e((t - T_GUIDE + .3) / .3))
    if k <= 0: return
    paste(cv, CARD1, W / 2, 830, alpha=k, scale=.92 + .08 * k)
    paste(cv, L['bigl'], W / 2, 1020, alpha=k * .5, scale=.6)
    paste(cv, LOGO_B, W / 2, 1035, alpha=k * e((t - T_CARD - .3) / .4), scale=.8)
    paste(cv, CARD3, W / 2, 1250, alpha=k * e((t - T_CARD - .5) / .4))

# guide line G5 (fear of loss), keyword GUIDE
G1 = text_img([('BEFORE YOU LOSE MONEY', WHITE)], osw(54, b'SemiBold'))
G2 = text_img([('ON YOUR NEXT ROLEX, READ MY', GREY)], osw(42, b'Medium'))
G3 = text_img([('ROLEX BUYING GUIDE', GOLD)], FS(70))
def _pill():
    ti = text_img([('COMMENT GUIDE', (14, 14, 14))], osw(58, b'Bold'), shadow=False)
    im = rr(ti.width + 60, ti.height + 10, 22, (255, 214, 0, 255)); im.alpha_composite(ti, (30, 5)); return im
G4 = _pill()
G5 = text_img([('LINK IN BIO', WHITE)], osw(40, b'SemiBold'))
def guide(cv, t):
    k = e((t - T_GUIDE) / .45)
    if k <= 0: return
    paste(cv, L['bigl'], W / 2, 1000, alpha=k * .45, scale=.7)
    paste(cv, G1, W / 2, 830, alpha=k)
    paste(cv, G2, W / 2, 905, alpha=e((t - T_GUIDE - .2) / .4))
    k3 = e((t - T_GUIDE - .4) / .4); paste(cv, G3, W / 2, 1010, alpha=k3, scale=.9 + .1 * k3)
    k4 = e((t - T_GUIDE - .8) / .35); paste(cv, G4, W / 2, 1150, alpha=k4, scale=.85 + .15 * k4)
    paste(cv, G5, W / 2, 1250, alpha=e((t - T_GUIDE - 1.0) / .4))

def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 50)))
    hook(cv, t)
    for i in range(len(SC)): stage(cv, i, t)
    tally(cv, t); ending(cv, t); endcard(cv, t); guide(cv, t)
    avatar(cv, t)
    cw_ = [w for w in words if w['s'] - .02 <= t < w['e'] + .12]
    if not cw_:
        pw = [w for w in words if w['e'] <= t]
        if pw and t - pw[-1]['e'] < .25: cw_ = [pw[-1]]
    if cw_ and t < words[-1]['e'] + .3:
        ci = capword(cw_[-1]['w']); paste(cv, ci, max(90 + ci.width / 2, 330), 1585)
    if t < T_CARD: paste(cv, LOGO_S, 120, 1770 + LOGO_S.height / 2)
    return cv.convert('RGB')

def render_chunk(args):
    i0, i1, path = args
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return path

if __name__ == '__main__':
    print([{k: round(v, 2) for k, v in x.items()} for x in S], 'total', round(TOTAL, 2))
    if ONLY:
        init()
        for s in ONLY.split(','): frame(float(s)).save(O + f'st_{s}.jpg', quality=88)
        sys.exit()
    n = round(TOTAL * FPS); K = 4; step = math.ceil(n / K)
    jobs = [(k * step, min(n, (k + 1) * step), O + f'_part{k}.mp4') for k in range(K)]
    with Pool(K, initializer=init) as p: parts = p.map(render_chunk, jobs)
    open(O + '_parts.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', O + '_parts.txt', '-i', O + 'voice.wav',
                    '-map', '0:v', '-map', '1:a', '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-c:v', 'copy', '-t', f'{TOTAL:.2f}', OUT], check=True)
    print('done', OUT)

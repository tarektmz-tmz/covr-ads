"""Remake: 5 Rolex always going up in value. Same voice/script, new visuals (rising bar charts, boutique backgrounds).
usage: python3 gu.py OUT.mp4 [t1,t2,...]   (times -> stills)"""
import sys, os, re, math, subprocess
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
O = SCR + 'rm6/'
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
GOLD = (226, 196, 140); GREY = (205, 210, 208); GREEN = (96, 214, 150)
# name, sub, img, retail, market, profit, pct  (all as he says them)
WATCH = [('GMT-MASTER II', 'PEPSI', 'pepsi', 13000, 35400, '22,400', '172%'),
         ('DAYTONA', 'PANDA', 'panda', 18300, 38700, '20,400', '111%'),
         ('SKY-DWELLER', 'GREEN DIAL', 'sky', 19600, 28600, '8,900', '45%'),
         ('DATEJUST', 'GREEN DIAL', 'dj', 13050, 18900, '5,900', '45%'),
         ('DAY-DATE', 'ROSE GOLD OMBRÉ', 'dd', 59450, 64100, '4,600', '8%')]
NUMW = ['One,', 'Two,', 'Three,', 'Four,', 'Five,']
S = []
for i, (nm, sub, im, r, m, p, pc) in enumerate(WATCH):
    s0 = at(NUMW[i], after=S[-1]['pc'] if S else 3)
    S.append(dict(s=s0, r=at(f'${r:,}', after=s0), m=at(f'${m:,}.', after=s0), p=at(f'${p}', after=s0), pc=at(pc, after=s0)))
T_FIVE = at('five'); T_PICK = at('If you had')
T_LAST = words[-1]['e']; T_CARD = T_LAST + .45; TOTAL = T_LAST + 3.2
def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS = lambda n: ImageFont.truetype(SERIF, n)
def rr(w, h, r, fill, outline=None, width=3):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=fill, outline=outline, width=width); return im
def pill(parts, col, size=56):
    ti = text_img(parts, osw(size, b'SemiBold'), shadow=False)
    w, h = ti.width + 70, ti.height + 34
    im = rr(w, h, h // 2, (10, 14, 12, 225), col + (255,), 4); im.alpha_composite(ti, (35, 17)); return im
def arrow(s=46, col=GREEN):
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line([(s * .15, s * .85), (s * .85, s * .15)], fill=col + (255,), width=max(4, s // 8))
    d.polygon([(s * .38, s * .1), (s * .92, s * .08), (s * .9, s * .62)], fill=col + (255,)); return im

L = {}
def init():
    for (nm, sub, im, *_ ) in WATCH:
        L[im] = load_watch(O + f'img/{im}.png', 560); L[im + '_s'] = load_watch(O + f'img/{im}.png', 300); L[im + '_h'] = load_watch(O + f'img/{im}.png', 330)
    L['gl'] = glow(760, 760, 95); L['gls'] = glow(380, 380, 85); L['bigl'] = glow(1300, 1300, 90)

HOOK0 = text_img([('FROM A FORMER ROLEX EMPLOYEE', MINT)], osw(38, b'SemiBold'))
HOOK = [text_img([('5 ROLEX THAT', WHITE)], FS(92)), text_img([('ONLY GO', WHITE)], FS(128)), text_img([('UP', GOLD)], FS(170))]
HEAD = text_img([('ALWAYS GOING ', GREY), ('UP IN VALUE', MINT)], osw(40, b'SemiBold'))
RANK = [text_img([(f'#{i + 1}', MINT), ('  /  5', GREY)], osw(44, b'SemiBold')) for i in range(5)]
TIT = [text_img([(w[0], WHITE)], FS(92)) for w in WATCH]
SUB = [text_img([(w[1], (244, 214, 156))], FS(64)) for w in WATCH]
def ghost(n):
    f = FS(1100); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d0.textbbox((0, 0), str(n), font=f)
    im = Image.new('RGBA', (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20 - bb[0], 20 - bb[1]), str(n), font=f, fill=(255, 255, 255, 10), stroke_width=6, stroke_fill=(255, 255, 255, 105)); return im
GH = [ghost(i + 1) for i in range(5)]
LB = text_img([('BOUTIQUE', GREY)], osw(32, b'SemiBold')); LM = text_img([('MARKET', MINT)], osw(32, b'SemiBold'))
PRICE = {}
def ptxt(v, col):
    k = (v, col)
    if k not in PRICE: PRICE[k] = text_img([(f'${v:,}', col)], osw(46, b'SemiBold'))
    return PRICE[k]
PROF = [pill([('+$' + w[5], GREEN), ('  PROFIT', WHITE)], GREEN, 50) for w in WATCH]
PCT = [text_img([(w[6], GREEN), (' UP', WHITE)], FS(96)) for w in WATCH]
ARW = arrow(70)
PICK = [text_img([('WHICH ONE', WHITE)], FS(104)), text_img([('WOULD YOU PICK?', GOLD)], FS(84))]
NUMS = [text_img([(str(i + 1), MINT)], osw(54, b'SemiBold')) for i in range(5)]
TOPC = text_img([('AVAILABLE NOW IN DUBAI', MINT)], osw(56, b'SemiBold'))
CARD2 = text_img([('BRAND NEW  ·  FULL SET', GREY)], osw(38, b'Medium'))
CARD3 = text_img([('DM OR WHATSAPP  ·  LINK IN BIO', WHITE)], osw(42, b'SemiBold'))
LOGO = Image.open(D + 'awc_white.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox())
LOGO_B = LOGO.resize((420, round(LOGO.height * 420 / LOGO.width)), Image.LANCZOS)
LOGO_S = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width)), Image.LANCZOS)
FSER = FS(84); _cw = {}
def capword(w):
    w = w.strip(',.:;?')
    if w not in _cw: _cw[w] = text_img([(w, WHITE)], FSER)
    return _cw[w]

BGD = '/home/user/covr-ads/reels/backgrounds/rolex/'
def bgload(n, br=.32):
    im = Image.open(BGD + n).convert('RGB'); s = max(W * 1.1 / im.width, H * 1.1 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); return ImageEnhance.Brightness(im).enhance(br)
BGS = None
def bgs():
    global BGS
    if BGS is None:
        names = ['rolex_06_window.jpg', 'rolex_02_round_table.jpg', 'rolex_04_green_chairs_sq.jpg', 'rolex_01_wave_counter.jpg', 'rolex_03_green_chairs.jpg', 'rolex_05_wave_wall.jpg', 'rolex_06_window.jpg', 'rolex_02_round_table.jpg']
        starts = [0] + [x['s'] - .2 for x in S] + [T_PICK - .2, T_CARD - .2]
        BGS = [(st, bgload(n, .28 if '01' in n or '06' in n else .32)) for st, n in zip(starts, names)]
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

AVD = O + 'avm/'; AVN = None; AVS = float(os.environ.get('AVS', '.70')); AVY = int(os.environ.get('AVY', '1345'))
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, AVY))

def hook(cv, t):
    a = 1 - e((t - S[0]['s'] + .3) / .3)
    if a <= 0: return
    paste(cv, HOOK0, W / 2, 280, alpha=a * e(t / .3))
    for j, (im, y, d) in enumerate(zip(HOOK, (390, 510, 660), (.05, .3, .55))):
        k = e((t - d) / .35); paste(cv, im, W / 2, y + (1 - k) * 30, alpha=a * k, scale=.9 + .1 * k)
    # 5 watches fan in at "five", rising left -> right
    xs = [190, 365, 540, 715, 890]; ys = [1210, 1130, 1050, 970, 890]
    paste(cv, L['bigl'], W / 2, 1050, alpha=a * e((t - T_FIVE) / .5) * .6)
    for j, (*_, ) in enumerate(WATCH):
        im = WATCH[j][2]; k = e((t - T_FIVE - .12 * j) / .4)
        if k <= 0: continue
        paste(cv, L[im + '_s'], xs[j], ys[j] + (1 - k) * 60 - t * 3, alpha=a * k, scale=.78)
    ka = e((t - T_FIVE - .8) / .5)
    if ka > 0:
        d = ImageDraw.Draw(cv); n = ka
        x0, y0, x1, y1 = 150, 1330, 930, 870
        d.line([(x0, y0), (x0 + (x1 - x0) * n, y0 + (y1 - y0) * n)], fill=GREEN + (int(230 * a),), width=7)
        if n > .95: paste(cv, ARW, x1 + 10, y1 - 10, alpha=a)

def scene(cv, i, t):
    sc = S[i]; s0 = sc['s']; s1 = S[i + 1]['s'] if i + 1 < 5 else T_PICK
    a = win(t, s0 - .05, s1 - .1, .3, .3)
    if a <= 0: return
    nm, sub, im, r, m, p, pc = WATCH[i]
    paste(cv, HEAD, W / 2, 270, alpha=a)
    kg = e((t - s0) / .6); paste(cv, GH[i], W / 2, 830, alpha=a * kg * .9, scale=1.12 - .12 * kg)
    paste(cv, RANK[i], W / 2, 352, alpha=a * e((t - s0) / .3))
    kt = e((t - s0 - .1) / .35); paste(cv, TIT[i], W / 2, 455, alpha=a * kt, scale=.92 + .08 * kt)
    paste(cv, SUB[i], W / 2, 545, alpha=a * e((t - s0 - .3) / .35))
    kw = e((t - s0 - .3) / .5); dr = (t - s0) * 3
    paste(cv, L['gl'], 320, 880, alpha=a * kw * .8); paste(cv, L[im], 320, 890 - dr + (1 - kw) * 50, alpha=a * kw, scale=.92)
    # bar chart, right side
    base, top = 1220, 690; hmax = base - top
    bars = [(r, sc['r'], 700, (150, 156, 154), LB, GREY), (m, sc['m'], 880, MINT, LM, MINT)]
    d = ImageDraw.Draw(cv)
    kb0 = e((t - sc['r'] + .2) / .4)
    if kb0 > 0: d.line([(620, base), (970, base)], fill=(255, 255, 255, int(120 * a * kb0)), width=3)
    for v, tv, x, col, lab, tcol in bars:
        k = e((t - tv) / .7)
        if k <= 0: continue
        hh = hmax * v / m * k
        d.rounded_rectangle([x - 62, base - hh, x + 62, base], radius=14, fill=col + (int(235 * a),))
        paste(cv, lab, x, base + 38, alpha=a * e((t - tv) / .3))
        paste(cv, ptxt(v, WHITE if tcol == GREY else MINT), x, base - hh - 40, alpha=a * e((t - tv - .2) / .3))
    kp = e((t - sc['p']) / .35)
    if kp > 0: paste(cv, PROF[i], 330, 1270, alpha=a * kp, scale=.85 + .15 * kp)
    kc = e((t - sc['pc']) / .35)
    if kc > 0:
        pi = PCT[i]; paste(cv, pi, 330 - 30, 1395, alpha=a * kc, scale=.85 + .15 * kc)
        paste(cv, ARW, 330 - 30 + pi.width / 2 + 45, 1385 - (1 - kc) * 20, alpha=a * kc)

def pick(cv, t):
    s0 = T_PICK; a = win(t, s0 - .05, T_CARD, .3, .35)
    if a <= 0: return
    paste(cv, PICK[0], W / 2, 330, alpha=a * e((t - s0) / .3)); k1 = e((t - s0 - .25) / .35); paste(cv, PICK[1], W / 2, 440, alpha=a * k1, scale=.9 + .1 * k1)
    paste(cv, L['bigl'], W / 2, 900, alpha=a * .5)
    pos = [(250, 760), (540, 720), (830, 760), (395, 1110), (685, 1110)]
    for j in range(5):
        k = e((t - s0 - .3 - j * .15) / .4)
        if k <= 0: continue
        x, y = pos[j]; im = WATCH[j][2]
        paste(cv, L['gls'], x, y, alpha=a * k * .5, scale=.8)
        paste(cv, L[im + '_h'], x, y + (1 - k) * 40, alpha=a * k, scale=.82)
        paste(cv, NUMS[j], x, y + 170, alpha=a * k)

def endcard(cv, t):
    k = e((t - T_CARD) / .45)
    if k <= 0: return
    paste(cv, TOPC, W / 2, 300, alpha=k)
    paste(cv, L['bigl'], W / 2, 640, alpha=k * .7)
    order = [('panda', 200, 660, .78), ('dj', 880, 660, .78), ('sky', 360, 630, .9), ('dd', 720, 630, .9), ('pepsi', 540, 600, 1.05)]
    for j, (im, x, y, sc) in enumerate(order):
        kk = e((t - T_CARD - .1 - j * .08) / .4)
        paste(cv, L[im + '_h'], x, y, alpha=kk, scale=sc)
    paste(cv, LOGO_B, W / 2, 985, alpha=e((t - T_CARD - .35) / .4))
    paste(cv, CARD2, W / 2, 1180, alpha=e((t - T_CARD - .5) / .4))
    paste(cv, CARD3, W / 2, 1260, alpha=e((t - T_CARD - .65) / .4))

def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 50)))
    hook(cv, t)
    for i in range(5): scene(cv, i, t)
    pick(cv, t); endcard(cv, t)
    avatar(cv, t)
    cw_ = [w for w in words if w['s'] - .02 <= t < w['e'] + .12]
    if not cw_:
        pw = [w for w in words if w['e'] <= t]
        if pw and t - pw[-1]['e'] < .25: cw_ = [pw[-1]]
    if cw_ and t < words[-1]['e'] + .3:
        ci = capword(cw_[-1]['w']); paste(cv, ci, min(330, max(90 + ci.width / 2, 330)), 1585)
    if t < T_CARD: paste(cv, LOGO_S, 120, 1770 + LOGO_S.height / 2)
    return cv.convert('RGB')

def render_chunk(args):
    i0, i1, path = args
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return path

if __name__ == '__main__':
    print([{k: round(v, 2) for k, v in x.items()} for x in S], 'pick', round(T_PICK, 2), 'total', round(TOTAL, 2))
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

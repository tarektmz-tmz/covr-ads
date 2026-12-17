"""Remake: "These Rolex watches hold your money" (dont_just_make_money). Same voice/script (1.04x), new visuals:
category cards with store photos + AED store prices, the watch lights up on the word he says it.
usage: python3 dont_just_make_money_hold.py OUT.mp4 [t1,t2,...]   (times -> stills)"""
import sys, os, re, math, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
O = os.environ.get('RM', SCR + 'rm_djmm/')
sys.path.insert(0, SCR + 'ref2')
from lib import osw, text_img, paste, glow, load_watch, MINT, WHITE, D, ease_io
W, H, FPS = 1080, 1920, 30
OUT = sys.argv[1]; ONLY = sys.argv[2] if len(sys.argv) > 2 else None
words = []
for l in open(O + 'words.txt'):
    w, s, e_ = l.split('\t'); words.append(dict(w=w, s=float(s), e=float(e_)))
def clean(x): return re.sub(r'[^a-z0-9\-]', '', x.lower())
def at(phrase, n=1):
    p = [clean(x) for x in phrase.split()]; k = 0
    for i in range(len(words) - len(p) + 1):
        if all(clean(words[i + j]['w']) == p[j] for j in range(len(p))):
            k += 1
            if k == n: return words[i]['s']
    raise KeyError(phrase)
GOLD = (226, 196, 140); GREY = (205, 210, 208); RED = (232, 90, 80)
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS = lambda n: ImageFont.truetype(SERIF, n)

# category: title, spec, start, [(img, label, AED store price, time it is said)]
CATS = [
    ('Daytona', 'FULL STEEL  ·  126500LN', at('let\'s start') + .3, [
        ('day_panda', 'WHITE "PANDA"', '140,000', at('white')), ('day_black', 'BLACK DIAL', '119,000', at('black'))]),
    ('GMT-Master II', 'STEEL ONLY  ·  JUBILEE', at('GMT'), [
        ('gmt_pepsi', '"PEPSI"', '115,000', at('Pepsi')), ('gmt_batman', '"BATMAN"', '68,000', at('Batman')),
        ('gmt_bruce', '"BRUCE WAYNE"', '84,000', at('Bruce'))]),
    ('Submariner', 'STEEL ONLY', at('Submariner'), [
        ('sub_nodate', 'NO-DATE', '51,500', at('no date')), ('sub_date', 'DATE', '59,000', at('date', 2)),
        ('sub_green', 'GREEN "STARBUCKS"', '60,000', at('green'))]),
    ('Datejust 41', 'WHITE GOLD FLUTED BEZEL  ·  JUBILEE ONLY', at('Datejust'), [
        ('dj_mint', 'MINT GREEN', '68,500', at('Mint')), ('dj_ombre', 'GREEN OMBRÉ', '70,000', at('Ombre')),
        ('dj_wimb', 'WIMBLEDON', '65,000', at('Wimbledon')), ('dj_blue', 'BLUE', '64,000', at('Blue'))]),
    ('Oyster Perpetual', 'TIFFANY OR PISTACHIO DIAL', at('Oyster'), [
        ('op_tiffany', 'TIFFANY BLUE · 36', '56,000', at('Tiffany')), ('op_pist', 'PISTACHIO · 41', '45,500', at('Pistachio'))]),
    ('Sky-Dweller', 'STEEL & WHITE GOLD  ·  JUBILEE', at('Sky'), [
        ('sky_blue', 'BLUE DIAL', '97,000', at('Blue', 2)), ('sky_green', 'GREEN DIAL', '100,000', at('Green', 4))]),
]
T = dict(pay=at('pay attention'), start=CATS[0][2], other=at('Other dials'), dm=at('DM me'))
STARTS = [c[2] for c in CATS] + [T['other']]
T_LAST = words[-1]['e']; T_CARD = T_LAST + .45; TOTAL = T_LAST + 3.0

def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))

def gold_glow(s, col=GOLD, amax=150):
    y, x = np.mgrid[0:s, 0:s]; r = np.hypot(x - s / 2, y - s / 2) / (s / 2)
    a = (np.clip(1 - r, 0, 1) ** 2 * amax).astype(np.uint8)
    im = np.zeros((s, s, 4), np.uint8); im[..., 0], im[..., 1], im[..., 2], im[..., 3] = col[0], col[1], col[2], a
    return Image.fromarray(im, 'RGBA')

# layout per number of watches: (x centres, watch height, y centre)
LAY = {2: ([330, 750], 560, 800), 3: ([215, 540, 865], 430, 800), 4: ([195, 415, 635, 855], 360, 790)}
L = {}
def init():
    for c in CATS:
        n = len(c[3]); xs, h, y = LAY[n]
        for img, *_ in c[3]:
            L[img] = load_watch(O + f'img/{img}.png', h)
            L[img + '_s'] = load_watch(O + f'img/{img}.png', 230)
        L['gl%d' % n] = gold_glow(int(h * 1.3), (255, 245, 225), 110); L['gg%d' % n] = gold_glow(int(h * 1.35))
    L['gls'] = gold_glow(340, (255, 245, 225), 105); L['bigl'] = gold_glow(1250, (255, 245, 225), 110)

HOOK0 = text_img([('A FORMER ROLEX EMPLOYEE\'S LIST', MINT)], osw(38, b'SemiBold'))
HOOK = [text_img([('6 Rolexes that', WHITE)], FS(100)), text_img([('hold your money', MINT)], FS(104))]
HOOK2 = text_img([('CASH THEM OUT ANYWHERE IN THE WORLD', GREY)], osw(40, b'Medium'))
HOOK_W = ['day_panda', 'gmt_pepsi', 'sub_green', 'dj_ombre', 'op_tiffany', 'sky_blue']
NUM = {i: text_img([(f'{i + 1:02d}', MINT), (' / 06', GREY)], osw(40, b'SemiBold')) for i in range(6)}
TITLE = {i: text_img([(c[0], WHITE)], FS(96)) for i, c in enumerate(CATS)}
SPEC = {i: text_img([(c[1], GOLD)], osw(32, b'Medium')) for i, c in enumerate(CATS)}
def pill(txt, col=MINT, size=34):
    ti = text_img([(txt, WHITE)], osw(size, b'SemiBold'), shadow=False)
    w, h = ti.width + 44, ti.height + 22
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 215), outline=col + (255,), width=3)
    im.alpha_composite(ti, (22, 11)); return im
LAB, PR = {}, {}
for c in CATS:
    sz = 28 if len(c[3]) == 4 else 32
    for img, lab, price, _ in c[3]:
        LAB[img] = text_img([(lab, WHITE)], osw(sz, b'SemiBold'))
        PR[img] = pill('AED ' + price, GOLD, 30 if len(c[3]) == 4 else 34)
OTH1 = text_img([('Other dials', WHITE)], FS(104)); OTH2 = text_img([('lose value over time', RED)], FS(84))
OTH3 = text_img([('THE RIGHT ONES HOLD IT', MINT)], osw(46, b'SemiBold'))
OTH_W = ['day_panda', 'gmt_batman', 'sub_nodate', 'dj_mint', 'op_tiffany', 'sky_green']
TOPC = text_img([('DM FOR PRICE & AVAILABILITY', MINT)], osw(54, b'SemiBold'))
CARD2 = text_img([('BRAND NEW  ·  BOX & PAPERS', GREY)], osw(38, b'Medium'))
CARD3 = text_img([('DUBAI, UAE  ·  WHATSAPP IN BIO', WHITE)], osw(42, b'SemiBold'))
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
        names = ['rolex_02_round_table.jpg', 'rolex_06_window.jpg', 'rolex_03_green_chairs.jpg', 'rolex_01_wave_counter.jpg',
                 'rolex_04_green_chairs_sq.jpg', 'rolex_02_round_table.jpg']
        BGS = [(0, bgload('rolex_05_wave_wall.jpg', .34))] + [(s - .2, bgload(n)) for s, n in zip([c[2] for c in CATS], names)] + \
              [(T['other'] - .2, bgload('rolex_05_wave_wall.jpg', .26)), (T['dm'] - .2, bgload('rolex_06_window.jpg', .3))]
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

AVD = O + os.environ.get('AVDIR', 'av') + '/'; AVN = None; AVS = float(os.environ.get('AVS', '.78')); AVY = int(os.environ.get('AVY', '1330'))
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, AVY))

def category(cv, i, t):
    s0, s1 = STARTS[i], STARTS[i + 1]
    a = win(t, s0 - .05, s1 - .12, .3, .3)
    if a <= 0: return
    c = CATS[i]; n = len(c[3]); xs, h, y = LAY[n]
    paste(cv, NUM[i], W / 2, 290, alpha=a * e((t - s0) / .3))
    paste(cv, TITLE[i], W / 2, 385, alpha=a * e((t - s0 - .05) / .35), scale=.92 + .08 * e((t - s0 - .05) / .4))
    paste(cv, SPEC[i], W / 2, 470, alpha=a * e((t - s0 - .25) / .35))
    # which watch is being said now: the last one whose time has passed
    said = [j for j, wv in enumerate(c[3]) if t >= wv[3] - .05]
    cur = said[-1] if said else -1
    for j, (img, lab, price, ts) in enumerate(c[3]):
        k = e((t - s0 - .2 - j * .12) / .45)          # all appear dimmed when the category starts
        lit = e((t - ts + .05) / .3)                    # light up on the word
        on = j == cur
        drift = math.sin(t * 1.3 + j) * 4
        x = xs[j]
        if on: paste(cv, L['gg%d' % n], x, y, alpha=a * lit * .95)
        else: paste(cv, L['gl%d' % n], x, y, alpha=a * k * (.35 + .4 * lit))
        sc = .94 + .06 * k + (.06 * lit if on else 0)
        paste(cv, L[img], x, y + (1 - k) * 60 + drift, alpha=a * k * (.38 + .62 * lit), scale=sc)
        ly = y + h / 2 + 50
        paste(cv, LAB[img], x, ly, alpha=a * k * (.45 + .55 * lit))
        paste(cv, PR[img], x, ly + 62, alpha=a * lit, scale=.9 + .1 * lit)

def hook(cv, t):
    a = 1 - e((t - T['start'] + .3) / .3)
    if a <= 0: return
    paste(cv, HOOK0, W / 2, 300, alpha=a * e(t / .3))
    paste(cv, HOOK[0], W / 2, 410, alpha=a * e((t - .1) / .3), scale=.9 + .1 * e((t - .1) / .35))
    paste(cv, HOOK[1], W / 2, 520, alpha=a * e((t - .35) / .3), scale=.9 + .1 * e((t - .35) / .35))
    paste(cv, HOOK2, W / 2, 615, alpha=a * e((t - at('cash') + .1) / .4))
    for j, img in enumerate(HOOK_W):     # arc of 6 watches, one per category
        tj = .55 + j * .22; k = e((t - tj) / .45)
        if k <= 0: continue
        x = 155 + j * 154; yy = 930 - math.sin(j / 5 * math.pi) * 70 + (1 - k) * 80 + math.sin(t * 1.4 + j) * 4
        paste(cv, L['gls'], x, yy, alpha=a * k * .8)
        paste(cv, L[img + '_s'], x, yy, alpha=a * k, scale=.9 + .1 * k)
    # "former Rolex employee" stamp
    k = e((t - T['pay'] - .4) / .35)
    if k > 0:
        paste(cv, STAMP, W / 2, 1190, alpha=a * k, scale=1.25 - .25 * k)

def _stamp():
    ti = text_img([('EX-ROLEX  ·  LIFETIME ADVICE', GOLD)], osw(40, b'SemiBold'), shadow=False)
    w, h = ti.width + 60, ti.height + 30
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=14, fill=(10, 12, 10, 200), outline=GOLD + (255,), width=3)
    im.alpha_composite(ti, (30, 15)); return im.rotate(-3, expand=True, resample=Image.BICUBIC)
STAMP = _stamp()

def other(cv, t):
    a = win(t, T['other'] - .05, T['dm'] - .1, .3, .3)
    if a <= 0: return
    paste(cv, OTH1, W / 2, 360, alpha=a * e((t - T['other']) / .35))
    paste(cv, OTH2, W / 2, 470, alpha=a * e((t - T['other'] - .5) / .35))
    tr = T['other'] + .7
    paste(cv, OTH3, W / 2, 610, alpha=a * e((t - tr) / .35))
    for j, img in enumerate(OTH_W):        # the right ones (they hold value) appear with that line
        k = e((t - tr - .1 - j * .08) / .4)
        x = 230 + (j % 3) * 310; yy = 860 + (j // 3) * 300 + (1 - k) * 50
        paste(cv, L['gls'], x, yy, alpha=a * k * .7)
        paste(cv, L[img + '_s'], x, yy, alpha=a * k)

def endcard(cv, t):
    k = e((t - T['dm'] + .05) / .45)
    if k <= 0: return
    paste(cv, TOPC, W / 2, 310, alpha=k)
    paste(cv, L['bigl'], W / 2, 650, alpha=k * .7)
    for j, n in enumerate(('dj_ombre_s', 'day_panda_s', 'gmt_pepsi_s')):
        kk = e((t - T['dm'] - j * .1) / .4)
        paste(cv, L[n], 300 + j * 240, 650 - (40 if j == 1 else 0), alpha=kk, scale=(1.3 if j == 1 else 1.12))
    if t >= T_CARD:
        paste(cv, LOGO_B, W / 2, 945, alpha=e((t - T_CARD) / .4))
        paste(cv, CARD2, W / 2, 1210, alpha=e((t - T_CARD - .15) / .4))
        paste(cv, CARD3, W / 2, 1285, alpha=e((t - T_CARD - .3) / .4))

def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 55)))
    hook(cv, t)
    for i in range(len(CATS)): category(cv, i, t)
    other(cv, t)
    endcard(cv, t)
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
    print({k: round(v, 2) for k, v in T.items()}, [round(s, 2) for s in STARTS], 'total', round(TOTAL, 2))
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

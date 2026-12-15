"""Remake: Top 5 picks for your first Rolex. Same voice/script, new visuals (store photos, level cards).
usage: python3 top5.py OUT.mp4 [t1,t2,...]   (times -> stills)"""
import sys, os, re, math, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
O = SCR + 'rm3/'
sys.path.insert(0, SCR + 'ref2')
import lib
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
T = dict(top=at('top five'), s1=at('One.'), s2=at('Two.'), s3=at('Three.'), s4=at('Four.'), s5=at('Five. The Day-Date,'), end=at('Start anywhere'),
         never=at('never go wrong.'))
LV = [  # level, model, (img, label, price) x2, the "or" word, tagline start, tagline
    ('ENTRY', 'DATEJUST 41', ('dj_green', 'MINT GREEN DIAL', '68,500'), ('dj_wimb', 'WIMBLEDON DIAL', '65,000'), at('or Wimbledon'), at("That's your entry"), 'THE PERFECT EVERYDAY CLASSIC'),
    ('SPORT', 'SUBMARINER', ('sub_black', 'BLACK  ·  126610LN', '59,000'), ('sub_green', 'GREEN  ·  126610LV', '60,000'), at('or green.'), at('holds value'), 'HOLDS VALUE LIKE A ROCK'),
    ('STATEMENT', 'GMT-MASTER II', ('gmt_batman', '"BATMAN"', '68,000'), ('gmt_bruce', '"BRUCE WAYNE"', '84,000'), at('or Bruce'), at('the high-demand'), 'THE ONE EVERYONE IS CHASING'),
    ('ICON', 'DAYTONA', ('dt_panda', '"PANDA"', '140,000'), ('dt_black', 'BLACK DIAL', '119,000'), at('or black dial.'), at('one of the greatest'), 'AN ALL-TIME GREAT'),
    ('LUXURY', 'DAY-DATE 40', ('dd_slate', 'EVEROSE  ·  SLATE', '240,000'), ('dd_green', 'YELLOW GOLD  ·  GREEN', '250,000'), at('or yellow'), at('with the presidential'), 'THE PRESIDENT BRACELET'),
]
STARTS = [T['s1'], T['s2'], T['s3'], T['s4'], T['s5'], T['end']]
T_LAST = words[-1]['e']; T_CARD = T_LAST + .45; TOTAL = T_LAST + 3.2

def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def lerp(a, b, k): return a + (b - a) * k
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))

SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS = lambda n: ImageFont.truetype(SERIF, n)
GREY = (205, 210, 208)
L = {}
def init():
    for n in ('dj_green', 'dj_wimb', 'sub_black', 'sub_green', 'gmt_batman', 'gmt_bruce', 'dt_panda', 'dt_black', 'dd_slate', 'dd_green'):
        L[n] = load_watch(O + f'img/{n}.png', 600)
        L[n + '_s'] = load_watch(O + f'img/{n}.png', 330)
    L['gl'] = glow(760, 760, 95)
    L['gls'] = glow(420, 420, 85)
    L['bigl'] = glow(1300, 1300, 90)

# text
HOOK0 = text_img([('FROM A FORMER ROLEX EMPLOYEE', MINT)], osw(38, b'SemiBold'))
HOOK = [text_img([('YOUR FIRST ROLEX?', WHITE)], FS(82)), text_img([('START HERE.', MINT)], FS(92))]
HOOK2 = text_img([('5 PICKS  ·  ENTRY TO LUXURY', GREY)], osw(40, b'Medium'))
MODEL = [text_img([(lv[1], WHITE)], FS(96)) for lv in LV]
LEVEL = [text_img([(f'LEVEL {i + 1} OF 5  ·  ', GREY), (lv[0], MINT)], osw(42, b'SemiBold')) for i, lv in enumerate(LV)]
LAB = {}; PR = {}
for lv in LV:
    for im, lab, pr in (lv[2], lv[3]):
        LAB[im] = text_img([(lab, GREY)], osw(34, b'Medium'))
        PR[im] = text_img([('AED ' + pr, WHITE)], osw(46, b'SemiBold'))
def tagpill(txt):
    ti = text_img([(txt, WHITE)], osw(40, b'SemiBold'), shadow=False)
    w, h = ti.width + 64, ti.height + 32
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 210), outline=MINT + (255,), width=3)
    im.alpha_composite(ti, (32, 16)); return im
TAG = [tagpill(lv[6]) for lv in LV]
END1 = text_img([('START ANYWHERE HERE', WHITE)], FS(76))
END2 = text_img([("YOU WON'T GO WRONG", MINT)], FS(76))
LVS = [text_img([(lv[0], GREY)], osw(28, b'SemiBold')) for lv in LV]
TOPC = text_img([('AVAILABLE NOW IN DUBAI', MINT)], osw(56, b'SemiBold'))
CARD2 = text_img([('ALL 10 PICKS AVAILABLE  ·  BRAND NEW', GREY)], osw(38, b'Medium'))
CARD3 = text_img([('DM OR WHATSAPP  ·  LINK IN BIO', WHITE)], osw(42, b'SemiBold'))
LOGO = Image.open(D + 'awc_white.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox())
LOGO_B = LOGO.resize((420, round(LOGO.height * 420 / LOGO.width)), Image.LANCZOS)
LOGO_S = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width)), Image.LANCZOS)
FSER = FS(84); _cw = {}
def capword(w):
    w = w.strip(',.:;')
    if w not in _cw: _cw[w] = text_img([(w, WHITE)], FSER)
    return _cw[w]

# backgrounds (switching), darker
BGD = '/home/user/covr-ads/reels/backgrounds/rolex/'
def bgload(n, br=.34):
    im = Image.open(BGD + n).convert('RGB'); s = max(W * 1.1 / im.width, H * 1.1 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); return ImageEnhance.Brightness(im).enhance(br)
BGS = None
def bgs():
    global BGS
    if BGS is None:
        BGS = [(0, bgload('rolex_01_wave_counter.jpg')), (T['s1'] - .2, bgload('rolex_05_wave_wall.jpg')), (T['s3'] - .2, bgload('rolex_02_round_table.jpg')),
               (T['s4'] - .2, bgload('rolex_06_window.jpg')), (T['s5'] - .2, bgload('rolex_03_green_chairs.jpg')), (T['end'] - .2, bgload('rolex_01_wave_counter.jpg', .3))]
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

AVD = O + 'av/'; AVN = None; AVS = .72
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, 1790 - im.height))

def progress(cv, i, t, a):
    """5 segments under the level line; filled up to level i."""
    if a <= 0: return
    ov = Image.new('RGBA', (W, 40), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sw, g = 120, 14; x0 = (W - (5 * sw + 4 * g)) / 2
    for j in range(5):
        x = x0 + j * (sw + g); d.rounded_rectangle([x, 14, x + sw, 24], radius=5, fill=(255, 255, 255, 60))
        f = 1.0 if j < i else (e((t - STARTS[i] - .1) / .5) if j == i else 0)
        if f > 0: d.rounded_rectangle([x, 14, x + sw * f, 24], radius=5, fill=MINT + (255,))
    paste(cv, ov, W / 2, 335, alpha=a)

def level(cv, i, t):
    s0, s1 = STARTS[i], STARTS[i + 1]
    a = win(t, s0 - .05, s1 - .1, .3, .3)
    if a <= 0: return
    lv = LV[i]
    paste(cv, LEVEL[i], W / 2, 280, alpha=a)
    progress(cv, i, t, a)
    km = e((t - s0 - .35) / .4); paste(cv, MODEL[i], W / 2, 440, alpha=a * km, scale=.92 + .08 * km)
    # two watches: first with the model name, second on "or ..."
    for j, (im, t_in, x) in enumerate(((lv[2][0], s0 + .5, 300), (lv[3][0], lv[4], 780))):
        k = e((t - t_in) / .5)
        if k <= 0: continue
        drift = (t - t_in) * 4
        cx = x + (1 - k) * (120 if j else -120); cy = 790 - drift * .6
        paste(cv, L['gl'], cx, cy, alpha=a * k * .9)
        paste(cv, L[im], cx, cy, alpha=a * k, scale=.96 + .04 * k + drift * .002)
        paste(cv, LAB[im], x, 1135, alpha=a * e((t - t_in - .2) / .35))
        paste(cv, PR[im], x, 1190, alpha=a * e((t - t_in - .3) / .35))
    paste(cv, TAG[i], W / 2, 1272, alpha=a * e((t - lv[5]) / .35))

def hook(cv, t):
    a = 1 - e((t - T['s1'] + .3) / .3)
    if a <= 0: return
    paste(cv, HOOK0, W / 2, 300, alpha=a * e(t / .3))
    paste(cv, HOOK[0], W / 2, 400, alpha=a * e((t - .15) / .3), scale=.9 + .1 * e((t - .15) / .35))
    paste(cv, HOOK[1], W / 2, 505, alpha=a * e((t - .45) / .3), scale=.9 + .1 * e((t - .45) / .35))
    paste(cv, HOOK2, W / 2, 590, alpha=a * e((t - T['top']) / .4))
    # fan of the 5 levels, entry -> luxury, rising
    order = ('dj_green_s', 'sub_green_s', 'gmt_batman_s', 'dt_panda_s', 'dd_green_s')
    for j, n in enumerate(order):
        tj = T['top'] + .25 + j * .32
        k = e((t - tj) / .45)
        if k <= 0: continue
        x = 160 + j * 190; y = 1060 - j * 55 + (1 - k) * 80
        paste(cv, L['gls'], x, y, alpha=a * k * .8)
        paste(cv, L[n], x, y, alpha=a * k, scale=.9 + .1 * k)
        paste(cv, LVS[j], x, y + 200, alpha=a * k)

def ending(cv, t):
    a = win(t, T['end'] - .05, T_CARD, .3, .35)
    if a <= 0: return
    paste(cv, END1, W / 2, 330, alpha=a * e((t - T['end']) / .35))
    paste(cv, END2, W / 2, 425, alpha=a * e((t - T['never'] + .1) / .35))
    order = ('dj_wimb_s', 'sub_black_s', 'gmt_bruce_s', 'dt_black_s', 'dd_slate_s')
    for j, n in enumerate(order):
        k = e((t - T['end'] - .1 - j * .12) / .4)
        x = 160 + j * 190; y = 820 + (1 - k) * 60
        paste(cv, L['gls'], x, y, alpha=a * k * .8); paste(cv, L[n], x, y, alpha=a * k)
        paste(cv, LVS[j], x, y + 200, alpha=a * k)

def endcard(cv, t):
    k = e((t - T_CARD) / .45)
    if k <= 0: return
    paste(cv, TOPC, W / 2, 300, alpha=k)
    paste(cv, L['bigl'], W / 2, 640, alpha=k * .7)
    for j, n in enumerate(('dj_green_s', 'gmt_batman_s', 'dd_green_s')):
        kk = e((t - T_CARD - .1 - j * .1) / .4)
        paste(cv, L[n], 300 + j * 240, 640 - (40 if j == 1 else 0), alpha=kk, scale=(1.15 if j == 1 else 1.0))
    paste(cv, LOGO_B, W / 2, 975, alpha=e((t - T_CARD - .35) / .4))
    paste(cv, CARD2, W / 2, 1175, alpha=e((t - T_CARD - .5) / .4))
    paste(cv, CARD3, W / 2, 1255, alpha=e((t - T_CARD - .65) / .4))

def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 50)))
    hook(cv, t)
    for i in range(5): level(cv, i, t)
    ending(cv, t)
    endcard(cv, t)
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
    print({k: round(v, 2) for k, v in T.items()}, 'total', round(TOTAL, 2))
    if ONLY:
        init()
        for s in ONLY.split(','): frame(float(s)).save(O + f'st_{s}.jpg', quality=88)
        sys.exit()
    n = round(TOTAL * FPS); K = 4; step = math.ceil(n / K)
    jobs = [(k * step, min(n, (k + 1) * step), O + f'_part{k}.mp4') for k in range(K)]
    with Pool(K, initializer=init) as p: parts = p.map(render_chunk, jobs)
    open(O + '_parts.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', O + '_parts.txt', '-i', O + 'voice.wav',
                    '-map', '0:v', '-map', '1:a', '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-c:v', 'copy', '-t', f'{TOTAL:.2f}', OUT], check=True)
    print('done', OUT)

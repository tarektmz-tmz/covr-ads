"""Remake: the 5 best Datejusts, ranked. Same voice/script (#1 spoken price cut: store price changed), new visuals.
usage: python3 dj5.py OUT.mp4 [t1,t2,...]   (times -> stills)"""
import sys, os, re, math, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
O = os.environ.get('RM', SCR + 'rm4/')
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
T = dict(best=at('five best'), r5=at('Number five,'), r4=at('Number four,'), r3=at('Number three,'), r2=at('Number two,'), r1=at('And number one,'),
         end=at('Which one'))
GOLD = (226, 196, 140)
# rank, img, variant, spec, price, price time
RK = [
    (5, 'n5', 'BLUE DIAL', 'STEEL  ·  SMOOTH BEZEL  ·  JUBILEE  ·  126300', '49,500', at('49,500')),
    (4, 'n4', '"WIMBLEDON"', 'WHITE GOLD FLUTED BEZEL  ·  SLATE DIAL  ·  126334', '65,000', at('65,000')),
    (3, 'n3', 'MINT GREEN', 'FLUTED BEZEL  ·  JUBILEE  ·  126334', '68,500', at('68,500')),
    (2, 'n2', 'WIMBLEDON TWO-TONE', 'STEEL & YELLOW GOLD  ·  FLUTED BEZEL  ·  126333', '76,000', at('76,000')),
    (1, 'n1', 'CHOCOLATE DIAMOND', 'STEEL & EVEROSE GOLD  ·  DIAMOND DIAL  ·  126331', '89,000', at('chocolate')),
]
STARTS = [T['r5'], T['r4'], T['r3'], T['r2'], T['r1'], T['end']]
T_LAST = words[-1]['e']; T_CARD = T_LAST + .5; TOTAL = T_LAST + 3.2

def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))

SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS = lambda n: ImageFont.truetype(SERIF, n)
GREY = (205, 210, 208)
L = {}
def init():
    for r in RK:
        n = r[1]
        L[n] = load_watch(O + f'img/{n}.png', 640)
        L[n + '_s'] = load_watch(O + f'img/{n}.png', 300)
    L['gl'] = glow(820, 820, 95); L['gls'] = glow(380, 380, 85); L['bigl'] = glow(1300, 1300, 90)
    L['glg'] = gold_glow(900)

def gold_glow(s):
    y, x = np.mgrid[0:s, 0:s]; r = np.hypot(x - s / 2, y - s / 2) / (s / 2)
    a = (np.clip(1 - r, 0, 1) ** 2 * 150).astype(np.uint8)
    im = np.zeros((s, s, 4), np.uint8); im[..., 0], im[..., 1], im[..., 2], im[..., 3] = GOLD[0], GOLD[1], GOLD[2], a
    return Image.fromarray(im, 'RGBA')

def ghost(n):
    f = FS(1150); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d0.textbbox((0, 0), str(n), font=f)
    im = Image.new('RGBA', (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20 - bb[0], 20 - bb[1]), str(n), font=f, fill=(255, 255, 255, 14), stroke_width=6, stroke_fill=(255, 255, 255, 150))
    return im

HOOK0 = text_img([('RANKED BY A FORMER ROLEX EMPLOYEE', MINT)], osw(38, b'SemiBold'))
HOOK = [text_img([('THE 5 BEST', WHITE)], FS(104)), text_img([('DATEJUSTS', MINT)], FS(112))]
HOOK2 = text_img([('YOU CAN BUY RIGHT NOW', GREY)], osw(44, b'Medium'))
HEAD = text_img([('THE 5 BEST ', GREY), ('DATEJUSTS', MINT)], osw(40, b'SemiBold'))
GH = {r[0]: ghost(r[0]) for r in RK}
RLAB = {r[0]: text_img([('#' + str(r[0]), GOLD if r[0] == 1 else MINT)], FS(92)) for r in RK}
NAME = text_img([('DATEJUST 41', WHITE)], FS(62))
VAR = {r[1]: text_img([(r[2], GOLD if r[0] == 1 else MINT)], FS(70)) for r in RK}
SPEC = {r[1]: text_img([(r[3], GREY)], osw(30, b'Medium')) for r in RK}
def pill(txt, col=MINT):
    ti = text_img([(txt, WHITE)], osw(46, b'SemiBold'), shadow=False)
    w, h = ti.width + 70, ti.height + 34
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 215), outline=col + (255,), width=3)
    im.alpha_composite(ti, (35, 17)); return im
PR = {r[1]: pill('AED ' + r[4], GOLD if r[0] == 1 else MINT) for r in RK}
SPR = {r[1]: text_img([('AED ' + r[4], WHITE)], osw(30, b'SemiBold')) for r in RK}
SRK = {r[1]: text_img([('#' + str(r[0]), GOLD if r[0] == 1 else MINT)], FS(44)) for r in RK}
END1 = text_img([('WHICH ONE', WHITE)], FS(92))
END2 = text_img([('WOULD YOU PICK?', MINT)], FS(92))
TOPC = text_img([('AVAILABLE NOW IN DUBAI', MINT)], osw(56, b'SemiBold'))
CARD2 = text_img([('ALL 5 AVAILABLE  ·  BRAND NEW', GREY)], osw(38, b'Medium'))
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
        BGS = [(0, bgload('rolex_04_green_chairs_sq.jpg')), (T['r5'] - .2, bgload('rolex_06_window.jpg')), (T['r4'] - .2, bgload('rolex_05_wave_wall.jpg')),
               (T['r3'] - .2, bgload('rolex_03_green_chairs.jpg')), (T['r2'] - .2, bgload('rolex_02_round_table.jpg')), (T['r1'] - .2, bgload('rolex_01_wave_counter.jpg', .28)),
               (T['end'] - .2, bgload('rolex_04_green_chairs_sq.jpg', .3))]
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

AVD = O + os.environ.get('AVDIR', 'avm') + '/'; AVN = None; AVS = float(os.environ.get('AVS', '.70')); AVY = int(os.environ.get('AVY', '1345'))
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, AVY))

def rank(cv, i, t):
    s0, s1 = STARTS[i], STARTS[i + 1]
    a = win(t, s0 - .05, s1 - .1, .3, .3)
    if a <= 0: return
    n, img = RK[i][0], RK[i][1]
    paste(cv, HEAD, W / 2, 255, alpha=a)
    kg = e((t - s0) / .6)
    paste(cv, GH[n], W / 2, 760, alpha=a * kg * .9, scale=1.12 - .12 * kg)
    paste(cv, RLAB[n], 150, 370, alpha=a * e((t - s0 - .1) / .35))
    k = e((t - s0 - .3) / .5); drift = (t - s0) * 3
    paste(cv, L['glg'] if n == 1 else L['gl'], W / 2, 760, alpha=a * k * .9)
    paste(cv, L[img], W / 2, 760 + (1 - k) * 70 - drift * .5, alpha=a * k, scale=.95 + .05 * k + drift * .002)
    paste(cv, NAME, W / 2, 1105, alpha=a * e((t - s0 - .5) / .35))
    paste(cv, VAR[img], W / 2, 1180, alpha=a * e((t - s0 - .7) / .35))
    paste(cv, SPEC[img], W / 2, 1245, alpha=a * e((t - s0 - .9) / .35))
    kp = e((t - RK[i][5]) / .3)
    paste(cv, PR[img], 300, 1325, alpha=a * kp, scale=.9 + .1 * kp)

def hook(cv, t):
    a = 1 - e((t - T['r5'] + .3) / .3)
    if a <= 0: return
    paste(cv, HOOK0, W / 2, 290, alpha=a * e(t / .3))
    paste(cv, HOOK[0], W / 2, 405, alpha=a * e((t - .1) / .3), scale=.9 + .1 * e((t - .1) / .35))
    paste(cv, HOOK[1], W / 2, 520, alpha=a * e((t - .4) / .3), scale=.9 + .1 * e((t - .4) / .35))
    paste(cv, HOOK2, W / 2, 615, alpha=a * e((t - T['best'] - .3) / .4))
    for j, r in enumerate(RK):  # countdown row 5 -> 1, #1 raised in the middle-right
        tj = .5 + j * .28; k = e((t - tj) / .45)
        if k <= 0: continue
        x = 160 + j * 190; y = 960 - (40 if r[0] == 1 else 0) + (1 - k) * 80
        paste(cv, L['gls'], x, y, alpha=a * k * .8)
        paste(cv, L[r[1] + '_s'], x, y, alpha=a * k, scale=.9 + .1 * k)
        paste(cv, SRK[r[1]], x, y + 195, alpha=a * k)

def ending(cv, t):
    a = win(t, T['end'] - .05, T_CARD, .3, .35)
    if a <= 0: return
    paste(cv, END1, W / 2, 330, alpha=a * e((t - T['end']) / .35))
    paste(cv, END2, W / 2, 440, alpha=a * e((t - T['end'] - .15) / .35))
    for j, r in enumerate(RK):
        k = e((t - T['end'] - .1 - j * .1) / .4)
        x = 160 + j * 190; y = 800 + (1 - k) * 60
        paste(cv, L['gls'], x, y, alpha=a * k * .8); paste(cv, L[r[1] + '_s'], x, y, alpha=a * k)
        paste(cv, SRK[r[1]], x, y + 195, alpha=a * k); paste(cv, SPR[r[1]], x, y + 250, alpha=a * k)

def endcard(cv, t):
    k = e((t - T_CARD) / .45)
    if k <= 0: return
    paste(cv, TOPC, W / 2, 300, alpha=k)
    paste(cv, L['bigl'], W / 2, 640, alpha=k * .7)
    for j, n in enumerate(('n3_s', 'n1_s', 'n4_s')):
        kk = e((t - T_CARD - .1 - j * .1) / .4)
        paste(cv, L[n], 300 + j * 240, 640 - (40 if j == 1 else 0), alpha=kk, scale=(1.18 if j == 1 else 1.02))
    paste(cv, LOGO_B, W / 2, 975, alpha=e((t - T_CARD - .35) / .4))
    paste(cv, CARD2, W / 2, 1175, alpha=e((t - T_CARD - .5) / .4))
    paste(cv, CARD3, W / 2, 1255, alpha=e((t - T_CARD - .65) / .4))

def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 50)))
    hook(cv, t)
    for i in range(5): rank(cv, i, t)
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
                    '-map', '0:v', '-map', '1:a', '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-c:v', 'copy', '-t', f'{TOTAL:.2f}', OUT], check=True)
    print('done', OUT)

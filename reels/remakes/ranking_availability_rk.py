"""Remake: Ranking Rolex availability at retail. Same voice/script, new visuals (tier board that fills up, difficulty meter).
usage: python3 rk.py OUT.mp4 [t1,t2,...]   (times -> stills)"""
import sys, os, re, math, subprocess
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
O = SCR + 'rm8/'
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
GOLD = (226, 196, 140); GREY = (205, 210, 208)
RED = (236, 92, 84); ORANGE = (242, 158, 72)
TIERS = [('IMPOSSIBLE', RED, 4), ('HARD', ORANGE, 3), ('MEDIUM TO EASY', GOLD, 2), ('EASY', MINT, 1)]
# key, title, sub, img, tier index, start phrase, verdict phrase, verdict lines
SC = [('batman', 'GMT-MASTER II', 'BATMAN', 'blnr3', 1, 'GMT-Master Batman.', 'hard', None),
      ('dd', 'DAY-DATE', 'ROSE GOLD OMBRÉ', 'dd', 0, 'Rose gold', 'almost impossible', ['ALMOST', 'IMPOSSIBLE']),
      ('airking', 'AIR-KING', 'ROLEX', 'airking', 2, 'Rolex Air-King.', 'Medium', None),
      ('deepsea', 'DEEPSEA', 'STEEL', 'deepsea', 3, 'Steel Deepsea.', 'easy.', None),
      ('ghost', 'DAYTONA', 'GHOST DIAL', 'ghost', 1, 'Rolex Daytona ghost', 'hardest', ['ONE OF THE', 'HARDEST']),
      ('sky', 'SKY-DWELLER', 'BLUE DIAL', 'sky', 1, 'Sky-Dweller blue', 'hard.', None),
      ('batgirl', 'GMT-MASTER II', 'BATGIRL', 'blnr2', 1, 'GMT-Master Batgirl.', 'harder', ['HARDER THAN', 'THE BATMAN']),
      ('sub', 'SUBMARINER', 'TWO-TONE BLUE', 'sub', 2, 'Submariner two-tone', 'Medium', None),
      ('dj', 'DATEJUST', 'IN GOLD', 'dj', 3, 'Datejust in gold.', 'Easy nowadays.', ['EASY', 'NOWADAYS']),
      ('tiger', 'DAYTONA', 'TIGER EYE', None, 0, 'Tiger eye', 'Impossible.', None),
      ('pepsi', 'GMT-MASTER II', 'PEPSI', 'pepsi', 3, 'GMT-Master Pepsi.', 'Easy.', None)]
S = []
for (k, t1, t2, im, ti, ph, vp, vl) in SC:
    s0 = at(ph, after=S[-1]['v'] if S else 5)
    S.append(dict(s=s0, v=at(vp, after=s0 - .01)))
T_IMP = at('impossible'); T_EASY = at('easy.', 1); T_START = at("Let's start.")
T_LAST = words[-1]['e']; T_CARD = T_LAST + 1.0; T_GUIDE = T_CARD + 2.6; TOTAL = T_GUIDE + 3.6
for i, x in enumerate(S): x['end'] = S[i + 1]['s'] if i + 1 < len(S) else T_CARD
def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS = lambda n: ImageFont.truetype(SERIF, n)
def rr(w, h, r, fill, outline=None, width=3):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=fill, outline=outline, width=width); return im

# ---- tier board geometry
ROW_Y = [345, 452, 559, 666]; ROW_H = 100; LAB_X0, LAB_X1 = 92, 330; SLOT_X = [430, 570, 710, 850]; SLOT_H = 90
slot_of = {}; cnt = [0, 0, 0, 0]
for i, sc in enumerate(SC):
    ti = sc[4]; slot_of[i] = (SLOT_X[cnt[ti]], ROW_Y[ti]); cnt[ti] += 1
BIG_X, BIG_Y, BIG_H = 330, 1120, 430

L = {}
def init():
    for sc in SC:
        if sc[3]:
            L[sc[3]] = load_watch(O + f'img/{sc[3]}.png', BIG_H); L[sc[3] + '_s'] = load_watch(O + f'img/{sc[3]}.png', SLOT_H)
            L[sc[3] + '_h'] = load_watch(O + f'img/{sc[3]}.png', 300)
    L['gl'] = glow(720, 720, 95); L['bigl'] = glow(1300, 1300, 90); L['sgl'] = glow(150, 150, 120)

HOOK0 = text_img([('FROM A FORMER ROLEX EMPLOYEE', MINT)], osw(38, b'SemiBold'))
HOOK = [text_img([('RANKING ROLEX', WHITE)], FS(100)), text_img([('AVAILABILITY', GOLD)], FS(118)), text_img([('AT RETAIL', WHITE)], FS(76))]
SL_L = text_img([('IMPOSSIBLE', RED)], osw(44, b'SemiBold')); SL_R = text_img([('EASY', MINT)], osw(44, b'SemiBold'))
HEAD = text_img([('AVAILABILITY ', GREY), ('AT RETAIL', MINT)], osw(36, b'SemiBold'))
def label(name, col):
    w, h = LAB_X1 - LAB_X0, ROW_H - 14
    im = rr(w, h, 16, col + (235,)); f = osw(34 if len(name) < 11 else 27, b'SemiBold')
    ti = text_img([(name, (16, 18, 18))], f, shadow=False); im.alpha_composite(ti, ((w - ti.width) // 2, (h - ti.height) // 2)); return im
LABS = [label(n, c) for n, c, _ in TIERS]
BAND = rr(990 - 345, ROW_H - 14, 16, (8, 12, 10, 165), (255, 255, 255, 40), 2)
TIT = [text_img([(sc[1], WHITE)], FS(84)) for sc in SC]
SUB = [text_img([(sc[2], (244, 214, 156))], FS(58)) for sc in SC]
def verdict(i):
    sc = SC[i]; name, col, lv = TIERS[sc[4]]
    lines = sc[7] or (name.replace('MEDIUM TO EASY', 'MEDIUM|TO EASY').split('|'))
    ims = [text_img([(ln, col)], osw((78 if len(lines[0]) < 8 else 62) if len(lines) == 1 else 62, b'Bold')) for ln in lines]
    return ims, col, lv
VER = [verdict(i) for i in range(len(SC))]
METER_L = text_img([('DIFFICULTY', GREY)], osw(28, b'Medium'))
TIGER_CARD = None
def tiger_card(h):
    w = int(h * .72); im = rr(w, h, 28, (14, 12, 8, 230), GOLD + (255,), 4)
    q = text_img([('?', GOLD)], FS(int(h * .5)), shadow=False); im.alpha_composite(q, ((w - q.width) // 2, int(h * .12)))
    t = text_img([('OFF-CATALOG', WHITE)], osw(int(h * .085), b'SemiBold'), shadow=False); im.alpha_composite(t, ((w - t.width) // 2, int(h * .72)))
    return im
TC_B = tiger_card(400); TC_S = rr(118, SLOT_H - 6, 14, (14, 12, 8, 235), GOLD + (255,), 3)
_t = text_img([('TIGER', GOLD)], osw(26, b'SemiBold'), shadow=False); TC_S.alpha_composite(_t, ((118 - _t.width) // 2, 2))
_t = text_img([('EYE', GOLD)], osw(26, b'SemiBold'), shadow=False); TC_S.alpha_composite(_t, ((118 - _t.width) // 2, 34))
TOPC = text_img([('SKIP THE WAITLIST', MINT)], osw(60, b'SemiBold'))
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
def bgload(n, br=.30):
    im = Image.open(BGD + n).convert('RGB'); s = max(W * 1.1 / im.width, H * 1.1 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); return ImageEnhance.Brightness(im).enhance(br)
BGS = None
def bgs():
    global BGS
    if BGS is None:
        cyc = ['rolex_03_green_chairs.jpg', 'rolex_05_wave_wall.jpg', 'rolex_02_round_table.jpg', 'rolex_06_window.jpg', 'rolex_04_green_chairs_sq.jpg', 'rolex_01_wave_counter.jpg']
        starts = [0] + [x['s'] - .2 for x in S] + [T_CARD - .2]
        cache = {}
        def g(n):
            if n not in cache: cache[n] = bgload(n, .26 if ('01' in n or '06' in n) else .30)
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

AVD = O + 'avm/'; AVN = None; AVS = float(os.environ.get('AVS', '.70')); AVY = int(os.environ.get('AVY', '1345'))
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, AVY))

def hook(cv, t):
    a = 1 - e((t - T_START + .3) / .3)
    if a <= 0: return
    paste(cv, HOOK0, W / 2, 300, alpha=a * e(t / .3))
    for j, (im, y, d) in enumerate(zip(HOOK, (425, 555, 670), (.05, .3, .55))):
        k = e((t - d) / .35); paste(cv, im, W / 2, y + (1 - k) * 30, alpha=a * k, scale=.9 + .1 * k)
    # slider impossible -> easy
    k1 = e((t - T_IMP) / .4)
    if k1 > 0:
        d = ImageDraw.Draw(cv); x0, x1, y = 170, 910, 820
        n = 120
        for j in range(n):
            u = j / n; c = tuple(int(RED[m] + (MINT[m] - RED[m]) * u) for m in range(3))
            if u <= k1 * (1 if t >= T_EASY else .5) + (e((t - T_EASY) / .5) * .5 if t >= T_EASY else 0):
                d.rectangle([x0 + (x1 - x0) * u, y - 7, x0 + (x1 - x0) * (u + 1 / n) + 1, y + 7], fill=c + (int(240 * a),))
        paste(cv, SL_L, x0 + 40, y + 55, alpha=a * k1)
        paste(cv, SL_R, x1 - 20, y + 55, alpha=a * e((t - T_EASY) / .35))
    paste(cv, L['bigl'], W / 2, 1110, alpha=a * .55 * e((t - .4) / .5))
    for j, (im, x, y, sc) in enumerate((('dd', 260, 1120, .8), ('pepsi', 820, 1120, .8), ('blnr3', 540, 1080, 1.0))):
        k = e((t - .6 - .15 * j) / .45); paste(cv, L[im + '_h'], x, y + (1 - k) * 50 - t * 2, alpha=a * k, scale=sc)

def board(cv, t):
    a = e((t - T_START + .1) / .4)
    if a <= 0: return
    paste(cv, HEAD, W / 2, 268, alpha=a)
    for r in range(4):
        kr = e((t - T_START - .08 * r) / .35)
        paste(cv, BAND, (345 + 990) / 2, ROW_Y[r], alpha=a * kr)
        paste(cv, LABS[r], (LAB_X0 + LAB_X1) / 2, ROW_Y[r], alpha=a * kr, scale=.94 + .06 * kr)
    for i, sc in enumerate(SC):
        t_fly = S[i]['end'] - .5
        if t < t_fly: continue
        u = e((t - t_fly) / .5); sx, sy = slot_of[i]
        if u < 1: continue  # in flight: drawn by stage
        if sc[3]:
            paste(cv, L['sgl'], sx, sy, alpha=.5); paste(cv, L[sc[3] + '_s'], sx, sy)
        else: paste(cv, TC_S, sx, sy)
        # landing flash
        fl = 1 - e((t - t_fly - .5) / .5)
        if fl > 0: paste(cv, L['sgl'], sx, sy, alpha=fl, scale=1.4)

def stage(cv, i, t):
    sc = SC[i]; s0 = S[i]['s']; tv = S[i]['v']; end = S[i]['end']; t_fly = end - .5
    if t < s0 - .05 or t >= end: return
    a = e((t - s0 + .05) / .3)
    ka = a * (1 - e((t - t_fly) / .3))
    kt = e((t - s0 - .05) / .35)
    paste(cv, TIT[i], W / 2, 800, alpha=ka * kt, scale=.92 + .08 * kt)
    paste(cv, SUB[i], W / 2, 885, alpha=ka * e((t - s0 - .25) / .35))
    # big watch, flies to its slot at the end
    u = e((t - t_fly) / .5); sx, sy = slot_of[i]
    x = BIG_X + (sx - BIG_X) * u; y = BIG_Y - (t - s0) * 3 * (1 - u) + (sy - BIG_Y) * u
    kw = e((t - s0 - .2) / .5)
    big = L[sc[3]] if sc[3] else TC_B; sh = big.height
    scale = (1 - u) * (.92 + .08 * kw) + u * (SLOT_H / sh if sc[3] else (SLOT_H - 6) / sh)
    paste(cv, L['gl'], x, y, alpha=kw * .8 * (1 - u), scale=1 - .7 * u)
    paste(cv, big, x, y + (1 - kw) * 50 * (1 - u), alpha=kw, scale=scale)
    # verdict stamp + meter
    kv = e((t - tv) / .3)
    if kv > 0:
        ims, col, lv = VER[i]; yy = 1000 - 34 * (len(ims) - 1)
        for j, im in enumerate(ims):
            paste(cv, im, 790, yy + j * 74, alpha=ka * kv, scale=1.25 - .25 * kv)
        my = yy + len(ims) * 74 + 30
        paste(cv, METER_L, 790, my, alpha=ka * kv)
        d = ImageDraw.Draw(cv)
        for j in range(4):
            kj = e((t - tv - .15 - j * .12) / .2) if j < lv else 0
            x0 = 640 + j * 78; y0 = my + 36
            d.rounded_rectangle([x0, y0, x0 + 64, y0 + 22], radius=8, fill=(255, 255, 255, int(55 * ka)))
            if kj > 0: d.rounded_rectangle([x0, y0, x0 + 64, y0 + 22], radius=8, fill=col + (int(250 * ka * kj),))

G1 = text_img([('I SPENT YEARS INSIDE ROLEX.', WHITE)], osw(50, b'SemiBold'))
G2 = text_img([('EVERYTHING I LEARNED IS IN MY', GREY)], osw(42, b'Medium'))
G3 = text_img([('ROLEX BUYING GUIDE', GOLD)], FS(70))
def _pill():
    ti = text_img([('COMMENT ', (14, 14, 14)), ('ROLEX', (14, 14, 14))], osw(58, b'Bold'), shadow=False)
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

def endcard(cv, t):
    k = e((t - T_CARD) / .45) * (1 - e((t - T_GUIDE + .3) / .3))
    if k <= 0: return
    paste(cv, TOPC, W / 2, 830, alpha=k, scale=.92 + .08 * k)
    paste(cv, L['bigl'], W / 2, 1020, alpha=k * .5, scale=.6)
    paste(cv, LOGO_B, W / 2, 1035, alpha=k * e((t - T_CARD - .3) / .4), scale=.8)
    paste(cv, CARD3, W / 2, 1250, alpha=k * e((t - T_CARD - .5) / .4))

def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 50)))
    hook(cv, t); board(cv, t)
    for i in range(len(SC)): stage(cv, i, t)
    endcard(cv, t); guide(cv, t)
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
    print([{k: round(v, 2) for k, v in x.items()} for x in S], 'start', round(T_START, 2), 'total', round(TOTAL, 2))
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

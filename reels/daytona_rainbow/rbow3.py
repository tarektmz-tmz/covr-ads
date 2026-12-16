"""Off-catalogue Daytona Rainbow reel (faceless, his voice, store photos).
usage: python3 rbow.py OUT.mp4 [t1,t2,...]"""
import sys, os, re, math, json, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
O = SCR + 'rbow/'
sys.path.insert(0, SCR + 'ref2')
from lib import osw, text_img, paste, glow, load_watch, MINT, WHITE, D, ease_io
W, H, FPS = 1080, 1920, 30
OUT = sys.argv[1]; ONLY = sys.argv[2] if len(sys.argv) > 2 else None
words = json.load(open(O + 'words.json'))
def clean(x): return re.sub(r'[^a-z0-9\-]', '', x.lower())
def at(phrase, n=1):
    p = [clean(x) for x in phrase.split()]; k = 0
    for i in range(len(words) - len(p) + 1):
        if all(clean(words[i + j]['w']) == p[j] for j in range(len(p))):
            k += 1
            if k == n: return words[i]['s']
    raise KeyError(phrase)
T = dict(search=at('Search for'), nothing=at('nothing'), but=at('But Rolex'), its=at("It's the"), rainbow=at('Rainbow', 1),
         gold=at('The gold'), cat=at('catalogue', 1), diam=at('diamonds'), this=at('This one'), n36=at('36'), every=at('every colour'),
         walk=at('And you', 2), off=at('off-catalogue'), they=at('They usually'), clients=at('clients'), we=at('We have'), dm=at('DM me'))
T_LAST = words[-1]['e']; T_CARD = T['we'] - .1; TOTAL = T_LAST + 2.6

def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def lerp(a, b, k): return a + (b - a) * k
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS = lambda n: ImageFont.truetype(SERIF, n)
GREY = (205, 210, 208); GOLD = (232, 196, 120)

L = {}
def init():
    L['rb'] = load_watch(O + 'img/rbow.png', 900)
    L['tb'] = load_watch(O + 'img/tbr.png', 900)
    L['gl'] = glow(1100, 1100, 95)
    # rainbow glow
    g = Image.new('RGBA', (1100, 1100), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for i in range(36):
        a0 = i * 10; c = Image.new('RGB', (1, 1)); import colorsys
        r, gg, b = colorsys.hsv_to_rgb(i / 36, .85, 1)
        d.pieslice([150, 150, 950, 950], a0, a0 + 10, fill=(int(r * 255), int(gg * 255), int(b * 255), 70))
    L['rgl'] = g.filter(ImageFilter.GaussianBlur(90))

# text
HOOK = [text_img([("YOU WON'T FIND", WHITE)], FS(88)), text_img([('THIS ROLEX', MINT)], FS(88))]
SUBH = text_img([('ON ROLEX.COM', GREY)], osw(44, b'SemiBold'))
F_SB = osw(40, b'Medium')
def pill(txt, col=WHITE, size=40, fill=(10, 14, 12, 215)):
    ti = text_img([(txt, col)], osw(size, b'SemiBold'), shadow=False)
    w, h = ti.width + 64, ti.height + 32
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=fill, outline=MINT + (255,), width=3)
    im.alpha_composite(ti, (32, 16)); return im
def searchbar(txt, res=None):
    w, h = 820, 110
    im = Image.new('RGBA', (w, h + (90 if res else 0)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=55, fill=(250, 250, 248, 240))
    d.ellipse([38, 34, 76, 72], outline=(60, 60, 60, 255), width=5); d.line([70, 66, 86, 82], fill=(60, 60, 60, 255), width=6)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 44)
    d.text((112, 28), txt, font=f, fill=(30, 30, 30, 255))
    if res:
        ti = text_img([(res, (255, 120, 120))], osw(44, b'SemiBold'), shadow=False); im.alpha_composite(ti, ((w - ti.width) // 2, h + 26))
    return im
SITE = text_img([('ROLEX.COM', GREY)], osw(34, b'Medium'))
RES0 = text_img([('ROLEX.COM  ·  0 RESULTS', (255, 120, 120))], osw(40, b'SemiBold'))
NAME = [text_img([('DAYTONA ', WHITE), ('"RAINBOW"', MINT)], FS(84)), text_img([('126598RBOW  ·  18 ct yellow gold', GREY)], osw(40, b'Medium'))]
TAG_TB = pill('ON ROLEX.COM  ·  DIAMONDS', WHITE, 34)
TAG_RB = pill('NOT ON ROLEX.COM', (255, 140, 140), 34)
P36 = pill('36 SAPPHIRES ON THE BEZEL', WHITE)
PRAIN = pill('EVERY COLOUR OF THE RAINBOW', MINT)
PCL = pill('USUALLY FOR LONG-TIME CLIENTS', WHITE)
NUMF = FS(230)
def stamp():
    ti = text_img([('OFF-CATALOGUE', (255, 120, 110))], osw(64, b'Bold'), shadow=False)
    w, h = ti.width + 60, ti.height + 40
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([3, 3, w - 4, h - 4], outline=(255, 120, 110, 255), width=6); im.alpha_composite(ti, (30, 20))
    return im.rotate(-12, expand=True, resample=Image.BICUBIC)
STAMP = stamp()
TOPC = text_img([('AVAILABLE NOW IN DUBAI', MINT)], osw(56, b'SemiBold'))
CARD = [text_img([('ROLEX DAYTONA ', WHITE), ('"RAINBOW"', MINT)], osw(62, b'SemiBold')),
        text_img([('126598RBOW  ·  Yellow gold  ·  Black dial  ·  40 mm', GREY)], osw(38, b'Medium')),
        pill('BRAND NEW  ·  PRICE ON REQUEST', WHITE, 42),
        text_img([('DM ME OR WHATSAPP  ·  LINK IN BIO', WHITE)], osw(42, b'SemiBold'))]
LOGO = Image.open(D + 'awc_white.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox())
LOGO_S = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width)), Image.LANCZOS)
FSER = FS(84); _cw = {}
def capword(w):
    w = w.strip(',.:;')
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
        BGS = [(0, bgload('rolex_02_round_table.jpg')), (T['gold'] - .2, bgload('rolex_06_window.jpg')), (T['walk'] - .2, bgload('rolex_03_green_chairs.jpg')),
               (T_CARD - .1, bgload('rolex_04_green_chairs_sq.jpg', .34))]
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

AVD = O + os.environ.get('AVDIR', 'av') + '/'; AVN = None; AVS = .74
def avatar(cv, t):
    global AVN
    if AVN is None: AVN = len(os.listdir(AVD))
    k = min(int(round(t * FPS)), AVN - 1)
    im = Image.open(AVD + f'{k:05d}.png').convert('RGBA'); im = im.resize((round(im.width * AVS), round(im.height * AVS)), Image.LANCZOS)
    cv.alpha_composite(im, (W - im.width - 10, 1330))
def watch(cv, key, x, y, s, a, rain=0):
    if a <= 0: return
    if rain > 0: paste(cv, L['rgl'], x, y, alpha=a * rain, scale=s * 1.05)
    paste(cv, L['gl'], x, y, alpha=a * .85, scale=s)
    paste(cv, L[key], x, y, alpha=a, scale=s)

def frame(t):
    cv = bg_at(t).convert('RGBA')
    cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 50)))
    wa = 1 - e((t - T_CARD) / .4)
    # --- rainbow watch position: centre -> left (comparison) -> centre
    split = win(t, T['gold'] - .1, T['walk'] + .2, .6, .6)
    x = lerp(540, 300, split); y = lerp(800, 800, split)
    s = lerp(lerp(.70, .76, e(t / 4)) + .06 * win(t, T['its'], T['gold'], .4, .4), .56, split)
    s = lerp(s, .72, e((t - T['walk'] - .2) / .6))
    rain = win(t, T['this'], T['walk'], .4, .5) + .6 * win(t, T['its'], T['gold'] - .1, .3, .3)
    watch(cv, 'rb', x, y, s, wa * e(t / .4), rain)
    # catalogue watch
    tb = win(t, T['gold'], T['walk'] - .1, .5, .4)
    if tb: watch(cv, 'tb', lerp(900, 780, e((t - T['gold']) / .5)), 800, .56, tb)
    if tb:
        paste(cv, TAG_TB, 780, 1190, alpha=tb * e((t - T['cat']) / .3))
        paste(cv, TAG_RB, 300, 1190, alpha=tb * e((t - T['cat'] - .2) / .3))
    # hook + search
    hk = 1 - e((t - T['but'] + .2) / .3)
    if hk > 0:
        paste(cv, HOOK[0], W / 2, 300, alpha=hk * e(t / .25), scale=.9 + .1 * e(t / .3))
        paste(cv, HOOK[1], W / 2, 400, alpha=hk * e((t - .3) / .3), scale=.9 + .1 * e((t - .3) / .3))
        sa = hk * e((t - T['search'] + .2) / .3)
        if sa:
            q = 'Daytona Rainbow'; n = int(len(q) * cl((t - T['search']) / .7))
            res = '0 RESULTS' if t >= T['nothing'] else None
            paste(cv, SITE if not res else RES0, W / 2, 1180, alpha=sa)
            paste(cv, searchbar(q[:n] + ('|' if int(t * 3) % 2 and n < len(q) else ''), None), W / 2, 1265, alpha=sa)
    # name
    na = win(t, T['its'] - .05, T['gold'] - .1, .3, .3)
    if na:
        paste(cv, NAME[0], W / 2, 330, alpha=na, scale=.92 + .08 * e((t - T['its']) / .4)); paste(cv, NAME[1], W / 2, 420, alpha=na)
        paste(cv, TAG_RB, W / 2, 1270, alpha=na)
    # sapphires
    sa = win(t, T['this'], T['walk'] - .1, .3, .3)
    if sa:
        k = cl((t - T['n36']) / .8); n = max(1, round(36 * k)) if t >= T['n36'] - .05 else 0
        if n:
            ni = text_img([(str(n), WHITE)], NUMF); paste(cv, ni, 300, 380, alpha=sa)
        paste(cv, P36, 300 + 0, 1460 - 1000 + 40, alpha=0)  # placeholder (kept off)
    # header during comparison
    ca = win(t, T['gold'] + .1, T['walk'] - .1, .3, .3)
    if ca:
        hd = text_img([('ON THE CATALOGUE', GREY)], osw(42, b'SemiBold')) if t < T['this'] - .05 else None
        if hd: paste(cv, hd, 780, 380, alpha=ca)
    pa = win(t, T['n36'], T['every'] - .05, .3, .25)
    if pa: paste(cv, P36, W / 2, 1270, alpha=pa)
    pa = win(t, T['every'], T['walk'] - .1, .3, .25)
    if pa: paste(cv, PRAIN, W / 2, 1270, alpha=pa)
    # off catalogue
    oa = win(t, T['walk'] - .05, T_CARD, .3, .3)
    if oa:
        hd = [text_img([("NO WALK-IN", WHITE)], FS(86)), text_img([("SALES", MINT)], FS(86))]
        paste(cv, hd[0], W / 2, 320, alpha=oa); paste(cv, hd[1], W / 2, 420, alpha=oa * e((t - T['walk'] - .3) / .3))
        sk = e((t - T['off']) / .25)
        if sk: paste(cv, STAMP, 740, 1080, alpha=oa * sk, scale=1.5 - .5 * sk)
        pa = e((t - T['clients']) / .3)
        if pa: paste(cv, PCL, W / 2, 1270, alpha=oa * pa)
    # end card
    k = e((t - T_CARD) / .45)
    if k > 0:
        paste(cv, TOPC, W / 2, 300, alpha=k)
        watch(cv, 'rb', W / 2, 650, .56 * (.94 + .06 * k), k, .8)
        for im, yy, d in zip(CARD, (1015, 1080, 1165, 1255), (.15, .25, .35, T['dm'] - T_CARD)):
            paste(cv, im, W / 2, yy, alpha=e((t - T_CARD - d) / .4))
    # one-word caption
    cw_ = [w for w in words if w['s'] - .02 <= t < w['e'] + .12]
    if not cw_:
        pw = [w for w in words if w['e'] <= t]
        if pw and t - pw[-1]['e'] < .25: cw_ = [pw[-1]]
    if cw_ and t < words[-1]['e'] + .3:
        ci = capword(cw_[-1]['w']); paste(cv, ci, min(330, max(90 + ci.width / 2, 330)), 1585)
    avatar(cv, t)
    paste(cv, LOGO_S, 120, 1770 + LOGO_S.height / 2)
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
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', O + '_parts.txt', '-i', O + 'avG.mp4',
                    '-map', '0:v', '-map', '1:a:0', '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-c:v', 'copy', '-t', f'{TOTAL:.2f}', OUT], check=True)
    print('done', OUT)

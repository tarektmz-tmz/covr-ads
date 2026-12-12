"""Remake engine (owner rules 11-12 Dec): his faded cut-out avatar in ONE corner, backgrounds switching, one big serif
caption word, NO music. Each reel folder holds words.txt (word\tstart\tend), voice.wav, img/*.png and scenes.py.
Usage: REEL=<dir> AVATAR=<cut-out frames dir> python3 engine.py out.mp4 [t1,t2 stills]"""
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

L = os.environ['REEL'].rstrip('/') + '/'
ASSETS = os.path.dirname(os.path.abspath(__file__)) + '/assets/'
BG = '/home/user/covr-ads/reels/backgrounds/rolex/'
W, H, FPS = 1080, 1920, 30
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
OSW = ASSETS + 'oswald.ttf'
WHITE = (255, 255, 255); MINT = (120, 230, 190); GOLD = (214, 178, 96); RED = (225, 70, 70); GREY = (170, 170, 170)
AVATAR = os.environ.get('AVATAR')            # later: path to cut-out avatar video frames (RGBA png dir)
NOAV = bool(os.environ.get('NOAVATAR'))  # voice-only reel: no avatar, no placeholder
PLACEHOLDER = AVATAR is None and not NOAV
AV_N = len(os.listdir(AVATAR)) if AVATAR and os.path.isdir(AVATAR) else 0

words = []
for ln in open(L + 'words.txt'):
    w, s, e = ln.rstrip('\n').split('\t'); words.append((w, float(s), float(e)))
DUR = words[-1][2] + float(os.environ.get('TAIL', 1.4))

def f_osw(s): return ImageFont.truetype(OSW, s)
def f_ser(s): return ImageFont.truetype(SERIF, s)

def text_img(parts, font, shadow=True, pad=16):
    """parts: [(text, colour)] on one line"""
    d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    tw = int(sum(d0.textlength(t, font=font) for t, _ in parts)); asc, desc = font.getmetrics()
    im = Image.new('RGBA', (tw + pad * 2, asc + desc + pad * 2), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh); x = pad
        for t, _ in parts: d.text((x + 3, pad + 4), t, font=font, fill=(0, 0, 0, 230)); x += d.textlength(t, font=font)
        sh = sh.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(sh)
    d = ImageDraw.Draw(im); x = pad
    for t, c in parts: d.text((x, pad), t, font=font, fill=c + (255,)); x += d.textlength(t, font=font)
    return im

def watch(name, h):
    im = Image.open(L + f'img/{name}.png').convert('RGBA'); im = im.crop(im.getbbox())
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

def glow(r, a=90):
    g = Image.new('RGBA', (r * 2, r * 2), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([0, 0, r * 2, r * 2], fill=(255, 255, 255, a))
    return g.filter(ImageFilter.GaussianBlur(r // 3))

def bg_img(path, br=.5, blur=0):
    im = Image.open(path).convert('RGB'); s = max(W * 1.12 / im.width, H * 1.12 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    im = ImageEnhance.Brightness(im).enhance(br)
    a = np.asarray(im).astype(np.float32)
    # darker bottom for the avatar + caption
    yy = np.linspace(0, 1, a.shape[0])[:, None, None]; a *= (1 - .55 * np.clip((yy - .55) / .45, 0, 1) ** 1.2)
    return a.astype(np.uint8)

def dark_bg(c1=(14, 16, 18), c2=(28, 34, 32)):
    yy = np.linspace(0, 1, int(H * 1.12))[:, None]; a = np.zeros((int(H * 1.12), int(W * 1.12), 3), np.float32)
    for i in range(3): a[..., i] = c1[i] + (c2[i] - c1[i]) * yy
    return a.astype(np.uint8)

def card(lines, w=900, fill=(0, 0, 0, 150), size=64, gap=14):
    ims = [text_img(l, f_osw(size), shadow=False) for l in lines]
    h = sum(i.height for i in ims) + gap * (len(ims) - 1) + 60
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle([0, 0, w - 1, h - 1], 28, fill=fill)
    y = 30
    for i in ims: c.alpha_composite(i, ((w - i.width) // 2, y)); y += i.height + gap
    return c

# ---------- scenes: (start, bg array, avatar side, [elements]) ; element = (img, cx, cy, t_in_abs, anim)
def T(word_idx): return words[word_idx][1]
def widx(token, after=0.0):
    for i, (w, s, e) in enumerate(words):
        if s >= after - 1e-3 and w.strip('.,:;"\'').lower() == token.lower(): return i
    raise KeyError(token)
def t(token, after=0.0): return words[widx(token, after)][1]

S = []
def scene(start, bg, side, els, kb=1): S.append(dict(start=start, bg=bg, side=side, els=els, kb=kb))

exec(open(L + 'scenes.py').read())

for i, s in enumerate(S): s['end'] = S[i + 1]['start'] if i + 1 < len(S) else DUR

# ---------- caption words (one big serif word, like the reference)
CAP = {}
def cap_img(w):
    w = w.strip(',.:;')
    if w not in CAP: CAP[w] = np.asarray(text_img([(w, WHITE)], f_ser(92), pad=24))
    return CAP[w]
logo = Image.open(ASSETS + 'awc_white.png').convert('RGBA'); logo = logo.crop(logo.getbbox())
logo = np.asarray(logo.resize((150, round(logo.height * 150 / logo.width)), Image.LANCZOS))

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def blend(fr, im, x, y, alpha=1.0):
    h, w = im.shape[:2]; x0, y0 = int(x), int(y); x1, y1 = max(0, x0), max(0, y0); x2, y2 = min(W, x0 + w), min(H, y0 + h)
    if x2 <= x1 or y2 <= y1 or alpha <= 0: return
    src = im[y1 - y0:y2 - y0, x1 - x0:x2 - x0].astype(np.float32); a = src[..., 3:4] / 255 * alpha
    fr[y1:y2, x1:x2] = fr[y1:y2, x1:x2] * (1 - a) + src[..., :3] * a

PREP = {}
def prep(el):
    k = id(el[0])
    if k not in PREP: PREP[k] = np.asarray(el[0])
    return PREP[k]

def draw_line(fr, pts, c, t0, t1, tt):
    p = ease((tt - t0) / (t1 - t0)); n = max(2, int(len(pts) * p))
    ox, oy = c[0] - 480, c[1] - 380
    P = np.array([(x + ox, y + oy) for x, y in pts[:n]], np.int32)
    cv2.polylines(fr, [P], False, MINT, 9, cv2.LINE_AA)
    if p >= 1:
        # peak dot
        k = int(np.argmin([y for _, y in pts])); cv2.circle(fr, (int(pts[k][0] + ox), int(pts[k][1] + oy)), 16, MINT, -1, cv2.LINE_AA)

def draw_bars(fr, data, c, tt):
    base = c[1] + 230; x0 = c[0] - 420
    for i, (name, v, ts) in enumerate(data):
        p = ease((tt - ts) / .6); x = x0 + i * 300; hmax = v * 62; h = int(hmax * p)
        if p <= 0: continue
        cv2.rectangle(fr, (x, base - h), (x + 240, base), GOLD, -1)
        lab = np.asarray(text_img([(f'+{v * p:.1f}%', WHITE)], f_osw(62))); blend(fr, lab, x + 120 - lab.shape[1] / 2, base - h - lab.shape[0] - 4)
        nm = np.asarray(text_img([(name, WHITE)], f_osw(46))); blend(fr, nm, x + 120 - nm.shape[1] / 2, base + 8)

# Owner rule (12 Dec): avatar stays in ONE corner for the whole video.
SIDE = os.environ.get('SIDE', 'right')
for sc in S: sc['side'] = SIDE
CAP_Y = int(os.environ.get('CAP_Y', 1070))

def placeholder(fr, side):
    x0 = 50 if side == 'left' else W - 50 - 520; y0, y1 = 1230, 1720
    ov = fr.copy(); cv2.rectangle(ov, (x0, y0), (x0 + 520, y1), (255, 255, 255), -1); fr[:] = (fr * .9 + ov * .1).astype(np.uint8)
    for y in range(y0, y1, 30): cv2.line(fr, (x0, y), (x0, y + 15), (220, 220, 220), 3); cv2.line(fr, (x0 + 520, y), (x0 + 520, y + 15), (220, 220, 220), 3)
    for x in range(x0, x0 + 520, 30): cv2.line(fr, (x, y0), (x + 15, y0), (220, 220, 220), 3); cv2.line(fr, (x, y1), (x + 15, y1), (220, 220, 220), 3)
    lab = np.asarray(text_img([('YOUR AVATAR', (230, 230, 230))], f_osw(44))); blend(fr, lab, x0 + 260 - lab.shape[1] / 2, (y0 + y1) / 2 - 30)

def frame(tt):
    sc = [s for s in S if s['start'] <= tt + 1e-6][-1]
    u = (tt - sc['start']) / max(.5, sc['end'] - sc['start'])
    bg = sc['bg']; z = 1.0 + .06 * u; bh, bw = bg.shape[:2]
    cw, chh = int(W * 1.12 / z), int(H * 1.12 / z); cx, cy = (bw - cw) // 2, (bh - chh) // 2
    fr = cv2.resize(bg[cy:cy + chh, cx:cx + cw], (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    for el in sc['els']:
        if el[0] == 'LINE':
            _, pts, c, t0, t1 = el
            if tt >= t0: draw_line(fr, pts, c, t0, t1, tt)
            continue
        if el[0] == 'BARS': draw_bars(fr, el[1], el[2], tt); continue
        img, cxx, cyy, t0, anim = el
        if tt < t0 - 1e-6: continue
        p = ease((tt - t0) / .35); im = prep(el); h, w = im.shape[:2]; dy = 0; al = p
        if anim in ('pop', 'stamp', 'grow'):
            s = (.85 + .15 * p) if anim == 'pop' else (1.6 - .6 * p if anim == 'stamp' else 1)
            if anim == 'grow':
                cut = int(h * p); sub = im[h - cut:] if cut > 0 else im[:0]
                if cut > 0: blend(fr, sub, cxx - w / 2, cyy + h / 2 - cut, 1)
                continue
            if abs(s - 1) > .01:
                im = cv2.resize(im, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_LINEAR); h, w = im.shape[:2]
        elif anim == 'rise': dy = 40 * (1 - p)
        blend(fr, im, cxx - w / 2, cyy - h / 2 + dy, al)
    # fade-in from previous scene
    if tt - sc['start'] < .18 and sc is not S[0]:
        pass
    fr = np.clip(fr, 0, 255)
    if PLACEHOLDER: placeholder(fr, sc['side'])
    elif AVATAR and os.path.isdir(AVATAR):
        k = min(int(round(tt * FPS)), AV_N - 1)
        if k >= 0:
            av = np.asarray(Image.open(f'{AVATAR}/{k:05d}.png'))
            ax = 10 if sc['side'] == 'left' else W - av.shape[1] - 10
            blend(fr, av, ax, 1790 - av.shape[0])
    # caption word
    cur = [w for w in words if w[1] - .02 <= tt < w[2] + .12]
    if not cur:
        prev = [w for w in words if w[2] <= tt]
        if prev and tt - prev[-1][2] < .25: cur = [prev[-1]]
    if cur and tt < words[-1][2] + .3:
        ci = cap_img(cur[-1][0]); blend(fr, ci, W / 2 - ci.shape[1] / 2, CAP_Y - ci.shape[0] / 2)
    lx = W / 2 - logo.shape[1] / 2 if (PLACEHOLDER or NOAV) else (W - 120 - logo.shape[1] / 2 if sc['side'] == 'left' else 120 - logo.shape[1] / 2)
    blend(fr, logo, lx, 1770)
    return fr.astype(np.uint8)

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for s in sys.argv[2].split(','):
            Image.fromarray(frame(float(s))).save(L + f'st_{s}.jpg', quality=85)
        sys.exit()
    n = int(DUR * FPS)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', L + 'voice.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                          '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-t', f'{DUR:.2f}', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 300 == 0: print(i, '/', n, flush=True)
    p.stdin.close(); p.wait(); print('done', out)

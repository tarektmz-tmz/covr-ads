"""Remake engine 2 (23 Dec): scene files, 4-core render, his cut-out in the right corner, guide end card built in.
Reel folder: words.json [[word,start,end]], voice.wav, av/*.png (optional), scenes.py.  Watch PNGs: WATCHES dir.
Usage: REEL=<dir> WATCHES=<dir> python3 engine2.py out.mp4 [t1,t2 stills]     No music. Safe zone x 90-990, y 230-1700."""
import sys, os, math, json, subprocess
import numpy as np, cv2
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
L = os.environ['REEL'].rstrip('/') + '/'; WD = os.environ['WATCHES'].rstrip('/') + '/'
HERE = os.path.dirname(os.path.abspath(__file__)); ASSETS = HERE + '/assets/'; BGD = HERE + '/../backgrounds/rolex/'
W, H, FPS = 1080, 1920, 30
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
WHITE = (255, 255, 255); MINT = (120, 230, 190); GOLD = (226, 196, 140); RED = (232, 64, 60); GREY = (205, 210, 208)
ORANGE = (245, 150, 60); YELLOW = (255, 214, 0); GREEN = (90, 210, 120); DARK = (14, 14, 12)
words = json.load(open(L + 'words.json')); LAST = words[-1][2]
AVN = len(os.listdir(L + 'av')) if os.path.isdir(L + 'av') else 0
def osw(s, w='SemiBold'):
    f = ImageFont.truetype(ASSETS + 'oswald.ttf', s); f.set_variation_by_name(w); return f
def ser(s): return ImageFont.truetype(SERIF, s)
def norm(x): return ''.join(c for c in x.lower() if c.isalnum())
def at(phrase, after=-1.0):
    p = [norm(x) for x in phrase.split()]
    for i in range(len(words) - len(p) + 1):
        if words[i][1] > after and all(norm(words[i + j][0]) == p[j] for j in range(len(p))): return words[i][1]
    raise KeyError(phrase)
def text(parts, font, maxw=900, shadow=True):
    if isinstance(parts, str): parts = [(parts, WHITE)]
    while font.getlength(''.join(p for p, _ in parts)) > maxw:
        s = font.size - 2; f2 = ImageFont.truetype(font.path, s)
        try: f2.set_variation_by_name('SemiBold')
        except Exception: pass
        font = f2
    a, d_ = font.getmetrics(); pad = 18; im = Image.new('RGBA', (int(font.getlength(''.join(p for p, _ in parts))) + pad * 2, a + d_ + pad * 2), (0, 0, 0, 0))
    def put(d, ox, oy, col=None):
        x = pad + ox
        for t, c in parts: d.text((x, pad + oy), t, font=font, fill=col or c + (255,)); x += font.getlength(t)
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); put(ImageDraw.Draw(sh), 3, 4, (0, 0, 0, 235)); im = sh.filter(ImageFilter.GaussianBlur(6))
    put(ImageDraw.Draw(im), 0, 0); return im
def pill(t, fg=WHITE, bg=DARK, line=MINT, size=44, alpha=225):
    f = osw(size); ti = text([(t, fg)], f, 820, False); im = Image.new('RGBA', (ti.width + 36, ti.height - 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([1, 1, im.width - 2, im.height - 2], im.height // 2, fill=bg + (alpha,), outline=(line + (255,)) if line else None, width=3)
    im.alpha_composite(ti, (18, -2 if ti.height - 4 < ti.height else 0) if False else (18, 0), (0, 2, ti.width, ti.height - 2)); return im
def watch(n, h):
    im = Image.open(WD + n + '.png').convert('RGBA'); im = im.crop(im.getbbox()); return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
def glow(r, a=105, c=(255, 244, 215)):
    # radial falloff that reaches zero before the image edge (no hard square)
    y, x = np.mgrid[-1:1:r * 2j, -1:1:r * 2j]; d = np.clip(1 - np.sqrt(x * x + y * y), 0, 1) ** 1.6
    return Image.fromarray(np.dstack([np.full(d.shape, v, np.uint8) for v in c] + [(d * a).astype(np.uint8)]), 'RGBA')
def outline_num(t, size=560, col=MINT, a=95):
    f = osw(size, 'Bold'); w = int(f.getlength(t)); asc, desc = f.getmetrics(); im = Image.new('RGBA', (w + 60, asc + desc), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((30, 0), t, font=f, fill=(0, 0, 0, 0), stroke_width=5, stroke_fill=col + (a,)); return im.crop(im.getbbox())
S = []; E = []
def scene(start, bg, br=.33): S.append([start, bg, br])
def el(img, x, y, t0, t1=None, anim='rise', drift=0): E.append(dict(im=np.asarray(img), x=x, y=y, t0=t0, t1=t1, a=anim, d=drift))
def show(n, x, y, h, t0, t1, drift=3): el(glow(int(h * .75)), x, y, t0, t1, 'fade'); el(watch(n, h), x, y, t0, t1, 'rise', drift)
def title(lines, y, t0, t1, gap=.25):
    for i, (p, f) in enumerate(lines):
        im = text(p, f); el(im, W / 2, y + im.height / 2, t0 + i * gap, t1); y += im.height - 30
CTX = {}
def ending(line, keyword, names, t0, avail=True):
    """availability card then guide card (rule: guide line LAST)"""
    t1 = t0 + 2.6 if names else t0
    if names: scene(t0, 'rolex_05_wave_wall.jpg', .26)
    if names: el(text([('DUBAI, UAE  ·  AVAILABLE NOW', MINT)], osw(56)), W / 2, 330, t0, t1)
    n = len(names)
    for i, a in enumerate(names): show(a, W / 2 + (i - (n - 1) / 2) * (300 if n < 4 else 220), 700, 520 if n < 4 else 400, t0 + .1 * i, t1)
    if avail and names: el(text([('BRAND NEW  ·  BOX & PAPERS', GOLD)], osw(46)), W / 2, 1030, t0 + .3, t1)
    if names: el(text('DM OR WHATSAPP  ·  LINK IN BIO', osw(44)), W / 2, 1115, t0 + .5, t1)
    scene(t1, 'rolex_05_wave_wall.jpg', .2); y = 420
    for i, s in enumerate(line): el(text([(s, WHITE)], osw(56)), W / 2, y, t1 + .15 * i); y += 84
    el(text([('ROLEX BUYING GUIDE', GOLD)], ser(84)), W / 2, y + 40, t1 + .4)
    if keyword: el(pill('COMMENT ' + keyword, DARK, YELLOW, None, 62, 255), W / 2, y + 190, t1 + .7, None, 'pop')
    el(text('LINK IN BIO', osw(44)), W / 2, y + 310, t1 + .9); CTX['total'] = t1 + 3.4; CTX['card'] = t0
exec(open(L + 'scenes.py').read())
S.sort(key=lambda s: s[0]); TOTAL = CTX['total']
for e in E:
    if e['t1'] is None: e['t1'] = next((s[0] for s in S if s[0] > e['t0'] + .05), TOTAL)
logo = Image.open(ASSETS + 'awc_white.png').convert('RGBA'); logo = logo.crop(logo.getbbox()); logo = np.asarray(logo.resize((150, round(logo.height * 150 / logo.width)), Image.LANCZOS))
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def blend(fr, im, x, y, al=1.0):
    h, w = im.shape[:2]; x0, y0 = int(round(x)), int(round(y)); x1, y1, x2, y2 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if x2 <= x1 or y2 <= y1 or al <= 0: return
    s = im[y1 - y0:y2 - y0, x1 - x0:x2 - x0].astype(np.float32); a = s[..., 3:4] / 255 * al
    fr[y1:y2, x1:x2] = fr[y1:y2, x1:x2] * (1 - a) + s[..., :3] * a
_bg = {}; _cap = {}
def bg(n, br):
    if (n, br) not in _bg:
        im = Image.open(BGD + n).convert('RGB'); s = max(W * 1.1 / im.width, H * 1.1 / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        im = im.filter(ImageFilter.GaussianBlur(3)); x = (im.width - int(W * 1.1)) // 2; y = (im.height - int(H * 1.1)) // 2
        _bg[(n, br)] = np.asarray(ImageEnhance.Brightness(im.crop((x, y, x + int(W * 1.1), y + int(H * 1.1)))).enhance(br))
    return _bg[(n, br)]
def kb(i, t):
    s = S[i]; e = S[i + 1][0] if i + 1 < len(S) else TOTAL; z = 1 + .07 * min(1, max(0, (t - s[0]) / max(2, e - s[0]))); b = bg(s[1], s[2]); h, w = b.shape[:2]
    cw, ch = w / z, h / z; M = np.float32([[W / cw, 0, -(w - cw) / 2 * W / cw], [0, H / ch, -(h - ch) / 2 * H / ch]]); return cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)
def frame(t):
    i = max([k for k, s in enumerate(S) if s[0] <= t + 1e-6] or [0]); fr = kb(i, t)
    if i and t - S[i][0] < .3: k = ease((t - S[i][0]) / .3); fr = kb(i - 1, t) * (1 - k) + fr * k
    for e in E:
        if t < e['t0'] or t >= e['t1']: continue
        p = 1 if e['a'] == 'cut' else ease((t - e['t0']) / .35); q = ease((e['t1'] - t) / .2) if e['t1'] < TOTAL and e['a'] != 'cut' else 1; im = e['im']; y = e['y'] - e['d'] * (t - e['t0'])
        if e['a'] == 'rise': y += 36 * (1 - p)
        if e['a'] in ('pop', 'stamp') and p < .995:
            s = .8 + .2 * p if e['a'] == 'pop' else 1.5 - .5 * p; im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR)
        blend(fr, im, e['x'] - im.shape[1] / 2, y - im.shape[0] / 2, p * q)
    if AVN:
        a = 1 - ease((t - LAST - .3) / .4) if t > LAST + .3 else 1   # he leaves when the voice ends
        if a > 0:
            av = np.asarray(Image.open(f"{L}av/{min(int(round(t * FPS)), AVN - 1):05d}.png").resize((560, 542), Image.BILINEAR)); blend(fr, av, W - 560 - 10, 1790 - 542, a)
    cur = [w for w in words if w[1] - .02 <= t < w[2] + .12] or [w for w in words if w[2] <= t < w[2] + .25][-1:]
    if cur:
        w = cur[-1][0].strip(',.:;?!')
        if w not in _cap: _cap[w] = np.asarray(text(w, ser(88), 420 if AVN else 860))
        c = _cap[w]; blend(fr, c, (max(90, 310 - c.shape[1] / 2) if AVN else W / 2 - c.shape[1] / 2), (1560 if AVN else 1480) - c.shape[0] / 2)
    blend(fr, logo, 45 if AVN else W / 2 - 75, 1770); return np.clip(fr, 0, 255).astype(np.uint8)
def chunk(a):
    i0, i1, p = a; cv2.setNumThreads(1)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', '-threads', '1', '-pix_fmt', 'yuv420p', p], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__ == '__main__':
    out = sys.argv[1]; print('total', round(TOTAL, 1), 'last word', LAST)
    if len(sys.argv) > 2:
        for s in sys.argv[2].split(','): Image.fromarray(frame(float(s))).save(f'{L}st_{s}.jpg', quality=88)
        sys.exit()
    n = round(TOTAL * FPS); st = math.ceil(n / 8)
    with Pool(4) as p: parts = p.map(chunk, [(k, min(n, k + st), f'{L}_p{k:05d}.mp4') for k in range(0, n, st)], chunksize=1)
    open(L + '_l.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', L + '_l.txt', '-i', L + 'voice.wav', '-map', '0:v', '-map', '1:a', '-af', 'apad', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{TOTAL:.2f}', '-movflags', '+faststart', out], check=True)
    for x in parts: os.remove(x)
    print('done', out)

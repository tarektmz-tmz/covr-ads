"""Shared engine for our faceless story reels (1080x1920, 30 fps): boutique background, header + kicker,
one-word captions, mint pills, our own line drawings, end card with store price. Timing comes from
words.txt (real voice) or, for a silent preview, from an estimate of the voice pace."""
import sys, os, re, math, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont, ImageEnhance
from scipy import ndimage as ndi
SCR = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/'
sys.path.insert(0, SCR + 'ref2')
from lib import osw, text_img, paste, Captions, glow, load_watch, price_pill, MINT, WHITE, D, ease_io
W, H, FPS = 1080, 1920, 30
INK = (236, 238, 234); GOLD = (214, 178, 96); RED = (226, 84, 72); SOFT = (205, 210, 208)
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SERIF_R = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'


def cl(x): return max(0.0, min(1.0, x))
def e(x): return ease_io(cl(x))
def lerp(a, b, k): return a + (b - a) * k
def win(t, t0, t1, fi=.3, fo=.25): return e((t - t0) / fi) * (1 - e((t - t1) / fo))


# ---------------- timing
SAY = {'100': 3, '51': 3, '60': 2, '2023': 4, '70s': 3, '$18,700': 6, '£983,000': 9, '10': 1, 'II': 1, 'CIA': 3, "CIA's": 3}
def estimate_words(script, wps=3.35):
    """silent preview: word timings estimated from text length, scaled to the usual voice pace."""
    toks = script.split(); raw = []
    for w in toks:
        core = re.sub(r'[.,!?;:]+$', '', w)
        syl = SAY.get(core) or SAY.get(w) or max(1, len(re.findall(r'[aeiouy]+', core.lower())))
        raw.append((w, .11 + .17 * syl, .38 if re.search(r'[.?!]$', w) else (.2 if w.endswith(',') else .02)))
    k = (len(toks) / wps) / sum(d + p for _, d, p in raw)
    out, t = [], .15
    for w, d, p in raw:
        out.append(dict(w=w, s=round(t, 3), e=round(t + d * k, 3))); t += (d + p) * k
    return out


def load_words(path):
    return [dict(w=a, s=float(b), e=float(c)) for a, b, c in (ln.split() for ln in open(path))]


def clean(x): return re.sub(r'[^a-z0-9\-]', '', x.lower())
def finder(words):
    def at(phrase, n=1, end=False):
        p = [clean(x) for x in phrase.split()]; k = 0
        for i in range(len(words) - len(p) + 1):
            if all(clean(words[i + j]['w']) == p[j] for j in range(len(p))):
                k += 1
                if k == n: return words[i + len(p) - 1]['e'] if end else words[i]['s']
        raise KeyError(phrase)
    return at


# ---------------- drawing helpers
def sketch(img):
    """white line drawing (RGBA) from a store photo (XDoG-style edges)."""
    a = np.asarray(img).astype(np.float32); al = a[..., 3] / 255; g = (a[..., :3].mean(2) * al + 255 * (1 - al)) / 255
    dog = ndi.gaussian_filter(g, 1.0) - .98 * ndi.gaussian_filter(g, 1.6)
    ed = np.clip(-dog * 60, 0, 1)
    gx = ndi.sobel(ndi.gaussian_filter(g, 1.2), 1); gy = ndi.sobel(ndi.gaussian_filter(g, 1.2), 0)
    m = np.clip(np.maximum(ed, np.clip(np.hypot(gx, gy) * 2.2, 0, 1) * .85), 0, 1)
    sil = ndi.binary_erosion(al > .5, iterations=2) ^ (al > .5)
    m = np.maximum(m, sil.astype(np.float32)); m = np.where(m > .18, np.clip(m * 1.4, 0, 1), 0)
    out = np.zeros(a.shape, np.uint8); out[..., :3] = INK; out[..., 3] = (m * 255).astype(np.uint8)
    return Image.fromarray(out)


def tint(img, col, alpha=1.0):
    """recolour an RGBA line image."""
    out = Image.new('RGBA', img.size, col + (0,)); out.putalpha(img.getchannel('A').point(lambda v: int(v * alpha))); return out


def reveal(img, frac):
    if frac >= 1: return img
    if frac <= 0: return None
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rectangle([0, 0, img.width, int(img.height * frac)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(25)); out = img.copy(); out.putalpha(ImageChops.multiply(img.getchannel('A'), m)); return out


def placed(cv, img, k, cx, cy, alpha=1.0, rot=0):
    if alpha <= .003: return
    im = img.resize((max(1, round(img.width * k)), max(1, round(img.height * k))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BILINEAR, expand=True)
    paste(cv, im, cx, cy, alpha=alpha)


def layer(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
def glow_comp(cv, ov, r=5):
    cv.alpha_composite(ov.filter(ImageFilter.GaussianBlur(r))); cv.alpha_composite(ov)
def A(c, a): return c + (int(255 * cl(a)),)


F_TAG = osw(40, b'SemiBold'); _tc = {}
def pill(txt, col=WHITE, edge=MINT):
    key = (txt, col, edge)
    if key not in _tc:
        ti = text_img([(txt, col)], F_TAG, shadow=False); w, h = ti.width + 56, ti.height + 30
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 210), outline=edge + (255,), width=3)
        im.alpha_composite(ti, (28, 15)); _tc[key] = im
    return _tc[key]


def stamp(txt, col=RED, size=96, rot=-12):
    ti = text_img([(txt, col)], osw(size, b'Bold'), shadow=False)
    w, h = ti.width + 60, ti.height + 40
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 5, h - 5], radius=14, outline=col + (255,), width=8)
    im.alpha_composite(ti, (30, 20)); return im.rotate(rot, resample=Image.BICUBIC, expand=True)


class Reel:
    """holds the shared look; the reel script supplies scenes(cv, t)."""
    def __init__(self, folder, words, bg_path, bg_bright, head, kicks, pills, card, photo_path, t_card, dark=150):
        self.S = folder; self.words = words; self.T_CARD = t_card
        self.T_LAST = words[-1]['e']; self.TOTAL = self.T_LAST + 3.0
        bg = Image.open(bg_path).convert('RGB').resize((W, H))
        self.BG = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(4))).enhance(bg_bright); self.dark = dark
        self.GL = glow(1300, 1300, 90)
        self.HEAD = text_img(head, osw(56, b'SemiBold')); self.KICKS = kicks
        self.KICK_IMG = {k: text_img([(k, SOFT)], osw(36, b'Medium')) for _, k in kicks}
        self.caps = Captions(words, size=86, y=1660); self.PILLS = pills
        LOGO = Image.open(D + 'awc_white.png').convert('RGBA'); LOGO = LOGO.crop(LOGO.getbbox())
        self.LOGO = LOGO.resize((380, round(LOGO.height * 380 / LOGO.width)), Image.LANCZOS)
        self.WM = Image.open(SCR + 'sky/wm.png').convert('RGBA')
        self.PHOTO = load_watch(photo_path, 760)
        name, sub, aed, usd = card
        self.CARD = [text_img(name, osw(64, b'SemiBold')), text_img([(sub, SOFT)], osw(40, b'Medium')), price_pill(aed, usd),
                     text_img([('REACH OUT  ·  DM OR WHATSAPP', WHITE)], osw(42, b'SemiBold'))]
        self.TOPC = text_img([('AVAILABLE NOW IN DUBAI', MINT)], osw(56, b'SemiBold'))
        self.scenes = None

    def bg_frame(self, t):
        z = 1.0 + .07 * (t / self.TOTAL); w, h = round(W * z), round(H * z)
        b = self.BG.resize((w, h), Image.BILINEAR); x, y = (w - W) // 2, (h - H) // 2
        return b.crop((x, y, x + W, y + H))

    def endcard(self, cv, t):
        k = e((t - self.T_CARD) / .45)
        if k <= 0: return
        paste(cv, self.GL, W / 2, 760, alpha=k); paste(cv, self.PHOTO, W / 2, 760, alpha=k, scale=.94 + .06 * k)
        paste(cv, self.TOPC, W / 2, 300, alpha=e((t - self.T_CARD - .25) / .35))
        for im, y, d in zip(self.CARD, (1225, 1300, 1400, 1510), (.15, .25, .6, 1.0)):
            paste(cv, im, W / 2, y, alpha=e((t - self.T_CARD - d) / .4))
        paste(cv, self.LOGO, W / 2, 1680, alpha=e((t - self.T_LAST - .3) / .4))

    def frame(self, t):
        cv = self.bg_frame(t).convert('RGBA')
        cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, self.dark)))
        if t < self.T_CARD + .5:
            self.scenes(cv, t)
            wa = 1 - e((t - self.T_CARD) / .4)
            for t0, t1, txt, col in self.PILLS:
                a = win(t, t0, t1, .25, .2) * wa
                if a: paste(cv, pill(txt, col), W / 2, 1450, alpha=a, scale=.92 + .08 * e((t - t0) / .25))
        ha = 1 - e((t - self.T_CARD + .2) / .3)
        paste(cv, self.HEAD, W / 2, 205, alpha=ha)
        cur = [k_ for s, k_ in self.KICKS if t >= s - .05][-1]; s0 = [s for s, k_ in self.KICKS if k_ == cur][0]
        paste(cv, self.KICK_IMG[cur], W / 2, 272, alpha=ha * e((t - s0 + .05) / .25))
        if t < self.T_CARD - .1: self.caps.draw(cv, t)
        self.endcard(cv, t)
        paste(cv, self.WM, W / 2, 1735 + self.WM.height / 2, alpha=1 - e((t - self.T_LAST - .2) / .4))
        return cv.convert('RGB')


R = None; INIT = None
def _init():
    global R
    R = INIT()


def _chunk(args):
    i0, i1, path = args
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(R.frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return path


def run(init_fn, out, only=None, audio=None):
    global INIT, R
    INIT = init_fn
    if only:
        R = init_fn()
        for s in only.split(','): R.frame(float(s)).save(R.S + f'st_{s}.jpg', quality=88)
        return
    R0 = init_fn(); n = round(R0.TOTAL * FPS); K = 4; step = math.ceil(n / K); S = R0.S
    jobs = [(k * step, min(n, (k + 1) * step), S + f'_part{k}.mp4') for k in range(K)]
    with Pool(K, initializer=_init) as p: parts = p.map(_chunk, jobs)
    open(S + '_parts.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', S + '_parts.txt']
    if audio: cmd += ['-i', audio, '-map', '0:v', '-map', '1:a', '-c:a', 'aac']
    else: cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:a', 'aac']
    subprocess.run(cmd + ['-c:v', 'copy', '-t', f'{R0.TOTAL:.2f}', out], check=True)
    print('done', out, round(R0.TOTAL, 2))

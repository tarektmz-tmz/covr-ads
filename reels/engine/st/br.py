"""'Below retail' split-screen reel (no voice): top = Rolex website photo + price counter, bottom = our photo + our
price counter that stops below retail, then BELOW RETAIL stamp + saving. Sound effects only (synthesised).
Usage: python3 br.py config.json out.mp4 [stills t1,t2]
config: {model, ref, rolex_img, rolex_price, our_img, our_price, our_bg, demo}"""
import sys, os, json, math, subprocess, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story import cl, e, lerp, W, H, FPS, SCR, MINT, WHITE, RED, GOLD, osw, text_img, paste, load_watch, stamp, placed, glow
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

C = json.load(open(sys.argv[1])); OUT = sys.argv[2]; S = os.path.dirname(os.path.abspath(OUT)) + '/'
INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; INTER_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
HALF = H // 2; TOTAL = 10.5
REDP = (236, 72, 62); GRN = (58, 214, 118)
T_TOP = (.35, 2.6); T_BOT = (3.0, 6.2); T_STAMP = 6.6; T_SAVE = (7.3, 8.5); T_END = 8.9


def fi(p, s): return ImageFont.truetype(p, s)


def cover(img, w, h):
    k = max(w / img.width, h / img.height); im = img.resize((round(img.width * k), round(img.height * k)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2; return im.crop((x, y, x + w, y + h))


def half_img(path, bg, top):
    """a full photo (jpg) fills the half; a cut-out watch (png with alpha) is placed on bg."""
    im = Image.open(path)
    if im.mode == 'RGBA' and im.getchannel('A').getextrema()[0] < 250:
        if bg == 'studio':
            a = np.linspace(0, 1, HALF)[:, None, None]; c = np.array((246, 244, 240)) * (1 - a) + np.array((214, 210, 202)) * a
            base = Image.fromarray(np.repeat(c, W, 1).astype(np.uint8)).convert('RGBA')
        else:
            b = Image.open(bg).convert('RGB'); b = cover(b, W, HALF).filter(ImageFilter.GaussianBlur(5))
            base = ImageEnhance.Brightness(b).enhance(.55).convert('RGBA')
            g = glow(700, 700, 80); paste(base, g, W / 2, 505, alpha=.8)
        wt = load_watch(path, int(HALF * (.52 if top else .34))); paste(base, wt, W / 2, HALF * .67 if top else 518); return base
    return cover(im.convert('RGBA'), W, HALF)


def label_img(year, val, col):
    f = fi(INTER_B, 58); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    a = f'{year}  '; b = f"{C.get('cur', 'AED ')}{val:,}"; wa, wb = d0.textlength(a, font=f), d0.textlength(b, font=f)
    im = Image.new('RGBA', (int(wa + wb) + 20, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for dx, dy in ((3, 4),): d.text((dx, dy), a + b, font=f, fill=(0, 0, 0, 170))
    d.text((0, 0), a, font=f, fill=WHITE); d.text((wa, 0), b, font=f, fill=col); return im


def setup():
    g = {}
    g['top'] = half_img(C['rolex_img'], 'studio', True)
    g['bot'] = half_img(C['our_img'], C.get('our_bg'), False)
    from story import D
    lg = Image.open(D + 'awc_white.png').convert('RGBA'); lg = lg.crop(lg.getbbox()); g['logo'] = lg.resize((130, round(lg.height * 130 / lg.width)), Image.LANCZOS)
    save = C['rolex_price'] - C['our_price']
    pct = int(save * 100 // C['rolex_price'])
    g['pct'] = text_img([(f'{pct}% LESS', GRN), (C.get('than', ' THAN RETAIL'), WHITE)], osw(68, b'Bold'))
    g['save_pre'] = text_img([('YOU SAVE ', WHITE)], osw(62, b'Bold')); g['save_n'] = {}
    g['model'] = text_img([(C['model'], (24, 24, 24))], osw(56, b'SemiBold'), shadow=False); g['ref'] = text_img([(C['ref'], (90, 90, 90))], osw(34, b'Medium'), shadow=False)
    g['sub'] = text_img([(C['sub'], (220, 224, 222))], fi(INTER_S, 36)) if C.get('sub') else None
    g['cta'] = text_img([('REACH OUT  ·  DM OR WHATSAPP', WHITE)], osw(38, b'SemiBold'))
    g['demo'] = text_img([('DEMO · SAMPLE PRICES', RED)], osw(34, b'Bold')) if C.get('demo') else None
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); g['lt_w0'] = d0.textlength(C.get('top_label', 'ROLEX WEBSITE') + '  ', font=fi(INTER_B, 58))
    return g


G = None
def frame(t):
    cv = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    z = 1 + .03 * t / TOTAL; top = G['top'].resize((round(W * z), round(HALF * z))); cv.alpha_composite(top.crop(((top.width - W) // 2, 0, (top.width - W) // 2 + W, HALF)))
    bz = 1 + .03 * t / TOTAL; bot = G['bot'].resize((round(W * bz), round(HALF * bz))); cv.alpha_composite(bot.crop(((bot.width - W) // 2, bot.height - HALF, (bot.width - W) // 2 + W, bot.height)), (0, HALF))
    d = ImageDraw.Draw(cv); d.rectangle([0, HALF - 3, W, HALF + 3], fill=(18, 18, 18))
    sh = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); a = np.linspace(0, 170, 130).astype(np.uint8)
    grad = Image.fromarray(np.concatenate([a, a[::-1]])[:, None].repeat(W, 1), 'L'); sh.putalpha(grad); cv.alpha_composite(sh, (0, HALF - 130))
    # counters
    vt = int(C['rolex_price'] * e((t - T_TOP[0]) / (T_TOP[1] - T_TOP[0]))) if t > T_TOP[0] else 0
    vb = int(C['our_price'] * e((t - T_BOT[0]) / (T_BOT[1] - T_BOT[0]))) if t > T_BOT[0] else 0
    vt = round(vt, -2) if vt < C['rolex_price'] else vt; vb = round(vb, -2) if vb < C['our_price'] else vb
    lt = label_img(C.get('top_label', 'ROLEX WEBSITE'), vt, REDP); paste(cv, lt, 100 + lt.width / 2, HALF - 70)
    if t > T_STAMP - .35:   # red strike through the retail price
        k = e((t - T_STAMP + .35) / .3); x0 = 100 + G['lt_w0']; x1 = 100 + lt.width - 20
        ImageDraw.Draw(cv).line([x0 - 6, HALF - 68, x0 - 6 + (x1 - x0 + 12) * k, HALF - 68], fill=REDP, width=7)
    lb = label_img(C.get('bot_label', 'OUR PRICE'), vb, GRN); paste(cv, lb, 100 + lb.width / 2, HALF + 62)
    if G['sub'] is not None and t > T_BOT[1]: paste(cv, G['sub'], 100 + G['sub'].width / 2, HALF + 122, alpha=e((t - T_BOT[1]) / .3))
    paste(cv, G['model'], W / 2, 270, alpha=e((t - .1) / .4)); paste(cv, G['ref'], W / 2, 330, alpha=e((t - .25) / .4))
    if t > T_STAMP: q = e((t - T_STAMP) / .25); paste(cv, G['pct'], W / 2, HALF + 200, alpha=q, scale=1.3 - .3 * q)
    if t > T_SAVE[0]:   # savings count up, one after the other
        sv = C['rolex_price'] - C['our_price']; v = int(sv * e((t - T_SAVE[0]) / (T_SAVE[1] - T_SAVE[0]))); v = round(v, -2) if v < sv else v
        if v not in G['save_n']: G['save_n'][v] = text_img([(f"{C.get('cur', 'AED ')}{v:,}", GRN)], osw(62, b'Bold'))
        n = G['save_n'][v]; pw = G['save_pre'].width + text_img([(f"{C.get('cur', 'AED ')}{sv:,}", GRN)], osw(62, b'Bold')).width if 'sw' not in G else G['sw']; G['sw'] = pw
        a = e((t - T_SAVE[0]) / .3); x0 = W / 2 - pw / 2
        paste(cv, G['save_pre'], x0 + G['save_pre'].width / 2, HALF + 285, alpha=a); paste(cv, n, x0 + G['save_pre'].width + n.width / 2, HALF + 285, alpha=a)
    if t > T_END:
        k = e((t - T_END) / .4); paste(cv, G['cta'], W / 2, 1676, alpha=k); paste(cv, G['logo'], 990 - G['logo'].width / 2, HALF + 80, alpha=k)
    if G['demo']: paste(cv, G['demo'], W / 2, 200)
    return cv.convert('RGB')


# ---------------- sound effects (our own, synthesised)
SR = 44100; rng = np.random.default_rng(3)
def band(x, lo, hi):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); f[(fr < lo) | (fr > hi)] = 0; return np.fft.irfft(f, len(x))
def nz(x): return x / (np.abs(x).max() + 1e-9)
def tone(f, d, dec): t = np.arange(int(SR * d)) / SR; return np.sin(2 * np.pi * f * t) * np.exp(-t / dec)
def whoosh(d=.45): n = int(SR * d); return nz(band(rng.standard_normal(n), 300, 4000) * np.sin(np.pi * np.linspace(0, 1, n)) ** 2)
def thud():
    n = int(SR * .4); t = np.arange(n) / SR
    return nz(np.sin(2 * np.pi * (90 - 40 * t) * t) * np.exp(-t / .08) + .6 * band(rng.standard_normal(n), 200, 2500) * np.exp(-t / .015))
def kaching():
    n = int(SR * 1.3); t = np.arange(n) / SR; x = band(rng.standard_normal(n), 1000, 6000) * np.exp(-t / .02) * .5
    for f, a in ((2093, 1), (2637, .7), (3136, .6), (4186, .4)):
        s = int(SR * .07); x[s:] += a * np.sin(2 * np.pi * f * t[:n - s]) * np.exp(-t[:n - s] / .4)
    return nz(x)
def chime():
    n = int(SR * 1.4); t = np.arange(n) / SR; x = np.zeros(n)
    for i, f in enumerate((1568, 2093, 2637, 3136)):
        s = int(SR * .07 * i); x[s:] += np.sin(2 * np.pi * f * t[:n - s]) * np.exp(-t[:n - s] / .45)
    return nz(x)
def riser(d):
    n = int(SR * d); t = np.arange(n) / SR; f = 200 + 900 * (t / d) ** 2
    return nz(np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / d) ** 1.5 * .5 + band(rng.standard_normal(n), 2000, 9000) * (t / d) ** 2 * .3)


def impact():
    n = int(SR * 1.6); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * (58 - 18 * t) * t) * np.exp(-t / .45) + .35 * band(rng.standard_normal(n), 60, 700) * np.exp(-t / .12)
    return nz(x * np.minimum(1, t / .004))


def audio(path):
    out = np.zeros(int(SR * TOTAL), np.float32)
    def add(s, t, v):
        i = int(SR * t); m = min(len(s), len(out) - i)
        if m > 0: out[i:i + m] += v * s[:m]
    for (a, b), base in ((T_TOP, 900), (T_BOT, 1100), (T_SAVE, 1300)):   # counter ticks, faster in the middle (follow the easing)
        t = a
        while t < b:
            p = (t - a) / (b - a); add(tone(base + 500 * p, .03, .006), t, .22); t += .045 + .09 * (1 - math.sin(math.pi * p))
    add(impact(), T_STAMP, .5)
    out *= .95 / np.abs(out).max()
    w = wave.open(path, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()


if __name__ == '__main__':
    G = setup()
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','): frame(float(s)).save(S + f'br_{s}.jpg', quality=88)
        sys.exit()
    wav = S + '_br.wav'; audio(wav)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                           '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', OUT)

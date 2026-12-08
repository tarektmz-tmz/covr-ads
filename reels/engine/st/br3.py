"""v3 (simple, 10 s): 'Below retail' split-screen reel (no voice): top = Rolex website photo + price counter, bottom = our photo + our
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
HALF = H // 2; TOTAL = 10.0
REDP = (236, 72, 62); GRN = (58, 214, 118)
T_TL, T_TP = .6, (.9, 2.6); T_BL, T_BP = 3.0, (3.3, 5.0); T_CUT = 5.35; T_SAVE = (5.85, 6.9); T_END = 7.9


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
        wt = load_watch(path, int(HALF * (.38 if top else .31))); paste(base, wt, W / 2, 540 if top else 415); return base
    return cover(im.convert('RGBA'), W, HALF)


DARK = (26, 26, 26); RED_T = (206, 34, 34)


def setup():
    g = {}
    g['top'] = half_img(C['rolex_img'], 'studio', True)
    g['bot'] = half_img(C['our_img'], C.get('our_bg'), False)
    from story import D
    lg = Image.open(D + 'awc_white.png').convert('RGBA'); lg = lg.crop(lg.getbbox()); g['logo'] = lg.resize((120, round(lg.height * 120 / lg.width)), Image.LANCZOS)
    cur = C.get('cur', 'AED '); save = C['rolex_price'] - C['our_price']
    g['model'] = text_img([(C['model'], DARK)], osw(64, b'Bold'), shadow=False)
    g['msub'] = text_img([(C['title_sub'], (95, 95, 95))], osw(36, b'Medium'), shadow=False)
    g['tl'] = text_img([(C['top_label'], (70, 70, 70))], osw(44, b'SemiBold'), shadow=False)
    g['tp'] = text_img([(f"{cur}{C['rolex_price']:,}", DARK)], osw(104, b'Bold'), shadow=False)
    g['bl'] = text_img([(C['bot_label'], WHITE)], osw(44, b'SemiBold'))
    g['bp'] = text_img([(f"{cur}{C['our_price']:,}", GRN)], osw(110, b'Bold'))
    g['save_pre'] = text_img([('YOU SAVE ', WHITE)], osw(76, b'Bold')); g['save_full'] = text_img([(f'{cur}{save:,}', GRN)], osw(76, b'Bold')).width
    g['cta'] = text_img([(C['cta'], (235, 235, 235))], osw(38, b'Medium'))
    g['cache'] = {}
    return g


def num(key, v, col, size, sh):
    k = (key, v)
    if k not in G['cache']: G['cache'][k] = text_img([(f"{C.get('cur', 'AED ')}{v:,}", col)], osw(size, b'Bold'), shadow=sh)
    return G['cache'][k]


def count(t, a, b, v0, v1):
    p = e((t - a) / (b - a)); v = int(v0 + (v1 - v0) * p); return v1 if p >= 1 else round(v, -2)


def left(cv, img, full_w, y, alpha=1.0, scale=1.0):   # left-anchored so the number doesn't wobble while it counts
    paste(cv, img, W / 2 - full_w / 2 + img.width / 2, y, alpha=alpha, scale=scale)


def slam(cv, img, x, y, t0, t):
    if t < t0: return
    q = e((t - t0) / .22); paste(cv, img, x, y, alpha=q, scale=1.18 - .18 * q)


G = None
def frame(t):
    cv = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    z = 1 + .025 * t / TOTAL; top = G['top'].resize((round(W * z), round(HALF * z))); cv.alpha_composite(top.crop(((top.width - W) // 2, 0, (top.width - W) // 2 + W, HALF)))
    bot = G['bot'].resize((round(W * z), round(HALF * z))); cv.alpha_composite(bot.crop(((bot.width - W) // 2, bot.height - HALF, (bot.width - W) // 2 + W, bot.height)), (0, HALF))
    ImageDraw.Draw(cv).rectangle([0, HALF - 3, W, HALF + 3], fill=(18, 18, 18))
    paste(cv, G['model'], W / 2, 262, alpha=e((t - .05) / .35)); paste(cv, G['msub'], W / 2, 322, alpha=e((t - .25) / .35))
    if t > T_TL: paste(cv, G['tl'], W / 2, 790, alpha=e((t - T_TL) / .3))
    R, O = C['rolex_price'], C['our_price']
    if t > T_TP[0]:
        v = count(t, *T_TP, 0, R); land = e((t - T_TP[1]) / .18) if t > T_TP[1] else 0
        left(cv, num('t', v, RED_T, 104, False), G['tp'].width, 868, alpha=e((t - T_TP[0]) / .15), scale=1 + .06 * math.sin(math.pi * land))
    if t > T_CUT:   # red line through the boutique price
        k = e((t - T_CUT) / .22); x0 = W / 2 - G['tp'].width / 2 - 10; x1 = W / 2 + G['tp'].width / 2 + 10
        ImageDraw.Draw(cv).line([x0, 872, x0 + (x1 - x0) * k, 872], fill=DARK, width=9)
    if t > T_BL: paste(cv, G['bl'], W / 2, 1032, alpha=e((t - T_BL) / .3))
    if t > T_BP[0]:   # starts at the boutique price and counts DOWN to ours
        v = count(t, *T_BP, R, O); land = e((t - T_BP[1]) / .18) if t > T_BP[1] else 0
        left(cv, num('b', v, GRN, 110, True), G['bp'].width, 1112, alpha=e((t - T_BP[0]) / .15), scale=1 + .07 * math.sin(math.pi * land))
    if t > T_SAVE[0]:
        v = count(t, *T_SAVE, 0, R - O); a = e((t - T_SAVE[0]) / .2)
        pre = G['save_pre']; n = num('s', v, GRN, 76, True); fw = pre.width + G['save_full']
        x0 = W / 2 - fw / 2; paste(cv, pre, x0 + pre.width / 2, 1592, alpha=a); paste(cv, n, x0 + pre.width + n.width / 2, 1592, alpha=a)
    if t > T_END:
        k = e((t - T_END) / .4); paste(cv, G['cta'], W / 2, 1668, alpha=k); paste(cv, G['logo'], 930, 1375, alpha=k)
    return cv.convert('RGB')


# ---------------- sound (our own, synthesised; realistic: clock ticks, cinematic hits, reverb, no melodies)
from scipy.signal import fftconvolve
SR = 44100; rng = np.random.default_rng(7)
def band(x, lo, hi):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); f[(fr < lo) | (fr > hi)] = 0; return np.fft.irfft(f, len(x))
def nz(x): return x / (np.abs(x).max() + 1e-9)
def tt(d): return np.arange(int(SR * d)) / SR


def tick(hi):     # mechanical clock tick: sharp click + small metal body ring
    t = tt(.09); n = len(t)
    click = band(rng.standard_normal(n), 2500 if hi else 1800, 9000) * np.exp(-t / .0025)
    body = sum(a * np.sin(2 * np.pi * f * t) for f, a in (((3150, 1), (4720, .5)) if hi else ((2650, 1), (3980, .5)))) * np.exp(-t / .012)
    return nz(click + .35 * body)


def billcount(d):   # banknote counter: motor whirr + fast paper flicks (~28/s), spin-up and spin-down
    t = tt(d); n = len(t); x = np.zeros(n)
    env = np.minimum(1, t / .12) * np.minimum(1, (d - t) / .15)
    hum = sum(a * np.sin(2 * np.pi * f * t + r) for f, a, r in ((118, 1, 0), (236, .5, 1), (354, .25, 2), (590, .12, 3)))
    x += .18 * hum * (1 + .2 * rng.standard_normal(n).cumsum() / np.sqrt(np.arange(1, n + 1)))
    x += .25 * band(rng.standard_normal(n), 200, 1200)
    fl = band(rng.standard_normal(int(SR * .03)), 1400, 9000) + .6 * band(rng.standard_normal(int(SR * .03)), 250, 900); fe = np.exp(-tt(.03) / .005)
    tp = .02
    while tp < d - .03:
        i = int(SR * tp); m = min(len(fl), n - i); x[i:i + m] += (1.0 + .3 * rng.random()) * (fl * fe)[:m]
        tp += 1 / 34 * (1 + .1 * (rng.random() - .5))
    return nz(x * env)


def drawer():   # cash-drawer / stack landing: dull wooden-metal clunk + short paper slap
    t = tt(.35); n = len(t)
    clunk = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((160, 1), (410, .5), (930, .25))) * np.exp(-t / .05)
    slap = band(rng.standard_normal(n), 500, 6000) * np.exp(-t / .012)
    return nz(clunk + .8 * slap)


def hit(big=False):   # cinematic impact: sub drop + punch + low noise body
    d = 2.4 if big else 1.4; t = tt(d); n = len(t)
    f = 48 + 70 * np.exp(-t / .05); sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (.7 if big else .38))
    punch = band(rng.standard_normal(n), 40, 2200) * np.exp(-t / .03)
    body = band(rng.standard_normal(n), 30, 400) * np.exp(-t / (.35 if big else .18))
    x = np.tanh(1.8 * (sub + .45 * punch + .5 * body)); return nz(x * np.minimum(1, t / .002))


def swipe(d=.32):   # fast blade-like swish for the line through the price
    t = tt(d); n = len(t); env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 3
    return nz(band(rng.standard_normal(n), 1500, 11000) * env + .3 * band(rng.standard_normal(n), 300, 1500) * env)


def suck(d=.7):   # reverse-reverb swell into the big hit
    t = tt(d); n = len(t); return nz(band(rng.standard_normal(n), 200, 6000) * (t / d) ** 3)


def air(d=.9):   # soft wind whoosh
    t = tt(d); n = len(t); return nz(band(rng.standard_normal(n), 250, 3500) * np.sin(np.pi * t / d) ** 2)


def drone(d):   # low tension bed
    t = tt(d); x = .6 * np.sin(2 * np.pi * 55 * t) + .35 * np.sin(2 * np.pi * 82.4 * t + .5) + .2 * np.sin(2 * np.pi * 110.3 * t)
    x *= 1 + .15 * np.sin(2 * np.pi * .7 * t); return x / 1.2


def ir(sec, seed):
    r = np.random.default_rng(seed); t = tt(sec); x = band(r.standard_normal(len(t)), 150, 6000) * np.exp(-t / (sec / 5.5))
    x[:int(SR * .012)] = 0; return x / np.sqrt((x ** 2).sum())


STYLE = os.environ.get('STYLE', 'money')


def coin(f=None, bright=1.0):   # one coin hitting coins/metal: inharmonic partials + click
    f = f or rng.uniform(2600, 4800); t = tt(.35); n = len(t); x = np.zeros(n)
    for r, a, dec in ((1, 1, .05), (2.76, .6, .03), (5.40, .35, .02), (8.93, .2 * bright, .012)):
        x += a * np.sin(2 * np.pi * f * r * t + rng.random() * 6) * np.exp(-t / (dec * rng.uniform(.7, 1.4)))
    x += .5 * band(rng.standard_normal(n), 3000, 12000) * np.exp(-t / .002)
    return nz(x)


def coins(d, rate0, rate1, bright=1.0):   # a pour of coins, density from rate0 to rate1 per second
    t0 = 0; n = int(SR * (d + .4)); x = np.zeros(n)
    while t0 < d:
        p = t0 / d; c = coin(bright=bright) * rng.uniform(.35, 1) * (1 - .6 * p); i = int(SR * t0); m = min(len(c), n - i); x[i:i + m] += c[:m]
        t0 += rng.exponential(1 / (rate0 + (rate1 - rate0) * p))
    return nz(x)


def riffle(d=.55):   # thumb riffling through a stack of notes
    t = tt(d); n = len(t); x = np.zeros(n); fl = band(rng.standard_normal(int(SR * .025)), 1200, 8000) * np.exp(-tt(.025) / .005)
    tp = 0
    while tp < d - .03:
        i = int(SR * tp); x[i:i + len(fl)] += rng.uniform(.6, 1) * fl; tp += rng.uniform(.012, .022)
    return nz(x * np.sin(np.pi * t / d) ** .5)


def bell(f, d=.16):   # casino credit-meter bell blip
    t = tt(d); x = sum(a * np.sin(2 * np.pi * f * r * t) for r, a in ((1, 1), (2.01, .45), (3.02, .2), (4.17, .1)))
    return nz(x * np.exp(-t / .05) * np.minimum(1, t / .001))


def rack(d):   # credits racking up: fast rising bell arpeggio
    n = int(SR * (d + .2)); x = np.zeros(n); notes = (1047, 1319, 1568, 2093, 1568, 1319); t0 = 0; k = 0
    while t0 < d:
        p = t0 / d; b = bell(notes[k % 6] * (1 + .25 * p)); i = int(SR * t0); m = min(len(b), n - i); x[i:i + m] += b[:m]
        k += 1; t0 += .05 + .05 * p ** 2
    return nz(x)


def reelstop():   # slot reel stopping: mechanical thunk + latch click
    t = tt(.3); n = len(t)
    return nz(np.sin(2 * np.pi * (140 - 60 * t) * t) * np.exp(-t / .06) + .7 * band(rng.standard_normal(n), 1500, 9000) * np.exp(-t / .004))


def alarm(d=1.3):   # jackpot bell: electric bell trill
    t = tt(d); n = len(t); x = np.zeros(n); b = bell(2350, .09) + .6 * bell(3140, .09); tp = 0
    while tp < d - .1:
        i = int(SR * tp); x[i:i + len(b)] += b; tp += 1 / 22
    return nz(x * np.minimum(1, (d - t) / .3))


def audio(path):
    n = int(SR * TOTAL); dry = np.zeros(n); fx = np.zeros(n)
    def add(buf, s, t, v):
        i = int(SR * t); m = min(len(s), n - i)
        if m > 0: buf[i:i + m] += v * s[:m]
    if STYLE == 'casino':
        for (a, b) in (T_TP, T_BP, T_SAVE): add(dry, rack(b - a), a, .4)
        for tl in (T_TP[1], T_BP[1]): add(dry, reelstop(), tl, .6)
        add(dry, alarm(), T_SAVE[1] + .05, .32)
    else:
        for (a, b) in (T_TP, T_BP, T_SAVE): add(dry, billcount(b - a + .05), a - .05, .6)
        for tl in (T_TP[1], T_BP[1], T_SAVE[1]): add(dry, drawer(), tl + .02, .35)
    # money at the very end: a riffle of notes, then coins pouring
    add(dry, riffle(), T_END - .1, .45)
    add(dry, coins(1.3, 45, 8, 1.0 if STYLE == 'casino' else .6), T_END + .45, .42)
    dr = drone(TOTAL); env = np.minimum(1, tt(TOTAL) / 1.5) * np.clip((T_SAVE[1] - tt(TOTAL)) / .2, 0, 1)
    dry += .10 * dr * env
    add(fx, hit(), T_TP[1], .75); add(fx, hit(), T_BP[1], .85)
    add(fx, swipe(), T_CUT - .05, .45)
    add(fx, suck(), T_SAVE[1] - .7, .3); add(fx, hit(True), T_SAVE[1], 1.0)
    L = dry + fx + .32 * fftconvolve(fx + .3 * dry, ir(2.2, 1))[:n]
    R = dry + fx + .32 * fftconvolve(fx + .3 * dry, ir(2.2, 2))[:n]
    st = np.stack([L, R], 1); st = np.tanh(1.3 * st / np.abs(st).max()); st *= .93 / np.abs(st).max()
    fade = np.minimum(1, (TOTAL - tt(TOTAL)) / .4)[:, None]; st *= fade
    w = wave.open(path, 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()


if __name__ == '__main__':
    G = setup()
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','): frame(float(s)).save(S + f'br3_{s}.jpg', quality=88)
        sys.exit()
    wav = S + f'_br3_{STYLE}.wav'; audio(wav)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                           '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', OUT)

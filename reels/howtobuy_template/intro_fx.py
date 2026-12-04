"""Animated title-card variants for the 'how to buy' video. MODE=A|B|C. Writes a silent INTRO-second clip."""
import os, sys, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import band
from band import W, H, FPS, BASE, logo, sh, XB, BLK, SB_, DARK, MODEL, NICK, REF, WATCH, INTRO
from lib import load_watch, ease_out, ease_io

MODE = os.environ.get('MODE', 'A')
OUT = sys.argv[1]
GOLD = (150, 120, 60)
# word times from the voice (title starts at 0.15 s)
T_5, T_BUY, T_MODEL, T_NICK = 0.15, 0.55, 1.01, 1.23

f1 = ImageFont.truetype(XB, 50); f2 = ImageFont.truetype(BLK, 88); f3 = ImageFont.truetype(SB_, 30)
big = load_watch(WATCH, 1500)          # high-res for zooms
base_h = 640


def txt(s, font, fill):
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    l, t, r, b = d.textbbox((0, 0), s, font=font)
    im = Image.new('RGBA', (r - l + 20, b - t + 30), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - l, 10 - t), s, font=font, fill=fill)
    return im


L1a = txt('5 STEPS', f1, GOLD); L1b = txt('TO BUY YOUR', f1, GOLD)
L1 = txt('5 STEPS TO BUY YOUR', f1, GOLD)
L2 = txt(MODEL, f2, DARK); L3 = txt(NICK, f2, DARK); L4 = txt(REF, f3, (110, 110, 110))


def put(cv, im, cx, y, a=1.0, s=1.0, dy=0):
    if a <= 0: return
    if s != 1: im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BILINEAR)
    if a < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    cv.alpha_composite(im, (int(cx - im.width / 2), int(y + dy - (im.height - im.height / s * 1) / 2 if s != 1 else y + dy)))


def watch_at(h):
    return big.resize((round(big.width * h / big.height), round(h)), Image.LANCZOS if h < 900 else Image.BILINEAR)


def sweep(wi, p):
    """gold light sweep across the watch, p 0..1"""
    if not (0 < p < 1): return wi
    band_ = Image.new('L', wi.size, 0); d = ImageDraw.Draw(band_)
    x = -wi.width * 0.6 + p * wi.width * 2.2; w = wi.width * 0.22
    d.polygon([(x, 0), (x + w, 0), (x + w - wi.height * 0.35, wi.height), (x - wi.height * 0.35, wi.height)], fill=150)
    band_ = band_.filter(ImageFilter.GaussianBlur(25))
    m = Image.composite(band_, Image.new('L', wi.size, 0), wi.getchannel('A'))
    hl = Image.new('RGBA', wi.size, (255, 240, 210, 0)); hl.putalpha(m)
    out = wi.copy(); out.alpha_composite(hl); return out


def text_block(cv, t, style):
    if style == 'pop':   # word-by-word pop, synced to the voice
        k = ease_out((t - T_5 + .05) / .22); put(cv, L1a, W / 2 - L1b.width / 2 - 14, 205, k, dy=(1 - k) * 30) if False else None
        # first line builds in two parts
        x0 = W / 2 - L1.width / 2
        ka = ease_out((t - T_5 + .05) / .22); kb = ease_out((t - T_BUY + .05) / .22)
        if ka > 0:
            im = L1a.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * ka)))
            cv.alpha_composite(im, (int(x0), int(205 + (1 - ka) * 25)))
        if kb > 0:
            im = L1b.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * kb)))
            cv.alpha_composite(im, (int(x0 + L1a.width - 8), int(205 + (1 - kb) * 25)))
        for im, t0, y in ((L2, T_MODEL, 272), (L3, T_NICK, 378)):
            k = ease_out((t - t0 + .04) / .25)
            if k > 0:
                s = 1.35 - .35 * k
                j = im.resize((round(im.width * s), round(im.height * s)), Image.BILINEAR)
                j.putalpha(j.getchannel('A').point(lambda v: int(v * min(1, k * 1.5))))
                cv.alpha_composite(j, (int(W / 2 - j.width / 2), int(y + im.height / 2 - j.height / 2)))
        k = ease_out((t - 1.6) / .3)
        if k > 0:
            im = L4.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * k))); cv.alpha_composite(im, (int(W / 2 - L4.width / 2), 492))
    elif style == 'slide':  # lines slide in from the sides
        for im, t0, y, side in ((L1, T_5, 205, -1), (L2, T_MODEL, 272, 1), (L3, T_NICK, 378, -1), (L4, 1.6, 492, 1)):
            k = ease_out((t - t0 + .04) / .3)
            if k > 0:
                j = im.copy(); j.putalpha(j.getchannel('A').point(lambda v: int(v * k)))
                cv.alpha_composite(j, (int(W / 2 - im.width / 2 + side * (1 - k) * 260), y))


def frame(t):
    cv = BASE.copy()
    cv.alpha_composite(logo, ((W - logo.width) // 2, 70))
    if MODE == 'A':
        # watch rises in, slow push, light sweep; words pop with the voice
        k = ease_out(t / .55)
        h = base_h * (0.94 + 0.06 * k + 0.04 * t / INTRO)
        wi = sweep(watch_at(h), (t - 1.25) / .75)
        sy = 1270 + (1 - k) * 220
        sha = sh.copy(); sha.putalpha(sha.getchannel('A').point(lambda v: int(v * k)))
        cv.alpha_composite(sha, ((W - sha.width) // 2, 1230))
        a = wi.copy(); a.putalpha(a.getchannel('A').point(lambda v: int(v * min(1, k * 1.4))))
        cv.alpha_composite(a, (int((W - wi.width) / 2), int(sy - wi.height)))
        text_block(cv, t, 'pop')
    elif MODE == 'B':
        # starts on a dial close-up, pulls back to the full watch at "Rolex Day-Date"
        p = ease_io((t - 0.55) / 0.75)           # 0 = close-up, 1 = full
        h = 2350 * (1 - p) + base_h * p
        wi = watch_at(h)
        cy_full = 1270 - base_h / 2
        cy = (H * 0.5) * (1 - p) + cy_full * p
        wx = W / 2 - wi.width / 2; wy = cy - wi.height / 2
        if p > 0.6:
            sha = sh.copy(); sha.putalpha(sha.getchannel('A').point(lambda v: int(v * (p - .6) / .4))); cv.alpha_composite(sha, ((W - sha.width) // 2, 1230))
        cv.alpha_composite(wi, (int(wx), int(wy)))
        if p < 1:  # darken the close-up a touch so the first words read
            ov = Image.new('RGBA', (W, H), (246, 242, 235, int(150 * (1 - p))));
            if p > 0.55: ov.putalpha(0)
        # "5 STEPS TO BUY YOUR" sits over the close-up on a soft pill, then moves up to its place
        k1 = ease_out((t - T_5) / .25)
        if k1 > 0:
            pill = Image.new('RGBA', (L1.width + 50, L1.height + 10), (0, 0, 0, 0))
            ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], radius=pill.height // 2, fill=(246, 242, 235, int(235 * min(1, max(0, (1 - p) / 0.2)))))
            pill.alpha_composite(L1, (25, 5))
            y = 560 * (1 - p) + 205 * p
            j = pill.copy(); j.putalpha(j.getchannel('A').point(lambda v: int(v * k1)))
            cv.alpha_composite(j, (int(W / 2 - pill.width / 2), int(y - 5)))
        for im, t0, y in ((L2, T_MODEL + .2, 272), (L3, T_NICK + .2, 378), (L4, 1.7, 492)):
            k = ease_out((t - t0) / .28)
            if k > 0:
                j = im.copy(); j.putalpha(j.getchannel('A').point(lambda v: int(v * k)))
                cv.alpha_composite(j, (int(W / 2 - im.width / 2), int(y + (1 - k) * 30)))
    elif MODE == 'C':
        # quick 3-shot montage on the words (dial, bezel, bracelet), then the full watch slams in
        shots = [(0.0, 0.55, (0.50, 0.50), 2.6), (0.55, 1.0, (0.50, 0.30), 2.2), (1.0, 1.25, (0.50, 0.85), 2.0)]
        done = False
        for s0, s1, (fx, fy), z in shots:
            if s0 <= t < s1:
                q = (t - s0) / (s1 - s0)
                h = base_h * z * (1 + 0.08 * q)
                wi = watch_at(h)
                wx = W / 2 - fx * wi.width; wy = H * 0.52 - fy * wi.height
                cv.alpha_composite(wi, (int(wx), int(wy)))
                done = True
        if not done:
            k = ease_out((t - 1.25) / .3)
            h = base_h * (1.25 - .25 * k)
            wi = sweep(watch_at(h), (t - 1.6) / .7)
            cv.alpha_composite(sh, ((W - sh.width) // 2, 1230))
            cv.alpha_composite(wi, (int((W - wi.width) / 2), int(1270 - wi.height + (h - base_h) * .5)))
        # white flash on each cut
        for c in (0.55, 1.0, 1.25):
            if c <= t < c + .1:
                fl = Image.new('RGBA', (W, H), (255, 255, 255, int(170 * (1 - (t - c) / .1)))); cv.alpha_composite(fl)
        if t < 1.25:   # words in a dark band over the close-ups
            bar = Image.new('RGBA', (W, 150), (12, 12, 14, 200)); cv.alpha_composite(bar, (0, 180))
            word = '5 STEPS' if t < T_BUY else ('TO BUY YOUR' if t < T_MODEL else 'ROLEX')
            im = txt(word, ImageFont.truetype(BLK, 84), (255, 255, 255))
            cv.alpha_composite(im, (int(W / 2 - im.width / 2), 180 + (150 - im.height) // 2))
            cv.alpha_composite(logo, ((W - logo.width) // 2, 40)) if False else None
        else:
            text_block(cv, t - 0.0, 'slide') if t >= 1.25 else None
    return cv.convert('RGB')


if os.environ.get('STILL'):
    frame(float(os.environ['STILL'])).save(OUT); sys.exit()
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
for i in range(round(INTRO * FPS)):
    ff.stdin.write(frame(i / FPS).tobytes())
ff.stdin.close(); ff.wait()

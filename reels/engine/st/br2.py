"""'Below retail' v2: cinematic single-hero style. Dark boutique + spotlight, light sweep over the watch,
retail price counts up then gets slashed and splits, our price counts DOWN to the real price, rotating SAVE badge.
Usage: python3 br2.py config.json out.mp4 [stills t1,t2]   (same config as br.py)"""
import sys, os, json, math, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story import cl, e, lerp, W, H, FPS, MINT, WHITE, osw, text_img, paste, load_watch, glow, D
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
import br as B0  # sound helpers only
C = json.load(open(sys.argv[1])); OUT = sys.argv[2]; S = os.path.dirname(os.path.abspath(OUT)) + '/'
GOLD = (226, 190, 120); GOLD2 = (255, 226, 160); RED = (232, 64, 56); GRN = (70, 222, 130)
TOTAL = 11.0
T_REV = (.0, 1.3); T_RET = (1.5, 3.2); T_CUT = 3.55; T_OUR = (4.1, 5.9); T_BADGE = 6.25; T_CTA = 7.2
RET, OUR = C['rolex_price'], C['our_price']; SAVE = RET - OUR; PCT = int(SAVE * 100 // RET)
rng = np.random.default_rng(7)
DUST = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), rng.uniform(.2, .7), rng.uniform(-8, 8), rng.uniform(-30, -8)) for _ in range(70)]

def num_img(v, size, col, prefix='AED '):
    return text_img([(prefix, (col[0] * 7 // 10, col[1] * 7 // 10, col[2] * 7 // 10)), (f'{v:,}', col)], osw(size, b'Bold'))

def fade_low(im):
    a = np.asarray(im.getchannel('A')).astype(np.float32); h = a.shape[0]
    k = np.clip((np.arange(h) - h * .80) / (h * .2), 0, 1)[:, None]
    im = im.copy(); im.putalpha(Image.fromarray((a * (1 - k)).astype(np.uint8))); return im

def setup():
    g = {}
    bg = Image.open(C['our_bg']).convert('RGB').resize((W, H)).filter(ImageFilter.GaussianBlur(9))
    g['bg'] = ImageEnhance.Brightness(bg).enhance(.32).convert('RGBA')
    v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse([-300, 150, W + 300, H - 150], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(260)); dark = Image.new('RGBA', (W, H), (0, 0, 0, 235)); dark.putalpha(Image.eval(v, lambda x: 235 - x * 235 // 255))
    g['vig'] = dark
    g['spot'] = glow(1100, 1100, 120)
    g['watch'] = fade_low(load_watch(C['our_img'], 780))
    a = np.asarray(g['watch'].getchannel('A')).astype(np.float32) / 255; g['wa'] = a
    g['title'] = text_img([(C['model'], WHITE)], osw(70, b'Bold'))
    g['sub'] = text_img([(C['ref'].upper(), (200, 200, 196))], osw(32, b'Medium'))
    g['lab_ret'] = text_img([('ROLEX RETAIL PRICE', (210, 210, 206))], osw(38, b'SemiBold'))
    g['lab_our'] = text_img([('OUR PRICE', GOLD)], osw(44, b'Bold'))
    g['cta'] = text_img([('AVAILABLE NOW IN DUBAI', WHITE)], osw(50, b'Bold'))
    g['cta2'] = text_img([('DM OR WHATSAPP  ·  LINK IN BIO', (200, 200, 196))], osw(36, b'Medium'))
    g['new'] = text_img([('BRAND NEW  ·  BOX & PAPERS', (200, 200, 196))], osw(32, b'Medium'))
    lg = Image.open(D + 'awc_white.png').convert('RGBA'); lg = lg.crop(lg.getbbox()); g['logo'] = lg.resize((140, round(lg.height * 140 / lg.width)), Image.LANCZOS)
    g['retfull'] = num_img(RET, 112, WHITE)
    g['badge'] = badge()
    g['cache'] = {}
    return g

def badge(R=170):
    s = 3; im = Image.new('RGBA', (2 * R * s, 2 * R * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = R * s
    d.ellipse([0, 0, 2 * c - 1, 2 * c - 1], fill=(22, 18, 12, 240), outline=GOLD + (255,), width=5 * s)
    d.ellipse([22 * s, 22 * s, 2 * c - 22 * s, 2 * c - 22 * s], outline=GOLD + (140,), width=2 * s)
    f = osw(25 * s, b'SemiBold'); txt = '  BELOW RETAIL  ·  BELOW RETAIL  ·  BELOW RETAIL  ·'
    n = len(txt); r = c - 46 * s
    for i, ch in enumerate(txt):
        ang = 2 * math.pi * i / n - math.pi / 2
        ci = Image.new('RGBA', (40 * s, 40 * s), (0, 0, 0, 0)); ImageDraw.Draw(ci).text((20 * s, 20 * s), ch, font=f, fill=GOLD, anchor='mm')
        ci = ci.rotate(-math.degrees(ang) - 90, resample=Image.BICUBIC)
        im.alpha_composite(ci, (int(c + r * math.cos(ang) - 20 * s), int(c + r * math.sin(ang) - 20 * s)))
    ring = im.resize((2 * R, 2 * R), Image.LANCZOS)
    core = Image.new('RGBA', (2 * R, 2 * R), (0, 0, 0, 0))
    t1 = text_img([('SAVE', WHITE)], osw(40, b'Bold'), shadow=False); t2 = text_img([(f'AED {SAVE:,}', GRN)], osw(42, b'Bold'), shadow=False)
    t3 = text_img([(f'{PCT}% LESS', GOLD2)], osw(30, b'SemiBold'), shadow=False)
    for t, y in ((t1, R - 62), (t2, R - 8), (t3, R + 50)): core.alpha_composite(t, (R - t.width // 2, y - t.height // 2))
    return ring, core

def sweep(t):
    """diagonal light band across the watch, masked by its alpha."""
    wt = G['watch']; k = (t - .5) / 1.1
    if not (0 < k < 1) and not (0 < (t - 6.4) / 1.0 < 1): return wt
    if not (0 < k < 1): k = (t - 6.4) / 1.0
    h, w = G['wa'].shape; yy, xx = np.mgrid[:h, :w]
    pos = lerp(-.4, 1.4, k) * (w + h); band = np.exp(-((xx + yy * .6 - pos) / 70.0) ** 2) * .55
    m = (band * G['wa'] * 255).astype(np.uint8)
    hl = Image.new('RGBA', wt.size, (255, 246, 228, 0)); hl.putalpha(Image.fromarray(m))
    out = wt.copy(); out.alpha_composite(hl); return out

G = None
def frame(t):
    cv = G['bg'].copy()
    z = 1.04 + .05 * t / TOTAL; b = cv.resize((round(W * z), round(H * z))); cv = b.crop(((b.width - W) // 2, (b.height - H) // 2, (b.width - W) // 2 + W, (b.height - H) // 2 + H))
    rv = e((t - T_REV[0]) / (T_REV[1] - T_REV[0]))
    paste(cv, G['spot'], W / 2, 700, alpha=rv * (.85 + .15 * math.sin(t * 1.3)))
    for x, y, r, a, vx, vy in DUST:   # floating dust in the spotlight
        px, py = (x + vx * t) % W, (y + vy * t) % H
        dd = math.hypot(px - W / 2, py - 700) / 700; al = int(255 * a * rv * max(0, 1 - dd))
        if al > 6: ImageDraw.Draw(cv).ellipse([px - r, py - r, px + r, py + r], fill=(255, 240, 210, al))
    cv.alpha_composite(G['vig'])
    # watch: rises in, slow push, light sweeps
    wz = .9 + .1 * rv + .04 * t / TOTAL; wy = 700 + 60 * (1 - rv)
    w = sweep(t); paste(cv, w, W / 2, wy, alpha=rv, scale=wz)
    # reflection
    ref = w.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, w.width, 200)); ra = Image.linear_gradient('L').resize((w.width, 200)).point(lambda v: int((255 - v) * .18))
    ref.putalpha(Image.composite(ra, Image.new('L', ra.size, 0), ref.getchannel('A'))); paste(cv, ref, W / 2, wy + 390 * wz + 100, alpha=rv, scale=wz)
    # title
    ta = e((t - .4) / .6); paste(cv, G['title'], W / 2, 250, alpha=ta, scale=1.06 - .06 * ta); paste(cv, G['sub'], W / 2, 320, alpha=e((t - .7) / .5))
    # retail price: counts up, then slashed and split
    Y1 = 1300
    if t > T_RET[0] - .2:
        la = e((t - T_RET[0] + .2) / .3)
        if t < T_CUT:
            v = int(RET * e((t - T_RET[0]) / (T_RET[1] - T_RET[0]))); v = RET if v >= RET * .999 else round(v, -2)
            key = ('r', v)
            if key not in G['cache']: G['cache'] = {key: num_img(v, 112, WHITE)}
            paste(cv, G['lab_ret'], W / 2, Y1 - 85, alpha=la); paste(cv, G['cache'][key], W / 2, Y1, alpha=la)
        else:
            k = e((t - T_CUT) / .55); im = G['retfull']; hh = im.height // 2
            top, bot = im.crop((0, 0, im.width, hh)), im.crop((0, hh, im.width, im.height))
            small = 1 - .55 * e((t - T_CUT - .25) / .5); ya = Y1 - 125 * e((t - T_CUT - .25) / .5)
            fade = .55 + .45 * (1 - e((t - T_CUT - .25) / .5))
            paste(cv, G['lab_ret'], W / 2, ya - 85 * small, alpha=fade * (1 - e((t - T_CUT - .1) / .4)), scale=max(.6, small))
            paste(cv, top, W / 2 - 26 * k * small, ya - hh / 2 * small - 8 * k, alpha=fade, scale=small)
            paste(cv, bot, W / 2 + 26 * k * small, ya + hh / 2 * small + 8 * k, alpha=fade, scale=small)
            sl = e((t - T_CUT) / .18); x0, x1 = W / 2 - im.width / 2 * small - 20, W / 2 + im.width / 2 * small + 20
            d = ImageDraw.Draw(cv); d.line([x0, ya + 30 * small, x0 + (x1 - x0) * sl, ya - 30 * small], fill=RED, width=int(9 * max(small, .6)))
            if t < T_CUT + .25: cv.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(110 * (1 - (t - T_CUT) / .25)))))
    # our price counts DOWN from retail to ours
    if t > T_OUR[0] - .25:
        la = e((t - T_OUR[0] + .25) / .3)
        v = int(lerp(RET, OUR, e((t - T_OUR[0]) / (T_OUR[1] - T_OUR[0])))); v = OUR if v <= OUR * 1.0005 else round(v, -2)
        key = ('o', v)
        if key not in G['cache']: G['cache'] = {k_: v_ for k_, v_ in G['cache'].items() if k_[0] != 'o'}; G['cache'][key] = num_img(v, 132, GOLD2)
        pop = 1 + .12 * math.exp(-max(0, t - T_OUR[1]) * 6) * (t > T_OUR[1])
        paste(cv, G['lab_our'], W / 2, 1262, alpha=la); paste(cv, G['cache'][key], W / 2, 1352, alpha=la, scale=pop)
        paste(cv, G['new'], W / 2, 1445, alpha=e((t - T_OUR[1]) / .4))
    # rotating badge
    if t > T_BADGE:
        k = e((t - T_BADGE) / .35); ring, core = G['badge']
        rr = ring.rotate(-(t - T_BADGE) * 28, resample=Image.BICUBIC)
        sc = (1.6 - .6 * k) * .72; bx, by = 850, 470
        if t < T_BADGE + .6:   # shockwave
            q = (t - T_BADGE) / .6; d = ImageDraw.Draw(cv); r = 120 + 220 * q
            d.ellipse([bx - r, by - r, bx + r, by + r], outline=GOLD + (int(200 * (1 - q)),), width=4)
        paste(cv, rr, bx, by, alpha=k, scale=sc); paste(cv, core, bx, by, alpha=k, scale=sc)
    if t > T_CTA:
        k = e((t - T_CTA) / .45); paste(cv, G['cta'], W / 2, 1530, alpha=k); paste(cv, G['cta2'], W / 2, 1588, alpha=k)
        paste(cv, G['logo'], W / 2, 1655, alpha=e((t - T_CTA - .3) / .45))
    return cv.convert('RGB')

def audio(path):
    import wave
    SR = B0.SR; out = np.zeros(int(SR * TOTAL), np.float32)
    def add(s, t, v):
        i = int(SR * t); m = min(len(s), len(out) - i)
        if m > 0: out[i:i + m] += v * s[:m]
    add(B0.whoosh(.9), .15, .35)
    for (a, b_), base in ((T_RET, 900), (T_OUR, 1300)):
        t = a
        while t < b_:
            p = (t - a) / (b_ - a); add(B0.tone(base + 400 * p, .03, .006), t, .2); t += .045 + .09 * (1 - math.sin(math.pi * p))
    add(B0.whoosh(.25), T_CUT - .05, .5); add(B0.impact(), T_CUT, .45); add(B0.impact(), T_BADGE, .5); add(B0.chime(), T_BADGE + .05, .3)
    out *= .95 / np.abs(out).max()
    w = wave.open(path, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()

if __name__ == '__main__':
    G = setup()
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','): frame(float(s)).save(S + f'br2_{s}.jpg', quality=88)
        sys.exit()
    wav = S + '_br2.wav'; audio(wav)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                           '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done', OUT)

"""Box & papers reel: Rolex Datejust 41 126334 green ombre Jubilee (store photo, AED 74,500).
Same look as the Sky-Dweller / Royal Oak reels: the real watch stays on screen the whole video; Tarek's own photos
(box with card, card front, card back, wax seal tag, wooden hang tag) are animated around it.
Usage: python3 djbox.py out.mp4 [stills|-] [audio]      (words from st/djbox/words.txt if present, else estimated)"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story import *

S = SCR + 'st/djbox/'; os.makedirs(S, exist_ok=True)
P = SCR + 'dj41b/img/'
SCRIPT = ("Lose this Rolex's box, and it sells for about 400 dollars less. But lose this little warranty card, and the watch can drop 40 to 50 percent. "
          "The store fills it in when the watch is sold new, with its own serial number. Rolex issues it only once. If it's lost, it can't be replaced. "
          "Your five-year warranty only counts with that card, and after those five years, it's still the proof the watch was sold new. "
          "So keep everything that came with your watch together, inside the box: the warranty card, the booklets and the green tag. "
          "At Advance Watch Co, every watch is brand new, with the full box, new papers and tags. "
          "Like this Datejust 41 with the green ombré dial, 74,500 dirhams.")
SAY.update({'400': 3, '40': 2, '50': 2, '41': 3, '74,500': 7, 'five-year': 3})
words = load_words(S + 'words.txt') if os.path.exists(S + 'words.txt') else estimate_words(SCRIPT)
at = finder(words)
T = dict(box=at('Lose this'), d400=at('about 400'), but=at('But lose'), card=at('little warranty'), drop=at('can drop'),
         store=at('The store'), serial=at('own serial'), once=at('Rolex issues'), lost=at("If it's lost,"), repl=at("can't be replaced."),
         wty=at('Your five-year'), after=at('and after'), proof=at('the proof'), keep=at('So keep'), inside=at('inside the box:'),
         wc=at('the warranty card,'), book=at('the booklets'), tag=at('the green tag.'), adv=at('At Advance'), brand=at('brand new,'),
         full=at('the full box,'), papers=at('new papers'), like=at('Like this'), price=at('74,500 dirhams.'))
END = words[-1]['e']
RED_UI = (232, 72, 62)
Y0 = 450                                    # headline line
WX, WY = 540, 1000                          # watch home position

# ------------------------------------------------------------------ camera for the watch (scale = height / 1000 px)
KEYS = [(0, 0, dict(x=WX, y=WY + 30, s=.60, a=1)),
        (0.05, 4.0, dict(s=.66, y=WY)),
        (T['store'] - .25, .6, dict(x=290, y=1040, s=.46)),
        (T['once'] - .25, .6, dict(x=WX, y=WY, s=.62)),
        (T['wty'] - .25, .6, dict(x=WX, y=930, s=.56)),
        (T['keep'] - .25, .6, dict(x=WX, y=760, s=.40)),
        (T['adv'] - .25, .6, dict(x=WX, y=960, s=.58)),
        (T['like'] - .3, .45, dict(a=0))]
def cam(t):
    cur = dict(KEYS[0][2])
    for t0, dur, ch in KEYS:
        if t < t0: break
        k = e((t - t0) / dur) if dur > 0 else 1.0
        cur = {kk: (lerp(cur[kk], ch[kk], k) if kk in ch else cur[kk]) for kk in cur}
    return cur


_tc = {}
def T_(parts, size=150, w=b'Bold', shadow=True):
    key = (tuple(parts), size, w, shadow)
    if key not in _tc: _tc[key] = text_img(list(parts), osw(size, w), shadow=shadow)
    return _tc[key]


def chip(txt, col=MINT, size=46, tick=True):
    key = ('chip', txt, col, size, tick)
    if key not in _tc:
        im = T_([(txt, WHITE)], size, b'SemiBold', False); h = im.height + 36; off = 62 if tick else 0; w = im.width + 60 + off
        box = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(box)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 215), outline=col + (255,), width=3)
        if tick: d.line([(28, h / 2), (40, h / 2 + 12), (60, h / 2 - 14)], fill=col + (255,), width=7, joint='curve')
        box.alpha_composite(im, (30 + off, (h - im.height) // 2)); _tc[key] = box
    return _tc[key]


def shadowed(im, r=18, op=150):
    """photo cut-out with a soft drop shadow so it sits on the scene."""
    pad = r * 3; out = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').point(lambda v: v * op // 255))
    out.alpha_composite(sh, (pad + r // 2, pad + r)); out = out.filter(ImageFilter.GaussianBlur(r)); out.alpha_composite(im, (pad, pad)); return out


def photo(name, w, br=1.0):
    im = Image.open(P + name + '.png').convert('RGBA'); im = im.crop(im.getbbox())
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    if br != 1.0:
        r = ImageEnhance.Brightness(im.convert('RGB')).enhance(br).convert('RGBA'); r.putalpha(im.getchannel('A')); im = r
    return shadowed(im)


def ring(cv, x, y, rx, ry, a, col=MINT, w=6):
    if a <= 0: return
    ov = layer(); ImageDraw.Draw(ov).rounded_rectangle([x - rx, y - ry, x + rx, y + ry], radius=min(rx, ry), outline=A(col, a), width=w); glow_comp(cv, ov, 6)


def fly(t, t0, dur=.45):
    """0 -> 1 with a little overshoot (for items flying in)."""
    k = cl((t - t0) / dur)
    if k <= 0: return 0.0
    return 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2 if k < 1 else 1.0


class BoxReel(Reel):
    def init2(self):
        self.WATCH = load_watch(P + 'dj.png', 1000)
        self.BOXC = photo('box_card', 640); self.BOXC_BIG = photo('box_card', 760)
        self.CARD_F = photo('card_front_straight', 560); self.CARD_FS = photo('card_front_straight', 240)
        self.CARD_B = photo('card_back', 720); self.CARD_BS = photo('card_back', 300)
        self.BOOK = photo('holder2', 230, 1.25); self.SEAL = photo('seal', 170, 1.2); self.WOOD = photo('woodtag', 240, 1.9); self.WOOD7 = photo('woodtag', 260, 1.9)
        self.LOGO2 = self.LOGO.resize((330, round(self.LOGO.height * 330 / self.LOGO.width)), Image.LANCZOS)
        y = np.arange(H, dtype=np.float32)[:, None]; sa = .80 * np.clip((640 - y) / 460, 0, 1) + .6 * np.clip((y - 1500) / 300, 0, 1)
        sc = np.zeros((H, W, 4), np.uint8); sc[..., 3] = (np.repeat(sa, W, 1) * 255).astype(np.uint8); self.SCRIM = Image.fromarray(sc)

    def frame(self, t):
        cv = self.bg_frame(t).convert('RGBA'); cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, self.dark)))
        c = cam(t)
        if c['a'] > .003:
            paste(cv, self.GL, c['x'], c['y'], alpha=.8 * c['a'], scale=c['s'] * .9)
            paste(cv, self.WATCH, c['x'], c['y'], alpha=c['a'], scale=c['s'])
        cv.alpha_composite(self.SCRIM)
        if t < T['like'] + .3: self.overlays(cv, t, c)
        ha = 1 - e((t - T['like'] + .2) / .3)
        paste(cv, self.HEAD, W / 2, 205, alpha=ha)
        cur = [k_ for s, k_ in self.KICKS if t >= s - .05][-1]; s0 = [s for s, k_ in self.KICKS if k_ == cur][0]
        paste(cv, self.KICK_IMG[cur], W / 2, 272, alpha=ha * e((t - s0 + .05) / .25))
        if t < T['like'] - .1: self.caps.draw(cv, t)
        self.endcard(cv, t)
        paste(cv, self.WM, W / 2, 1735 + self.WM.height / 2, alpha=1 - e((t - END - .2) / .4))
        return cv.convert('RGB')

    def overlays(self, cv, t, c):
        # 1 the box: -$400
        a = win(t, 0, T['but'] - .15, .25, .25)
        if a > 0:
            k = fly(t, .15, .5); paste(cv, self.BOXC, 540, 1390 + 260 * (1 - k), alpha=a * cl(k * 1.5))
            if t < T['d400']:
                paste(cv, T_([('LOSE THE ', WHITE), ('BOX', MINT)], 120), W / 2, Y0, alpha=a)
            else:
                n = round(400 * (1 - (1 - cl((t - T['d400']) / .6)) ** 3))
                paste(cv, T_([(f'−${n}', RED_UI)], 170), W / 2, Y0 - 10, alpha=a)
                paste(cv, T_([('WITHOUT THE BOX', SOFT)], 48, b'SemiBold'), W / 2, Y0 + 100, alpha=a * e((t - T['d400'] - .2) / .3))
        # 2 the warranty card: value -40-50 %
        a = win(t, T['but'] - .05, T['store'] - .2, .25, .25)
        if a > 0:
            k = fly(t, T['card'] - .1, .5)
            paste(cv, self.CARD_F, 540 + 600 * (1 - k), 1400, alpha=a * cl(k * 1.5))
            if t < T['drop']:
                paste(cv, T_([('LOSE THE ', WHITE), ('CARD', MINT)], 120), W / 2, Y0, alpha=a)
            else:
                q = e((t - T['drop']) / .9)
                paste(cv, T_([('UP TO ', WHITE), ('−50%', RED_UI)], 150), W / 2, Y0 - 10, alpha=a)
                paste(cv, T_([('OF THE WATCH VALUE  ·  40–50%', SOFT)], 46, b'SemiBold'), W / 2, Y0 + 95, alpha=a * e((t - T['drop'] - .2) / .3))
                # value meter beside the watch
                ov = layer(); d = ImageDraw.Draw(ov); x0, y0, x1, y1 = 905, 690, 965, 1250
                d.rounded_rectangle([x0, y0, x1, y1], radius=30, outline=A(WHITE, a * .8), width=4)
                lvl = 1 - .5 * q; top = y1 - (y1 - y0 - 12) * lvl
                d.rounded_rectangle([x0 + 8, top, x1 - 8, y1 - 8], radius=22, fill=A(MINT if q < .4 else RED_UI, a))
                cv.alpha_composite(ov)
                paste(cv, T_([('VALUE', WHITE)], 38, b'SemiBold'), 935, 650, alpha=a)
                paste(cv, T_([(f'{round(100 * lvl)}%', RED_UI if q > .4 else WHITE)], 44, b'Bold'), 935, 1295, alpha=a)
        # 3 card back: own serial number, filled in by the retailer
        a = win(t, T['store'] - .1, T['once'] - .2, .3, .25)
        if a > 0:
            k = fly(t, T['store'] - .05, .5); cx, cy = 690, 1000
            paste(cv, self.CARD_B, cx + 200 * (1 - k), cy, alpha=a * cl(k * 1.5), scale=.62 + .02 * k)
            paste(cv, T_([('ITS OWN ', WHITE), ('SERIAL', MINT)], 120), W / 2, Y0, alpha=a)
            paste(cv, T_([('FILLED IN BY THE RETAILER', SOFT)], 46, b'SemiBold'), W / 2, Y0 + 95, alpha=a * e((t - T['store'] - .3) / .3))
            # serial row on the card (card_back 720 px wide, scaled .64): rows at ~43-58 % height, 45-88 % width
            sw, sh_ = 720 * .64, 440 * .64
            ring(cv, cx - sw / 2 + sw * .665, cy - sh_ / 2 + sh_ * .52 + 4, sw * .23, 44, a * e((t - T['serial']) / .3))
        # 4 issued once, can't be replaced
        a = win(t, T['once'] - .1, T['wty'] - .2, .3, .25)
        if a > 0:
            k = fly(t, T['once'], .5)
            paste(cv, self.CARD_B, 540, 1420 + 200 * (1 - k), alpha=a * cl(k * 1.5), scale=.7)
            if t < T['lost']:
                paste(cv, T_([('ISSUED ', WHITE), ('ONCE', MINT)], 130), W / 2, Y0, alpha=a)
                paste(cv, T_([('BY ROLEX  ·  ', SOFT), ('1×', MINT)], 52, b'SemiBold'), W / 2, Y0 + 100, alpha=a * e((t - T['once'] - .3) / .3))
            else:
                paste(cv, T_([('IF IT’S ', WHITE), ('LOST', RED_UI)], 130), W / 2, Y0, alpha=a)
            q = a * e((t - T['repl']) / .2)
            if q > 0: paste(cv, stamp("CAN'T BE REPLACED", RED_UI, 70, -8), 540, 1410, alpha=q, scale=1.25 - .25 * q)
        # 5 five-year warranty, then still the proof it was sold new
        a = win(t, T['wty'] - .1, T['keep'] - .2, .3, .25)
        if a > 0:
            paste(cv, T_([('5-YEAR ', MINT), ('WARRANTY', WHITE)], 110), W / 2, Y0, alpha=a)
            paste(cv, T_([('ONLY WITH THE CARD', SOFT)], 46, b'SemiBold'), W / 2, Y0 + 95, alpha=a * e((t - T['wty'] - .4) / .3))
            ov = layer(); d = ImageDraw.Draw(ov); y = 1360; xa, xb, xc = 150, 650, 930
            p = e((t - T['wty'] - .2) / max(.6, T['after'] - T['wty'] - .2)); p2 = e((t - T['after']) / .8)
            d.rounded_rectangle([xa, y - 9, xc, y + 9], radius=9, fill=A((70, 74, 72), a))
            d.rounded_rectangle([xa, y - 9, lerp(xa, xb, p), y + 9], radius=9, fill=A(MINT, a))
            if p2 > 0: d.rounded_rectangle([xb, y - 9, lerp(xb, xc, p2), y + 9], radius=9, fill=A(GOLD, a))
            for x in (xa, xb, xc): d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=A(WHITE, a))
            cv.alpha_composite(ov)
            for x, lab in ((xa, 'PURCHASE'), (xb, '+5 YEARS'), (xc, 'AFTER')):
                paste(cv, T_([(lab, SOFT)], 36, b'SemiBold'), min(max(x, 160), 920), y + 50, alpha=a)
            mx = lerp(xa, xb, p) if p2 <= 0 else lerp(xb, xc, p2)
            paste(cv, self.CARD_FS, mx, y - 95, alpha=a)
            q = a * e((t - T['proof']) / .3)
            if q > 0: paste(cv, chip('STILL THE PROOF IT WAS SOLD NEW', GOLD, 44), W / 2, 1515, alpha=q, scale=.92 + .08 * q)
        # 6 keep it all together, inside the box
        a = win(t, T['keep'] - .1, T['adv'] - .2, .3, .25)
        if a > 0:
            paste(cv, T_([('KEEP IT ', WHITE), ('ALL TOGETHER', MINT)], 104), W / 2, Y0, alpha=a)
            paste(cv, T_([('INSIDE THE BOX', SOFT)], 50, b'SemiBold'), W / 2, Y0 + 92, alpha=a * e((t - T['inside']) / .3))
            k = fly(t, T['keep'], .5); paste(cv, self.BOXC_BIG, 540, 1140 + 200 * (1 - k), alpha=a * cl(k * 1.5))
            for img, t0, x, sx, lab in ((self.CARD_FS, T['wc'], 235, -300, 'WARRANTY CARD'), (self.BOOK, T['book'], 520, 540, 'BOOKLETS'),
                                        (self.SEAL, T['tag'] - .1, 720, 1300, None), (self.WOOD, T['tag'] + .05, 865, 1400, None)):
                k = fly(t, t0, .45)
                if k <= 0: continue
                if img is not None: paste(cv, img, lerp(sx, x, k), 1430, alpha=a * cl(k * 1.5))
                if lab: paste(cv, chip(lab, MINT, 28), x, 1540, alpha=a * cl(k * 1.5))
            q = a * e((t - T['tag'] - .2) / .3)
            if q > 0: paste(cv, chip('GREEN TAGS', MINT, 28), 835, 1540, alpha=q)
        # 7 Advance Watch Co: brand new, full box, new papers & tags
        a = win(t, T['adv'] - .1, T['like'] - .1, .3, .25)
        if a > 0:
            paste(cv, self.LOGO2, W / 2, Y0 - 10, alpha=a, scale=.94 + .06 * a)
            paste(cv, self.SEAL, 205, 1150, alpha=a * e((t - T['adv'] - .3) / .3))
            paste(cv, self.WOOD7, 870, 1150, alpha=a * e((t - T['adv'] - .4) / .3))
            for txt, t0, y in (('BRAND NEW', T['brand'], 1330), ('FULL BOX', T['full'], 1430), ('NEW PAPERS & TAGS', T['papers'], 1530)):
                q = a * e((t - t0) / .3)
                if q > 0: paste(cv, chip(txt, MINT, 44), W / 2, y + 20 * (1 - q), alpha=q)


R_ = None
def init_all():
    global R_
    if R_ is not None: return R_
    r = BoxReel(S, words, '/home/user/covr-ads/reels/backgrounds/rolex/rolex_01_wave_counter.jpg', .6,
                [('ROLEX ', WHITE), ('DATEJUST 41', MINT)], [(0, 'BOX & PAPERS')], [],
                ([('ROLEX ', WHITE), ('DATEJUST 41', MINT), (' 126334', WHITE)], 'Green ombré dial · Jubilee bracelet', '74,500', '20,286'),
                P + 'dj.png', T['like'], dark=150)
    r.init2(); R_ = r; return r


if __name__ == '__main__':
    run(init_all, sys.argv[1], sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != '-' else None, audio=sys.argv[3] if len(sys.argv) > 3 else None)

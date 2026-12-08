"""Reel D: same price, same movement, different watch. Submariner 126610LN (AED 59,000) vs Datejust 41 126334 slate
Jubilee (AED 60,000), both calibre 3235. Store photos + our own drawings. Usage: python3 cmpr.py out.mp4 [stills] [audio]"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story import *

S = SCR + 'st/cmpr/'; os.makedirs(S, exist_ok=True)
SCRIPT = ("Almost the same price. Same movement. Same size. Two completely different Rolexes. Which one would you wear every day? "
          "This is the Submariner, 126610LN. 41 millimetres, a black ceramic bezel, waterproof to 300 metres. A diver's watch since 1953. "
          "And this is the Datejust 41, 126334. A fluted white gold bezel, a slate dial, on the Jubilee bracelet. Rolex's classic since 1945. "
          "One is made for the sea. The other for a dinner table. "
          "The Submariner's bezel only turns one way, so a knock can only shorten your dive time, never add to it. "
          "The Datejust's fluted bezel doesn't turn at all. It's there to catch the light. "
          "But inside, they're twins. The same calibre 3235, with about 70 hours of power reserve. "
          "Submariner, 59,000 dirhams. Datejust, 60,000. "
          "So which one is yours? Tell me in the comments.")
SAY.update({'126610LN': 10, '126334': 8, '41': 3, '300': 3, '1953': 6, '1945': 6, '3235': 7, '70': 2, '59,000': 4, '60,000': 4})
words = load_words(S + 'words.txt') if os.path.exists(S + 'words.txt') else estimate_words(SCRIPT)
at = finder(words)
T = dict(price=at('Almost the same'), move=at('Same movement'), size=at('Same size'), two=at('Two completely'), which=at('Which one would'),
         sub=at('This is the'), mm=at('41 millimetres'), cer=at('a black ceramic'), wr=at('waterproof'), s53=at("A diver's"),
         dj=at('And this is'), flu=at('A fluted'), slate=at('a slate'), jub=at('on the Jubilee'), s45=at("Rolex's classic"),
         sea=at('One is made'), table=at('The other for'), bz=at("The Submariner's bezel"), knock=at('so a knock'),
         djbz=at("The Datejust's fluted"), light=at("It's there"), twins=at('But inside'), cal=at('The same calibre'), pr=at('with about'),
         p1=at('Submariner, 59,000'), p2=at('Datejust, 60,000'), end=at('So which one'))
T_CARD = T['end']
INKD = (26, 22, 20); SEA = (24, 70, 100); WARM = (250, 205, 130); REDP = (236, 72, 62)
L = {}


def wpaste(cv, key, cx, cy, k, a=1.0, glow_a=.7):
    if a <= .003: return
    if glow_a: paste(cv, R_.GL, cx, cy, alpha=a * glow_a, scale=.6 * k / .5)
    placed(cv, L[key], k, cx, cy, alpha=a)


def chip(cv, txt, x, y, a, col=WHITE, size=46):
    if a > 0: paste(cv, text_img([(txt, col)], osw(size, b'SemiBold')), x, y, alpha=a, scale=.9 + .1 * a)


def check_line(cv, txt, y, a):
    if a <= 0: return
    im = text_img([(txt, WHITE)], osw(70, b'Bold')); x0 = 250
    paste(cv, im, x0 + 40 + im.width / 2, y, alpha=a)
    ov = layer(); d = ImageDraw.Draw(ov); c = A(MINT, a)
    d.line([(x0 - 30, y), (x0 - 12, y + 20), (x0 + 22, y - 22)], fill=c, width=10); cv.alpha_composite(ov)


def specs(cv, items, x, y0, t):
    for i, (t0, txt) in enumerate(items):
        a = e((t - t0) / .25)
        if a > 0:
            im = text_img([('— ', MINT), (txt, WHITE)], osw(50, b'SemiBold'))
            paste(cv, im, x + im.width / 2, y0 + i * 72, alpha=a)


def bezel_drawing(r, fluted=False):
    im = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = r + 10
    if fluted:
        for i in range(60):
            a0 = i * 6; d.pieslice([c - r, c - r, c + r, c + r], a0, a0 + 3, fill=(225, 228, 232)); d.pieslice([c - r, c - r, c + r, c + r], a0 + 3, a0 + 6, fill=(150, 154, 160))
        d.ellipse([c - r * .74, c - r * .74, c + r * .74, c + r * .74], fill=(70, 74, 80), outline=(30, 30, 34), width=4)
        return im
    d.ellipse([c - r, c - r, c + r, c + r], fill=(22, 22, 26), outline=(170, 170, 176), width=8)
    d.ellipse([c - r * .74, c - r * .74, c + r * .74, c + r * .74], fill=(14, 14, 16), outline=(170, 170, 176), width=6)
    f = osw(int(r * .16), b'SemiBold')
    for m in range(60):
        a = math.radians(m * 6 - 90); x1, y1 = c + r * .93 * math.cos(a), c + r * .93 * math.sin(a)
        if m % 10 == 0 and m:
            s = str(m); tw = d.textlength(s, font=f); d.text((c + r * .86 * math.cos(a) - tw / 2, c + r * .86 * math.sin(a) - r * .1), s, font=f, fill=(236, 236, 236))
        elif m < 15 and m % 1 == 0: d.line([x1, y1, c + r * .8 * math.cos(a), c + r * .8 * math.sin(a)], fill=(236, 236, 236), width=5)
        elif m % 5 == 0: d.ellipse([x1 - 9, y1 - 9, x1 + 9, y1 + 9], fill=(236, 236, 236))
    d.polygon([(c - r * .1, c - r * .97), (c + r * .1, c - r * .97), (c, c - r * .8)], fill=(236, 236, 236))
    return im


def arrow_arc(cv, cx, cy, R, a0, a1, col, a, cross=False):
    if a <= 0: return
    ov = layer(); d = ImageDraw.Draw(ov); lo, hi = min(a0, a1), max(a0, a1)
    d.arc([cx - R, cy - R, cx + R, cy + R], lo, hi, fill=A(col, a), width=14)
    tip = math.radians(a1); tx, ty = cx + R * math.cos(tip), cy + R * math.sin(tip); sgn = 1 if a1 > a0 else -1
    tx2, ty2 = -math.sin(tip) * sgn, math.cos(tip) * sgn; nx, ny = math.cos(tip), math.sin(tip)
    d.polygon([(tx + tx2 * 40, ty + ty2 * 40), (tx + nx * 28, ty + ny * 28), (tx - nx * 28, ty - ny * 28)], fill=A(col, a))
    if cross:
        m = math.radians((a0 + a1) / 2); mx, my = cx + R * math.cos(m), cy + R * math.sin(m)
        d.line([mx - 40, my - 40, mx + 40, my + 40], fill=A(REDP, a), width=14); d.line([mx + 40, my - 40, mx - 40, my + 40], fill=A(REDP, a), width=14)
    glow_comp(cv, ov, 4)


def sea_panel(u):
    p = Image.new('RGBA', (500, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    for y in range(760): d.line([0, y, 500, y], fill=(int(lerp(40, 8, y / 760)), int(lerp(110, 30, y / 760)), int(lerp(150, 60, y / 760)), 255))
    for i in range(10):
        by = 760 - ((u * 120 + i * 90) % 760); bx = 60 + (i * 47) % 380 + 10 * math.sin(u * 3 + i); d.ellipse([bx - 9, by - 9, bx + 9, by + 9], outline=(255, 255, 255, 150), width=3)
    for k, dep in enumerate(('-100 M', '-200 M', '-300 M')): y = 230 + k * 200; d.line([20, y, 60, y], fill=(180, 220, 240, 200), width=3); d.text((70, y - 18), dep, font=osw(30, b'Medium'), fill=(180, 220, 240, 220))
    return p


def table_panel(u):
    p = Image.new('RGBA', (500, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    for y in range(760): d.line([0, y, 500, y], fill=(int(lerp(70, 26, y / 760)), int(lerp(30, 12, y / 760)), int(lerp(30, 12, y / 760)), 255))
    d.rectangle([0, 600, 500, 760], fill=(236, 230, 218, 255))
    for x in (110, 390):
        d.rectangle([x - 12, 440, x + 12, 600], fill=(246, 240, 226, 255)); fl = 10 * math.sin(u * 9 + x)
        d.ellipse([x - 14 + fl * .2, 390, x + 14 + fl * .2, 440], fill=(255, 200, 90, 255))
        g = Image.new('L', (500, 760), 0); ImageDraw.Draw(g).ellipse([x - 90, 330, x + 90, 500], fill=120); g = g.filter(ImageFilter.GaussianBlur(40))
        lay = Image.new('RGBA', (500, 760), WARM + (0,)); lay.putalpha(g); p.alpha_composite(lay); d = ImageDraw.Draw(p)
    d.polygon([(230, 470), (270, 470), (262, 540), (238, 540)], fill=(160, 30, 50, 230)); d.line([250, 540, 250, 600], fill=(230, 230, 230, 255), width=5)
    return p


def mask_round(im, r=30):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=r, fill=255)
    im.putalpha(ImageChops.multiply(im.getchannel('A'), m)); return im


def scenes(cv, t):
    CX = W / 2
    # 1 hook: both watches + three checks
    a = win(t, 0, T['sub'] - .1, .3, .3)
    if a > 0:
        k = .34; s = 1 - .04 * cl(t / max(1, T['sub']))
        wpaste(cv, 'sub', 300, 640, k * s, a); wpaste(cv, 'dj', 780, 640, k * s, a)
        for i, (key, txt) in enumerate((('price', 'AED 1,000 APART'), ('move', 'SAME CALIBRE 3235'), ('size', 'SAME SIZE: 41 MM'))):
            check_line(cv, txt, 1040 + i * 95, a * e((t - T[key]) / .25))
        q = a * e((t - T['two']) / .3) * (1 - e((t - T['which']) / .25))
        if q > 0: paste(cv, text_img([('DIFFERENT WATCHES', MINT)], osw(78, b'Bold')), CX, 1365, alpha=q)
        qv = a * e((t - T['which']) / .3)
        if qv > 0: paste(cv, text_img([('VS', MINT)], osw(140, b'Bold')), CX, 640, alpha=qv, scale=1.3 - .3 * qv)
    # 2 Submariner hero
    a = win(t, T['sub'] - .1, T['dj'] - .1, .3, .3)
    if a > 0:
        u = t - T['sub']; wpaste(cv, 'sub', 540 + 140 * (1 - e(u / .6)), 700, .5 + .02 * cl(u / 6), a)
        chip(cv, 'SUBMARINER  126610LN', CX, 360, a * e(u / .3), MINT, 56)
        specs(cv, [(T['mm'], '41 MM'), (T['cer'], 'BLACK CERAMIC BEZEL'), (T['wr'], '300 M WATERPROOF'), (T['s53'], 'DIVER SINCE 1953')], 120, 1090, t)
    # 3 Datejust hero
    a = win(t, T['dj'] - .1, T['sea'] - .1, .3, .3)
    if a > 0:
        u = t - T['dj']; wpaste(cv, 'dj', 540 - 140 * (1 - e(u / .6)), 700, .5 + .02 * cl(u / 6), a)
        chip(cv, 'DATEJUST 41  126334', CX, 360, a * e(u / .3), MINT, 56)
        specs(cv, [(T['flu'], 'FLUTED WHITE GOLD BEZEL'), (T['slate'], 'SLATE DIAL'), (T['jub'], 'JUBILEE BRACELET'), (T['s45'], 'CLASSIC SINCE 1945')], 120, 1090, t)
    # 4 sea vs dinner table
    a = win(t, T['sea'] - .1, T['bz'] - .1, .3, .3)
    if a > 0:
        u = t - T['sea']
        for side, (t0, fn, key, lab) in enumerate(((T['sea'], sea_panel, 'sub', 'THE SEA'), (T['table'], table_panel, 'dj', 'THE DINNER TABLE'))):
            q = a * e((t - t0 + .05) / .35)
            if q <= 0: continue
            x = 285 + side * 510; p = mask_round(fn(u)); paste(cv, p, x, 780, alpha=q)
            placed(cv, L[key], .27, x, 760 + 8 * math.sin(u * 2 + side), alpha=q); chip(cv, lab, x, 1220, q, MINT if side == 0 else WARM, 50)
    # 5 Submariner bezel: one way
    a = win(t, T['bz'] - .1, T['djbz'] - .1, .3, .3)
    if a > 0:
        u = t - T['bz']; ang = min(u, 3.0) * 12 + (6 * math.sin(u * 8) * cl((t - T['knock']) / .2) * (1 - cl((t - T['knock'] - .8) / .2)) if t > T['knock'] else 0)
        im = L['bz_sub'].rotate(ang, resample=Image.BICUBIC); paste(cv, im, CX, 760, alpha=a)
        arrow_arc(cv, CX, 760, 430, 250, 170, MINT, a * e((u - .3) / .3)); arrow_arc(cv, CX, 760, 430, -70, 10, REDP, a * e((u - .6) / .3), cross=True)
        chip(cv, 'TURNS ONE WAY ONLY', CX, 1290, a * e((u - .4) / .3), WHITE, 60)
        if t > T['knock']: chip(cv, 'DIVE TIME: NEVER ADDED', CX, 1370, a * e((t - T['knock'] - .4) / .3), MINT, 48)
    # 6 Datejust fluted bezel: catches the light
    a = win(t, T['djbz'] - .1, T['twins'] - .1, .3, .3)
    if a > 0:
        u = t - T['djbz']; im = L['bz_dj'].copy()
        sw = Image.new('L', im.size, 0); x = lerp(-300, im.width + 300, (u * .45) % 1.0)
        ImageDraw.Draw(sw).polygon([(x - 60, 0), (x + 60, 0), (x - 200, im.height), (x - 320, im.height)], fill=170); sw = sw.filter(ImageFilter.GaussianBlur(30))
        shine = Image.new('RGBA', im.size, (255, 255, 255, 0)); shine.putalpha(ImageChops.multiply(sw, im.getchannel('A'))); im.alpha_composite(shine)
        paste(cv, im, CX, 760, alpha=a)
        chip(cv, "DOESN'T TURN", CX, 1290, a * e((u - .3) / .3), WHITE, 60)
        if t > T['light']: chip(cv, 'MADE TO CATCH THE LIGHT', CX, 1370, a * e((t - T['light']) / .3), MINT, 48)
    # 7 twins inside: sketches + calibre + power reserve
    a = win(t, T['twins'] - .1, T['p1'] - .1, .3, .3)
    if a > 0:
        u = t - T['twins']; q = e((u - .2) / .8)
        for key, x in (('sub', 300), ('dj', 780)):
            placed(cv, L[key], .3, x, 640, alpha=a * (1 - q)); placed(cv, L[key + '_sk'], .3, x, 640, alpha=a * q)
        if t > T['cal']: paste(cv, text_img([('CALIBRE ', WHITE), ('3235', MINT)], osw(96, b'Bold')), CX, 1080, alpha=a * e((t - T['cal']) / .3))
        if t > T['pr']:
            k = e((t - T['pr']) / 1.2); ov = layer(); d = ImageDraw.Draw(ov); x0, x1, y = 200, 880, 1230
            d.rounded_rectangle([x0, y - 22, x1, y + 22], radius=22, outline=A(WHITE, a), width=4); d.rounded_rectangle([x0 + 6, y - 16, x0 + 6 + (x1 - x0 - 12) * k, y + 16], radius=16, fill=A(MINT, a))
            cv.alpha_composite(ov); chip(cv, f'{int(70 * k)} HOURS POWER RESERVE', CX, 1310, a, WHITE, 48)
    # 8 prices
    a = win(t, T['p1'] - .1, T_CARD + .1, .3, .3)
    if a > 0:
        for key, x, t0, val in (('sub', 300, T['p1'], 59000), ('dj', 780, T['p2'], 60000)):
            q = e((t - t0 + .1) / .35); wpaste(cv, key, x, 700, .34, a * (.5 + .5 * q))
            if q > 0:
                v = int(val * e((t - t0) / .9)); v = round(v, -2) if v < val else v
                paste(cv, text_img([(f'AED {v:,}', MINT)], osw(70, b'Bold')), x, 1180, alpha=a * q)
                chip(cv, 'SUBMARINER' if key == 'sub' else 'DATEJUST 41', x, 1090, a * q, WHITE, 44)


class R2(Reel):
    def endcard(self, cv, t):
        k = e((t - self.T_CARD) / .45)
        if k <= 0: return
        wpaste(cv, 'sub', 300, 720, .38, k); wpaste(cv, 'dj', 780, 720, .38, k)
        paste(cv, text_img([('VS', MINT)], osw(110, b'Bold')), W / 2, 720, alpha=k)
        paste(cv, text_img([('WHICH ONE IS ', WHITE), ('YOURS?', MINT)], osw(86, b'Bold')), W / 2, 310, alpha=e((t - self.T_CARD - .2) / .35))
        for im, y, d in zip(self.CARD, (1160, 1240, 1345), (.4, .6, .9)): paste(cv, im, W / 2, y, alpha=e((t - self.T_CARD - d) / .4))
        paste(cv, self.LOGO, W / 2, 1560, alpha=e((t - self.T_LAST - .3) / .4))


R_ = None
def init_all():
    global R_
    if R_ is not None: return R_
    r = R2(S, words, '/home/user/covr-ads/reels/backgrounds/rolex/rolex_04_green_chairs_sq.jpg', .7,
           [('SAME MOVEMENT. ', WHITE), ('DIFFERENT WATCH.', MINT)],
           [(0, 'SUBMARINER VS DATEJUST 41')], [],
           ([('ROLEX ', WHITE), ('SUBMARINER', MINT), (' OR ', WHITE), ('DATEJUST 41', MINT)], 'Comment below  ·  Available now in Dubai', '0', '0'),
           SCR + 'cmpr/sub.png', T_CARD, dark=190)
    r.CARD = [r.CARD[0], r.CARD[1], text_img([('REACH OUT  ·  DM OR WHATSAPP', WHITE)], osw(42, b'SemiBold'))]
    L['sub'] = load_watch(SCR + 'cmpr/sub.png', 1000); L['dj'] = load_watch(SCR + 'cmpr/dj.png', 1000)
    L['sub_sk'] = sketch(L['sub']); L['dj_sk'] = sketch(L['dj'])
    L['bz_sub'] = bezel_drawing(330)
    dj = L['dj']; c0 = dj.height // 2 - dj.width // 2 - 20; L['bz_dj'] = dj.crop((0, c0, dj.width, c0 + dj.width + 40)).resize((720, 760), Image.LANCZOS)
    r.scenes = scenes; R_ = r; return r


if __name__ == '__main__':
    run(init_all, sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None, audio=sys.argv[3] if len(sys.argv) > 3 else None)

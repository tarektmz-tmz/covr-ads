"""Moving 'inside the guide' phone screens (620x1030). They show only features promised on the sales page. No invented numbers:
Daytona 145,000 -> 138,000 is the page's own example; Milgauss / Air-King numbers come from this reel; everything else is blurred."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = __file__.rsplit('/', 2)[0] + '/'; W, H = 620, 1030
CREAM = (246, 241, 232); INK = (24, 24, 20); GOLD = (170, 130, 60); BROWN = (122, 74, 44); GREEN = (22, 122, 78); RED = (190, 62, 48); GREY = (128, 124, 116); WHITE = (255, 255, 255)
I = lambda s, w='Bold': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
SF = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', s)
cl = lambda x: max(0., min(1., x)); e = lambda x: 1 - (1 - cl(x)) ** 3
_c = {}
def thumb(n, w, h, blur=0):
    k = (n, w, h, blur)
    if k not in _c:
        im = Image.open(R + f'assets/retail-reel/{n}.png').convert('RGBA'); im = im.crop(im.getchannel('A').getbbox()); s = w * 1.0 / im.width
        im = im.resize((w, round(im.height * s)), Image.LANCZOS); y = (im.height - h) // 2; im = im.crop((0, y, w, y + h))
        bgd = Image.new('RGBA', (w, h), (238, 232, 221, 255)); bgd.alpha_composite(im)
        if blur: bgd = bgd.filter(ImageFilter.GaussianBlur(blur))
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=255); bgd.putalpha(m); _c[k] = bgd
    return _c[k]
def blurtxt(t, f, c):
    k = (t, f.size, c)
    if k not in _c:
        im = Image.new('RGBA', (round(f.getlength(t)) + 40, f.size + 40), c + (0,)); ImageDraw.Draw(im).text((20, 12), t, font=f, fill=c + (255,)); _c[k] = im.filter(ImageFilter.GaussianBlur(8))
    return _c[k]
def base(pill, pc, t1, t2, sub):
    im = Image.new('RGBA', (W, H), CREAM + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 84), fill=INK); d.text((28, 16), 'ADVANCE', font=SF(30), fill=WHITE); d.text((28, 50), 'WATCH CO', font=I(13, 'Medium'), fill=(214, 178, 96))
    d.rounded_rectangle((W - 168, 22, W - 24, 62), 20, fill=(214, 178, 96)); d.text((W - 96, 42), 'MEMBER', font=I(18), fill=INK, anchor='mm')
    w = I(19).getlength(pill) + 40; d.rounded_rectangle((28, 108, 28 + w, 146), 19, fill=pc); d.text((28 + w / 2, 127), pill, font=I(19), fill=WHITE, anchor='mm')
    d.text((28, 160), t1, font=SF(50), fill=INK); d.text((28 + SF(50).getlength(t1 + ' '), 160), t2, font=SF(50), fill=BROWN); d.text((28, 224), sub, font=I(23, 'Medium'), fill=GREY); return im, d
def rr(d, b, r=22, fill=WHITE, line=(226, 218, 203)): d.rounded_rectangle(b, r, fill=fill, outline=line, width=2)
def foot(d, t): d.text((W / 2, H - 30), t, font=I(18, 'SemiBold'), fill=GOLD, anchor='mm')
def lock(d, x, y, c=GOLD): d.rounded_rectangle((x - 13, y - 4, x + 13, y + 16), 5, fill=c); d.arc((x - 9, y - 18, x + 9, y + 6), 180, 360, fill=c, width=4)
def line(im, box, pts, col, u):
    """growing smooth line with a soft fill"""
    x0, y0, x1, y1 = box; n = 60; k = max(2, int(n * e(u))); Z = 2; lay = Image.new('RGBA', ((x1 - x0) * Z, (y1 - y0 + 20) * Z)); d = ImageDraw.Draw(lay)
    def yv(q): i = q * (len(pts) - 1); a = int(min(i, len(pts) - 2)); f = i - a; f = f * f * (3 - 2 * f); return pts[a] * (1 - f) + pts[a + 1] * f
    P = [((x1 - x0 - 16) * Z * j / (n - 1) + 6 * Z, (10 + (y1 - y0) * (1 - yv(j / (n - 1)))) * Z) for j in range(k)]
    d.polygon(P + [(P[-1][0], (y1 - y0 + 14) * Z), (P[0][0], (y1 - y0 + 14) * Z)], fill=col + (38,)); d.line(P, fill=col + (255,), width=5 * Z, joint='curve'); a, b = P[-1]; d.ellipse((a - 18, b - 18, a + 18, b + 18), fill=col + (255,))
    im.alpha_composite(lay.resize((x1 - x0, y1 - y0 + 20), Image.LANCZOS), (x0, y0))

def market(t, up=False):   # up=True: rising example, for the 'going up' reel
    im, d = base('DAILY MARKET UPDATE', GREEN, "Today's", 'market', 'What every watch really sells for.')
    rr(d, (24, 272, 596, 640)); im.alpha_composite(thumb('cover_panda', 170, 190), (44, 292)); d.text((236, 300), 'Daytona "Panda"', font=I(32), fill=INK); d.text((236, 342), 'AED', font=I(20, 'SemiBold'), fill=GREY)
    C = GREEN if up else RED; v = (133000 if up else 145000) + (7000 if up else -7000) * e((t - .3) / 1.3); d.text((236, 364), f'{int(round(v / 100) * 100):,}', font=I(62), fill=C)
    a = e((t - 1.2) / .3)
    if a > 0: d.rounded_rectangle((236, 442, 236 + 190, 484), 21, fill=C); d.text((331, 463), '▲ 5.3%' if up else '▼ 4.8%', font=I(24), fill=WHITE, anchor='mm')
    line(im, (44, 506, 576, 612), [.12, .2, .16, .34, .3, .5, .58, .54, .8, .93] if up else [.95, .85, .9, .7, .74, .5, .42, .46, .2, .12], C, (t - .2) / 1.6)
    for j, (n, nm) in enumerate((('cover_pepsi', 'GMT-Master'), ('cover_batman', 'Submariner'), ('cover_pepsi', 'Sky-Dweller'))):
        q = e((t - .25 - .15 * j) / .4); y = 660 + j * 108 + round((1 - q) * 50); rr(d, (24, y, 596, y + 96)); im.alpha_composite(thumb(n, 76, 76, 5), (38, y + 10)); im.alpha_composite(blurtxt(nm, I(30), INK), (112, y + 16))
        im.alpha_composite(blurtxt('AED 000,000', I(28), RED if j == 1 else GREEN), (330, y + 18)); lock(d, 566, y + 48)
    foot(d, 'EXAMPLE PRICES  ·  FULL UPDATE FOR MEMBERS'); return im

def verdict(t, tb, ts):
    im, d = base('BEFORE YOU PAY', INK, 'Buy or', 'skip?', 'A verdict on every watch.')
    def cardv(y, col, word, sub, n, bl, t0):
        a = e((t - t0) / .3); rr(d, (24, y, 596, y + 340)); im.alpha_composite(thumb(n, 220, 300, bl), (44, y + 20))
        if bl: lock(d, 154, y + 170, WHITE)
        if a <= 0: d.text((430, y + 170), '?', font=I(130), fill=(214, 206, 192), anchor='mm'); return
        s = 1.35 - .35 * a; f = I(round(76 * s)); w = 150 * s; d.rounded_rectangle((430 - w, y + 105 - 52 * s, 430 + w, y + 105 + 52 * s), 24, fill=col); d.text((430, y + 105), word, font=f, fill=WHITE, anchor='mm')
        for k, (tx, fo, c) in enumerate(sub): d.text((430, y + 200 + k * 48), tx, font=fo, fill=c, anchor='mm')
    cardv(272, GREEN, 'BUY', [('HOLDS ITS VALUE', I(26), GREEN), ('Name for members', I(22, 'Medium'), GREY)], 'cover_panda', 11, tb)
    cardv(628, RED, 'SKIP', [('COSTS YOU MONEY', I(26), RED), ('$22,000 → under $11,000', I(24), INK)], 'lv2_milgauss_116400gv', 0, ts)
    foot(d, 'EVERY VERDICT FOR MEMBERS'); return im

def rows(im, d, t, data, y0, col, tag, gap=124):
    for j, (n, bl, nm, val) in enumerate(data):
        q = e((t - .15 * j) / .35); y = y0 + j * gap + round((1 - q) * 60); rr(d, (24, y, 596, y + 112)); d.text((58, y + 56), str(j + 1), font=I(40), fill=GOLD, anchor='mm'); im.alpha_composite(thumb(n, 92, 92, bl), (88, y + 10))
        if bl: im.alpha_composite(blurtxt(nm, I(30), INK), (184, y + 26)); lock(d, 420, y + 54)
        else: d.text((200, y + 56), nm, font=I(29), fill=INK, anchor='lm')
        d.rounded_rectangle((452, y + 32, 580, y + 80), 24, fill=col); v = val * e((t - .3 - .15 * j) / .9) if val else 0; d.text((516, y + 56), f'−{v:.0f}%' if val else tag, font=I(28 if val else 19), fill=WHITE, anchor='mm')

def winners(t):
    im, d = base('THIS WEEK', GREEN, 'Going up', 'in value', 'The watches to invest in, ranked.')
    rr(d, (24, 272, 596, 484)); d.text((48, 292), 'TOP RANKED WATCH', font=I(20, 'SemiBold'), fill=GREY); im.alpha_composite(blurtxt('Model name', I(32), INK), (28, 318)); d.rounded_rectangle((440, 292, 576, 338), 23, fill=GREEN); d.text((508, 315), '▲ RISING', font=I(20), fill=WHITE, anchor='mm')
    line(im, (44, 376, 576, 462), [.08, .16, .12, .3, .34, .5, .46, .7, .78, .98], GREEN, (t - .1) / 1.6)
    rows(im, d, t, [('cover_panda', 6, 'Model name', 0), ('cover_pepsi', 6, 'Model one', 0), ('cover_batman', 6, 'Model two', 0), ('cover_pepsi', 6, 'Model three', 0)], 496, GREEN, '▲ RISING', 119)
    foot(d, 'FULL RANKING FOR MEMBERS'); return im

def losers(t):
    im, d = base('READ BEFORE YOU BUY', RED, 'Watches that', 'lose value', 'Know them before you buy.')
    rows(im, d, t, [('lv2_milgauss_116400gv', 0, 'Milgauss', 52), ('cover_batman', 6, 'Model name', 0), ('cover_panda', 6, 'Model four', 0), ('lv1_airking_126900', 0, 'Air-King', 900 / 8500 * 100), ('cover_pepsi', 6, 'Model three', 0)], 282, RED, '▼ LOSING')
    y = 912; d.rounded_rectangle((24, y, 596, y + 66), 33, fill=INK); lock(d, 134, y + 33); d.text((330, y + 33), 'FULL LIST FOR MEMBERS', font=I(23), fill=(226, 190, 110), anchor='mm'); return im

def lists(t):
    """prepared lists (names by Tarek, 27 Dec); each row lights up in turn so people can read it."""
    im, d = base('PREPARED FOR YOU', GOLD, 'Your buying', 'lists', 'Open your list before you buy.')
    for j, (n, k, a1, a2) in enumerate((('list_submariner', 'TOP PICKS', 'For your', 'first Rolex'), ('list_daytona', 'TOP PICKS', 'Sport models that', 'hold their value'),
                                        ('cover_daydate_green_ombre', 'TOP PICKS', 'Day-Date and', 'full gold models'), ('list_wimbledon', 'BEST', 'Rolex combinations', 'that hold value'))):
        q = e((t - .12 * j) / .4); y = 270 + j * 172 + round((1 - q) * 70); on = e((t - .55 - .95 * j) / .2) * (1 - e((t - 1.5 - .95 * j) / .2) if j < 3 else 1)
        c = Image.new('RGBA', (572, 160)); g = ImageDraw.Draw(c); w = Image.open(R + f'assets/retail-reel/{n}.png'); w = w.resize((190, round(w.height * 190 / w.width)), Image.LANCZOS); y0 = (w.height - 160) // 2
        m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 571, 159), 24, fill=255); g.rectangle((0, 0, 572, 160), fill=INK + (255,)); c.alpha_composite(w.crop((0, y0, 190, y0 + 160)), (374, 0))
        g.text((28, 22), k, font=I(20), fill=(214, 178, 96)); g.text((28, 52), a1, font=SF(39), fill=WHITE); g.text((28, 97), a2, font=SF(39), fill=WHITE)
        if on > .01: o = Image.new('RGBA', c.size); ImageDraw.Draw(o).rounded_rectangle((3, 3, 568, 156), 22, outline=(255, 214, 0, int(255 * on)), width=8); c.alpha_composite(o)
        c.putalpha(m); im.alpha_composite(c, (24, y))
    foot(d, 'ALL LISTS FOR MEMBERS'); return im

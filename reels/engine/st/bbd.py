"""Reel C: buy, borrow, die. Why billionaires buy Rolexes they never wear. Our own flat illustrations in the
framed panel, ends on our Daytona "Panda" 126500LN (AED 140,000). Usage: python3 bbd.py out.mp4 [stills] [audio]"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story import *
import oy3, cia, cia2
from oy3 import grad, P, comp, light, hand, man, PW, PH
from cia2 import full, sparkles, spot, label, money

S = SCR + 'st/bbd/'; os.makedirs(S, exist_ok=True)
SCRIPT = ("Why do billionaires buy Rolexes they never wear? It's a plan called buy, borrow, die. "
          "Step one, buy. Rare Rolexes can grow in value for years. "
          "But in America, sell one at a profit, and the taxman takes his share. So they never sell. "
          "Step two, borrow. A lender gives them cash against the watches. A loan isn't income, so there's no tax on it. "
          "Unworn, stickers still on, the watch is worth more, and so is the loan. "
          "The watches wait in a vault, or a free port like Geneva's. "
          "Step three, die. The children inherit them at that day's value, and the tax on all that profit is gone. "
          "That rule dates back to 1921. "
          "In Dubai, there's no income tax to begin with. So buy it, and wear it. "
          "Not tax advice, ask your accountant.")
SAY.update({'1921': 6, "Geneva's": 3})
words = load_words(S + 'words.txt') if os.path.exists(S + 'words.txt') else estimate_words(SCRIPT)
at = finder(words)
T = dict(plan=at("It's a plan"), s1=at('Step one'), grow=at('Rare Rolexes'), s1b=at('But in America'), tax=at('and the taxman'), never=at('So they never'),
         s2=at('Step two'), lender=at('A lender'), loan=at("A loan isn't"), notax=at("so there's no"), unworn=at('Unworn'), more=at('and so is'),
         vault=at('The watches wait'), port=at('or a free'), s3=at('Step three'), kids=at('The children'), gone=at('and the tax on'),
         rule=at('That rule'), dubai=at('In Dubai'), wear=at('So buy it'), adv=at('Not tax'))
T_CARD = at('accountant', end=True) + .25
L = cia.L
NAVY = (24, 30, 46); SKIN = (214, 170, 130); INKD = (26, 22, 20); PAPER = (236, 228, 210); WARM = (250, 205, 130)
GREEN = (20, 92, 62); GREEN_L = (40, 140, 96); CASH = (150, 190, 140); GREY = (120, 124, 130); WOOD = (96, 60, 36)


def box(d, x, y, w=150, h=110, open_=False):
    """green Rolex-style presentation box (our drawing)."""
    d.rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=GREEN, outline=INKD, width=4)
    d.rectangle([x - w / 2 + 10, y - h / 2 + 10, x + w / 2 - 10, y - h / 2 + 22], fill=GREEN_L)
    d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=GOLD)


def watch_icon(d, x, y, r=40, dial=(240, 240, 236), bezel=(30, 30, 34)):
    d.rectangle([x - r * .55, y - r * 2.1, x + r * .55, y + r * 2.1], fill=(190, 192, 198), outline=INKD, width=3)
    d.ellipse([x - r - 10, y - r - 10, x + r + 10, y + r + 10], fill=bezel, outline=INKD, width=3)
    d.ellipse([x - r, y - r, x + r, y + r], fill=dial, outline=INKD, width=2)
    for k, (dx, dy) in enumerate(((-.45, 0), (.45, 0), (0, .45))): d.ellipse([x + dx * r - r * .22, y + dy * r - r * .22, x + dx * r + r * .22, y + dy * r + r * .22], fill=(30, 30, 34))
    d.line([x, y, x + r * .6, y - r * .5], fill=INKD, width=4); d.line([x, y, x - r * .2, y - r * .75], fill=INKD, width=3)


def tycoon(d, x, y, sc=1.0):
    """older man in a camel suit, grey hair (our own figure)."""
    d.polygon([(x - 120 * sc, y), (x - 100 * sc, y - 260 * sc), (x + 100 * sc, y - 260 * sc), (x + 120 * sc, y)], fill=(150, 100, 60), outline=INKD)
    d.polygon([(x - 34 * sc, y - 260 * sc), (x + 34 * sc, y - 260 * sc), (x, y - 160 * sc)], fill=(236, 232, 222), outline=INKD)
    d.rectangle([x - 26 * sc, y - 300 * sc, x + 26 * sc, y - 255 * sc], fill=SKIN)
    d.ellipse([x - 62 * sc, y - 420 * sc, x + 62 * sc, y - 280 * sc], fill=SKIN, outline=INKD, width=3)
    d.chord([x - 66 * sc, y - 440 * sc, x + 66 * sc, y - 330 * sc], 180, 360, fill=(214, 214, 214), outline=INKD)
    d.ellipse([x - 30 * sc, y - 360 * sc, x - 16 * sc, y - 346 * sc], fill=INKD); d.ellipse([x + 16 * sc, y - 360 * sc, x + 30 * sc, y - 346 * sc], fill=INKD)
    d.arc([x - 26 * sc, y - 335 * sc, x + 26 * sc, y - 305 * sc], 20, 160, fill=INKD, width=4)


def person(d, x, y, sc=1.0, suit=(40, 44, 60), hair=(40, 30, 26), skin=SKIN, long_hair=False):
    if long_hair: d.rounded_rectangle([x - 60 * sc, y - 430 * sc, x + 60 * sc, y - 250 * sc], radius=int(40 * sc), fill=hair)
    d.polygon([(x - 100 * sc, y), (x - 84 * sc, y - 240 * sc), (x + 84 * sc, y - 240 * sc), (x + 100 * sc, y)], fill=suit, outline=INKD)
    d.rectangle([x - 22 * sc, y - 280 * sc, x + 22 * sc, y - 236 * sc], fill=skin)
    d.ellipse([x - 54 * sc, y - 400 * sc, x + 54 * sc, y - 270 * sc], fill=skin, outline=INKD, width=3)
    d.chord([x - 58 * sc, y - 416 * sc, x + 58 * sc, y - 320 * sc], 180, 360, fill=hair)
    d.ellipse([x - 26 * sc, y - 342 * sc, x - 14 * sc, y - 330 * sc], fill=INKD); d.ellipse([x + 14 * sc, y - 342 * sc, x + 26 * sc, y - 330 * sc], fill=INKD)


def big(base, txt, x, y, size=120, col=WHITE, a=1.0, sc=1.0):
    paste(base, text_img([(txt, col)], osw(size, b'Bold'), shadow=True), x, y, alpha=a, scale=sc)


# ------------------------------------------------------------------ scenes
def sc_vault(u, dur):
    base = grad(PW, PH, (60, 40, 30), (26, 16, 12)); d = ImageDraw.Draw(base)
    for r in range(5):
        for c in range(6): x, y = 90 + c * 156, 120 + r * 130; d.rectangle([x - 70, y - 55, x + 70, y + 55], fill=(44, 30, 22), outline=(90, 64, 40), width=3); box(d, x, y + 8, 120, 80)
    d.rectangle([0, 800, PW, PH], fill=WOOD); light(base, 480, 620, 380, WARM, .3); d = ImageDraw.Draw(base)
    tycoon(d, 480, 1000, 1.25)
    for sx in (-1, 1):
        x = 480 + sx * 220; y = 560 + 10 * math.sin(u * 2 + sx); hand(d, x - 40 * sx, y + 70, 1.0, sx, SKIN); watch_icon(d, x, y, 46)
        d.line([x, y + 100, x + 20 * sx, y + 160], fill=GREEN, width=4); d.ellipse([x + 20 * sx - 26, y + 150, x + 20 * sx + 26, y + 202], fill=GREEN, outline=INKD, width=3)
    sparkles(base, u, [(260, 470, 26), (700, 470, 26), (480, 300, 20)]); return base


def sc_title(u, dur):
    base = grad(PW, PH, (16, 40, 30), (6, 16, 12)); light(base, 480, 550, 420, (60, 160, 110), .25)
    for i, (w, t0) in enumerate((('BUY', 0), ('BORROW', .35), ('DIE', .7))):
        q = e((u - t0 * dur / 2.2) / .3)
        if q > 0: big(base, w, 480, 330 + i * 230, 170, MINT if w != 'DIE' else (236, 100, 90), q, 1.25 - .25 * q)
    return base


def sc_buy(u, dur):
    base = grad(PW, PH, (24, 60, 46), (10, 26, 20)); d = ImageDraw.Draw(base)
    d.rectangle([0, 720, PW, PH], fill=WOOD); d.rectangle([0, 700, PW, 730], fill=(130, 90, 56)); light(base, 480, 520, 360, WARM, .3); d = ImageDraw.Draw(base)
    x = lerp(760, 480, e(u / .8)); box(d, x, 640, 330, 210); watch_icon(d, x, 470, 70)
    hand(d, x + 230, 650, 1.4, -1)
    for k in range(4): money(d, 200 - k * 6, 820 - k * 26)
    return base


def sc_chart(u, dur):
    base = grad(PW, PH, (14, 22, 30), (8, 12, 18)); d = ImageDraw.Draw(base)
    for y in range(160, 1000, 120): d.line([90, y, 880, y], fill=(40, 54, 66), width=2)
    q = e(u / max(.8, dur * .85)); pts = []; rr = random.Random(4)
    for i in range(41):
        f = i / 40; pts.append((90 + 790 * f, 940 - 700 * f ** 1.6 + rr.uniform(-25, 25)))
    n = max(2, int(len(pts) * q)); d.line(pts[:n], fill=MINT, width=10)
    x, y = pts[n - 1]; d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=MINT); watch_icon(d, x - 30, y - 150, 44, dial=(240, 240, 236))
    label(base, 'VALUE', 160, 120, 40, SOFT); label(base, 'YEARS', 800, 1010, 40, SOFT); return base


def sc_taxcut(u, dur):
    base = grad(PW, PH, (40, 26, 24), (16, 10, 10)); d = ImageDraw.Draw(base); cx, cy, r = 480, 560, 300
    q = e((u - .3) / .6); d.pieslice([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=(214, 178, 96), outline=INKD, width=5)
    off = 110 * q; a0, a1 = -60, 10; am = math.radians((a0 + a1) / 2)
    d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=(40, 26, 24))
    ox, oy = cx + off * math.cos(am), cy + off * math.sin(am)
    d.pieslice([ox - r, oy - r, ox + r, oy + r], a0, a1, fill=(236, 100, 90), outline=INKD, width=5)
    d.text((cx - 230, cy + 20), 'PROFIT', font=osw(56, b'Bold'), fill=INKD)
    label(base, 'TAX', ox + 170 * math.cos(am), oy + 170 * math.sin(am), 64, WHITE)
    hand(d, ox + 360 * math.cos(am) + 40, oy + 360 * math.sin(am) - 40, 1.3, -1, SKIN); return base


def sc_nosell(u, dur):
    base = grad(PW, PH, (30, 30, 36), (12, 12, 16)); d = ImageDraw.Draw(base)
    d.rectangle([260, 300, 700, 560], fill=PAPER, outline=INKD, width=6); d.line([480, 560, 480, 900], fill=(90, 64, 40), width=18)
    d.text((480 - d.textlength('FOR SALE', font=osw(96, b'Bold')) / 2, 360), 'FOR SALE', font=osw(96, b'Bold'), fill=INKD)
    q = e((u - .25) / .3)
    if q > 0:
        ov = P(); od = ImageDraw.Draw(ov); od.line([220, 260, 220 + 520 * q, 260 + 340 * q], fill=(236, 72, 62, 255), width=26); od.line([740, 260, 740 - 520 * q, 260 + 340 * q], fill=(236, 72, 62, 255), width=26); comp(base, ov, 4)
    return base


def sc_bank(u, dur):
    base = grad(PW, PH, (50, 40, 34), (20, 14, 12)); d = ImageDraw.Draw(base)
    for x in (120, 360, 600, 840): d.rectangle([x - 40, 60, x + 40, 640], fill=(70, 56, 46), outline=(100, 80, 60), width=3)
    person(d, 480, 700, 1.1, suit=(34, 36, 46)); d.rectangle([0, 680, PW, PH], fill=WOOD); d.rectangle([0, 670, PW, 700], fill=(130, 90, 56))
    d = ImageDraw.Draw(base); y = lerp(760, 880, e(u / .9))
    d.rectangle([250, y - 110, 710, y + 110], fill=(150, 154, 160), outline=INKD, width=5); d.rectangle([270, y - 90, 690, y + 90], fill=(60, 64, 70))
    for r in range(3):
        for c in range(5): d.rectangle([290 + c * 80, y - 80 + r * 56, 360 + c * 80, y - 34 + r * 56], fill=CASH, outline=(50, 90, 50), width=3)
    for i, x in enumerate((140, 820)): box(d, x, 1000, 150, 100); watch_icon(d, x, 930, 26)
    return base


def sc_loan(u, dur):
    base = grad(PW, PH, (70, 52, 36), (40, 28, 18)); d = ImageDraw.Draw(base)
    d.rectangle([200, 120, 760, 1000], fill=(246, 240, 226), outline=INKD, width=3)
    d.text((480 - d.textlength('LOAN', font=osw(90, b'Bold')) / 2, 160), 'LOAN', font=osw(90, b'Bold'), fill=INKD)
    for i in range(9): d.line([250, 330 + i * 52, 710 - (i * 37 % 120), 330 + i * 52], fill=(150, 140, 120), width=6)
    d.line([260, 880, 470, 880], fill=INKD, width=3)
    q = cl(u / .8); pts = [(270 + x, 860 - 20 * math.sin(x / 14) - x * .05) for x in range(0, int(190 * q), 4)]
    if len(pts) > 1: d.line(pts, fill=(30, 40, 90), width=5)
    return base


def sc_notax(u, dur):
    base = sc_loan(2, 2); sq = e((u - .1) / .2)
    if sq > 0: placed(base, L['notax'], 1.6 - .6 * sq, 480, 620, alpha=sq)
    return base


def sc_tags(u, dur):
    base = grad(PW, PH, (16, 40, 30), (6, 16, 12)); spot(base, 480, 0, 60, 360, PH, a=50); light(base, 480, 560, 330, (200, 240, 210), .25)
    placed(base, L['panda'], .5 + .03 * cl(u / max(dur, 1)), 480, 540)
    d = ImageDraw.Draw(base)   # hang tag + green seal sticker (our drawing)
    d.line([600, 640, 700, 860], fill=GREEN, width=5); d.ellipse([650, 840, 760, 950], fill=GREEN, outline=INKD, width=4); d.ellipse([675, 865, 735, 925], outline=GOLD, width=4)
    d.polygon([(320, 860), (470, 830), (490, 920), (340, 950)], fill=(240, 240, 236), outline=INKD); d.ellipse([330, 870, 350, 890], outline=INKD, width=3)
    sparkles(base, u, [(400, 330, 26), (600, 400, 22), (560, 760, 26)]); return base


def sc_more(u, dur):
    base = grad(PW, PH, (14, 22, 30), (8, 12, 18)); d = ImageDraw.Draw(base); q = e(u / .9)
    for k, (x, n0, n1, lab) in enumerate(((300, 4, 7, 'WATCH'), (660, 4, 7, 'LOAN'))):
        n = int(lerp(n0, n1, q))
        for i in range(n): d.rectangle([x - 110, 900 - i * 70, x + 110, 950 - i * 70], fill=CASH if k else (214, 178, 96), outline=INKD, width=4)
        label(base, lab, x, 1010, 48)
    ov = P(); od = ImageDraw.Draw(ov); od.line([480, 520, 480, 300], fill=MINT + (255,), width=18); od.polygon([(430, 330), (530, 330), (480, 240)], fill=MINT + (255,)); comp(base, ov, 4)
    return base


def sc_safe(u, dur):
    base = grad(PW, PH, (60, 64, 70), (26, 28, 32)); d = ImageDraw.Draw(base); cx, cy = 480, 560
    for r in range(8):
        for c in range(7): x, y = 20 + c * 140, 30 + r * 140; d.rectangle([x, y, x + 128, y + 128], fill=(96, 100, 108), outline=(40, 42, 46), width=3); d.ellipse([x + 56, y + 56, x + 72, y + 72], fill=(50, 52, 56))
    rot = lerp(0, -95, e(u / 1.2)); door = Image.new('RGBA', (700, 700), (0, 0, 0, 0)); dd = ImageDraw.Draw(door)
    dd.ellipse([10, 10, 690, 690], fill=(150, 154, 160), outline=INKD, width=8); dd.ellipse([90, 90, 610, 610], outline=(90, 94, 100), width=10)
    dd.ellipse([280, 280, 420, 420], fill=(90, 94, 100), outline=INKD, width=5)
    for k in range(6):
        a = math.radians(k * 60); dd.line([350 + 70 * math.cos(a), 350 + 70 * math.sin(a), 350 + 200 * math.cos(a), 350 + 200 * math.sin(a)], fill=(60, 62, 66), width=16)
    door = door.rotate(rot, resample=Image.BICUBIC); base.alpha_composite(door, (cx - 350, cy - 350)); return base


def sc_port(u, dur):
    base = grad(PW, PH, (120, 150, 190), (200, 214, 230)); d = ImageDraw.Draw(base)
    d.polygon([(0, 640), (220, 420), (420, 600), (620, 380), (960, 640)], fill=(214, 222, 236)); d.polygon([(560, 440), (620, 380), (680, 440)], fill=WHITE)
    d.rectangle([0, 640, PW, PH], fill=(110, 116, 120)); d.rectangle([160, 420, 800, 820], fill=(64, 68, 74), outline=INKD, width=4)
    for x in range(180, 800, 26): d.line([x, 430, x, 810], fill=(80, 86, 92), width=6)
    d.rectangle([420, 640, 540, 820], fill=(30, 32, 36))
    label(base, 'FREE PORT', 480, 380, 56, WHITE)
    px = lerp(-200, PW + 200, cl(u / max(dur, 1))); py = 200 - 40 * cl(u / max(dur, 1))
    d.polygon([(px - 120, py), (px + 120, py - 10), (px + 140, py + 10), (px - 120, py + 20)], fill=WHITE, outline=INKD); d.polygon([(px - 10, py), (px + 50, py - 70), (px + 70, py), ], fill=WHITE, outline=INKD)
    d.rectangle([700, 880, 900, 980], fill=WHITE, outline=INKD, width=3); d.rectangle([900, 910, 960, 980], fill=(220, 220, 220), outline=INKD, width=3)
    return base


def sc_hourglass(u, dur):
    base = grad(PW, PH, (30, 24, 30), (10, 8, 10)); d = ImageDraw.Draw(base); cx, cy = 480, 560; q = cl(u / max(1, dur))
    d.rectangle([cx - 220, cy - 380, cx + 220, cy - 340], fill=WOOD, outline=INKD, width=4); d.rectangle([cx - 220, cy + 340, cx + 220, cy + 380], fill=WOOD, outline=INKD, width=4)
    d.polygon([(cx - 180, cy - 340), (cx + 180, cy - 340), (cx + 20, cy), (cx + 180, cy + 340), (cx - 180, cy + 340), (cx - 20, cy)], fill=(200, 220, 230, 90), outline=(220, 230, 240), width=6)
    top = lerp(0, 1, q); d.polygon([(cx - 160 * (1 - top), cy - 20 - 300 * (1 - top)), (cx + 160 * (1 - top), cy - 20 - 300 * (1 - top)), (cx, cy - 20)], fill=(230, 190, 110))
    d.polygon([(cx - 160, cy + 330), (cx + 160, cy + 330), (cx + 160 * (1 - top * .6), cy + 330 - 200 * top), (cx - 160 * (1 - top * .6), cy + 330 - 200 * top)], fill=(230, 190, 110))
    d.line([cx, cy - 10, cx, cy + 330 - 200 * top], fill=(230, 190, 110), width=5); return base


def sc_heirs(u, dur):
    base = grad(PW, PH, (60, 40, 30), (26, 16, 12)); d = ImageDraw.Draw(base)
    d.rectangle([0, 860, PW, PH], fill=(120, 30, 40)); light(base, 480, 500, 380, WARM, .25); d = ImageDraw.Draw(base)
    person(d, 330, 960, 1.2, suit=(130, 40, 46), hair=(30, 24, 20), long_hair=True); person(d, 640, 960, 1.25, suit=(140, 96, 60), hair=(150, 110, 60))
    for i in range(3):
        x = 300 + i * 180; y = lerp(1100, 760, e((u - .15 * i) / .7)); box(d, x, y, 150, 100)
    return base


def sc_gone(u, dur):
    base = grad(PW, PH, (246, 240, 226), (226, 218, 200)); d = ImageDraw.Draw(base)
    f = osw(110, b'Bold'); s = 'TAX ON PROFIT'; tw = d.textlength(s, font=f); d.text((480 - tw / 2, 480), s, font=f, fill=INKD)
    q = e((u - .15) / max(.6, dur * .45)); x = 480 - tw / 2 - 30 + (tw + 60) * q
    d.rectangle([480 - tw / 2 - 30, 470, x, 640], fill=(246, 240, 226))
    if q < 1: d.rounded_rectangle([x - 40, 440, x + 40, 670], radius=16, fill=(236, 140, 150), outline=INKD, width=4)
    sq = e((u - .25 - max(.6, dur * .45)) / .2)
    if sq > 0: placed(base, L['gone'], 1.6 - .6 * sq, 480, 560, alpha=sq)
    return base


def sc_1921(u, dur):
    base = grad(PW, PH, (200, 184, 150), (170, 150, 110)); d = ImageDraw.Draw(base); rr = random.Random(9)
    for i in range(22):
        y = 120 + i * 42; d.line([80, y, 880 - rr.randint(0, 200), y], fill=(110, 96, 70), width=7)
    d.rectangle([300, 440, 660, 640], fill=(214, 200, 166))
    f = ImageFont.truetype(SERIF, 150); s = '1921'; d.text((480 - d.textlength(s, font=f) / 2, 450), s, font=f, fill=(60, 40, 24))
    return base


def sc_dubai(u, dur):
    base = grad(PW, PH, (12, 18, 40), (40, 40, 80)); d = ImageDraw.Draw(base); rr = random.Random(2)
    for i in range(50): x, y = rr.uniform(0, PW), rr.uniform(0, 500); d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(230, 230, 250))
    sky = (20, 22, 36)
    for x, w, h in ((40, 90, 300), (150, 70, 420), (240, 110, 360), (640, 90, 460), (740, 120, 340), (870, 80, 280)):
        d.rectangle([x, 900 - h, x + w, 900], fill=sky)
        for wy in range(int(920 - h), 880, 40):
            for wx in range(x + 12, x + w - 12, 26):
                if rr.random() < .35: d.rectangle([wx, wy, wx + 10, wy + 16], fill=WARM)
    pts = [(480, 120), (500, 300), (530, 520), (570, 900), (390, 900), (430, 520), (460, 300)]   # tower (our simple drawing)
    d.polygon(pts, fill=(34, 38, 60), outline=(120, 130, 170)); d.line([480, 60, 480, 140], fill=(160, 170, 210), width=5)
    for y in range(340, 880, 60): d.line([480 - (y - 120) * .1, y, 480 + (y - 120) * .1, y], fill=(90, 100, 140), width=2)
    d.rectangle([0, 900, PW, PH], fill=(16, 30, 50))
    for i in range(6):
        off = (u * 40) % 120
        for x in range(-120, PW, 120): d.arc([x + off, 930 + i * 30, x + off + 60, 945 + i * 30], 200, 340, fill=(120, 140, 200), width=3)
    q = e((u - .3) / .4)
    if q > 0: big(base, '0%', 480, 1020, 120, MINT, q, 1.2 - .2 * q)
    return base


def sc_wear(u, dur):
    base = grad(PW, PH, (24, 60, 46), (10, 26, 20)); d = ImageDraw.Draw(base); light(base, 480, 560, 380, WARM, .25); d = ImageDraw.Draw(base)
    d.polygon([(-40, 720), (PW + 40, 560), (PW + 40, 800), (-40, 960)], fill=SKIN, outline=INKD); d.polygon([(-40, 700), (180, 660), (220, 990), (-40, 1000)], fill=(30, 34, 48))
    placed(base, L['panda'], .36, 560, 690, rot=12)
    sparkles(base, u, [(430, 520, 26), (680, 560, 22), (600, 860, 22)]); return base


SCENES = []
def build_scenes():
    sc = [(0, sc_vault), (T['plan'], sc_title), (T['s1'], sc_buy), (T['grow'], sc_chart), (T['s1b'], sc_taxcut), (T['never'], sc_nosell),
          (T['s2'], sc_bank), (T['loan'], sc_loan), (T['notax'], sc_notax), (T['unworn'], sc_tags), (T['more'], sc_more), (T['vault'], sc_safe),
          (T['port'], sc_port), (T['s3'], sc_hourglass), (T['kids'], sc_heirs), (T['gone'], sc_gone), (T['rule'], sc_1921), (T['dubai'], sc_dubai),
          (T['wear'], sc_wear), (T['adv'], None)]
    for i, (t0, fn) in enumerate(sc):
        t1 = sc[i + 1][0] if i + 1 < len(sc) else T_CARD
        SCENES.append((t0, t1, fn))


def scenes(cv, t):
    XF = .18
    for t0, t1, fn in SCENES:
        if fn is None or t < t0 - XF or t > t1 + XF: continue
        a = e((t - t0 + XF) / XF) * (1 - e((t - t1) / XF)) if t0 > 0 else 1 - e((t - t1) / XF)
        if a <= 0: continue
        u = max(0, t - t0); oy3.draw_panel(cv, fn(u, t1 - t0), a, 1.0 + .06 * cl(u / max(1, t1 - t0)))
    a2 = win(t, T['adv'] - .1, T_CARD + .1, .3, .3)   # our Panda, big, while the disclaimer is said
    if a2 > 0: paste(cv, R_.GL, 540, 870, alpha=a2); placed(cv, L['panda'], .62, 540, 880, alpha=a2)


R_ = None
def init_all():
    global R_
    if R_ is not None: return R_
    r = Reel(S, words, '/home/user/covr-ads/reels/backgrounds/rolex/rolex_02_round_table.jpg', .75,
             [('BUY · BORROW · ', WHITE), ('DIE', MINT)],
             [(0, 'WHY BILLIONAIRES NEVER WEAR THEM'), (T['s1'], 'STEP 1: BUY'), (T['s2'], 'STEP 2: BORROW'), (T['s3'], 'STEP 3: DIE'), (T['dubai'], 'IN DUBAI')],
             [(0.2, T['plan'] - .1, 'ROLEXES THEY NEVER WEAR', WHITE), (T['grow'], T['s1b'] - .1, 'VALUE GOES UP', MINT), (T['tax'], T['never'] - .05, 'SELL = TAX', WHITE),
              (T['never'], T['s2'] - .1, 'SO THEY NEVER SELL', MINT), (T['lender'], T['loan'] - .05, 'CASH AGAINST THE WATCHES', WHITE),
              (T['notax'], T['unworn'] - .1, 'NO TAX ON A LOAN', MINT), (T['unworn'], T['more'] - .05, 'STICKERS STILL ON', WHITE), (T['more'], T['vault'] - .1, 'BIGGER LOAN', MINT),
              (T['port'], T['s3'] - .1, 'GENEVA FREE PORT', WHITE), (T['kids'], T['gone'] - .05, "VALUE ON THAT DAY", WHITE), (T['gone'], T['rule'] - .1, 'TAX ON THE PROFIT: GONE', MINT),
              (T['rule'], T['dubai'] - .1, 'U.S. LAW SINCE 1921', WHITE), (T['dubai'], T['wear'] - .1, '0% INCOME TAX', MINT), (T['wear'], T['adv'] - .1, 'BUY IT. WEAR IT.', MINT),
              (T['adv'], T_CARD - .05, 'NOT TAX ADVICE', WHITE)],
             ([('ROLEX ', WHITE), ('DAYTONA "PANDA"', MINT)], '126500LN  ·  Oystersteel  ·  White dial  ·  40 mm', '140,000', '38,121'),
             SCR + 'bbd/panda.png', T_CARD, dark=185)
    L['panda'] = load_watch(SCR + 'bbd/panda.png', 1000)
    L['notax'] = stamp('INCOME TAX: 0', MINT, 90, -10); L['gone'] = stamp('GONE', RED, 150, -10)
    cia.R_ = r; oy3.R_ = r; cia2.R_ = r
    oy3.MASK = oy3.panel_mask()
    v = Image.new('L', (PW, PH), 0); ImageDraw.Draw(v).rectangle([60, 60, PW - 60, PH - 60], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(90)); vg = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); vg.putalpha(v.point(lambda x: int((255 - x) * .55))); oy3.L['vig'] = vg
    r.scenes = scenes
    if not SCENES: build_scenes()
    R_ = r; return r


if __name__ == '__main__':
    run(init_all, sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None, audio=sys.argv[3] if len(sys.argv) > 3 else None)

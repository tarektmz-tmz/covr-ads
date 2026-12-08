"""Sky-Dweller annual calendar (Saros) explainer, his voice. Own drawings + store photo of 336934 blue Jubilee (AED 97,000).
Usage: python3 saros.py out.mp4 [stills|-] [audio]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story import *
from cmpr import chip, check_line, wpaste, L

S = SCR + 'st/saros/'; os.makedirs(S, exist_ok=True)
IMG = SCR + 'cmp3/skyjub.png'
SCRIPT = ("Most date watches can't count the days in a month. This one can. "
          "See the small windows next to the hour markers? That's the month. One is January. Twelve is December. "
          "On a normal date watch, the 30th of November rolls into the 31st, a day that doesn't exist. "
          "So you fix it by hand after every short month. Five times a year. "
          "The Sky-Dweller knows. At midnight on the 30th, the date jumps to the 1st, and the month moves from 11 to 12. "
          "Rolex calls it Saros, after an ancient eclipse cycle. Just four extra wheels added to the date mechanism. "
          "You correct it once a year, on the 1st of March. Unscrew the crown, turn the bezel to position one, and set the month and the date. "
          "Launched in 2012. Today it runs calibre 9002, with about 72 hours of power reserve. "
          "Sky-Dweller 336934, blue dial, Jubilee bracelet. 97,000 dirhams, available now in Dubai. "
          "How many times a year do you fix your date?")
SAY.update({'30th': 3, '31st,': 3, '1st,': 2, '1st': 2, '11': 3, '12.': 2, '2012.': 4, '9002,': 5, '72': 3, '336934,': 10, '97,000': 5})
words = load_words(S + 'words.txt') if os.path.exists(S + 'words.txt') else estimate_words(SCRIPT)
at = finder(words)
T = dict(cant=at("can't count"), can=at('This one can.'), see=at('See the small'), month=at("That's the month."), jan=at('One is January.'),
         dec=at('Twelve is December.'), normal=at('On a normal'), r31=at('the 31st,'), fix=at('So you fix'), five=at('Five times'),
         knows=at('The Sky-Dweller knows.'), jump=at('the date jumps'), mm=at('and the month moves'), saros=at('Rolex calls it'),
         ecl=at('after an ancient'), four=at('Just four'), once=at('You correct it'), march=at('on the 1st of March.'),
         s1=at('Unscrew the crown,'), s2=at('turn the bezel'), s3=at('and set the month'), y12=at('Launched in 2012.'),
         cal=at('Today it runs'), pr=at('with about 72'), card=at('Sky-Dweller 336934,'))
T_CARD = T['card']
BLUE = (28, 62, 120); MONTHS = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()


def dial(cv, cx, cy, r, a, hi=None, date='30', date_k=0.0, newdate=None, hi2=None, k2=0.0):
    """stylised Sky-Dweller dial: 12 month windows at the hour markers, date window at 3."""
    if a <= 0: return
    ov = layer(); d = ImageDraw.Draw(ov)
    d.ellipse([cx - r - 26, cy - r - 26, cx + r + 26, cy + r + 26], fill=A((200, 204, 210), a))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A(BLUE, a))
    for m in range(1, 13):
        ang = math.radians(m * 30 - 90); x, y = cx + r * .8 * math.cos(ang), cy + r * .8 * math.sin(ang)
        on = (m == hi and (hi2 is None or k2 < .5)) or (m == hi2 and k2 >= .5)
        col = (226, 60, 60) if on else (235, 238, 240)
        if m == 3: x = cx + r * .9
        d.rounded_rectangle([x - 16, y - 24, x + 16, y + 24], radius=5, fill=A(col, a))
    # date window at 3
    x0, y0 = cx + r * .6, cy
    d.rectangle([x0 - 46, y0 - 44, x0 + 46, y0 + 44], fill=A((250, 250, 250), a), outline=A((180, 180, 180), a), width=4)
    cv.alpha_composite(ov)
    cur = date if not newdate or date_k < .5 else newdate
    paste(cv, text_img([(cur, (20, 20, 24))], osw(64, b'Bold'), shadow=False), x0, y0, alpha=a)
    # hands
    ov = layer(); d = ImageDraw.Draw(ov)
    d.line([cx, cy, cx, cy - r * .55], fill=A(WHITE, a), width=14); d.line([cx, cy, cx - r * .5, cy - r * .15], fill=A(WHITE, a), width=10)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=A(WHITE, a)); cv.alpha_composite(ov)
    for m, lab in ((hi, None), (hi2, None)):
        pass


def gear(r, teeth=12):
    im = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = r + 10; pts = []
    for i in range(teeth * 2):
        ang = math.pi * i / teeth; rr = r if i % 2 == 0 else r * .78
        pts += [(c + rr * math.cos(ang - .08), c + rr * math.sin(ang - .08)), (c + rr * math.cos(ang + .08), c + rr * math.sin(ang + .08))]
    d.polygon(pts, fill=(214, 178, 96, 255)); d.ellipse([c - r * .3, c - r * .3, c + r * .3, c + r * .3], fill=(0, 0, 0, 0))
    return im


def date_window(cv, cx, cy, a, a_txt, b_txt, k, bad=False):
    if a <= 0: return
    ov = layer(); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([cx - 170, cy - 140, cx + 170, cy + 140], radius=20, fill=A((248, 248, 248), a), outline=A((160, 160, 160), a), width=6)
    cv.alpha_composite(ov)
    f = osw(190, b'Bold')
    if k < 1: paste(cv, text_img([(a_txt, (20, 20, 24))], f, shadow=False), cx, cy - 260 * e(k), alpha=a * (1 - e(k)))
    if k > 0: paste(cv, text_img([(b_txt, (200, 40, 40) if bad else (20, 20, 24))], f, shadow=False), cx, cy + 260 * (1 - e(k)), alpha=a * e(k))
    if bad and k >= 1:
        ov = layer(); d = ImageDraw.Draw(ov); q = a * cl(k - 1)
        d.line([cx - 200, cy - 170, cx + 200, cy + 170], fill=A(REDX, q), width=18); d.line([cx + 200, cy - 170, cx - 200, cy + 170], fill=A(REDX, q), width=18)
        cv.alpha_composite(ov)


REDX = (226, 72, 62)


def scenes(cv, t):
    CX = W / 2
    # 1 hook
    a = win(t, 0, T['see'] - .1)
    if a > 0:
        placed(cv, L['w'], .62 + .02 * cl(t / 4), CX, 760, alpha=a)
        q = a * e((t - T['cant']) / .3) * (1 - e((t - T['can']) / .25))
        if q > 0: chip(cv, "MOST CAN'T COUNT", CX, 1340, q, REDX, 76)
        if t > T['can']: chip(cv, 'THIS ONE CAN', CX, 1340, a * e((t - T['can']) / .3), MINT, 84)
    # 2 month windows
    a = win(t, T['see'] - .1, T['normal'] - .1)
    if a > 0:
        hi = 1 if t < T['dec'] else 12
        dial(cv, CX, 800, 330, a, hi=hi if t > T['jan'] else None)
        chip(cv, '12 MONTH WINDOWS', CX, 390, a * e((t - T['see']) / .3), MINT, 60)
        if t > T['jan']: chip(cv, '1 = JANUARY' if t < T['dec'] else '12 = DECEMBER', CX, 1300, a * e((t - (T['jan'] if t < T['dec'] else T['dec'])) / .25), WHITE, 72)
    # 3 simple date: 30 -> 31
    a = win(t, T['normal'] - .1, T['fix'] - .1)
    if a > 0:
        chip(cv, 'SIMPLE DATE WATCH', CX, 390, a, WHITE, 60); chip(cv, 'NOVEMBER', CX, 560, a, SOFT, 54)
        k = cl((t - T['r31'] + .3) / .5) + cl((t - T['r31'] - .5) / .3)
        date_window(cv, CX, 820, a, '30', '31', k, bad=True)
        if t > T['r31'] + .6: chip(cv, "DOESN'T EXIST", CX, 1120, a * e((t - T['r31'] - .6) / .3), REDX, 70)
    # 4 five fixes a year
    a = win(t, T['fix'] - .1, T['knows'] - .1)
    if a > 0:
        short = [1, 3, 5, 8, 10]; n = 0
        for i, m in enumerate(MONTHS):
            x = 220 + (i % 3) * 320; y = 520 + (i // 3) * 170
            sel = i in short; idx = short.index(i) if sel else -1
            on = sel and t > T['fix'] + .5 + idx * .35
            n += on
            col = REDX if on else WHITE
            ov = layer(); d = ImageDraw.Draw(ov); d.rounded_rectangle([x - 130, y - 60, x + 130, y + 60], radius=18, fill=A((10, 14, 12), a * .7), outline=A(col, a), width=4); cv.alpha_composite(ov)
            paste(cv, text_img([(m, col)], osw(60, b'Bold')), x, y, alpha=a)
        chip(cv, 'FIX BY HAND', CX, 390, a, WHITE, 60)
        if t > T['five']: paste(cv, text_img([('5', REDX), ('×', WHITE), (' A YEAR', WHITE)], osw(120, b'Bold')), CX, 1300, alpha=a * e((t - T['five']) / .3))
    # 5 Sky-Dweller knows: 30 -> 1, month 11 -> 12
    a = win(t, T['knows'] - .1, T['saros'] - .1)
    if a > 0:
        chip(cv, 'SKY-DWELLER', CX, 390, a, MINT, 64)
        dial(cv, CX, 800, 330, a, hi=11, date='30', date_k=cl((t - T['jump']) / .4), newdate='1', hi2=12, k2=cl((t - T['mm']) / .4))
        if t > T['jump']: chip(cv, '30 NOV TO 1 DEC', CX, 1300, a * e((t - T['jump']) / .3), WHITE, 72)
    # 6 Saros: eclipse + four wheels
    a = win(t, T['saros'] - .1, T['once'] - .1)
    if a > 0:
        u = t - T['saros']; ov = layer(); d = ImageDraw.Draw(ov)
        d.ellipse([CX - 180, 620, CX + 180, 980], fill=A((246, 206, 110), a))
        mx = CX + 380 - 380 * e(cl((t - T['ecl']) / 1.4)); d.ellipse([mx - 176, 624, mx + 176, 976], fill=A((14, 16, 20), a))
        glow_comp(cv, ov, 8)
        paste(cv, text_img([('SAROS', MINT)], osw(130, b'Bold')), CX, 400, alpha=a * e(u / .3))
        if t > T['ecl']: chip(cv, 'NAMED AFTER AN ECLIPSE CYCLE', CX, 520, a * e((t - T['ecl']) / .3), WHITE, 46)
        if t > T['four']:
            for i in range(4):
                q = a * e((t - T['four'] - i * .2) / .3)
                if q > 0: paste(cv, gear(70).rotate((t - T['four']) * 60 * (1 if i % 2 else -1), resample=Image.BICUBIC), 210 + i * 220, 1180, alpha=q)
            chip(cv, '+ 4 WHEELS', CX, 1340, a * e((t - T['four'] - .6) / .3), MINT, 72)
    # 7 once a year, 1 March, steps
    a = win(t, T['once'] - .1, T['y12'] - .1)
    if a > 0:
        paste(cv, text_img([('1', MINT), ('×', WHITE), (' A YEAR', WHITE)], osw(120, b'Bold')), CX, 420, alpha=a * e((t - T['once']) / .3))
        if t > T['march']:
            q = a * e((t - T['march']) / .3); ov = layer(); d = ImageDraw.Draw(ov)
            d.rounded_rectangle([CX - 170, 560, CX + 170, 800], radius=24, fill=A((248, 248, 248), q)); d.rectangle([CX - 170, 560, CX + 170, 630], fill=A(REDX, q)); cv.alpha_composite(ov)
            paste(cv, text_img([('MARCH', WHITE)], osw(48, b'Bold'), shadow=False), CX, 595, alpha=q)
            paste(cv, text_img([('1', (20, 20, 24))], osw(140, b'Bold'), shadow=False), CX, 712, alpha=q)
        for i, (key, txt) in enumerate((('s1', 'UNSCREW THE CROWN'), ('s2', 'BEZEL TO POSITION 1'), ('s3', 'SET MONTH & DATE'))):
            check_line(cv, txt, 960 + i * 110, a * e((t - T[key]) / .25))
    # 8 2012, calibre 9002, 72 h
    a = win(t, T['y12'] - .1, T_CARD + .1)
    if a > 0:
        placed(cv, L['w'], .42, CX, 760, alpha=a * .9)
        paste(cv, text_img([('SINCE ', WHITE), ('2012', MINT)], osw(96, b'Bold')), CX, 410, alpha=a * e((t - T['y12']) / .3))
        if t > T['cal']: paste(cv, text_img([('CALIBRE ', WHITE), ('9002', MINT)], osw(84, b'Bold')), CX, 1180, alpha=a * e((t - T['cal']) / .3))
        if t > T['pr']:
            k = e((t - T['pr']) / 1.2); ov = layer(); d = ImageDraw.Draw(ov); x0, x1, y = 200, 880, 1300
            d.rounded_rectangle([x0, y - 22, x1, y + 22], radius=22, outline=A(WHITE, a), width=4); d.rounded_rectangle([x0 + 6, y - 16, x0 + 6 + (x1 - x0 - 12) * k, y + 16], radius=16, fill=A(MINT, a))
            cv.alpha_composite(ov); chip(cv, f'{int(72 * k)} HOURS POWER RESERVE', CX, 1380, a, WHITE, 48)


R_ = None
def init_all():
    global R_
    if R_ is not None: return R_
    r = Reel(S, words, '/home/user/covr-ads/reels/backgrounds/rolex/rolex_06_window.jpg', .7,
             [('IT KNOWS ', WHITE), ('NOVEMBER HAS 30 DAYS', MINT)], [(0, 'ROLEX SKY-DWELLER · ANNUAL CALENDAR')], [],
             ([('ROLEX ', WHITE), ('SKY-DWELLER', MINT), (' 336934', WHITE)], 'Blue dial · Jubilee bracelet', '97,000', '26,413'),
             IMG, T_CARD, dark=185)
    L['w'] = load_watch(IMG, 1000)
    import cmpr; cmpr.R_ = r; r.scenes = scenes; R_ = r; return r


if __name__ == '__main__':
    run(init_all, sys.argv[1], sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != '-' else None, audio=sys.argv[3] if len(sys.argv) > 3 else None)

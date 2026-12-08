"""Generic same-price comparison reel (his voice). Usage: python3 cmpx.py <pair> out.mp4 [stills] [audio]
pair = rb_sd | ld_sky | dt_dd. Timing from st/<pair>/words.txt (real voice) or an estimate (silent preview)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story import *
from cmpr import wpaste, chip, check_line, specs, mask_round, L, WARM

IMG = SCR + 'cmp3/'
BGS = '/home/user/covr-ads/reels/backgrounds/rolex/'
SKY = (70, 140, 210); SEA = (24, 70, 100); GOLDC = (214, 178, 96)

PAIRS = {
 'rb_sd': dict(
  bg=BGS + 'rolex_01_wave_counter.jpg',
  head=[('SAME PRICE. ', WHITE), ('SKY OR SEA?', MINT)], kick='GMT-MASTER II VS SEA-DWELLER',
  script=("Same price. Both steel and gold. Two very different tools. Which one is yours? "
          "This is the GMT-Master II Root Beer, 126711CHNR. 40 millimetres, steel and Everose gold, a brown and black ceramic bezel. Made for pilots. "
          "And this is the Sea-Dweller, 126603. 43 millimetres, steel and yellow gold, waterproof to 1,220 metres, with a helium escape valve. Made for divers. "
          "One tracks a second time zone. The other is built for saturation diving. "
          "Inside, the GMT runs calibre 3285. The Sea-Dweller runs calibre 3235. Both give about 70 hours of power reserve. "
          "Root Beer, 85,000 dirhams. Sea-Dweller, 85,000. "
          "Sky or sea, which one is yours?"),
  say={'126711CHNR': 12, '126603': 8, '40': 2, '43': 3, '1,220': 7, '3285': 7, '3235': 7, '70': 2, '85,000.': 4, '85,000': 4},
  A=dict(key='rb', png='rootbeer.png', name='GMT-MASTER II  126711CHNR', short='ROOT BEER', price=85000,
         intro='This is the', specs=[('40 millimetres', '40 MM'), ('steel and Everose', 'STEEL & EVEROSE GOLD'), ('a brown and', 'BROWN & BLACK CERAMIC BEZEL'), ('Made for pilots', 'MADE FOR PILOTS')]),
  B=dict(key='sd', png='seadweller.png', name='SEA-DWELLER  126603', short='SEA-DWELLER', price=85000,
         intro='And this is', specs=[('43 millimetres', '43 MM'), ('steel and yellow', 'STEEL & YELLOW GOLD'), ('waterproof to', '1,220 M WATERPROOF'), ('with a helium', 'HELIUM ESCAPE VALVE')]),
  hook=[('Same price.', 'AED 85,000 EACH'), ('Both steel and', 'BOTH STEEL & GOLD'), ('Two very different', 'TWO DIFFERENT TOOLS')],
  contrast=('One tracks', 'The other is', 'SECOND TIME ZONE', 'SATURATION DIVING', SKY, SEA),
  inside='Inside, the', calA=('runs calibre 3285', '3285', 70), calB=('Sea-Dweller runs calibre', '3235', 70),
  pA='Root Beer, 85,000', pB='Sea-Dweller, 85,000.', end='Sky or sea,',
  q=[('SKY ', WHITE), ('OR ', WHITE), ('SEA?', MINT)]),
 'ld_sky': dict(
  bg=BGS + 'rolex_05_wave_wall.jpg',
  head=[('SAME PRICE. ', WHITE), ('NEW OR COMPLICATED?', MINT)], kick='LAND-DWELLER VS SKY-DWELLER',
  script=("Same price, to the dirham. Rolex's newest watch, against one of its most complicated. Which one is yours? "
          "This is the Land-Dweller 40, 127334. New in 2025. Steel and white gold, a fluted bezel, and the new Flat Jubilee bracelet. "
          "And this is the Sky-Dweller, 336934. 42 millimetres, a blue dial, two time zones and an annual calendar. "
          "One beats at 5 hertz, with the new Dynapulse escapement. The other's bezel chooses what the crown sets. "
          "Inside, the Land-Dweller runs calibre 7135, about 66 hours of power reserve. The Sky-Dweller runs calibre 9002, about 72 hours. "
          "Land-Dweller, 89,500 dirhams. Sky-Dweller, 89,500. "
          "New or complicated, which one is yours?"),
  say={'127334': 10, '336934': 10, '40,': 2, '2025.': 4, '42': 3, '5': 1, '7135,': 7, '66': 3, '9002,': 5, '72': 3, '89,500': 6, '89,500.': 6},
  A=dict(key='ld', png='landdweller.png', name='LAND-DWELLER 40  127334', short='LAND-DWELLER 40', price=89500,
         intro='This is the', specs=[('New in 2025.', 'NEW IN 2025'), ('Steel and white', 'STEEL & WHITE GOLD'), ('a fluted bezel,', 'FLUTED BEZEL'), ('and the new', 'FLAT JUBILEE BRACELET')]),
  B=dict(key='sky', png='skyoy.png', name='SKY-DWELLER  336934', short='SKY-DWELLER', price=89500,
         intro='And this is', specs=[('42 millimetres,', '42 MM'), ('a blue dial,', 'BLUE DIAL'), ('two time zones', 'TWO TIME ZONES'), ('an annual calendar.', 'ANNUAL CALENDAR')]),
  hook=[('Same price, to', 'AED 89,500 EACH'), ("Rolex's newest watch,", 'THE NEWEST'), ('against one of', 'VS THE COMPLICATED')],
  contrast=('One beats at', "The other's bezel", '5 HZ · DYNAPULSE', 'RING COMMAND BEZEL', MINT, SKY),
  inside='Inside, the', calA=('runs calibre 7135,', '7135', 66), calB=('runs calibre 9002,', '9002', 72),
  pA='Land-Dweller, 89,500 dirhams.', pB='Sky-Dweller, 89,500.', end='New or complicated,',
  q=[('NEW ', WHITE), ('OR ', WHITE), ('COMPLICATED?', MINT)]),
 'dt_dd': dict(
  bg=BGS + 'rolex_02_round_table.jpg',
  head=[('SAME GOLD. ', WHITE), ('SAME PRICE.', MINT)], kick='DAYTONA VS DAY-DATE 40',
  script=("Same gold. Same size. Same price. Which one is yours? "
          "This is the Cosmograph Daytona, 126508. 40 millimetres of 18 carat yellow gold, a white dial and a tachymeter bezel. Made for the race track. "
          "And this is the Day-Date 40, 228238. The same 18 carat yellow gold, a white dial, the day written in full, on the President bracelet. "
          "One times your lap. The other tells you what day it is. "
          "Inside, the Daytona runs calibre 4131, about 72 hours of power reserve. The Day-Date runs calibre 3255, about 70 hours. "
          "Daytona, 210,000 dirhams. Day-Date, 210,000. "
          "Track or boardroom, which one is yours?"),
  say={'126508.': 10, '228238.': 10, '40': 2, '18': 2, '4131,': 7, '3255,': 7, '72': 3, '70': 2, '210,000': 7, '210,000.': 7},
  A=dict(key='dt', png='daytona.png', name='COSMOGRAPH DAYTONA  126508', short='DAYTONA', price=210000,
         intro='This is the', specs=[('40 millimetres of', '40 MM'), ('18 carat yellow', '18 CT YELLOW GOLD'), ('a tachymeter bezel.', 'TACHYMETER BEZEL'), ('Made for the', 'MADE FOR THE TRACK')]),
  B=dict(key='dd', png='daydate.png', name='DAY-DATE 40  228238', short='DAY-DATE 40', price=210000,
         intro='And this is', specs=[('The same 18', '18 CT YELLOW GOLD'), ('dial, the day', 'WHITE DIAL'), ('the day written', 'DAY WRITTEN IN FULL'), ('on the President', 'PRESIDENT BRACELET')]),
  hook=[('Same gold.', 'SAME 18 CT YELLOW GOLD'), ('Same size.', 'SAME SIZE: 40 MM'), ('Same price.', 'AED 210,000 EACH')],
  contrast=('One times your', 'The other tells', 'TIMES YOUR LAP', 'TELLS YOU THE DAY', REDP if False else (226, 84, 72), GOLDC),
  inside='Inside, the', calA=('runs calibre 4131,', '4131', 72), calB=('runs calibre 3255,', '3255', 70),
  pA='Daytona, 210,000 dirhams.', pB='Day-Date, 210,000.', end='Track or boardroom,',
  q=[('TRACK ', WHITE), ('OR ', WHITE), ('BOARDROOM?', MINT)]),
}

PAIR = sys.argv[1] if __name__ == '__main__' else os.environ.get('PAIR', 'rb_sd')
os.environ['PAIR'] = PAIR
C = PAIRS[PAIR]
S = SCR + f'st/{PAIR}/'; os.makedirs(S, exist_ok=True)
SAY.update(C['say'])
words = load_words(S + 'words.txt') if os.path.exists(S + 'words.txt') else estimate_words(C['script'])
at = finder(words)
A_, B_ = C['A'], C['B']
T = dict(hook=[at(p) for p, _ in C['hook']], which=at('Which one is'), a=at(A_['intro']), b=at(B_['intro']),
         sa=[at(p) for p, _ in A_['specs']], sb=[at(p) for p, _ in B_['specs']],
         c1=at(C['contrast'][0]), c2=at(C['contrast'][1]), ins=at(C['inside']), ca=at(C['calA'][0]), cb=at(C['calB'][0]),
         p1=at(C['pA']), p2=at(C['pB']), end=at(C['end']))
T_CARD = T['end']


def panel(col, u, label_t):
    p = Image.new('RGBA', (500, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    for y in range(760):
        k = y / 760; d.line([0, y, 500, y], fill=(int(lerp(col[0], col[0] * .25, k)), int(lerp(col[1], col[1] * .25, k)), int(lerp(col[2], col[2] * .25, k)), 255))
    for i in range(8):
        y = (u * 60 + i * 95) % 760; d.line([30, y, 470, y], fill=(255, 255, 255, 18), width=2)
    return mask_round(p)


def power_bar(cv, x, y, hrs, k, a, w=380):
    ov = layer(); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([x - w / 2, y - 20, x + w / 2, y + 20], radius=20, outline=A(WHITE, a), width=4)
    d.rounded_rectangle([x - w / 2 + 6, y - 14, x - w / 2 + 6 + (w - 12) * k * hrs / 72, y + 14], radius=14, fill=A(MINT, a))
    cv.alpha_composite(ov); chip(cv, f'{int(hrs * k)} HOURS', x, y + 70, a, WHITE, 44)


def scenes(cv, t):
    CX = W / 2
    a = win(t, 0, T['a'] - .1, .3, .3)
    if a > 0:
        s = 1 - .04 * cl(t / max(1, T['a']))
        wpaste(cv, A_['key'], 300, 640, .34 * s, a); wpaste(cv, B_['key'], 780, 640, .34 * s, a)
        for i, ((_, txt), t0) in enumerate(zip(C['hook'], T['hook'])): check_line(cv, txt, 1040 + i * 95, a * e((t - t0) / .25))
        qv = a * e((t - T['which']) / .3)
        if qv > 0: paste(cv, text_img([('VS', MINT)], osw(140, b'Bold')), CX, 640, alpha=qv, scale=1.3 - .3 * qv)
    for side, (W_, t0, t1, sp) in enumerate(((A_, T['a'], T['b'], T['sa']), (B_, T['b'], T['c1'], T['sb']))):
        a = win(t, t0 - .1, t1 - .1, .3, .3)
        if a <= 0: continue
        u = t - t0; dx = 140 if side == 0 else -140
        wpaste(cv, W_['key'], 540 + dx * (1 - e(u / .6)), 700, .5 + .02 * cl(u / 6), a)
        chip(cv, W_['name'], CX, 360, a * e(u / .3), MINT, 56)
        specs(cv, list(zip(sp, [x for _, x in W_['specs']])), 120, 1090, t)
    a = win(t, T['c1'] - .1, T['ins'] - .1, .3, .3)
    if a > 0:
        u = t - T['c1']; _, _, la, lb, ca, cb = C['contrast']
        for side, (t0, col, key, lab) in enumerate(((T['c1'], ca, A_['key'], la), (T['c2'], cb, B_['key'], lb))):
            q = a * e((t - t0 + .05) / .35)
            if q <= 0: continue
            x = 285 + side * 510; paste(cv, panel(col, u, t0), x, 780, alpha=q)
            placed(cv, L[key], .27, x, 760 + 8 * math.sin(u * 2 + side), alpha=q); chip(cv, lab, x, 1220, q, WHITE, 46)
    a = win(t, T['ins'] - .1, T['p1'] - .1, .3, .3)
    if a > 0:
        u = t - T['ins']; q = e((u - .2) / .8)
        for key, x, (ph, cal, hrs), t0 in ((A_['key'], 300, C['calA'], T['ca']), (B_['key'], 780, C['calB'], T['cb'])):
            wpaste(cv, key, x, 600, .28, a)
            if t > t0:
                k = e((t - t0) / .35); paste(cv, text_img([('CALIBRE ', WHITE), (cal, MINT)], osw(64, b'Bold')), x, 1010, alpha=a * k)
                power_bar(cv, x, 1120, hrs, e((t - t0 - .3) / 1.2), a * k)
    a = win(t, T['p1'] - .1, T_CARD + .1, .3, .3)
    if a > 0:
        for W_, x, t0 in ((A_, 300, T['p1']), (B_, 780, T['p2'])):
            q = e((t - t0 + .1) / .35); wpaste(cv, W_['key'], x, 700, .34, a * (.5 + .5 * q)); val = W_['price']
            if q > 0:
                v = int(val * e((t - t0) / .9)); v = round(v, -2) if v < val else v
                paste(cv, text_img([(f'AED {v:,}', MINT)], osw(70, b'Bold')), x, 1180, alpha=a * q)
                chip(cv, W_['short'], x, 1090, a * q, WHITE, 44)


class R3(Reel):
    def endcard(self, cv, t):
        k = e((t - self.T_CARD) / .45)
        if k <= 0: return
        wpaste(cv, A_['key'], 300, 720, .38, k); wpaste(cv, B_['key'], 780, 720, .38, k)
        paste(cv, text_img([('VS', MINT)], osw(110, b'Bold')), W / 2, 720, alpha=k)
        paste(cv, text_img(C['q'], osw(86, b'Bold')), W / 2, 310, alpha=e((t - self.T_CARD - .2) / .35))
        for im, y, d in zip(self.CARD, (1160, 1240, 1345), (.4, .6, .9)): paste(cv, im, W / 2, y, alpha=e((t - self.T_CARD - d) / .4))
        paste(cv, self.LOGO, W / 2, 1560, alpha=e((t - self.T_LAST - .3) / .4))


R_ = None
def init_all():
    global R_
    if R_ is not None: return R_
    r = R3(S, words, C['bg'], .7, C['head'], [(0, C['kick'])], [],
           ([(A_['short'], MINT), (' OR ', WHITE), (B_['short'], MINT)], 'Comment below  ·  Available now in Dubai', '0', '0'),
           IMG + A_['png'], T_CARD, dark=190)
    r.CARD = [r.CARD[0], r.CARD[1], text_img([('REACH OUT  ·  DM OR WHATSAPP', WHITE)], osw(42, b'SemiBold'))]
    for W_ in (A_, B_):
        L[W_['key']] = load_watch(IMG + W_['png'], 1000); L[W_['key'] + '_sk'] = sketch(L[W_['key']])
    import cmpr; cmpr.R_ = r; r.scenes = scenes; R_ = r; return r


if __name__ == '__main__':
    run(init_all, sys.argv[2], sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '-' else None, audio=sys.argv[4] if len(sys.argv) > 4 else None)

"""'Many Rolex drop in value' guide reel (Tarek 29 Dec). Red half = money falling, green half = the guide. His avatar, no music.
AV=<dir of cut-out pngs> python3 reel.py OUT.mp4 [t1,t2 stills]   (words.json + voice.wav here)"""
import sys, os, math, json, subprocess, re
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE + '../lost_value_reel')
import build as B, screens as SC
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
W, H, FPS = 1080, 1920, 30; AV = os.environ.get('AV', '') + '/'; TMP = os.environ.get('TMPD', '/tmp') + '/'
F, fit, txt, box, put, paste, e, back, cl = B.F, B.fit, B.txt, B.box, B.put, B.paste, B.e, B.back, B.cl
WH, RED, GREEN, YEL, INK, GREY, GOLD, UP = B.WHITE, B.RED, B.GREEN, B.YEL, B.INK, B.GREY, (214, 178, 96), (30, 170, 105)
words = json.load(open(HERE + 'words.json')); VEND = 33.7; TOTAL = 36.2
cln = lambda x: re.sub(r"[^a-z']", '', x.lower())
def at(p, after=0):
    p = [cln(x) for x in p.split()]
    for i in range(len(words) - len(p) + 1):
        if words[i][1] >= after and all(cln(words[i + j][0]) == p[j] for j in range(len(p))): return words[i][1]
    raise KeyError(p)
T1 = at('lots of people') - .08; T2 = at('even if') - .1; T3 = at("I've listed") - .08; T4 = at('In fact') - .1; T4b = at('teaching') - .12; T4c = at('what they can') - .1
T5 = at('Inside') - .1; T6 = at('the ones that hold') - .1; T7 = at('Plus') - .1; T8 = at('Comment') - .1; T9 = VEND - .1
CUT = [0, T1, T2, T3, T4, T5, T6, T7, T8, 99]
BG = ['rolex_01_wave_counter', 'rolex_05_wave_wall', 'rolex_02_round_table', 'rolex_06_window', 'rolex_03_green_chairs', 'rolex_04_green_chairs_sq', 'rolex_01_wave_counter', 'rolex_02_round_table', 'rolex_05_wave_wall']
A = {}
def redden(im):
    im = ImageChops.multiply(im, Image.new('RGB', im.size, (158, 62, 58))); return ImageEnhance.Contrast(im).enhance(1.12)
def pill(t, c, s=84, fg=WH): i = txt(t, F(s), fg); b = box(i.width + 80, i.height + 56, c + (255,), 30); put(b, i, b.height / 2); return b
def phone(im):
    im = im.convert('RGB'); c = box(648, im.height + 28, (18, 18, 16), 46); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 34, fill=255); c.paste(im, (44, 44), m); return c
LG = Image.open(HERE + '../remakes/assets/awc_white.png').convert('RGBA'); LG = LG.crop(LG.getbbox())
def lg(w, col=None):
    i = LG.resize((w, round(LG.height * w / LG.width)), Image.LANCZOS)
    if col: x = Image.new('RGBA', i.size, col + (255,)); x.putalpha(i.getchannel('A')); return x
    return i
GW = ['4_skydweller_336239_black_oysterflex', '2_skydweller_336938_black_jubilee', '3_submariner_126618ln_black']
VAL = (13240, 13300, 12240)
def init():
    A['bg'] = [redden(B.bgload(n)) if i < 4 else B.bgload(n) for i, n in enumerate(BG)]
    A['w1'] = B.cut(GW[1], 600); A['w1r'] = [A['w1'].rotate(a, Image.BICUBIC, expand=True) for a in range(20, -31, -2)]
    A['many'] = pill('MANY ROLEX', INK, 110); A['drop'] = pill('DROP IN VALUE', RED, 118)
    A['blind'] = pill('BUYING BLIND', INK, 100); w = B.cut(GW[2], 640); A['w2'] = w.filter(ImageFilter.GaussianBlur(17)); A['q'] = txt('?', F(300), WH, 10)
    b = box(740, 520, WH, 30); put(b, B.crownimg(120), 100); put(b, txt('BOUGHT AT THE BOUTIQUE', F(58, 'SemiBold'), INK), 215); d = ImageDraw.Draw(b)
    [d.line((80, y, 720, y), fill=(214, 208, 196), width=3) for y in (268, 380)]; put(b, txt('NEW   ·   BOX   ·   PAPERS', F(52, 'SemiBold'), GREY), 324); A['rec'] = b
    st = Image.new('RGBA', (640, 190)); d = ImageDraw.Draw(st); d.rounded_rectangle((6, 6, 633, 183), 24, fill=(255, 255, 255, 255), outline=RED + (255,), width=13); put(st, txt('STILL LOST', F(120), RED), 95); A['st'] = st.rotate(9, Image.BICUBIC, expand=True)
    A['store'] = pill('FROM THE ROLEX STORE', INK, 88); A['w3'] = [B.cut(n, 470) for n in GW]
    # guide
    g = Image.open(HERE + '../retail_reel/guide/g1.png').convert('RGB'); A['g1'] = phone(g.resize((620, round(g.height * 620 / g.width)), Image.LANCZOS).crop((0, 0, 620, 900)))
    gl = Image.new('RGBA', (W, H)); ImageDraw.Draw(gl).ellipse((40, 200, 1040, 1180), fill=(255, 214, 120, 165)); A['glow'] = gl.filter(ImageFilter.GaussianBlur(110))
    A['side'] = [phone(k).resize((520, 804), Image.LANCZOS).rotate(a, Image.BICUBIC, expand=True) for k, a in ((SC.winners(9), 14), (SC.lists(2), -14))]
    b = Image.new('RGBA', (860, 540)); d = ImageDraw.Draw(b); d.rounded_rectangle((0, 0, 859, 539), 46, fill=(20, 19, 15, 255), outline=GOLD + (255,), width=7); b.alpha_composite(lg(140, GOLD), (58, 46)); i = txt('FREE COURSE', F(60, 'SemiBold'), WH); b.alpha_composite(i, (802 - i.width, 78))
    put(b, fit('PRIORITY CLIENT', 740, 140, GOLD), 300); put(b, txt('AT ANY AUTHORIZED DEALER', F(56, 'SemiBold'), WH), 440); A['card'] = b
    A['cta'] = pill('COMMENT ROLEX', YEL, 132, INK); b = box(640, 170, (0, 120, 240), 60); put(b, txt('YOU GOT THE LINK', F(76), WH), b.height / 2); A['dm'] = b
    A['send'] = pill("AND WE'LL SEND YOU THE LINK", GREEN, 66); A['awc'] = lg(130)
_l = {}
def lost(i, v):
    b = box(312, 225, WH, 24); put(b, fit(('SKY-DWELLER', 'SKY-DWELLER', 'SUBMARINER')[i], 280, 52, INK), 66); put(b, txt(('WHITE GOLD', 'YELLOW GOLD', 'YELLOW GOLD')[i], F(37, 'SemiBold'), GREY), 118); put(b, fit(f'-${v:,}', 280, 88, RED), 200); return b
def savings(u, v):
    b = box(430, 440, WH, 30); put(b, txt('YOUR SAVINGS', F(54, 'SemiBold'), GREY), 88); d = ImageDraw.Draw(b); d.rounded_rectangle((78, 150, 412, 236), 42, fill=(232, 228, 220))
    x = 78 + max(84, round(334 * (1 - .82 * u))); d.rounded_rectangle((78, 150, x, 236), 42, fill=tuple(int(a * (1 - u) + c * u) for a, c in zip(UP, RED))); put(b, fit(f'-${v:,}' if v else 'SAFE?', 370, 122, RED if v else GREEN), 350); return b
def curve(cv, P, u, c, w=18):
    """line that draws itself, with an arrow head"""
    L = [math.dist(P[i], P[i + 1]) for i in range(len(P) - 1)]; left = sum(L) * cl(u); q = [P[0]]
    for i, l in enumerate(L):
        if left <= 0: break
        k = min(1, left / l); q.append((P[i][0] + (P[i + 1][0] - P[i][0]) * k, P[i][1] + (P[i + 1][1] - P[i][1]) * k)); left -= l
    if len(q) < 2: return
    l = Image.new('RGBA', (W, H)); ImageDraw.Draw(l).line(q, fill=c + (255,), width=w, joint='curve'); (a, b), (x, y) = q[-2:]; t = math.atan2(y - b, x - a)
    ImageDraw.Draw(l).polygon([(x + 48 * math.cos(t), y + 48 * math.sin(t))] + [(x + 46 * math.cos(t + k), y + 46 * math.sin(t + k)) for k in (2.3, -2.3)], fill=c + (255,)); cv.alpha_composite(l)
G = []
for i, w in enumerate(words):
    brk = i and (words[i][1] - words[i - 1][2] > .22 or cln(w[0]) in ('even', 'inside', 'plus', 'comment'))
    if G and len(G[-1]) < 3 and not brk and len(' '.join(words[j][0] for j in G[-1] + [i])) <= 18: G[-1].append(i)
    else: G.append([i])
NUM = {}   # spoken numbers shown as figures
def shown(j):
    k = [cln(words[x][0]) for x in range(j, min(j + 2, len(words)))]
    if k[0] in ('ten', 'twelve', 'fifteen'): return {'ten': '$10,000', 'twelve': '$12,000', 'fifteen': '$15,000'}[k[0]]
    if k[0] in ('thousand', 'dollars'): return None
    return words[j][0].upper()
def caption(cv, t):
    g = [g for g in G if words[g[0]][1] - .03 <= t]
    if not g or t > VEND - .15: return
    g = g[-1]
    if t > words[g[-1]][2] + .45: return
    z = [(shown(j), j) for j in g]; z = [x for x in z if x[0]]
    if not z:
        z = [(shown(g[0] - k), g[0] - k) for k in (1, 2) if shown(g[0] - k)][:1]
    act = [j for _, j in z if words[j][1] - .03 <= t]; hi = act[-1] if act else z[0][1]; ims = [txt(s, F(88), YEL if j == hi else WH, 8) for s, j in z]; tw = sum(i.width for i in ims) + 18 * (len(ims) - 1); k = min(1, 860 / tw); x = W / 2 - tw * k / 2
    for im in ims: paste(cv, im, x + im.width * k / 2, 1628, 1, k); x += (im.width + 18) * k
_n = None
def him(cv, t, dy=0, a=1):
    global _n
    if _n is None: _n = len(os.listdir(AV))
    im = Image.open(AV + f'{min(_n - 1, max(0, int(t * 25))):05d}.png'); paste(cv, im, W / 2, H + 60 - im.height / 2 + dy, a)
def bgim(i, t):
    im = A['bg'][i]; u = cl((t - CUT[i]) / 7); z = 1 + .09 * u; cw, ch = W * 1.06 / z, H * 1.06 / z; x, y = (im.width - cw) / 2, (im.height - ch) / 2; return im.resize((W, H), Image.BILINEAR, box=(x, y, x + cw, y + ch))
def pop(cv, im, x, y, d, a=1): paste(cv, im, x, y, a * e(d / .16), .6 + .4 * back(d / .3)) if d > 0 else None
def slam(cv, im, x, y, d): paste(cv, im, x, y, e(d / .1), 1.9 - .9 * e(d / .2)) if d > 0 else None
def shake(d, k=16): return (k * math.sin(d * 70) * math.exp(-d * 9), k * math.cos(d * 55) * math.exp(-d * 9)) if d > 0 else (0, 0)
def frame(t):
    i = max(j for j in range(9) if t >= CUT[j]); s = CUT[i]; d = t - s; cv = bgim(i, t)
    if i == 4 and d < .45:      # red bursts open into green
        m = Image.new('L', (W // 4, H // 4), 0); r = 560 * e(d / .45); ImageDraw.Draw(m).ellipse((135 - r, 175 - r, 135 + r, 175 + r), fill=255); cv = Image.composite(cv, bgim(3, t), m.resize((W, H)).filter(ImageFilter.GaussianBlur(14)))
    cv = cv.convert('RGBA'); sh = (0, 0)
    if i == 0:
        dr = at('drop') - .05; curve(cv, [(60, 330), (250, 420), (380, 380), (560, 640), (680, 600), (975, 1010)], .35 * e(t / .5) + .65 * e((t - dr) / .45), RED, 20)
        u = e((t + .12) / .4); v = cl((t - dr) / .3) ** 2; y = 640 - (1 - u) * 700 + v * 110 + (0 if v < 1 else 8 * math.sin((t - dr) * 5)); a = min(25, int(25 * cl((t - dr + .1) / .5) + 0))
        w = A['w1r'][a]
        for k in (3, 2, 1): paste(cv, w, 540 - k * 14, y - k * 85, .15 * max(1 - u, math.sin(math.pi * cl((t - dr) / .45))) * 2)
        paste(cv, w, 540, y); paste(cv, A['many'], 540, 310, 1, .85 + .15 * back((t + .15) / .3)); sh = shake(t - dr - .28, 22); slam(cv, A['drop'], 540, 1045, t - dr - .12)
    if i == 1:
        lo = at('lose about') ; te = at('ten thousand') - .05; pop(cv, A['blind'], 540, 305, d - .02); pop(cv, A['w2'], 300, 700 + 8 * math.sin(d * 3), d - .05)
        k = at('blindly'); pop(cv, A['q'], 300, 700, t - k + .3); rk = at('risking') - .1; u = e((t - rk - .3) / 3.2)
        if t > rk: v = int(10000 * e((t - lo) / .9) // 100 * 100) if t > lo else 0; pop(cv, savings(max(u * .55, cl((t - lo) / .8)) if t > lo else u * .55, v), 770, 690, t - rk)
        sh = shake(t - te - .15, 12)
    if i == 2:
        k = at('Rolex boutique'); q = back(d / .35); paste(cv, A['rec'], 540, 610 - (1 - q) * 500, e(d / .1)); v = txt(f'-${int(10000 * e((d - .25) / .7) // 100 * 100):,}', F(138), RED); paste(cv, v, 540, 800 - (1 - q) * 500, e((d - .2) / .15)); slam(cv, A['st'], 640, 985, t - k); sh = shake(t - k - .15, 20)
    if i == 3:
        pop(cv, A['store'], 540, 300, d - .05); nt = [at('many sport'), at('sport models'), at('that lose')]; ct = [at('twelve') - .1, at('twelve') + .15, at('to fifteen')]
        for j in range(3):
            x = 205 + j * 335; q = (t - nt[j] + .1) / .4
            if q > 0:
                paste(cv, A['w3'][j], x, 640 - (1 - back(q)) * 620 + 6 * math.sin(t * 2.4 + j), e(q * 3)); u = (t - ct[j]) / .8
                if u > 0: pop(cv, lost(j, int(VAL[j] * e(u) // 10 * 10) if u < 1 else VAL[j]), x, 975, t - ct[j])
        sh = shake(t - ct[2] - .1, 12)
    if i == 4:
        paste(cv, A['glow'], 540, 960, e((d - .1) / .5) * (.85 + .15 * math.sin(t * 3))); g = at('complete guide') - .1; f = e((t - at('guide') + .15) / .5)
        if t < T4b:
            for k, x in ((0, 540 - 325 * f), (1, 540 + 325 * f)): paste(cv, A['side'][k], x, 690, f)
            q = back((d - .12) / .45); z = e((t - T4b + .2) / .2); paste(cv, A['g1'], 540, 700 + (1 - q) * 700, e(d / .2), (.94 + .012 * d))
        else:
            for a0, a1, fn in ((T4b, T4c, lambda u: SC.lists(u * 1.6)), (T4c, 99, lambda u: SC.market(u * 1.6, up=True))):
                if a0 <= t < a1 + .2: q = e((t - a0) / .3); z = e((t - a1) / .2); paste(cv, phone(fn(t - a0)), 540 + (1 - q) * 900 - z * 900, 700, q * (1 - z), .93)
    if i == 5: q = e(d / .3); paste(cv, phone(SC.verdict(d, at('to buy', T5) - s - .05, at('to skip') - s)), 540 + (1 - q) * 900, 700, q, .93 + .012 * d); sh = shake(t - at('to buy', T5) - .1, 9) if t < at('to skip') else shake(t - at('to skip') - .15, 16)
    if i == 6:
        curve(cv, [(40, 1120), (190, 980), (330, 1040), (520, 760), (700, 820), (985, 300)], e(d / 1.7), UP, 22); q = e(d / .3); paste(cv, phone(SC.winners(d * 1.3)), 500, 720 + (1 - q) * 300, q, .84 + .012 * d)
    if i == 7:
        k = at('becoming a') - .05; u = cl((d - .0) / .5); sx = abs(math.cos(math.pi * 1.5 * (1 - e(u)))) if u < 1 else 1; c = A['card']; c = c.resize((max(8, int(c.width * max(.02, sx))), c.height), Image.BILINEAR)
        pc = t - at('priority'); sc = 1 + .06 * math.sin(math.pi * cl(pc / .35)) if pc > 0 else 1
        if u >= 1:   # light sweep
            m = Image.new('L', c.size, 0); x = -200 + 1300 * cl((pc + .1) / .8); ImageDraw.Draw(m).polygon([(x, 0), (x + 110, 0), (x - 60, 540), (x - 170, 540)], fill=95); m = ImageChops.multiply(m.filter(ImageFilter.GaussianBlur(14)), c.getchannel('A')); c = c.copy(); wl = Image.new('RGBA', c.size, (255, 240, 200, 255)); wl.putalpha(m); c.alpha_composite(wl)
        o = Image.new('RGBA', (c.width + 80, c.height + 80)); a = Image.new('L', o.size, 0); a.paste(c.getchannel('A').point(lambda v: v // 2), (40, 58)); o.putalpha(a.filter(ImageFilter.GaussianBlur(16))); o.alpha_composite(c, (40, 40)); paste(cv, o.rotate(4 + 1.5 * math.sin(d * 2), Image.BICUBIC, expand=True), 540, 640, e(d / .12), sc)
    if i == 8:
        slam(cv, A['cta'], 540, 350, d - .0); b = box(890, 190, WH, 95); g = ImageDraw.Draw(b); g.ellipse((60, 60, 190, 190), fill=GREEN); l = lg(84); b.alpha_composite(l, (83, 125 - l.height // 2)); k = at('ROLEX', T8); n = min(5, max(0, int((t - k + .1) / .07)))
        if n: z = txt('ROLEX'[:n], F(114), INK); b.alpha_composite(z, (232, 125 - z.height // 2))
        if n < 5 or int(t * 3) % 2: x = 232 + (F(114).getlength('ROLEX'[:n]) + 10 if n else 0); g.rectangle((x, 78, x + 6, 172), fill=GREY)
        z = txt('Post', F(68), (0, 120, 240) if n == 5 else (150, 190, 235)); b.alpha_composite(z, (770, 125 - z.height // 2)); pop(cv, b, 540, 610, d - .06); pop(cv, A['dm'], 640, 840, t - at('send you'))
        z = e((t - T9 + .05) / .3)
    if t < VEND + 1: him(cv, t, 0, 1 - e((t - T9 - .05) / .3))
    if t > T9: q = (t - T9 - .05) / .4; paste(cv, A['g1'], 540, 1235 + 1000 * (1 - back(q)), e(q * 3), .66); pop(cv, A['send'], 540, 1640, t - T9 - .3)
    else: caption(cv, t)
    cv = cv.convert('RGB')
    if abs(sh[0]) + abs(sh[1]) > .8: z = 24; cv = cv.resize((W, H), Image.BILINEAR, box=(z + sh[0], z + sh[1], W - z + sh[0], H - z + sh[1]))
    return cv
def chunk(a):
    i0, i1, p = a; ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', p], stdin=subprocess.PIPE)
    for i in range(i0, i1): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__ == '__main__':
    if len(sys.argv) > 2: init(); [frame(float(x)).save(TMP + f'nr_{x}.jpg', quality=88) for x in sys.argv[2].split(',')]; sys.exit()
    n = round(TOTAL * FPS); K = 16; st = math.ceil(n / K)
    with Pool(4, initializer=init) as p: parts = p.map(chunk, [(k * st, min(n, (k + 1) * st), TMP + f'np_{k:02d}.mp4') for k in range(K)], 1)
    open(TMP + 'np.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', TMP + 'np.txt', '-i', HERE + 'voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{TOTAL}', '-movflags', '+faststart', sys.argv[1]], check=True); print('done')

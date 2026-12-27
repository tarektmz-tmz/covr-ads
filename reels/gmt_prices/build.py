"""GMT-Master II price reel (Tarek 27 Dec): one watch stays still, the bezel spins, model + price change. No voice, no music: bezel clicks only.
Watches/prices = WATCHES (check against Shopify before posting). python3 build.py OUT.mp4 | python3 build.py still 0.2,3 PREFIX | python3 build.py cover OUT.jpg"""
import sys, os, wave, subprocess, numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + '/../../stories/video')
from styles import *
D = os.path.dirname(os.path.abspath(__file__))
WATCHES = [('blnr3', 'BATMAN', '126710BLNR  ·  Oyster', 68000, (58, 120, 215)), ('vtnr', 'SPRITE', '126720VTNR  ·  Jubilee', 69000, (30, 160, 80)),
           ('blnr2', 'BATGIRL', '126710BLNR  ·  Jubilee', 75000, (58, 120, 215)), ('grnr', 'BRUCE WAYNE', '126710GRNR  ·  Jubilee', 84000, (150, 156, 164)),
           ('chnr', 'ROOT BEER', '126711CHNR  ·  Oyster', 85000, (205, 120, 80)), ('gold', 'STEEL & GOLD', '126713GRNR  ·  Jubilee', 86000, (225, 175, 80)),
           ('blro', 'PEPSI', '126710BLRO  ·  Jubilee', 115000, (215, 55, 65))]
N = len(WATCHES); CX, CY, SC = 540, 1245, .88; R0, R1 = 327 * SC, 462 * SC
HOLD, SPIN = 1.15, .8; INTRO = .45; WHIP = 1.25; ENDT = 4.6
usd = lambda a: round(a / 3.6725)
# events: (start, duration, from, to, turns)
EV = [(INTRO + i * WHIP / (N - 1), WHIP / (N - 1), N - 1 - i, N - 2 - i, 1) for i in range(N - 1)]
t = INTRO + WHIP + HOLD + .15
for i in range(N - 1): EV.append((t, SPIN, i, i + 1, 1)); t += SPIN + HOLD
TE = t + .35; SEC = TE + ENDT
ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(cl(x))
def spin_pos(t):
    """total bezel angle in turns; the whip is one continuous move"""
    a = (N - 1) * .5 * ease((t - INTRO) / WHIP) * 2
    for s, d, *_ in EV[N - 1:]: a += ease((t - s) / d)
    return a
def canvas(k):
    n, *_, col = WATCHES[k]; im = Image.open(f'{D}/src/{n}.png').convert('RGBA'); s = round(1920 * SC); im = im.resize((s, s), Image.LANCZOS)
    L = Image.new('RGBA', (W, H)); ox, oy = round(CX - CENT[n][0] * SC), round(CY - CENT[n][1] * SC); L.paste(im, (ox, oy))
    a = np.asarray(L).astype(np.float32); al = a[..., 3] / 255; y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    fade = np.clip((y - 745) / 120, 0, 1) * np.clip((1890 - y) / 230, 0, 1); fade = fade * fade * (3 - 2 * fade); al = al * fade
    g = cv2.GaussianBlur(al, (0, 0), 26) * .5 + cv2.GaussianBlur(al, (0, 0), 85) * .55; c = np.array(col, np.float32)
    bg = np.array([10, 12, 12], np.float32) + g[..., None] * c * .85
    return bg * (1 - al[..., None]) + a[..., :3] * al[..., None]
CENT = {n: (960, 790) for n, *_ in WATCHES}
if os.path.exists(D + '/src/centres.json'): CENT.update(json.load(open(D + '/src/centres.json')))
PA = 2400; PR = int(R1 - R0 + 5)
th = np.arange(PA) / PA * 2 * np.pi; rr = R0 - 2 + np.arange(PR)
mx = (CX + rr[None] * np.cos(th)[:, None]).astype(np.float32); my = (CY + rr[None] * np.sin(th)[:, None]).astype(np.float32)
y0, y1, x0, x1 = int(CY - R1 - 3), int(CY + R1 + 4), int(CX - R1 - 3), int(CX + R1 + 4)
yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); RAD = np.hypot(xx - CX, yy - CY); ANG = (np.arctan2(yy - CY, xx - CX) % (2 * np.pi)) / (2 * np.pi) * PA
RM = (np.clip(RAD - R0 + 1, 0, 1) * np.clip(R1 - RAD + 1, 0, 1))[..., None]; RX = (RAD - R0 + 2).astype(np.float32)
C, P = {}, {}
def prep():
    for k in range(N): C[k] = canvas(k); P[k] = cv2.remap(C[k], mx, my, cv2.INTER_LINEAR)
def state(t):
    for s, d, a, b, _ in EV:
        if t < s: return a, a, 0.
        if t < s + d: return a, b, (t - s) / d
    return N - 1, N - 1, 0.
TX = {}
def text(k):
    if k not in TX: n, nick, ref, *_ = WATCHES[k]; TX[k] = (txt(nick, O(104), WHITE, 3), txt(ref, I(33, 'Medium'), (190, 194, 192), 1))
    return TX[k]
def digits(sz, col, wt='Bold'):
    key = ('d', sz, col)
    if key not in TX:
        f = O(sz, wt); w = max(f.getlength(str(i)) for i in range(10)) + sz * .03; h = round(sz * 1.12); st = Image.new('L', (round(w), h * 11)); d = ImageDraw.Draw(st); b = f.getbbox('0')
        for i in range(11): d.text((w / 2, i * h + h / 2), str(i % 10), font=f, fill=255, anchor='mm')
        TX[key] = (st, round(w), h)
    return TX[key]
def price(fr, a, b, q, y, sz, col, pre):
    """odometer: every digit that changes rolls to its new value, right digits first"""
    st, dw, h = digits(sz, col); f = O(sz); sa, sb = f'{a:06d}', f'{b:06d}'; la, lb = len(str(a)), len(str(b)); u = ease(q); L = la + (lb - la) * u; cw = f.getlength(',')
    pi = TX.setdefault(('p', pre, sz), txt(pre, O(round(sz * (.52 if len(pre) > 1 else 1)), 'Medium' if len(pre) > 1 else 'Bold'), GOLD if len(pre) > 1 else col)); gap = sz * (.2 if len(pre) > 1 else .02)
    tot = pi.width + gap + L * dw + cw; x = W / 2 - tot / 2; ya = round(y - h / 2)
    fr.alpha_composite(pi, (round(x), round(y + sz * .36 - pi.height) if len(pre) > 1 else round(y - pi.height / 2))); x += pi.width + gap + L * dw + cw
    for j in range(5, -1, -1):
        if j == 2: x -= cw; ImageDraw.Draw(fr).text((x, y), ',', font=f, fill=col + (255,), anchor='lm')
        n = 6 - j; vis = cl(L - n + 1)
        if vis <= 0: break
        x -= dw * vis; da, db = int(sa[j]), int(sb[j]); de = (db - da) % 10; de = de - 10 if b < a and de else de
        v = (da + de * ease(q * 1.25 - .05 * (n - 1))) % 10; o = v * h; m = st.crop((0, round(o), dw, round(o) + h)); arr = np.asarray(m).astype(np.float32)
        if v % 1 > .01: ed = np.clip(np.minimum(np.arange(h), h - 1 - np.arange(h)) / (h * .22), 0, 1)[:, None]; arr = arr * ed
        g = Image.new('RGBA', m.size, col + (0,)); g.putalpha(Image.fromarray((arr * vis).astype(np.uint8))); fr.alpha_composite(g, (round(x), ya))
def al(im, a):
    if a >= .99: return im
    o = im.copy(); o.putalpha(o.getchannel('A').point(lambda v: int(v * a))); return o
TOP = None
def frame(t, cover=False):
    global TOP
    if not C: prep()
    a, b, q = state(t); m = ease((q - .3) / .4); base = C[a] if m <= 0 else C[b] if m >= 1 else C[a] * (1 - m) + C[b] * m; base = base.copy()
    ang = spin_pos(t); sp = abs(spin_pos(t + 1 / 60) - spin_pos(t - 1 / 60))
    if sp > 1e-4:
        pol = P[a] if m <= 0 else P[b] if m >= 1 else P[a] * (1 - m) + P[b] * m; k = max(1, int(min(sp, .16) * PA * .6)) | 1
        pol = np.concatenate([pol[-300:], pol, pol[:301]]); pol = cv2.blur(pol, (1, k)); 
        im = cv2.remap(pol, RX, ((ANG - ang * PA) % PA + 300).astype(np.float32), cv2.INTER_LINEAR); base[y0:y1, x0:x1] = base[y0:y1, x0:x1] * (1 - RM) + im * RM
    fr = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
    if TOP is None: TOP = [awc(62), txt('ROLEX GMT-MASTER II', I(38, 'SemiBold'), GOLD, 7)]
    put(fr, TOP[0], 262); put(fr, TOP[1], 348)
    for kk, w in ((a, 1 - ease(q * 2.2)), (b, ease(q * 2.2 - 1.1))) if a != b else ((a, 1),):
        if w > .01: x = text(kk); put(fr, al(x[0], w), 442); put(fr, al(x[1], w), 742)
    pa, pb = WATCHES[a][3], WATCHES[b][3]; price(fr, pa, pb, q, 562, 120, WHITE, "AED"); price(fr, usd(pa), usd(pb), q, 664, 58, (214, 217, 215), '$')
    if t > TE - .4 and not cover: fr = end(fr, t - TE + .4)
    return fr
E_ = {}
def end(fr, t):
    if not E_:
        E_['bg'] = Image.new('RGBA', (W, H), (11, 13, 13, 255)); y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.clip(1 - np.sqrt(((x - 540) / 900) ** 2 + ((y - 900) / 1100) ** 2), 0, 1)[..., None]
        E_['bg'] = Image.fromarray((np.array([10, 12, 12]) + r * np.array([34, 38, 35])).astype(np.uint8)).convert('RGBA'); E_['h'] = [txt('ROLEX GMT-MASTER II', I(38, 'SemiBold'), GOLD, 7), txt('AVAILABLE NOW IN DUBAI', O(80), WHITE, 1)]
        for k, (n, nick, ref, p, col) in enumerate(WATCHES):
            r = Image.new('RGBA', (900, 122)); d = ImageDraw.Draw(r); d.line((0, 121, 900, 121), fill=(255, 255, 255, 34), width=2)
            s = Image.open(f'{D}/src/{n}.png').convert('RGBA'); cx, cy = CENT[n]; s = s.crop((cx - 560, cy - 470, cx + 560, cy + 470)); s = s.resize((round(1120 * 110 / 940), 110), Image.LANCZOS)
            mk = Image.new('L', (s.width * 4, 440)); ImageDraw.Draw(mk).ellipse((s.width * 2 - 214, 6, s.width * 2 + 214, 434), fill=255); mk = mk.resize(s.size, Image.LANCZOS); s.putalpha(Image.fromarray(np.minimum(np.asarray(mk), np.asarray(s.getchannel('A'))))); r.alpha_composite(s, (0, 5))
            i = fit(nick, 270, 52, WHITE, O, 'SemiBold'); r.alpha_composite(i, (150, 61 - i.height // 2)); i = txt(f'AED {p:,}', O(54), WHITE); r.alpha_composite(i, (742 - i.width, 61 - i.height // 2)); i = txt(f'${usd(p):,}', I(32, 'Medium'), (190, 194, 192)); r.alpha_composite(i, (900 - i.width, 63 - i.height // 2)); E_[k] = r
        c = E_['cta'] = card(900, 96, GOLD + (255,), 48, 0); put(c, txt('DM me  ·  WhatsApp in bio', I(40), INK), 84); E_['g'] = row(txt('Comment', I(36, 'Medium'), WHITE), txt('GUIDE', I(40), GOLD, 2), txt('for my Rolex Buying Guide', I(36, 'Medium'), WHITE), gap=10)
    fr = Image.blend(fr, E_['bg'], ease(t / .4))
    def up(im, y, q):
        k = e(q)
        if k > 0: put(fr, al(im, k), y + 26 * (1 - k))
    up(TOP[0], 262, (t - .3) / .3); up(E_['h'][0], 348, (t - .35) / .3); up(E_['h'][1], 438, (t - .4) / .3)
    for k in range(N): up(E_[k], 590 + k * 128, (t - .55 - .1 * k) / .3)
    up(E_['cta'], 1536, (t - 1.5) / .3); up(E_['g'], 1652, (t - 2.0) / .3); return fr
SR = 44100; rng = np.random.default_rng(4)
def sound(path):
    out = np.zeros(int(SR * SEC)); 
    def add(s, t, v): i = int(SR * t); m = min(len(s), len(out) - i); out[i:i + m] += v * s[:m]
    def band(x, lo, hi): f = np.fft.rfft(x); fq = np.fft.rfftfreq(len(x), 1 / SR); f *= 1 / (1 + (lo / np.maximum(fq, 1)) ** 4) / (1 + (fq / hi) ** 4); return np.fft.irfft(f, len(x))
    nm = lambda x: x / abs(x).max()
    def click(p=1.):   # one ratchet step of a metal bezel
        n = int(SR * .05); t = np.arange(n) / SR; x = band(rng.standard_normal(n), 1800, 8000) * np.exp(-t / .0022)
        for f, a, d in ((2650, .5, .007), (4300, .35, .005), (6900, .2, .003)): x += 1.6 * a * np.sin(2 * np.pi * f * p * t) * np.exp(-t / d)
        return nm(x)
    def lock():        # bezel lands: heavier double click with a low body
        n = int(SR * .3); t = np.arange(n) / SR; x = .9 * np.sin(2 * np.pi * 150 * t) * np.exp(-t / .035) + .5 * np.sin(2 * np.pi * 620 * t) * np.exp(-t / .018); c = click(.8); x[:len(c)] += c; i = int(SR * .028); x[i:i + len(c)] += .5 * c; return nm(x)
    def whoosh(d): n = int(SR * d); x = band(rng.standard_normal(n), 250, 2200); return nm(x * np.sin(np.pi * np.linspace(0, 1, n)) ** 2)
    def shine(): 
        n = int(SR * 1.5); t = np.arange(n) / SR; x = np.zeros(n)
        for i, f in enumerate((1318, 1976, 2637, 3951)): s = int(SR * .05 * i); x[s:] += np.sin(2 * np.pi * f * t[:n - s]) * np.exp(-t[:n - s] / .4) * np.minimum(1, t[:n - s] / .004) / (1 + i * .5)
        return nm(x)
    tt = np.arange(0, TE, 1 / 2000); sp = np.array([spin_pos(x) for x in tt]) * 24; st = np.floor(sp + 1e-6); last = -1
    for i in np.nonzero(np.diff(st) > 0)[0]:
        if tt[i] - last > .014: add(click(rng.uniform(.94, 1.06)), tt[i], .30 + .1 * rng.random()); last = tt[i]
    add(whoosh(WHIP), INTRO, .22); add(lock(), INTRO + WHIP - .06, .75)
    for s, d, *_ in EV[N - 1:]: add(whoosh(d), s, .16); add(lock(), s + d * .9, .72)
    add(shine(), EV[-1][0] + SPIN * .92, .30); add(whoosh(.45), TE - .4, .3)
    for k in range(N): add(click(1.1), TE - .4 + .6 + .1 * k, .32)
    add(lock(), TE - .4 + 1.55, .6); add(shine(), TE - .4 + 2.05, .26)
    out = np.tanh(out * 1.15); out *= .89 / abs(out).max(); w = wave.open(path, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes()); w.close()
def cover(out):
    fr = Image.fromarray((prep() or C[N - 1]).clip(0, 255).astype(np.uint8)).convert('RGBA'); put(fr, awc(66), 330); put(fr, txt('ROLEX GMT-MASTER II', I(40, 'SemiBold'), GOLD, 7), 425); put(fr, fit('7 PRICES IN DUBAI', 880, 150, WHITE, O), 560); fr.convert('RGB').save(out, quality=93)
if __name__ == '__main__':
    if sys.argv[1] == 'still': [frame(float(x)).convert('RGB').save(f'{sys.argv[3]}{x}.jpg', quality=92) for x in sys.argv[2].split(',')]; print('sec', SEC, 'TE', TE, [round(x[0], 2) for x in EV[N - 1:]]); sys.exit()
    if sys.argv[1] == 'cover': cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == 'part':
        k, n, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; F = int(SEC * FPS); a, b = F * k // n, F * (k + 1) // n
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(a, b): ff.stdin.write(frame(i / FPS).convert('RGB').tobytes())
        ff.stdin.close(); ff.wait(); sys.exit()
    out = sys.argv[1]; T = out + '_parts'; os.makedirs(T, exist_ok=True); sound(T + '/s.wav'); ps = [subprocess.Popen([sys.executable, __file__, 'part', str(k), '4', f'{T}/{k}.mp4']) for k in range(4)]; assert not any(p.wait() for p in ps)
    open(T + '/l.txt', 'w').writelines(f"file '{os.path.abspath(T)}/{k}.mp4'\n" for k in range(4))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', T + '/l.txt', '-i', T + '/s.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    import shutil; shutil.rmtree(T); print(out, SEC)

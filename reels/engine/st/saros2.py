"""Sky-Dweller annual calendar (Saros) v2: everything animated on our real store photo of the 336934 black Jubilee (AED 93,000).
The date disc rolls inside the window, the red month window moves between the hour apertures, the bezel turns (3D tilt, lifted),
the crown unscrews. Beats follow Tarek's reference reel (own script, own visuals, store price).
Usage: python3 saros2.py out.mp4 [stills|-] [audio]      (words from st/saros2/words.txt if present, else estimated)"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story import *
import cv2
SK = SCR + 'sky2/'; sys.path.insert(0, SK)
from digits import digit_mask, engraved

S = SCR + 'st/saros2/'; os.makedirs(S, exist_ok=True)
IMG = SK + 'w.png'
SCRIPT = ("It knows November has 30 days. That red window is the month. One is January. Twelve is December. "
          "Now it's midnight on November 30th. The date jumps to one. The window moves from eleven to twelve. "
          "A simple date watch shows 31, a day that doesn't exist. It can't count the days in a month. "
          "You fix it after every short one. That's five times a year. The Sky-Dweller needs it once. "
          "The name Saros comes from an eclipse cycle. Rolex needed just four extra wheels for it. "
          "The one fix comes on March 1st. Turn the bezel to position one. Unscrew the crown. Set month and date. "
          "The bezel came first, in 2007, on the Yacht-Master II. Saros followed in 2012, with calibre 9001. "
          "380 parts, seven patents. The Babylonians knew the cycle. Edmond Halley named it Saros. "
          "Sky-Dweller 336934, black dial, Jubilee. 93,000 dirhams, available now in Dubai. "
          "How often did you fix yours? This one? Once a year.")
SAY.update({'30': 2, '30th': 3, '31': 3, '1st': 2, '2007': 4, '2012': 4, '9001': 4, '380': 5, '336934': 10, '93,000': 4, 'II': 1})
words = load_words(S + 'words.txt') if os.path.exists(S + 'words.txt') else estimate_words(SCRIPT)
at = finder(words)
T = dict(k30=at('It knows'), days=at('30 days.', end=True), month=at('That red window'), jan=at('One is January.'), dec=at('Twelve is December.'),
         mid=at("Now it's midnight"), jump=at('The date jumps'), mv=at('The window moves'), simple=at('A simple date'), s31=at('shows 31,'),
         dne=at("a day that doesn't"), cant=at("It can't count"), fix=at('You fix it'), five=at("That's five times"),
         once=at('The Sky-Dweller needs'), name=at('The name Saros'), ecl=at('from an eclipse'), four=at('Rolex needed'),
         march=at('The one fix'), bez=at('Turn the bezel'), crown=at('Unscrew the crown.'), setm=at('Set month and'),
         y07=at('The bezel came'), ym=at('on the Yacht-Master'), y12=at('Saros followed'), cal=at('with calibre'),
         parts=at('380 parts,'), pat=at('seven patents.'), bab=at('The Babylonians'), hal=at('Edmond Halley'),
         card=at('Sky-Dweller 336934,'), price=at('93,000 dirhams,'), q=at('How often'), this=at('This one?'), oay=at('Once a year.'))
END = words[-1]['e']
RED_UI = (232, 72, 62)
MON = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()

# ------------------------------------------------------------------ watch model (store photo, 1920 px)
CX, CY, RW = 959.6, 792.0, 331.0
DR = (1161, 765, 1259, 833)          # date window paper (x0, y0, x1, y1)
def mpos(k):
    a = math.radians(-90 + 30 * k - 0.7); return CX + RW * math.cos(a), CY + RW * math.sin(a)


def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


def blend(dst, src, x, y, alpha=1.0):
    """alpha-blend float RGBA src onto uint8 RGBA dst at integer top-left (x, y), clipped."""
    h, w = src.shape[:2]; Hh, Ww = dst.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(Ww, x + w), min(Hh, y + h)
    if x0 >= x1 or y0 >= y1 or alpha <= 0: return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]; d = dst[y0:y1, x0:x1].astype(np.float32)
    a = s[..., 3:4] / 255 * alpha
    d[..., :3] = d[..., :3] * (1 - a) + s[..., :3] * a; d[..., 3:4] = np.maximum(d[..., 3:4], a * 255)
    dst[y0:y1, x0:x1] = d.clip(0, 255).astype(np.uint8)


def fix_date(arr, box, txt, h=None):
    """remove the printed date in box=(x0,y0,x1,y1) of a store photo and print txt with our numerals (same look)."""
    x0, y0, x1, y1 = box; rgb = arr[..., :3].astype(np.float32); L = rgb.mean(2)
    sub = L[y0:y1, x0:x1] < 150; lab, n = ndi.label(sub); objs = ndi.find_objects(lab); keep = np.zeros_like(sub)
    for i, sl in enumerate(objs):
        if (lab[sl] == i + 1).sum() > 60 and sl[0].start > 2 and sl[0].stop < sub.shape[0] - 2 and sl[1].start > 2 and sl[1].stop < sub.shape[1] - 2:
            keep |= lab == i + 1
    ys, xs = np.where(keep); bx0, bx1, by0, by1 = xs.min(), xs.max(), ys.min(), ys.max()
    part = rgb[y0:y1, x0:x1]; far = ~ndi.binary_dilation(keep, iterations=8); sy, sx = np.mgrid[0:y1 - y0, 0:x1 - x0]
    ok = far & (part.mean(2) > 200); M = np.c_[np.ones(ok.sum()), sx[ok], sy[ok], sx[ok] ** 2, sy[ok] ** 2]; plane = np.zeros_like(part)
    for ch in range(3):
        co, *_ = np.linalg.lstsq(M, part[..., ch][ok], rcond=None)
        plane[..., ch] = co[0] + co[1] * sx + co[2] * sy + co[3] * sx ** 2 + co[4] * sy ** 2
    plane += np.random.default_rng(2).normal(0, 1.5, plane.shape[:2])[..., None]
    mk = ndi.gaussian_filter(ndi.binary_dilation(keep, iterations=7).astype(np.float32), 2)[..., None]
    arr[y0:y1, x0:x1, :3] = (part * (1 - mk) + plane * mk).clip(0, 255).astype(np.uint8)
    hh = h or (by1 - by0 + 1); spr, pad = engraved(digit_mask(txt, h=hh)); s = np.asarray(spr).astype(np.float32)
    blend(arr, s, round(x0 + (bx0 + bx1) / 2 - spr.width / 2), y0 + by0 - pad)
    return x0 + (bx0 + bx1) / 2, y0 + (by0 + by1) / 2


def bracelet_fade(arr, top=80, ramp=230, bot=1560, ramp2=220):
    y = np.arange(arr.shape[0], dtype=np.float32)[:, None]
    f = smooth((y - top) / ramp) * smooth((bot - y) / ramp2)
    arr[..., 3] = (arr[..., 3] * f).astype(np.uint8)


class Watch:
    def __init__(self):
        base = np.asarray(Image.open(SK + 'base.png').convert('RGBA')).copy(); bracelet_fade(base)
        yy, xx = np.mgrid[:1920, :1920]; rr = np.hypot(xx - CX, yy - CY)
        m = (np.clip(rr - 400.5, 0, 1) * np.clip(481.5 - rr, 0, 1))
        self.BEZ = base.copy(); self.BEZ[..., 3] = (base[..., 3] * m).astype(np.uint8)
        # bezel seat (seen only when the bezel is lifted): dark brushed steel with a lit inner lip
        seat = (rr > 403) & (rr < 479); ang = np.arctan2(yy - CY, xx - CX)
        v = 46 + 30 * np.cos(ang + 2.3) + 26 * np.exp(-((rr - 408) / 3.5) ** 2) - 20 * np.exp(-((rr - 476) / 3) ** 2)
        body = base.copy(); body[seat, :3] = np.clip(v[seat], 0, 255).astype(np.uint8)[:, None]
        self.BODY = body
        # digit sprites
        self.dig = {}
        # month sprite + glow
        spr = Image.open(SK + 'red_spr.png').convert('RGBA'); self.SPR = {}
        for k in range(1, 13):
            self.SPR[k] = np.asarray(spr.rotate(-30 * (k - 8), resample=Image.BICUBIC)).astype(np.float32)
        g = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); g.alpha_composite(spr, (40, 40))
        ga = g.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, v * 2))
        gl = Image.new('RGBA', (160, 160), (255, 70, 55, 0)); gl.putalpha(ga); self.GLOW = np.asarray(gl).astype(np.float32)
        # crown: the grooved part turns (cylindrical remap, ridge period ~0.2 rad), the domed end stays
        self.CRX, self.CRY0, self.CRY1 = 1443, 712, 898
        self.CR = base[self.CRY0:self.CRY1, self.CRX:1540].astype(np.float32)
        self.CR_yc, self.CR_R, self.CR_D = 803.5 - self.CRY0, 80.0, 0.2

    def dsprite(self, txt):
        if txt not in self.dig:
            spr, pad = engraved(digit_mask(txt)); self.dig[txt] = (np.asarray(spr).astype(np.float32), pad)
        return self.dig[txt]

    def render(self, st):
        img = self.BODY.copy()
        # ---- date (roll inside the window)
        x0, y0, x1, y1 = DR; reg = img[y0:y1, x0:x1].copy(); hh = y1 - y0 + 10
        a_txt, b_txt, k = st['date']
        for txt, dy in ((a_txt, -k * hh), (b_txt, (1 - k) * hh)) if k > 0 else ((a_txt, 0),):
            if txt is None: continue
            s, pad = self.dsprite(txt)
            blend(reg, s, round(1208 - s.shape[1] / 2 - x0), round(775 - pad - y0 + dy))
        if k > 0:   # depth shading of the disc while it moves
            sh = np.ones((y1 - y0, 1, 1), np.float32); yv = np.linspace(-1, 1, y1 - y0)[:, None, None]
            sh = 1 - .22 * math.sin(math.pi * k) * yv ** 2
            reg[..., :3] = (reg[..., :3] * sh).clip(0, 255).astype(np.uint8)
        img[y0:y1, x0:x1] = reg
        # ---- month window(s)
        for mk, a in st['month']:
            if a <= 0: continue
            px, py = mpos(mk); s = self.SPR[mk]
            blend(img, s, round(px - s.shape[1] / 2), round(py - s.shape[0] / 2), a)
            if st['glow'] > 0:
                g = self.GLOW; blend(img, g, round(px - 80), round(py - 80), a * st['glow'] * .4)
        # ---- crown (turns + comes out)
        d, roll = st['crown']
        if d > 0.01 or abs(roll) > 1e-3:
            y0c, y1c, xc = self.CRY0, self.CRY1, self.CRX; h_ = y1c - y0c
            yl = np.arange(h_, dtype=np.float32); s_ = np.clip((yl - self.CR_yc) / self.CR_R, -.999, .999)
            r = roll % self.CR_D; ph = np.arcsin(s_) + r; ph = np.where(ph > math.asin(.95), ph - self.CR_D, ph)
            src = np.clip(self.CR_yc + self.CR_R * np.sin(ph), 0, h_ - 1)
            gw = 1490 - xc; mapy = np.repeat(src[:, None], gw, 1).astype(np.float32)
            mapx = np.repeat(np.arange(gw, dtype=np.float32)[None, :], h_, 0)
            cr = self.CR.copy(); rows = slice(727 - y0c, 881 - y0c)
            rem = cv2.remap(self.CR[..., :3], mapx, mapy, cv2.INTER_LINEAR)
            cr[rows, :gw, :3] = rem[rows]
            img[y0c:y1c, xc:] = 0
            di = int(round(d))
            if di > 0:   # stem in the gap
                yy = np.linspace(-1, 1, 64)[:, None]; v = 40 + 150 * np.clip(1 - yy ** 2, 0, 1) ** 1.5 * (.7 + .3 * np.exp(-((yy + .35) / .2) ** 2))
                stem = np.zeros((64, di + 3, 4), np.float32); stem[..., :3] = v[..., None]; stem[..., 3] = 255
                blend(img, stem, xc - 2, 772)
            blend(img, cr, xc + di, y0c)
        return img


# ------------------------------------------------------------------ timeline (state of the watch)
def date_at(t):
    """(text_a, text_b, k) where k is the roll progress from a to b."""
    def roll(a, b, t0, dur=.32):
        k = (t - t0) / dur
        if k <= 0: return (a, None, 0)
        if k >= 1: return (b, None, 0)
        return (a, b, ease_io(k))
    t1 = T['days'] - .05
    if t < t1:   # ticks 1 -> 30 during the opening line, slowing at the end
        p = cl((t - .1) / (t1 - .1)); n = 1 + int(29 * (1 - (1 - p) ** 2.2) + 1e-6)
        n = min(n, 30); return (str(n), None, 0)
    if t < T['setm']:
        return roll('30', '1', T['jump'] + .12)
    # setting: fast spin to 1
    seq = ['1', '25', '26', '27', '28', '29', '30', '31', '1']; t0 = T['setm'] + .15; step = min(.17, (T['y07'] - T['setm'] - .35) / 8)
    i = int((t - t0) // step)
    if i < 0: return ('1', None, 0)
    if i >= len(seq) - 1: return ('1', None, 0)
    k = ((t - t0) - i * step) / step
    return (seq[i], seq[i + 1], ease_io(cl(k / .8)))


MONTH_SEQ = None
def month_seq():
    global MONTH_SEQ
    if MONTH_SEQ is None:
        q = [(-1, 11), (T['jan'] + .05, 1), (T['dec'] + .05, 12), (T['mid'] + .05, 11), (T['mv'] + .45, 12)]
        d = (T['once'] - T['fix']) / 5.2
        for i, m in enumerate((2, 4, 6, 9, 11)): q.append((T['fix'] + .15 + i * d, m))
        q.append((T['march'] - .3, 12))
        MONTH_SEQ = q
    return MONTH_SEQ


def month_at(t):
    q = month_seq(); cur = q[0]
    for i, (t0, m) in enumerate(q):
        if t >= t0: cur = (i, m)
    i, m = cur
    if i == 0: return [(m, 1.0)]
    t0 = q[i][0]; k = cl((t - t0) / .22); prev = q[i - 1][1]
    return [(prev, 1 - k), (m, k)] if k < 1 else [(m, 1.0)]


def glow_at(t):
    return max(win(t, T['month'], T['jan'] + .6, .3, .3), win(t, T['mv'] + .3, T['simple'] - .2, .2, .3) * .8,
               win(t, T['fix'], T['once'], .2, .3) * .7, .25 * win(t, T['jan'], T['mid'], .2, .3))


def crown_at(t):
    a = T['crown'] + .15
    d = 22 * e((t - a) / .9) * (1 - e((t - T['y07'] - .1) / .5))
    roll = -2.6 * math.pi * e((t - a) / 1.1)
    t0 = T['setm'] + .15; roll += -3.2 * math.pi * cl((t - t0) / (8 * min(.17, (T['y07'] - T['setm'] - .35) / 8)))
    return d, roll


def bezel_at(t):
    if t > T['y07'] + .45: return 0.0
    return 10.29 * e((t - T['bez'] - .55) / .9)


DEF = dict(wx=CX, wy=820., s=.8, ox=540., oy=1020., tilt=0., lift=0., alpha=1.)
KEYS = None
def keys():
    global KEYS
    if KEYS is None:
        K = [(0, 0, dict(s=.7, oy=1050)),
             (.05, T['month'] - .2, dict(s=.8, oy=1020)),
             (T['month'] - .15, .75, dict(wx=mpos(11)[0] + 40, wy=mpos(11)[1] + 30, s=2.0, ox=540, oy=1000)),
             (T['jan'] - .3, .6, dict(wx=CX + 20, wy=600, s=1.45, oy=1000)),
             (T['mid'] - .25, .7, dict(wx=1195, wy=799, s=2.35, ox=470, oy=1000)),
             (T['mv'] - .1, .65, dict(wx=1020, wy=650, s=1.3, ox=540, oy=1000)),
             (T['simple'] - .3, .6, dict(wx=CX, wy=820, s=.47, ox=290, oy=1150)),
             (T['cant'] - .3, .6, dict(s=.6, ox=540, oy=1090)),
             (T['name'] - .25, .5, dict(s=.6, oy=1150)),
             (T['march'] - .25, .5, dict(s=.68, oy=1110)),
             (T['bez'] - .15, .7, dict(wy=792, s=.7, oy=1080, tilt=48)),
             (T['bez'] + .3, .5, dict(lift=70)),
             (T['crown'] - .3, .75, dict(wx=1405, wy=805, s=1.85, ox=520, oy=1000, tilt=0, lift=0)),
             (T['setm'] - .25, .55, dict(wx=1345, wy=800, s=2.25, ox=540, oy=1000)),
             (T['y07'] - .2, .45, dict(wx=CX, wy=820, s=.7, ox=1000, oy=1080, alpha=0)),
             (T['y12'] - .25, .6, dict(ox=540, s=.7, oy=1100, alpha=1)),
             (T['card'] - .25, .6, dict(s=.66, oy=900)),
             (T['q'] - .25, .6, dict(s=.6, oy=1000))]
        K.sort(key=lambda k: k[0]); KEYS = K
    return KEYS


def cam_at(t):
    cur = dict(DEF)
    for t0, dur, ch in keys():
        if t < t0: break
        k = e((t - t0) / dur) if dur > 0 else 1.0
        cur = {kk: (lerp(cur[kk], ch[kk], k) if kk in ch else cur[kk]) for kk in cur}
    return cur


FOC = 2600.
def proj(c, x, y, z=0.0):
    ph = -math.radians(c['tilt']); X, Y, Z = x - c['wx'], y - c['wy'], z
    Y2 = Y * math.cos(ph) - Z * math.sin(ph); Z2 = Y * math.sin(ph) + Z * math.cos(ph); k = FOC / (FOC + Z2)
    return c['ox'] + c['s'] * X * k, c['oy'] + c['s'] * Y2 * k


def homog(c, z=0.0, rot=0.0):
    src = [(CX - 900, CY - 900), (CX + 900, CY - 900), (CX + 900, CY + 900), (CX - 900, CY + 900)]
    a = math.radians(rot); dst = []
    for x, y in src:
        dx, dy = x - CX, y - CY
        dst.append(proj(c, CX + dx * math.cos(a) + dy * math.sin(a), CY - dx * math.sin(a) + dy * math.cos(a), z))
    return cv2.getPerspectiveTransform(np.float32(src), np.float32(dst))


def comp(arr, rgba, alpha=1.0):
    a = rgba[..., 3:4].astype(np.float32) / 255 * alpha
    arr *= (1 - a); arr += rgba[..., :3].astype(np.float32) * a


# ------------------------------------------------------------------ overlay helpers
_tc = {}
def T_(parts, size=150, w=b'Bold', shadow=True):
    key = (tuple(parts), size, w, shadow)
    if key not in _tc: _tc[key] = text_img(list(parts), osw(size, w), shadow=shadow)
    return _tc[key]


def arrow_row(a, b, size=120, col=MINT):
    key = ('arrow', a, b, size)
    if key not in _tc:
        A_, B_ = T_([(a, WHITE)], size), T_([(b, col)], size); aw = int(size * .9); h = max(A_.height, B_.height)
        im = Image.new('RGBA', (A_.width + aw + B_.width + 40, h + 20), (0, 0, 0, 0))
        im.alpha_composite(A_, (0, (im.height - A_.height) // 2)); im.alpha_composite(B_, (A_.width + aw + 40, (im.height - B_.height) // 2))
        d = ImageDraw.Draw(im); y = im.height // 2; x0, x1 = A_.width + 20, A_.width + aw + 20; lw = max(6, size // 14)
        d.line([(x0, y), (x1 - lw, y)], fill=WHITE + (255,), width=lw); d.polygon([(x1, y), (x1 - size * .28, y - size * .2), (x1 - size * .28, y + size * .2)], fill=WHITE + (255,))
        _tc[key] = im
    return _tc[key]


def ring(cv, x, y, r, a, col=MINT, w=6):
    if a <= 0: return
    ov = layer(); d = ImageDraw.Draw(ov); d.ellipse([x - r, y - r, x + r, y + r], outline=A(col, a), width=w)
    glow_comp(cv, ov, 8)


def gear_img(r=96, teeth=14):
    key = ('gear', r, teeth)
    if key in _tc: return _tc[key]
    ss = 3; R = r * ss; n = 2 * R + 40; m = Image.new('L', (n, n), 0); d = ImageDraw.Draw(m); c = n / 2; pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4); rr = R if (i % 4) in (1, 2) else R * .84
        pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
    d.polygon(pts, fill=255); d.ellipse([c - R * .62, c - R * .62, c + R * .62, c + R * .62], fill=0)
    d.ellipse([c - R * .5, c - R * .5, c + R * .5, c + R * .5], fill=255)
    for k in range(5):   # spoke windows
        a = 2 * math.pi * k / 5 + .3; x, y = c + R * .32 * math.cos(a), c + R * .32 * math.sin(a)
        d.ellipse([x - R * .11, y - R * .11, x + R * .11, y + R * .11], fill=0)
    d.ellipse([c - R * .1, c - R * .1, c + R * .1, c + R * .1], fill=0)
    m = m.resize((n // ss, n // ss), Image.LANCZOS); a = np.asarray(m).astype(np.float32) / 255
    gy, gx = np.gradient(ndi.gaussian_filter(a, 1.2)); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    base = 150 + 70 * ((a.shape[0] - yy - xx) / (2 * a.shape[0]))  # brushed steel, lit top-left
    shade = base + 900 * (-gx - gy) * .5
    rgb = np.stack([shade * .98, shade, shade * 1.03], -1); out = np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8)
    _tc[key] = Image.fromarray(out); return _tc[key]


def eclipse(cv, x, y, k, a):
    """sun (glow) and the moon sliding over it; k = 0..1 moon position."""
    if a <= 0: return
    r = 74; ov = layer(); d = ImageDraw.Draw(ov)
    tot = cl(1 - abs(1 - k) * 4)
    d.ellipse([x - r - 20, y - r - 20, x + r + 20, y + r + 20], fill=A((255, 214, 150), .55 * a * (.5 + .5 * tot)))
    ov = ov.filter(ImageFilter.GaussianBlur(22 + 18 * tot)); cv.alpha_composite(ov)
    ov = layer(); d = ImageDraw.Draw(ov)
    d.ellipse([x - r, y - r, x + r, y + r], fill=A((255, 236, 200), a))
    mx = x - 2.4 * r * (1 - k); d.ellipse([mx - r - 2, y - r - 2, mx + r + 2, y + r + 2], fill=A((14, 16, 18), a))
    cv.alpha_composite(ov)
    if tot > 0: ring(cv, x, y, r + 3, a * tot * .9, (255, 228, 180), 3)


def check_chip(cv, txt, x, y, a, col=MINT):
    if a <= 0: return
    im = T_([(txt, WHITE)], 54, b'SemiBold'); w = im.width + 90; h = 86
    box = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(box)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 200), outline=col + (255,), width=3)
    d.line([(26, h / 2), (38, h / 2 + 12), (58, h / 2 - 14)], fill=col + (255,), width=7)
    box.alpha_composite(im, (72, (h - im.height) // 2)); paste(cv, box, x, y, alpha=a, scale=.92 + .08 * a)


def tag(cv, txt, x, y, a, col=WHITE, size=46, edge=MINT):
    if a <= 0: return
    paste(cv, pill(txt, col, edge) if size == 40 else _pill(txt, col, edge, size), x, y, alpha=a, scale=.92 + .08 * a)


def _pill(txt, col, edge, size):
    key = ('pill', txt, col, edge, size)
    if key not in _tc:
        ti = text_img([(txt, col)], osw(size, b'SemiBold'), shadow=False); w, h = ti.width + 60, ti.height + 34
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 210), outline=edge + (255,), width=3)
        im.alpha_composite(ti, (30, 17)); _tc[key] = im
    return _tc[key]


def inset(cv, src, cx_, cy_, x, y, r, a, zoom=1.9, edge=MINT):
    """round magnifier showing src (uint8 RGBA, watch space) around (cx_, cy_)."""
    if a <= 0: return
    half = int(r / zoom) + 2
    crop = src[int(cy_) - half:int(cy_) + half, int(cx_) - half:int(cx_) + half]
    im = Image.fromarray(crop).resize((2 * r, 2 * r), Image.LANCZOS)
    bg = Image.new('RGBA', (2 * r, 2 * r), (8, 10, 10, 255)); bg.alpha_composite(im)
    m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255); bg.putalpha(m)
    paste(cv, bg, x, y, alpha=a); ring(cv, x, y, r, a, edge, 5)


# ------------------------------------------------------------------ the reel
class SarosReel(Reel):
    def init2(self):
        self.Wt = Watch()
        dj = np.asarray(Image.open(SCR + 'cmpr/dj.png').convert('RGBA')).copy()
        self.DJ_DATE = fix_date(dj, (1138, 754, 1244, 822), '31'); bracelet_fade(dj); self.DJ = dj
        ym = Image.open(SK + 'ym.png').convert('RGBA'); self.YM = ym.resize((round(ym.width * 860 / ym.height), 860), Image.LANCZOS)
        y = np.arange(H, dtype=np.float32)[:, None]
        sa = .86 * smooth((700 - y) / 520) + .7 * smooth((y - 1470) / 330)
        sc = np.zeros((H, W, 4), np.uint8); sc[..., 3] = (np.repeat(sa, W, 1) * 255).astype(np.uint8); self.SCRIM = Image.fromarray(sc)
        self.Q_LOGO = self.LOGO.resize((300, round(self.LOGO.height * 300 / self.LOGO.width)), Image.LANCZOS)

    def frame(self, t):
        cv = self.bg_frame(t).convert('RGBA'); cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, self.dark)))
        c = cam_at(t)
        st = dict(date=date_at(t), month=month_at(t), glow=glow_at(t), crown=crown_at(t))
        body = None
        if c['alpha'] > .003:
            gx, gy = proj(c, CX, CY); paste(cv, self.GL, gx, gy, alpha=.85 * c['alpha'], scale=c['s'] * 1.05)
            # split: the simple date watch (right)
            sa = win(t, T['simple'] - .2, T['cant'] - .15, .45, .35)
            arr = np.asarray(cv.convert('RGB')).astype(np.float32)
            if sa > 0:
                M = np.float32([[.47, 0, 790 + 300 * (1 - sa) - .47 * 989], [0, .47, 1150 - .47 * 820]])
                comp(arr, cv2.warpAffine(self.DJ, M, (W, H), flags=cv2.INTER_AREA), sa)
            body = self.Wt.render(st); rot = bezel_at(t)
            Hb = homog(c); comp(arr, cv2.warpPerspective(body, Hb, (W, H), flags=cv2.INTER_CUBIC), c['alpha'])
            if c['lift'] > .5:   # lifted bezel shadow on the seat
                sh = self.Wt.BEZ.copy(); sh[..., :3] = 0; sh[..., 3] = (sh[..., 3] * .45).astype(np.uint8)
                comp(arr, cv2.GaussianBlur(cv2.warpPerspective(sh, homog(c, 0, rot), (W, H), flags=cv2.INTER_LINEAR), (0, 0), 6 + c['lift'] * .15), c['alpha'] * cl(c['lift'] / 30))
            comp(arr, cv2.warpPerspective(self.Wt.BEZ, homog(c, -c['lift'], rot), (W, H), flags=cv2.INTER_CUBIC), c['alpha'])
            cv = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert('RGBA')
        cv.alpha_composite(self.SCRIM)
        self.overlays(cv, t, c, st, body)
        on = t < T['card'] - .1
        ha = 1 - e((t - T['card'] + .2) / .3)
        paste(cv, self.HEAD, W / 2, 255, alpha=ha); paste(cv, self.KICK_IMG[self.KICKS[0][1]], W / 2, 322, alpha=ha)
        if on or t > T['q'] - .05: self.caps.draw(cv, t)
        paste(cv, self.WM, W / 2, 1735 + self.WM.height / 2, alpha=1 - e((t - END - .2) / .4))
        return cv.convert('RGB')

    def overlays(self, cv, t, c, st, body):
        Y0 = 470
        # 1 counter 1 -> 30 days
        a = win(t, 0, T['month'] - .1, .2, .3)
        if a > 0:
            n = date_at(min(t, T['days'] - .06))[0]
            paste(cv, T_([(n, MINT), (' DAYS', WHITE)], 170), W / 2, Y0 - 20, alpha=a)
            paste(cv, T_([('NOVEMBER  ·  IT KNOWS', SOFT)], 48, b'SemiBold'), W / 2, Y0 + 100, alpha=a * e((t - .3) / .4))
        # 2 the month window
        a = win(t, T['month'] - .05, T['jan'] - .15, .3, .25)
        if a > 0:
            x, y = proj(c, *mpos(11)); r = 34 * c['s'] + 26 + 6 * math.sin(t * 6)
            ring(cv, x, y, r, a * e((t - T['month'] - .4) / .3)); paste(cv, T_([('THE MONTH', WHITE)], 110), W / 2, Y0, alpha=a)
        # 3 January / December
        for key, k, num, nm, t1 in (('jan', 1, '01', 'JANUARY', 'dec'), ('dec', 12, '12', 'DECEMBER', 'mid')):
            a = win(t, T[key], T[t1] - .1, .25, .2)
            if a > 0:
                x, y = proj(c, *mpos(k)); ring(cv, x, y, 34 * c['s'] + 24, a * e((t - T[key] - .15) / .2))
                paste(cv, T_([(num, MINT), ('  ' + nm, WHITE)], 110), W / 2, Y0, alpha=a)
        # 4 midnight, 30 Nov + strip, 5 date jump
        a = win(t, T['mid'], T['jump'] - .05, .3, .2)
        if a > 0:
            paste(cv, T_([('00:00', MINT)], 150), W / 2, Y0 - 30, alpha=a); paste(cv, T_([('30 NOVEMBER', WHITE)], 64, b'SemiBold'), W / 2, Y0 + 90, alpha=a)
        a = win(t, T['mid'] + .3, T['mv'] - .2, .3, .25)
        if a > 0:   # 28 / 29 / 30 strip beside the window
            x, y = proj(c, 1259, 799); x += 95
            for i, (dn, col) in enumerate((('28', SOFT), ('29', SOFT), ('30', WHITE), ('1', MINT))):
                if dn == '1' and t < T['jump'] + .3: continue
                yy = y + (i - 2) * 92 - (92 * e((t - T['jump'] - .12) / .32) if t > T['jump'] else 0)
                aa = a * (1 - .55 * (dn in ('28', '29'))) * cl(1 - abs(yy - y) / 330)
                paste(cv, T_([(dn, col)], 74), x + 50, yy, alpha=aa)
            ring(cv, *proj(c, 1210, 799), 0, 0)
        a = win(t, T['jump'], T['mv'] - .05, .25, .2)
        if a > 0: paste(cv, arrow_row('30', '1', 140), W / 2, Y0 - 20, alpha=a)
        # 6 month 11 -> 12
        a = win(t, T['mv'], T['simple'] - .25, .25, .2)
        if a > 0:
            paste(cv, arrow_row('11', '12', 140), W / 2, Y0 - 20, alpha=a)
            x, y = proj(c, *mpos(12)); ring(cv, x, y, 34 * c['s'] + 24, a * e((t - T['mv'] - .45) / .25))
        # 7 split: Sky-Dweller vs simple date
        a = win(t, T['simple'] - .1, T['cant'] - .2, .35, .3)
        if a > 0 and body is not None:
            paste(cv, T_([('AFTER 30 NOV', WHITE)], 84), W / 2, 420, alpha=a)
            inset(cv, body, 1210, 799, 290, 640, 118, a)
            inset(cv, self.DJ, self.DJ_DATE[0], self.DJ_DATE[1], 790, 640, 118, a * e((t - T['simple'] - .3) / .3), edge=RED_UI if t > T['s31'] else MINT)
            paste(cv, T_([('SKY-DWELLER', MINT)], 46, b'SemiBold'), 290, 800, alpha=a); paste(cv, T_([('SIMPLE DATE', WHITE)], 46, b'SemiBold'), 790, 800, alpha=a)
            q = a * e((t - T['dne']) / .3)
            if q > 0:
                ov = layer(); d = ImageDraw.Draw(ov); x, y, r = 790, 640, 70
                d.line([(x - r, y - r), (x + r, y + r)], fill=A(RED_UI, q), width=14); d.line([(x - r, y + r), (x + r, y - r)], fill=A(RED_UI, q), width=14)
                glow_comp(cv, ov, 6); tag(cv, "DOESN'T EXIST", 790, 880, q, RED_UI, 40, RED_UI)
        # 8-10 month ring, short months, counters
        a = win(t, T['cant'] - .05, T['name'] - .1, .35, .3)
        if a > 0:
            d_ = (T['once'] - T['fix']) / 5.2; lit = {}
            for i, m in enumerate((2, 4, 6, 9, 11)):
                if T['fix'] + .15 + i * d_ <= t < T['once']: lit[m] = e((t - T['fix'] - .15 - i * d_) / .2)
            for k in range(1, 13):
                ang = math.radians(-90 + 30 * k); x, y = proj(c, CX + 640 * math.cos(ang), CY + 640 * math.sin(ang))
                ka = a * e((t - T['cant'] - k * .05) / .25)
                col = RED_UI if k in lit else (MINT if (k == 3 and t > T['once'] + .2) else WHITE)
                paste(cv, T_([(MON[k - 1], col)], 40, b'SemiBold'), x, y, alpha=ka * (1 if (k in lit or (k == 3 and t > T['once'])) else .75),
                      scale=1 + .25 * lit.get(k, 0) * (1 - cl((t - T['fix']) / 99)))
            if t < T['once']:
                n = sum(1 for v in lit.values() if v > .5)
                if t >= T['fix']: paste(cv, T_([(f'{max(n, 1)}×', RED_UI), ('  A YEAR', WHITE)], 130), W / 2, Y0 - 30, alpha=a)
                else: paste(cv, T_([("CAN'T COUNT", WHITE)], 110), W / 2, Y0 - 30, alpha=a)
                if t >= T['fix']: paste(cv, T_([('SIMPLE DATE', SOFT)], 46, b'SemiBold'), W / 2, Y0 + 70, alpha=a)
            else:
                q = a * e((t - T['once']) / .25)
                paste(cv, T_([('1×', MINT), ('  A YEAR', WHITE)], 130), W / 2, Y0 - 30, alpha=q)
                paste(cv, T_([('SKY-DWELLER', MINT)], 46, b'SemiBold'), W / 2, Y0 + 70, alpha=q)
        # 11 eclipse
        a = win(t, T['name'], T['four'] - .1, .3, .25)
        if a > 0:
            k = e((t - T['name'] - .2) / max(.5, T['ecl'] + .6 - T['name']))
            eclipse(cv, 250, Y0 + 10, k, a)
            paste(cv, T_([('SAROS', WHITE)], 130), 640, Y0 - 25, alpha=a); paste(cv, T_([('ECLIPSE CYCLE', MINT)], 52, b'SemiBold'), 640, Y0 + 70, alpha=a * e((t - T['ecl']) / .3))
        # 12 four extra wheels
        a = win(t, T['four'], T['march'] - .1, .3, .25)
        if a > 0:
            paste(cv, T_([('4', MINT), (' EXTRA WHEELS', WHITE)], 110), W / 2, Y0 - 50, alpha=a)
            g = gear_img(); sp = 2 * 96 * .93
            for i in range(4):
                q = a * e((t - T['four'] - .25 - i * .12) / .25)
                if q > 0:
                    ang = (t - T['four']) * 70 * (1 if i % 2 else -1) + (360 / 14 / 2 if i % 2 else 0)
                    paste(cv, g.rotate(ang, resample=Image.BICUBIC), W / 2 + (i - 1.5) * sp, Y0 + 130, alpha=q, scale=.92 + .08 * q)
        # 13 March 1st
        a = win(t, T['march'], T['bez'] - .1, .3, .25)
        if a > 0:
            ov = layer(); d = ImageDraw.Draw(ov); x0, y0 = W / 2 - 130, Y0 - 120
            d.rounded_rectangle([x0, y0, x0 + 260, y0 + 230], radius=26, fill=A((246, 246, 244), a)); d.rounded_rectangle([x0, y0, x0 + 260, y0 + 66], radius=26, fill=A(RED_UI, a))
            d.rectangle([x0, y0 + 40, x0 + 260, y0 + 66], fill=A(RED_UI, a)); cv.alpha_composite(ov)
            paste(cv, T_([('MARCH', WHITE)], 46, b'Bold', False), W / 2, y0 + 34, alpha=a); paste(cv, T_([('1', (20, 20, 24))], 140, b'Bold', False), W / 2, y0 + 148, alpha=a)
            paste(cv, T_([('THE ONE FIX', MINT)], 52, b'SemiBold'), W / 2, Y0 + 150, alpha=a * e((t - T['march'] - .3) / .3))
        # 14 bezel turn
        a = win(t, T['bez'], T['crown'] - .1, .3, .25)
        if a > 0:
            paste(cv, T_([('TURN THE BEZEL', WHITE)], 96), W / 2, Y0 - 40, alpha=a); paste(cv, T_([('TO POSITION ', SOFT), ('1', MINT)], 64, b'SemiBold'), W / 2, Y0 + 55, alpha=a)
            q = a * e((t - T['bez'] - .5) / .4)
            if q > 0:   # arc arrow around the lifted bezel (counter-clockwise)
                pts = [proj(c, CX + 530 * math.cos(math.radians(an)), CY + 530 * math.sin(math.radians(an)), -c['lift']) for an in np.linspace(-30, -150, 40)]
                ov = layer(); d = ImageDraw.Draw(ov); d.line(pts, fill=A(MINT, q), width=8, joint='curve')
                (x1, y1), (x2, y2) = pts[-2], pts[-1]; an = math.atan2(y2 - y1, x2 - x1)
                d.polygon([(x2 + 26 * math.cos(an), y2 + 26 * math.sin(an)), (x2 + 20 * math.cos(an + 2.3), y2 + 20 * math.sin(an + 2.3)),
                           (x2 + 20 * math.cos(an - 2.3), y2 + 20 * math.sin(an - 2.3))], fill=A(MINT, q))
                glow_comp(cv, ov, 6)
        # 15 crown
        a = win(t, T['crown'], T['setm'] - .1, .3, .25)
        if a > 0:
            paste(cv, T_([('UNSCREW', WHITE)], 110), W / 2, Y0 - 40, alpha=a); paste(cv, T_([('THE CROWN', MINT)], 64, b'SemiBold'), W / 2, Y0 + 55, alpha=a)
            x, y = proj(c, 1512 + crown_at(t)[0], 805); q = a * e((t - T['crown'] - .2) / .3)
            ov = layer(); d = ImageDraw.Draw(ov); d.line([(x + 30, y), (x + 120, y)], fill=A(MINT, q), width=8)
            d.polygon([(x + 140, y), (x + 112, y - 18), (x + 112, y + 18)], fill=A(MINT, q)); glow_comp(cv, ov, 5)
        # 16 set month & date
        a = win(t, T['setm'], T['y07'] - .1, .3, .25)
        if a > 0:
            paste(cv, T_([('SET', WHITE)], 110), W / 2, Y0 - 40, alpha=a)
            check_chip(cv, 'MONTH', W / 2 - 170, Y0 + 80, a * e((t - T['setm'] - .1) / .25)); check_chip(cv, 'DATE', W / 2 + 170, Y0 + 80, a * e((t - T['setm'] - .5) / .25))
        # 17 2007 Yacht-Master II
        a = win(t, T['y07'], T['y12'] - .15, .3, .25)
        if a > 0:
            paste(cv, T_([('2007', MINT)], 170), W / 2, Y0 - 30, alpha=a)
            paste(cv, T_([('THE BEZEL CAME FIRST', WHITE)], 50, b'SemiBold'), W / 2, Y0 + 90, alpha=a * e((t - T['y07'] - .2) / .3))
            q = a * e((t - T['y07'] - .15) / .4); paste(cv, self.GL, W / 2, 1080, alpha=q * .8, scale=.8)
            paste(cv, self.YM, W / 2, 1090 + 30 * (1 - q), alpha=q)
            tag(cv, 'YACHT-MASTER II', W / 2, 1450, a * e((t - T['ym']) / .3), WHITE, 46)
        # 18 2012, calibre 9001
        a = win(t, T['y12'], T['parts'] - .1, .3, .25)
        if a > 0:
            n = 2007 + round(5 * e((t - T['y12'] - .1) / .7))
            paste(cv, T_([(str(n), MINT)], 170), W / 2, Y0 - 30, alpha=a)
            paste(cv, T_([('SAROS', WHITE)], 54, b'SemiBold'), W / 2, Y0 + 90, alpha=a)
            tag(cv, 'CALIBRE 9001', W / 2, 1500, a * e((t - T['cal']) / .3), WHITE, 46)
        # 19 380 parts, 7 patents
        a = win(t, T['parts'], T['bab'] - .1, .3, .25)
        if a > 0:
            n = round(380 * (1 - (1 - cl((t - T['parts']) / .8)) ** 3))
            paste(cv, T_([(str(n), MINT), (' PARTS', WHITE)], 150), W / 2, Y0 - 30, alpha=a)
            if t > T['pat'] - .05:
                ov = layer(); d = ImageDraw.Draw(ov)
                for i in range(7):
                    q = a * e((t - T['pat'] - i * .07) / .15); x = W / 2 + (i - 3) * 52
                    d.ellipse([x - 15, Y0 + 75, x + 15, Y0 + 105], fill=A(MINT, q))
                glow_comp(cv, ov, 4)
                paste(cv, T_([('7 PATENTS', WHITE)], 54, b'SemiBold'), W / 2, Y0 + 160, alpha=a * e((t - T['pat'] - .4) / .3))
        # 20 Babylon -> Halley
        a = win(t, T['bab'], T['card'] - .15, .3, .25)
        if a > 0:
            k = e((t - T['hal']) / .35)
            paste(cv, T_([('BABYLON', SOFT)], 130), W / 2, Y0 - 30, alpha=a * (1 - k))
            paste(cv, T_([('EDMOND HALLEY', MINT)], 110), W / 2, Y0 - 30, alpha=a * k, scale=.94 + .06 * k)
            paste(cv, T_([('NAMED IT SAROS', WHITE)], 52, b'SemiBold'), W / 2, Y0 + 80, alpha=a * e((t - T['hal'] - .3) / .3))
            if k < 1: paste(cv, T_([('KNEW THE CYCLE', WHITE)], 52, b'SemiBold'), W / 2, Y0 + 80, alpha=a * (1 - k) * e((t - T['bab'] - .3) / .3))
        # 21 product card
        a = win(t, T['card'] - .15, T['q'] - .15, .4, .3)
        if a > 0:
            paste(cv, self.TOPC, W / 2, 330, alpha=a)
            for im, y, dl in ((self.CARD[0], 1420, .1), (self.CARD[1], 1490, .25), (self.CARD[2], 1595, 0)):
                q = a * e((t - (T['price'] if dl == 0 else T['card'] + dl)) / .35); paste(cv, im, W / 2, y, alpha=q)
        # 22 question
        a = e((t - T['q'] + .1) / .35)
        if a > 0:
            paste(cv, T_([('HOW OFTEN DID YOU', WHITE)], 92), W / 2, 330, alpha=a); paste(cv, T_([('FIX YOURS?', MINT)], 92), W / 2, 440, alpha=a)
            tag(cv, 'SIMPLE DATE  ·  5×', W / 2, 1450, a * e((t - T['q'] - .6) / .3), WHITE, 46, RED_UI)
            tag(cv, 'SKY-DWELLER  ·  1×', W / 2, 1545, e((t - T['this']) / .3), MINT, 46)
            if t > END + .15: paste(cv, self.Q_LOGO, W / 2, 1705, alpha=e((t - END - .3) / .4))


R_ = None
def init_all():
    global R_
    if R_ is not None: return R_
    r = SarosReel(S, words, '/home/user/covr-ads/reels/backgrounds/rolex/rolex_03_green_chairs.jpg', .62,
                  [('ROLEX ', WHITE), ('SKY-DWELLER', MINT)], [(0, 'THE ANNUAL CALENDAR')], [],
                  ([('ROLEX ', WHITE), ('SKY-DWELLER', MINT), (' 336934', WHITE)], 'Black dial · Jubilee bracelet', '93,000', '25,323'),
                  IMG, T['card'], dark=150)
    r.init2(); r.scenes = None; R_ = r; return r


if __name__ == '__main__':
    run(init_all, sys.argv[1], sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != '-' else None, audio=sys.argv[3] if len(sys.argv) > 3 else None)

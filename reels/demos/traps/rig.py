"""Procedural 2D athlete rig (our own avatar): faceless matte helmet head with a mint visor line.
Units: figure 1400 tall, x=0 centre, y down. render(P, k, crop) -> RGBA image (crop in units)."""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
MINT = (126, 224, 184)
SS = 3

def lerp(a, b, t): return a + (b - a) * t
def bez(p0, p1, p2, n=16):
    return [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]) for u in np.linspace(0, 1, n)]
def cr(pts, n=8, closed=True):
    """Catmull-Rom spline through pts."""
    P = list(pts); out = []
    m = len(P); rng = range(m) if closed else range(m - 1)
    for i in rng:
        p0 = P[(i - 1) % m] if closed or i > 0 else P[0]; p1 = P[i]; p2 = P[(i + 1) % m]
        p3 = P[(i + 2) % m] if closed or i + 2 < m else P[-1]
        for u in np.linspace(0, 1, n, endpoint=False):
            u2, u3 = u * u, u * u * u
            out.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u3) for j in (0, 1)))
    if not closed: out.append(P[-1])
    return out
def mirror(pts): return [(-x, y) for x, y in pts]

DEF = dict(trap=0.0, shrug=0.0, shirt='none', view='front', fat=0.0, musc=1.0, skin=(214, 168, 132), pants=(34, 36, 41),
           shirtcol=(30, 32, 37), head='helmet', hair=(40, 30, 24), dumbbells=False, shoes=(236, 236, 232), mode='color',
           glow=0.0, slim=0.0, pump=0.0)

def geometry(P):
    t, s, f, m, sl = P['trap'], P['shrug'], P['fat'], P['musc'], P['slim']
    G = {}
    dy = -32 * s
    w = 1 + .1 * P['pump'] - .12 * sl + .05 * f
    nw = 44 + 7 * t
    ya = 218 - 30 * t - 14 * s          # where the trap line leaves the neck
    A = (120 + 6 * m - 8 * sl, 250 + dy)   # top of the shoulder, where the delt starts
    P1 = (lerp(78, 58, t), lerp(ya + .62 * (A[1] - ya) + 12, ya - 6, t))
    trap = bez((nw, ya), P1, A, 18)
    waist = 98 + 34 * f - 6 * sl; hip = 108 + 26 * f; lat = (138 + 6 * m - 8 * sl + 8 * f) * 1
    right = trap + [(A[0] + 16, A[1] + 34), (136 + 4 * m, 330 + dy * .4), (lat, 410), (waist + 4, 520), (waist, 575), (hip, 655)]
    torso = right + [(0, 662)] + mirror(right[::-1])
    G['torso'] = torso
    G['neck'] = cr([(-29, 118), (29, 118), (32, 150), (nw - 6, ya + 2), (nw + 2, ya + 26), (-nw - 2, ya + 26), (-nw + 6, ya + 2), (-32, 150)], 5)
    G['trap_line'] = mirror(trap[::-1]) + trap
    def ell(c, rx, ry, n=48): return [(c[0] + rx * math.cos(a), c[1] + ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    ox = A[0] + 50 * w + 4 * m
    dc = (ox - 26, 300 + dy); G['dc'] = dc
    arm = [(A[0] - 10, A[1] + 6), (A[0] + 4, A[1] - 8), (ox - 20, A[1] - 12), (ox + 2, A[1] + 4), (ox + 8 * w, 300 + dy), (ox + 4 * w, 356 + dy), (ox + 1, 374 + dy), (ox + 6 * w, 420 + dy),
           (ox - 2, 488 + dy), (ox + 3 * w, 540 + dy), (ox - 6, 630 + dy), (ox - 14, 690 + dy),
           (ox - 46, 692 + dy), (ox - 54, 630 + dy), (ox - 58 * w, 540 + dy), (ox - 54, 490 + dy), (ox - 60 * w, 430 + dy), (ox - 56, 372 + dy), (A[0] + 4, 330 + dy)]
    G['arm_r'] = cr(arm, 6); G['arm_l'] = mirror(G['arm_r'])
    G['delt_line_r'] = cr([(A[0] + 4, 326 + dy), (ox - 30, 360 + dy), (ox - 4, 372 + dy)], 6, False)
    hc = (ox - 30, 726 + dy)
    hand = [(hc[0] - 17, hc[1] - 44), (hc[0] + 15, hc[1] - 44), (hc[0] + 20, hc[1] - 8), (hc[0] + 16, hc[1] + 28), (hc[0] + 2, hc[1] + 40), (hc[0] - 14, hc[1] + 32), (hc[0] - 21, hc[1] - 2)]
    G['hand_r'] = cr(hand, 6); G['hand_l'] = mirror(G['hand_r']); G['hand_c'] = (hc[0], hc[1] - 4)
    G['ox'] = ox
    leg = [(hip + 2, 645), (hip + 10 + 6 * f, 760), (104 + 8 * f, 1000), (96, 1180), (84, 1318), (36, 1322), (30, 1180), (24, 1000), (12, 760), (0, 735)]
    G['pants'] = cr([(0, 632)] + leg + mirror(leg[::-1]), 5)
    G['pants_split'] = [(0, 742), (0, 1312)]
    G['shoe_r'] = cr([(32, 1314), (88, 1312), (100, 1348), (98, 1384), (26, 1386), (22, 1350)], 6); G['shoe_l'] = mirror(G['shoe_r'])
    hp = [(0, 22), (36, 28), (49, 68), (49, 114), (40, 150), (20, 168), (0, 174), (-20, 168), (-40, 150), (-49, 114), (-49, 68), (-36, 28)]
    G['head'] = cr(hp, 8)
    G['sleeve_y'] = (700 if P.get('long') else 404) + dy
    G['A'] = A; G['ya'] = ya; G['nw'] = nw; G['dy'] = dy
    return G

def _mask(polys, k, off, size):
    im = Image.new('L', (size[0] * SS, size[1] * SS), 0); d = ImageDraw.Draw(im)
    for poly in polys:
        d.polygon([((x * k - off[0]) * SS, (y * k - off[1]) * SS) for x, y in poly], fill=255)
    return np.asarray(im.resize(size, Image.BOX)).astype(np.float32) / 255

def _shade(mask, col, k, sig=26, amb=.6, rim=.22, spec=0.0, ramp=None):
    R = max(2.0, sig * k * 1.3)
    d = ndi.distance_transform_edt(mask > .5)
    hn = np.clip(d / R, 0, 1); dome = np.sqrt(1 - (1 - hn) ** 2)
    sm = ndi.gaussian_filter(dome, max(1, R * .35))
    gy, gx = np.gradient(sm)
    dirl = np.clip((gx * -.5 + gy * -.8) * R * 1.2, -1, 1)
    v = amb + (1.02 - amb) * dome + rim * .6 * dirl
    if spec: v += spec * np.clip(dirl - .3, 0, 1) * dome
    if ramp is not None:
        sh, hi = ramp; base = np.asarray(col, np.float32) / 255; sh = np.asarray(sh, np.float32) / 255; hi = np.asarray(hi, np.float32) / 255
        u = np.clip((v - amb) / (1.02 - amb + .3 * rim), 0, 1.3)[..., None]
        m = np.clip(u, 0, 1); m = m * m * (3 - 2 * m)
        out = sh + (base - sh) * m + (hi - base) * np.clip((u - .78) * 2.2, 0, 1) * .85
        return np.clip(out, 0, 1)
    out = np.clip(np.asarray(col, np.float32)[None, None, :] / 255 * v[..., None], 0, 1)
    return out
def skin_ramp(c):
    return ((int(c[0] * .62), int(c[1] * .46), int(c[2] * .42)), (min(255, int(c[0] * 1.12 + 18)), min(255, int(c[1] * 1.12 + 22)), min(255, int(c[2] * 1.1 + 24))))
def _ao(out, m, k, amt=.38, r=7, under=None):
    g = ndi.gaussian_filter(m, r * k) * (1 - m)
    if under is not None: g = g * under
    out[..., :3] *= (1 - amt * g[..., None])

def _over(dst, rgb, a, ink=.42):
    if ink:
        e = np.clip(a - ndi.grey_erosion(a, size=(3, 3)), 0, 1)
        rgb = rgb * (1 - e[..., None] * ink)
    a = a[..., None]; dst[..., :3] = rgb * a + dst[..., :3] * (1 - a); dst[..., 3:] = a + dst[..., 3:] * (1 - a)

def _lines(size, k, off, segs, width, col, alpha, blur=0.8):
    im = Image.new('L', (size[0] * SS, size[1] * SS), 0); d = ImageDraw.Draw(im)
    for seg in segs:
        d.line([((x * k - off[0]) * SS, (y * k - off[1]) * SS) for x, y in seg], fill=255, width=max(1, int(width * k * SS)), joint='curve')
    a = np.asarray(im.resize(size, Image.BOX)).astype(np.float32) / 255
    if blur: a = ndi.gaussian_filter(a, blur * k * 2)
    return a * alpha

def render(P0, k=1.0, crop=(-290, -10, 290, 1400)):
    P = dict(DEF); P.update(P0)
    G = geometry(P)
    off = (crop[0] * k, crop[1] * k); size = (max(2, int((crop[2] - crop[0]) * k)), max(2, int((crop[3] - crop[1]) * k)))
    out = np.zeros((size[1], size[0], 4), np.float32)
    M = lambda *names: _mask([G[n] for n in names], k, off, size)
    front = P['view'] == 'front'
    skin = P['skin']; grey = P['mode'] == 'grey'
    if grey: skin = (168, 172, 178)
    # pants + shoes
    pm = M('pants'); _over(out, _shade(pm, P['pants'], k, 30, .55, .3), pm)
    split = _lines(size, k, off, [G['pants_split']], 3, 0, .35)
    out[..., :3] *= (1 - split[..., None] * .6)
    sm = M('shoe_r', 'shoe_l'); _over(out, _shade(sm, P['shoes'], k, 10, .7, .25), sm)
    # arms behind torso edges? draw torso first, then delts, then arms
    tm = M('torso'); nm = M('neck')
    body_col = skin
    torso_col = P['shirtcol'] if P['shirt'] == 'tee' else ((236, 236, 232) if P['shirt'] == 'white' else body_col)
    SR = skin_ramp(skin)
    _over(out, _shade(nm, skin, k, 16, .55, .3, ramp=SR), nm)
    bare = P['shirt'] == 'none'
    _over(out, _shade(tm, torso_col, k, 34, .58, .26, ramp=SR if bare else None), tm)
    if not bare:  # fabric: soft cloth shading + subtle fold tone
        pass
    # neck shadow from torso top (collar / trap shelf)
    if front and P['head'] != 'person':
        nl = _lines(size, k, off, [cr([(-G['nw'] + 12, 150), (-10, G['ya'] + 30), (0, G['ya'] + 40)], 6, False), cr([(G['nw'] - 12, 150), (10, G['ya'] + 30), (0, G['ya'] + 40)], 6, False)], 4, 0, .3, 2.5) * nm
        out[..., :3] *= (1 - nl[..., None] * .45)
    if P['shirt'] == 'none' and P['musc'] > 0:
        mm = P['musc'] * (1 - .6 * P['fat'])
        segs = []
        if front:
            segs += [cr([(6, 298), (44, 372), (100, 366), (128, 330)], 7, False), cr([(-6, 298), (-44, 372), (-100, 366), (-128, 330)], 7, False)]
            segs += [[(0, 300), (0, 395)], cr([(0, 400), (1, 500), (0, 610)], 5, False)]
            for yy in (432, 476, 522): segs += [cr([(-42, yy + 6), (-20, yy), (0, yy + 3)], 5, False), cr([(42, yy + 6), (20, yy), (0, yy + 3)], 5, False)]
            segs += [cr([(46, 400), (50, 500), (58, 590)], 6, False), cr([(-46, 400), (-50, 500), (-58, 590)], 6, False)]
            segs += [cr([(78, 590), (40, 640), (12, 660)], 5, False), cr([(-78, 590), (-40, 640), (-12, 660)], 5, False)]
            A_ = G['A']; ya_ = G['ya']
            clav = cr([(8, ya_ + 46 + 8 * (1 - P['trap'])), (54, ya_ + 52 + 6 * (1 - P['trap'])), (A_[0] - 8, A_[1] + 22)], 6, False)
            segs += [clav, mirror(clav)]
        else:
            segs += [[(0, 236), (0, 640)]]
            segs += [cr([(22, 300), (84, 296), (108, 360), (56, 410)], 7, False), cr([(-22, 300), (-84, 296), (-108, 360), (-56, 410)], 7, False)]
            segs += [cr([(16, 440), (84, 470), (100, 560)], 6, False), cr([(-16, 440), (-84, 470), (-100, 560)], 6, False)]
            segs += [cr([(G['nw'], G['ya'] + 22), (30, 300), (12, 420)], 6, False), cr([(-G['nw'], G['ya'] + 22), (-30, 300), (-12, 420)], 6, False)]
        vols = []
        if front:
            vols = [((62, 322), 52, 30, .16), ((-62, 322), 52, 30, .16), ((62, 372), 60, 10, -.22), ((-62, 372), 60, 10, -.22)]
            tmx = (G['nw'] + G['A'][0]) / 2 - 6; tmy = (G['ya'] + G['A'][1]) / 2 + 8
            vols += [((tmx, tmy), 30, 14 + 6 * P['trap'], .10 + .1 * P['trap']), ((-tmx, tmy), 30, 14 + 6 * P['trap'], .10 + .1 * P['trap'])]
            for yy in (452, 498, 546):
                vols += [((22, yy), 16, 16, .12), ((-22, yy), 16, 16, .12)]
        else:
            vols = [((60, 340), 50, 40, .12), ((-60, 340), 50, 40, .12), ((90, 470), 26, 70, -.12), ((-90, 470), 26, 70, -.12)]
            vols += [((46, G['ya'] + 40), 40, 26, .1 + .12 * P['trap']), ((-46, G['ya'] + 40), 40, 26, .1 + .12 * P['trap'])]
        for (cx, cy), rx, ry, val in vols:
            em = _mask([[(cx + rx * math.cos(q), cy + ry * math.sin(q)) for q in np.linspace(0, 6.283, 32)]], k, off, size)
            em = ndi.gaussian_filter(em, max(1, min(rx, ry) * k * .5)) * tm * mm
            out[..., :3] = np.clip(out[..., :3] * (1 + val * em[..., None] * (1.2 if val < 0 else 0)) + (val > 0) * val * em[..., None], 0, 1)
        a = _lines(size, k, off, segs, 4.5, 0, .5 * mm, 2.2) * tm
        hi = _lines(size, k, off, [[(x - 3, y - 5) for x, y in sg] for sg in segs], 4, 0, .22 * mm, 3) * tm
        out[..., :3] = np.clip(out[..., :3] * (1 - a[..., None] * .5) + hi[..., None] * .18, 0, 1)
    if P['shirt'] == 'tee' and front:
        col = _lines(size, k, off, [cr([(-G['nw'] - 6, G['ya'] + 18), (0, G['ya'] + 46), (G['nw'] + 6, G['ya'] + 18)], 6, False)], 4, 0, .8)
        out[..., :3] = out[..., :3] * (1 - col[..., None]) + np.array(skin, np.float32) / 255 * .55 * col[..., None]
    if P['shirt'] == 'white':
        folds = _lines(size, k, off, [[(-60, 360), (-40, 520)], [(70, 380), (50, 560)], [(0, 250), (0, 640)]], 3, 0, .25, 2.5) * tm
        out[..., :3] *= (1 - folds[..., None] * .3)
    # delts + arms
    am = M('arm_r', 'arm_l'); hm = M('hand_r', 'hand_l')
    _ao(out, am, k, .42, 6)
    _over(out, _shade(am, skin, k, 18, .55, .32, ramp=SR), am)
    if bare:
        for sx in (1, -1):
            dc = G['dc']; em = _mask([[(sx * (dc[0] - 4) + 30 * math.cos(q), dc[1] - 6 + 26 * math.sin(q)) for q in np.linspace(0, 6.283, 32)]], k, off, size)
            em = ndi.gaussian_filter(em, 12 * k) * am
            out[..., :3] = np.clip(out[..., :3] + .12 * em[..., None], 0, 1)
    if P['shirt'] == 'none':
        dl = _lines(size, k, off, [G['delt_line_r'], mirror(G['delt_line_r'])], 4, 0, .45 * P['musc'], 2) * am
        out[..., :3] *= (1 - dl[..., None] * .5)
    adet = _lines(size, k, off, [cr([(G['ox'] - 34, 476 + G['dy']), (G['ox'] - 20, 500 + G['dy']), (G['ox'] - 6, 494 + G['dy'])], 5, False),
                                  cr([(-G['ox'] + 34, 476 + G['dy']), (-G['ox'] + 20, 500 + G['dy']), (-G['ox'] + 6, 494 + G['dy'])], 5, False)], 3, 0, .4, 1.5) * am
    out[..., :3] *= (1 - adet[..., None] * .4)
    if P['shirt'] in ('tee', 'white'):
        yy = (np.arange(size[1]) + off[1]) / k
        cut = 1 / (1 + np.exp((yy - G['sleeve_y']) * k / 2.0))
        sv = np.clip(ndi.grey_dilation(am, size=(5, 5)), 0, 1) * cut[:, None]
        _over(out, _shade(sv, torso_col, k, 18, .58, .3), sv)
    _over(out, _shade(hm, skin, k, 10, .58, .3, ramp=SR), hm)
    if P['dumbbells']:
        hx, hy = G['hand_c']; segs = []
        for sx in (1, -1):
            cx = sx * hx
            bars = [[(cx - 46, hy), (cx + 46, hy)]]
            out_b = _lines(size, k, off, bars, 12, 0, 1, 0)
            _over(out, np.full(out.shape[:2] + (3,), .32, np.float32), out_b * (1 - hm))
            for px in (cx - 46, cx + 46):
                plate = cr([(px - 13, hy - 40), (px + 13, hy - 40), (px + 15, hy + 40), (px - 15, hy + 40)], 4)
                pm2 = _mask([plate], k, off, size); _over(out, _shade(pm2, (52, 54, 58), k, 8, .55, .35), pm2)
            _over(out, _shade(hm, skin, k, 10, .6, .3), hm)
    # head
    hdm = M('head')
    _ao(out, _mask([[(x, y + 10) for x, y in G['head']]], k, off, size), k, .5, 5)
    if P['head'] == 'helmet':
        _over(out, _shade(hdm, (36, 38, 42), k, 22, .5, .5, spec=.45), hdm, .6)
        # glossy streak (upper left)
        st = _lines(size, k, off, [cr([(-34, 50), (-20, 36), (2, 31)], 6, False)], 6, 0, .55, 2.5) * hdm
        out[..., :3] = np.clip(out[..., :3] + st[..., None] * .5, 0, 1)
        if front:
            vb = _mask([cr([(-47, 74), (0, 68), (47, 74), (48, 102), (0, 110), (-48, 102)], 6)], k, off, size) * hdm
            _over(out, _shade(vb, (12, 14, 16), k, 6, .7, .5, spec=.3), vb, .2)
            vis = _lines(size, k, off, [cr([(-36, 86), (0, 92), (36, 86)], 8, False)], 4, 0, 1, .4)
            glow = ndi.gaussian_filter(vis, 7 * k) * vb
            out[..., :3] = np.clip(out[..., :3] + (np.array(MINT, np.float32) / 255)[None, None] * (vis[..., None] * .95 + glow[..., None] * 1.6), 0, 1)
            ref = _lines(size, k, off, [cr([(-40, 76), (0, 71), (40, 76)], 6, False)], 2, 0, .35, 1) * vb
            out[..., :3] = np.clip(out[..., :3] + ref[..., None] * .35, 0, 1)
        else:
            sep = _lines(size, k, off, [cr([(-46, 120), (0, 128), (46, 120)], 6, False)], 3, 0, .5, 1) * hdm
            out[..., :3] *= (1 - sep[..., None] * .5)
    else:
        _over(out, _shade(hdm, P['skin'], k, 20, .6, .3), hdm)
        hair = _mask([cr([(-51, 70), (-44, 26), (0, 14), (44, 26), (51, 70), (34, 52), (0, 46), (-34, 52)], 6)] if front else [cr([(-52, 60), (-40, 22), (0, 14), (40, 22), (52, 60), (52, 118), (40, 146), (0, 156), (-40, 146), (-52, 118)], 6)], k, off, size)
        _over(out, _shade(hair, P['hair'], k, 10, .6, .3), hair)
    # outline (illustration ink)
    sil = np.clip(out[..., 3], 0, 1)
    edge = np.clip(sil - ndi.grey_erosion(sil, size=(3, 3)), 0, 1)
    out[..., :3] *= (1 - edge[..., None] * .35)
    sh_ = max(2, int(5 * k))
    rimr = np.clip(sil - np.roll(sil, -sh_, axis=1), 0, 1); rimr[:, -sh_:] = 0
    rimr = ndi.gaussian_filter(rimr, max(.6, 1.2 * k)) * sil
    out[..., :3] = np.clip(out[..., :3] + np.array([.55, .68, .78], np.float32) * rimr[..., None] * .42, 0, 1)
    riml = np.clip(sil - np.roll(sil, sh_, axis=1), 0, 1); riml[:, :sh_] = 0
    riml = ndi.gaussian_filter(riml, max(.6, 1.2 * k)) * sil
    out[..., :3] = np.clip(out[..., :3] + np.array([1.0, .82, .62], np.float32) * riml[..., None] * .22, 0, 1)
    # trap glow
    if P['glow'] > 0:
        trap_region = _lines(size, k, off, [G['trap_line'][:18], G['trap_line'][18:]], 34, 0, 1, 6) * np.maximum(tm, nm)
        g = trap_region * P['glow']
        red = np.array([1.0, .22, .18], np.float32)
        out[..., :3] = np.clip(out[..., :3] * (1 - g[..., None] * .5) + red * g[..., None] * .95, 0, 1)
        halo = ndi.gaussian_filter(trap_region, 10 * k) * P['glow'] * (1 - out[..., 3])
        out[..., :3] = out[..., :3] * (1 - halo[..., None]) + red * halo[..., None]
        out[..., 3] = np.clip(out[..., 3] + halo * .55, 0, 1)
    img = Image.fromarray((out * 255).clip(0, 255).astype(np.uint8), 'RGBA')
    return img, G

def trap_outline_px(P0, k, crop):
    P = dict(DEF); P.update(P0); G = geometry(P)
    # top line from left shoulder cap over neck to right shoulder cap (sits on body edge)
    cap = G['arm_r'][6:27]
    pts = mirror(cap[::-1]) + G['trap_line'] + cap
    # drop near-duplicates, offset outward (up / away from body)
    P2 = [pts[0]]
    for p in pts[1:]:
        if math.dist(p, P2[-1]) > 2: P2.append(p)
    out = []
    for i, p in enumerate(P2):
        a = P2[max(0, i - 1)]; b = P2[min(len(P2) - 1, i + 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
        nx, ny = ty / L, -tx / L
        out.append((p[0] + nx * 9, p[1] + ny * 9))
    return [((x - crop[0]) * k, (y - crop[1]) * k) for x, y in out]

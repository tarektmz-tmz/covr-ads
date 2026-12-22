"""VIDEO story v3 (Tarek 22 Dec): each box pops big in the middle (in front of the watch, a bit below),
then slides down/shrinks into its own place on the AVAILABLE card, until the full card is built.
Order: watch -> Condition -> Included -> Warranty/Brand -> AED price (rolls up) -> USD price (rolls up)
-> AVAILABLE pill + CTA. Last frame = the card layout. 13 s, 1080x1920, no music.
Usage: python3 build_v3.py day1_1 [...]  -> stories/video/v3_<id>.mp4"""
import sys, os, json, subprocess, urllib.request, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = D + '/../..'
W, H, FPS, SEC = 1080, 1920, 30, 13
INT = '/usr/share/fonts/opentype/inter/Inter-'
def F(w, s): return ImageFont.truetype(f'{INT}{w}.otf', s)
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
GOLD, GREEN, INK, GREY = (168, 137, 74), (46, 125, 85), (17, 17, 17), (138, 128, 115)
items = {f"day{c['day']}_{c['n']}": c for c in json.load(open(ROOT + '/stories/cards/stories.json'))}
LOGO = Image.open(ROOT + '/reels/howtobuy_template/assets/awc_black.png').convert('RGBA')
LOGO = LOGO.resize((round(LOGO.width * 66 / LOGO.height), 66), Image.LANCZOS)
POP_Y = 1215  # where boxes pop: in front of the watch, low

def ease(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
def inout(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def pop(t): t = min(max(t, 0), 1); c = 2.2; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def money(x): return f'{x:,}'
def bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((x - 540) / 764) ** 2 + ((y - 730) / 1679) ** 2)
    st = [(0, (255, 255, 255)), (.55, (243, 239, 232)), (1, (233, 226, 214))]
    o = np.stack([np.interp(r, [s[0] for s in st], [s[1][c] for s in st]) for c in range(3)], -1)
    return Image.fromarray(o.astype(np.uint8)).convert('RGBA')
def flag(code, h):
    im = Image.new('RGBA', (160, 140), 0); ImageDraw.Draw(im).text((0, 0), code, font=EMO, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
def spaced(d, cx, y, txt, f, fill, sp):
    w = sum(f.getlength(ch) for ch in txt) + sp * (len(txt) - 1); x = cx - w / 2
    for ch in txt: d.text((x, y), ch, font=f, fill=fill); x += f.getlength(ch) + sp
def box(w, h, r=24, sh=16):
    """white rounded box with soft shadow; returns (image, offset of box inside image)"""
    P = 30; im = Image.new('RGBA', (w + 2 * P, h + 2 * P), 0); m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((P, P + 6, P + w, P + h + 6), r, fill=sh)
    im.paste((0, 0, 0, 255), mask=m.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).rounded_rectangle((P, P, P + w, P + h), r, fill=(255, 255, 255)); return im, P
def wrap(txt, f, maxw):
    lines, cur = [], ''
    for wd in txt.split():
        t = (cur + ' ' + wd).strip()
        if f.getlength(t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = wd
    return lines + [cur]
def fact_tile(key, val, w=289, h=142):
    im, P = box(w, h, 22, 13); d = ImageDraw.Draw(im)
    spaced(d, P + w / 2, P + 24, key, F('SemiBold', 19), GOLD, 3)
    vf = F('ExtraBold', 25)
    for i, ln in enumerate(wrap(val, vf, w - 24)):
        d.text((P + (w - vf.getlength(ln)) / 2, P + 56 + i * 31), ln, font=vf, fill=INK)
    return im
def price_tile(lab, num, fl, w=440, h=138):
    im, P = box(w, h, 24, 15); d = ImageDraw.Draw(im)
    spaced(d, P + w / 2, P + 22, lab, F('Regular', 21), GREY, 3)
    nf = F('ExtraBold', 52); tw = fl.width + 14 + nf.getlength(num); x = P + (w - tw) / 2
    im.alpha_composite(fl, (int(x), P + 60)); d.text((x + fl.width + 14, P + 50), num, font=nf, fill=INK); return im
def avail_pill():
    f = F('ExtraBold', 42); txt = 'AVAILABLE NOW'; sp = 7
    tw = sum(f.getlength(ch) for ch in txt) + sp * (len(txt) - 1); w, h = int(tw + 90), 82
    im = Image.new('RGBA', (w, h), 0); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), 41, fill=GREEN)
    spaced(d, w / 2 + 3, 15, txt, f, (255, 255, 255), sp); return im
def place(fr, im, cx, cy, s=1.0, a=1.0):
    if s <= .01 or a <= .01: return
    if abs(s - 1) > .005: im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BICUBIC)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: v * a))
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def build(sid):
    c = items[sid]; rolex = c['brand'] == 'Rolex'; aed = c['aed']; usd = round(aed / 3.6725)
    cache = D + '/img'; os.makedirs(cache, exist_ok=True); src = f"{cache}/{c['product_id']}.png"
    if not os.path.exists(src):
        raw = src[:-4] + '.avif'; urllib.request.urlretrieve(c['img'], raw)
        im = Image.open(raw).convert('RGBA'); im.crop(im.getbbox()).save(src); os.remove(raw)
    wat = Image.open(src).convert('RGBA'); wat.thumbnail((860, 640), Image.LANCZOS)
    PS = 70; al = Image.new('L', (wat.width + 2 * PS, wat.height + 2 * PS), 0)
    al.paste(wat.getchannel('A').point(lambda v: v * .3), (PS, PS))
    wsh = Image.new('RGBA', al.size, (0, 0, 0, 0)); wsh.putalpha(al.filter(ImageFilter.GaussianBlur(20)))
    base = bg(); base.alpha_composite(LOGO, ((W - LOGO.width) // 2, 250))
    nf = F('ExtraBold', min(70, int(900 / (0.6 * len(c['name']))))); rf = F('Regular', 29)
    fa, fu = flag('🇦🇪', 50), flag('🇺🇸', 50)
    info = [('CONDITION', 'Brand new, unworn'), ('INCLUDED', 'Original box & certificates'),
            ('WARRANTY', '5-year international warranty') if rolex else ('BRAND', c['brand'])]
    # final slots (centres) = card layout; tiles include a 30 px shadow pad on each side (centre unchanged)
    facts = [(fact_tile(k, v), 90 + 289 / 2 + i * (289 + 16), 1448 + 71) for i, (k, v) in enumerate(info)]
    prices = [('PRICE IN AED', aed, fa, '', 90 + 220), ('PRICE IN USD', usd, fu, '$', 550 + 220)]
    pill = avail_pill()
    # timeline: (start, pop scale). each box: pop 0.35 s, hold, fly 0.55 s
    TF = [1.5, 3.0, 4.5]; TP = [6.0, 7.9]; HOLD_F, HOLD_P, FLY = .95, 1.35, .55
    TA = 9.8
    tmp = f'{D}/_v3_{sid}'; os.makedirs(tmp, exist_ok=True)
    def motion(k, hold, sx, sy, scale):
        """returns (cx, cy, s) for a box k seconds after it starts"""
        if k < hold: return 540, POP_Y, scale * pop(k / .35)
        e = inout((k - hold) / FLY)
        return 540 + (sx - 540) * e, POP_Y + (sy - POP_Y) * e, scale + (1 - scale) * e
    for f in range(FPS * SEC):
        t = f / FPS; fr = base.copy(); d = ImageDraw.Draw(fr)
        e = ease((t - .2) / .6)  # name + ref
        if e > 0:
            a = int(255 * e); y = 448 + int(26 * (1 - e))
            d.text(((W - d.textlength(c['name'], font=nf)) / 2, y), c['name'], font=nf, fill=INK + (a,))
            d.text(((W - d.textlength(c['ref'], font=rf)) / 2, y + nf.size * 1.05 + 14), c['ref'], font=rf, fill=(107, 98, 87, a))
        e = ease(t / 1.0); cy = 945 + 40 * (1 - e) + 6 * np.sin(t * 1.6); s = .9 + .1 * e  # watch
        place(fr, wsh, 540, cy + 30, s, e); place(fr, wat, 540, cy, s, e)
        stt = (t - 1.0) / .8  # one shine across the watch
        if 0 < stt < 1:
            ws = wat.resize((round(wat.width * s), round(wat.height * s)))
            m = np.arange(ws.width)[None, :] + np.arange(ws.height)[:, None] * .45
            m = np.clip(1 - np.abs(m - (-200 + stt * (ws.width + 600))) / 70, 0, 1) * 120
            gl = Image.new('RGBA', ws.size, (255, 255, 255, 0))
            gl.putalpha(Image.fromarray(np.minimum(m, np.asarray(ws.getchannel('A'))).astype(np.uint8)))
            fr.alpha_composite(gl, (int(540 - ws.width / 2), int(cy - ws.height / 2)))
        # settled boxes first, the moving one last (on top)
        layers = []
        for i, (im, sx, sy) in enumerate(facts):
            k = t - TF[i]
            if k >= 0: layers.append((k >= HOLD_F + FLY, im, motion(k, HOLD_F, sx, sy, 1.6)))
        for j, (lab, val, fl, cur, sx) in enumerate(prices):
            k = t - TP[j]
            if k < 0: continue
            roll = ease(k / (HOLD_P - .1))
            v = val if roll >= 1 else int(round(val * (.7 + .3 * roll) / 10) * 10)
            layers.append((k >= HOLD_P + FLY, price_tile(lab, cur + money(v), fl), motion(k, HOLD_P, sx, 1290 + 69, 1.45)))
        for done, im, (x, y, sc) in sorted(layers, key=lambda L: not L[0]):
            place(fr, im, x, y, sc)
        k = t - TA  # AVAILABLE pill pops in its card place, then CTA
        if k >= 0:
            place(fr, pill, 540, 384, pop(k / .35))
            e = ease((k - .3) / .5)
            if e > 0:
                for txt, ff, col, yy in [('DM to order · WhatsApp in bio', F('ExtraBold', 27), INK, 1618),
                                         (f"Independent dealer · Not affiliated with {c['brand']}", F('Regular', 19), GREY, 1664)]:
                    d.text(((W - d.textlength(txt, font=ff)) / 2, yy + 12 * (1 - e)), txt, font=ff, fill=col + (int(255 * e),))
        fr.convert('RGB').save(f'{tmp}/{f:04d}.jpg', quality=93)
    out = f'{D}/v3_{sid}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-rf', tmp]); print(out)
for s in sys.argv[1:]: build(s)

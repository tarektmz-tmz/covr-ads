"""VIDEO story v2 (Tarek 22 Dec): watch first, then facts pop one by one in the middle under the watch
(brand new -> box & papers -> warranty/brand), then the price rolls up (AED, then USD), then AVAILABLE NOW + CTA.
12 s, 1080x1920, no music. Data from stories/cards/stories.json. Usage: python3 build_v2.py day1_1 [...]"""
import sys, os, json, subprocess, urllib.request, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = D + '/../..'
W, H, FPS, SEC = 1080, 1920, 30, 12
INT = '/usr/share/fonts/opentype/inter/Inter-'
def F(w, s): return ImageFont.truetype(f'{INT}{w}.otf', s)
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
GOLD, GREEN, INK = (168, 137, 74), (46, 125, 85), (17, 17, 17)
items = {f"day{c['day']}_{c['n']}": c for c in json.load(open(ROOT + '/stories/cards/stories.json'))}
LOGO = Image.open(ROOT + '/reels/howtobuy_template/assets/awc_black.png').convert('RGBA')
LOGO = LOGO.resize((round(LOGO.width * 62 / LOGO.height), 62), Image.LANCZOS)

def ease(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
def pop(t):  # 0 -> 1.12 -> 1 overshoot
    t = min(max(t, 0), 1); c = 2.2; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((x - 540) / 764) ** 2 + ((y - 730) / 1679) ** 2)
    st = [(0, (255, 255, 255)), (.55, (243, 239, 232)), (1, (233, 226, 214))]
    o = np.stack([np.interp(r, [s[0] for s in st], [s[1][c] for s in st]) for c in range(3)], -1)
    return Image.fromarray(o.astype(np.uint8)).convert('RGBA')
def flag(code):
    im = Image.new('RGBA', (160, 140), 0); ImageDraw.Draw(im).text((0, 0), code, font=EMO, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((round(im.width * 58 / im.height), 58), Image.LANCZOS)
def pill(text, sub=None, fill=(255, 255, 255), tc=INK, size=46):
    f = F('ExtraBold', size); fs = F('SemiBold', 24)
    tw = f.getlength(text); w = int(max(tw, fs.getlength(sub) if sub else 0) + 110); h = 118 if sub else 100
    im = Image.new('RGBA', (w + 40, h + 40), 0); sh = Image.new('L', im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle((20, 28, w + 20, h + 28), 30, fill=70)
    im.paste((0, 0, 0, 255), mask=sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((20, 20, w + 20, h + 20), 30, fill=fill)
    if sub:
        d.text(((w + 40 - fs.getlength(sub)) / 2, 34), sub, font=fs, fill=GOLD)
        d.text(((w + 40 - tw) / 2, 64), text, font=f, fill=tc)
    else:
        d.text(((w + 40 - tw) / 2, 20 + (h - size * 1.2) / 2), text, font=f, fill=tc)
    return im
def place(fr, im, cx, cy, s=1.0, a=1.0):
    if s <= .01 or a <= .01: return
    if abs(s - 1) > .005: im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BICUBIC)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: v * a))
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def money(x): return f'{x:,}'

def build(sid):
    c = items[sid]; rolex = c['brand'] == 'Rolex'; aed = c['aed']; usd = round(aed / 3.6725)
    cache = D + '/img'; os.makedirs(cache, exist_ok=True); src = f"{cache}/{c['product_id']}.png"
    if not os.path.exists(src):
        raw = src[:-4] + '.avif'; urllib.request.urlretrieve(c['img'], raw)
        im = Image.open(raw).convert('RGBA'); im.crop(im.getbbox()).save(src); os.remove(raw)
    wat = Image.open(src).convert('RGBA'); wat.thumbnail((760, 820), Image.LANCZOS)
    PADS = 70; al = Image.new('L', (wat.width + 2 * PADS, wat.height + 2 * PADS), 0); al.paste(wat.getchannel('A').point(lambda v: v * .35), (PADS, PADS))
    wsh = Image.new('RGBA', al.size, (0, 0, 0, 0)); wsh.putalpha(al.filter(ImageFilter.GaussianBlur(18)))
    base = bg(); dd = ImageDraw.Draw(base); base.alpha_composite(LOGO, ((W - LOGO.width) // 2, 250))
    nf = F('ExtraBold', min(66, int(880 / (0.58 * len(c['name']))))); rf = F('Regular', 28)
    facts = [pill('Brand new, unworn', 'CONDITION'), pill('Original box & papers', 'INCLUDED'),
             pill('5-year international warranty', 'WARRANTY') if rolex else pill(c['brand'], 'BRAND')]
    T0 = 2.1; DUR = 1.5  # each fact on screen
    fa, fu = flag('🇦🇪'), flag('🇺🇸')
    tmp = f'{D}/_{sid}'; os.makedirs(tmp, exist_ok=True)
    for f in range(FPS * SEC):
        t = f / FPS; fr = base.copy(); d = ImageDraw.Draw(fr)
        # name + ref (top, small)
        e = ease((t - .3) / .6)
        if e > 0:
            a = int(255 * e); y = 345 + int(30 * (1 - e))
            d.text(((W - d.textlength(c['name'], font=nf)) / 2, y), c['name'], font=nf, fill=INK + (a,))
            d.text(((W - d.textlength(c['ref'], font=rf)) / 2, y + 88), c['ref'], font=rf, fill=(107, 98, 87, a))
        # watch: rises in, floats, then moves up a little for the price part
        e = ease(t / 1.0); shrink = ease((t - (T0 + 3 * DUR)) / .6)
        s = (.86 + .14 * e) * (1 - .18 * shrink); cy = 930 - 60 * shrink + 8 * np.sin(t * 1.6) + 50 * (1 - e)
        place(fr, wsh, 552, cy + 26, s, e); place(fr, wat, 540, cy, s, e)
        # shine across the watch once
        st = (t - 1.1) / .8
        if 0 < st < 1:
            ws = wat.resize((round(wat.width * s), round(wat.height * s)))
            m = np.arange(ws.width)[None, :] + np.arange(ws.height)[:, None] * .45
            m = np.clip(1 - np.abs(m - (-200 + st * (ws.width + 600))) / 70, 0, 1) * 120
            band = Image.fromarray(np.minimum(m, np.asarray(ws.getchannel('A'))).astype(np.uint8))
            gl = Image.new('RGBA', ws.size, (255, 255, 255, 0)); gl.putalpha(band)
            fr.alpha_composite(gl, (int(540 - ws.width / 2), int(cy - ws.height / 2)))
        # facts pop one by one, centre, under the watch
        for i, im in enumerate(facts):
            ts = T0 + i * DUR; k = t - ts
            if 0 <= k < DUR:
                sc = pop(k / .35); out = ease((k - (DUR - .25)) / .25)
                place(fr, im, 540, 1420, sc * (1 - .15 * out), 1 - out)
        # price rolls up: AED then USD
        P0 = T0 + 3 * DUR + .2
        for j, (lab, val, fl, cur, py) in enumerate([('PRICE IN AED', aed, fa, '', 1295), ('PRICE IN USD', usd, fu, '$', 1455)]):
            k = t - (P0 + j * .9)
            if k < 0: continue
            sc = pop(k / .35); roll = ease(k / 1.1)
            v = int(round((val * (.72 + .28 * roll)) / 10) * 10) if roll < 1 else val
            card = Image.new('RGBA', (760, 150), 0); cd = ImageDraw.Draw(card)
            cd.rounded_rectangle((0, 0, 759, 149), 28, fill=(255, 255, 255))
            lf = F('SemiBold', 24); cd.text(((760 - lf.getlength(lab)) / 2, 18), lab, font=lf, fill=(120, 112, 100))
            num = cur + money(v); nf2 = F('ExtraBold', 66); tw = nf2.getlength(num) + fl.width + 18; x0 = (760 - tw) / 2
            card.alpha_composite(fl, (int(x0), 66)); cd.text((x0 + fl.width + 18, 52), num, font=nf2, fill=INK)
            place(fr, card, 540, py, sc)
        # AVAILABLE NOW + CTA
        k = t - (P0 + 2.3)
        if k >= 0:
            place(fr, pill('AVAILABLE NOW', fill=GREEN, tc=(255, 255, 255), size=44), 540, 1590, pop(k / .35))
            e = ease((k - .3) / .5); cf = F('ExtraBold', 34); txt = 'DM to order · WhatsApp in bio'
            d.text(((W - d.textlength(txt, font=cf)) / 2, 1655), txt, font=cf, fill=INK + (int(255 * e),)) if e > 0 else None
        fr.convert('RGB').save(f'{tmp}/{f:04d}.jpg', quality=93)
    out = f'{D}/v2_{sid}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-rf', tmp]); print(out)
for s in sys.argv[1:]: build(s)

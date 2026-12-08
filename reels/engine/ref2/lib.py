"""Shared helpers for the faceless voice reels (1080x1920, 30 fps)."""
import json, re, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
D = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/ref2/'
MINT = (126, 224, 184)
WHITE = (255, 255, 255)
GREY = (200, 200, 200)
OSW = D + 'oswald.ttf'
INTER_SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
INTER_M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'


def osw(size, weight=b'Bold'):
    f = ImageFont.truetype(OSW, size)
    f.set_variation_by_name(weight)
    return f


def ease_out(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def ease_io(x):
    x = max(0.0, min(1.0, x)); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def load_watch(path, h):
    im = Image.open(path).convert('RGBA')
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def background(path=D + 'bg.jpg', bright=1.3):
    bg = Image.open(path).convert('RGB').resize((W, H))
    return ImageEnhance.Brightness(bg).enhance(bright)


def bg_frame(bg, t, total, z0=1.0, z1=1.07):
    z = z0 + (z1 - z0) * (t / total)
    w, h = round(W * z), round(H * z)
    b = bg.resize((w, h), Image.BILINEAR)
    x, y = (w - W) // 2, (h - H) // 2
    return b.crop((x, y, x + W, y + H))


def glow(w, h, alpha=70):
    g = Image.new('L', (w, h), 0)
    ImageDraw.Draw(g).ellipse([w * .12, h * .12, w * .88, h * .88], fill=alpha)
    g = g.filter(ImageFilter.GaussianBlur(min(w, h) * .12))
    lay = Image.new('RGBA', (w, h), (255, 245, 225, 0)); lay.putalpha(g)
    return lay


def text_img(parts, font, stroke=0, shadow=True, gap=0):
    """parts: list of (text, colour) drawn on one line. Returns RGBA image."""
    d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    widths = [d0.textlength(t, font=font) for t, _ in parts]
    asc, desc = font.getmetrics()
    w = int(sum(widths) + gap * (len(parts) - 1)) + 2 * stroke + 40
    h = asc + desc + 2 * stroke + 40
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); x = 20 + stroke
        for (t, c), wd in zip(parts, widths):
            ds.text((x + 3, 20 + stroke + 5), t, font=font, fill=(0, 0, 0, 170), stroke_width=stroke, stroke_fill=(0, 0, 0, 170)); x += wd + gap
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); x = 20 + stroke
    for (t, c), wd in zip(parts, widths):
        d.text((x, 20 + stroke), t, font=font, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0)); x += wd + gap
    return im.crop(im.getbbox())


def emoji(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * size / im.height), size), Image.LANCZOS)


def price_pill(aed, usd):
    """🇦🇪 AED 49,500  |  🇺🇸 $13,479"""
    fs = osw(54, b'SemiBold'); fl = 44
    a = text_img([('AED ' + aed, WHITE)], fs, shadow=False)
    u = text_img([('$' + usd, WHITE)], fs, shadow=False)
    ae, us = emoji('🇦🇪', fl), emoji('🇺🇸', fl)
    pad, g, sep = 34, 16, 44
    w = pad + ae.width + g + a.width + sep + us.width + g + u.width + pad
    h = 96
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(10, 14, 12, 185), outline=MINT + (255,), width=3)
    x = pad
    for el in (ae, None, a, 'sep', us, None, u):
        if el is None: x += g; continue
        if el == 'sep':
            d.line([x + sep // 2, 24, x + sep // 2, h - 24], fill=(255, 255, 255, 120), width=2); x += sep; continue
        im.alpha_composite(el, (x, (h - el.height) // 2)); x += el.width
    return im


def paste(canvas, im, cx, cy, alpha=1.0, scale=1.0):
    """paste RGBA im centred at (cx, cy) with alpha and scale."""
    if alpha <= 0.003: return
    if scale != 1.0:
        im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        a = im.getchannel('A').point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    canvas.alpha_composite(im, (round(cx - im.width / 2), round(cy - im.height / 2)))


# ---------- captions: one word at a time
FIX = {'derhams': 'DIRHAMS', 'dirhams': 'DIRHAMS', 'color': 'COLOUR'}


def caption_tokens(words):
    toks = []
    for w in words:
        t = w['w']
        if toks and (re.match(r'^[,.]\d', t) or t.startswith('-') or t.startswith("'")):
            toks[-1]['w'] += t; toks[-1]['e'] = w['e']; continue
        toks.append(dict(w))
    for t in toks:
        s = re.sub(r'[.,!?:;]+$', '', t['w']).strip()
        s = FIX.get(s.lower(), s.upper())
        t['w'] = s
    for i, t in enumerate(toks):
        nxt = toks[i + 1]['s'] if i + 1 < len(toks) else t['e'] + 0.5
        t['end'] = min(nxt, t['s'] + 0.9) if nxt - t['e'] < 0.45 else t['e'] + 0.2
    return toks


class Captions:
    def __init__(self, words, size=88, y=1615):
        self.toks = caption_tokens(words); self.y = y
        f = osw(size, b'Bold'); self.cache = {}
        for t in self.toks:
            if t['w'] not in self.cache:
                c = MINT if re.search(r'\d', t['w']) else WHITE
                self.cache[t['w']] = text_img([(t['w'], c)], f, stroke=6)

    def draw(self, canvas, t):
        for tk in self.toks:
            if tk['s'] - 0.03 <= t < tk['end']:
                k = ease_out((t - tk['s'] + 0.03) / 0.12)
                paste(canvas, self.cache[tk['w']], W / 2, self.y, alpha=1, scale=0.85 + 0.15 * k)
                return


def ffmpeg_writer(out, audio):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                             '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)

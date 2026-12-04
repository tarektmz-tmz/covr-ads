"""Title card intro + persistent title band for the 4:5 'how to buy' video."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from lib import osw, text_img, ease_out, ease_io, load_watch, D as RD, MINT

W, H, FPS = 1080, 1350, 30
SC = os.path.dirname(os.path.abspath(__file__)) + '/'
MODEL = os.environ.get('MODEL', 'Rolex GMT-Master II')
NICK = os.environ.get('NICK', '"Bruce Wayne"')
REF = os.environ.get('REF', 'Ref. 126710GRNR · Oystersteel · Jubilee')
WATCH = os.environ['WATCH']   # transparent PNG of the watch
INTRO = float(os.environ.get('INTRO', 2.3))
XF = 9                                   # crossfade frames into the phone
STEPS = [(0.0, 'SEARCH ADVANCE WATCH CO'), (3.15, 'CHOOSE ROLEX'), (8.0, 'CHOOSE THE MODEL'),
         (10.0, 'FILTER: OYSTERSTEEL'), (15.4, 'OPEN THE WATCH'), (21.3, 'RESERVE ON WHATSAPP')]
STEPN = [1, 2, 2, 3, 4, 5]
import json as _j
if os.environ.get('STEPS_JSON'):
    STEPS = [tuple(x) for x in _j.loads(os.environ['STEPS_JSON'])]

BLK = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
XB = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
SB_ = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
DARK = (22, 22, 24)


def centered_text(d, y, txt, font, fill):
    w = d.textlength(txt, font=font); d.text(((W - w) / 2, y), txt, font=font, fill=fill)


def cream():
    bg = Image.new('RGB', (W, H), (246, 242, 235)); g = Image.new('L', (W, H), 0)
    ImageDraw.Draw(g).ellipse([-200, 300, W + 200, H + 500], fill=255)
    g = g.filter(ImageFilter.GaussianBlur(160))
    bg.paste(Image.new('RGB', (W, H), (236, 230, 220)), (0, 0), g)
    return bg.convert('RGBA')


BASE = cream()
logo = Image.open(SC + 'assets/awc_black.png').convert('RGBA'); logo = logo.crop(logo.getbbox())
logo = logo.resize((150, round(logo.height * 150 / logo.width)), Image.LANCZOS)
watch = load_watch(WATCH, 640)
sh = Image.new('RGBA', (watch.width + 200, 160), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse([60, 40, watch.width + 140, 120], fill=(0, 0, 0, 90)); sh = sh.filter(ImageFilter.GaussianBlur(22))


def intro(t):
    cv = BASE.copy(); d = ImageDraw.Draw(cv)
    cv.alpha_composite(logo, ((W - logo.width) // 2, 70))
    # title (fully readable from frame 0)
    f1 = ImageFont.truetype(XB, 50); f2 = ImageFont.truetype(BLK, 88); f3 = ImageFont.truetype(SB_, 30)
    centered_text(d, 205, '5 STEPS TO BUY YOUR', f1, (150, 120, 60))
    centered_text(d, 272, MODEL, f2, DARK)
    centered_text(d, 378, NICK, f2, DARK)
    centered_text(d, 492, REF, f3, (110, 110, 110))
    z = 1 + 0.04 * min(1, t / INTRO)
    wi = watch.resize((round(watch.width * z), round(watch.height * z)), Image.BILINEAR)
    cv.alpha_composite(sh, ((W - sh.width) // 2, 1230))
    cv.alpha_composite(wi, ((W - wi.width) // 2, 1270 - wi.height))
    return cv.convert('RGB')


def intro_frames():
    global last_intro
    n = round(INTRO * FPS)
    for i in range(n):
        last_intro = intro(i / FPS)
        yield last_intro


last_intro = intro(0)

# ---------- band over the phone part
TBG = (12, 12, 14, 215)
F_TITLE = osw(46, b'SemiBold'); F_STEP = osw(38, b'Medium')
title_img = text_img([('5 STEPS TO BUY YOUR ', (255, 255, 255)), (MODEL.upper().replace('ROLEX ', 'ROLEX ') + ' ' + NICK.upper(), MINT)], F_TITLE, shadow=False)
if title_img.width > 980:
    F_TITLE = osw(40, b'SemiBold')
    title_img = text_img([('5 STEPS TO BUY YOUR ', (255, 255, 255)), (MODEL.upper() + ' ' + NICK.upper(), MINT)], F_TITLE, shadow=False)


def chip(n, txt):
    a = text_img([(f'STEP {n}/5', (12, 30, 22))], F_STEP, shadow=False)
    b = text_img([(txt, (255, 255, 255))], F_STEP, shadow=False)
    h = 62; w = a.width + b.width + 28 * 2 + 50
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=TBG)
    aw = a.width + 40
    d.rounded_rectangle([4, 4, aw, h - 5], radius=(h - 8) // 2, fill=MINT + (255,))
    im.alpha_composite(a, (24, (h - a.height) // 2)); im.alpha_composite(b, (aw + 24, (h - b.height) // 2))
    return im


chips = [chip(n, s) for n, (_, s) in zip(STEPN, STEPS)]
tbar = Image.new('RGBA', (title_img.width + 60, 74), (0, 0, 0, 0))
ImageDraw.Draw(tbar).rounded_rectangle([0, 0, tbar.width - 1, 73], radius=37, fill=TBG)
tbar.alpha_composite(title_img, (30, (74 - title_img.height) // 2))


def decorate(bg, t):
    cv = bg.convert('RGBA')
    cv.alpha_composite(tbar, ((W - tbar.width) // 2, 38))
    k = max(i for i, (s, _) in enumerate(STEPS) if t >= s)
    c = chips[k]; a = ease_out((t - STEPS[k][0]) / 0.25) if k else 1
    if a < 1:
        c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
    cv.alpha_composite(c, ((W - c.width) // 2, 128))
    return cv.convert('RGB')

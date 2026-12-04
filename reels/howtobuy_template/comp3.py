"""Composite recorded phone frames into a 1080x1920 reel: blurred background, phone mockup, status bar, tap rings."""
import sys, os, json, glob, subprocess, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REC, AUDIO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FPS = 30
W, H = int(os.environ.get('W', 1080)), int(os.environ.get('H', 1920))
SW = int(os.environ.get('SW', 660))   # screen width
K = SW / 660.0                        # scale vs the 9:16 layout
SX = (W - SW) // 2
CSS = SW / 390.0                      # px per css px
SB = round(47 * CSS)                  # status bar height
VIEW_H = round(802 * CSS)
SH = SB + VIEW_H                      # screen height
SY = int(os.environ.get('SY', (H - SH) // 2))
SR = round(92 * K)                    # screen corner radius
BZ = round(20 * K)                    # bezel thickness
OX, OY, OW, OH, OR = SX - BZ, SY - BZ, SW + 2 * BZ, SH + 2 * BZ, SR + BZ

def font(path, size):
    try: return ImageFont.truetype(path, size)
    except Exception: return ImageFont.load_default()
F_TIME = font('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 30)

def build_frame_overlay():
    S = 3  # supersample
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # side buttons
    for (x, y, w, h) in [(OX - 6*K, OY + 230*K, 8*K, 70*K), (OX - 6*K, OY + 330*K, 8*K, 110*K), (OX - 6*K, OY + 460*K, 8*K, 110*K), (OX + OW - 2*K, OY + 360*K, 8*K, 160*K)]:
        d.rounded_rectangle([int(x * S), int(y * S), int((x + w) * S), int((y + h) * S)], radius=int(4 * S * K), fill=(40, 40, 44, 255))
    d.rounded_rectangle([OX * S, OY * S, (OX + OW) * S, (OY + OH) * S], radius=OR * S, fill=(18, 18, 20, 255), outline=(70, 70, 76, 255), width=max(2, int(3 * S * K)))
    # cut the screen hole
    hole = Image.new('L', im.size, 0)
    ImageDraw.Draw(hole).rounded_rectangle([SX * S, SY * S, (SX + SW) * S, (SY + SH) * S], radius=SR * S, fill=255)
    a = im.getchannel('A')
    a = Image.composite(Image.new('L', im.size, 0), a, hole)
    im.putalpha(a)
    return im.resize((W, H), Image.LANCZOS)

def build_screen_mask():
    S = 3
    m = Image.new('L', (SW * S, SH * S), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, SW * S - 1, SH * S - 1], radius=SR * S, fill=255)
    return m.resize((SW, SH), Image.LANCZOS)

def build_status_bar(bg=(0, 0, 0), fg=(255, 255, 255)):
    S = 3
    SW, SB = 660, round(47 * 660 / 390.0)
    im = Image.new('RGB', (SW * S, SB * S), bg)
    d = ImageDraw.Draw(im)
    f = font('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 29 * S)
    d.text((95 * S, SB * S // 2 + 6 * S), '9:41', font=f, fill=fg, anchor='mm')
    # dynamic island
    iw, ih = 212, 60
    d.rounded_rectangle([(SW - iw) // 2 * S, 18 * S, (SW + iw) // 2 * S, (18 + ih) * S], radius=ih // 2 * S, fill=(0, 0, 0))
    cy = SB // 2 + 6
    # signal bars
    x = SW - 175
    for i in range(4):
        h = 8 + i * 5
        d.rounded_rectangle([(x + i * 9) * S, (cy + 9 - h) * S, (x + i * 9 + 6) * S, (cy + 9) * S], radius=1 * S, fill=fg)
    # wifi
    wx, wy = SW - 122, cy + 10
    for r, wdt in [(22, 5), (14, 5), (6, 6)]:
        if r == 6:
            d.pieslice([(wx - r) * S, (wy - r) * S, (wx + r) * S, (wy + r) * S], 225, 315, fill=fg)
        else:
            d.arc([(wx - r) * S, (wy - r) * S, (wx + r) * S, (wy + r) * S], 225, 315, fill=fg, width=wdt * S)
    # battery
    bx, by = SW - 92, cy - 9
    d.rounded_rectangle([bx * S, by * S, (bx + 44) * S, (by + 20) * S], radius=6 * S, outline=fg, width=2 * S)
    d.rounded_rectangle([(bx + 4) * S, (by + 4) * S, (bx + 40) * S, (by + 16) * S], radius=3 * S, fill=fg)
    d.rounded_rectangle([(bx + 46) * S, (by + 7) * S, (bx + 49) * S, (by + 13) * S], radius=1 * S, fill=fg)
    return im.resize((globals()['SW'], globals()['SB']), Image.LANCZOS)

overlay = build_frame_overlay()
mask = build_screen_mask()
sbar = build_status_bar()
sbar_light = build_status_bar(bg=(255, 255, 255), fg=(0, 0, 0))
taps = json.load(open(os.path.join(REC, 'taps.json')))
files = sorted(glob.glob(os.path.join(REC, 'f', '*.jpg')))
MAXT = float(os.environ.get('MAXT', 1e9)); files = files[:int(MAXT * FPS)]
import band
n = len(files)
print('frames', n, 'taps', len(taps))

def ring_layer(t):
    """finger dot + expanding ring for taps near time t (in screen coords)."""
    lay = None
    for tp in taps:
        dt = t - tp['t']
        if -0.25 <= dt <= 0.55:
            if lay is None:
                lay = Image.new('RGBA', (SW * 2, SH * 2), (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
            cx = tp['x'] * CSS * 2
            cy = (tp['y'] * CSS + SB) * 2
            if dt < 0:      # finger arriving
                k = (dt + 0.25) / 0.25
                r = 44 * 2 * K * (1.25 - 0.25 * k); a = int(150 * k)
            elif dt < 0.25:  # pressed
                r = 40 * 2 * K; a = 150
            else:            # leaving
                k = (dt - 0.25) / 0.30
                r = 40 * 2 * K; a = int(150 * (1 - k))
            d.ellipse([cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4], outline=(0, 0, 0, int(a * 0.5)), width=4)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(60, 60, 60, int(a * 1.25)), outline=(255, 255, 255, min(255, a + 100)), width=7)
            if 0 <= dt <= 0.5:   # pulse ring
                k = dt / 0.5
                rr = (40 + 50 * k) * 2 * K
                d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(40, 40, 40, int(220 * (1 - k))), width=8)
    if lay is not None:
        lay = lay.resize((SW, SH), Image.LANCZOS)
    return lay

ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-i', AUDIO, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                       '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for img in band.intro_frames():
    ff.stdin.write(img.tobytes())
first = None
for i, fpath in enumerate(files):
    t = i / FPS
    shot = Image.open(fpath).convert('RGB')
    view = shot.resize((SW, VIEW_H), Image.LANCZOS)
    screen = Image.new('RGB', (SW, SH))
    light = sum(shot.crop((0, 0, shot.size[0], 6)).resize((1, 1)).getpixel((0, 0))) > 384
    screen.paste(sbar_light if light else sbar, (0, 0)); screen.paste(view, (0, SB))
    rl = ring_layer(t)
    if rl is not None:
        screen = Image.alpha_composite(screen.convert('RGBA'), rl).convert('RGB')
    # background: blurred, softened copy of the screen
    small = shot.resize((54, 111), Image.BILINEAR).filter(ImageFilter.GaussianBlur(2.2))
    bg = small.resize((W, round(W * 111 / 54)), Image.BILINEAR)
    top = (bg.size[1] - H) // 2
    bg = bg.crop((0, top, W, top + H))
    bg = Image.blend(bg, Image.new('RGB', (W, H), (150, 150, 150)), 0.35)
    bg.paste(screen, (SX, SY), mask)
    bg.paste(overlay, (0, 0), overlay)
    bg = band.decorate(bg, t)
    if i < band.XF:
        bg = Image.blend(band.last_intro, bg, (i + 1) / band.XF)
    ff.stdin.write(bg.tobytes())
    if i % 300 == 0: print('frame', i, flush=True)
ff.stdin.close(); ff.wait()
print('done', OUT)

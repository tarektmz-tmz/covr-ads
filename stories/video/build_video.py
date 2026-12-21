"""VIDEO story (8 s, 1080x1920, no music) animated from the AVAILABLE story card stories/cards/day<K>_<n>.jpg.
Same card, same price: elements appear one by one (badge + name, watch zooms in with a light sweep, price boxes, info, CTA), then a slow push-in.
Usage: python3 build_video.py day1_1 [day1_2 ...]  -> stories/video/day1_1.mp4"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); C = D + '/../cards'
W, H, FPS, SEC = 1080, 1920, 30, 8
def bg_grad():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); cx, cy = W * .5, H * .38
    rx, ry = max(cx, W - cx) * 1.4142, max(cy, H - cy) * 1.4142  # farthest-corner ellipse
    r = np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)
    stops = [(0, (255, 255, 255)), (.55, (243, 239, 232)), (1, (233, 226, 214))]
    out = np.zeros((H, W, 3), np.float32)
    for c in range(3):
        out[..., c] = np.interp(r, [s[0] for s in stops], [s[1][c] for s in stops])
    return out
def ease(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
def build(sid):
    card = np.asarray(Image.open(f'{C}/{sid}.jpg').convert('RGB')).astype(np.float32)
    bg = bg_grad()
    diff = np.abs(card - bg).max(axis=2)
    a = np.clip((diff - 3) * 14, 0, 255).astype(np.uint8)
    a = Image.fromarray(a).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2))
    fg = Image.fromarray(card.astype(np.uint8)).convert('RGBA'); fg.putalpha(a)
    base = Image.fromarray(bg.astype(np.uint8)).convert('RGBA')
    # groups by y band: (y0, y1, start s, dur s, kind)
    G = [(230, 440, .0, .6, 'up'), (440, 600, .35, .6, 'up'), (600, 1285, .7, 1.0, 'zoom'),
         (1285, 1435, 1.6, .6, 'up'), (1435, 1600, 2.1, .6, 'up'), (1600, 1710, 2.6, .6, 'up')]
    parts = []
    for y0, y1, s, d, k in G:
        p = fg.crop((0, y0, W, y1)); parts.append((p, y0, s, d, k))
    tmp = f'{D}/_{sid}'; os.makedirs(tmp, exist_ok=True)
    for f in range(FPS * SEC):
        t = f / FPS; fr = base.copy()
        for p, y0, s, d, k in parts:
            e = ease((t - s) / d)
            if e <= 0: continue
            q = p
            if k == 'zoom':
                sc = .82 + .18 * e
                q = p.resize((round(W * sc), round(p.height * sc)), Image.LANCZOS)
                al = q.getchannel('A').point(lambda v, e=e: v * e); q.putalpha(al)
                fr.alpha_composite(q, ((W - q.width) // 2, y0 + (p.height - q.height) // 2))
                # light sweep across the watch, once, after it lands
                st = (t - (s + d)) / .9
                if 0 < st < 1:
                    sx = int(-300 + st * (W + 600)); band = Image.new('L', (W, p.height), 0)
                    m = np.zeros((p.height, W), np.float32); xx = np.arange(W)[None, :] + np.arange(p.height)[:, None] * .45
                    m = np.clip(1 - np.abs(xx - sx) / 90, 0, 1) * 110
                    band = Image.fromarray(m.astype(np.uint8)); wa = p.getchannel('A')
                    band = Image.fromarray(np.minimum(np.asarray(band), np.asarray(wa)).astype(np.uint8))
                    fr.alpha_composite(Image.composite(Image.new('RGBA', (W, p.height), (255, 255, 255, 255)), Image.new('RGBA', (W, p.height), 0), band), (0, y0))
            else:
                al = q.getchannel('A').point(lambda v, e=e: v * e); q = q.copy(); q.putalpha(al)
                fr.alpha_composite(q, (0, y0 + int(40 * (1 - e))))
        # slow push-in over the last part
        z = 1 + .035 * ease((t - 3.2) / 4.8)
        if z > 1:
            zw, zh = round(W * z), round(H * z); fr = fr.resize((zw, zh), Image.BICUBIC).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
        fr.convert('RGB').save(f'{tmp}/{f:04d}.jpg', quality=93)
    out = f'{D}/{sid}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                    '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], check=True)
    subprocess.run(['rm', '-rf', tmp]); print(out, os.path.getsize(out) // 1024, 'KB')
for sid in sys.argv[1:]: build(sid)

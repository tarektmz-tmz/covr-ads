"""Cut the avatar out of every frame (rembg u2net_human_seg), soft edges, short bottom fade.
Usage: python3 cutout.py avatar.mp4 outdir"""
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove

src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
sess = new_session('u2net_human_seg')
W0, H0 = 1080, 1920
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={W0}:{H0},fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
TW, CROP_H, FADE = 640, .74, .16
box = None; prev = None; i = 0
while True:
    buf = p.stdout.read(W0 * H0 * 3)
    if len(buf) < W0 * H0 * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H0, W0, 3)
    STEP = int(os.environ.get("STEP", "1"))
    if i % STEP == 0 or prev is None:
        small = Image.fromarray(fr).resize((540, 960), Image.BILINEAR)
        mraw = remove(small, session=sess, only_mask=True).resize((W0, H0), Image.BILINEAR)
        mraw = np.asarray(mraw).astype(np.float32)
    m = mraw
    if prev is not None: m = .6 * m + .4 * prev
    prev = m
    if box is None: box = tuple(int(v) for v in os.environ.get('BOX', '150,600,1030,1920').split(','))
    rgba = np.dstack([fr, m.astype(np.uint8)])
    im = Image.fromarray(rgba, 'RGBA').crop(box)
    im = im.resize((TW, round(im.height * TW / im.width)), Image.LANCZOS)
    im = im.crop((0, 0, im.width, 620))
    a = im.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(4))
    g = np.ones((im.height, im.width), np.float32); n = int(im.height * FADE); g[-n:] = np.linspace(1, 0, n)[:, None] ** 1.2
    im.putalpha(Image.fromarray((np.asarray(a) * g).astype(np.uint8)))
    im.save(f'{out}/{i:05d}.png', compress_level=1); i += 1
    if i % 150 == 0: print(i, flush=True)
print('frames', i, 'box', box)

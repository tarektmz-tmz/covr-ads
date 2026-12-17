"""Cut-out with MediaPipe selfie_multiclass (cleaner hair than rembg on small boxes). Same output as cutout.py.
Usage: BOX=x0,y0,x1,y1 MODEL=selfie_multiclass_256x256.tflite python3 cutout_mp.py src.mp4 outdir"""
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageFilter
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=os.environ['MODEL']), output_confidence_masks=True))
W0, H0 = 1080, 1920; TW, CROP_H, FADE = 640, 620, .16
box = tuple(int(v) for v in os.environ['BOX'].split(','))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={W0}:{H0},fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
prev = None; i = 0
while True:
    buf = p.stdout.read(W0 * H0 * 3)
    if len(buf) < W0 * H0 * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H0, W0, 3)[box[1]:box[3], box[0]:box[2]].copy()
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=fr))
    m = 1 - r.confidence_masks[0].numpy_view().astype(np.float32)
    m = np.clip((m - .35) / .5, 0, 1)                      # drop faint background ghosts
    if prev is not None: m = .65 * m + .35 * prev          # calm flicker
    prev = m
    im = Image.fromarray(np.dstack([fr, (m * 255).astype(np.uint8)]), 'RGBA')
    im = im.resize((TW, round(im.height * TW / im.width)), Image.LANCZOS).crop((0, 0, TW, CROP_H))
    a = im.getchannel('A').filter(ImageFilter.GaussianBlur(2))
    g = np.ones((im.height, im.width), np.float32); n = int(im.height * FADE); g[-n:] = np.linspace(1, 0, n)[:, None] ** 1.2
    im.putalpha(Image.fromarray((np.asarray(a) * g).astype(np.uint8)))
    im.save(f'{out}/{i:05d}.png', compress_level=1); i += 1
print('frames', i, 'box', box)
os._exit(0)

"""Cut Tarek out of the HeyGen clip (selfie_multiclass), keep the biggest person blob. MODEL=.tflite python3 cutout.py src.mp4 outdir height part/parts (25 fps)"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageFilter
import cv2, mediapipe as mp; cv2.setNumThreads(1)
from mediapipe.tasks.python import vision, BaseOptions
src, out, HH = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(out, exist_ok=True)
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=os.environ['MODEL']), output_confidence_masks=True))
W, H = 1080, 1920; X0, Y0, X1, Y1 = [int(v) for v in os.environ.get('BOX', '100,330,980,1690').split(',')]; prev = None; i = -1; K, N = [int(v) for v in sys.argv[4].split('/')]; TOT = 844; A, Z = K * TOT // N, (K + 1) * TOT // N if K < N - 1 else 10 ** 6
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
def conf(a): return 1 - seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(a))).confidence_masks[0].numpy_view().astype(np.float32).squeeze()
while len(b := p.stdout.read(W * H * 3)) == W * H * 3:
    i += 1
    if i < A - 3: continue
    if i >= Z: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3)[Y0:Y1, X0:X1]; m = conf(f); hy = 520; m2 = conf(f[:hy, 180:700]); m[:hy - 60, 180:700] = m2[:hy - 60]     # head again at higher detail
    m = np.clip((m - .4) / .45, 0, 1); n, lab, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8)); k = 1 + int(np.argmax(st[1:, 4])); m *= cv2.dilate((lab == k).astype(np.uint8), np.ones((9, 9)))
    m = m if prev is None else .7 * m + .3 * prev; prev = m; g = cv2.erode(m, np.ones((3, 3))); g = cv2.GaussianBlur(g, (0, 0), 1.6)
    if i < A: continue
    im = Image.fromarray(np.dstack([f, (g * 255).astype(np.uint8)]), 'RGBA'); im.resize((round(im.width * HH / im.height), HH), Image.LANCZOS).save(f'{out}/{i:05d}.png', compress_level=1)
print(i); os._exit(0)

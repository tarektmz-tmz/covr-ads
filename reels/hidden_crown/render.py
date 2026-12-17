"""Full render: talking avatar frames (av/), voice (voice.wav), words.json from align.py.
usage: python3 render.py OUT.mp4"""
import sys, os, glob, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)) + '/'
os.chdir(D)
import build
FPS = 30
AV = sorted(glob.glob(D + 'av/*.png'))
N = int(build.TOTAL * FPS)

def avatar(i):
    im = Image.open(AV[min(i, len(AV) - 1)]).convert('RGBA')
    im = im.resize((500, round(im.height * 500 / im.width)), Image.LANCZOS).crop((0, 0, 500, 470))
    return im

def job(r):
    build.init()
    for i in r:
        build.L['av'] = avatar(i)
        build.frame(i / FPS).save(f'{D}fr/{i:05d}.jpg', quality=93)

if __name__ == '__main__':
    os.makedirs(D + 'fr', exist_ok=True)
    W = 8; chunks = [range(k * N // W, (k + 1) * N // W) for k in range(W)]
    with Pool(W) as p: p.map(job, chunks)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', D + 'fr/%05d.jpg', '-i', D + 'voice.wav',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    '-af', 'apad', '-shortest', '-movflags', '+faststart', sys.argv[1]], check=True)
    print('ok', N, 'frames', len(AV), 'avatar frames')

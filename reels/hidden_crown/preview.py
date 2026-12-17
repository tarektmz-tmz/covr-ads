import sys, os, subprocess
from multiprocessing import Pool
import build
FPS=15; N=int(build.TOTAL*FPS)
def job(r):
    build.init(); out=[]
    for i in r: build.frame(i/FPS).resize((540,960)).save(f'pv/{i:05d}.jpg',quality=85)
os.makedirs('pv',exist_ok=True)
chunks=[range(k,N,4) for k in range(4)]
with Pool(4) as p: p.map(job,chunks)
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i','pv/%05d.jpg','-c:v','libx264','-pix_fmt','yuv420p','-crf','23','hidden_crown_visual_preview.mp4'],check=True)
print('ok',N)

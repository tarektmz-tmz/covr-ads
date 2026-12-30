"""SOLD story, 7 s (Tarek 28 Dec): our story style B, the watch, then a red SOLD stamp lands on top. No price, no music, safe zone x 90-990, y 230-1700.
ONLY for watches that were really sold (names from Tarek or paid Shopify orders). Log every one in sold_log.json, never the same watch twice.
Usage: python3 sold.py day1_1 OUT.mp4 [stills]"""
import sys, os, math, subprocess, numpy as np
SP = float(os.environ.get('SP', 1.25))   # speed (Tarek 30 Dec: a bit faster)
from styles import *
class Sold(B):
    def __init__(s, sid):
        super().__init__(sid); s.c2 = card(900, 96, GOLD + (255,), 48, 0); put(s.c2, txt('Looking for one? DM us', I(38), INK), 36 + 48)
        s.wt = s.cut(930, .7); f = O(int(os.environ.get('SZ', 360))); w = int(f.getlength('SOLD')); p = Image.new('RGBA', (w + 150, 480)); d = ImageDraw.Draw(p); RD = (232, 26, 34, 255); FR = os.environ.get('FRAME', '0') == '1'   # Tarek 30 Dec: no white box, just the word
        
        if FR: d.rounded_rectangle((8, 8, p.width - 9, 471), 34, outline=RD, width=16)
        d.text((p.width / 2, 240), 'SOLD', font=f, fill=RD, anchor='mm')
        a = np.asarray(p).astype(np.float32); g = np.random.default_rng(5).random((100, p.width // 4 + 1)).astype(np.float32); g = np.asarray(Image.fromarray(g).resize((p.width, 480), Image.BICUBIC)); a[..., 3] *= np.clip(1.25 - np.clip(g - .72, 0, 1) * 3.2, .35, 1); s.st = Image.fromarray(a.astype(np.uint8))   # ink wear
        s.ss = Image.new('RGBA', s.st.size); s.ss.putalpha(s.st.getchannel('A').point(lambda v: int(v * .75)).filter(ImageFilter.GaussianBlur(14)))
    def frame(s, t):
        T = 1.9; k = t - T; sh = 16 * math.exp(-k * 9) * math.sin(k * 60) if k > 0 else 0; fr = s.bg.copy(); q = e(t / .7); at(fr, s.wt, W / 2 + sh, 1075, (1.12 - .12 * q) + .006 * t, q)
        s.left(fr, s.lg, 236, (t - .5) / .3, 990 - s.lg.width); s.left(fr, s.n1, 330, (t - .6) / .3); y = 330 + s.n1.height + 14
        if s.n2: s.left(fr, s.n2, y, (t - .7) / .3)
        if k > -.16: q = cl((k + .16) / .16); z = 2.3 - 1.3 * q ** 2; at(fr, s.ss, W / 2 + 8, 1089, z, q, -12); at(fr, s.st, W / 2, 1075, z, cl(q * 1.4), -12)
        at(fr, s.c2, W / 2, 1640, 1, e((k - .7) / .3)); return fr
if __name__ == '__main__':
    st = Sold(sys.argv[1]); out = sys.argv[2]
    if len(sys.argv) > 3: [st.frame(float(x)).convert('RGB').save(f'{out[:-4]}_{x}.jpg', quality=92) for x in sys.argv[3].split(',')]; sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(round(FPS * SEC / SP)): ff.stdin.write(st.frame(i / FPS * SP).convert('RGB').tobytes())
    ff.stdin.close(); ff.wait(); print(out)

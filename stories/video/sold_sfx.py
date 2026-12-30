"""Sound effects (no music) for a SOLD story: soft whoosh in, stamp slam at 1.9 s, small pop for the button. python3 sold_sfx.py IN.mp4 OUT.mp4"""
import sys, os, subprocess, tempfile, wave, numpy as np
SR = 48000; SP = float(os.environ.get('SP', 1.25)); N = int(SR * 7 / SP); out = np.zeros(N); g = np.random.default_rng(3)
def band(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F * (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4)), len(x))
def add(x, t, v): i = int(t * SR); out[i:i + len(x)] += x[:N - i] * v
HIT = 1.9 / SP   # the stamp lands
def T(d): return np.arange(int(d * SR)) / SR
n = lambda d: g.standard_normal(int(d * SR))
def norm(x): return x / np.abs(x).max()
t = T(.8); add(norm(band(n(.8), 250, 1500) * np.sin(np.pi * t / .8) ** 2), 0, .16)                       # watch appears
t = T(.3); add(norm(band(n(.3), 500, 4500) * (t / .3) ** 3), HIT - .3, .30)                                    # stamp flies in
t = T(.6); ph = 2 * np.pi * np.cumsum(52 + 110 * np.exp(-t * 28)) / SR; add(np.tanh(2.2 * np.sin(ph) * np.exp(-t * 11)), HIT, .80)   # body of the slam
t = T(.12); add(norm(band(n(.12), 700, 6000) * np.exp(-t * 60)), HIT, .90)                               # hard contact
t = T(.35); add(norm(band(n(.35), 150, 900) * np.exp(-t * 16)), HIT, .45)                                 # wood of the desk
t = T(.16); add(norm(sum(np.sin(2 * np.pi * f * t) for f in (310, 487, 742)) * np.exp(-t * 45)), HIT + .055, .16)   # small rattle
t = T(1.1); add(norm(band(n(1.1), 200, 2200) * np.exp(-t * 6)), HIT + .03, .07)                                # room
t = T(.12); add(np.sin(2 * np.pi * np.cumsum(520 + 380 * np.clip(t / .05, 0, 1)) / SR) * np.exp(-t * 38) * np.clip(t / .003, 0, 1), 2.62 / SP, .20)   # button pop
out = norm(np.tanh(out * 1.1)) * .84
w = tempfile.mktemp('.wav'); f = wave.open(w, 'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype('<i2').tobytes()); f.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[1], '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-movflags', '+faststart', sys.argv[2]], check=True)

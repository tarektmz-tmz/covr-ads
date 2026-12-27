"""His own recorded voice of the 'always going up' reel (0 credits): long pauses cut (never slowed or sped up), guide part from ../lost_value_reel after watch 2.
usage: python3 voice.py src.wav(44.1k mono) -> voice.wav + parts.json"""
import sys, json, wave, numpy as np
def rd(p): v = wave.open(p); assert v.getnchannels() == 1; return np.frombuffer(v.readframes(10**9), '<i2').astype(np.float32) / 32768, v.getframerate()
a, sr = rd(sys.argv[1]); g, s2 = rd('../lost_value_reel/voice_v3.wav'); assert sr == s2 == 44100
def runs(a, th, gap=.1):
    n = int(.01 * sr); r = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)); o = []
    for i in np.where(r > th)[0]:
        if o and i - o[-1][1] <= gap * 100: o[-1][1] = i
        else: o.append([i, i])
    return [(x * .01, y * .01 + .01) for x, y in o if y - x >= 3]
def tight(a, th, cap):
    R = runs(a, th); out = []; f = int(.012 * sr)
    for k, (x, y) in enumerate(R):
        nx = R[k + 1][0] if k + 1 < len(R) else min(len(a) / sr, y + .2); keep = min(nx - y, cap)
        x0 = 0 if k == 0 else x - .05; x0 = max(x0, R[0][0] - .05); s = a[int(x0 * sr):int((y + max(.06, keep - .05)) * sr)].copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); out.append(s)
    return np.concatenate(out)
W = json.load(open('../lost_value_reel/words_v3.json')); i0 = next(i for i, w in enumerate(W) if w[0] == 'If' and i > 40 and W[i + 1][0].startswith("you'")); i1 = next(i for i, w in enumerate(W) if w[0].startswith('Three')); p0, p1 = W[i0][1] - .12, W[i1][1] - .12
cut = float(sys.argv[2])   # quiet spot between watch 2 and 'Three'
sp = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean()); pit = g[int(p0 * sr):int(p1 * sr)]; A, B = tight(a[:int(cut * sr)], .008, .26), tight(a[int(cut * sr):], .008, .26); k = sp(pit) / sp(a); print('gain', k)
lim = lambda x: np.where(np.abs(x) > .8, np.sign(x) * (.8 + .19 * np.tanh((np.abs(x) - .8) / .19)), x); z = np.zeros(int(.15 * sr))
A, B = lim(A * k), lim(B * k); v = np.concatenate([A, z, pit, z * .0, B]); o = wave.open('voice.wav', 'wb'); o.setparams((1, 2, sr, 0, 'NONE', '')); o.writeframes((v * 32767).astype('<i2').tobytes()); o.close()
off = (len(A) + len(z)) / sr; json.dump(dict(A=len(A) / sr, pitch=off, B=off + 2 * 0 + (len(pit) + len(z)) / sr, words=[[w, round(x - p0 + off, 3), round(y - p0 + off, 3)] for w, x, y in W[i0:i1]]), open('parts.json', 'w')); print(len(A) / sr, off, len(v) / sr)

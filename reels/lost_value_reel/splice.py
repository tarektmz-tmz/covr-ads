"""Puts the new lists line into his voice: voice_exact_r2.wav + voice_lists_line.wav -> voice_v3.wav + words_v3.json (natural speed, no added pauses)."""
import json, wave, numpy as np
def rd(p): v = wave.open(p); assert v.getnchannels() == 1; return np.frombuffer(v.readframes(10**9), '<i2').astype(np.float32), v.getframerate()
a, sr = rd('voice_exact_r2.wav'); b, s2 = rd('voice_lists_line.wav'); assert sr == s2, (sr, s2)
W = json.load(open('words_exact_r2.json')); k = next(i for i, x in enumerate(W) if x[0] == 'If' and x[1] > 30)
L = [('We', .233, .427), ('also', .466, .543), ('have', .659, .737), ('prepared', .776, .931), ('lists', 1.125, 1.396), ('to', 1.513, 1.552), ('help', 1.59, 1.746), ('you', 1.784, 1.862), ('purchase', 1.901, 2.25), ('your', 2.288, 2.405), ('best', 2.444, 2.56), ('watch.', 2.676, 2.95)]
r = lambda x, t: float(np.sqrt(np.mean(x[max(0, int((t - .012) * sr)):int((t + .012) * sr)] ** 2) + 1e-9))
c = float(min(np.arange(W[k - 1][2] - .02, W[k][1] + .02, .004), key=lambda t: r(a, t)))   # quietest point before 'If you want'
b = b[int(.12 * sr):]; off = .12
sp = lambda x: float(np.sqrt(np.mean(x[np.abs(x) > 300] ** 2))); near = a[int((c - 8) * sr):int(c * sr)]; g = sp(near) / sp(b); print('cut', round(c, 3), 'level gain', round(g, 2))
b = np.clip(b * np.clip(g, .7, 1.4), -32000, 32000); f = int(.008 * sr); b[:f] *= np.linspace(0, 1, f); b[-f:] *= np.linspace(1, 0, f); i = int(c * sr); gap = len(b) / sr
o = wave.open('voice_v3.wav', 'wb'); o.setparams((1, 2, sr, 0, 'NONE', '')); o.writeframes(np.concatenate([a[:i], b, a[i:]]).astype('<i2').tobytes()); o.close()
json.dump(W[:k] + [[w, round(c - off + x, 3), round(c - off + y, 3)] for w, x, y in L] + [[w, round(x + gap, 3), round(y + gap, 3)] for w, x, y in W[k:]], open('words_v3.json', 'w')); print('added', round(gap, 2))

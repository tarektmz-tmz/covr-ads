"""Re-orders his voice (0 credits): 1 rose gold GMT, 2 white gold Sky-Dweller, PITCH, 3 yellow gold Sky-Dweller, 4 Submariner, 5 Day-Date.
The spoken numbers are swapped so it still counts 1-5. voice_original.wav + words_original.json -> voice.wav + words.json"""
import wave, json, numpy as np
w = wave.open('voice_original.wav'); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
W = json.load(open('words_original.json')); W = [[x, float(s), float(e)] for x, s, e in W]
ix = lambda n, k=0: next(i for i in range(k, len(W)) if W[i][0] == n)
two, three, four, five = ix('Two,'), ix('Three,'), ix('Four,'), ix('Five,'); pit = next(i for i in range(two, len(W)) if W[i][0] == 'If')
rms = lambda t: float(np.sqrt(np.mean(a[int((t - .012) * sr):int((t + .012) * sr)] ** 2)))
def cutpt(i):   # quietest point between word i-1 and word i
    if i == 0: return 0.0
    if i == len(W): return len(a) / sr
    ts = np.arange(W[i - 1][2] - .06, W[i][1] + .03, .004); return float(min(ts, key=rms))
segs = [(0, two), (two, two + 1), (four + 1, five), (pit, three), (three, three + 1), (two + 1, pit), (four, four + 1), (three + 1, four), (five, len(W))]
out, words, t = [], [], 0.0; f = int(.006 * sr)
for i, j in segs:
    c0, c1 = cutpt(i), cutpt(j); x = a[int(c0 * sr):int(c1 * sr)].copy(); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    print(W[i][0], round(c0, 2), round(c1, 2), 'noise at cut', round(rms(max(.02, c0)))); out.append(x); words += [[n, round(s - c0 + t, 3), round(e - c0 + t, 3)] for n, s, e in W[i:j]]; t += len(x) / sr
o = wave.open('voice.wav', 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.concatenate(out).astype(np.int16).tobytes()); o.close()
json.dump(words, open('words.json', 'w')); print(round(t, 2), len(words), len(W))

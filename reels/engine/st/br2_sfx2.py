"""Alternative sound set for br2 (cinematic): riser + sub hit, mechanical counter clicks, sword slash + glass,
falling slide + cash register, boom + shimmer. Writes a wav for an existing br2 render."""
import sys, math, wave
import numpy as np
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
import br as B0
import br2 as V
SR = B0.SR; rng = np.random.default_rng(11)
nz, band, tone = B0.nz, B0.band, B0.tone
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def sub_hit(): n = int(SR * 1.8); t = np.arange(n) / SR; return nz(np.sin(2 * np.pi * (48 - 14 * t) * t) * np.exp(-t / .55) * np.minimum(1, t / .003))
def click(): n = int(SR * .035); return nz(band(rng.standard_normal(n), 1800, 5200) * env(n, .0005, .004) + .5 * tone(2600, .035, .003)[:n])
def slash():
    n = int(SR * .32); t = np.arange(n) / SR; x = rng.standard_normal(n); out = np.zeros(n)
    for i in range(0, n, 512):   # band sweeping up = sword swish
        lo = 800 + 7000 * (i / n); seg = band(x[i:i + 512], lo, lo + 2500); out[i:i + len(seg)] = seg
    return nz(out * np.sin(np.pi * t / t[-1]) ** 1.5)
def glass():
    n = int(SR * 1.1); t = np.arange(n) / SR; x = band(rng.standard_normal(n), 3000, 12000) * np.exp(-t / .05) * .6
    for _ in range(40):
        f = rng.uniform(3000, 9000); s = int(rng.uniform(0, .25) * SR); m = n - s
        x[s:] += rng.uniform(.1, .35) * np.sin(2 * np.pi * f * t[:m]) * np.exp(-t[:m] / rng.uniform(.05, .25))
    return nz(x)
def slide(d):
    n = int(SR * d); t = np.arange(n) / SR; f = 1400 * (1 - .55 * (t / d) ** .8)
    return nz(np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.minimum(1, t / .05) * (1 - t / d) ** .3) * .6)
def shimmer():
    n = int(SR * 2.2); t = np.arange(n) / SR; x = np.zeros(n)
    for i in range(14):
        f = 2093 * 2 ** (rng.integers(0, 12) / 12) * rng.choice([1, 2]); s = int(SR * .06 * i); m = n - s
        x[s:] += .5 * np.sin(2 * np.pi * f * t[:m]) * np.exp(-t[:m] / .6)
    return nz(x)
def reverse_swell(d=1.2):
    n = int(SR * d); t = np.arange(n) / SR; x = band(rng.standard_normal(n), 2500, 11000) * (t / d) ** 3
    return nz(x + .4 * np.sin(2 * np.pi * np.cumsum(120 + 500 * (t / d) ** 2) / SR) * (t / d) ** 2)
out = np.zeros(int(SR * V.TOTAL), np.float32)
def add(s, t, v):
    i = int(SR * t); m = min(len(s), len(out) - i)
    if m > 0: out[i:i + m] += v * s[:m]
add(reverse_swell(1.2), .1, .35); add(sub_hit(), 1.3, .6)
for (a, b) in (V.T_RET, V.T_OUR):          # mechanical counter clicks following the easing
    t = a
    while t < b:
        p = (t - a) / (b - a); add(click(), t, .35); t += .035 + .1 * (1 - math.sin(math.pi * p))
add(slash(), V.T_CUT - .2, .6); add(glass(), V.T_CUT, .45); add(sub_hit(), V.T_CUT, .45)
add(slide(V.T_OUR[1] - V.T_OUR[0]), V.T_OUR[0], .22); add(B0.kaching(), V.T_OUR[1], .6)
add(sub_hit(), V.T_BADGE, .7); add(shimmer(), V.T_BADGE + .05, .35); add(B0.whoosh(.6), V.T_CTA - .2, .25)
out *= .95 / np.abs(out).max()
w = wave.open(sys.argv[2], 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()

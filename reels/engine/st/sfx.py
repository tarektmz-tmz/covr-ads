"""Sound effects for cia2 (synthesised, our own): whooshes on scene changes, stamps, cash register, gavel,
glass smash, chimes, clock ticks, typing, paper. Writes cia2/voice_sfx.wav (voice + effects)."""
import sys, os, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cia2
from cia2 import T, EV, S

SR = 44100; rng = np.random.default_rng(7)


def read_wav(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; return a


def env(n, att, dec):
    t = np.arange(n) / SR; return np.minimum(1, t / max(att, 1e-4)) * np.exp(-t / dec)


def band(x, lo, hi):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); f[(fr < lo) | (fr > hi)] = 0; return np.fft.irfft(f, len(x))


def norm(x): return x / (np.abs(x).max() + 1e-9)


def whoosh(d=.38):
    n = int(SR * d); x = band(rng.standard_normal(n), 300, 4000); t = np.linspace(0, 1, n)
    return norm(x * np.sin(np.pi * t) ** 2)


def stamp():
    n = int(SR * .35); t = np.arange(n) / SR
    thud = np.sin(2 * np.pi * (90 - 40 * t) * t) * np.exp(-t / .07)
    click = band(rng.standard_normal(n), 200, 2500) * np.exp(-t / .015)
    return norm(thud + .6 * click)


def kaching():
    n = int(SR * 1.2); t = np.arange(n) / SR; x = np.zeros(n)
    x += band(rng.standard_normal(n), 1000, 6000) * np.exp(-t / .02) * .5
    for f, a in ((2093, 1), (2637, .7), (3136, .6), (4186, .4)):
        st = int(SR * .07); x[st:] += a * np.sin(2 * np.pi * f * t[:n - st]) * np.exp(-t[:n - st] / .35)
    return norm(x)


def gavel():
    n = int(SR * .25); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 180 * t) + .6 * np.sin(2 * np.pi * 410 * t)) * np.exp(-t / .04) + .7 * band(rng.standard_normal(n), 500, 3000) * np.exp(-t / .01)
    return norm(x)


def smash():
    n = int(SR * 1.0); t = np.arange(n) / SR
    x = band(rng.standard_normal(n), 2500, 12000) * np.exp(-t / .25)
    for k in range(25):
        s = int(SR * rng.uniform(.02, .6)); m = int(SR * .012)
        if s + m < n: x[s:s + m] += rng.uniform(.3, 1) * np.sin(2 * np.pi * rng.uniform(3000, 7000) * t[:m]) * np.exp(-t[:m] / .004)
    x += 1.2 * np.sin(2 * np.pi * 60 * t) * np.exp(-t / .1)
    return norm(x)


def chime():
    n = int(SR * 1.4); t = np.arange(n) / SR; x = np.zeros(n)
    for i, f in enumerate((1568, 2093, 2637, 3136)):
        st = int(SR * .07 * i); x[st:] += np.sin(2 * np.pi * f * t[:n - st]) * np.exp(-t[:n - st] / .45)
    return norm(x)


def tick():
    n = int(SR * .03); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * 1800 * t) * np.exp(-t / .004))


def key():
    n = int(SR * .05); t = np.arange(n) / SR; return norm(band(rng.standard_normal(n), 800, 5000) * np.exp(-t / .008))


def paper():
    n = int(SR * .5); x = band(rng.standard_normal(n), 1500, 8000); e = np.abs(np.convolve(rng.standard_normal(n), np.ones(800) / 800, 'same'))
    return norm(x * e * np.sin(np.pi * np.linspace(0, 1, n)))


def build():
    v = read_wav(S + 'voice.wav'); total = cia2.words[-1]['e'] + 3.0
    out = np.zeros(int(SR * (total + .5)), np.float32); out[:len(v)] += v
    def add(snd, t, vol):
        i = int(SR * t)
        if i < 0 or i >= len(out): return
        m = min(len(snd), len(out) - i); out[i:i + m] += vol * snd[:m]
    cia2.build_scenes() if not cia2.SCENES else None
    for t0, t1, fn in cia2.SCENES:
        if t0 > 0: add(whoosh(), t0 - .25, .07)
    add(chime(), .25, .08)
    for k in ('bribe_stamp', 'insult_stamp', 'yes_stamp', 'destroyed'): add(stamp(), EV[k], .32)
    for t in EV['cia_stamps']: add(stamp(), t, .26)
    for t in EV['kaching']: add(kaching(), t, .14)
    for t in EV['gavel']: add(gavel(), t, .34)
    add(smash(), EV['smash'], .22)
    add(chime(), EV['gift_open'] + .3, .09); add(chime(), T['s8'] + .2, .09); add(chime(), T['s7'] + .2, .07)
    add(whoosh(.5), EV['tag'], .06)
    t = T['days'] + .3
    while t < T['pay'] - .1: add(tick(), t, .09); t += .25
    for i in range(14): add(key(), T['order'] + .04 * i * 1.0 + i * .03, .08)
    add(paper(), T['cons'], .08); add(paper(), T['s5'], .08)
    pk = np.abs(out).max(); print('peak', round(float(pk), 3))
    if pk > .98: out *= .98 / pk
    w = wave.open(S + 'voice_sfx.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()


if __name__ == '__main__':
    build()

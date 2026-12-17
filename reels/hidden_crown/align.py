"""Whisper word timings on voice.wav, mapped onto the script words -> words.json"""
import re, json, wave, difflib, os
import numpy as np
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__)) + '/'
SCRIPT = open(D + 'script_ours.txt').read().split()
def c(x): return re.sub(r'[^a-z0-9]', '', x.lower())
wv = wave.open(D + 'voice.wav'); a = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel('medium', compute_type='int8')
segs, _ = m.transcribe(a, word_timestamps=True, language='en', initial_prompt=' '.join(SCRIPT))
hw = [(c(w.word), w.start, w.end) for s in segs for w in s.words]
sm = difflib.SequenceMatcher(a=[c(x) for x in SCRIPT], b=[h[0] for h in hw], autojunk=False)
T = [None] * len(SCRIPT)
for blk in sm.get_matching_blocks():
    for k in range(blk.size): T[blk.a + k] = (hw[blk.b + k][1], hw[blk.b + k][2])
known = [i for i, x in enumerate(T) if x]
print('matched', len(known), 'of', len(SCRIPT))
for i in range(len(T)):                       # interpolate gaps between matched words
    if T[i]: continue
    p = max([k for k in known if k < i], default=None); n = min([k for k in known if k > i], default=None)
    s0 = T[p][1] if p is not None else 0.; s1 = T[n][0] if n is not None else s0 + .4
    gp = (p if p is not None else -1); gn = (n if n is not None else len(T)); f = (i - gp) / (gn - gp); f2 = (i + 1 - gp) / (gn - gp)
    T[i] = (s0 + (s1 - s0) * f, s0 + (s1 - s0) * f2)
json.dump([{'w': w, 's': round(s, 3), 'e': round(e, 3)} for w, (s, e) in zip(SCRIPT, T)], open(D + 'words.json', 'w'))
print('end', T[-1][1])

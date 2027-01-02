"""Real word times for the price reels: whisper hears each voice.wav, times go onto the on-screen words (numbers shown as digits).   python3 p27_align.py"""
import re,json,difflib,subprocess,os
import numpy as np
from faster_whisper import WhisperModel
import p27_make as P
c=lambda x:re.sub(r'[^a-z0-9]','',x.lower()); m=WhisperModel('medium',compute_type='int8')
import sys
for n,x in P.S.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    W=[w.partition('/')[0] for w in x.split() if w!='|']
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',P.H+n+'/voice.wav','-ac','1','-ar','16000','-f','s16le','-']),'<i2').astype('f4')/32768
    hw=[(c(w.word),w.start,w.end,w.word) for s in m.transcribe(a,word_timestamps=True,language='en',condition_on_previous_text=False,vad_filter=True)[0] for w in s.words]
    # digits whisper splits ("67" ",450") are joined again
    h=[]
    for w in hw:
        if h and w[3].startswith(',') : h[-1]=(h[-1][0]+w[0],h[-1][1],w[2],'')
        else: h.append(w)
    print(n,' '.join(w[0] for w in h)); sm=difflib.SequenceMatcher(a=[c(w) for w in W],b=[w[0] for w in h],autojunk=False); T=[None]*len(W)
    for b in sm.get_matching_blocks():
        for k in range(b.size): T[b.a+k]=h[b.b+k][1:3]
    miss=[W[i] for i,t in enumerate(T) if not t]; print('  not matched:',miss)
    for i,t in enumerate(T):
        if t: continue
        p=i-1; q=next((k for k in range(i,len(T)) if T[k]),None); s0=T[p][1] if i else 0; s1=T[q][0] if q else s0+.4; T[i]=(s0,s0+(s1-s0)/((q or i+1)-i))
    json.dump([dict(w=w,s=round(float(s),3),e=round(float(e),3)) for w,(s,e) in zip(W,T)],open(P.H+n+'/words.json','w'),indent=0); print('  ',[(w,round(float(t[0]),2)) for w,t in zip(W,T) if w[0].isdigit()],'end',round(float(T[-1][1]),2))

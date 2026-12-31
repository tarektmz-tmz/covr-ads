"""Shared, clear guide section from Tarek's existing voice (31 Dec, 0 credits): make_money v6 (what the guide does) + always_going_up (link in bio).
python3 make.py -> voice.wav + words.json at final speed. Reused at the end of every trial (win.py, repeats.py)."""
import json,os,re,subprocess,wave,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; R=H+'../'; SR=48000; c=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
def pcm(p,sp): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-af',f'atempo={sp}','-ac','1','-ar','48000','-f','s16le','-']),'<i2').astype('f4')/32768
MM=[(a,s,e) for a,s,e in json.load(open(R+'../make_money_reel/words.json'))]; AG=[(x['w'],x['s'],x['e']) for x in json.load(open(R+'always_going_up/words.json'))]; NB=[(x['w'],x['s'],x['e']) for x in json.load(open(R+'never_buy_retail/words.json'))]
def span(W,a,b):
    a=[c(x) for x in a.split()]; b=[c(x) for x in b.split()]; n=[c(w[0]) for w in W]; i=max(k for k in range(len(n)) if n[k:k+len(a)]==a); j=min(k for k in range(i,len(n)) if n[k:k+len(b)]==b)+len(b)-1; return i,j
i,j=span(NB,'which watch to buy','to avoid'); d1=NB[j][2]-NB[i][1]; i,j=span(MM,'which watch to buy','to avoid'); d2=MM[j][2]-MM[i][1]; SPM=round(1.10*d2/d1,3); print('same words: trial',round(d1,2),'make_money',round(d2,2),'-> speed',SPM)
PARTS=[(MM,R+'../make_money_reel/voice.wav',SPM,'And if you want to learn','best watch',.42),(AG,R+'always_going_up/voice.wav',1.10,'The link for the guide','a dealer',0)]
FIX={'It':'It'}; out=[]; words=[]; t=0
for W,p,sp,a,b,gap in PARTS:
    i,j=span(W,a,b); off=.12 if W is AG else 0; x=pcm(p,sp); s=(W[i][1]-off)/sp-.05; e=(W[j][2]-off)/sp+.16; y=x[int(s*SR):int(e*SR)].copy(); m=480; y[:m]*=np.linspace(0,1,m); y[-m*4:]*=np.linspace(1,0,m*4)
    l=np.sqrt((y[np.abs(y)>.02]**2).mean()); y*=.115/l
    for k in range(i,j+1):
        w=W[k][0]; w+=('' if w[-1] in '.,?' or k<j else '.'); words.append(dict(w=w,s=round(t+(W[k][1]-off)/sp-s,3),e=round(t+(W[k][2]-off)/sp-s,3)))
    out.append(y); t+=len(y)/SR; out.append(np.zeros(int(gap*SR),'f4')); t+=int(gap*SR)/SR
v=np.concatenate(out); f=wave.open(H+'voice.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(v,-.98,.98)*32767).astype('<i2').tobytes()); f.close(); json.dump(words,open(H+'words.json','w'),indent=0); print(round(len(v)/SR,2),'s:',' '.join(x['w']+'|%.1f'%x['s'] for x in words))

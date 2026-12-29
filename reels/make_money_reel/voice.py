"""0 credits: his own voice from the remake of 'Rolex that make you money' (cut before 'DM me') + the usual guide pitch from ../lost_value_reel. -> voice.wav, words.json, timing.json"""
import json, os, subprocess, wave, numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; SR=48000
rd=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def quiet(x,p,q):
    r=lambda t:float(np.sqrt(np.mean(x[int((t-.01)*SR):int((t+.01)*SR)]**2)+1e-12)); return float(min(np.arange(p,q,.004),key=r))
R=json.load(open(H+'words_raw.json')); W=[]
for w,s,e in R:
    if w.startswith('DM'): break
    if w.startswith('-'): W[-1][0]+=w; W[-1][2]=e
    else: W.append([w,s,e])
L=json.load(open(H+'../lost_value_reel/words_v3.json')); a=next(i for i in range(len(L)) if L[i][0]=='If' and L[i+2][0].startswith('wondering')); b=next(i for i in range(a,len(L)) if L[i][0].startswith('link'))
v=rd(H+'../publish/remake_dont_just_make_money_reel_9x16.mp4'); p=rd(H+'../lost_value_reel/voice_v3.wav')
v1=quiet(v,40.18,40.4); p0=quiet(p,L[a-1][2]-.02,L[a][1]+.02); p1=quiet(p,L[b][2]+.02,min(L[b][2]+.3,L[b+1][1])); v=v[:int(v1*SR)]; p=p[int(p0*SR):int(p1*SR)]
sp=lambda x:float(np.sqrt(np.mean(x[np.abs(x)>.01]**2))); lv=sp(v)
def fx(x): x=np.clip(x*np.clip(lv/sp(x),.5,2),-.98,.98); f=int(.008*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); return x
o=np.concatenate([fx(v),np.zeros(int(.1*SR),np.float32),fx(p)]); w=wave.open(H+'voice.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
json.dump(W,open(H+'words.json','w')); T=dict(pitch=len(v)/SR+.1,src=p0,src_end=L[b][2],end=len(o)/SR); json.dump(T,open(H+'timing.json','w')); print(T,sp(v),sp(p))

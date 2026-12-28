"""Joins his voice, 0 credits: voice.wav (first reel) + voice_demand_line.wav (28 Dec) + the usual guide pitch from ../../lost_value_reel/voice_v3.wav -> voice_full.wav + timing.json. Natural speed, no added pauses."""
import json, os, subprocess, wave, numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; SR=48000
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
W=json.load(open(H+'../../lost_value_reel/words_v3.json')); a=next(i for i in range(len(W)) if W[i][0].lower()=="we're" and W[i+1][0]=='real'); b=next(i for i in range(a,len(W)) if W[i][0].startswith('link'))
def quiet(x,p,q):
    r=lambda t:float(np.sqrt(np.mean(x[int((t-.01)*SR):int((t+.01)*SR)]**2)+1e-12)); return float(min(np.arange(p,q,.004),key=r))
v=rd(H+'voice.wav'); n=rd(H+'voice_demand_line.wav'); p=rd(H+'../../lost_value_reel/voice_v3.wav'); last=json.load(open(H+'words.json'))[-1][2]
p0=quiet(p,W[a-1][2]-.02,W[a][1]+.02); p1=quiet(p,W[b][2]+.02,min(W[b][2]+.3,W[b+1][1])); v1=quiet(v,last+.03,min(last+.3,len(v)/SR-.02))
v=v[:int(v1*SR)]; n=n[int(.14*SR):int(3.72*SR)]; p=p[int(p0*SR):int(p1*SR)]
sp=lambda x:float(np.sqrt(np.mean(x[np.abs(x)>.01]**2))); L=sp(v)
def fx(x): x=np.clip(x*np.clip(L/sp(x),.5,2),-.98,.98); f=int(.008*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); return x
gap=np.zeros(int(.12*SR),np.float32); print('levels',sp(v),sp(n),sp(p)); o=np.concatenate([fx(v),gap,fx(n),gap,fx(p)])
w=wave.open(H+'voice_full.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
T=dict(line=len(v)/SR+.12,pitch=(len(v)+len(n))/SR+.24,src=p0,src_end=W[b][2],end=len(o)/SR); json.dump(T,open(H+'timing.json','w')); print(T)

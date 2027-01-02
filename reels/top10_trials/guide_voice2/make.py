"""Guide part with the 2027 prices (Tarek, 2 Jan 2027). Cut from his existing recordings: guide_voice + g28_b. 0 credits.   python3 guide_voice2/make.py"""
import sys,os,json,wave
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H+'..')
import importlib.util
sp=importlib.util.spec_from_file_location('mk',H+'../p27_make.py'); mk=importlib.util.module_from_spec(sp); sp.loader.exec_module(mk); SR=mk.SR
mk.A['G']=mk.load('guide_voice')
P=[('G','And if','We also'),('f','We were the first','If you want'),('f',"That's why understanding",'We were the first'),('G','We also','The link'),('G','The link')]
GP=[.30,.22,.30,.22]; o=[]; W=[]; t=0
for i,p in enumerate(P):
    s,w=mk.seg(*p); W+=[dict(w=x['w'],s=round(x['s']+t,3),e=round(x['e']+t,3)) for x in w]; o.append(s); t+=len(s)/SR
    if i<len(GP): o.append(np.zeros(int(GP[i]*SR),'f4')); t+=GP[i]
a=np.concatenate(o); a=np.clip(a*.9/max(.9,np.abs(a).max()),-.98,.98); f=wave.open(H+'voice.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a*32767).astype('<i2').tobytes()); f.close()
json.dump(W,open(H+'words.json','w'),ensure_ascii=False,indent=0); print(round(t,2),' '.join(f"{x['w']}|{x['s']}" for x in W))

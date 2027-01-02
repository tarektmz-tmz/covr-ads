"""Voices of the 3 watch check reels (Tarek, 2 Jan 2027: same points may repeat). Cut from five_tests + the card line of dealer4. 0 credits.   python3 five_make.py"""
import os,json,wave,subprocess,p27_make as mk
import numpy as np
H=mk.H; SR=mk.SR; mk.A['F']=mk.load('five_tests')
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',H+'dealer4/voice.wav','-af','atempo=1.1','-ac','1','-ar',str(SR),'-f','s16le','-']),'<i2').astype('f4')/32768
mk.A['C']=(a,[dict(w=x['w'],s=x['s']/1.1,e=x['e']/1.1) for x in json.load(open(H+'dealer4/words.json'))])
BR=('F','Tip a',"That's check"); BZ=('F','Rotate the','Three.'); CR=('F','Wind the','Four.'); DA=('F','Move the','Five.'); CH=('F','Got a','Failing one'); EN=('F','Failing one','So before'); CA=('C','what is the date','Two, is')
for n,P in dict(five_dj=[BR,CR,DA,CA,EN],five_sub=[BZ,CR,CA,EN],five_dt=[CH,CR,CA,EN]).items():
    o=[];W=[];t=0
    for i,p in enumerate(P):
        s,w=mk.seg(*p); W+=[dict(w=x['w'],s=round(max(0,x['s']+t),3),e=round(x['e']+t,3)) for x in w]; o+=[s,np.zeros(int(.24*SR),'f4')]; t+=len(s)/SR+.24
    W=[dict(x,w='What') if x['w']=='what' else x for x in W]
    a=np.clip(np.concatenate(o),-.98,.98); os.makedirs(H+n,exist_ok=True); f=wave.open(H+n+'/voice.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a*32767).astype('<i2').tobytes()); f.close(); json.dump(W,open(H+n+'/words.json','w'),ensure_ascii=False,indent=0); print(n,round(t,2),' '.join(f"{x['w']}|{x['s']}" for x in W))

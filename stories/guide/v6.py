import numpy as np,wave,re
w=wave.open('voice4.wav');sr=w.getframerate();ch=w.getnchannels();x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).reshape(-1,ch).mean(1)/32768
cuts=[0]+[int(c*sr) for c in (2.14,5.63,9.72,11.39,13.17,15.59,17.25,18.37,19.43)]+[len(x)]
gap=[.3,.4,.5,.5,.35,.5,.6,.2,.2,.4]; out=[];f=int(.01*sr)
for i,g in enumerate(gap):
    seg=x[cuts[i]:cuts[i+1]].copy(); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f); out+=[np.zeros(int(g*sr)),seg]
out=np.concatenate(out); print(len(out)/sr)
o=wave.open('voice6.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes());o.close()
s=open('stage5.html').read()
s=s.replace('C={end:38.1,total:43.6}','C={end:23.3,total:28.6}')
i=s.index("TL=[\n")+4; j=s.index('window.TOTAL')
s=s[:i]+"""
 [2.1,'s',hy("Today's",150),1.2],[6,'s',hy('Buy or',150),1.2],[10.7,'s',hy('Going up',150),1.2],[12.8,'s',hy('Watches that',150),1.2],
 [15.2,'t',tab('watches')],[16.6,'t',()=>q('#grid a[href="#watch-panda"]')],[17.3,'s',by(250),1.1],
 [18.8,'t',tab('lists')],[19.4,'l',lane,.8,tile('daytona')],[20.6,'l',lane,.8,tile('submariner')],[21.75,'l',lane,.8,tile('gmt')]];
"""+s[j:]
open('stage6.html','w').write(s); open('r6.js','w').write(open('r5.js').read().replace('stage5','stage6'))

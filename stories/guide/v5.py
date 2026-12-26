import numpy as np,wave,subprocess,json,os
w=wave.open('voice4.wav');sr=w.getframerate();ch=w.getnchannels();x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).reshape(-1,ch).mean(1)/32768
def quiet(a,b):   # quietest 60 ms between two words
    n=int(.06*sr);best=None
    for s in range(int(a*sr),int(b*sr)-n,int(.005*sr)):
        e=np.sqrt((x[s:s+n]**2).mean())
        if best is None or e<best[0]: best=(e,s+n//2)
    print('cut %.2f rms %.4f'%(best[1]/sr,best[0]));return best[1]
gaps=[(1.75,2.25),(5.3,5.82),(9.5,9.92),(10.93,11.42),(12.72,13.24),(15.1,15.65),(16.83,17.28),(17.98,18.4),(19.03,19.52)]
cuts=[0]+[quiet(*g) for g in gaps]+[len(x)]
start=[0.7,4.3,10.1,16.6,20.7,24.9,30.9,33.5,35.7,38.4]; T=.86; tot=43.6
out=np.zeros(int(tot*sr))
for i,s in enumerate(start):
    seg=x[cuts[i]:cuts[i+1]].copy(); f=int(.012*sr); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    k=np.where(np.abs(seg)>.02)[0]; seg=seg[max(0,k[0]-int(.05*sr)):k[-1]+int(.12*sr)]
    def wr(p,d):
        o=wave.open(p,'wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((np.clip(d,-1,1)*32767).astype(np.int16).tobytes());o.close()
    wr('a.wav',seg);subprocess.run(['ffmpeg','-v','error','-y','-i','a.wav','-af',f'rubberband=tempo={T}:formant=preserved:pitchq=quality','b.wav'],check=False)
    if not os.path.exists('b.wav') or os.path.getsize('b.wav')<2000: subprocess.run(['ffmpeg','-v','error','-y','-i','a.wav','-af',f'atempo={T}','b.wav'],check=True)
    o=wave.open('b.wav');d=np.frombuffer(o.readframes(o.getnframes()),dtype=np.int16)/32768;os.remove('b.wav')
    j=int(s*sr);out[j:j+len(d)]+=d; print(i,'%.2f-%.2f'%(s,s+len(d)/sr))
wr('voice5.wav',out)
s=open('stage3.html').read();i=s.index('const C=window.C');j=s.index('window.TOTAL')
s=s[:i]+"""const C={end:38.1,total:43.6},lane=()=>q('.tile[href="#list-first-daytona"]').closest('.lane'),tile=n=>()=>q('.tile[href="#list-first-'+n+'"]'),TL=[
 [3,'s',hy("Today's",150),1.7],[8.9,'s',hy('Buy or',150),1.8],[15.4,'s',hy('Going up',150),1.8],[19.5,'s',hy('Watches that',150),1.8],
 [24.2,'t',tab('watches')],[26.2,'t',()=>q('#grid a[href="#watch-panda"]')],[27.4,'s',by(250),1.7],
 [30.1,'t',tab('lists')],[31.3,'l',lane,1.2,tile('daytona')],[33.4,'l',lane,1.2,tile('submariner')],[35.6,'l',lane,1.2,tile('gmt')]];
"""+s[j:]
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("(M?fl(u/du):io(u/du))","io(u/du)")
r("if(M){const v=c01(u/.34);cx=a.fx;cy=OY+(610+a.dir*250*fl(v))*SC;op=u<.34?1-Math.max(0,(v-.7)/.3):0}","if(M){const m=Math.min(Math.abs(W.scrollY-a.y0),330);cx=a.fx;cy=OY+(650+a.dir*m)*SC;op=Math.min(1,u/.12)*(1-c01((m-250)/80))*(1-c01((u-du+.15)/.15))}")
r("*fl(u/du);if(M){const v=c01(u/.34),r","*io(u/du);if(M){const v=io(u/du),r"); r("op=u<.34?1-Math.max(0,(v-.7)/.3):0}}","op=Math.min(1,u/.12)*(1-c01((u-du+.25)/.25))}}")
s=s.replace("const lead=M?.2:.8","const lead=M?.35:.8").replace("st.textContent='","st.textContent='[data-pg=\"watches\"] .flt{display:none}")
open('stage5.html','w').write(s)
v=open('r.js').read()

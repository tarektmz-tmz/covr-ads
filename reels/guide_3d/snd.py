import numpy as np, wave, subprocess
SR=44100; SEC=25.2; rng=np.random.default_rng(3); out=np.zeros((int(SR*SEC),2)); M='../ma/sfx/'
def ld(n):
    b=subprocess.run(['ffmpeg','-v','error','-i',M+n+'.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout; a=np.frombuffer(b,'<i2')/32768; k=np.nonzero(abs(a)>.02*abs(a).max())[0][0]; return a[k:]/abs(a).max()
def add(s,t,v,p0=0,p1=0):
    i=int(SR*t); m=min(len(s),len(out)-i); p=np.linspace(p0,p1,m); out[i:i+m,0]+=v*s[:m]*np.sqrt((1-p)/2)*1.2; out[i:i+m,1]+=v*s[:m]*np.sqrt((1+p)/2)*1.2
def band(x,lo,hi): f=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);f*=1/(1+(lo/np.maximum(q,1))**4)/(1+(q/hi)**4);return np.fft.irfft(f,len(x))
nm=lambda x:x/abs(x).max()
def sweep(d=.62): # light sweep: airy whoosh, brighter towards the end
    n=int(SR*d);t=np.linspace(0,1,n);a=band(rng.standard_normal(n),300,1800);b=band(rng.standard_normal(n),2500,9000);return nm((a*(1-t)+.6*b*t)*np.sin(np.pi*t**.8)**2)
def thud(): n=int(SR*.55);t=np.arange(n)/SR;return nm(np.sin(2*np.pi*(52*t+22*.05*(1-np.exp(-t/.05))))*np.exp(-t/.13)+.12*band(rng.standard_normal(n),300,2500)*np.exp(-t/.02))
def rise(d): n=int(SR*d);t=np.linspace(0,1,n);x=band(rng.standard_normal(n),500,3500);return nm(x*t**2*np.minimum(1,(1-t)*25))
def key(): n=int(SR*.06);t=np.arange(n)/SR;return nm(band(rng.standard_normal(n),900,5500)*np.exp(-t/.006)+.5*np.sin(2*np.pi*210*t)*np.exp(-t/.012))
def shine(b=1318,d=.45):
    n=int(SR*1.7);t=np.arange(n)/SR;x=np.zeros(n)
    for i,f in enumerate((1,1.5,2,3)): s=int(SR*.055*i);x[s:]+=np.sin(2*np.pi*b*f*t[:n-s])*np.exp(-t[:n-s]/d)*np.minimum(1,t[:n-s]/.004)/(1+.5*i)
    return nm(x)
def down(): n=int(SR*.9);t=np.arange(n)/SR;return nm(np.sin(2*np.pi*(150*t-45*t*t))*np.exp(-t/.28)*np.minimum(1,t/.01))
click=ld('mouse');soft=ld('soft')
S=[0,2.35,4.4,7.8,10.9,14.1,17.2,20.3]
for s in S[1:]: add(sweep(),s-.06,.55,-.8,.8)
for s,d in zip(S,(.02,.3,.6,.35,.35,.35,.5,.35)): add(thud(),s+d+.12,.62)
add(shine(),.35,.2);add(down(),2.35+.95,.5);add(shine(),5.5,.2)
for i in range(2): add(soft,4.4+1.4+.18*i,.45,-.4,-.4)
for i in range(6): add(soft,7.8+.38+.13*i,.42,(-.5,0,.5)[i%3],(-.5,0,.5)[i%3])
for x,p in((1.05+.24,-.4),(1.4+.24,.4)): add(thud(),10.9+x,.8,p,p);add(click,10.9+x,.5,p,p)
for i in range(7): add(key(),14.1+.65+.09*i,.34,-.6+.2*i,-.6+.2*i)
add(rise(.8),14.1+1.35,.28,-.6,.6);add(shine(1568),14.1+2.2,.26,.4,.4)
add(ld('swipe'),17.2+1.4,.3)
for i in range(5): add(key(),20.3+1.45+.17*(i+1),.5+.1*rng.random())
add(click,20.3+2.55,.6);add(shine(1760,.35),20.3+2.8,.42)
out=np.tanh(out*1.2);out*=.89/abs(out).max();w=wave.open('s.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())

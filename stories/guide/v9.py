import re,subprocess,urllib.request,os,wave,numpy as np
SR=48000
ids=dict(click='cf8c57bb210753f6',pop='4558aa1365870399',cash='28b6e4d75153f21b',scroll='a4855a82116cd4cc',swipe='5ae247cc40f79d97',up='a26de62bfb206d77',ding='fd8d6893299c363d',hit='128d8419bd34e7bb',mouse='c47bc2fb4b355d71',soft='0db1d0e00b79b081')
if len(os.listdir('sfx'))<len(ids):
    t=open('/root/.claude/projects/-home-user-covr-ads/7aa344a6-5d0d-530f-bdec-06bca0fdfd88.jsonl').read()
    for n,i in ids.items():
        u=re.findall(r'https://heygen-product\.s3-accelerate[^"\\ ]*'+i+r'[^"\\ ]*X-Amz-Signature=[0-9a-f]{64}',t)[-1]
        open(f'sfx/{n}.mp3','wb').write(urllib.request.urlopen(u).read())
def load(p,af='anull'):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).astype(float)
N=int(28.6*SR); fx=np.zeros(N); log=[]
def put(d,t,db,name):               # t = moment of the loudest point
    d=d/np.abs(d).max()*10**(db/20); pk=int(np.abs(d).argmax()); s=int(t*SR)-pk; a=max(0,-s); d=d[a:a+N-max(0,s)]
    s=max(0,s); fx[s:s+len(d)]+=d[:N-s]; log.append((round(t,2),name,db))
E={n:load(f'sfx/{n}.mp3') for n in ids}
m=E['mouse']; on=np.where(np.abs(m)>.25*np.abs(m).max())[0]; PK=(int(np.abs(m).argmax())-on[0])/SR; print('press at',on[0]/SR,'loudest',np.abs(m).argmax()/SR)
low=lambda n,f:load(f'sfx/{n}.mp3',f'lowpass=f={f}')
# price counting: clicks that slow down as the number settles at 1.75 s
u=np.linspace(0,1,15); [put(E['click'],.08+1.67*(1-(1-x)**.6) if x<1 else 1.75,-15+4*x,'tick') for x in u]
put(E['cash'],3.42,-4,'cash register: today\'s price')
sc=low('scroll',2600)
for t in (2.6,6.55,11.25,13.35): put(sc,t,-22,'scroll')
put(low('soft',6000),6.98,-6,'BUY soft click'); put(low('soft',3000),7.36,-6,'SKIP soft click')
put(E['up'],12.0,-11,'going up')
def note(f,d=.55): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*np.exp(-t*7)*np.minimum(1,t/.004)
put(note(392),14.02,-13,'losing 1'); put(note(277.2,.8),14.2,-12,'losing 2')
for t in (15.2,16.6,18.8): put(E['mouse'],t+PK,-7,'mouse click')
put(E['ding'],18.2,-10,'+108%')
for t in (19.75,20.95,22.1): put(low('swipe',5000),t,-10,'swipe')
put(E['hit'],23.4,-9,'end screen')
v=load('voice6.wav','loudnorm=I=-15:TP=-1.5'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
w=int(.12*SR); env=np.sqrt(np.convolve(v**2,np.ones(w)/w,'same')); duck=1-.3*np.clip(env/.06,0,1)
mix=v+fx*duck; mix*=min(1,.87/np.abs(mix).max())
o=wave.open('mix9.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());o.close()
f=fx*duck; db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for l in sorted(log):
    s=int(max(0,l[0]-.03)*SR);e=s+int(.1*SR); print(l,'fx %.0f voice %.0f'%(db(f[s:e]),db(v[s:e])))
print('dur',len(mix)/SR,'peak',np.abs(mix).max())

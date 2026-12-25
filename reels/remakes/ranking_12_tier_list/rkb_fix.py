import numpy as np, json, os, wave
from PIL import Image, ImageFilter
from multiprocessing import Pool
from scipy import ndimage as nd
C0,C1=1504,1522
def one(x):
    i,j=x; im=np.array(Image.open(f'rk/av/{i:05d}.png')).astype(np.float32); r,g,b,al=[im[...,k] for k in range(4)]
    H,W=al.shape; X,Y=np.meshgrid(np.arange(W),np.arange(H)); mx=np.maximum(np.maximum(r,g),b)
    side=((X>520)|(X<105))&(Y>270)
    kill=side&((mx<92)|((r-b)<9))
    hair=(X>385)&(X<450)&(Y<150)&(((r-b)<34)&(mx>85)|((r-b)>105))
    k=nd.binary_closing(kill,iterations=3)|hair
    keep=(al>40)&~k
    keep=nd.binary_opening(keep,iterations=3); lab,n=nd.label(keep)
    if n: s=nd.sum(keep,lab,range(1,n+1)); keep=lab==1+int(np.argmax(s))
    keep=nd.binary_dilation(keep,iterations=3)&~nd.binary_opening(k,iterations=2)
    keep=nd.binary_fill_holes(keep)
    m=nd.gaussian_filter(keep.astype(np.float32),1.6); ramp=np.clip((562-X)/95,0,1)*np.clip((X-55)/60,0,1); ramp=np.where(Y>240,ramp,1); im[...,3]=al*ramp*np.clip(m*1.15,0,1)
    Image.fromarray(im.astype(np.uint8),'RGBA').save(f'rkb/av/{j:05d}.png',compress_level=1)
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        L=[20,60,300,500,800,1000,1250,1480,1530,1800,2000,2150]
        for n in L: one((n,90000+n))
        o=Image.new('RGB',(6*320,2*310),(60,80,70))
        for q,n in enumerate(L):
            p=f'rkb/av/{90000+n}.png';im=Image.open(p);im.thumbnail((320,310));o.paste(im,(q%6*320,q//6*310),im);os.remove(p)
        o.save('avs.jpg');sys.exit()
    ids=[i for i in range(2212) if not C0<=i<C1]
    with Pool(4) as p: p.map(one,list(zip(ids,range(len(ids)))),chunksize=40)
    w=wave.open('rk/voice.wav');sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)
    s0,s1=int(C0/30*sr),int(C1/30*sr);n=int(.008*sr);x,y=a[:s0].copy(),a[s1:].copy();x[-n:]*=np.linspace(1,0,n);y[:n]*=np.linspace(0,1,n)
    o=wave.open('rkb/voice.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes(np.concatenate([x,y]).astype(np.int16).tobytes());o.close()
    W=json.load(open('rk/voice.wav.json'));d=(C1-C0)/30;out=[]
    for t,b,e in W:
        if t in('last','year') and 50<b<51: continue
        if b>50.75: b-=d;e-=d
        elif e>50.14 and b<50.75: e=min(e,50.14)
        t={'Bad girl':t,'girl.':'Batgirl','steal':'steel','hombre.':'ombré','hombre':'ombré','hombres':'ombré'}.get(t,t)
        out.append([t,round(b,2),round(e,2)])
    json.dump(out,open('rkb/words.json','w'));print(len(out),out[-1],[x for x in out if 49<x[1]<51])
    o=Image.new('RGB',(6*300,2*300),(60,80,70))
    for q,n in enumerate((20,60,300,500,800,1000,1250,1480,1510,1800,2000,2150)):
        im=Image.open(f'rkb/av/{n:05d}.png');im.thumbnail((300,300));o.paste(im,(q%6*300,q//6*300),im)
    o.save('avs.jpg')

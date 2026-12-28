"""One frame of the Sky-Dweller from the layers. state: bez, hour, minute, second, ring (degrees from the photo), date (text or (a,b,k) rolling), pull (px), turn (0..1)."""
import numpy as np, cv2, os
from digits import digit_mask, engraved
D=os.path.dirname(os.path.abspath(__file__))+'/layers/'
rd=lambda n:cv2.cvtColor(cv2.imread(D+n+'.png',-1),cv2.COLOR_BGRA2RGBA)
C=(959.8,789.2); RC=(959.6,860.0); X0,Y0,X1,Y1=480,310,1440,1270
crop=lambda im:im[Y0:Y1,X0:X1]
BASE=rd('base'); CROWN=rd('crown')[700:910,1425:1535].astype(np.float32); BZ=crop(rd('bezel')); 
def pre(im): f=im.astype(np.float32); f[...,:3]*=f[...,3:]/255; return f
BZ=pre(BZ); HANDS=[pre(crop(rd(n))) for n in('hour','minute','second')]; BOSS=pre(crop(rd('boss'))); CYC=crop(cv2.imread(D+'cyc.png',0))>0
SH=[]; 
for h,o,s,k in zip(HANDS,(5,7,8),(4,4.5,4),(.42,.42,.3)): SH.append(cv2.GaussianBlur(h[...,3],(0,0),s)*k/255)
yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32); RR=np.hypot(xx-RC[0],yy-RC[1]); TR=(np.degrees(np.arctan2(xx-RC[0],RC[1]-yy))%360)
INK=np.load(D+'ring.npz')['ink'].astype(np.float32)/255; INK=np.concatenate([INK,INK[:,:8]],1); band=(RR>150)&(RR<202)&~CYC; by,bx=np.where(band); b0,b1,c0,c1=by.min(),by.max()+1,bx.min(),bx.max()+1
rot=lambda im,a,c:cv2.warpAffine(im,cv2.getRotationMatrix2D((c[0]-X0,c[1]-Y0),-a,1),(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR)
def over(d,s,k=1): a=s[...,3:]/255; d*=1-a; d+=s[...,:3]
_d={}
def dspr(t):
    if t not in _d: s,p=engraved(digit_mask(t)); _d[t]=(np.asarray(s).astype(np.float32),p)
    return _d[t]
WX=(1161,1257); WY=(766,836)
def digits(d,t,dy):
    s,p=dspr(t); x=int(round(1208-s.shape[1]/2))-X0; y=775-p-Y0+int(round(dy)); y0=max(y,WY[0]-Y0); y1=min(y+s.shape[0],WY[1]-Y0)
    if y1<=y0: return
    q=s[y0-y:y1-y]; a=q[...,3:]/255; d[y0:y1,x:x+s.shape[1]]=d[y0:y1,x:x+s.shape[1]]*(1-a)+q[...,:3]*a
def watch(bez=0,hour=0,minute=0,second=0,ring=0,date='28',pull=0,turn=0):
    out=BASE.astype(np.float32); d=out[Y0:Y1,X0:X1,:3].copy()
    k=cv2.remap(INK,(((TR-ring)%360)/360*7200)[b0:b1,c0:c1],RR[b0:b1,c0:c1],cv2.INTER_LINEAR)*band[b0:b1,c0:c1]; k=k[...,None]; d[b0:b1,c0:c1]=d[b0:b1,c0:c1]*(1-k)+np.array([228,231,238],np.float32)*k
    if isinstance(date,str): digits(d,date,0)
    else: digits(d,date[0],-70*date[2]); digits(d,date[1],70*(1-date[2]))
    cy=d[CYC].copy()
    for h,s,a,o in zip(HANDS,SH,(hour,minute,second),(5,7,8)):
        q=rot(np.dstack([h,s*255]),a,C); sh=np.roll(q[...,4],(o,o//2),(0,1))[...,None]/255; d*=1-sh; over(d,q[...,:4])
    d[CYC]=cy; over(d,BOSS); over(d,rot(BZ,bez,C) if bez else BZ); out[Y0:Y1,X0:X1,:3]=d
    # crown
    c=CROWN
    if turn: 
        h=np.arange(210,dtype=np.float32)-105.5; r=79.; ph=np.arcsin(np.clip(h/r,-1,1)); pitch=np.pi/12; src=np.sin(np.clip(ph+(turn%1)*pitch-pitch/2,-1.5,1.5))*r+105.5; src=np.where(np.abs(h)<r-3,src,h+105.5)
        my=np.repeat(src[:,None],110,1).astype(np.float32); mx=np.repeat(np.arange(110,dtype=np.float32)[None],210,0); t=cv2.remap(c,mx,my,1); z=c.copy(); z[:,17:63]=t[:,17:63]; c=z
    p=int(round(pull)); 
    if p>0:   # steel tube between case and crown
        y=np.arange(748,863); u=(y-805.5)/57.5; g=np.clip(150+95*np.cos((u+.35)*2.6)-60*(np.abs(u)>.86),25,250); x0,x1=1430,1446+p; out[748:863,x0:x1,:3]=g[:,None,None]*np.array([1,1,1.02]); out[748:863,x0:x1,:3]*=np.linspace(.35,1,x1-x0)[None,:,None]**.7; out[748:863,x0:x1,3]=255
    a=c[...,3:]/255; r=out[700:910,1425+p:1535+p]; al=np.maximum(r[...,3:],c[...,3:]); r[...,:3]=r[...,:3]*(1-a)+c[...,:3]*a; r[...,3:]=al
    return out
if __name__=='__main__':
    import time; t=time.time()
    a=watch(); b=watch(-60,65,150,100,20,('30','31',.4),26,.5); print((time.time()-t)/2)
    o=[]
    for w in (a,b): k=w[...,3:]/255; o.append((w[...,:3]*k+np.array([30,60,50])*(1-k))[290:1290,450:1580])
    cv2.imwrite(D+'_t.jpg',cv2.cvtColor(np.concatenate(o,1).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))

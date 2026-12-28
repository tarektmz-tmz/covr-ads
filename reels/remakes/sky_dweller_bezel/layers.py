"""Split the store photo (blue.png, 336934 blue Jubilee, 1920x1920) into moving parts -> layers/*.png
base (no hands, no crown, no date digits, ring band empty) | ring (polar, all 24 h rebuilt) | bezel | crown | hour | minute | second | boss | cyclops."""
import numpy as np, cv2, os
from scipy import ndimage as ndi
D=os.path.dirname(os.path.abspath(__file__))+'/'; O=D+'layers/'; os.makedirs(O,exist_ok=True)
im=cv2.cvtColor(cv2.imread(D+'blue.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32); rgb=im[...,:3]; A0=im[...,3]
CX,CY=959.8,789.2; RX,RY=959.6,860.0; R0,R1=147,203
yy,xx=np.mgrid[:1920,:1920].astype(np.float32); R=np.hypot(xx-CX,yy-CY); TH=np.degrees(np.arctan2(xx-CX,CY-yy))%360
RR=np.hypot(xx-RX,yy-RY); TR=np.degrees(np.arctan2(xx-RX,RY-yy))%360
def poly(*ps):
    S=4; m=np.zeros((1920,1920),np.uint8)
    for p in ps: cv2.fillPoly(m,[np.round(np.array(p,np.float32)*16*1).astype(np.int32)],255,cv2.LINE_AA,4)
    return m.astype(np.float32)/255
z=lambda *p:[(760+a/3,560+b/3) for a,b in p]
hour=poly(z((97,284),(548,612),(600,688),(505,678),(54,351)),z((600,688),(690,660),(782,744),(713,849),(590,750)))
hslot=poly(z((243,440),(262,430),(434,546),(412,586),(238,467)))
minu=poly([(973,773),(1262.5,661.7),(1271.4,684.4),(980,803),(960,789)],z((600,688),(550,640),(409,704),(450,807),(600,752)))
mslot=poly(z((803,591),(1001,516),(1012,552),(814,632)))
sec=poly(z((640,427),(673,437),(617,640),(603,740),(572,745),(600,620)),[(950.7,808),(961,808),(908.8,1040),(892.6,1117),(889.4,1116),(902.7,1040)])
bossm=np.clip(21.5-np.hypot(xx-959.8,yy-789.2)+.5,0,1)
grow=lambda m,k:ndi.binary_dilation(m>.02,iterations=k)
wide=grow(hour,5)|grow(minu,5)|(R<34); thin=grow(sec,3); hands=wide|thin
def unwrap(img,cx,cy,nr,NA=7200):
    a=np.radians(np.arange(NA)*360/NA); r=np.arange(nr); A,Q=np.meshgrid(a,r); return cv2.remap(img,(cx+Q*np.sin(A)).astype(np.float32),(cy-Q*np.cos(A)).astype(np.float32),cv2.INTER_CUBIC)
def wrap(p,T,Q):
    q=np.concatenate([p,p[:,:4]],1).astype(np.float32); return cv2.remap(q,(T/360*p.shape[1]).astype(np.float32),Q.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
rng=np.random.default_rng(3)
def model(P,ok):
    k=lambda s:s*P.shape[1]/7200
    out=np.zeros(P.shape,np.float32); left=np.ones(P.shape[:2],np.float32)
    for s in ((2,k(60)),(5,k(170)),(14,k(420))):
        w=ndi.gaussian_filter(ok.astype(np.float32),s,mode=('nearest','wrap'),truncate=2.5); g=np.clip(w/.12,0,1)*left
        out+=np.dstack([ndi.gaussian_filter(P[...,c]*ok,s,mode=('nearest','wrap'),truncate=2.5) for c in range(3)])/(w[...,None]+1e-5)*g[...,None]; left=left-g
    return out+ndi.gaussian_filter(rng.normal(0,1,P.shape[:2]),(4,2))[...,None]*7
wide8=grow(hour,9)|grow(minu,9)|grow(sec,5)|(R<36)
P=unwrap(rgb,CX,CY,360,2400); H=unwrap(wide8.astype(np.float32),CX,CY,360,2400)>.01; band=unwrap(RR,CX,CY,360,2400)
cyc=np.zeros((1920,1920),np.uint8); cv2.fillPoly(cyc,[np.array([(1161,718),(1262,718),(1298,762),(1298,812),(1270,850),(1160,852),(1130,812),(1129,765)])],1); CY_M=cyc>0
bright=ndi.binary_dilation((P.min(2)>135)|(P.max(2)<25),iterations=4)|(unwrap(CY_M.astype(np.float32),CX,CY,360,2400)>.01)
def reg(sel): return model(P,sel&~H&~bright)
mA=wrap(reg(band>R1+4),TH,R); mC=wrap(reg(band<R0-4),TH,R)
base=rgb.copy(); f=ndi.gaussian_filter((wide).astype(np.float32),1.0)[...,None]
outside=(RR>=R1-1)[...,None]; dialm=np.where(outside,mA,mC); base=base*(1-f)+dialm*f
b8=cv2.cvtColor(base.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR); b8=cv2.inpaint(b8,(thin&~wide).astype(np.uint8)*255,4,cv2.INPAINT_TELEA); base=cv2.cvtColor(b8,cv2.COLOR_BGR2RGB).astype(np.float32)
base[CY_M&~grow(minu,1)]=rgb[CY_M&~grow(minu,1)]
# ---- 24 h ring in its own polar space (15 deg = 300 px)
NA=7200; Q=unwrap(rgb,RX,RY,215); HQ=unwrap(hands.astype(np.float32),RX,RY,215)>.01; CQ=unwrap(CY_M.astype(np.float32),RX,RY,215)>.01
br=ndi.binary_dilation(Q.min(2)>85,iterations=3); rows=np.zeros(Q.shape[:2],bool); rows[R0-3:R1+3]=True
bg=model(Q,rows&~HQ&~CQ&~br); ink=np.clip((Q.min(2)-55)/(205-55),0,1); ink[:R0+9]=0; ink[R1-9:]=0
NEW=ink.copy()
def z0(a,b): NEW[:,a:b]=0
def put(c,w,dst):
    d=np.arange(dst-w,dst+w)%NA; NEW[:,d]=np.maximum(NEW[:,d],ink[:,np.arange(c-w,c+w)%NA])
z0(750,1900); z0(2400+1505,2400+1662); z0(4800+1520,4800+1978)
put(3222,46,823); put(3222,46,1423); put(402,117,1123); put(640,115,1721); put(3390,60,3994); put(402,117,4800+1628); put(3572,114,4800+1862)
rb=wrap(bg,TR,RR); m=(np.clip(RR-(R0-2),0,1)*np.clip(R1+2-RR,0,1))[...,None]; m[CY_M]=0
base=base*(1-m)+rb*m
# ---- letters the seconds hand crossed: clean strip, then copies of the same letters / a drawn D
txt=grow(sec,4)&(RR<R0-6)&(yy>868); tf=ndi.gaussian_filter(txt.astype(np.float32),.8)[...,None]; base=base*(1-tf)+mC*tf
b8=cv2.cvtColor(base.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR); hole=((R<66)&wide).astype(np.uint8)*255; b8=cv2.inpaint(b8,hole,5,cv2.INPAINT_TELEA)
b8=np.where((hole>0)[...,None],cv2.GaussianBlur(b8,(0,0),4),b8); base=cv2.cvtColor(b8,cv2.COLOR_BGR2RGB).astype(np.float32)
K=8; X0,Y0=850,865; T=np.zeros((95*K,220*K),np.uint8)
def ln(*p,w=16): cv2.polylines(T,[np.array(p,np.int32)],False,255,w,cv2.LINE_AA)
src=cv2.resize(rgb[Y0:Y0+95,X0:X0+220].min(2),None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); sa=(np.clip((src-95)/(215-95),0,1)*255).astype(np.uint8)
def cp(x0,x1,y0,y1,dx,dy=0): T[y0+dy:y1+dy,dx:dx+x1-x0]=np.maximum(T[y0+dy:y1+dy,dx:dx+x1-x0],sa[y0:y1,x0:x1])
ln((650,84),(650,217),w=19); ln((650,84),(690,84),(722,96),(742,124),(747,150),(742,176),(722,205),(690,217),(650,217),w=18); ln((803,80),(832,217),w=18)
cp(948,1052,268,398,612); cp(1472,1550,436,542,584); ln((673,450),(673,530),w=14); ln((690,450),(720,530),(748,450),w=14)
cp(926,1004,584,692,518); ln((607,598),(607,680),w=14); cp(486,586,436,542,618,150)
Ta=cv2.resize(T,(220,95),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255*tf[Y0:Y0+95,X0:X0+220].clip(0,1); g=base[Y0:Y0+95,X0:X0+220]; base[Y0:Y0+95,X0:X0+220]=g*(1-Ta)+np.array([236,236,238])*Ta
np.savez_compressed(O+'ring.npz',ink=(NEW*255).astype(np.uint8))
# ---- date window: digits off, paper kept (same method as the Saros reel)
X=(1161,765,1259,833); sub=base[X[1]:X[3],X[0]:X[2]].copy(); dk=np.zeros(A0.shape,bool); dk[768:836,1155:1262]=(rgb.mean(2)<150)[768:836,1155:1262]
lab,n=ndi.label(dk); keep=np.zeros_like(dk)
for i,sl in enumerate(ndi.find_objects(lab)):
    if sl[1].start>=1157 and sl[1].stop<=1258 and sl[0].start>=770 and sl[0].stop<=834 and (lab[sl]==i+1).sum()>60: keep|=lab==i+1
far=~ndi.binary_dilation(keep,iterations=8)[X[1]:X[3],X[0]:X[2]]; sy,sx=np.mgrid[X[1]:X[3],X[0]:X[2]].astype(np.float64); ok=far&(sub.mean(2)>200)
B=lambda a,b:np.c_[np.ones(a.size),a.ravel(),b.ravel(),a.ravel()**2,b.ravel()**2]
pl=np.dstack([(B(sx,sy)@np.linalg.lstsq(B(sx[ok],sy[ok]),sub[...,c][ok],rcond=None)[0]).reshape(sub.shape[:2]) for c in range(3)])
mk=ndi.gaussian_filter(ndi.binary_dilation(keep,iterations=7).astype(np.float32),2)[X[1]:X[3],X[0]:X[2]][...,None]; base[X[1]:X[3],X[0]:X[2]]=sub*(1-mk)+pl*mk
# ---- crown out of the body (gap stays transparent), bezel ring, hands
cr=(xx>=1437)&(yy>715)&(yy<892); crown=im.copy(); crown[...,3]=A0*cr
al=A0.copy(); al[cr]=0
mb=rgb.copy(); hid=CY_M&(minu>0); mb[hid]=(6,6,8)
save=lambda n,c,a:cv2.imwrite(O+n+'.png',cv2.cvtColor(np.dstack([c.clip(0,255),a.clip(0,255)]).astype(np.uint8),cv2.COLOR_RGBA2BGRA))
save('base',base,al); save('crown',rgb,crown[...,3]); save('hour',rgb,hour*(1-hslot)*255); save('minute',mb,minu*(1-mslot)*255); save('second',rgb,sec*255); save('boss',rgb,bossm*255)
bz=np.clip(R-366,0,1)*np.clip(467-R,0,1); save('bezel',rgb,bz*A0); cv2.imwrite(O+'cyc.png',CY_M.astype(np.uint8)*255)

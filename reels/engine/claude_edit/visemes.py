import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from collections import deque
B=sys.argv[1]  # build dir
sheet=Image.open(B+'/vis/sheet.png').convert('RGB')
base=Image.open(B+'/face/face_c.png').convert('RGBA'); ba=np.array(base)
names=['rest','small','AH','EE','OH','OO']
def cutout(im):
    a=np.array(im).astype(int); h,w,_=a.shape
    white=(a.min(axis=2)>235)
    bg=np.zeros((h,w),bool); q=deque()
    for x in range(w):
        for y in (0,h-1): q.append((y,x))
    for y in range(h):
        for x in (0,w-1): q.append((y,x))
    while q:
        y,x=q.popleft()
        if y<0 or x<0 or y>=h or x>=w or bg[y,x] or not white[y,x]: continue
        bg[y,x]=True; q.extend([(y+1,x),(y-1,x),(y,x+1),(y,x-1)])
    al=np.where(bg,0,255).astype(np.uint8)
    return np.dstack([a.astype(np.uint8),al])
def bbox(al):
    ys,xs=np.where(al>0); return xs.min(),ys.min(),xs.max(),ys.max()
bx0,by0,bx1,by1=bbox(ba[:,:,3])
print('base bbox',bx0,by0,bx1,by1)
gb=np.array(base.convert('L')).astype(float)
out={}
for i,n in enumerate(names):
    cx,cy=(i%3)*512,(i//3)*512
    c=cutout(sheet.crop((cx,cy,cx+512,cy+512)))
    x0,y0,x1,y1=bbox(c[:,:,3]); c=c[y0:y1+1,x0:x1+1]
    best=None
    # search scale+offset on eye/nose band (rows 35%-60% of base bbox)
    for s in np.linspace(0.96,1.14,19):
        W=int(round((bx1-bx0+1)*s)); H=int(round((by1-by0+1)*s))
        im=Image.fromarray(c).resize((W,H),Image.LANCZOS)
        g=np.array(im.convert('L')).astype(float)
        for dx in range(-16,17,2):
            for dy in range(-16,17,2):
                ox=bx0+dx-(W-(bx1-bx0+1))//2; oy=by0+dy-(H-(by1-by0+1))//2
                r0,r1=int(by0+0.33*(by1-by0)),int(by0+0.62*(by1-by0))
                cc0,cc1=bx0+60,bx1-60
                sub=g[r0-oy:r1-oy, cc0-ox:cc1-ox]
                if sub.shape!=(r1-r0,cc1-cc0): continue
                e=np.mean(np.abs(sub-gb[r0:r1,cc0:cc1]))
                if best is None or e<best[0]: best=(e,s,dx,dy,W,H,ox,oy)
    e,s,dx,dy,W,H,ox,oy=best
    # refine 1px
    im=Image.fromarray(c).resize((W,H),Image.LANCZOS)
    g=np.array(im.convert('L')).astype(float)
    for ddx in range(-2,3):
        for ddy in range(-2,3):
            o2x,o2y=ox+ddx,oy+ddy
            r0,r1=int(by0+0.33*(by1-by0)),int(by0+0.62*(by1-by0)); cc0,cc1=bx0+60,bx1-60
            sub=g[r0-o2y:r1-o2y, cc0-o2x:cc1-o2x]
            if sub.shape!=(r1-r0,cc1-cc0): continue
            e2=np.mean(np.abs(sub-gb[r0:r1,cc0:cc1]))
            if e2<e: e,ox,oy=e2,o2x,o2y
    print(n,'err %.1f scale %.3f off %d %d'%(e,s,ox,oy))
    layer=Image.new('RGBA',base.size,(0,0,0,0)); layer.paste(im,(ox,oy))
    out[n]=layer
# mouth region mask: find from difference between AH and rest
la=np.array(out['AH'].convert('L')).astype(float); lr=np.array(out['rest'].convert('L')).astype(float)
d=np.abs(la-lr); d[: int(by0+0.6*(by1-by0))]=0
ys,xs=np.where(d>40); mx,my=int(np.median(xs)),int(np.median(ys))
print('mouth centre',mx,my, 'extent',xs.min(),xs.max(),ys.min(),ys.max())
RX={'rest':108,'small':108,'AH':112,'EE':112,'OH':72,'OO':80}; RY={'rest':50,'small':52,'AH':72,'EE':58,'OH':62,'OO':50}
my=678
for n,l in out.items():
    m=Image.new('L',base.size,0); dr=ImageDraw.Draw(m)
    dr.ellipse((mx-RX[n],my-RY[n],mx+RX[n],my+RY[n]),fill=255); m=m.filter(ImageFilter.GaussianBlur(7))
    o=base.copy(); o.paste(l.convert('RGBA'),(0,0),Image.fromarray((np.array(m)*(np.array(l)[:,:,3]/255)).astype(np.uint8)))
    o.save(B+'/face/v_%s.png'%n)
# blink: not provided -> none
# contact sheet
sh=Image.new('RGB',(6*300,475),(120,120,120))
for i,n in enumerate(names):
    t=Image.new('RGBA',base.size,(120,120,120,255)); t.alpha_composite(Image.open(B+'/face/v_%s.png'%n)); sh.paste(t.convert('RGB').resize((300,475)),(i*300,0))
sh.save(B+'/vis/visemes.jpg')
# mouth zoom
z=Image.new('RGB',(6*300,200))
for i,n in enumerate(names):
    t=Image.new('RGBA',base.size,(120,120,120,255)); t.alpha_composite(Image.open(B+'/face/v_%s.png'%n)); z.paste(t.convert('RGB').crop((mx-150,my-100,mx+150,my+100)),(i*300,0))
z.save(B+'/vis/mouths.jpg')

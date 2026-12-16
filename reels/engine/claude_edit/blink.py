import sys, numpy as np
from PIL import Image, ImageSequence, ImageFilter, ImageDraw
from collections import deque
B=sys.argv[1]; G=sys.argv[2]
base=Image.open(B+'/face/v_rest.png').convert('RGBA'); gb=np.array(base.convert('L')).astype(float)
fr=[f.convert('RGB') for f in ImageSequence.Iterator(Image.open(G))]
def cut(im):
    a=np.array(im).astype(int); h,w,_=a.shape; white=a.min(axis=2)>228
    bg=np.zeros((h,w),bool); q=deque([(y,x) for x in range(w) for y in (0,h-1)]+[(y,x) for y in range(h) for x in (0,w-1)])
    while q:
        y,x=q.popleft()
        if y<0 or x<0 or y>=h or x>=w or bg[y,x] or not white[y,x]: continue
        bg[y,x]=True; q.extend([(y+1,x),(y-1,x),(y,x+1),(y,x-1)])
    ys,xs=np.where(~bg); c=np.dstack([a.astype(np.uint8),np.where(bg,0,255).astype(np.uint8)])
    return c[ys.min():ys.max()+1, xs.min():xs.max()+1]
def align(c):
    best=None
    for s in np.linspace(0.94,1.10,17):
        W,H=int(600*s),int(950*s)
        im=Image.fromarray(c).resize((W,H),Image.LANCZOS); g=np.array(im.convert('L')).astype(float)
        for ox in range(-40,21,3):
            for oy in range(-40,21,3):
                r0,r1,c0,c1=300,560,120,480
                sub=g[r0-oy:r1-oy,c0-ox:c1-ox]
                if sub.shape!=(r1-r0,c1-c0): continue
                e=np.mean(np.abs(sub-gb[r0:r1,c0:c1]))
                if best is None or e<best[0]: best=(e,im,ox,oy,s)
    return best
import itertools
co=cut(fr[0]); op=align(co)
# closed frame: same GIF, so reuse the open frame's transform; pick the closed frame whose head lines up best with frame 0
def raw(i):
    return np.array(fr[i].convert('L')).astype(float)
k=min(range(27,30),key=lambda i: np.mean(np.abs(raw(i)[20:80]-raw(0)[20:80])))
print('closed frame',k)
cc=cut(fr[k]); im=Image.fromarray(cc).resize(op[1].size,Image.LANCZOS)
cl=(0,im,op[2],op[3],op[4])
print('open err %.1f s %.3f'%(op[0],op[4]),'closed err %.1f s %.3f off %d %d'%(cl[0],cl[4],cl[2],cl[3]))
# eye region from diff
L=lambda b: (lambda l:(l.paste(b[1],(b[2],b[3])),l)[1])(Image.new('RGBA',base.size,(0,0,0,0)))
lo,lc=L(op),L(cl)
d=np.abs(np.array(lo.convert('L')).astype(float)-np.array(lc.convert('L')).astype(float)); d[:340]=0; d[520:]=0
ys,xs=np.where(d>50); print('eye diff box',xs.min(),xs.max(),ys.min(),ys.max())
EX=(190,410); EY=444
lc=lc.filter(ImageFilter.UnsharpMask(2,120,2))
out={}
for n,src in [('blink',lc)]:
    m=Image.new('L',base.size,0); dr=ImageDraw.Draw(m)
    yc=EY
    for xc in EX:
        dr.ellipse((xc-72,yc-34,xc+72,yc+34),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(6))
    for v in ['rest','small','AH','EE','OH','OO']:
        b=Image.open(B+'/face/v_%s.png'%v).convert('RGBA')
        b.paste(src,(0,0),Image.fromarray((np.array(m)*(np.array(src)[:,:,3]/255)).astype(np.uint8)))
        b.save(B+'/face/b_%s.png'%v)
# preview at reel display size (300 wide) and zoom
pv=Image.new('RGB',(600,475),(120,120,120))
for i,f in enumerate(['v_rest','b_rest']):
    t=Image.new('RGBA',base.size,(120,120,120,255)); t.alpha_composite(Image.open(B+'/face/%s.png'%f)); pv.paste(t.convert('RGB').resize((300,475),Image.LANCZOS),(i*300,0))
pv.save(B+'/vis/blink.jpg')

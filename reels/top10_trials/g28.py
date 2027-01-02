"""Price reels, version 28 (Tarek 2 Jan 2027, his own 7 scripts word by word). Rule: while he talks about the guide, ONLY his guide screen recording is on screen, the section he names.
Prices in the price section are blurred on every frame (rows found by colour); only the Daytona 126500LN and the Batman are shown open. kind='g28' of win.py.
The recordings stay outside the repo (public): GREC=<folder with v1.mp4 v2.mp4 v3.mp4>. C['cl'][name]=(clip,[title parts]); CLIPS: (video, start s, length s, top y, blur)."""
import os,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import g27
REC=os.environ.get('GREC','/tmp/claude-0/s/487248226637/scratchpad/rec')+'/'; SH=705; PW,PH=880,1055; PY=1000
CLIPS=dict(models=(1,90.7,3.1,274,0),models2=(3,9.6,2.6,274,1),dj=(3,40.1,3.0,222,1),dj2=(3,38.2,2.2,274,1),yg=(2,5.9,1.25,222,1),gold=(2,12.4,1.6,274,1),sky=(3,25.0,2.0,222,1),
 buy=(1,47.7,2.2,222,0),up=(1,7.0,1.9,222,0),lose=(1,10.3,1.9,222,0),avoid=(1,62.6,2.6,222,0),avoid2=(1,69.0,3.0,222,0),
 lists=(1,15.0,2.7,222,0),ldd=(1,21.9,1.1,222,0),ldj=(1,79.4,1.9,440,0),more=(1,85.2,3.0,222,0),home=(1,0.3,2.0,274,0),skip=(1,4.6,1.9,222,0),live=(1,39.2,3.0,222,0),
 panda=(2,4.3,.2,250,0),bat=(3,8.45,.2,290,0))
def near(a,c,d): return (np.abs(a.astype('i2')-np.array(c)).max(2)<=d).astype('u1')
def blur(im):
    """hide the numbers: 2027 row (yellow) and market row (mint) by colour, 2026 row = the box right above the yellow one"""
    import cv2
    a=np.array(im); g=cv2.GaussianBlur(a,(0,0),11); k=np.ones((9,9),'u1'); R=[]
    for c,d,up in (((237,225,186),9,1),((217,238,226),8,0)):
        m=cv2.morphologyEx(near(a,c,d),cv2.MORPH_CLOSE,k); n,_,S,_=cv2.connectedComponentsWithStats(m)
        for x,y,w,h,s in S[1:]:
            if w>200 and h>14: R.append((x,y,w,h)); up and R.append((x,y-71,w,66))
    for x,y,w,h in R:
        y0=max(0,y+(21 if h>40 else 0)); y1=max(0,y+h); a[y0:y1,x+3:x+w-3]=g[y0:y1,x+3:x+w-3]
    return Image.fromarray(a),R
def prep(name):
    v,s,l,y,b=CLIPS[name]; d=REC+f'c_{name}/'
    if os.path.exists(d+'ok'): return d
    os.makedirs(d,exist_ok=True); subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s),'-i',REC+f'v{v}.mp4','-t',str(l+.1),'-vf','fps=30','-q:v','1','-qmin','1',d+'f%03d.png'],check=True)
    for f in sorted(os.listdir(d)):
        if f.endswith('.png'):
            im=Image.open(d+f).convert('RGB'); im=blur(im)[0] if b else im
            im.crop((0,y,588,y+SH)).resize((PW,PH),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,70,2)).save(d+f[:-4]+'.jpg',quality=94); os.remove(d+f)
    open(d+'ok','w').close(); return d
def get(w):
    R=g27.get(w); C,M,W,G,MID,cl,e,paste=w.C,w.MINT,w.WHITE,w.GREY,w.MID,w.cl,w.e,w.paste; Q,at,SC,ends=R.Q,R.at,R.SC,R.ends; i0,sfx0=R.init,R.sfx; GOLD=(232,192,104); T={}
    fr={}
    def init():
        i0(); m=Image.new('L',(PW*2,PH*2)); ImageDraw.Draw(m).rounded_rectangle((0,0,PW*2-1,PH*2-1),72,fill=255); Q['pm']=m.resize((PW,PH),Image.LANCZOS)
        g=Image.new('RGBA',((PW+12)*2,(PH+12)*2)); ImageDraw.Draw(g).rounded_rectangle((0,0,g.width-1,g.height-1),84,fill=GOLD+(255,)); g=g.resize((PW+12,PH+12),Image.LANCZOS); o=Image.new('RGBA',(PW+120,PH+120)); s=Image.new('RGBA',o.size); s.paste((0,0,0,190),(54,66),g.getchannel('A')); o.alpha_composite(s.filter(ImageFilter.GaussianBlur(20))); o.alpha_composite(g,(54,54)); Q['pf']=o
        for k,(c,t) in C['cl'].items(): T[k]=[w.fitl(p,108,900) for p in t]; prep(c)
        Q['bt28']=[w.fitl([('THE LINK IS',W)],108,900),w.fitl([('IN OUR BIO',M)],108,900)]
    def panel(c,s):
        d=REC+f'c_{c}/'; n=len([x for x in os.listdir(d) if x.endswith('.jpg')]) if c not in fr else fr[c]; fr[c]=n
        return Image.open(d+f'f{max(1,min(n,int(s*30)+1)):03d}.jpg').convert('RGBA')
    def show(cv,im,u,o): im.putalpha(Q['pm']); q=Q['pf'].copy(); q.alpha_composite(im,(60,60)); paste(cv,q,MID+(1-e(u/.22))*260,PY,o*e(u/.14))
    def head(cv,x,u,o): [paste(cv,v,MID,(285,402)[i],o*e((u-.04*i)/.15),1.06-.06*e(u/.22)) for i,v in enumerate(x)]
    def clip(k):
        c=C['cl'][k][0]; L=CLIPS[c][2]
        def f(cv,u,o,t0):
            i=[x[0] for x in SC].index(t0); D=min(ends[i],w.TOTAL)-t0; sp=max(.45,min(1.35,L/D)); show(cv,panel(c,u*sp),u,o); head(cv,T[k],u,o)
        return f
    def proof(cv,u,o,t0):
        """his real price screen: push in on the watch, a gold frame on the 2026 price, then on the 2027 price"""
        c,box,r26,r27,p26,p27=C['proof'][:6]; c3=at(C['proof'][6])-.1 if len(C['proof'])>6 else 1e9; im=panel(c,0); t=t0+u; y0=CLIPS[c][3]; S=PW/588; z=e((u-.25)/.6); a,b=at(p26)-.12,at(p27)-.12
        f=lambda r:[r[0]*S,(r[1]-y0)*S,r[2]*S,(r[3]-y0)*S]; d=ImageDraw.Draw(im); bx=f(box); cw=PW+(bx[2]-bx[0]-PW)*z; ch=cw*PH/PW; cx,cy=(bx[0]+bx[2])/2,(bx[1]+bx[3])/2; x=max(0,min(PW-cw,PW/2+(cx-PW/2)*z-cw/2)); y=max(0,min(PH-ch,PH/2+(cy-PH/2)*z-ch/2))
        big=im.resize((PW,PH),Image.BICUBIC,box=(x,y,x+cw,y+ch)); k=PW/cw; L=Image.new('RGBA',big.size); d=ImageDraw.Draw(L)
        for r,ta,col in ((r26,a,GOLD),(r27,b,(24,140,86))):
            q=e((t-ta)/.2)
            if t>ta: s=f(r); p=14*(1-q)+4; d.rounded_rectangle(((s[0]-x)*k-p,(s[1]-y)*k-p,(s[2]-x)*k+p,(s[3]-y)*k+p),26,outline=col+(int(255*q),),width=10)
        big.alpha_composite(L); show(cv,big,u,o); ti=C['ptt']; j=3 if t>=c3 else 2 if t>=b else 1 if t>=a else 0; ts=(0,a,b,c3)[j]
        for n,(v,yy) in enumerate(zip(Q.setdefault('pt%d'%j,[w.fitl(p,(104,122)[m],900) for m,p in enumerate(ti[j])]),(285,410))): paste(cv,v,MID,yy,o*e((u if j==0 else t-ts)/.14),1.07-.07*e((t-ts)/.2) if j else 1)
    def bioend(cv,u,o,t0): head(cv,Q['bt28'],u,o); paste(cv,w.biolink.phone(1.72+u,5.2),MID,1010,e(u/.12)*o)
    R.FN.update({k:clip(k) for k in C['cl']}); R.FN.update(proof=proof,bioend=bioend)
    def sfx(n,SR):
        v=sfx0(n,SR); r=np.random.default_rng(8)
        for (t0,f),t1 in zip(SC,ends):
            if t0>1e8 or t0<.3: continue
            if f in C['cl'] or f in ('proof','bioend'): x=np.arange(int(.24*SR))/SR; z=np.convolve(r.standard_normal(len(x)),np.ones(18)/18,'same')*np.sin(np.pi*x/.24)**2*.26; i=int(max(0,t0-.04)*SR); v[i:i+len(z)]+=z[:len(v)-i]
            if f=='proof':
                for q,h in ((C['proof'][4],780),(C['proof'][5],1040)): x=np.arange(int(.1*SR))/SR; i=int((at(q)-.1)*SR); v[i:i+len(x)]+=(np.sin(2*np.pi*h*x)*np.exp(-x/.04)*.2)[:max(0,len(v)-i)]
        return v
    R.init,R.sfx=init,sfx; return R

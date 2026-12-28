"""Remake: Sky-Dweller bezel (Knowledge, no face, 1 credit for one line). His own voice from the first reel, 1.04x. New idea: the bezel as a gear shift 0-1-2-3.
voice.wav: ffmpeg -i reels/publish/sky_dweller_reel_9x16.mp4 -vn -af atempo=1.04 -ac 1 -ar 48000 voice.wav
python3 layers.py ; python3 voice.py ; python3 build.py OUT.mp4 [stills t1,t2]"""
import sys, os, json, math, subprocess
import numpy as np, cv2
from multiprocessing import Pool
cv2.setNumThreads(1)   # before any fork: setting it inside a worker deadlocks
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,HERE); from watch import watch
AS=HERE+'../assets/'; BGD=HERE+'../../backgrounds/rolex/'; W,H,FPS=1080,1920,30
WHITE=(255,255,255); MINT=(120,230,190); GOLD=(226,196,140); DARK=(10,20,17); YEL=(255,214,0)
SERIF='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'; words=json.load(open(HERE+'words.json')); LAST=words[-1][2]; CARD=31.0; TM=json.load(open(HERE+'timing.json')); LINE=TM['line']; GUIDE=TM['pitch']; TOTAL=TM['end']+2.4
def osw(s,w='SemiBold'): f=ImageFont.truetype(AS+'oswald.ttf',s); f.set_variation_by_name(w); return f
ser=lambda s:ImageFont.truetype(SERIF,s)
def text(parts,f,maxw=880,shadow=True):
    if isinstance(parts,str): parts=[(parts,WHITE)]
    s=''.join(p for p,_ in parts)
    while f.getlength(s)>maxw: n=f.size-2; f=osw(n) if 'oswald' in f.path else ser(n)
    a,d=f.getmetrics(); p=20; im=Image.new('RGBA',(int(f.getlength(s))+2*p,a+d+2*p)); 
    def put(dr,o,c0=None):
        x=p+o
        for t,c in parts: dr.text((x,p+o),t,font=f,fill=c0 or c); x+=f.getlength(t)
    if shadow: q=Image.new('RGBA',im.size); put(ImageDraw.Draw(q),3,(0,0,0,235)); im=q.filter(ImageFilter.GaussianBlur(6))
    put(ImageDraw.Draw(im),0); return im
def pill(t,fg=WHITE,bg=DARK,line=MINT,size=44,a=232):
    i=text([(t,fg)],osw(size),820,False); im=Image.new('RGBA',(i.width+30,i.height-6)); ImageDraw.Draw(im).rounded_rectangle((1,1,im.width-2,im.height-2),im.height//2,fill=bg+(a,),outline=line,width=3); im.alpha_composite(i,(15,0),(0,3,i.width,i.height-3)); return im
E=[]
def el(im,x,y,t0,t1,an='rise'): E.append((np.asarray(im).astype(np.float32),x,y,t0,t1,an))
# ---- headline block, y 240-430
def head(a,b,t0,t1): el(text(a,osw(40)),W/2,262,t0,t1); el(text(b,ser(84)),W/2,345,t0+.08,t1)
head([('ROLEX SKY-DWELLER',MINT)],"A gear shift on a watch",0,2.85)
head([('ONE CROWN',MINT)],'Date + 2 time zones',2.9,6.3); head([('THE CROWN',MINT)],'1 step. No buttons.',6.34,9.2); head([('SO HOW DOES IT KNOW?',MINT)],'The bezel does it',9.24,11.55)
head([('1 CLICK',MINT)],'Date',11.6,17.3); head([('2 CLICKS',MINT)],'Local hour',17.34,20.5); head([('3 CLICKS',MINT)],'Home time',20.54,24.85); head([('BACK TO ZERO',MINT)],'Winding',24.92,27.5); head([('IT DOESN\'T TIME ANYTHING',MINT)],'It tells the crown what to set',27.54,CARD)
P=lambda t,x,y,a,b:el(pill(t),x,y,a,b,'pop')
P('DATE',800,560,3.72,6.2); P('LOCAL TIME',262,560,4.2,6.2); P('HOME TIME · 24 H',540,1150,4.6,6.2); P('NO BUTTONS',540,1150,8.24,9.2); P('ANNUAL CALENDAR',540,1090,14.0,15.8); P('ADJUST ONCE A YEAR · 1 MARCH',540,1165,15.7,17.3)
P('HOUR HAND JUMPS',540,1150,18.56,20.5); P('SECONDS STOP',540,1150,21.6,22.7); P('HOME TIME · TO THE SECOND',540,1150,22.8,24.85); P('CROWN WINDS THE WATCH',540,1150,26.0,27.5)
# ---- availability + guide cards
el(text([('2-YEAR ',MINT),('WAITING LIST',WHITE)],osw(74)),W/2,300,CARD,LINE); el(text([('AVAILABLE NOW IN DUBAI',YEL)],osw(66)),W/2,395,33.0,LINE); el(text([('ONE OF THE MOST ',WHITE),('DEMANDED',MINT)],osw(74)),W/2,300,LINE+.1,GUIDE); el(text([('YOU CAN MAKE MONEY WITH IT',YEL)],osw(66)),W/2,395,LINE+2.6,GUIDE); el(text('Rolex Sky-Dweller 336934',ser(64)),W/2,1275,CARD+.2,GUIDE); el(text('Blue dial  ·  Jubilee bracelet  ·  Brand new',osw(40)),W/2,1352,CARD+.35,GUIDE)
def price():
    f=osw(72); em=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109); its=[]
    for fl,t in (('🇦🇪','AED 97,000'),('🇺🇸','$26,412')):
        g=Image.new('RGBA',(160,140)); ImageDraw.Draw(g).text((0,0),fl,font=em,embedded_color=True); g=g.crop(g.getbbox()); its+=[g.resize((round(g.width*50/g.height),50)),text([(t,WHITE)],f,500,False)]
    w=sum(i.width for i in its)+20; im=Image.new('RGBA',(w+60,124)); ImageDraw.Draw(im).rounded_rectangle((1,1,im.width-2,122),61,fill=DARK+(235,),outline=MINT,width=3); x=34
    for k,i in enumerate(its): im.alpha_composite(i,(x,(124-i.height)//2-(0 if k%2==0 else 2))); x+=i.width+(0 if k%2==0 else 12)
    return im
el(price(),W/2,1462,33.0,GUIDE,'pop'); el(text('DM OR WHATSAPP  ·  LINK IN BIO',osw(44)),W/2,1590,33.3,GUIDE)
# ---- the usual guide pitch: same moving guide screens as ../../lost_value_reel
_lv=None
def pitch(t):
    global _lv
    if _lv is None:
        import importlib.util; p=HERE+'../../lost_value_reel/'; sys.path.insert(0,p); sp=importlib.util.spec_from_file_location('lv',p+'build.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); m.init()
        c=m.box(900,210,m.GREEN+(255,),34); m.put(c,m.fit('KNOW BEFORE YOU PAY',800,104,m.WHITE),c.height/2); m.A['q']=c; _lv=m
    return np.asarray(_lv.frame(min(TM['src']+t-GUIDE,_lv.S[2]['s']-.3)))
# ---- helpers
cl=lambda x:min(1.,max(0.,x)); ease=lambda x:1-(1-cl(x))**3; io=lambda x:(lambda q:q*q*(3-2*q))(cl(x))
def step(t,*ks):  # ((time,value,duration)...)
    v=ks[0][1]
    for a,b,d in ks[1:]: v=v+(b-v)*io((t-a)/d)
    return v
def gear(t):  # position on the 0-3 gate; crisp click with a small overshoot
    v=step(t,(0,0,1),(.45,1,.16),(.85,2,.16),(1.25,3,.16),(2.05,0,.5),(11.05,.0,.1),(11.6,1,.2),(17.4,2,.2),(20.6,3,.2),(25.1,2,.14),(25.28,1,.14),(25.46,0,.16)); return v
def state(t):
    g=gear(t); s=dict(bez=-30*g)
    run=min(t,21.75); s['second']=6*round(run*8)/8          # 8 beats a second, stops at "stops"
    if t>25: s['second']+=6*round((t-25)*8)/8
    s['hour']=30*sum(io((t-a)/.18) for a in (18.6,19.1,19.6)); m=io((t-22.9)/1.5); s['minute']=180*m; s['hour']+=15*m; s['ring']=-7.5*m
    d=[(12.75,'28','29'),(13.0,'29','30'),(13.25,'30','31')]; s['date']='28'
    for a,x,y in d:
        if t>=a: k=io((t-a)/.18); s['date']=y if k>=1 else (x,y,k)
    s['pull']=30*step(t,(0,0,1),(7.0,1,.25),(9.6,0,.4),(12.0,1,.2),(25.0,0,.25)); tr=0
    for a,b in ((12.6,13.5),(18.5,19.9),(22.9,24.5),(25.9,27.4)): tr+=max(0,min(t,b)-a)*3.2
    s['turn']=tr%1 or 1e-6 if tr else 0; return s
CAM=[(0,(960,790,.80)),(6.3,(1330,805,1.75)),(9.24,(960,790,.80)),(12.3,(1180,800,1.45)),(17.3,(960,790,.86)),(21.3,(960,790,.88)),(24.9,(1250,800,1.35)),(27.5,(960,790,.80)),(CARD,(960,960,.40))]
def cam(t):
    v=np.array(CAM[0][1],float)
    for a,b in CAM[1:]: v=v+(np.array(b)-v)*io((t-a)/.55)
    return v
def bgim(n,br,bl=5):
    im=Image.open(BGD+n).convert('RGB'); s=max(W/im.width,H/im.height)*1.12; im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(bl)); return np.asarray(ImageEnhance.Brightness(im).enhance(br))
BG=[bgim('rolex_02_round_table.jpg',.42),bgim('rolex_02_round_table.jpg',.22,12)]
yy=np.arange(H)[:,None,None].astype(np.float32); VEIL=1-.72*np.clip((yy-1120)/160,0,1)-.7*np.clip((470-yy)/110,0,1)
logo=Image.open(AS+'awc_white.png').convert('RGBA'); logo=logo.crop(logo.getbbox()); logo=np.asarray(logo.resize((130,round(logo.height*130/logo.width)),Image.LANCZOS)).astype(np.float32)
def blend(fr,im,x,y,a=1):
    h,w=im.shape[:2]; x0,y0=int(round(x-w/2)),int(round(y-h/2)); a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if a1<=a0 or b1<=b0 or a<=0: return
    s=im[b0-y0:b1-y0,a0-x0:a1-x0]; k=s[...,3:]/255*a; fr[b0:b1,a0:a1]=fr[b0:b1,a0:a1]*(1-k)+s[...,:3]*k
# ---- gear gate, y 1235-1430
GX=[216,432,648,864]; LAB=['WIND','DATE','LOCAL','HOME']
def gate():
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); d.rounded_rectangle((96,1236,984,1436),48,fill=(8,16,14,215),outline=(120,230,190,120),width=2); d.rounded_rectangle((GX[0],1304,GX[3],1316),6,fill=(70,92,84,255))
    for x in GX: d.ellipse((x-13,1297,x+13,1323),fill=(70,92,84,255))
    return np.asarray(im)[1230:1442].astype(np.float32)
GATE=gate(); KN={}; LB=[[np.asarray(text([(l,c)],osw(38),300,False)).astype(np.float32) for c in ((165,182,175),MINT)] for l in LAB]
for i in range(4):
    im=Image.new('RGBA',(150,150)); q=Image.new('RGBA',(150,150)); ImageDraw.Draw(q).ellipse((27,33,123,129),fill=(0,0,0,170)); im=q.filter(ImageFilter.GaussianBlur(7)); d=ImageDraw.Draw(im); d.ellipse((29,29,121,121),fill=MINT,outline=(235,255,248),width=4); d.text((75,73),str(i),font=osw(62,'Bold'),fill=DARK,anchor='mm'); KN[i]=np.asarray(im).astype(np.float32)
_c={}
def frame(t):
    if t>=GUIDE+.2: return pitch(t)
    if t>=GUIDE: k=(t-GUIDE)/.2; return (frame0(t)*(1-k)+pitch(t)*k).astype(np.uint8)
    return frame0(t)
def frame0(t):
    b=BG[0] if t<GUIDE else BG[1]; dx=int((b.shape[1]-W)*(.5+.4*math.sin(t*.09))); dy=(b.shape[0]-H)//2; fr=b[dy:dy+H,dx:dx+W].astype(np.float32)
    if t<GUIDE+.25:
        cx,cy,z=cam(t); z*=1+.012*math.sin(t*.8); w=watch(**state(t)); k0=io((t-CARD)/.5); ty=815+5*k0
        M=np.float32([[z,0,W/2-cx*z],[0,z,ty-cy*z]]); w[...,:3]*=w[...,3:]/255; o=cv2.warpAffine(w,M,(W,H),flags=cv2.INTER_AREA if z<.7 else cv2.INTER_LINEAR); al=1-ease((t-GUIDE)/.25)
        g=cv2.warpAffine(w[...,3],np.float32([[z/4,0,(W/2-cx*z+14)/4],[0,z/4,(ty-cy*z+26)/4]]),(W//4,H//4)); g=cv2.resize(cv2.GaussianBlur(g,(0,0),7),(W,H))[...,None]/255; fr*=1-.5*g*al; a=o[...,3:]/255*al; fr=fr*(1-a)+o[...,:3]*al
        v=VEIL*(1-k0)+k0; fr*=v
        # mint marker that rides on the bezel
        if t<CARD: 
            th=math.radians(-30*gear(t)); r=492; px=W/2+(959.8+r*math.sin(th)-cx)*z; py=ty+(789.2-r*math.cos(th)-cy)*z; q=np.array([[0,20],[-17,-14],[17,-14]],float); c,s=math.cos(th),math.sin(th); q=q@np.array([[c,s],[-s,c]])+[px,py]
            if py>400: cv2.fillPoly(fr,[np.round(q*16).astype(np.int32)],MINT,cv2.LINE_AA,4)
    ga=ease((t-.1)/.3)*(1-ease((t-CARD)/.25))
    if ga>0:
        g=gear(t); blend(fr,GATE,W/2,1336,ga); n=int(round(g)); 
        for i in range(4): blend(fr,LB[i][1 if i==n else 0],GX[i],1392,ga)
        blend(fr,KN[n],GX[0]+(GX[1]-GX[0])*g,1310,ga)
    for im,x,y,t0,t1,an in E:
        if t<t0 or t>=t1: continue
        p=ease((t-t0)/.28); q=ease((t1-t)/.15) if t1<TOTAL else 1; y2=y+(28*(1-p) if an=='rise' else 0)
        if an=='pop' and p<.99: k=.75+.25*p; im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR)
        blend(fr,im,x,y2,p*q)
    if t<CARD:
        cur=[w for w in words if w[1]-.02<=t<w[2]+.25][-1:]
        if cur:
            w=cur[0][0].strip(',.:;?!').upper()
            if w not in _c: _c[w]=np.asarray(text(w,osw(92,'Bold'),860)).astype(np.float32)
            blend(fr,_c[w],W/2,1540)
    blend(fr,logo,W/2,1775); return fr.clip(0,255).astype(np.uint8)
def chunk(a):
    i0,i1,p=a; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','18','-threads','1','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for i in range(i0,i1): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__=='__main__':
    out=sys.argv[1]
    if len(sys.argv)>2:
        ts=[float(x) for x in sys.argv[2].split(',')]
        with Pool(4) as p: fs=p.map(frame,ts)
        r=[np.concatenate([cv2.resize(f,(432,768),interpolation=cv2.INTER_AREA) for f in fs[i:i+5]],1) for i in range(0,len(fs)-len(fs)%5,5)]; Image.fromarray(np.concatenate(r,0)).save(out,quality=90); sys.exit()
    n=round(TOTAL*FPS); st=math.ceil(n/12); T=os.environ.get('TMP_DIR','/tmp')+'/'
    with Pool(4) as p: ps=p.map(chunk,[(k,min(n,k+st),f'{T}sk{k:05d}.mp4') for k in range(0,n,st)],chunksize=1)
    open(T+'sk.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'sk.txt','-i',HERE+'voice_full.wav','-map','0:v','-map','1:a','-af','apad','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{TOTAL:.2f}','-movflags','+faststart',out],check=True)
    [os.remove(x) for x in ps]; print(out,TOTAL)

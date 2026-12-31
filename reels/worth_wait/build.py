"""'Wait, or walk away?' (Tarek 30 Dec). Own look: hanging price tags + verdict word slammed on the watch (as the SOLD story). Reuses the guide / bio parts of top10_trials.
python3 build.py OUT.mp4 [t1,t2 stills] | cover OUT.jpg     VOICE=<wav> for the real voice; without it: silent preview with sound effects only. No music."""
import sys,os,math,subprocess,wave,importlib.util
import numpy as np
from multiprocessing import Pool
os.environ['REEL']='worth_wait'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'
sp=importlib.util.spec_from_file_location('tp',HERE+'../top10_trials/build.py'); T=importlib.util.module_from_spec(sp); sys.modules['tp']=T; sp.loader.exec_module(T)
from PIL import Image,ImageDraw,ImageFilter
W,H,FPS,MID=T.W,T.H,T.FPS,T.MID; A,at,F,fit,txt,box,put,e,cl,back,paste=T.A,T.at,T.F,T.fit,T.txt,T.box,T.put,T.e,T.cl,T.back,T.paste
GREEN,WHITE,YEL,INK,GREY,RED=T.GREEN,T.WHITE,T.YEL,T.INK,T.GREY,T.RED; LIME=(20,176,92); NEON=(52,226,120); HOT=(232,26,34)
S1,S2,S3,REAL,GUI,LINK=*T.ST,T.REAL,T.GUI,T.LINK
#        start  image  name  sub  boutique (phrase)  market (phrase)  verdict (phrase)  colour  difference
SCN=[(S1,'mint','DATEJUST 41','GREEN DIAL','$13,050','$13,000','$18,900','$19,000','WAIT','Wait for it',LIME,'YOU GAIN $5,850'),
     (S2,'1_gmt_126715chnr_black','GMT-MASTER II','FULL ROSE GOLD','$58,100','$58,000','$47,000','$47,000','WALK AWAY','Walk away',HOT,'YOU LOSE $11,100')]
MON=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']; HIT=[at(s[9])+.12 for s in SCN]
def tag(small,big,col):
    """shop price tag, hole at the top; hangs from (w/2, 30)"""
    w,h=400,300; P=30; c=Image.new('RGBA',(w+2*P,h+2*P)); m=Image.new('L',(c.width*2,c.height*2)); d=ImageDraw.Draw(m); q=lambda *v:[2*(x+P) for x in v]
    d.polygon([(2*(x+P),2*(y+P)) for x,y in ((70,0),(w-70,0),(w,70),(w,h),(0,h),(0,70))],fill=255); d.ellipse(q(w/2-19,22,w/2+19,60),fill=0); m=m.resize(c.size,Image.LANCZOS)
    s=Image.new('RGBA',c.size,(0,0,0,255)); s.putalpha(m.filter(ImageFilter.GaussianBlur(11)).point(lambda v:int(v*.6))); c.alpha_composite(s,(0,6)); f=Image.new('RGBA',c.size,(250,247,240,255)); f.putalpha(m); c.alpha_composite(f)
    d=ImageDraw.Draw(c); d.ellipse((P+w/2-24,P+17,P+w/2+24,P+65),outline=(190,150,70),width=6); put(c,fit(small,w-50,42,GREY,'SemiBold'),P+112); put(c,fit(big,w-40,122,col),P+205); return c
def word(t,col,w=560):
    """only the coloured word(s), no white, ink wear. Two words = two lines"""
    L=[fit(x,w,330,col+(255,)) for x in t.split()]; L=[x.resize((w,round(x.height*w/x.width)),Image.LANCZOS) for x in L]; p=70; o=Image.new('RGBA',(w+2*p,sum(x.height+18 for x in L)+2*p)); y=p
    for x in L: o.alpha_composite(x,(p,y)); y+=x.height+18
    a=np.asarray(o).astype(np.float32).copy(); g=np.random.default_rng(5).random((o.height//4+1,o.width//4+1)).astype(np.float32); g=np.asarray(Image.fromarray(g).resize(o.size,Image.BICUBIC)); a[...,3]*=np.clip(1.25-np.clip(g-.74,0,1)*3,.45,1); k=o.getchannel('A')
    s=Image.new('RGBA',o.size,(0,0,0,255)); s.putalpha(k.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(13)).point(lambda v:int(v*.95))); s.alpha_composite(Image.fromarray(a.astype(np.uint8))); return s
def page(m,i):
    c=box(560,600,WHITE,34); d=ImageDraw.Draw(c); d.rounded_rectangle((30,30,590,170),34,fill=GREEN); d.rectangle((30,110,590,170),fill=GREEN); put(c,fit(m,480,100,WHITE),100)
    for y in range(5):
        for x in range(7):
            X,Y=76+x*70,205+y*78; d.rounded_rectangle((X,Y,X+50,Y+54),9,fill=(236,236,232)); 
            if y*7+x<31: d.line((X+10,Y+12,X+40,Y+42),fill=RED,width=7); d.line((X+40,Y+12,X+10,Y+42),fill=RED,width=7)
    return c
def bar(i,name,sub):
    c=box(920,150,GREEN+(255,),28); g=txt(f'{i}/3',F(76),YEL); c.alpha_composite(g,(75,(c.height-g.height)//2)); put(c,fit(name,620,80,WHITE),80,545); put(c,fit(sub,620,40,T.PALE,'SemiBold'),146,545); return c
def init():
    T.init(); A['cal']=[page(m,i) for i,m in enumerate(MON)]; A['h1']=T.head('ROLEX TOLD YOU TO','WAIT?')
    A['p1']=T.pill('SOME ARE WORTH IT',LIME,WHITE,76,124); A['p2']=T.pill('SOME COST YOU MONEY',HOT,WHITE,76,124)
    for i,s in enumerate(SCN): A[f'w{i}']=T.cut(s[1],860); A[f'b{i}']=bar(i+1,s[2],s[3]); A[f't{i}0']=tag('BOUTIQUE',s[4],INK); A[f't{i}1']=tag('MARKET',s[6],LIME if i==0 else HOT); A[f'v{i}']=word(s[8],HOT if i else NEON); A[f'd{i}']=T.pill(s[11],s[10],WHITE,84,130)
    m=T.cut('panda',860); A['w2']=m.convert('RGBa').filter(ImageFilter.GaussianBlur(17)).convert('RGBA'); A['b2']=bar(3,'AND THIS ONE?','TELL US IN THE COMMENTS'); A['q']=txt('?',F(430),YEL,14)
    A['o1']=T.pill('WAIT',LIME,WHITE,100,150,400); A['o2']=T.pill('WALK AWAY',HOT,WHITE,100,150,460)
    A['k1']=T.tick('WE KNOW WHAT TO BUY',GREEN,WHITE); A['k2']=T.tick('AND WHAT TO SKIP',RED,WHITE)
    v=Image.new('L',(108,192)); d=v.load()
    for y in range(192):
        for x in range(108): d[x,y]=int(150*cl(math.hypot((x-54)/70,(y-96)/120)-.35))
    A['vig']=Image.new('RGBA',(W,H),(0,0,0,255)); A['vig'].putalpha(v.resize((W,H),Image.BICUBIC))
def swing(cv,im,x,y,t0,t,ph):
    a=t-t0
    if a<=0: return
    q=e(a/.22); ang=16*math.exp(-a*2.6)*math.cos(a*8+ph)+1.2*math.sin(a*1.7+ph); n=Image.new('RGBA',(im.width+160,im.height*2)); n.alpha_composite(im,(80,im.height-46)); d=ImageDraw.Draw(n); d.line((n.width/2,im.height-230,n.width/2,im.height+14),fill=(214,178,96,255),width=6)
    paste(cv,n.rotate(ang,Image.BICUBIC,center=(n.width/2,im.height-230)),x,y-(1-q)*420+n.height/2-im.height+46,q)
def slam(cv,im,x,y,t0,t,r,mx=1.0):
    k=t-t0
    if k<=-.16: return 0
    q=cl((k+.16)/.16); z=2.3-1.3*q**2; paste(cv,im.rotate(r,Image.BICUBIC,expand=True),x,y,cl(q*1.4),z*mx); return 16*math.exp(-k*9)*math.sin(k*60) if k>0 else 0
def hook(cv,t):
    n=t/.21; i=int(n); f=n-i; stop=at('Some will')-.05; y=1130
    c=A['cal'][(i+1)%12]; paste(cv,c,MID,y,1,1)
    g=A['cal'][i%12]; q=f*f
    if q<1: h=max(6,round(g.height*(1-q))); paste(cv,g.resize((g.width,h),Image.BILINEAR),MID,y-g.height/2+h/2,1-.35*q)
    paste(cv,A['h1'],MID,560,1,.95+.05*back(t/.3+.5)); s=at('Some watches')-.05
    if s<=t<stop: paste(cv,A['p1'],MID,1450,e((t-s)/.15),.8+.2*back((t-s)/.28))
    if t>=stop: paste(cv,A['p2'],MID,1450,e((t-stop)/.15),.8+.2*back((t-stop)/.28))
def scn(cv,t,i):
    s=SCN[i]; d=t-s[0]; k=t-HIT[i]; sh=16*math.exp(-k*9)*math.sin(k*60) if k>0 else 0; q=e(d/.4)
    if k>0: ov=Image.new('RGBA',(W,H),s[10]+(int(90*math.exp(-k*3)+38*cl(k/.2)),)); cv.alpha_composite(ov)
    swing(cv,A[f't{i}1'],795,1020,at(s[7])-.12,t,.6); swing(cv,A[f't{i}0'],795,665,at(s[5])-.12,t,0); paste(cv,A[f'b{i}'],MID-(1-e(d/.3))*900,490)
    paste(cv,A[f'w{i}'],330-(1-q)*500+sh,1010+4*math.sin(d*2),q,1.0)
    slam(cv,A[f'v{i}'],335,1010,HIT[i],t,10,.98)
    if k>.35: paste(cv,A[f'd{i}'],MID,1450,e((k-.35)/.15),.8+.2*back((k-.35)/.28))
def mys(cv,t):
    d=t-S3; q=e(d/.4); paste(cv,A['b2'],MID-(1-e(d/.3))*900,490); paste(cv,A['w2'],MID,990+(1-q)*200+5*math.sin(d*2),q); paste(cv,A['q'],MID,990,e((d-.15)/.2),(.7+.3*back((d-.15)/.3))*(1+.02*math.sin(d*6)))
    for k,x,p in (('o1',262,'Wait or walk'),('o2',712,'walk away#2')):
        a=t-at(p)+.08
        if a>0: paste(cv,A[k],x,1440,e(a/.15),.8+.2*back(a/.28))
def frame(t):
    if t>=GUI: return T.frame(t)
    cv=T.bg(t).convert('RGBA'); cv.alpha_composite(A['vig'])
    if t<S1: hook(cv,t)
    elif t<S2: scn(cv,t,0)
    elif t<S3: scn(cv,t,1)
    elif t<REAL: mys(cv,t)
    else:
        d=t-REAL; paste(cv,A['real'],MID,620,e(d/.2),.85+.15*back(d/.28))
        for k,y,a in (('k1',960,at('what to buy')),('k2',1200,at('what to skip'))): paste(cv,A[k],MID-(1-e((t-a+.05)/.25))*700,y,e((t-a+.05)/.25))
    paste(cv,A['plq'],MID,290 if t<S1 else 316); T.caption(cv,t); paste(cv,T.b.A['awc'],MID,1735); return cv.convert('RGB')
def cover(out):
    cv=T.bgl(T.BGN[0]).filter(ImageFilter.GaussianBlur(26)); a=(cv.width-W)//2; c=(cv.height-H)//2; cv=cv.crop((a,c,a+W,c+H)).convert('RGBA'); cv.alpha_composite(A['vig'])
    for n,x,r in (('mint',280,8),('1_gmt_126715chnr_black',800,-8)): paste(cv,T.cut(n,800).rotate(r,Image.BICUBIC,expand=True),x,1150)
    paste(cv,A['plq'],540,330); paste(cv,A['hook'],540,610); paste(cv,word('WAIT',NEON,430).rotate(8,Image.BICUBIC,expand=True),280,1200); paste(cv,word('WALK AWAY',HOT,400).rotate(8,Image.BICUBIC,expand=True),800,1200)
    p=box(620,92,(12,28,21,255),24); put(p,fit('REAL WATCH DEALERS, DUBAI',550,54,WHITE,'SemiBold'),76); paste(cv,p,540,1600); cv.convert('RGB').save(out,quality=94)
def sfx(total,wav):
    SR=48000; N=int(SR*total); o=np.zeros(N); g=np.random.default_rng(3); tt=lambda d:np.arange(int(d*SR))/SR; nm=lambda x:x/np.abs(x).max()
    def band(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4),len(x))
    def add(x,t,v):
        i=max(0,int(t*SR)); x=x[:max(0,N-i)]; o[i:i+len(x)]+=x*v
    ns=lambda d:g.standard_normal(int(d*SR))
    def whoosh(t,v=.13,d=.35): a=tt(d); add(nm(band(ns(d),300,2600)*np.sin(np.pi*a/d)**2),t-d*.4,v)
    def pop(t,v=.16): a=tt(.12); add(np.sin(2*np.pi*np.cumsum(520+380*np.clip(a/.05,0,1))/SR)*np.exp(-a*38)*np.clip(a/.003,0,1),t,v)
    def flick(t): a=tt(.05); add(nm(band(ns(.05),1500,7000)*np.exp(-a*90)),t,.12)
    def ting(t): a=tt(.35); add(nm((np.sin(2*np.pi*2350*a)+.5*np.sin(2*np.pi*3720*a))*np.exp(-a*16)),t,.10)
    def stamp(t):
        a=tt(.3); add(nm(band(ns(.3),500,4500)*(a/.3)**3),t-.3,.22); a=tt(.6); add(np.tanh(2.2*np.sin(2*np.pi*np.cumsum(52+110*np.exp(-a*28))/SR)*np.exp(-a*11)),t,.62); a=tt(.12); add(nm(band(ns(.12),700,6000)*np.exp(-a*60)),t,.62); a=tt(.35); add(nm(band(ns(.35),150,900)*np.exp(-a*16)),t,.33)
    [flick(i*.21) for i in range(1,int(S1/.21))]; pop(at('Some watches')); pop(at('Some will')); [whoosh(x) for x in (S1,S2,S3,REAL,GUI,LINK)]
    for i,s in enumerate(SCN): ting(at(s[5])); ting(at(s[7])); stamp(HIT[i]); pop(HIT[i]+.4)
    [pop(x) for x in (at('Wait or walk'),at('walk away#2'),at('what to buy'),at('what to skip'))]
    o=np.tanh(o); f=wave.open(wav,'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((o*.85*32767).astype('<i2').tobytes()); f.close()
TMP=os.environ.get('TMPD','/tmp')+'/'
def chunk(a):
    i0,i1,p=a; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for i in range(i0,i1): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__=='__main__':
    out=sys.argv[1]; TOTAL=T.TOTAL
    if out=='cover': init(); cover(sys.argv[2]); sys.exit()
    if len(sys.argv)>2:
        init(); ts=[float(x) for x in sys.argv[2].split(',')]; o=Image.new('RGB',(330*6,587*math.ceil(len(ts)/6)))
        for i,x in enumerate(ts): o.paste(frame(x).resize((330,587)),(i%6*330,i//6*587))
        o.save(out,quality=90); sys.exit()
    n=round(TOTAL*FPS); K=16; st=math.ceil(n/K)
    with Pool(4,initializer=init) as p: ps=p.map(chunk,[(k*st,min(n,(k+1)*st),TMP+f'ww_{k:02d}.mp4') for k in range(K)],1)
    open(TMP+'ww.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); sfx(TOTAL,TMP+'ww.wav'); __import__('biolink').taps(TMP+'ww_tap.wav',TOTAL,LINK,TOTAL-LINK); V=os.environ.get('VOICE')
    au=['-i',V,'-i',TMP+'ww_tap.wav','-filter_complex',f'[2:a]atempo={T.SP},apad[v];[1:a]volume=.45[s];[3:a]aformat=sample_rates=48000[k];[v][s][k]amix=inputs=3:duration=shortest:normalize=0,alimiter=limit=0.9:level=false[a]','-map','0:v','-map','[a]'] if V else ['-map','0:v','-map','1:a']
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+'ww.txt','-i',TMP+'ww.wav',*au,'-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',out],check=True); print('done',TOTAL)

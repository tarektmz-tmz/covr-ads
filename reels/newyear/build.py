"""New Year warning reel (Tarek 31 Dec): steel Rolex prices reported up on 1 January. Voice only, NO music, sound effects. Offers the guide with "Comment GUIDE".
Source of the figures: WatchPro, 23 Dec 2026 (US list prices, not confirmed by Rolex): always shown on screen as "reported".
python3 build.py OUT.mp4 [t1,t2 stills] | cover OUT.jpg     VOICE=<wav> for the real voice; without it: silent preview."""
import sys,os,math,subprocess,wave,importlib.util,random
import numpy as np
from multiprocessing import Pool
os.environ['REEL']='newyear'; HERE=os.path.dirname(os.path.abspath(__file__))+'/'
sp=importlib.util.spec_from_file_location('tp',HERE+'../top10_trials/build.py'); T=importlib.util.module_from_spec(sp); sys.modules['tp']=T; sp.loader.exec_module(T)
from PIL import Image,ImageDraw,ImageFilter
W,H,FPS,MID=T.W,T.H,T.FPS,T.MID; A,at,F,fit,txt,box,put,e,cl,back,paste=T.A,T.at,T.F,T.fit,T.txt,T.box,T.put,T.e,T.cl,T.back,T.paste
GREEN,WHITE,YEL,INK,GREY,RED=T.GREEN,T.WHITE,T.YEL,T.INK,T.GREY,T.RED; LIME=(20,176,92); NEON=(52,226,120); HOT=(232,26,34); GOLD=(236,196,104)
S1,S2,S3,S4,REAL,GUI,CMT=*T.ST,T.REAL,T.GUI,T.LINK; END=at('Start the new')-.05; UP=at('up by up')-.05; FLIP=at('in the new')
SCN=[(S2,'panda','DAYTONA','STEEL','$16,900','16,900','$19,100','19,100','+$2,200'),(S3,'subdate','SUBMARINER DATE','STEEL','$11,350','11,350','$12,400','12,400','+$1,050')]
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
def swing(cv,im,x,y,t0,t,ph):
    a=t-t0
    if a<=0: return
    q=e(a/.22); ang=16*math.exp(-a*2.6)*math.cos(a*8+ph)+1.2*math.sin(a*1.7+ph); n=Image.new('RGBA',(im.width+160,im.height*2)); n.alpha_composite(im,(80,im.height-46)); d=ImageDraw.Draw(n); d.line((n.width/2,im.height-230,n.width/2,im.height+14),fill=(214,178,96,255),width=6)
    paste(cv,n.rotate(ang,Image.BICUBIC,center=(n.width/2,im.height-230)),x,y-(1-q)*420+n.height/2-im.height+46,q)
def slam(cv,im,x,y,t0,t,r,mx=1.0):
    k=t-t0
    if k<=-.16: return 0
    q=cl((k+.16)/.16); z=2.3-1.3*q**2; paste(cv,im.rotate(r,Image.BICUBIC,expand=True),x,y,cl(q*1.4),z*mx); return 16*math.exp(-k*9)*math.sin(k*60) if k>0 else 0

def tape(t,y,h=74,ph=0,label='WARNING'):
    k=(label,h)
    if k not in A:
        im=Image.new('RGBA',(3240,h),YEL+(255,)); d=ImageDraw.Draw(im); x=0; tx=txt(label,F(round(h*.66)),INK)
        while x<3240:
            for i in range(3): d.polygon([(x+i*54+30,0),(x+i*54+58,0),(x+i*54+28,h),(x+i*54,h)],fill=INK)
            im.alpha_composite(tx,(x+190,(h-tx.height)//2)); x+=190+tx.width+22 if False else 540
        A[k]=im
    return A[k]
def tapes(cv,t,rows,a=1):
    for y,sg,r in rows:
        im=tape(t,y); off=(t*150)%540; x=(off-540) if sg>0 else -off; s=im.crop((0,0,2160,im.height)); o=Image.new('RGBA',(1300,im.height)); o.alpha_composite(im.crop((round(540-off if sg>0 else off),0,round(540-off if sg>0 else off)+1300,im.height))); paste(cv,o.rotate(r,Image.BICUBIC,expand=True),MID,y,a)
BUR=[(random.Random(i).uniform(80,1000),random.Random(i+50).uniform(170,900),random.Random(i+90).choice([GOLD,YEL,WHITE,NEON])) for i in range(60)]
def fire(cv,t0,t,rate=.42,top=0):
    """gold fireworks"""
    a=t-t0
    if a<0: return
    o=Image.new('RGBA',(W//2,H//2)); d=ImageDraw.Draw(o); n=int(a/rate)
    for i in range(max(0,n-4),n+1):
        u=a-i*rate; x,y,c=BUR[i%60]; y+=top; q=u/1.5
        if not 0<=q<1: continue
        g=random.Random(i)
        for k in range(46):
            th=k/46*2*math.pi+g.random()*.1; R=(190+150*g.random())*(1-(1-q)**3); X=(x+R*math.cos(th))/2; Y=(y+R*math.sin(th)+150*q*q)/2; r=4.2*(1-q)+1; al=int(255*(1-q)**1.2)
            X2=X-9*math.cos(th)*(1-q); Y2=Y-9*math.sin(th)*(1-q); d.line((X2,Y2,X,Y),fill=c+(al//2,),width=3); d.ellipse((X-r,Y-r,X+r,Y+r),fill=c+(al,))
    cv.alpha_composite(o.resize((W,H),Image.BILINEAR))
def bar(name,sub):
    c=box(920,150,GREEN+(255,),28); put(c,fit(name,820,82,WHITE),80); put(c,fit(sub,820,40,T.PALE,'SemiBold'),146); return c
def digit(ch): 
    c=box(190,300,(16,22,28,255),26,(236,196,104)); put(c,txt(ch,F(230),GOLD),c.height/2); return c
def page(m,n,col):
    c=box(560,600,WHITE,34); d=ImageDraw.Draw(c); d.rounded_rectangle((30,30,590,190),34,fill=col); d.rectangle((30,120,590,190),fill=col); put(c,fit(m,480,110,WHITE),112); put(c,txt(n,F(330),INK),405); return c
def bubble(w,h,fill): return box(w,h,fill,46)
def init():
    T.init(); v=Image.new('L',(108,192)); d=v.load()
    for y in range(192):
        for x in range(108): d[x,y]=int(120+110*cl(math.hypot((x-54)/70,(y-96)/120)-.3))
    A['night']=Image.new('RGBA',(W,H),(4,12,14,255)); A['night'].putalpha(v.resize((W,H),Image.BICUBIC))
    A['h1']=T.head('BEFORE YOU BUY A ROLEX','IN THE NEW YEAR'); A['warn']=word('WARNING',HOT,800); A['dg']={c:digit(c) for c in '0267'}
    A['dec']=page('DECEMBER','31',INK); A['jan']=page('JANUARY','1',HOT); A['h2']=T.head('STEEL ROLEX PRICES','GO UP'); A['up']=word('+15%',HOT,640); A['upto']=T.pill('BY UP TO',WHITE,INK,64,104,420)
    A['src']=box(840,62,(10,16,18,205),20,pad=6); put(A['src'],fit('Reported by WatchPro · US list prices · Not confirmed by Rolex',790,32,(225,228,226),'SemiBold'),A['src'].height/2)
    for i,s in enumerate(SCN): A[f'w{i}']=T.cut(s[1],860); A[f'b{i}']=bar(s[2],s[3]); A[f't{i}0']=tag('2026 PRICE',s[4],INK); A[f't{i}1']=tag('2027 PRICE',s[6],HOT); A[f'd{i}']=word(s[8],HOT,520)
    A['b4']=T.head('HIGHER PRICE DOES NOT MEAN','YOU MAKE MONEY',HOT)
    for k,n in (('g','skygreen'),('r','lv3_explorer_224270')): A['m'+k]=T.cut(n,620).convert('RGBa').filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    def arrow(col,up):
        z=Image.new('RGBA',(300,340)); d=ImageDraw.Draw(z); p=[(150,20),(280,160),(200,160),(200,320),(100,320),(100,160),(20,160)]; p=[(x,y if up else 340-y) for x,y in p]; k=Image.new('L',z.size); ImageDraw.Draw(k).polygon(p,fill=200); s=Image.new('RGBA',z.size,(0,0,0,255)); s.putalpha(k.filter(ImageFilter.GaussianBlur(9))); s.alpha_composite(Image.new('RGBA',z.size)); d=ImageDraw.Draw(s); d.polygon(p,fill=col+(255,),outline=(255,255,255,255),width=7); return s
    A['ag']=arrow(LIME,1); A['ar']=arrow(HOT,0); A['pg']=T.pill('SOME GO UP',LIME,WHITE,66,112,430); A['pr']=T.pill('SOME LOSE VALUE',HOT,WHITE,66,112,430)
    A['k1']=T.pill('WATCHES THAT MAKE YOU MONEY',LIME,WHITE,70,112,840); A['k2']=T.pill('WATCHES THAT LOSE THEIR VALUE',HOT,WHITE,70,112,840)
    A['cm']=T.head('WANT THE LIST?','COMMENT "GUIDE"',GREEN); A['sent']=T.pill('WE SEND YOU THE LINK',LIME,WHITE,72,118)
    A['ny']=T.head('START 2027 WITH','THE RIGHT WATCH',GREEN); A['hny']=fit('HAPPY NEW YEAR',860,130,GOLD,stroke=6)
def cbox(t):
    """comment field: GUIDE is typed, then sent"""
    c=box(900,190,WHITE,95); d=ImageDraw.Draw(c); d.ellipse((60,60,190,190),fill=GREEN); lg=T.b.A['awc']; n=max(0,min(5,int((t-.35)/.13)+1)) if t>.35 else 0
    d.ellipse((99,82,151,134),fill=WHITE); d.pieslice((78,132,172,226),180,360,fill=WHITE); s=Image.new('L',c.size); 
    tx=txt('GUIDE'[:n],F(110),INK) if n else txt('Add a comment...',F(58,'Medium'),(150,152,150)); c.alpha_composite(tx,(225,(c.height-tx.height)//2))
    if n and int(t*3)%2==0: d.line((235+tx.width,85,235+tx.width,165),fill=GREEN,width=6)
    on=t>1.05; d.ellipse((790,60,920,190),fill=LIME if on else (200,204,202)); d.polygon([(855,88),(893,130),(867,130),(867,164),(843,164),(843,130),(817,130)],fill=WHITE); return c
def year(cv,t,y,t0):
    for i in range(4):
        x=MID+(i-1.5)*215; o,n='2026'[i],'2027'[i]; q=(t-t0)/.35
        if o==n or q<=0: paste(cv,A['dg'][o],x,y); continue
        im=A['dg'][o] if q<.5 else A['dg'][n]; k=max(.03,abs(math.cos(math.pi*min(1,q)))); paste(cv,im.resize((im.width,max(6,round(im.height*k))),Image.BILINEAR),x,y)
def hook(cv,t):
    fire(cv,FLIP+.2,t,.3); tapes(cv,t,((1395,1,-3),(1478,-1,2))); paste(cv,A['h1'],MID,560,e((t-.8)/.2),.85+.15*back((t-.8)/.28))
    if t>.85: year(cv,t,1040,FLIP)
    if t<1.0: k=t; q=cl((k+.1)/.14); paste(cv,A['warn'].rotate(6,Image.BICUBIC,expand=True),MID+14*math.exp(-k*9)*math.sin(k*60),900,cl(1.0-(t-.65)/.18) if t>.65 else 1,1.9-.9*q*q)
def jan(cv,t):
    d=t-S1; tr=at('on January')-.02; q=cl((t-tr)/.45); fire(cv,tr+.2,t,.3); paste(cv,A['h2'],MID,560,e(d/.2),.85+.15*back(d/.28))
    z=e((t-UP)/.25); y=1110
    if z<1: paste(cv,A['jan'],MID,y,(1-z*.75))
    else: paste(cv,A['jan'],MID,y,.25)
    if q<1: paste(cv,A['dec'].rotate(-34*q*q,Image.BICUBIC,expand=True),MID+q*q*520,y+q*q*700,1-q**3)
    if t>UP: paste(cv,A['upto'],MID,870,e((t-UP)/.15),.8+.2*back((t-UP)/.28)); slam(cv,A['up'],MID,1130,at('15%'),t,7,1.12)
def scn(cv,t,i):
    s=SCN[i]; d=t-s[0]; q=e(d/.4); h=at(s[7])+.45; k=t-h; sh=12*math.exp(-k*9)*math.sin(k*60) if k>0 else 0
    if k>0: cv.alpha_composite(Image.new('RGBA',(W,H),HOT+(int(70*math.exp(-k*3)+26*cl(k/.2)),)))
    swing(cv,A[f't{i}1'],795,1020,at(s[7])-.12,t,.6); swing(cv,A[f't{i}0'],795,665,at(s[5])-.12,t,0); paste(cv,A[f'b{i}'],MID-(1-e(d/.3))*900,490)
    paste(cv,A[f'w{i}'],330-(1-q)*500+sh,1010+4*math.sin(d*2),q); slam(cv,A[f'd{i}'],345,1215,h,t,7,.98)
def care(cv,t):
    d=t-S4; tapes(cv,t,((1478,1,-2),),e(d/.2)); paste(cv,A['b4'],MID,560,e(d/.2),.85+.15*back(d/.28))
    for k,x,p,ds in (('g',285,'Some watches',-1),('r',795,'and some still',1)):
        a=t-at(p)+.08; paste(cv,A['m'+k],x,1080,e((d-.2)/.3))
        if a>0: paste(cv,A['a'+k],x,1060+ds*14*math.sin(a*7),e(a/.15),.7+.3*back(a/.28)); paste(cv,A['p'+k],x,1370,e(a/.15),.8+.2*back(a/.28))
def frame(t):
    cv=T.bg(t).convert('RGBA'); cv.alpha_composite(A['night'])
    if t<S1: hook(cv,t)
    elif t<S2: jan(cv,t)
    elif t<S3: scn(cv,t,0)
    elif t<S4: scn(cv,t,1)
    elif t<REAL: care(cv,t)
    elif t<GUI:
        d=t-REAL; paste(cv,A['real'],MID,620,e(d/.2),.85+.15*back(d/.28)); [paste(cv,A['w%d'%i],x,1130+(1-e((d-.1*i)/.35))*220,e((d-.1*i)/.35),.86) for i,x in ((0,300),(1,780))]
    elif t<CMT:
        d=t-GUI; q=e(d/.35); paste(cv,A['gt'],MID-(1-q)*900,480,q); paste(cv,T.laptop(d),MID+(1-q)*900,905,q,.88)
        for k,y,p in (('k1',1330,'the watches that make'),('k2',1455,'the watches that lose')):
            a=t-at(p)+.05
            if a>0: paste(cv,A[k],MID,y,e(a/.15),.8+.2*back(a/.28))
    elif t<END:
        d=t-CMT; paste(cv,A['cm'],MID,600,e(d/.2),.85+.15*back(d/.28)); paste(cv,cbox(d),MID,1010,e((d-.05)/.2)); a=t-at('and we will')+.05
        if a>0: paste(cv,A['sent'],MID,1250,e(a/.15),(.8+.2*back(a/.28))*(1+.02*math.sin(a*6)))
    else:
        d=t-END; fire(cv,END,t,.24); year(cv,t,1010,END-1); paste(cv,A['ny'],MID,600,e(d/.2),.85+.15*back(d/.28)); paste(cv,A['hny'],MID,1290,e((d-.5)/.3),.9+.1*back((d-.5)/.3)); paste(cv,A['gd'],MID,1455,e((d-1)/.2),(1+.025*math.sin(d*6)))
    if S1<t<S4: paste(cv,A['src'],MID,1500,e((t-S1-.3)/.3))
    paste(cv,A['plq'] if t<GUI else T.b.A['plq'],MID,290 if t<S1 else 316) if not GUI<=t<CMT else paste(cv,A['plq'],MID,316); T.caption(cv,t); paste(cv,T.b.A['awc'],MID,1735); return cv.convert('RGB')
_in=init
def init(): _in(); A['gd']=T.pill('COMMENT "GUIDE"',YEL,INK,76,120)
def cover(out):
    cv=T.bgl(T.BGN[0]).filter(ImageFilter.GaussianBlur(22)); a=(cv.width-W)//2; c=(cv.height-H)//2; cv=cv.crop((a,c,a+W,c+H)).convert('RGBA'); cv.alpha_composite(A['night']); [fire(cv,-x,0,r) for x,r in ((1.2,.6),(3.0,.75))]
    for n,x,r in (('panda',300,8),('subdate',780,-8)): paste(cv,T.cut(n,790).rotate(r,Image.BICUBIC,expand=True),x,1130)
    paste(cv,A['plq'],540,330); paste(cv,T.head('STEEL ROLEX PRICES','UP JANUARY 1',HOT),540,610); paste(cv,word('+15%',HOT,520).rotate(8,Image.BICUBIC,expand=True),540,1200); paste(cv,T.pill('REPORTED: UP TO',WHITE,INK,70,108,520),540,985); tapes(cv,.4,((1450,1,-3),)); 
    p=box(620,92,(12,28,21,255),24); put(p,fit('REAL WATCH DEALERS, DUBAI',550,54,WHITE,'SemiBold'),76); paste(cv,p,540,1590); cv.convert('RGB').save(out,quality=94)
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
    def boom(t):
        a=tt(1.1); add(np.tanh(1.5*np.sin(2*np.pi*np.cumsum(46+60*np.exp(-a*14))/SR)*np.exp(-a*6)),t,.3); a=tt(.9); add(nm(band(ns(.9),1800,8000)*np.exp(-a*5)*(g.random(len(a))>.9)),t+.12,.12)
    def key(t): a=tt(.04); add(nm(band(ns(.04),1200,5000)*np.exp(-a*110)),t,.16)
    stamp(.06); flick(FLIP+.15); ting(FLIP+.2); [boom(x) for x in (FLIP+.25,at('on January')+.3,END+.1,END+.9,END+1.7)]; [whoosh(x) for x in (S1,S2,S3,S4,REAL,GUI,CMT,END,at('on January')+.1)]; stamp(at('15%'))
    for s in SCN: ting(at(s[5])); ting(at(s[7])); stamp(at(s[7])+.45)
    [pop(x) for x in (at('Some watches'),at('and some still'),at('the watches that make'),at('the watches that lose'),at('and we will'))]; [key(CMT+.35+i*.13) for i in range(5)]; pop(CMT+1.05)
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
    with Pool(4,initializer=init) as p: ps=p.map(chunk,[(k*st,min(n,(k+1)*st),TMP+f'ny_{k:02d}.mp4') for k in range(K)],1)
    open(TMP+'ny.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); sfx(TOTAL,TMP+'ny.wav'); V=os.environ.get('VOICE')
    au=['-i',V,'-filter_complex',f'[2:a]atempo={T.SP},apad[v];[1:a]volume=.45[s];[v][s]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.9:level=false[a]','-map','0:v','-map','[a]'] if V else ['-map','0:v','-map','1:a']
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+'ny.txt','-i',TMP+'ny.wav',*au,'-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',out],check=True); print('done',TOTAL)

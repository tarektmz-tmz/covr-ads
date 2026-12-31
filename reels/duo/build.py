"""Two guide reels (Tarek 31 Dec): REEL=makelose (split screen) and REEL=resolution (New Year). Voice only, NO music, sound effects, "Comment GUIDE".
makelose: the % come from his own Rolex Buying Guide (members' area, 26 Dec): never change them by hand, check the guide first. No prices on screen or in the voice.
REEL=x python3 build.py OUT.mp4 [t1,t2 stills] | cover OUT.jpg     VOICE=<wav> for the real voice; without it: silent preview."""
import sys,os,math,subprocess,wave,importlib.util
import numpy as np
from multiprocessing import Pool
R=os.environ['REEL']; HERE=os.path.dirname(os.path.abspath(__file__))+'/'
def load(n,p): sp=importlib.util.spec_from_file_location(n,HERE+p); m=importlib.util.module_from_spec(sp); sys.modules[n]=m; sp.loader.exec_module(m); return m
N=load('ny','../newyear/build.py'); os.environ['REEL']=R; T=load('tp2','../top10_trials/build.py')   # N = drawing tools of the New Year reel
from PIL import Image,ImageDraw,ImageFilter
W,H,FPS,MID=T.W,T.H,T.FPS,T.MID; A,at,F,fit,txt,box,put,e,cl,back,paste=T.A,T.at,T.F,T.fit,T.txt,T.box,T.put,T.e,T.cl,T.back,T.paste
GREEN,WHITE,YEL,INK,GREY=T.GREEN,T.WHITE,T.YEL,T.INK,T.GREY; LIME,HOT,GOLD=N.LIME,N.HOT,N.GOLD
REAL,GUI,CMT,TOTAL=T.REAL,T.GUI,T.LINK,T.TOTAL; ML=R=='makelose'
def blur(n,h,r=14): return T.cut(n,h).convert('RGBa').filter(ImageFilter.GaussianBlur(r)).convert('RGBA')
def arrow(col,up,s=1):
    z=Image.new('RGBA',(300,340)); p=[(150,20),(280,160),(200,160),(200,320),(100,320),(100,160),(20,160)]; p=[(x,y if up else 340-y) for x,y in p]; k=Image.new('L',z.size); ImageDraw.Draw(k).polygon(p,fill=200); o=Image.new('RGBA',z.size,(0,0,0,255)); o.putalpha(k.filter(ImageFilter.GaussianBlur(9))); ImageDraw.Draw(o).polygon(p,fill=col+(255,),outline=(255,255,255,255),width=7); return o.resize((round(300*s),round(340*s)),Image.LANCZOS)
def pop(cv,im,x,y,a,z=1): 
    if a>0: paste(cv,im,x,y,e(a/.15),z*(.8+.2*back(a/.28)))
def flash(cv,col,a,m=110):
    if a>0 and a<1.2: cv.alpha_composite(Image.new('RGBA',(W,H),col+(int(m*math.exp(-a*5)),)))
# ---------------- 1) split screen
# image, name, side (0 makes, 1 loses), row, result in the guide, starts at, verdict at
SW=[('panda','DAYTONA','"PANDA"',0,0,108,'Daytona Panda','makes you money'),('gmt_rg_126715','GMT-MASTER II','FULL ROSE GOLD',1,0,-10,'GMT Master full','makes you lose'),('brucewayne','GMT-MASTER II','"BRUCE WAYNE"',0,1,75,'GMT Master Bruce','makes you money#2'),('sub_gold_126618ln','SUBMARINER','FULL YELLOW GOLD',1,1,-22,'Submariner full','makes you lose#2')]
if ML: SW=[(*s[:6],at(s[6])-.05,at(s[7])-.05) for s in SW]; S1=SW[0][6]
SX=(285,795); RY=(842,1232)
def title(l1,l2,col): z=Image.new('RGBA',(470,250)); put(z,fit(l1,400,82,WHITE,stroke=5),62); put(z,fit(l2,410,128,col,stroke=6),172); return z
def tline(cv,t):
    """the T: one line across, one line down (Tarek 31 Dec: very simple comparison)"""
    o=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(o); a=max(.25,e((t+.12)/.3)); b=e((t-.1)/.35); d.rounded_rectangle((MID-450*a,632,MID+450*a,644),6,fill=WHITE+(255,)); b>.02 and d.rounded_rectangle((MID-6,634,MID+6,634+840*b),6,fill=WHITE+(255,)); cv.alpha_composite(o)
def pct(v,p):
    k=round(abs(v)*p); q=(v,k)
    if q not in A: A[q]=fit(('+' if v>0 else '-')+f'{k}%',236,116,(74,240,140) if v>0 else (255,226,226),stroke=7)
    return A[q]
def board(cv,t):
    tline(cv,t); r=at('versus')-.03; paste(cv,A['sh0'],SX[0],515); paste(cv,A['sh1'],SX[1],515,e((t-r)/.12),1.4-.4*e((t-r)/.16)); k=1-e((t-S1)/.2)
    for x,n,t0,sg in ((SX[0],'ag',.25,-1),(SX[1],'ar',r+.1,1)):
        a=t-t0
        if a>0 and k>0: paste(cv,A[n],x,1040+sg*20*math.sin(a*6),k*e(a/.15),1.25*(.7+.3*back(a/.28)))
    for i,s in enumerate(SW):
        a=t-s[6]; v=t-s[7]+.05
        if a<=0: continue
        q=e((a-.22)/.32); x,y=SX[s[3]]-106,RY[s[4]]-14
        if q<.999: paste(cv,A[f'b{i}'],MID+(x-MID)*q,1050+(y-1050)*q,e(a/.1),(.4025+.5975*(1-q))*(.85+.15*back(a/.25)))
        else: paste(cv,A[f's{i}'],x,y)
        paste(cv,A[f'n{i}'],SX[s[3]],RY[s[4]]+180,e((a-.45)/.15))
        if v>0: paste(cv,pct(s[5],e(v/.45)),SX[s[3]]+98,y+50,e(v/.08),.75+.25*back(v/.28)); paste(cv,A['up' if s[5]>0 else 'dn'],SX[s[3]]+98,y-64+(-1 if s[5]>0 else 1)*8*math.sin(t*5+i),e(v/.1))
    paste(cv,A['src'],MID,1508,e((t-SW[0][7]-.2)/.3))
# ---------------- 2) resolution
def bag():
    w,h=620,560; c=box(w,h,(0,92,54,255),12); d=ImageDraw.Draw(c); p=30; d.polygon([(p+w,p+12),(p+w-46,p+60),(p+w-46,p+h),(p+w,p+h)],fill=(0,70,42,255)); d.rectangle((p,p,p+w,p+14),fill=(214,178,96,255)); lg=T.b.A['plq']; put(c,lg.resize((round(lg.width*1.05),round(lg.height*1.05)),Image.LANCZOS),h/2+50); return c
def paper():
    c=box(900,520,(250,247,240,255),20); d=ImageDraw.Draw(c); put(c,fit('MY 2027 RESOLUTION',780,72,GREEN),100); d.line((90,160,870,160),fill=(214,178,96),width=6)
    for y in (338,474): d.line((90,y,870,y),fill=(222,216,204),width=3)
    return c
def rchart(cv,a,t0):
    """value line: flat in the shop, falls at the door"""
    o=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(o); x0,x1,xd=150,930,520; f=lambda x:1000 if x<xd else 1000+300*(1-math.exp(-(x-xd)/105)); u=e(cl(a/.5))*.47+(.53*cl((t0)/.55) if t0>0 else 0); X=x0+(x1-x0)*min(1,u)
    P=[(x,f(x)) for x in range(x0,int(X)+1,4)]
    if len(P)>1: d.polygon(P+[(P[-1][0],1390),(x0,1390)],fill=(232,26,34,70) if t0>0 else (20,176,92,70)); G=[p for p in P if p[0]<=xd]; B=[p for p in P if p[0]>=xd]; d.line(G,fill=(52,226,120,255),width=16,joint='curve'); len(B)>1 and d.line(B,fill=(255,60,66,255),width=16,joint='curve'); d.ellipse((P[-1][0]-20,P[-1][1]-20,P[-1][0]+20,P[-1][1]+20),fill=WHITE+(255,),outline=(232,26,34,255) if t0>0 else (20,176,92,255),width=8)
    for y in range(860,1390,40): d.line((xd,y,xd,y+22),fill=(255,255,255,210),width=6)
    cv.alpha_composite(o)
def rhook(cv,t):
    N.fire(cv,.55,t,.3); q=e((t-(at('Never')-.25))/.3)
    if q<1: N.year(cv,t,1040,.35); paste(cv,A['rh'],MID,580,1-q,1)
    if q>0:
        paste(cv,A['paper'],MID,870+(1-q)*600,q)
        for k,y,p in (('l1',705+85,'Never'),('l2',705+225,'that loses')):
            n=cl((t-at(p)+.05)/.55); im=A[k]; c=im.crop((0,0,max(1,round(im.width*n)),im.height)); cv.alpha_composite(c,(round(MID-390),round(y+50-im.height/2+20)))
        a=t-at('again')-.1; pop(cv,A['ok'],MID,1290,a)
def buy(cv,t):
    a=t-T.ST[0]; q=e((a-.1)/.5); f=cl((t-at('boutique')+.1)/.45); y=1000+330*f*f; paste(cv,A['h1'],MID,540,e(a/.2),.85+.15*back(a/.28)); paste(cv,A['mw'],MID,y,q,.82-.22*f); 
    o=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(o); w=e((t-at('first Rolex'))/.3); by=1230+(1-w)*700; d.arc((MID-120,by-400,MID+120,by-150),180,360,fill=(214,178,96,255),width=12); cv.alpha_composite(o); paste(cv,A['bag'],MID,by)
def drop(cv,t):
    a=t-T.ST[1]; w=t-at('walk out')-.25; k=t-at('drops')+.05; sh=16*math.exp(-k*8)*math.sin(k*55) if k>0 else 0; flash(cv,HOT,k,170); paste(cv,A['h2'],MID+sh,540,e(a/.2),.85+.15*back(a/.28)); rchart(cv,a+.2,k); pop(cv,A['door'],520,820,w+.2); 
    if k>0: N.slam(cv,A['drop'],720,970,at('drops')+.1,t,6)
def sold(cv,t):
    a=t-T.ST[2]; k=t-at('They did not')+.05; paste(cv,A['mw'],330,1070,e((a-.1)/.3),1.0); N.swing(cv,A['tag'],775,790,at('loses value')-.1,t,0); paste(cv,A['h3'],MID,540,e(a/.2),.85+.15*back(a/.28)); pop(cv,A['kn'],775,1240,t-at('in the market')+.05); pop(cv,A['dk'],775,1375,k)
    if k>0: N.tapes(cv,t,((1478,1,-2),),e(k/.2))
# ---------------- shared ending
def real(cv,t):
    d=t-REAL; board(cv,t); cv.alpha_composite(Image.new('RGBA',(W,H),(4,12,14,int(205*e(d/.25)))));k=t-at('We are real')+.05; pop(cv,A['how'],MID,560,d); pop(cv,A['real'],MID,850,k); pop(cv,A['k1'],MID,1150,t-at('We know what')+.05); pop(cv,A['k2'],MID,1320,t-at('and what loses')+.05)
def guide(cv,t):
    d=t-GUI; q=e(d/.35); paste(cv,A['gt'],MID-(1-q)*900,480,q); paste(cv,T.laptop(d),MID+(1-q)*900,905,q,.88); [pop(cv,A[k],MID,y,t-at(p)+.05) for k,y,p in A['gp']]; pop(cv,A['first'],MID,1330,(t-at('for the first')+.05) if t<at(A['gp'][0][2])-.05 else -1)
def comment(cv,t):
    d=t-CMT; paste(cv,A['cm'],MID,600,e(d/.2),.85+.15*back(d/.28)); paste(cv,N.cbox(d),MID,1010,e((d-.05)/.2)); a=t-at('and we will')+.05; pop(cv,A['sent'],MID,1250,a,1+.02*math.sin(a*6))
AV=os.environ.get('AVATAR')   # folder with the avatar frames (0001.jpg.., 30 fps, same timing as the voice): he is full screen in the hook and at the end
if AV: TOTAL=27.2
def avatar(t):
    n=max(1,min(len(os.listdir(AV)),1+int(t*FPS))); return Image.open(f'{AV}/{n:04d}.jpg').convert('RGBA')
def ahook(cv,t):
    f=Image.new('RGBA',(W,H)); N.fire(f,.4,t,.34); f.putalpha(Image.composite(Image.new('L',(W,H)),f.getchannel('A'),A['face'])); cv.alpha_composite(f); q=e((t-(at('Never')-.2))/.25)   # fireworks stay behind his head
    if q<1:
        paste(cv,A['rs'],MID,1130,1-q); [paste(cv,N.A['dg'][k],MID+(i-1.5)*165,1360,1-q,.72) for i,k in enumerate('2027')] if t>.75 else ahookyear(cv,t)
    if q>0:
        paste(cv,A['strip'],MID,1295+(1-q)*400,q)
        for k,y,p in (('l1',1230,'Never'),('l2',1360,'that loses')): n=cl((t-at(p)+.05)/.5); im=A[k]; cv.alpha_composite(im.crop((0,0,max(1,round(im.width*n)),im.height)),(round(MID-im.width/2),round(y-im.height/2)))
def ahookyear(cv,t):
    for i in range(4):
        o,n='2026'[i],'2027'[i]; q=cl((t-.35)/.35); im=N.A['dg'][o if q<.5 else n]; k=1 if o==n else max(.03,abs(math.cos(math.pi*q))); paste(cv,im.resize((round(im.width*.72),max(6,round(im.height*.72*k))),Image.BILINEAR),MID+(i-1.5)*165,1360)
def aend(cv,t):
    d=t-CMT; pop(cv,A['cg'],MID,1120,d+.05); paste(cv,N.cbox(d),MID,1285,e((d-.05)/.2),.95); pop(cv,A['sent'],MID,1450,t-at('and we will')+.05,.9)
def init():
    T.init(); N.T.b.A.setdefault('awc',None); N.A['dg']={c:N.digit(c) for c in '0267'}; A['night']=Image.new('RGBA',(W,H),(4,12,14,215 if ML else 175))
    A['cm']=T.head('WANT THE LIST?','COMMENT "GUIDE"',GREEN); A['sent']=T.pill('WE SEND YOU THE LINK',LIME,WHITE,72,118); A['first']=T.pill('FOR THE FIRST TIME',YEL,INK,76,118)
    if ML:
        A['sh0']=title('MAKES YOU','MONEY',(52,226,120)); A['sh1']=title('MAKES YOU','LOSE MONEY',(255,64,70))
        A['mg'],A['mr']=blur('skygreen',620,13),blur('lv3_explorer_224270',620,13); A['ag'],A['ar']=arrow(LIME,1),arrow(HOT,0); A['up'],A['dn']=arrow(LIME,1,.36),arrow(HOT,0,.36)
        for i,s in enumerate(SW):
            A[f'b{i}']=T.cut(s[0],800); A[f's{i}']=T.cut(s[0],322)
            n=Image.new('RGBA',(470,90)); put(n,fit(s[1],440,38,WHITE,stroke=4),24); put(n,fit(s[2],440,36,YEL,'SemiBold',stroke=4),66); A[f'n{i}']=n
        A['src']=box(560,58,(10,16,18,215),18,pad=6); put(A['src'],fit('Our market data vs Rolex retail',510,32,(225,228,226),'SemiBold'),A['src'].height/2)
        A['how']=T.pill('HOW DO WE KNOW THIS?',YEL,INK,92,140,880); A['k1']=T.pill('WHAT MAKES YOU MONEY',LIME,WHITE,80,126,880); A['k2']=T.pill('WHAT MAKES YOU LOSE',HOT,WHITE,80,126,880)
        A['ga']=T.pill('AVOID LOSING MONEY',HOT,WHITE,72,112,840); A['gb']=T.pill('MAKE MONEY WITH WATCHES',LIME,WHITE,72,112,840); A['gp']=[('ga',1330,'how to avoid'),('gb',1455,'how to make money')]
    else:
        m=Image.new('L',(W//4,H//4)); ImageDraw.Draw(m).ellipse((66,40,214,280),fill=255); ImageDraw.Draw(m).rectangle((0,255,270,480),fill=255); A['face']=m.filter(ImageFilter.GaussianBlur(5)).resize((W,H))
        A['rs']=T.pill('MY RESOLUTION',YEL,INK,104,150,840); A['strip']=box(900,300,(250,247,240,255),26); A['cg']=T.pill('COMMENT "GUIDE"',YEL,INK,96,140,840); g=Image.new('L',(1,H)); [g.putpixel((0,y),int(170*cl((y-950)/500))) for y in range(H)]; A['foot']=Image.new('RGBA',(W,H),(4,12,14,255)); A['foot'].putalpha(g.resize((W,H)))
        A['rh']=T.head('MY NEW YEAR','RESOLUTION',GREEN); A['paper']=paper(); A['l1']=fit('Never buy a watch',780,104,INK); A['l2']=fit('that loses money',780,104,HOT); A['ok']=T.pill('START 2027 RIGHT',YEL,INK,84,130); A['mw']=blur('lv3_explorer_224270',760,16); A['bag']=bag()
        A['h1']=T.head('THEY BUY THE FIRST ROLEX','THE BOUTIQUE OFFERS',GREEN); A['h2']=T.head('THE MOMENT YOU WALK OUT','IT DROPS',HOT); A['h3']=T.head('THEY WERE SOLD A WATCH','THAT LOSES VALUE',HOT); A['door']=T.pill('BOUTIQUE DOOR',WHITE,INK,48,84,380); A['drop']=N.word('DROPS',HOT,400)
        A['tag']=N.tag('THIS WATCH','LOSES VALUE',HOT); A['kn']=T.pill('THE MARKET KNOWS',WHITE,INK,54,100,390); A['dk']=T.pill('THEY DID NOT',HOT,WHITE,60,106,390)
        A['ga']=T.pill('BUY THE RIGHT WATCH',LIME,WHITE,72,104,840); A['gb']=T.pill('UNDERSTAND THE MARKET',LIME,WHITE,72,104,840); A['gp']=[('ga',1322,'To buy the right'),('gb',1430,'to understand')]
def frame(t):
    cv=T.bg(t).convert('RGBA'); cv.alpha_composite(A['night'])
    if AV and (t<T.ST[0] or t>=CMT):
        z=1+.03*cl((t if t<T.ST[0] else t-CMT)/4); im=avatar(t); w,h=W/z,H/z; cv=im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/3,(W+w)/2,(H-h)/3+h)); cv.alpha_composite(A['foot']); (ahook if t<T.ST[0] else aend)(cv,t); T.caption(cv,t); paste(cv,T.b.A['awc'],MID,1735); return cv.convert('RGB')
    if t>=CMT: comment(cv,t)
    elif t>=GUI: guide(cv,t)
    elif ML: board(cv,t) if t<REAL else real(cv,t)
    else: rhook(cv,t) if t<T.ST[0] else buy(cv,t) if t<T.ST[1] else drop(cv,t) if t<T.ST[2] else sold(cv,t)
    paste(cv,A['plq'],MID,316); T.caption(cv,t); paste(cv,T.b.A['awc'],MID,1735); return cv.convert('RGB')
def cover(out):
    cv=T.bgl(T.BGN[0]).filter(ImageFilter.GaussianBlur(22)); a=(cv.width-W)//2; c=(cv.height-H)//2; cv=cv.crop((a,c,a+W,c+H)).convert('RGBA'); cv.alpha_composite(A['night'])
    if ML:
        o=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(o); d.rounded_rectangle((90,734,990,748),6,fill=WHITE+(255,)); d.rounded_rectangle((MID-7,736,MID+7,1500),6,fill=WHITE+(255,)); cv.alpha_composite(o); [paste(cv,blur(n,700,8),x,1125) for n,x in (('panda',SX[0]),('sub_gold_126618ln',SX[1]))]; [paste(cv,A[f'sh{j}'],SX[j],600,1,1.02) for j in (0,1)]; paste(cv,A['ag'],SX[0],1125); paste(cv,A['ar'],SX[1],1125)
    else:
        [N.fire(cv,-x,0,r) for x,r in ((1.2,.6),(3.0,.75))]; paste(cv,A['rh'],MID,600); [paste(cv,N.A['dg'][k],MID+(i-1.5)*215,980) for i,k in enumerate('2027')]; l=box(920,300,(250,247,240,255),26); put(l,fit('NEVER BUY A WATCH',800,104,INK),105); put(l,fit('THAT LOSES MONEY',800,112,HOT),235); paste(cv,l,MID,1340)
    paste(cv,A['plq'],540,330); p=box(620,92,(12,28,21,255),24); put(p,fit('REAL WATCH DEALERS, DUBAI',550,54,WHITE,'SemiBold'),76); paste(cv,p,540,1590); cv.convert('RGB').save(out,quality=94)
def sfx(total,wav):
    SR=48000; n=int(SR*total); o=np.zeros(n); g=np.random.default_rng(3); tt=lambda d:np.arange(int(d*SR))/SR; nm=lambda x:x/np.abs(x).max()
    def band(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4),len(x))
    def add(x,t,v): i=max(0,int(t*SR)); x=x[:max(0,n-i)]; o[i:i+len(x)]+=x*v
    ns=lambda d:g.standard_normal(int(d*SR))
    def whoosh(t,v=.13,d=.35): a=tt(d); add(nm(band(ns(d),300,2600)*np.sin(np.pi*a/d)**2),t-d*.4,v)
    def pp(t,v=.16): a=tt(.12); add(np.sin(2*np.pi*np.cumsum(520+380*np.clip(a/.05,0,1))/SR)*np.exp(-a*38)*np.clip(a/.003,0,1),t,v)
    def ting(t,f=2350): a=tt(.45); add(nm((np.sin(2*np.pi*f*a)+.5*np.sin(2*np.pi*f*1.583*a))*np.exp(-a*12)),t,.11)
    def cash(t): ting(t,1900); ting(t+.09,2850)
    def down(t): a=tt(.55); add(np.sin(2*np.pi*np.cumsum(420-300*a/.55)/SR)*np.exp(-a*4)*np.clip(a/.01,0,1),t,.2)
    def stamp(t): a=tt(.6); add(np.tanh(2.2*np.sin(2*np.pi*np.cumsum(52+110*np.exp(-a*28))/SR)*np.exp(-a*11)),t,.5); a=tt(.12); add(nm(band(ns(.12),700,6000)*np.exp(-a*60)),t,.45)
    def tickup(t): [add(nm(band(ns(.03),1500,6000)*np.exp(-tt(.03)*130)),t+.6*(1-(1-k/9)**.5),.09) for k in range(9)]
    def key(t): a=tt(.04); add(nm(band(ns(.04),1200,5000)*np.exp(-a*110)),t,.16)
    def pen(t,d=.5): a=tt(d); add(nm(band(ns(d),1800,6500)*(.5+.5*np.sin(2*np.pi*9*a))),t,.06)
    [whoosh(x) for x in (REAL,GUI,CMT)]; [key(CMT+.35+i*.13) for i in range(5)]; [pp(x) for x in (CMT+1.05,at('and we will'),*[at(p) for _,_,p in A['gp']],at('for the first'))]
    if ML:
        whoosh(.12); ting(.3); stamp(at('versus')); [pp(at(x)) for x in ('We are real','We know what','and what loses')]
        for s in SW: whoosh(s[6]+.3); pp(s[6]+.5); (cash if s[5]>0 else down)(s[7]+.05); tickup(s[7])
    else:
        ting(.55); whoosh(at('Never')-.2); pen(at('Never')); pen(at('that loses')); pp(at('again')+.1); [whoosh(x) for x in T.ST]; stamp(at('boutique')+.35); stamp(at('drops')+.1); down(at('drops')); ting(at('loses value')); pp(at('in the market')); stamp(at('They did not'))
    o=np.tanh(o); f=wave.open(wav,'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((o*.85*32767).astype('<i2').tobytes()); f.close()
TMP=os.environ.get('TMPD','/tmp')+'/'
def chunk(a):
    i0,i1,p=a; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for i in range(i0,i1): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__=='__main__':
    out=sys.argv[1]
    if out=='cover': init(); cover(sys.argv[2]); sys.exit()
    if len(sys.argv)>2:
        init(); ts=[float(x) for x in sys.argv[2].split(',')]; o=Image.new('RGB',(330*6,587*math.ceil(len(ts)/6)))
        for i,x in enumerate(ts): o.paste(frame(x).resize((330,587)),(i%6*330,i//6*587))
        o.save(out,quality=90); sys.exit()
    n=round(TOTAL*FPS); K=16; st=math.ceil(n/K); init()
    with Pool(4) as p: ps=p.map(chunk,[(k*st,min(n,(k+1)*st),TMP+f'{R}_{k:02d}.mp4') for k in range(K)],1)
    open(TMP+R+'.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); sfx(TOTAL,TMP+R+'.wav'); V=os.environ.get('VOICE')
    au=['-i',V,'-filter_complex',f'[2:a]atempo={T.SP},apad[v];[1:a]volume=.45[s];[v][s]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.9:level=false[a]','-map','0:v','-map','[a]'] if V else ['-map','0:v','-map','1:a']
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+R+'.txt','-i',TMP+R+'.wav',*au,'-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',out],check=True); print('done',TOTAL)

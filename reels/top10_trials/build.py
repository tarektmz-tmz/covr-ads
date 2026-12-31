"""Top 10 reels rebuilt as TRIALS (Tarek 29 Dec): voice only, no avatar, no music. Look = make_money_reel v6. Order: hook, 2 watches, real dealers, guide, links-in-bio screen with 'The Rolex Guide' marked.
REEL=<name> python3 build.py OUT.mp4 [t1,t2 -> stills sheet]   |   REEL=<name> python3 build.py cover OUT.jpg      (reels are described in reels.py)"""
import sys, os, re, math, json, subprocess, importlib.util
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter, ImageChops
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; LV=HERE+'../lost_value_reel/'; sys.path.insert(0,LV); sys.path.insert(0,HERE)
sp=importlib.util.spec_from_file_location('lv',LV+'build.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
from reels import REELS, BGS
NAME=os.environ['REEL']; C=REELS[NAME]; D=HERE+NAME+'/'
W,H,FPS=1080,1920,30; MID=W/2; OFF=.12; SP=float(os.environ.get('SP','1.10')); words=[dict(w=x['w'],s=(x['s']-OFF)/SP,e=(x['e']-OFF)/SP) for x in json.load(open(D+'words.json'))]; TOTAL=round(words[-1]['e']+float(os.environ.get('TAIL','.25')),2)   # Tarek 31 Dec: no pause at the end, cut right after the last word
AF=os.environ.get('AF','volume=-1.0dB,alimiter=limit=0.9:level=false,apad')
cln=lambda x:re.sub(r"[^a-z0-9%']",'',x.lower())
def at(p):
    """'phrase' or 'phrase#2' (second time it is said)"""
    p,_,n=p.partition('#'); n=int(n or 1); p=[cln(x) for x in p.split()]
    for i in range(len(words)-len(p)+1):
        if all(cln(words[i+j]['w'])==p[j] for j in range(len(p))):
            n-=1
            if n==0: return words[i]['s']
    raise KeyError(NAME+': '+' '.join(p))
F,fit,txt,box,put,e,cl,back,paste=b.F,b.fit,b.txt,b.box,b.put,b.e,b.cl,b.back,b.paste
GREEN,WHITE,YEL,INK,GREY,RED=b.GREEN,b.WHITE,b.YEL,b.INK,b.GREY,b.RED; PALE=(214,236,224); GOLD=(163,126,44); WINE=(140,20,26)
MAIN=WINE if C.get('loss') else GREEN; MPALE=(248,220,220) if C.get('loss') else PALE; A={}; PAT=C.get('brand')=='patek'
if PAT: GREEN=MAIN=(18,38,74); PALE=MPALE=(206,218,240)
SC=C['scenes']; ST=[at(s['at'])-.05 for s in SC]; REAL=at(C.get('real') or C.get('bio') or 'We are real dealers')-.05; NOG=not C.get('guide'); GD=[(k,at(p)-.08) for k,p in C.get('guide',[])]; GUI=words[-1]['e']+.2 if NOG else GD[0][1]; LINK=1e9 if NOG else at(C['link'])-.1; TOTAL=round(TOTAL+(1.3 if NOG else 0),2)   # NOG: no guide (Patek reels), own ending
BIO=os.environ.get('BIO','1')=='1' and not NOG; LINK=(at(C['bio'])-.08+C.get('biod',0) if C.get('bio') else min(LINK,TOTAL-3.8)) if BIO else LINK; NOLAP=BIO and GUI>=LINK-.5; GUI=min(GUI,LINK) if BIO else GUI; GUI=LINK if NOLAP else GUI; REAL=min(REAL,GUI)   # BIO (31 Dec): profile -> links -> guide page, see biolink.py
BGT=[0]+ST+[REAL,GUI]+([] if NOG else [LINK]); BGN=[BGS[(C['bg']+i)%6] for i in range(len(BGT))]; BGN=C.get('bgn') or BGN; HERO=C.get('hero') or [w[0] for s in SC for w in s.get('w',[])]
def src(n):
    p=D+n+'.png' if os.path.exists(D+n+'.png') else HERE+f'../make_money_reel/img/{n}.png'; p=p if os.path.exists(p) else HERE+f'dd/{n}.png'; p=p if os.path.exists(p) else HERE+f'../assets/retail-reel/{n}.png'; im=Image.open(p).convert('RGBA'); return im.crop(im.getchannel('A').getbbox())
def cut(n,h):
    im=src(n); im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS); p=60; o=Image.new('RGBA',(im.width+2*p,h+2*p)); a=Image.new('L',o.size,0); a.paste(im.getchannel('A').point(lambda v:int(v*.55)),(p+10,p+20)); o.putalpha(a.filter(ImageFilter.GaussianBlur(16))); o.alpha_composite(im,(p,p)); return o
def pill(t,bg,fg,s=62,h=108,w=820): x=fit(t,w,s,fg); c=box(x.width+80,h,bg+(255,),28); put(c,x,c.height/2); return c
def safe(p):
    try: return at(p)
    except KeyError: return 1e9
def head(l1,l2,col=None):
    c=box(920,350,(col or MAIN)+(255,),34); put(c,fit(l1,820,112,WHITE),120); y=box(820,150,YEL+(255,),20,pad=0); put(y,fit(l2,760,128,INK),75); put(c,y,275); return c
def card(kind,small,big):
    w=780 if kind=='C' else 435; c=box(w,165,WHITE,26); col=GREEN if kind in 'LG' else RED; col=MAIN if kind=='C' else col; put(c,fit(small,w-50,36,GREY if kind!='C' else col,'SemiBold'),66); put(c,fit(big,w-50,90,INK if kind=='L' else col),138); return c
def tick(t,bg,fg):
    c=box(920,190,bg+(255,),30); d=ImageDraw.Draw(c); x,y=130,125; d.ellipse((x-50,y-50,x+50,y+50),fill=WHITE if bg==RED else YEL if bg!=YEL else GREEN)
    if bg==RED: d.line((x-20,y-20,x+20,y+20),fill=RED,width=13); d.line((x-20,y+20,x+20,y-20),fill=RED,width=13)
    else: d.line((x-23,y+2,x-6,y+20,x+26,y-19),fill=INK if bg!=YEL else WHITE,width=13,joint='curve')
    put(c,fit(t,680,96,fg),c.height/2,560); return c
def plane(n,col):
    p=Image.new('L',(400,400)); g=ImageDraw.Draw(p); g.rounded_rectangle((40,180,360,220),20,fill=255); [g.polygon(q,fill=255) for q in ([(360,185),(395,200),(360,215)],[(230,190),(150,40),(120,40),(170,190)],[(230,210),(150,360),(120,360),(170,210)],[(80,190),(40,120),(20,120),(45,190)],[(80,210),(40,280),(20,280),(45,210)])]
    o=Image.new('RGBA',(400,400),col+(255,)); o.putalpha(p); return o.resize((n,n),Image.LANCZOS)
def boarding(code,city,shop):
    c=box(900,640,WHITE,40); d=ImageDraw.Draw(c); d.rounded_rectangle((30,30,930,150),40,fill=GREEN); d.rectangle((30,100,930,150),fill=GREEN); c.alpha_composite(txt('BOARDING PASS',F(56),WHITE),(80,68)); c.alpha_composite(plane(90,YEL),(800,45))
    x=txt(code,F(190),INK); c.alpha_composite(x,(80,190)); c.alpha_composite(fit(city,480,54,GREY,'SemiBold'),(110+x.width,265))
    for i in range(60,900,36): d.line((i,400,i+18,400),fill=(190,190,186),width=5)
    for x in (30,930): d.ellipse((x-26,374,x+26,426),fill=(120,120,110))
    put(c,txt('LOOK FOR',F(48,'SemiBold'),GREY),455); y=box(800,140,YEL+(255,),22,pad=0); put(y,fit(shop,740,96,INK),70); put(c,y,570); return c
PCROP={'patek_01_salon':(388,620,1080,1850),'patek_02_entrance':(130,340,951,1800),'patek_03_storefront':(250,620,830,1650)}
def bgl(n):
    if n not in PCROP: return b.bgload(n)
    im=Image.open(HERE+f'../backgrounds/patek/{n}.jpg').convert('RGB').crop(PCROP[n]); k=max(W*1.08/im.width,H*1.08/im.height)   # big shop signs cropped out: only one logo
    return im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
def plaque(w=215):
    if not PAT: return b.plaque(w)
    lg=Image.open(D+'patek_sign.png'); lg=lg.resize((round(w*2.1),round(lg.height*w*2.1/lg.width)),Image.LANCZOS); c=box(lg.width+70,lg.height+56,WHITE,20); put(c,lg,c.height/2); return c
# 30 Dec (Tarek): the guide part shows the video from the sales page (members' area walkthrough). GV=1 (default) laptop, GV=0 the old phone screens
GV=os.environ.get('GV','1')=='1'; GVURL='https://cdn.shopify.com/videos/c/vp/e39a98ffca0c4bf39fd86147725d597a/e39a98ffca0c4bf39fd86147725d597a.HD-720p-1.6Mbps-107087610.mp4'; GVD=os.environ.get('TMPD','/tmp')+'/guide_sales/'; SW,SH=940,650
def gvideo():
    """frames of the sales page video, without the side menu and the top bar"""
    if os.path.exists(GVD+'ok'): return
    os.makedirs(GVD,exist_ok=True); subprocess.run(['curl','-sfL',GVURL,'-o',GVD+'v.mp4'],check=True); subprocess.run(['ffmpeg','-v','error','-y','-t','16','-i',GVD+'v.mp4','-vf',f'crop=954:660:196:58,scale={SW}:{SH}:flags=lanczos,fps=30','-q:v','2',GVD+'%04d.jpg'],check=True); open(GVD+'ok','w').close()
def laptop(t):
    n=max(1,min(480,1+int((C.get('gv0',0)+t*C.get('gvs',1))*30))); c=A['lap'].copy(); c.paste(Image.open(GVD+f'{n:04d}.jpg'),(70,40),A['lapm']); return c
def lapinit():
    c=Image.new('RGBA',(SW+140,SH+150)); sh=Image.new('L',c.size); ImageDraw.Draw(sh).rounded_rectangle((44,30,SW+96,SH+110),30,fill=150); c.putalpha(sh.filter(ImageFilter.GaussianBlur(14))); d=ImageDraw.Draw(c)
    d.rounded_rectangle((50,20,SW+90,SH+66),28,fill=(18,18,20,255),outline=(92,94,98,255),width=3); d.rounded_rectangle((8,SH+62,SW+132,SH+98),18,fill=(196,199,203,255)); d.rectangle((8,SH+62,SW+132,SH+76),fill=(222,224,227,255)); d.rounded_rectangle((SW/2-20,SH+62,SW/2+160,SH+76),7,fill=(160,163,168,255))
    m=Image.new('L',(SW,SH)); ImageDraw.Draw(m).rounded_rectangle((0,0,SW-1,SH-1),10,fill=255); A['lap'],A['lapm']=c,m
    p=box(920,150,b.GREEN+(255,),28); put(p,fit('THE ROLEX BUYING GUIDE',840,92,WHITE),p.height/2); A['gt']=p
def init():
    if GV: gvideo(); lapinit()
    b.init(); A['bg']={n:bgl(n) for n in set(BGN)}; A['plq']=plaque()
    for i,s in enumerate(SC):
        for v in s.get('w',[]):
            A['L'+v[0]]=cut(v[0],670 if not s.get('ev') else 625); k=len(s['w']); A['S'+v[0]]=cut(v[0],{1:650,2:620,3:540}[k])
            if v[1]: l=fit(v[1],780,58,WHITE); q=box(l.width+90,96,GREEN+(255,),26); put(q,l,q.height/2); A['T'+v[0]]=q
        n=box(900,150,MAIN+(255,),28); g=txt(str(len(SC)-i if C.get('count') else i+1),F(100),YEL); one=len(SC)==1 or bool(C.get('nonum')); one or n.alpha_composite(g,(75,(n.height-g.height)//2)); put(n,fit(s['name'],660,78,WHITE),82,480 if one else 540); put(n,fit(s['sub'],660,38,MPALE,'SemiBold'),146,480 if one else 540); A[f'N{i}']=n
        if 'pass' in s: A[f'B{i}']=boarding(*s['pass'])
        for j,v in enumerate(s.get('ev',[])): A[f'E{i}{j}']=pill(v[2],{'P':RED,'U':GREEN,'Y':YEL}[v[0]],INK if v[0]=='Y' else WHITE,80,126) if v[0] in 'PUY' else card(*([v[0]]+v[2:]))
        for j,(m,_) in enumerate(s.get('why',[])): A[f'W{i}{j}']=tick(m,RED if 'LOSE' in m else GREEN if j==0 else YEL,WHITE if j==0 or 'LOSE' in m else INK).resize((784,200),Image.LANCZOS)
    for n in set(HERO):   # black shapes: nothing given away
        k=src(n).getchannel('A'); k=k.resize((round(k.width*670/k.height),670)); gl=Image.new('L',(k.width+120,790)); gl.paste(k,(60,60)); z=Image.new('RGBA',gl.size,YEL+(255,)); z.putalpha(gl.filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*.55)))
        bk=Image.new('RGBA',z.size,((40,8,10) if C.get('loss') else (9,20,16))+(255,)); bk.putalpha(gl); z.alpha_composite(bk); qm=txt('?',F(300),YEL); z.alpha_composite(qm,((z.width-qm.width)//2,(790-qm.height)//2)); A['M'+n]=z
    A['hook']=head(*C['hook']); A['h']=[pill(t,WHITE,MAIN) for _,t in C['pills']]; A['link']=head(*C['cta'],col=MAIN if NOG else b.GREEN)
    if NOG: A['endp']=pill(C['endpill'],WHITE,MAIN,70,120)
    c=box(920,350,WHITE,34); put(c,fit('WE ARE REAL DEALERS',830,130,GREEN),150); put(c,txt('IN THE MARKET, IN DUBAI',F(50,'SemiBold'),GREY),290); A['real']=c
    A['k1']=tick('WE KNOW WHAT SELLS',GREEN,WHITE); A['k2']=tick('WHAT MAKES MONEY',YEL,INK)
    # links in bio: his own profile links screen
    PW=880; r=[Image.open(HERE+f'row{i}.png') for i in (1,2,3)]; rw=PW-56; r=[x.resize((rw,round(x.height*rw/x.width)),Image.LANCZOS) for x in r]; t=Image.open(HERE+'links_top.png').convert('RGB'); t=t.resize((PW,round(t.height*PW/t.width)),Image.LANCZOS); rh=r[0].height; ph=t.height+3*(rh+18)+34
    c=box(PW,ph,(12,15,19,255),44,(70,74,80)); m=Image.new('L',t.size); ImageDraw.Draw(m).rounded_rectangle((5,5,PW-6,ph),40,fill=255); c.paste(t,(30,30),m)
    for i in (0,1): x=r[i].copy(); x.putalpha(x.getchannel('A').point(lambda v:int(v*.5))); c.alpha_composite(x,(58,30+t.height+14+i*(rh+18)))
    A['panel']=c; A['rowy']=30+t.height+14+2*(rh+18)+rh/2-c.height/2
    x=r[2].resize((round(rw*1.1),round(rh*1.1)),Image.LANCZOS); p=40; o=Image.new('RGBA',(x.width+2*p,x.height+2*p)); g=Image.new('L',o.size); ImageDraw.Draw(g).rounded_rectangle((p-12,p-12,p+x.width+11,p+x.height+11),42,fill=255); o=Image.new('RGBA',o.size,YEL+(255,)); o.putalpha(g.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.8))); y=Image.new('RGBA',o.size,YEL+(255,)); y.putalpha(g); o.alpha_composite(y); o.alpha_composite(x,(p,p)); A['row']=o
    h=Image.new('RGBA',(520,520)); d=ImageDraw.Draw(h); ol=lambda f,g,k: (d.rounded_rectangle((200-k,60-k,280+k,360+k),40+k,fill=f),d.rounded_rectangle((270-k,220-k,345+k,380+k),36+k,fill=f),d.rounded_rectangle((335-k,240-k,405+k,390+k),34+k,fill=f),d.rounded_rectangle((200-k,300-k,405+k,480+k),70+k,fill=f),d.polygon([(110-k,290),(150,262-k),(230,350),(230,440+k)],fill=f))
    ol(INK+(255,),0,12); ol(WHITE+(255,),0,0); d.line((274,250,274,330),fill=(170,170,170),width=5); d.line((340,262,340,335),fill=(170,170,170),width=5); A['hand']=h.resize((250,250),Image.LANCZOS)
    A['biop']=pill('THE ROLEX GUIDE: LINK IN BIO',YEL,INK,84,130)
    A['taph']=pill('TAP "THE ROLEX GUIDE"',YEL,INK,76,120)
    if NAME=='pepsi_bezel': pepinit()
# ---- pepsi: the real bezel turns on our store photo
def pepinit():
    im=Image.open(HERE+'../pepsi_1954/pepsi.png').convert('RGBA'); A['pep']=im; cx,cy=463.8,744.5; m=Image.new('L',im.size); d=ImageDraw.Draw(m); d.ellipse((cx-443,cy-443,cx+443,cy+443),fill=255); d.ellipse((cx-348,cy-348,cx+348,cy+348),fill=0); r=im.copy(); r.putalpha(ImageChops.darker(m.filter(ImageFilter.GaussianBlur(.8)),im.getchannel('A'))); A['ring']=r
    R,G,B,_=im.split(); red=ImageChops.darker(R.point(lambda v:255*(v>120)),ImageChops.darker(G.point(lambda v:255*(v<75)),B.point(lambda v:255*(v<90)))); c=Image.new('L',im.size); ImageDraw.Draw(c).ellipse((cx-325,cy-325,cx+325,cy+325),fill=255); g=ImageChops.darker(red,c).filter(ImageFilter.MaxFilter(9)); z=Image.new('RGBA',im.size,(255,50,40,255)); z.putalpha(g.filter(ImageFilter.GaussianBlur(10))); A['glow']=z; z=Image.new('RGBA',im.size,(255,30,30,255)); z.putalpha(g.filter(ImageFilter.GaussianBlur(1))); A['redh']=z
    f=Image.new('L',(1,960)); [f.putpixel((0,y),int(255*min(1,y/110,(959-y)/110))) for y in range(960)]; A['fade']=f.resize((im.width,960))
CK=at('five clicks')+.05 if NAME=='pepsi_bezel' else 0
def pep(t):
    cx,cy=463.8,744.5; im=A['pep'].copy(); a=60*math.sin(math.pi*cl((t-.1)/2.6)) if t<2.75 else 0
    for i in range(5): a+=15*e((t-CK-i*.3)/.14)
    im.alpha_composite(A['ring'].rotate(a,Image.BICUBIC,center=(cx,cy)) if abs(a)>.01 else A['ring']); s2=at('This red hand'); s3=at('Say you'); s5=at('The red hand')
    if s2-.05<t<s3 or t>s5-.05:
        k=.6+.4*math.sin(t*7); g=A['glow'].copy(); g.putalpha(g.getchannel('A').point(lambda v:int(v*k))); im.alpha_composite(g); im.alpha_composite(A['redh'])
    o=at('goes around')
    if o<=t<at('Red half'):
        q=e((t-o)/1.3); ov=Image.new('RGBA',im.size); ImageDraw.Draw(ov).arc((cx-338,cy-338,cx+338,cy+338),63,63+360*q,fill=(255,60,50,235),width=16); im.alpha_composite(ov)
    for p,col,a0,a1 in (('Red half',(255,70,60),0,180),('blue half',(90,150,255),180,360)):
        t0=at(p); t1=at('blue half') if p=='Red half' else s3-.1
        if t0<=t<t1: ov=Image.new('RGBA',im.size); d=ImageDraw.Draw(ov); [d.arc((cx-r,cy-r,cx+r,cy+r),a0,a1,fill=YEL+(255,),width=12) for r in (352,446)]; im.alpha_composite(ov)
    if t>s5: # tip of the red hand reads 15
        th=math.radians(153.5); x,y=cx+396*math.sin(th),cy-396*math.cos(th); r=62+5*math.sin(t*6); ov=Image.new('RGBA',im.size); ImageDraw.Draw(ov).ellipse((x-r,y-r,x+r,y+r),outline=YEL+(255,),width=11); im.alpha_composite(ov)
    c=im.crop((0,264,im.width,1224)); c.putalpha(ImageChops.multiply(c.getchannel('A'),A['fade'])); return c.resize((round(c.width*.86),round(c.height*.86)),Image.BILINEAR)

def bg(t):
    i=max(j for j,s in enumerate(BGT) if t>=s or j==0); e1=(BGT+[TOTAL])[i+1]; im=A['bg'][BGN[i]]; z=1+.06*cl((t-BGT[i])/(e1-BGT[i])); cw,ch=W*1.06/z,H*1.06/z; x,y=(im.width-cw)/2,(im.height-ch)/2
    return im.resize((W,H),Image.BILINEAR,box=(x,y,x+cw,y+ch))
CUTS=BGT+[at(v[2]) for s in SC for v in s.get('w',[]) if v[2]]; G=[]
for i,w in enumerate(words):
    if G and len(G[-1])<3 and w['s']-words[i-1]['e']<.24 and not any(words[i-1]['s']<x-.02<=w['s']+.12 for x in CUTS) and len(' '.join(words[j]['w'] for j in G[-1]+[i]))<=20 and words[i-1]['w'][-1] not in '.?': G[-1].append(i)
    else: G.append([i])
def caption(cv,t):
    g=[g for g in G if words[g[0]]['s']-.03<=max(t,.3)]
    if not g or t>words[g[-1][-1]]['e']+.3: return
    g=g[-1]; ims=[txt(words[j]['w'].strip('.,?:').upper(),F(80),YEL if words[j]['s']-.03<=t and (j==g[-1] or t<words[j+1]['s']-.03) else WHITE,7) for j in g]; w=sum(i.width for i in ims)+16*(len(ims)-1); z=min(1,960/w); x=(W-w*z)/2
    for im in ims: paste(cv,im,x+im.width*z/2,1590,1,z); x+=(im.width+16)*z
def hookbg(cv,t):
    s=.62; n=len(HERO); i=int((t+.3)/s); d=(t+.3)%s
    for k,x,q in ((HERO[(i-1)%n],1-e(d/.22),0),(HERO[i%n],e(d/.22),1)):
        if x>0: paste(cv,A['M'+k],MID+(1-x)*700*(1 if q else -1),1200,x,.92+.08*x)
def scene(cv,t,i,s1):
    s=SC[i]; d=t-ST[i]
    if s.get('mystery'):
        hookbg(cv,t);
        for j,v in enumerate(s['ev']):
            a=t-at(v[1])+.08
            if a>0: paste(cv,A[f'E{i}{j}'],MID,540+j*190,e(a/.15),.8+.2*back(a/.28))
        return
    paste(cv,A[f'N{i}'],MID-(1-e(d/.3))*900,490); ev=s.get('ev',[])
    if 'pass' in s: q=e((d-.1)/.35); paste(cv,A[f'B{i}'],MID,970+(1-q)*220+5*math.sin(d*2),q)
    vs=s.get('w',[]); k=len(vs)
    if s.get('art'): OWN.art(cv,s['art'],t,d)
    if ev and vs and not s.get('all'): q=e((d-.12)/.3); paste(cv,A['L'+vs[0][0]],MID,903+math.sin(d*2)*4,q,min(1.02,.96+.008*d))
    elif vs:
        cur=[v for v in vs if t>=at(v[2])-.08]; X=safe(s['all'])-.05; w=W/k*.93
        if t>=X or not cur:
            for j,v in enumerate(vs): q=e(((t-X-.06*j)/.25) if t>=X else ((d-.2-.12*j)/.35)); paste(cv,A['S'+v[0]],MID+(j-(k-1)/2)*w,(890 if t>=X else 960+(1-q)*200)+6*math.sin(t*2.5+j),q*(1 if t>=X else 1-cl((t-at(vs[0][2])+.18)/.1)))
            for j,(m,a) in enumerate(s['why']):
                a=t-at(a)+.1
                if t>=X and a>0: paste(cv,A[f'W{i}{j}'],MID,1282+j*150,e(a/.18),.8+.2*back(a/.28))
        else: v=cur[-1]; a=t-at(v[2])+.08; paste(cv,A['L'+v[0]],MID,922+math.sin(a*2)*4,e(a/.3),1.15-.15*e(a/.3)+.012*a); paste(cv,A['T'+v[0]],MID,1330,e((a-.1)/.2))
    P=[j for j,v in enumerate(ev) if v[0] in 'PUY' and t>=at(v[1])-.08]
    for j,v in enumerate(ev):
        a=t-at(v[1])+.08
        if a<=0: continue
        if v[0] in 'PUY':
            if j==P[-1]: paste(cv,A[f'E{i}{j}'],MID,1455,e(a/.12),.8+.2*back(a/.28))
        else: paste(cv,A[f'E{i}{j}'],{'L':MID-235,'R':MID+235,'G':MID+235,'C':MID}[v[0]],1312+(1-e(a/.2))*60,e(a/.2))
def pepscene(cv,t,i):
    s=[at('Say you'),at('Tokyo is five'),CK,at('The red hand'),at('This is one')]
    if t<1.4 or t<at('This red hand')-.1: paste(cv,A['hook'],MID,560,1,.95+.05*back(t/.3+.5))
    else: paste(cv,A['N0'],MID-(1-e((t-at('This red hand')+.1)/.3))*900,490)
    paste(cv,pep(t),MID+45,985 if t>=at('This red hand')-.1 else 1135,1); f=lambda k,a,y=1440: paste(cv,A[k],MID,y,e(a/.15),.8+.2*back(a/.28))
    for k,p,q in A['pp']:
        a=t-at(p)+.05
        if a>0 and t<(at(q) if q else 99): f(k,a)
    if s[2]<=t<s[3]-.1: n=min(5,1+int((t-s[2])/.3)); f(f'ck{n}',max(.02,(t-s[2])-(n-1)*.3+.05))
def frame(t):
    cv=bg(t).convert('RGBA')
    if NAME=='pepsi_bezel' and t<REAL: pepscene(cv,t,0)
    elif C.get('own') and t<REAL: OWN.scene(cv,t)
    elif t<ST[0]:
        hookbg(cv,t); paste(cv,A['hook'],MID,560,1,.95+.05*back(t/.3+.5)); hs=[at(p)-.05 for p,_ in C['pills']]; hs[0]=0
        for a0,a1,p in zip(hs,hs[1:]+[ST[0]],A['h']):
            if a0<=t<a1: paste(cv,p,MID,800,e((t-a0+.05)/.2),.85+.15*back((t-a0+.03)/.25))
    elif t<REAL: i=max(j for j,s in enumerate(ST) if t>=s); scene(cv,t,i,(ST+[REAL])[i+1])
    elif t<GUI:
        d=t-REAL; paste(cv,A['real'],MID,620,e(d/.2),.85+.15*back(d/.28))
        if PAT: [paste(cv,A['S'+n],MID+x,1130+(1-e((d-.1*j)/.35))*250,e((d-.1*j)/.35),z) for j,(n,x,z) in enumerate((('n5990',-300,.95),('n5740',300,.95),('n5711',0,1.12)))]
        for k,y,a in (('k1',960,safe('what sells')),('k2',1200,safe('what makes'))): paste(cv,A[k],MID-(1-e((t-a+.05)/.25))*700,y,e((t-a+.05)/.25))
    S=b.screens
    if NOG and t>=GUI:
        d=t-GUI; paste(cv,A['link'],MID,600,e(d/.2),.85+.15*back(d/.28)); [paste(cv,A['S'+n],MID+x,1120+(1-e((d-.08*j)/.35))*200+5*math.sin(d*2+j),e((d-.08*j)/.35),z) for j,(n,x,z) in enumerate((('n5712',-300,.95),('n5726',300,.95),('n5711',0,1.12)))]; paste(cv,A['endp'],MID,1530,e((d-.5)/.2),(.8+.2*back((d-.5)/.28))*(1+.02*math.sin(d*6)))
    if GV and not NOG and not NOLAP and GUI<=t<LINK+.25:
        d=t-GUI; q=e(d/.35); z=e((t-LINK)/.35); paste(cv,A['gt'],MID-(1-q)*900-z*900,530,q*(1-z)); paste(cv,laptop(d),MID+(1-q)*900-z*900,1035,q*(1-z),.9)
    for j,(k,a0) in enumerate([] if GV else GD):
        a1=(GD+[('',LINK)])[j+1][1]
        if a0<=t<a1+(.25 if j<len(GD)-1 else 0):
            q=e((t-a0)/.35); z=e((t-a1)/.35); u=t-a0; im=b.A['g1'] if k=='page' else b.A['phone']({'verdict':lambda:S.verdict(u,.35,min(1.4,(a1-a0)*.5)),'winners':lambda:S.winners(u),'losers':lambda:S.losers(u),'lists':lambda:S.lists(u)}[k](),0); paste(cv,im,MID+(1-q)*900-z*900,945,q*(1-z))
    if BIO and t>=LINK:
        import biolink; d=t-LINK; q=e(d/.3); x=biolink.phone(d,TOTAL-LINK); paste(cv,x,MID,990+(1-q)*260,q); paste(cv,A['biop'],MID,370,e(d/.2),.85+.15*back(d/.28))
    elif t>=LINK:
        d=t-LINK; paste(cv,A['link'],MID,605,e(d/.2),.85+.15*back(d/.28)); q=e((d-.12)/.35); y=1135+(1-q)*200; paste(cv,A['panel'],MID,y,q); u=d-.55
        if u>0:
            pr=max(0,1-abs(((u-.75)%1.5)-.0)/.16) if u>.75 else 0; pr=max(pr,max(0,1-abs(((u-.75)%1.5)-1.5)/.16) if u>.75 else 0); paste(cv,A['row'],MID,y+A['rowy'],e(u/.2),(.88+.12*back(u/.3))*(1-.035*pr)); q=e((u-.25)/.4)
            if pr>0: o=Image.new('RGBA',(300,300)); r=60+80*(1-pr); ImageDraw.Draw(o).ellipse((150-r,150-r,150+r,150+r),outline=YEL+(int(230*pr),),width=10); paste(cv,o,MID+225,y+A['rowy']+5)
            paste(cv,A['hand'],MID+235+(1-q)*200,y+A['rowy']+78+(1-q)*200-12*pr,q)
    if not (BIO and t>=LINK): paste(cv,A['plq'] if t<GUI or NOG else b.A['plq'],MID,290 if t<ST[0] else 316)
    caption(cv,t); paste(cv,b.A['awc'],MID,1735); return cv.convert('RGB')
def cover(out):
    if C.get('own'): return OWN.cover(out)
    cv=bgl(BGN[0]).filter(ImageFilter.GaussianBlur(26)); a=(cv.width-W)//2; c=(cv.height-H)//2; cv=cv.crop((a,c,a+W,c+H)).convert('RGBA'); sh=Image.new('L',(1,H)); [sh.putpixel((0,y),int(150*min(1,max(0,(y-1250)/420)))) for y in range(H)]; k=Image.new('RGBA',(W,H),((60,6,10) if C.get('loss') else (8,16,36) if PAT else (4,40,26))+(255,)); k.putalpha(sh.resize((W,H))); cv.alpha_composite(k)
    L=C.get('cover') or HERO; L=(L*3)[:3]; P=((L[1],250,1170,690,13),(L[2],830,1170,690,-13),(L[0],540,1150,830,0)) if len(set(L))>2 else ((L[0],330,1160,790,8),(L[1],750,1160,790,-8))
    for n,x,y,h,r in P: paste(cv,cut(n,h).rotate(r,Image.BICUBIC,expand=True).convert('RGBa').filter(ImageFilter.GaussianBlur(5)).convert('RGBA'),x,y,.84)
    paste(cv,plaque(230),540,330); paste(cv,A['hook'],540,610); paste(cv,txt('?',F(430),YEL,14),540,1150); p=box(620,92,(12,18,34,255) if PAT else (12,28,21,255),24); put(p,fit('REAL WATCH DEALERS, DUBAI',550,54,WHITE,'SemiBold'),76); paste(cv,p,540,1600); cv.convert('RGB').save(out,quality=94)
_i=init
def init():
    _i()
    if NAME=='pepsi_bezel':
        A['pp']=[]
        for j,(tx,p,q,c) in enumerate(C['pep']): A[f'pp{j}']=pill(tx,c,INK if c==YEL else WHITE,72,120); A['pp'].append((f'pp{j}',p,q))
        for n in range(1,6): A[f'ck{n}']=pill(f'CLICK {n}  =  +{n} HOUR'+('S' if n>1 else ''),YEL,INK,72,120)
if C.get('own') or any(s.get('art') for s in SC):
    import own as OWN; OWN.setup(sys.modules[__name__]); _j=init
    def init(): _j(); OWN.init()
TMP=os.environ.get('TMPD','/tmp')+'/'
def chunk(a):
    i0,i1,p=a; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for i in range(i0,i1): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__=='__main__':
    if sys.argv[1]=='cover': init(); cover(sys.argv[2]); sys.exit()
    if len(sys.argv)>2:
        init(); ts=[float(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else [TOTAL*(i+.5)/int(sys.argv[2]) for i in range(int(sys.argv[2]))]; fs=[frame(x).resize((300,533)) for x in ts]; n=6; o=Image.new('RGB',(300*n,533*math.ceil(len(fs)/n)))
        for i,f in enumerate(fs): o.paste(f,(i%n*300,i//n*533))
        o.save(sys.argv[1],quality=90); sys.exit()
    n=round(TOTAL*FPS); K=16; st=math.ceil(n/K)
    with Pool(4,initializer=init) as p: ps=p.map(chunk,[(k*st,min(n,(k+1)*st),TMP+f'{NAME}_{k:02d}.mp4') for k in range(K)],1)
    open(TMP+NAME+'.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); BIO and __import__('biolink').taps(TMP+NAME+'_tap.wav',TOTAL,LINK,TOTAL-LINK); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+NAME+'.txt','-i',D+'voice.wav',*(['-i',TMP+NAME+'_tap.wav'] if BIO else []),'-c:v','copy','-filter_complex',f'[1:a]atempo={SP},'+AF+('[v];[2:a]aformat=sample_rates=48000[s];[v][s]amix=2:duration=first:normalize=0[a]' if BIO else '[a]'),'-map','0:v','-map','[a]','-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',sys.argv[1]],check=True); print('done',NAME,TOTAL)

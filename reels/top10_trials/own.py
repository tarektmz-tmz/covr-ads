"""Own scenes for sub_bezel (the real bezel and minute hand of our store photo move) and dealer4 (card, set, dials, invoice)."""
import math,os
from PIL import Image,ImageDraw,ImageFilter,ImageChops
def setup(m): globals()['T']=m
HX,HY=468,757; CX,CY=467,759; Q={}
def poly(size,pts,r=.7):
    m=Image.new('L',(size[0]*2,size[1]*2)); ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in pts],fill=255); return m.resize(size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(r))
def init():
    if T.C.get('own'): initsub()
    else: initart()
def initsub():
    im=Image.open(T.D+'sub.png').convert('RGBA'); S=im.size; al=im.getchannel('A')
    hand=im.copy(); hand.putalpha(poly(S,[(727,627),(664,640),(500,723),(482,740),(470,757),(486,756),(513,753),(686,665),(702,651)],.6)); Q['hand']=hand
    top=im.copy(); m=Image.new('L',S); d=ImageDraw.Draw(m); d.ellipse((HX-18,HY-18,HX+18,HY+18),fill=255); d.line((478,652,438,1056),fill=255,width=6); d.ellipse((467,642,490,666),fill=255); d.ellipse((452-15,923-15,452+15,923+15),fill=255); top.putalpha(m.filter(ImageFilter.GaussianBlur(.7))); Q['top']=top
    base=im.copy(); rot=im.rotate(180,Image.BICUBIC,center=(HX,HY)); f=poly(S,[(732,622),(700,624),(655,636),(580,676),(495,718),(482,736),(484,768),(520,768),(613,717),(613,701),(627,686),(700,686),(735,640)],1.2); base.paste(rot,(0,0),f)
    base.alpha_composite(top); base.putalpha(al); Q['base']=base
    m=Image.new('L',S); d=ImageDraw.Draw(m); d.ellipse((CX-463,CY-463,CX+463,CY+463),fill=255); d.ellipse((CX-354,CY-354,CX+354,CY+354),fill=0); r=im.copy(); r.putalpha(ImageChops.darker(m.filter(ImageFilter.GaussianBlur(.8)),al)); Q['ring']=r
    f=Image.new('L',(1,980)); [f.putpixel((0,y),int(255*min(1,y/110,(979-y)/110))) for y in range(980)]; Q['fade']=f.resize((im.width,980)); Q['h']=T.head(*T.C['hook'])
    P=T.pill; Q['P']=[P(x,c,T.INK if c==T.YEL else T.WHITE,76,124) for x,c in (('IT ONLY TURNS ONE WAY',T.YEL),('IT CAN SAVE A LIFE',T.RED),('TRIANGLE TO THE MINUTE HAND',T.GREEN),('IT READS YOUR DIVE TIME',T.GREEN),('10 MINUTES',T.YEL),('20 MINUTES',T.YEL),('30 MINUTES',T.YEL),('WHY ONLY ONE WAY?',T.GREEN),('KNOCKED BY MISTAKE?',T.RED),('IT ONLY SHOWS MORE TIME',T.YEL),('YOU COME UP EARLY, NEVER LATE',T.GREEN),('HOLDS ITS VALUE',T.GREEN))]
    A=T.at; Q['T']=[A(x)-.05 for x in ('It only','And that','turn the triangle','Now the','Ten minutes','Twenty','Thirty','So why','If you knock','it can only','So you come','holds its')]
def clicks(t,a,b,n):   # bezel moves in clicks
    x=T.cl((t-a)/(b-a))*n; i=int(x); f=x-i; return (i+T.e(f/.45))/n if x<n else 1
def angles(t):
    """bezel angle (counter-clockwise, degrees) and minutes on the dial"""
    q=Q['T']; tz=T.at('turn the triangle')-.05; z=300
    if t<tz: a=72*clicks(t,.15,1.9,12) ; return a,10
    a=72+(z-72)*clicks(t,tz,tz+1.25,24); m=10
    for k in (4,5,6): m+=10*T.e((t-q[k])/.45)
    kn=T.at('knock it')-.05; a+=60*clicks(t,kn,kn+.5,8); return a,m
def watch(t):
    a,m=angles(t); im=Q['base'].copy(); im.alpha_composite(Q['ring'].rotate(a,Image.BICUBIC,center=(CX,CY)))
    h=Q['hand'].rotate(-(m-10)*6,Image.BICUBIC,center=(HX,HY)); sh=Image.new('RGBA',im.size,(0,0,0,255)); sh.putalpha(h.getchannel('A').filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.55)))
    im.paste(sh,(5,9),sh); im.alpha_composite(h); im.alpha_composite(Q['top']); q=Q['T']; ov=Image.new('RGBA',im.size); d=ImageDraw.Draw(ov); tri=-a-90; mh=m*6-90
    if t>=q[2]: # triangle marked
        x,y=CX+408*math.cos(math.radians(tri)),CY+408*math.sin(math.radians(tri)); r=64+5*math.sin(t*7); d.ellipse((x-r,y-r,x+r,y+r),outline=T.YEL+(255,),width=11)
    if t>=q[3]: # time under water = from the triangle to the minute hand
        s=(mh-tri)%360
        if 1<s<359: d.arc((CX-346,CY-346,CX+346,CY+346),tri,tri+s,fill=(T.RED if q[8]<=t<q[10] else T.YEL)+(255,),width=17)
    im.alpha_composite(ov); c=im.crop((0,268,im.width,1248)); c.putalpha(ImageChops.multiply(c.getchannel('A'),Q['fade'])); return c.resize((round(c.width*.9),round(c.height*.9)),Image.BILINEAR)
def scene(cv,t):
    c=watch(t); q=Q['T']; st=q[2]
    if t<st: T.paste(cv,Q['h'],T.MID,560,1,.95+.05*T.back(t/.3+.5)); y=1150
    else: T.paste(cv,T.A['N0'],T.MID-(1-T.e((t-st)/.3))*900,490); y=1150-150*T.e((t-st)/.3)
    T.paste(cv,c,T.MID+25,y,1)
    i=max([j for j,x in enumerate(q) if t>=x],default=-1)
    if i>=0: a=t-q[i]; T.paste(cv,Q['P'][i],T.MID,1465,T.e(a/.12),.8+.2*T.back(a/.28))
def cover(out):
    cv=T.bgl(T.BGN[0]).filter(ImageFilter.GaussianBlur(26)); a=(cv.width-T.W)//2; c=(cv.height-T.H)//2; cv=cv.crop((a,c,a+T.W,c+T.H)).convert('RGBA'); sh=Image.new('L',(1,T.H)); [sh.putpixel((0,y),int(150*min(1,max(0,(y-1250)/420)))) for y in range(T.H)]; k=Image.new('RGBA',(T.W,T.H),(4,40,26,255)); k.putalpha(sh.resize((T.W,T.H))); cv.alpha_composite(k)
    im=Q['base'].copy(); im.alpha_composite(Q['ring'].rotate(300,Image.BICUBIC,center=(CX,CY))); im.alpha_composite(Q['hand']); im.alpha_composite(Q['top']); c=im.crop((0,268,im.width,1248)); c.putalpha(ImageChops.multiply(c.getchannel('A'),Q['fade'])); T.paste(cv,c.resize((round(c.width*.9),round(c.height*.9)),Image.LANCZOS),T.MID+25,1170,1)
    ov=Image.new('RGBA',(T.W,T.H)); d=ImageDraw.Draw(ov); R=478; bx=(T.MID+3-R,1170+1-R,T.MID+3+R,1170+1+R); d.arc(bx,185,262,fill=T.YEL+(255,),width=26); th=math.radians(182); x,y=T.MID+3+(R-13)*math.cos(th),1171+(R-13)*math.sin(th); d.polygon([(x-46,y-22),(x+46,y-18),(x-4,y+52)],fill=T.YEL+(255,)); cv.alpha_composite(ov)
    T.paste(cv,T.plaque(230),540,330); T.paste(cv,Q['h'],540,610); p=T.box(620,92,(12,28,21,255),24); T.put(p,T.fit('REAL WATCH DEALERS, DUBAI',550,54,T.WHITE,'SemiBold'),76); T.paste(cv,p,540,1640); cv.convert('RGB').save(out,quality=94)
# ---- dealer4
def tickc(s,col): im=Image.new('RGBA',(s,s)); d=ImageDraw.Draw(im); d.ellipse((0,0,s-1,s-1),fill=col+(255,)); d.line((s*.27,s*.52,s*.44,s*.69,s*.75,s*.34),fill=(255,255,255,255),width=s//8,joint='curve'); return im
def initart():
    G,W_,Y,I,GR=T.GREEN,T.WHITE,T.YEL,T.INK,T.GREY; P=os.path.dirname(os.path.abspath(__file__))+'/dealer4/'
    for n in ('box','card_front','card_open','tag','booklet'):
        if os.path.exists(P+n+'.png'): Q[n]=Image.open(P+n+'.png').convert('RGBA')
    c=T.box(880,560,(0,84,50,255),44); d=ImageDraw.Draw(c); T.put(c,T.fit('WARRANTY CARD',780,96,W_),110)
    d.line((80,190,880,190),fill=(120,180,150,255),width=4)
    for k,(a,b) in enumerate((('MODEL','SUBMARINER DATE'),('SERIAL','')) ): y=250+k*84; x=T.txt(a,T.F(48,'SemiBold'),(170,214,192)); c.alpha_composite(x,(84,y-x.height//2)); (c.alpha_composite(T.txt(b,T.F(52),W_),(330,y-30)) if b else d.rounded_rectangle((336,y-24,800,y+24),10,fill=(20,60,42,255)))
    y=box=T.box(800,140,Y+(255,),20,pad=0); T.put(y,T.fit('DATE OF PURCHASE:  ?',730,80,I),70); T.put(c,y,480); Q['card']=c
    Q['set']=[]
    for t in ('BOX','BOOKLETS','WARRANTY CARD','TAGS'):
        c=T.box(860,165,W_,28); x=T.fit(t,560,92,I); c.alpha_composite(x,(90,(c.height-x.height)//2)); c.alpha_composite(tickc(104,G),(c.width-190,(c.height-104)//2)); Q['set'].append(c)
    Q['dials']=[]
    for n,l in (('djblue','BLUE'),('mint','MINT GREEN'),('wimb','WIMBLEDON')): im=T.cut(n,560); p=T.box(270,86,W_,20); T.put(p,T.fit(l,240,50,G),43+30); Q['dials'].append((im,p))
    c=T.box(800,800,(250,249,245,255),26); d=ImageDraw.Draw(c); x=T.txt('INVOICE',T.F(120),I); c.alpha_composite(x,(90,80)); d.line((90,230,770,230),fill=I,width=6); Q['inv']=c; Q['row']=[]
    for t in ('MODEL','SERIAL NUMBER','DATE'):
        r=Image.new('RGBA',(700,150)); x=T.txt(t,T.F(76),I); r.alpha_composite(x,(10,(150-x.height)//2)); r.alpha_composite(tickc(100,G),(580,25)); ImageDraw.Draw(r).line((0,146,700,146),fill=(200,200,195,255),width=4); Q['row'].append(r)
def art(cv,k,t,d):
    A=T.at; M=T.MID; e,back=T.e,T.back
    if k=='card':
        q=e(d/.35); w=t-A('the date on')+.05; z=1+.03*max(0,math.sin(w*6))*(1 if 0<w<2.4 else 0); T.paste(cv,Q['card'],M,960+(1-q)*260+5*math.sin(d*2),q,z)
    elif k=='set':
        T.paste(cv,T.A['Ssubdate'],M,900,0) if 0 else None
        for i,p in enumerate(('Box booklets','booklets warranty','warranty card and','tags Three')): a=t-A(p)+.08; T.paste(cv,Q['set'][i],M-(1-e(a/.25))*300,700+i*205,e(a/.18),.85+.15*back(a/.28)) if a>0 else None
    elif k=='dials':
        for i,(im,p) in enumerate(Q['dials']): q=e((d-.12*i)/.35); x=M+(i-1)*318; T.paste(cv,im,x,900+(1-q)*220+5*math.sin(t*2.5+i),q); T.paste(cv,p,x,1262,e((d-.35-.12*i)/.2))
    elif k=='invoice':
        q=e(d/.35); T.paste(cv,Q['inv'],M,985+(1-q)*260,q)
        for i,p in enumerate(('the model the','the serial number','the date If')): a=t-A(p)+.05; T.paste(cv,Q['row'][i],M,985-130+i*165,e(a/.18),.85+.15*back(a/.28)) if a>0 else None

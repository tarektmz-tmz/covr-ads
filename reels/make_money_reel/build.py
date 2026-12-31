"""'6 Rolex watches that make you money' (Tarek 29 Dec, v6, script confirmed by him): rebuild of the 433K-view reel. Hook without watches, 'we are real dealers' (never 'former Rolex employee' here),
advice style: 'if you are going for a Daytona, go for...' (prices on screen only), the guide, 4 locked, 'join the guide'. New full voice, 1 credit (words.json + voice.wav). No music.
python3 build.py OUT.mp4 [t1,t2 -> stills sheet]   (img/ also has the watches 3 to 6 for a later part 2)"""
import sys, os, re, math, json, subprocess, importlib.util
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; LV=HERE+'../lost_value_reel/'; sys.path.insert(0,LV)
sp=importlib.util.spec_from_file_location('lv',LV+'build.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
W,H,FPS=1080,1920,30; MID=W/2; words=[dict(w=a,s=c,e=d) for a,c,d in json.load(open(HERE+'words.json'))]; TOTAL=round(words[-1]['e']+2.3,2); AF=os.environ.get('AF','volume=-1.0dB,alimiter=limit=0.9:level=false,apad')
cln=lambda x:re.sub(r"[^a-z0-9']",'',x.lower())
def at(p,after=0.):
    p=[cln(x) for x in p.split()]
    for i in range(len(words)-len(p)+1):
        if words[i]['s']>=after and all(cln(words[i+j]['w'])==p[j] for j in range(len(p))): return words[i]['s']
    raise KeyError(p)
N1=at('If you are going'); N2=at('If you are going',N1+3); X1=at('These are the ones',N1); X2=at('Everyone')
# name, spec, start, [(img, label, AED, said at, price at)], [(claim, said at)], claims start
C=[('DAYTONA','GO FOR FULL STEEL',N1-.05,[('panda','WHITE DIAL "PANDA"',140000,at('the white'),at('the Panda')),('dayblack','BLACK DIAL',119000,at('the black'),at('the black')+.4)],[('IN HIGH DEMAND',at('high demand')-.15),('MAKE YOU MONEY',at('make you',X1)-.1)],X1-.05),
 ('GMT-MASTER II','GO FOR STEEL ONLY',N2-.05,[(n,l,p,at(w),at(w)+.3) for n,l,p,w in (('pepsi','"PEPSI"',115000,'the Pepsi'),('batman','"BATMAN"',68000,'the Batman'),('wayne','"BRUCE WAYNE"',84000,'the Bruce'))],[('EVERYONE IS ASKING FOR THEM',X2-.05),('EASY TO SELL ANYTIME',at('easy to')-.1)],X2-.05)]
PAY=at('Pay attention')-.1; EDU=at('And if you want')-.05; BUY=at('which watch to buy')-.1; INV=at('which ones')-.1; COST=at('and which ones')-.05; LST=at('We also')-.1; ELSE=at('If you want to know')-.1; JOIN=at('join the'); COM=at('Comment GUIDE')-.05
BGT=[0,PAY,C[0][2],C[1][2],EDU,ELSE,COM]; BGN=['rolex_04_green_chairs_sq','rolex_06_window','rolex_02_round_table','rolex_01_wave_counter','rolex_03_green_chairs','rolex_05_wave_wall','rolex_03_green_chairs']
HERO=['panda','mint','subdate','pist','skyblue','pepsi']; A={}; GREEN,WHITE,YEL,INK,GREY=b.GREEN,b.WHITE,b.YEL,b.INK,b.GREY; F,fit,txt,box,put,e,cl,back=b.F,b.fit,b.txt,b.box,b.put,b.e,b.cl,b.back; paste=b.paste; PALE=(214,236,224); GOLD=(163,126,44)
def cut(n,h):
    im=Image.open(HERE+f'img/{n}.png'); im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS); p=60; o=Image.new('RGBA',(im.width+2*p,h+2*p)); a=Image.new('L',o.size,0); a.paste(im.getchannel('A').point(lambda v:int(v*.55)),(p+10,p+20)); o.putalpha(a.filter(ImageFilter.GaussianBlur(16))); o.alpha_composite(im,(p,p)); return o
def price(v):
    t=txt(f'AED {v:,}',F(88),INK); u=txt(f'${round(v/3.6725):,}',F(56,'SemiBold'),GREY); w=txt(f'AED {v:,}',F(88),INK).width; q=box(w+u.width+140,136,WHITE,26); q.alpha_composite(t,(80,98-t.height//2)); q.alpha_composite(u,(80+w+40,98-u.height//2)); return q
def pill(t,bg,fg): x=fit(t,820,62,fg); c=box(x.width+80,108,bg+(255,),28); put(c,x,c.height/2); return c
def init():
    b.init(); A['bg']={n:b.bgload(n) for n in set(BGN)}
    for i,c in enumerate(C):
        for v in c[3]:
            A['L'+v[0]]=cut(v[0],670); A['S'+v[0]]=cut(v[0],{2:620,3:540}[len(c[3])]); A['P'+v[0]]=price(v[2]); l=fit(v[1],780,58,WHITE); q=box(l.width+90,96,GREEN+(255,),26); put(q,l,q.height/2); A['T'+v[0]]=q
        n=box(900,150,GREEN+(255,),28); g=txt(str(i+1),F(100),YEL); n.alpha_composite(g,(75,(n.height-g.height)//2)); put(n,fit(c[0],660,78,WHITE),82,540); put(n,fit(c[1],660,38,PALE,'SemiBold'),146,540); A[c[0]]=n
    for n in HERO:   # black shapes: nothing given away
        k=Image.open(HERE+f'img/{n}.png').getchannel('A'); k=k.resize((round(k.width*670/k.height),670)); z=Image.new('RGBA',(k.width+120,790)); gl=Image.new('L',z.size); gl.paste(k,(60,60)); hl=Image.new('RGBA',z.size,YEL+(255,)); hl.putalpha(gl.filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*.55))); z=hl
        bk=Image.new('RGBA',z.size,(9,20,16,255)); bk.putalpha(gl); z.alpha_composite(bk); qm=txt('?',F(300),YEL); z.alpha_composite(qm,((z.width-qm.width)//2,(790-qm.height)//2)); A['M'+n]=z
    def head(l1,l2):
        c=box(920,350,GREEN+(255,),34); put(c,fit(l1,820,112,WHITE),120); y=box(820,150,YEL+(255,),20,pad=0); put(y,fit(l2,760,128,INK),75); put(c,y,275); return c
    A['hook']=head('6 ROLEX WATCHES THAT','MAKE YOU MONEY'); A['else']=head('WHAT ELSE WILL','MAKE YOU MONEY?')
    A['h']=[(.0,at('they hold'),pill('FROM REAL WATCH DEALERS',WHITE,GREEN)),(at('they hold'),at('and you can'),pill('THEY HOLD THEIR VALUE',WHITE,GREEN)),(at('and you can'),PAY,pill('CASH OUT ANYTIME, ANYWHERE',WHITE,GREEN))]
    c=box(920,350,WHITE,34); put(c,txt('PAY ATTENTION',F(56,'SemiBold'),GREY),88); put(c,fit('WE ARE REAL DEALERS',830,130,GREEN),192); put(c,txt('IN THE MARKET, IN DUBAI',F(50,'SemiBold'),GREY),310); A['real']=c
    def tick(t,bg,fg):
        c=box(920,190,bg+(255,),30); d=ImageDraw.Draw(c); x,y=130,125; d.ellipse((x-50,y-50,x+50,y+50),fill=YEL if bg==GREEN else GREEN); d.line((x-23,y+2,x-6,y+20,x+26,y-19),fill=INK if bg==GREEN else WHITE,width=13,joint='curve'); put(c,fit(t,680,96,fg),c.height/2,560); return c
    A['k1']=tick('WE KNOW WHAT SELLS',GREEN,WHITE); A['k2']=tick('WHAT MAKES MONEY',YEL,INK)
    for c in C:
        for j,(m,_) in enumerate(c[4]): A['c'+m]=tick(m,GREEN if j==0 else YEL,WHITE if j==0 else INK).resize((784,200),Image.LANCZOS)
    y=box(820,170,YEL+(255,),30); put(y,fit('JOIN THE GUIDE',760,130,INK),y.height/2); A['join']=y
    c=box(200,300,WHITE,24); put(c,txt('?',F(150),GREEN),150); q=ImageDraw.Draw(c); cx=c.width//2; q.arc((cx-18,250,cx+18,290),180,360,fill=GOLD,width=7); q.rounded_rectangle((cx-28,268,cx+28,312),8,fill=GOLD); A['K']=c
def bg(t):
    i=max(j for j,s in enumerate(BGT) if t>=s or j==0); e1=(BGT+[TOTAL])[i+1]; im=A['bg'][BGN[i]]; z=1+.06*cl((t-BGT[i])/(e1-BGT[i])); cw,ch=W*1.06/z,H*1.06/z; x,y=(im.width-cw)/2,(im.height-ch)/2
    return im.resize((W,H),Image.BILINEAR,box=(x,y,x+cw,y+ch))
CUTS=BGT+[v[3] for c in C for v in c[3]]+[v[4] for c in C for v in c[3]]+[c[5] for c in C]; G=[]
for i,w in enumerate(words):
    if G and len(G[-1])<3 and w['s']-words[i-1]['e']<.24 and not any(words[i-1]['s']<x-.02<=w['s']+.12 for x in CUTS) and len(' '.join(words[j]['w'] for j in G[-1]+[i]))<=20: G[-1].append(i)
    else: G.append([i])
def caption(cv,t):
    g=[g for g in G if words[g[0]]['s']-.03<=max(t,.3)]
    if not g or t>words[g[-1][-1]]['e']+.3: return
    g=g[-1]; ims=[txt(words[j]['w'].strip('.,?').upper(),F(80),YEL if words[j]['s']-.03<=t and (j==g[-1] or t<words[j+1]['s']-.03) else WHITE,7) for j in g]; x=(W-sum(i.width for i in ims)-16*(len(ims)-1))/2
    for im in ims: paste(cv,im,x+im.width/2,1590); x+=im.width+16

def frame(t):
    cv=bg(t).convert('RGBA')
    if t<PAY:
        for j,n in ((0,'mint'),(2,'pepsi'),(1,'panda')):   # Tarek 31 Dec: 3 real watches, never '?' silhouettes
            A.setdefault('hk'+n,cut(n,620 if j==1 else 545)); q=e((t-.08*j)/.35) if t>0 else 0; paste(cv,A['hk'+n],MID+(j-1)*312,1190+(1-q)*140+6*math.sin(t*2.4+j),q)
        paste(cv,A['hook'],MID,560,1,.95+.05*back(t/.3+.5))
        for a0,a1,p in A['h']:
            if a0<=t<a1: paste(cv,p,MID,800,e((t-a0+.05)/.2),.85+.15*back((t-a0+.03)/.25))
    elif t<C[0][2]:
        d=t-PAY; paste(cv,A['real'],MID,620,e(d/.2),.85+.15*back(d/.28))
        for k,y,a in (('k1',960,at('what sells')),('k2',1200,at('what makes'))): paste(cv,A[k],MID-(1-e((t-a+.05)/.25))*700,y,e((t-a+.05)/.25))
    for ci,c in enumerate(C):
        s0,s1=c[2],(C[1][2] if ci==0 else EDU)
        if not s0<=t<s1: continue
        d=t-s0; paste(cv,A[c[0]],MID-(1-e(d/.3))*900,490); vs=c[3]; k=len(vs); cur=[v for v in vs if t>=v[3]-.08]; X=c[5]
        if t>=X:   # all of them again + why
            w=W/k*.93
            for j,v in enumerate(vs): q=e((t-X-.06*j)/.25); paste(cv,A['S'+v[0]],MID+(j-(k-1)/2)*w,890+6*math.sin(t*2.5+j),q)
            for j,(m,a) in enumerate(c[4]): paste(cv,A['c'+m],MID,1282+j*150,e((t-a)/.18),.8+.2*back((t-a)/.28))
        elif not cur:
            w=W/k*.93
            for j,v in enumerate(vs): q=e((d-.2-.12*j)/.35); paste(cv,A['S'+v[0]],MID+(j-(k-1)/2)*w,960+(1-q)*200+6*math.sin(t*2.5+j),q*(1-cl((t-vs[0][3]+.18)/.1)))
        else:
            v=cur[-1]; a=t-v[3]+.08; q=e(a/.3); paste(cv,A['L'+v[0]],MID,922+math.sin(a*2)*4,q,1.15-.15*q+.012*a); paste(cv,A['T'+v[0]],MID,1306,e((a-.1)/.2))
            p=t-v[4]+.05
            if p>0: paste(cv,A['P'+v[0]],MID,1438,e(p/.15),.8+.2*back(p/.3))
    if EDU<=t<ELSE+.1:
        S=b.screens
        for k,a0,a1 in ((None,EDU,BUY),(lambda u:S.verdict(u,at('to buy')-BUY,at('to avoid')-BUY),BUY,INV),(S.winners,INV,COST),(S.losers,COST,LST),(S.lists,LST,ELSE)):
            if a0<=t<a1+.25:
                q=e((t-a0)/.35); z=e((t-a1)/.35); paste(cv,b.A['g1'] if k is None else b.A['phone'](k(t-a0),0),MID+(1-q)*900-z*900,945,q*(1-z))
    if ELSE<=t<COM:
        d=t-ELSE; paste(cv,A['else'],MID,650,e(d/.2),.85+.15*back(d/.25))
        for j in range(4): q=e((d-.2-.09*j)/.3); paste(cv,A['K'],MID+(j-1.5)*232,1010+(1-q)*140+5*math.sin(t*3+j),q)
        k=t-JOIN
        if k>0: paste(cv,A['join'],MID,1345,e(k/.15),.75+.25*back(k/.28))
    if t>=COM: d=t-COM; paste(cv,b.A['com'],MID,625,e(d/.2),.85+.15*back(d/.28)*(1+.015*math.sin(d*5))); paste(cv,b.A['g1s'],MID,1160+(1-e((d-.1)/.3))*140,e((d-.1)/.3))
    paste(cv,b.A['plq'],MID,290 if t<PAY else 316); caption(cv,t); paste(cv,b.A['awc'],MID,1735); return cv.convert('RGB')
TMP=os.environ.get('TMPD','/tmp')+'/'
def chunk(a):
    i0,i1,p=a; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for i in range(i0,i1): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__=='__main__':
    if len(sys.argv)>2:
        init(); fs=[frame(float(x)).resize((300,533)) for x in sys.argv[2].split(',')]; n=6; o=Image.new('RGB',(300*n,533*math.ceil(len(fs)/n)))
        for i,f in enumerate(fs): o.paste(f,(i%n*300,i//n*533))
        o.save(sys.argv[1],quality=90); sys.exit()
    n=round(TOTAL*FPS); K=16; st=math.ceil(n/K)
    with Pool(4,initializer=init) as p: ps=p.map(chunk,[(k*st,min(n,(k+1)*st),TMP+f'mm_{k:02d}.mp4') for k in range(K)],1)
    open(TMP+'mm.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+'mm.txt','-i',HERE+'voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af',AF,'-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',sys.argv[1]],check=True); print('done',TOTAL)

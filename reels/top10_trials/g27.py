"""Guide push reels + stories (Tarek 2 Jan 2027): high-demand watch in the hook, price proof, 'join our guide' twice, lots of things inside. kind='g27' of win.py; uses the scenes of p27b.py / p27.py.
sc = [(words he says, scene)]. His real guide screen recording replaces the 'item' scene when it arrives."""
import math,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageOps
import p27b
def get(w):
    R=p27b.get(w); C,M,W,G,MID,cl,e,paste,pop=w.C,w.MINT,w.WHITE,w.GREY,w.MID,w.cl,w.e,w.paste,w.pop; B,Q,at,SC,ends=R.B,R.Q,R.at,R.SC,R.ends; P=B.P; DK=(8,30,22); i0,sfx0=R.init,R.sfx; RD=w.RED; N={}
    def F(s,c,z,wd=900): return w.fitl([(s,c)],z,wd)
    def two(a,z=112): return [w.fitl(p,z,900) for p in a]
    def heads(cv,x,u,o,y=290,dy=128): [paste(cv,v,MID,y+i*dy,e((u-.05*i)/.2)*o,1.05-.05*e(u/.25)) for i,v in enumerate(x)]
    def btn(t,z=96):
        x=F(t,DK,z,760); g=Image.new('RGBA',((x.width+150)*2,170*2)); ImageDraw.Draw(g).rounded_rectangle((0,0,g.width-1,339),170,fill=M+(255,)); g=g.resize((g.width//2,170),Image.LANCZOS); g.alpha_composite(x,((g.width-x.width)//2,(170-x.height)//2)); return g
    def init():
        i0()
        if C.get('hw'): Q['hw']=[w.cutw(n,C.get('hh',790)) for n in C['hw']]
        Q['j1']=two([[('JOIN ',W),('OUR GUIDE',M)]],130); Q['jb']=btn('JOIN NOW'); Q['want']=two(C.get('rt') or [[('WANT TO SEE',W)],[('THE REST?',M)]],112)
        Q['ad']=two([[('WE WORK DIRECTLY WITH',W)],[('THE ROLEX AUTHORIZED DEALER',M)]],104); Q['ab']=btn('FIRST TO GET THE 2027 PRICE LIST',62)
        im=ImageOps.fit(Image.open(w.HERE+'../backgrounds/rolex/'+C.get('shop','rolex_03_green_chairs.jpg')).convert('RGB'),(1000,1000)); Q['shop']=im
        Q['tt']=two([[('WHICH ROLEX',W)],[('SHOULD YOU BUY?',M)]],104); Q['ps']=btn('PEOPLE ARE ALREADY INSIDE',66); Q['bt']=two([[('HOW MUCH DID',W)],[('THEY GO UP?',M)]],118)
        for k,ok,a,ws in (('tb',True,'MAKES YOU MONEY',('skygreen','mint','panda')),('ts',False,'STAY AWAY FROM',('1_gmt_126715chnr_black','3_submariner_126618ln_black','4_skydweller_336239_black_oysterflex'))):
            g=w.glass(920,480,M if ok else RD,36); g.alpha_composite(w.tick(80,ok),(40,34)); x=F(a,M if ok else RD,78,720); g.alpha_composite(x,(145,74-x.height//2)); [g.alpha_composite(c,(round(180+j*280-c.width/2),480-c.height+36)) for j,c in enumerate(w.cutw(n,330) for n in ws)]; Q[k]=g
        for i,(ph,a,b,ws) in enumerate(C.get('ls',[])):
            Q['l%d'%i]=w.fitl([(a+' ',W),(b,M)],92,900); pt=270; s=Image.new('RGBA',(pt*len(ws)*2+1100,380)); cs=[w.cutw(n,C.get('lh',300)) for n in ws]
            for j in range(len(ws)*2+4):
                c=cs[j%len(ws)]; x=round(j*pt+pt/2-c.width/2)
                if 0<=x<s.width-c.width: s.alpha_composite(c,(x,(380-c.height)//2))
            Q['m%d'%i]=(s,pt*len(ws))
        if C.get('vs'):
            for k,t,c,v in (('v0','ROLEX RETAIL',W,C['vs'][1]),('v1','MARKET PRICE',M,None)):
                g=w.glass(450,930,M if k=='v1' else (190,196,193),34); x=F(t,c,62,400); g.alpha_composite(x,((450-x.width)//2,34)); z=w.cutw(C['vs'][0],590); g.alpha_composite(z,(round(225-z.width/2),95)); 
                if v: a=F('2027  ·  AED',G,38); g.alpha_composite(a,((450-a.width)//2,752)); y=F(v,W,112,400); g.alpha_composite(y,((450-y.width)//2,800))
                else: a=F('TODAY  ·  AED',G,38); g.alpha_composite(a,((450-a.width)//2,752)); g.alpha_composite(B.lockbar(390,104,'IN THE GUIDE'),(30,800))
                Q[k]=g
        if C.get('race'): Q['rc']=[(w.cutw(n,330),F(t,W,46,210)) for n,t in C['race']]
        f=w.osw(250); Q['cd']={k:w.TI([(k,M)],w.osw(200)) for k in '321'}
        if C.get('land'): Q['ln']=F(C['land'][0],M,290,940); Q['lu']=B.up(C['land'][1]); Q['lw']=w.cutw(C['land'][2],700); Q['lt']=F('ROLEX RETAIL 2027',G,64); Q['l6']=F('ROLEX RETAIL 2026',G,54); Q['lo']=F(C['land'][3],W,190)
    def num(n,a,b):
        k=(n,a,b)
        if k not in N: N[k]=w.fitl([(a,W),(f'{n:,}'+b,M)],C['num'][3] if len(C['num'])>3 else 250,890)
        return N[k]
    def hero(cv,u,o,t0):
        """big watch people want + big number"""
        heads(cv,Q['t'],u+.3,o,C.get('ty',300),C.get('dy',142)); y=C.get('hy',935); n=len(Q['hw'])
        for j,c in enumerate(Q['hw']): paste(cv,c,MID+(j-(n-1)/2)*(430 if n==2 else 310),y+5*math.sin(u*1.9+j),o,(1.0+.012*u)*(1.07-.07*e((u+.1)/.35)))
        sh=Q.setdefault('hs',(lambda i:i.filter(ImageFilter.GaussianBlur(50)))((lambda i:(ImageDraw.Draw(i).ellipse((90,90,990,330),fill=(0,0,0,215)),i)[1])(Image.new('RGBA',(1080,420))))); z=u-C.get('nt',.25)
        if C.get('num'):
            if z>0: v=C['num'][0]; st=1 if v<100 else 50; k=round(v*e(z/.8)/st)*st; paste(cv,sh,MID,1400,o*e(z/.2)); paste(cv,num(k,C['num'][1],C['num'][2]),MID,1400,o*e(z/.15),1+.08*max(0,1-abs(z-.85)/.14))
        elif C.get('tag'): x=Q.setdefault('tg',btn(C['tag'],84)); pop(cv,x,MID,1420,z,o)
    def bars(cv,u,o,t0):
        heads(cv,Q['bt'],u,o,300,142)
        for i,(ph,v,hh) in enumerate(C['bars']):
            paste(cv,Q.setdefault('bo%d'%i,(lambda g:(ImageDraw.Draw(g).rounded_rectangle((2,2,247,hh-1),30,outline=(255,255,255,90),width=3),g)[1])(Image.new('RGBA',(250,hh)))),MID+(i-1)*300,1510-hh/2,e((u-.08*i)/.25)*o)
            z=t0+u-at(ph)+.15
            if z>0:
                q=w.back(cl(z/.45)); h=max(8,int(hh*q)); im=Q.setdefault('bb%d'%i,(lambda g:g)(w.glass(250,hh+40,M,30,(M[0]//3,M[1]//3,M[2]//3,255)))); c=im.crop((0,0,250,min(h,im.height-30))); cv.alpha_composite(w_al(c,o),(round(MID-125+(i-1)*300),1510-c.height)); paste(cv,Q.setdefault('bn%d'%i,F(v,M if i==2 else W,150,280)),MID+(i-1)*300,1510-h-95,o*e(z/.2),1+.1*max(0,1-abs(z-.4)/.15))
        d=Q.setdefault('bl',Image.new('RGBA',(920,4),(255,255,255,140))); paste(cv,d,MID,1512,o)
    def w_al(im,a):
        if a>=1: return im
        im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*a))); return im
    def rest(cv,u,o,t0):
        heads(cv,Q['want'],u,o); paste(cv,P['rl'],MID,528,o)
        for i in range(5): z=u-.1-.13*i; q=e(z/.25); paste(cv,P['r%d'%i],MID+(1-q)*220*(1 if i%2 else -1),645+i*196,q*o)
    def scroll(cv,u,o,t0):
        """the whole list running by: too much to read, that is the point"""
        heads(cv,Q['t'],u+.3,o,300,142); n=len(C['rows']); L=Image.new('RGBA',(1080,1000)); off=u*430
        for j in range(8):
            k=int(off//200)+j; y=j*200-off%200-90
            if y<1000: c=P['r%d'%(k%n)]; L.alpha_composite(c,(80,int(y))) if y>=0 else L.alpha_composite(c.crop((0,int(-y),c.width,c.height)),(80,0)) if -y<c.height else None
        m=Q.setdefault('sm',Image.fromarray(np.tile(np.clip(np.minimum(np.arange(1000)/110,(999-np.arange(1000))/110),0,1)[:,None]*255,(1,1080)).astype('u1'))); a=Image.composite(L.getchannel('A'),Image.new('L',L.size,0),m); L.putalpha(a); cv.alpha_composite(w_al(L,o),(0,545))
    def dealer(cv,u,o,t0):
        heads(cv,Q['ad'],u,o,300,126); z=1+.06*u/3; im=Q['shop']; c=1000/z; x=(1000-c)/2; s=im.resize((920,920),Image.BILINEAR,box=(x,x,x+c,x+c)).convert('RGBA'); k=Q.setdefault('sk',(lambda m:(ImageDraw.Draw(m).rounded_rectangle((0,0,919,919),40,fill=255),m)[1])(Image.new('L',(920,920),0))); s.putalpha(k); ImageDraw.Draw(s).rounded_rectangle((3,3,916,916),38,outline=M+(255,),width=6); paste(cv,s,MID,985+(1-e(u/.3))*120,e(u/.3)*o)
        a=min(at('the first to get'),at('we got the new')); pop(cv,Q['ab'],MID,1390,t0+u-a+.1,o)
    def join1(cv,u,o,t0):
        paste(cv,Q['j1'][0],MID,330,e(u/.15)*o,1.12-.12*e(u/.25)); paste(cv,w.T.laptop(min(u*1.7+5,11)),MID,830+(1-e(u/.3))*200,e(u/.3)*o,.95); paste(cv,Q['jb'],MID,1400,e((u-.15)/.2)*o,1+.045*math.sin(u*9))
    def teach(cv,u,o,t0):
        heads(cv,Q['tt'],u,o,290,118)
        for k,y,p in (('tb',770,C.get('pb','make you money')),('ts',1275,C.get('ps','lose you money'))):
            z=t0+u-at(p)+.35 if k=='ts' else u-.08
            if z>0: q=e(z/.3); paste(cv,Q[k],MID+(1-q)*(-300 if k=='tb' else 300),y,q*o)
    def lists(cv,u,o,t0):
        """rows of watches running by, a new list each time he names one"""
        L=C['ls']; n=len(L); hy=(370,980) if n==2 else (285,715,1145); g=245 if n==2 else 205
        for i,(ph,*_) in enumerate(L):
            z=t0+u-at(ph)+.12
            if z<=0: continue
            q=e(z/.25); s,per=Q['m%d'%i]; x=int((z*520)%per); x=x if i%2==0 else per-x-1; paste(cv,Q['l%d'%i],MID,hy[i],q*o,1.1-.1*q); c=s.crop((x,0,x+1080,380)); cv.alpha_composite(w_al(c,q*o),(0,hy[i]+g-190))
    def inside(cv,u,o,t0): paste(cv,w.T.laptop(min(u*2.4+6.5,11)),MID,800,e(u/.25)*o,1.0); pop(cv,Q['ps'],MID,1330,u-.15,o); paste(cv,Q['j1'][0],MID,330,e(u/.15)*o)
    def versus(cv,u,o,t0):
        heads(cv,Q['t'],u+.3,o,300,142); 
        for k,x,s in (('v0',300,-1),('v1',780,1)): z=u+.05-.25*(s>0); q=e(z/.3); paste(cv,Q[k],x+s*(1-q)*300,1040,q*o)
    def race(cv,u,o,t0):
        heads(cv,Q['t'],u+.3,o,300,142); an=at('The answer')
        for i,(c,t) in enumerate(Q['rc']):
            x=MID+(i-1.5)*232; k=.5+.32*math.sin(u*2.6+i*1.9)+.15*math.sin(u*4.3+i*.7); h=int(90+330*k*e(u/.6)); b=Q.setdefault('rb',w.glass(190,460,M,26,(M[0]//3,M[1]//3,M[2]//3,255))).crop((0,0,190,h)); cv.alpha_composite(w_al(b,o),(round(x-95),1440-h)); paste(cv,t,x,1490,o); paste(cv,c,x,1440-h-165,o)
        if t0+u>an: pop(cv,Q.setdefault('ra',btn('THE ANSWER IS IN THE GUIDE',64)),MID,1330,t0+u-an,o)
    def guess(cv,u,o,t0):
        """3, 2, 1 before the new price lands"""
        heads(cv,Q['t'],u+.3,o,300,142); paste(cv,Q['hw'][0],MID,875+4*math.sin(u*2),o,1+.01*u); nw=at('Now, in'); k=(nw-.1-(t0+u))/.72; paste(cv,Q['l6'],MID,1268,o); paste(cv,Q['lo'],MID,1420,o)
        if 0<k<=3: i=int(math.ceil(k)); f=i-k; c=Q.setdefault('cc',(lambda g:(ImageDraw.Draw(g).ellipse((6,6,593,593),fill=(0,0,0,215),outline=M+(255,),width=14),g.resize((300,300),Image.LANCZOS))[1])(Image.new('RGBA',(600,600)))); paste(cv,c,MID,880,o); paste(cv,Q['cd'][str(i)],MID,880,o,1.25-.25*e(f/.3))
    def land(cv,u,o,t0): paste(cv,Q['lw'],MID,665,o,1+.01*u); paste(cv,Q['lt'],MID,1078,e(u/.2)*o); paste(cv,Q['ln'],MID,1262,e(u/.12)*o,1+.25*max(0,1-u/.22)); pop(cv,Q['lu'],MID,1460,u-.55,o)
    def gold(cv,u,o,t0): R.FN['join'](cv,u,o,t0)
    R.FN.update(hero=hero,bars=bars,rest=rest,scroll=scroll,dealer=dealer,join1=join1,teach=teach,lists=lists,inside=inside,versus=versus,race=race,guess=guess,land=land)
    def cover(cv):
        b=cv.filter(ImageFilter.GaussianBlur(34)); m=Image.new('L',cv.size,0); ImageDraw.Draw(m).ellipse((729,279,981,531),fill=255); b.paste(cv,(0,0),m); cv.paste(b,(0,0))   # soft background: only one Rolex logo, the round one
        n=len(C['cov']); [paste(cv,w.cutw(C['cov'][j],{1:800,2:690,3:640}[n]),MID+(j-(n-1)/2)*{1:0,2:410,3:318}[n],{1:840}.get(n,890),1,1 if n<3 or j==1 else .88) for j in sorted(range(n),key=lambda j:-abs(j-(n-1)/2))]
        b=btn(C['cb'],84); paste(cv,b,MID,1598,1,.8)
    def sfx(n,SR):
        v=sfx0(n,SR); v=np.concatenate([v,np.zeros(SR,'f4')])
        def tk(t,f,a,dc):
            if 0<=t<n/SR: x=np.arange(int(.1*SR))/SR; i=int(t*SR); v[i:i+len(x)]+=np.sin(2*np.pi*f*x)*np.exp(-x/dc)*a
        def wh(t,d=.28,a=.10):
            if 0<=t<n/SR-.3: x=np.arange(int(d*SR))/SR; z=np.convolve(np.random.default_rng(5).standard_normal(len(x)),np.ones(18)/18,'same')*np.sin(np.pi*x/d)**2*a*3; i=int(t*SR); v[i:i+len(z)]+=z
        for t0,f in SC:
            if t0>1e8: continue
            if f=='hero' and C.get('num'): a=C.get('nt',.25); [tk(t0+a+.07*k,900+60*k,.08,.007) for k in range(11)]; tk(t0+a+.82,880,.17,.05); tk(t0+a+.88,1320,.13,.06)
            if f=='bars': [(tk(at(p)-.1,420+120*i,.2,.04),tk(at(p),640+160*i,.14,.04)) for i,(p,_,_) in enumerate(C['bars'])]
            if f=='rest': [tk(t0+.12+.13*i,900-80*i,.12,.03) for i in range(5)]
            if f in ('dealer','teach','lists','join1','inside','versus'): wh(max(0,t0-.05))
            if f=='lists': [tk(at(p[0])-.05,700,.14,.03) for p in C['ls']]
            if f=='guess': nw=at('Now, in'); [(tk(nw-.1-.72*k,520,.28,.05)) for k in (1,2,3)]
            if f=='land': tk(t0,880,.22,.07); tk(t0+.06,1320,.18,.08)
        return v[:n]
    d0=R.draw; sc=Image.new('L',(1,620)); [sc.putpixel((0,y),int(165*min(1,(620-y)/260))) for y in range(620)]; top=Image.new('RGBA',(1080,620),(4,8,7,255)); top.putalpha(sc.resize((1080,620)))
    def draw(cv,t): cv.alpha_composite(top); d0(cv,t)   # calm area behind the titles
    R.top=top; R.init,R.cover,R.sfx,R.draw=init,cover,sfx,draw; return R

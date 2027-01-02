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
 rock=(1,87.1,1.2,222,0),panda=(2,4.3,.2,250,0),bat=(3,8.45,.2,290,0))
W0,H0=520,1132; X0=(1080-W0)//2; Y0=444      # screen of the phone inside the 1080x1920 frame
def blur(im):
    """hide every number in the price section: inside a white card, each coloured row (2026, 2027, market) is blurred under its label"""
    import cv2
    a=np.array(im); g=cv2.GaussianBlur(a,(0,0),11); g=cv2.GaussianBlur(g,(0,0),6); wh=lambda x:(a[:,x-1:x+2].astype('i2').min(2).mean(1)>249); H=a.shape[0]
    for m,n,c,c2,x0,x1 in ((33,280,46,264,37,276),(309,556,322,540,314,552)):
        row=wh(m)&wh(n)&~wh(c)&~wh(c2); mb=a[:,m].min(1); y=0
        while y<H:
            if not row[y]: y+=1; continue
            z=y
            while z<H and (row[z] or (z+2<H and row[z+2])): z+=1
            h=z-y; cu=y>3 and not wh(m)[y-4]; cd=z+4<H and not wh(m)[z+4]; top=y if cu else min(z,y+(21 if h>24 else h)); bot=z
            if cu:
                while top>0 and top>y-44 and mb[top-1]>70: top-=1          # cut by the header
            if cd:
                while bot<H and bot<z+44 and mb[bot]>45: bot+=1             # cut by the menu and its shadow
            if h>=4: a[top:bot,x0:x1]=g[top:bot,x0:x1]
            y=z+1
    return Image.fromarray(a)
def status(im):
    """clean top of the phone: no clock, battery or recording sign of the real phone"""
    c=im.getpixel((20,78)); d=ImageDraw.Draw(im); d.rectangle((0,0,588,72),fill=c); return im
def prep(name):
    v,s,l,y,b=CLIPS[name]; d=REC+f'p_{name}/'
    if os.path.exists(d+'ok'): return d
    os.makedirs(d,exist_ok=True); subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s),'-i',REC+f'v{v}.mp4','-t',str(l+.1),'-vf','fps=30',d+'f%03d.png'],check=True)
    for f in sorted(os.listdir(d)):
        if f.endswith('.png'):
            im=Image.open(d+f).convert('RGB'); im=status(blur(im) if b else im)
            if name in ('panda','bat'): im.save(REC+f'full_{name}.png')
            im.resize((W0,H0),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2)).save(d+f[:-4]+'.jpg',quality=95,subsampling=0); os.remove(d+f)
    open(d+'ok','w').close(); return d
def rr(size,r,col):
    m=Image.new('L',(size[0]*3,size[1]*3)); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]*3-1,size[1]*3-1),r*3,fill=255); o=Image.new('RGBA',size,col); o.putalpha(m.resize(size,Image.LANCZOS)); return o
def get(w):
    R=g27.get(w); C,M,W,G,MID,cl,e,paste=w.C,w.MINT,w.WHITE,w.GREY,w.MID,w.cl,w.e,w.paste; Q,at,SC,ends=R.Q,R.at,R.SC,R.ends; i0,sfx0,d0=R.init,R.sfx,R.draw; YEL=(255,214,0); T={}; n_={}
    F=lambda z,b='Bold': w.ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{b}.otf',z)
    def shadow(im,r=22,a=170,dy=14):
        o=Image.new('RGBA',(im.width+120,im.height+120)); s=Image.new('RGBA',o.size); s.paste((0,0,0,a),(60,60+dy),im.getchannel('A')); o.alpha_composite(s.filter(ImageFilter.GaussianBlur(r))); o.alpha_composite(im,(60,60)); return o
    def pricerow(lab,val,badge,bg):
        """one line of the price card, drawn again sharp and big so everyone can read it"""
        o=rr((900,206),34,(255,255,255,255)); o.alpha_composite(rr((884,190),28,bg+(255,)),(8,8)); d=ImageDraw.Draw(o); d.text((44,34),lab,font=F(34),fill=(92,82,66,255)); d.text((42,86),val,font=F(84),fill=(18,18,18,255))
        if badge: f=F(46); tw=round(d.textlength(badge,font=f)); x=64+round(d.textlength(val,font=F(84))); b=rr((tw+84,74),37,(22,120,76,255)); q=ImageDraw.Draw(b); q.polygon([(24,48),(50,48),(37,24)],fill=(255,255,255,255)); q.text((62,8),badge,font=f,fill=(255,255,255,255)); o.alpha_composite(b,(x,96))
        return o
    def ring(im,col,r=40,t=9):
        o=Image.new('RGBA',(im.width+2*t,im.height+2*t)); o.alpha_composite(rr(o.size,r+t,col+(255,))); o.alpha_composite(im,(t,t)); return o
    def init():
        i0(); bz=13; ed=5; PWx,PHx=W0+2*(bz+ed),H0+2*(bz+ed); k=3; g=Image.new('RGB',(PWx,1)); v=[(96,96,100),(214,214,218),(128,128,133),(96,96,100),(128,128,133),(214,214,218),(96,96,100)]
        for x in range(PWx): z=x/(PWx-1)*6; i=min(5,int(z)); g.putpixel((x,0),tuple(round(v[i][c]+(v[i+1][c]-v[i][c])*(z-i)) for c in range(3)))
        m=rr((PWx,PHx),92,(0,0,0,255)).getchannel('A'); fr=g.resize((PWx,PHx)).convert('RGBA'); fr.putalpha(m); o=Image.new('RGBA',(PWx+160,PHx+160)); q=Image.new('RGBA',o.size); q.paste(M+(95,),(80,80),m); o.alpha_composite(q.filter(ImageFilter.GaussianBlur(38))); q=Image.new('RGBA',o.size); q.paste((0,0,0,200),(80,98),m); o.alpha_composite(q.filter(ImageFilter.GaussianBlur(24)))
        for x,y,h in ((74,250,58),(74,345,100),(74,465,100),(80+PWx-2,390,150)): o.alpha_composite(rr((8,h),4,(150,150,154,255)),(x,y))
        o.alpha_composite(fr,(80,80)); o.alpha_composite(rr((W0+2*bz,H0+2*bz),87,(6,6,7,255)),(80+ed,80+ed)); Q['ph']=o; Q['po']=(X0-bz-ed-80,Y0-bz-ed-80); Q['sm']=rr((W0,H0),74,(0,0,0,255)).getchannel('A')
        # status bar, drawn once: 9:41, island, signal, battery
        s=Image.new('RGBA',(W0*2,130)); d=ImageDraw.Draw(s); d.text((74,38),'9:41',font=F(38,'SemiBold'),fill=(255,255,255,255)); d.rounded_rectangle((W0-96,24,W0+96,84),30,fill=(0,0,0,255)); x=W0*2-196
        for i,h in enumerate((12,18,24,30)): d.rounded_rectangle((x+i*13,72-h,x+i*13+8,72),3,fill=(255,255,255,255))
        d.rounded_rectangle((x+72,42,x+124,72),9,outline=(255,255,255,190),width=3); d.rounded_rectangle((x+77,47,x+119,67),5,fill=(255,255,255,255)); d.rounded_rectangle((x+127,52,x+131,62),2,fill=(255,255,255,190)); Q['sb']=s.resize((W0,65),Image.LANCZOS)
        for a,(c,t) in C['cl'].items(): T[a]=[w.fitl(p,98,900) for p in t]; prep(c)
        for a,t in (('join',(('JOIN ','OUR GUIDE'),)),): T[a]=[w.fitl([('JOIN ',W),('OUR GUIDE',M)],98,900),w.fitl([('LINK IN OUR BIO',W)],98,900)]
        T['bioend']=[w.fitl([('THE LINK IS',W)],98,900),w.fitl([('IN OUR BIO',M)],98,900)]; T['jnow']=[w.fitl([('JOIN NOW',W)],98,900),w.fitl([(C.get('jt','LIFETIME ACCESS'),M)],98,900)]
        if C.get('proof'): c=C['proof'][0]; prep(c); Q['full']=Image.open(REC+f'full_{c}.png').convert('RGB')
        b=w.biolink; b.P or b.init(); H=w.HERE+'bio/'; K=W0/1320; sc=lambda im:im.resize((round(im.width*K),round(im.height*K)),Image.LANCZOS)
        p=Image.new('RGB',(1320,2874),(12,15,20)); p.paste(Image.open(H+'profile.jpg').convert('RGB'),(0,170))
        for i,c in enumerate(('trial_five_tests','again_always_going_up','bio_make_money','trial_best_datejust','trial_airport','again_never_buy_retail','trial_pepsi_bezel','bio_top5_first_rolex','trial_rosegold5')): im=Image.open(H+f'../../publish/{c}_cover_9x16.jpg').convert('RGB').crop((0,240,1080,1680)).resize((436,581),Image.LANCZOS); p.paste(Image.blend(im,Image.new('RGB',im.size,(12,15,20)),.35),(i%3*442,1190+i//3*587))
        Q['s_prof']=sc(p).crop((0,0,W0,H0)); L=Image.open(H+'links.jpg').convert('RGB'); sh=Image.new('RGB',(1320,1500),L.getpixel((20,500))); sh.paste(L,(0,0)); sh=sc(sh).convert('RGBA'); sh.putalpha(rr((W0,sh.height+80),30,(0,0,0,255)).getchannel('A').crop((0,0,W0,sh.height))); dk=sh.copy(); z=rr((round(1224*K),round(240*K)),24,(8,10,13,190)); dk.alpha_composite(z,(round(48*K),round(444*K))); Q['s_sheet']=dk
        pg=Image.new('RGB',(1320,2874),(18,18,16)); pg.paste(Image.open(REC+'page0.png').convert('RGB').crop((0,0,1320,2700)),(0,174)); Q['s_page']=sc(pg).crop((0,0,W0,H0)).resize((W0,H0))
        li=Image.open(H+'profile.jpg').convert('RGB').crop((30,772,1000,878)); pl=rr((920,150),75,(24,28,36,255)); li=li.resize((840,round(840*li.height/li.width)),Image.LANCZOS); m=Image.new('L',li.size,0); px=np.array(li).max(2); m=Image.fromarray(np.clip((px.astype('i2')-40)*3,0,255).astype('u1')); w_=Image.new('RGBA',li.size,(255,255,255,255)); w_.putalpha(m); pl.alpha_composite(w_,(42,(150-li.height)//2)); Q['x_link']=shadow(ring(pl,YEL,75,8))
        r=L.crop((48,180,1272,420)).resize((940,184),Image.LANCZOS).convert('RGBA'); a=np.array(r).astype('f4'); k2=(a[...,:3].max(2)<46); k2[:,24:160]=False; a[k2,:3]=(62,54,24); r=Image.fromarray(a.astype('u1')); r.putalpha(rr(r.size,44,(0,0,0,255)).getchannel('A')); Q['x_row']=shadow(ring(r,YEL,44,9))
        g=Image.new('RGB',(1,180)); [g.putpixel((0,y),tuple(round(p0+(p1-p0)*abs(y/179*1.0)) for p0,p1 in zip((250,222,136),(206,160,62)))) for y in range(180)]; g=g.resize((860,180)).convert('RGBA'); g.putalpha(rr((860,180),90,(0,0,0,255)).getchannel('A')); x=w.TI([('JOIN NOW',(24,18,8))],F(76)); g.alpha_composite(x,((860-x.width)//2-44,(180-x.height)//2)); d=ImageDraw.Draw(g); ax=(860+x.width)//2+6; d.line((ax,90,ax+56,90),fill=(24,18,8,255),width=9); d.line((ax+32,66,ax+58,90,ax+32,114),fill=(24,18,8,255),width=9,joint='curve'); o=Image.new('RGBA',(1080,380)); q=Image.new('RGBA',o.size); q.paste((255,205,96,190),(110,100),g.getchannel('A')); o.alpha_composite(q.filter(ImageFilter.GaussianBlur(34))); o.alpha_composite(g,(110,100)); Q['x_btn']=o
        if C.get('proof'): Q['x_r']=[shadow(ring(pricerow(*x[:4]),x[4],34,8)) for x in C['rowsx']]
        if hasattr(w,'CAP') and w.CAP: w.CAP.y=1655
    def pop(cv,im,y,u,o=1,s=1):
        if u>0: q=e(u/.1); z=cl(u/.28); paste(cv,im,MID,y,q*o,(.72+.28*(1+2.2*(z-1)**3+1.2*(z-1)**2))*s)
    def hand(cv,x,y,t,tap,o=1):
        """finger comes in, taps, leaves a ring"""
        if t<0: return
        q=e(t/max(.12,tap-.06)); px,py=x+(1-q)*230,y+(1-q)*330; pr=max(0,1-abs(t-tap)/.12); u=(t-tap)/.4
        if 0<=u<1: c=Image.new('RGBA',(360,360)); r=40+130*u; ImageDraw.Draw(c).ellipse((180-r,180-r,180+r,180+r),outline=YEL+(int(255*(1-u)),),width=13); cv.alpha_composite(c,(round(x)-180,round(y)-180))
        h=w.biolink.P['hand']; z=1-.13*pr; h=h.resize((round(290*z),)*2,Image.BILINEAR); paste(cv,h,px+11*z,py+111*z,cl(t/.1)*o)
    def frame_(c,s):
        d=REC+f'p_{c}/'; n=n_[c]=n_.get(c) or len([x for x in os.listdir(d) if x.endswith('.jpg')]); return Image.open(d+f'f{max(1,min(n,int(s*30)+1)):03d}.jpg').convert('RGB')
    def slide(a,b,q,down=False):
        if q<=0: return a
        if q>=1: return b
        o=a.copy(); o.paste(b,(0,round(H0*(1-q))) if down else (round(W0*(1-q)),0)); return o
    def sheet(s,q):
        if q<=0: return s
        s=Image.blend(s,Image.new('RGB',s.size),.62*q).convert('RGBA'); y=round(H0-470*q); s.alpha_composite(Q['s_sheet'].crop((0,0,W0,H0-y)),(0,y)); return s.convert('RGB')
    ROW=Y0+H0-470+118
    def scr(f,t0,t,D):
        u=t-t0
        if f in C['cl']: c=C['cl'][f][0]; L=CLIPS[c][2]; return frame_(c,u*max(.45,min(1.35,L/D)))
        if f=='proof':
            x0,y0,x1,y1=C['proof'][1]; z=e((u-.3)/.6); cx,cy=(x0+x1)/2,(y0+y1)/2; W1=588+(x1-x0-588)*z; H1=W1*1280/588; X=max(0,min(588-W1,294+(cx-294)*z-W1/2)); Y=max(0,min(1280-H1,640+(cy-640)*z-H1/2)); z_=Q['full'].resize((W0,H0),Image.LANCZOS,box=(X,Y,X+W1,Y+H1)); h_=round(150*H0/1280); z_.paste(Q['full'].resize((W0,H0),Image.LANCZOS).crop((0,0,W0,h_)),(0,0)); return z_
        if f=='join': s=sheet(Q['s_prof'],e((u-.40*D)/.2)); return slide(s,Q['s_page'],e((u-.76*D)/.22))
        if f=='bioend': return sheet(Q['s_prof'],e((u+.05)/.15))
        return Q['s_page']
    def over(cv,f,t0,t,D,o):
        """things that jump out of the phone"""
        u=t-t0
        if f=='join':
            a=.40*D; b=.78*D
            if u<a+.05: pop(cv,Q['x_link'],Y0+404,u-.05,cl((a+.05-u)/.08),.95); hand(cv,MID+190,Y0+404,u-.06,.32*D-.06)
            elif u<b: pop(cv,Q['x_row'],ROW,u-a-.1,cl((b-u)/.08),.94); hand(cv,MID+230,ROW,u-a-.08,.70*D-a-.08)
            else: pop(cv,Q['x_btn'],Y0+H0-395,u-b-.08)
        if f=='bioend': pop(cv,Q['x_row'],ROW,u-.08,1,.94+.012*math.sin(u*9)); hand(cv,MID+230,ROW,u-.1,min(.75,D*.5))
        if f=='jnow': pop(cv,Q['x_btn'],Y0+H0-395,u-.06,1,1+.03*math.sin(u*8)); hand(cv,MID+250,Y0+H0-385,u-.1,min(.8,D*.5))
        if f=='proof':
            a,b=at(C['proof'][4])-.12,at(C['proof'][5])-.12; pop(cv,Q['x_r'][0],1040,t-a,1,.97); pop(cv,Q['x_r'][1],1300,t-b,1,.97+.03*max(0,1-abs(t-b-.35)/.15))
    PHS=set(C['cl'])|{'proof','join','bioend','jnow'}
    def title(cv,f,t0,t,o):
        u=t-t0
        if f=='proof':
            p=C['proof']; a,b=at(p[4])-.12,at(p[5])-.12; c3=at(p[6])-.1 if len(p)>6 else 1e9; j=3 if t>=c3 else 2 if t>=b else 1 if t>=a else 0; ts=(t0,a,b,c3)[j]; x=Q.setdefault('pt%d'%j,[w.fitl(q,(92,108)[m],900) for m,q in enumerate(C['ptt'][j])]); u=t-ts
        else: x=T[f]
        for i,v in enumerate(x): paste(cv,v,MID,(272,372)[i],o*e((u-.04*i)/.14),1.07-.07*e(u/.2))
    def draw(cv,t):
        i=max(j for j,x in enumerate(SC) if t>=x[0]); t0,f=SC[i]
        if f not in PHS: return d0(cv,t)
        cv.alpha_composite(R.top) if hasattr(R,'top') else None; E=min(ends[i],w.TOTAL); D=E-t0; u=t-t0; pv=SC[i-1][1] if i else None; o=1-cl((t-ends[i]+.1)/.1)
        s=scr(f,t0,t,D)
        if pv in PHS and u<.26: p0=SC[i-1][0]; s=slide(scr(pv,p0,t0-.01,t0-p0),s,e(u/.26)) if not (f=='jnow' and pv=='join') else s
        s=s.convert('RGBA'); s.alpha_composite(Q['sb'],(0,0)); s.putalpha(Q['sm']); q=1 if pv in PHS else e(u/.34); dy=round((1-q)*1300)+round(4*math.sin(t*1.5)); x,y=Q['po']
        P=Q['ph'].copy(); P.alpha_composite(s,(80+18,80+18)); h=min(P.height,1920-(y+dy)); h>0 and cv.alpha_composite(P.crop((0,0,P.width,h)),(x,y+dy)); over(cv,f,t0,t,D,o); title(cv,f,t0,t,o)
    def sfx(n,SR):
        v=sfx0(n,SR); r=np.random.default_rng(8)
        def tick(t,h,a,dc=.04):
            if 0<t<n/SR-.15: x=np.arange(int(.1*SR))/SR; i=int(t*SR); v[i:i+len(x)]+=(np.sin(2*np.pi*h*x)*np.exp(-x/dc)*a)[:max(0,len(v)-i)]
        def tap(t):
            if 0<t<n/SR-.15: a=np.arange(int(.09*SR))/SR; x=(.30*np.sin(2*np.pi*1150*a)+.22*np.sin(2*np.pi*430*a))*np.exp(-a*62)*.8; i=int(t*SR); v[i:i+len(x)]+=x[:max(0,len(v)-i)]
        for (t0,f),t1 in zip(SC,ends):
            if t0>1e8 or f not in PHS: continue
            D=min(t1,n/SR)-t0; x=np.arange(int(.24*SR))/SR; z=np.convolve(r.standard_normal(len(x)),np.ones(18)/18,'same')*np.sin(np.pi*x/.24)**2*.24; i=int(max(0,t0-.02)*SR); v[i:i+len(z)]+=z[:len(v)-i]
            if f=='proof': tick(at(C['proof'][4])-.1,780,.2); tick(at(C['proof'][5])-.1,1040,.2)
            if f=='join': tap(t0+.32*D); tap(t0+.70*D); tick(t0+.86*D,1180,.14)
            if f=='bioend': tap(t0+.1+min(.75,D*.5))
            if f=='jnow': tick(t0+.08,1180,.14); tap(t0+.1+min(.8,D*.5))
        return v
    R.init,R.sfx,R.draw=init,sfx,draw; return R

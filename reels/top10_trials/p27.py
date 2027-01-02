"""2027 Rolex retail prices (2 Jan 2027): the order text is in p27_make.py. Watches appear only when he says them. kind='p27' of win.py, noguide=1 (own guide ending, same words in all 4)."""
import math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
def get(w):
    class R: pass
    C,at,M,W,MID,cl,e=w.C,w.at,w.MINT,w.WHITE,w.MID,w.cl,w.e; G=w.GREY; P={}; V=C['var']; IT=C['its']; ST=bool(C.get('story'))
    if ST:                                       # guide stories: same scenes, only the parts that are in the voice
        _at=at
        def at(p):
            try: return _at(p)
            except KeyError: return 1e9
    S=[at(s['at'])-.08 for s in IT]; E0=at('If you want to see')-.1; E1=at('join our guide')-.08; E2=at("You'll see all")-.08; E3=at("what's a good")-.1; TZ=C['tz']; TA=[at(x[2])-.1 for x in TZ]; T0=min(TA+[at(C['tat'])-.1]) if TZ else 1e9; E0=min(E0,E1,at(C['tend'])-.1 if C.get('tend') else 1e9); T0=min(T0,E0); S0=(S+[T0])[0]; E2=min(E2,w.TOTAL+.3) if ST else E2; L1,L2=C.get('lock',((20,70,54),(27,92,71)));  GB,SA=at("what's a good"),at('what to stay')
    def col(k,v,c,wd=430,big=112):
        o=Image.new('RGBA',(wd,250)); a=w.TI([(k,G)],w.osw(40,b'Medium'),shadow=False); b=w.TI([('AED ',G)],w.osw(38,b'Medium'),shadow=False); n=w.TI([(v,c)],w.osw(big),shadow=False)
        o.alpha_composite(a,((wd-a.width)//2,24)); x=(wd-b.width-n.width-10)//2; o.alpha_composite(n,(x+b.width+10,78)); o.alpha_composite(b,(x,78+n.height-b.height-16)); return o
    def up(d):
        t=w.fitl([(d if isinstance(d,str) else f'+ AED {d:,}',(8,30,22))],60,520); g=Image.new('RGBA',((t.width+130)*2,104*2)); dr=ImageDraw.Draw(g); dr.rounded_rectangle((0,0,g.width-1,207),104,fill=M+(255,)); dr.polygon([(56,140),(96,66),(136,140)],fill=(8,30,22,255)); g=g.resize((g.width//2,104),Image.LANCZOS); g.alpha_composite(t,(88,(104-t.height)//2)); return g
    def lockbar(wd,ht,small):
        """a price nobody can read here: no number is drawn anywhere under it"""
        k=2; o=Image.new('RGBA',(wd*k,ht*k)); m=Image.new('L',o.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,wd*k-1,ht*k-1),26*k,fill=255); g=Image.new('RGBA',o.size,L1+(255,)); d=ImageDraw.Draw(g)
        for x in range(-ht*k,wd*k,56*k): d.polygon([(x,ht*k),(x+28*k,ht*k),(x+28*k+ht*k,0),(x+ht*k,0)],fill=L2+(255,))
        d.rounded_rectangle((2*k,2*k,wd*k-1-2*k,ht*k-1-2*k),25*k,outline=M+(255,),width=3*k); o.paste(g,(0,0),m); o=o.resize((wd,ht),Image.LANCZOS)
        q=Image.new('RGBA',(120,140)); d=ImageDraw.Draw(q); d.arc((30,8,90,84),180,360,fill=W+(255,),width=13); d.line((36,46,36,70),fill=W+(255,),width=13); d.line((84,46,84,70),fill=W+(255,),width=13); d.rounded_rectangle((14,62,106,132),14,fill=W+(255,)); d.ellipse((51,82,69,100),fill=L1+(255,)); d.rectangle((56,94,64,114),fill=L1+(255,)); q=q.resize((round(ht*.5),round(ht*.5*140/120)),Image.LANCZOS)
        x=w.fitl([(small,W)],54,wd-q.width-70); tw=q.width+18+x.width; a=(wd-tw)//2; o.alpha_composite(q,(a,(ht-q.height)//2-3)); o.alpha_composite(x,(a+q.width+18,(ht-x.height)//2)); return o
    def init():
        for i,(wn,nmx,_) in enumerate(TZ):
            if V==0:
                g=w.glass(900,338,(150,160,156),34); c=w.cutw(wn,300); g.alpha_composite(c,(round(165-c.width/2),round(169-c.height/2))); x=w.fitl([(nmx,W)],84,540); g.alpha_composite(x,(325,40)); y=w.TI([('ROLEX RETAIL 2027',G)],w.osw(38,b'Medium'),shadow=False); g.alpha_composite(y,(327,136)); g.alpha_composite(lockbar(530,110,'IN THE GUIDE'),(325,196))
            else:
                g=Image.new('RGBA',(320,1010)); c=w.cutw(wn,560); g.alpha_composite(c,(max(0,round(160-c.width/2)),0),(max(0,round(c.width/2-160)),0)) if c.width<=320 else g.alpha_composite(c.crop((round(c.width/2-160),0,round(c.width/2+160),c.height)),(0,0)); x=w.fitl([(nmx,W)],64,300); g.alpha_composite(x,((320-x.width)//2,660)); y=w.fitl([('ROLEX RETAIL 2027',G)],34,290,b'Medium'); g.alpha_composite(y,((320-y.width)//2,748)); g.alpha_composite(lockbar(292,120,'IN GUIDE'),(14,806))
            P['t%d'%i]=g
        for i,z in enumerate(C.get('rows',[])):
            g=w.glass(920,180,M if len(z)>2 else (150,160,156),30); c=w.cutw(z[0],160); g.alpha_composite(c,(round(105-c.width/2),round(90-c.height/2))); x=w.fitl([(z[1],W)],58,300); g.alpha_composite(x,(190,(180-x.height)//2))
            if len(z)>2: a=w.TI([(f'{z[2]:,}',G)],w.osw(46),shadow=False); b=w.TI([(f'{z[3]:,}',M)],w.osw(76),shadow=False); g.alpha_composite(b,(890-b.width,(180-b.height)//2)); d=ImageDraw.Draw(g); q=890-b.width-26; d.line((q-40,90,q-8,90),fill=M+(255,),width=7); d.polygon([(q,90),(q-20,76),(q-20,104)],fill=M+(255,)); g.alpha_composite(a,(q-54-a.width,(180-a.height)//2))
            else: g.alpha_composite(lockbar(370,104,'IN THE GUIDE'),(522,38))
            P['r%d'%i]=g
        P['rl']=w.fitl([('ROLEX RETAIL IN AED:  ',G),('2026 VS 2027',M)],46,860,b'Medium')
        P['tt']=[w.fitl([(a,c)],104,900) for a,c in C['ttl']]
        for i,s in enumerate(IT):
            P[i]=w.cutw(s['w'],760 if V==0 else 820); P['n%d'%i]=w.fitl(s['name'],74,900); P['s%d'%i]=w.TI([(s['spec'],G)],w.ImageFont.truetype(w.L.INTER_M,33)); P['u%d'%i]=up(s['b']-s['a']); P['a%d'%i]=col('ROLEX RETAIL 2026',f"{s['a']:,}",W)
        P['g1']=w.glass(900,250,M,34); d=ImageDraw.Draw(P['g1']); d.line((450,34,450,216),fill=(255,255,255,80),width=2); P['g2']=w.glass(430,250,(150,160,156),30); P['g3']=w.glass(430,250,M,30)
        f=w.osw(425); P['dg']={c:w.TI([(c,M if c in '67' else W)],f) for c in '0267'}
        P['lab']=w.fitl([('ROLEX RETAIL PRICES  ·  FROM JANUARY 1',G)],46,800,b'Medium'); P['ht']=[w.fitl(p,160,900) for p in C['title']]
        u=up(C['jump']); P['hj']=u.resize((round(u.width*1.55),round(u.height*1.55)),Image.LANCZOS)
        P['e1']=[w.fitl([('THE FULL ',W),('2027 LIST',M)],100,900),w.fitl([('WHICH PRICES CHANGED?',W)],72,900)]; P['eu']=w.pillt('WENT UP',M,M,54); P['es']=w.pillt('STAYED THE SAME',W,(170,178,175),54); P['ej']=[w.fitl([('JOIN ',W),('OUR GUIDE',M)],112,900),w.fitl([('LINK IN BIO',W)],84,900)]
        for k,ok,a,ws in (('buy',True,'A GOOD BUY',('skygreen','mint','panda')),('skip',False,'STAY AWAY FROM',('1_gmt_126715chnr_black','3_submariner_126618ln_black','4_skydweller_336239_black_oysterflex'))):
            g=w.glass(920,430,M if ok else w.RED,36); g.alpha_composite(w.tick(76,ok),(40,34)); x=w.fitl([(a,W)],66,720); g.alpha_composite(x,(140,72-x.height//2)); [g.alpha_composite(c,(round(230+j*230-c.width/2),430-c.height+30)) for j,c in enumerate(w.cutw(n,265) for n in ws)]; P[k]=g
        P['ln']=[(-430,120),(-300,80),(-180,105),(-60,40),(60,55),(190,-40),(300,-25),(430,-150)]
    def hook(cv,t):
        o=1-cl((t-S0+.14)/.14); [w.paste(cv,x,MID,345+i*160,o,1.04-.04*e(t/.25)) for i,x in enumerate(P['ht'])]
        r=w.back(cl((t-.12)/.42)); D=P['dg']; cw=214; y=950; x0=MID-1.5*cw
        for j,c in enumerate('202'): w.paste(cv,D[c],x0+j*cw,y,o)
        h=400; z=Image.new('RGBA',(300,h)); q=min(max(r,0),1.08)
        for c,yy in (('6',h/2-q*h),('7',h/2+h-q*h)): i=D[c]; z.paste(i,(150-i.width//2,round(yy-i.height/2)),i)
        w.paste(cv,z,x0+3*cw,y,o); w.paste(cv,P['lab'],MID,685,o); u=t-.5; w.pop(cv,P['hj'],MID,1270,u,o*1.)
        if V==1 or C.get('chart'):   # a line that climbs with the year
            k=e((t-.5)/1.1); L=Image.new('RGBA',(1080,360)); d=ImageDraw.Draw(L); pt=[(540+x,210+yy) for x,yy in P['ln']]; n=k*(len(pt)-1); i=int(n); q=pt[:i+1]+([(pt[i][0]+(pt[i+1][0]-pt[i][0])*(n-i),pt[i][1]+(pt[i+1][1]-pt[i][1])*(n-i))] if i<len(pt)-1 else [])
            if len(q)>1: d.line(q,fill=M+(255,),width=9,joint='curve'); a=q[-1]; d.ellipse((a[0]-15,a[1]-15,a[0]+15,a[1]+15),fill=W+(255,))
            w.paste(cv,L,MID,1425,o*.8)
    def rows(cv,t):
        """the list: two open prices, the others locked"""
        o=1-cl((t-S0+.14)/.14); [w.paste(cv,x,MID,(290,425)[i],o,1.04-.04*e(t/.25)) for i,x in enumerate(P['ht'])]
        w.paste(cv,P['rl'],MID,528,o)
        for i in range(len(C['rows'])): z=t-.25-.32*i; q=e(z/.28); w.paste(cv,P['r%d'%i],MID+(1-q)*200,652+i*196,q*o)
    def item(cv,i,t,t1):
        s=IT[i]; t0=S[i]; d=t-t0; o=1-cl((t-t1+.13)/.13); q=e(d/.3)*o; w.head(cv,t); ta,tb=at(s['was'])-.08,at(s['now'])-.08
        v=s['a']+(s['b']-s['a'])*e((t-tb)/.75); new=lambda:col('ROLEX RETAIL 2027',f'{round(v/50)*50 if v<s["b"] else s["b"]:,}',M); hl=.5+.5*cl((t-tb-.7)/.1)
        if V==0:
            w.paste(cv,P[i],MID,715+math.sin(d*1.8)*4,q,1.05-.05*e(d/.35)+.004*d); w.paste(cv,P['n%d'%i],MID,1135,e((d-.08)/.25)*o); w.paste(cv,P['s%d'%i],MID,1200,e((d-.16)/.25)*o)
            if t>=ta: k=e((t-ta)/.25)*o; w.paste(cv,P['g1'],MID,1385,k); w.paste(cv,P['a%d'%i],MID-225,1385,k*(1-.35*cl((t-tb)/.3)))
            if t>=tb: w.paste(cv,new(),MID+225,1385,e((t-tb)/.2)*o)
            w.pop(cv,P['u%d'%i],MID,975,t-tb-.75,o)
        else:
            x=300; w.paste(cv,P[i],x-(1-e(d/.35))*260,950+math.sin(d*1.8)*4,q,1+.004*d); w.paste(cv,P['n%d'%i],MID,395,e((d-.08)/.25)*o); w.paste(cv,P['s%d'%i],MID,462,e((d-.16)/.25)*o)
            if t>=ta: k=e((t-ta)/.25); w.paste(cv,P['g2'],752+(1-k)*120,700,k*o); w.paste(cv,P['a%d'%i],752+(1-k)*120,700,k*o*(1-.3*cl((t-tb)/.3)))
            if t>=tb: k=e((t-tb)/.25); w.paste(cv,P['g3'],752+(1-k)*120,980,k*o); w.paste(cv,new(),752+(1-k)*120,980,k*o)
            w.pop(cv,P['u%d'%i],745,1200,t-tb-.75,o)
    def tease(cv,t):
        o=1-cl((t-E0+.13)/.13); [w.paste(cv,x,MID,(285,400)[i],e((t-T0-.05*i)/.2)*o) for i,x in enumerate(P['tt'])]
        for i,a in enumerate(TA):
            z=t-a
            if z>0: q=e(z/.28); w.paste(cv,P['t%d'%i],*((MID+(1-q)*160,645+i*352) if V==0 else (MID+(i-1)*318,1030+(1-q)*160)),q*o,1+.03*max(0,1-abs(z-.3)/.12))
    def end(cv,t):
        if t<E1:
            u=t-E0; o=1-cl((t-E1+.14)/.14); [w.paste(cv,x,MID,330+i*122,e((u-.06*i)/.25)*o) for i,x in enumerate(P['e1'])]; w.paste(cv,w.T.laptop(u*1.3+5),MID,870+(1-e(u/.35))*240,e(u/.35)*o,.86)
            w.pop(cv,P['eu'],285,1400,t-at('what went up')+.08,o); w.pop(cv,P['es'],700,1400,t-at('what stayed the')+.08,o); return
        [w.paste(cv,x,MID,(280,392)[i],e((t-E1-.05*i)/.2)) for i,x in enumerate(P['ej'])]
        if t<E2: u=t-E1; o=1-cl((t-E2+.14)/.14); w.paste(cv,w.biolink.phone(u,E2-E1),MID,1010+(1-e(u/.3))*240,e(u/.3)*o)
        elif t<E3: u=t-E2; o=1-cl((t-E3+.14)/.14); w.paste(cv,w.T.laptop(u*1.6+1),MID,960+(1-e(u/.3))*200,e(u/.3)*o,.9)
        else:
            for k,y,a in (('buy',740,GB),('skip',1215,SA)):
                z=t-a+.1
                if z>0: w.paste(cv,P[k],MID,y+(1-e(z/.3))*140,e(z/.3))
    def draw(cv,t):
        if t<S0: (rows if C.get('rows') else hook)(cv,t)
        elif t<T0: i=max(j for j,x in enumerate(S) if t>=x); item(cv,i,t,(S+[T0])[i+1])
        elif t<E0: tease(cv,t)
        else: end(cv,t)
    def cover(cv):
        a,b=[w.cutw(s['w'],680) for s in IT]; w.paste(cv,a,MID-205,905,1); w.paste(cv,b,MID+205,905,1); w.L.paste(cv,(lambda u:u.resize((round(u.width*1.3),round(u.height*1.3)),Image.LANCZOS))(up(C['jump'])),MID,1580)
    def sfx(n,SR):
        """soft ticks while the 2027 price climbs + the two phone taps"""
        v=np.zeros(n+SR,'f4')
        def tk(t,f,a,dc):
            x=np.arange(int(.08*SR))/SR; i=int(t*SR); v[i:i+len(x)]+=np.sin(2*np.pi*f*x)*np.exp(-x/dc)*a
        for s in IT:
            b=at(s['now'])-.08; [tk(b+.07*k,1500+60*k,.07,.006) for k in range(10)]; tk(b+.78,880,.16,.05); tk(b+.84,1320,.13,.06)
        [(tk(a+.05,420,.20,.035),tk(a+.12,620,.14,.03)) for a in TA]
        [tk(.3+.32*i,900-90*i,.14,.03) for i in range(len(C.get('rows',[])))]
        k=w.TMP+w.NAME+'_tp.wav'; w.biolink.taps(k,n/SR,E1,E2-E1); x=np.frombuffer(w.subprocess.check_output(['ffmpeg','-v','error','-i',k,'-ac','1','-ar',str(SR),'-f','s16le','-']),'<i2').astype('f4')/32768; v[:min(n,len(x))]+=x[:n]; return v[:n]
    R.init,R.draw,R.cover,R.sfx=init,draw,cover,sfx; R.P,R.item,R.tease,R.up,R.lockbar,R.S,R.T0,R.E0=P,item,tease,up,lockbar,S,T0,E0; return R

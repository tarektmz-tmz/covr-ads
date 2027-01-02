"""Price reels 5 to 7 (Tarek 2 Jan 2027): percent hook, locked prices, market chart, "real dealers", guide. kind='p27b' of win.py. Uses the scenes of p27.py."""
import math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import p27
def get(w):
    B=p27.get(w); C,M,W,G,MID,cl,e,paste,pop=w.C,w.MINT,w.WHITE,w.GREY,w.MID,w.cl,w.e,w.paste,w.pop; P=B.P; Q={}
    def at(p):
        try: return w.at(p)
        except KeyError: return 1e9
    SC=sorted([(at(p)-.1 if p else 0.,f) for p,f in C['sc']]); ends=[x[0] for x in SC[1:]]+[w.TOTAL+9]
    F=lambda s,c,z,wd=900: w.fitl([(s,c)],z,wd)
    def init():
        B.init(); f=w.osw(470); Q['n']={k:w.TI([(f'{k}%',M)],f) for k in range(C.get('pct',0)+1)}; Q['up']=w.fitl([('UP TO',W)],120,500)
        Q['t']=[w.fitl(p,150,900) for p in C['title']]; Q['lab']=F('ROLEX RETAIL: 2026 VS 2027',G,48,800)
        Q['jn']=[w.fitl([('JOIN ',W),('OUR GUIDE',M)],112,900),F('LINK IN BIO',W,84)]
        Q['rd']=[F('WE ARE',W,110),F('REAL DEALERS',M,170)]; Q['rs']=F('ADVANCE WATCH CO  ·  DUBAI',G,50,800)
        for i,z in enumerate(C.get('grid',[])):
            g=w.glass(440,560,(150,160,156),32); c=w.cutw(z[0],390); g.alpha_composite(c,(round(220-c.width/2),round(205-c.height/2))); x=w.fitl([(z[1],W)],46,400); g.alpha_composite(x,((440-x.width)//2,400)); g.alpha_composite(B.lockbar(390,86,'IN THE GUIDE'),(25,458)); Q['g%d'%i]=g
        if C.get('one'): o=C['one']; Q['ow']=w.cutw(o[0],800); Q['on']=w.fitl(o[1],78,900); Q['os']=w.TI([(o[2],G)],w.ImageFont.truetype(w.L.INTER_M,33)); Q['op']=B.up(o[3]); Q['op']=Q['op'].resize((round(Q['op'].width*1.7),round(Q['op'].height*1.7)),Image.LANCZOS)
        Q['see']=[w.fitl([('SEE WHAT THE',W)],100,900),w.fitl([('PRICES ARE NOW',M)],100,900)]; Q['every']=[w.fitl([('2026 VS 2027',M)],120,900),F('PRICES FOR EVERY WATCH',W,80)]
        Q['ct']=[F('WHAT USUALLY',W,110),F('HAPPENS NEXT',M,110)]; Q['now']=w.fitl([('NOW IS THE TIME',M)],110,900); Q['nl']=B.up('YOU ARE HERE'); Q['mr']=F('ROLEX RETAIL',G,42,360); Q['mm']=F('MARKET PRICE',M,42,360); Q['mo']=[F(x,G,40,200) for x in ('JAN','FEB','MAR')]; Q['jump']=B.up('UP TO 15%')
        lg=w.A['awc']; Q['lg']=lg.resize((round(lg.width*2.6),round(lg.height*2.6)),Image.LANCZOS)
    def pct(cv,u,o,t0):
        [paste(cv,x,MID,330+i*150,o,1.04-.04*e(u/.25)) for i,x in enumerate(Q['t'] if not C.get('t2') else Q.setdefault('t2',[w.fitl(p,150,900) for p in C['t2']]))]; paste(cv,Q['up'],MID,690,o*e((u-.1)/.2)); n=round(C['pct']*e((u+.25)/1.15)); z=1+.05*max(0,1-abs(u-1.0)/.15); paste(cv,Q['n'][n],MID,985,o,z); paste(cv,Q['lab'],MID,1290,o)
        k=e((u-.2)/1.3); L=Image.new('RGBA',(1080,300)); d=ImageDraw.Draw(L); pt=[(110,240),(260,200),(400,222),(540,150),(680,172),(820,92),(960,34)]; n=k*6; i=min(5,int(n)); q=pt[:i+1]+[(pt[i][0]+(pt[i+1][0]-pt[i][0])*(n-i),pt[i][1]+(pt[i+1][1]-pt[i][1])*(n-i))]; d.line(q,fill=M+(255,),width=9,joint='curve'); a=q[-1]; d.ellipse((a[0]-15,a[1]-15,a[0]+15,a[1]+15),fill=W+(255,)); paste(cv,L,MID,1445,o*.85)
    def chance(cv,u,o,t0):
        [paste(cv,x,MID,(420,640)[i],o,1.04-.04*e(u/.25)) for i,x in enumerate(Q['t'])]; paste(cv,Q['lab'],MID,800,o); pop(cv,Q['jump'],MID,1000,u-at('by up to')+t0+.1 if at('by up to')<1e8 else u-.5,o)
        for j,c in enumerate(C['trio']): x=Q.setdefault('tr%d'%j,w.cutw(c,430)); paste(cv,x,MID+(j-1)*315,1300+5*math.sin(u*2+j),o*e((u-.08*j)/.3))
    def one(cv,u,o,t0):
        w.head(cv,0); q=e(u/.3)*o; paste(cv,Q['ow'],MID,735+4*math.sin(u*1.8),q,1.05-.05*e(u/.35)+.006*u); paste(cv,Q['on'],MID,1190,e((u-.08)/.25)*o); paste(cv,Q['os'],MID,1258,e((u-.16)/.25)*o); pop(cv,Q['op'],MID,1420,t0+u-at(C['one'][4])+.1,o)
    def grid(cv,u,o,t0):
        [paste(cv,x,MID,(262,372)[i],e((u-.05*i)/.2)*o) for i,x in enumerate(Q['gt'] if 'gt' in Q else Q.setdefault('gt',[w.fitl(p,92,900) for p in C['gtx']]))]
        for i in range(4): z=u-.1-.18*i; q=e(z/.28); paste(cv,Q['g%d'%i],MID+(-232,232)[i%2],(725,1250)[i//2]+(1-q)*120,q*o*.999,.92)
    def items(cv,u,o,t0): t=t0+u; i=max([j for j,x in enumerate(B.S) if t>=x-.03] or [0]); B.item(cv,i,max(t,B.S[i]),(B.S+[B.T0])[i+1])
    def tease(cv,u,o,t0): B.tease(cv,t0+u)
    def deal(cv,u,o,t0):
        paste(cv,Q['lg'],MID,560,e(u/.3)*o); z=t0+u-at("We're real")+.1; paste(cv,Q['rd'][0],MID,880,e(z/.2)*o); pop(cv,Q['rd'][1],MID,1060,z-.05,o); paste(cv,Q['rs'],MID,1230,e((z-.25)/.3)*o)
    def see(cv,u,o,t0): [paste(cv,x,MID,(290,415)[i],e((u-.05*i)/.2)*o) for i,x in enumerate(Q['see'])]; paste(cv,w.T.laptop(u*1.5+4),MID,960+(1-e(u/.35))*240,e(u/.35)*o,.9)
    def jn(cv,o,u): [paste(cv,x,MID,(280,392)[i],e((u-.05*i)/.2)*o) for i,x in enumerate(Q['jn'])]
    def join(cv,u,o,t0): jn(cv,o,u); D=min(ends[[x[0] for x in SC].index(t0)],w.TOTAL+.3)-t0; paste(cv,w.biolink.phone(u,D),MID,1010+(1-e(u/.3))*240,e(u/.3)*o)
    def rows(cv,u,o,t0,top=None):
        [paste(cv,x,MID,(290,410)[i],e((u-.05*i)/.2)*o) for i,x in enumerate(Q[top or 'every'])]; paste(cv,P['rl'],MID,516,o)
        for i in range(len(C['rows'])): z=u-.15-.2*i; q=e(z/.28); paste(cv,P['r%d'%i],MID+(1-q)*200,645+i*196,q*o)
    def last(cv,u,o,t0): rows(cv,u,o,t0,'jn')
    def chart(cv,u,o,t0):
        """his view of the market, no numbers: retail jumps on 1 January, the market usually follows later"""
        t=t0+u; now=at(C.get('ca',("That's why",))[0])-.1; hd=Q['ct'] if t<now else None
        if hd: [paste(cv,x,MID,(300,430)[i],e((u-.05*i)/.2)*o) for i,x in enumerate(hd)]
        else: paste(cv,Q['now'],MID,360,e((t-now)/.2)*o,1+.05*max(0,1-abs(t-now-.2)/.15))
        [paste(cv,Q.setdefault('cg%d'%i,w.glass(920,h,(150,160,156),36)),MID,y,e((u-.1*i)/.3)*o) for i,(y,h) in enumerate(((680,290),(1160,620)))]; L=Image.new('RGBA',(1080,1920)); d=ImageDraw.Draw(L); X0,X1=150,930
        for i,x in enumerate((250,540,830)): paste(cv,Q['mo'][i],x,1420,e(u/.3)*o)
        d.line((X0,1370,X1,1370),fill=(255,255,255,90),width=3); k=e((u-.1)/.6)
        rx=X0+(X1-X0)*k; d.line([(X0,790),(200,790),(200,670)]+([(rx,670)] if rx>200 else []),fill=(225,228,226,255),width=10,joint='curve')
        s1,s2=[at(x)-.1 for x in C.get('cb2',('usually stay','Then, over'))]; a=cl((t-s1)/C.get('cq',1.3)); b=e((t-s2)/C.get('cs',2.2)); pt=[(X0,1180)]
        fx=X0+(430-X0)*a; pt.append((fx,1180))
        if b>0: pt+=[(430+(X1-20-430)*q,1180-(1180-960)*(q**1.5)) for q in np.linspace(0,b,40)]
        if t>=s1: d.line([tuple(p) for p in pt],fill=M+(255,),width=13,joint='curve'); p=pt[-1]; d.ellipse((p[0]-17,p[1]-17,p[0]+17,p[1]+17),fill=W+(255,))
        if t>=now: r=22+14*abs(math.sin((t-now)*4)); d.line((262,1180,262,1320),fill=M+(255,),width=5); d.ellipse((262-r,1180-r,262+r,1180+r),outline=M+(255,),width=7); d.ellipse((250,1168,274,1192),fill=W+(255,))
        L.putalpha(L.getchannel('A').point(lambda v:int(v*o))); cv.alpha_composite(L); paste(cv,Q['mr'],MID,590,e((u-.5)/.3)*o); paste(cv,Q['mm'],MID,905,e((t-s1-.3)/.3)*o)
        if t>=now: pop(cv,Q['nl'],345,1300,t-now-.1,o)
    chart2=lambda cv,u,o,t0:chart(cv,u,o,t0)
    FN=dict(chart2=chart2,pct=pct,chance=chance,one=one,grid=grid,items=items,tease=tease,deal=deal,see=see,join=join,rows=rows,last=last,chart=chart)
    def draw(cv,t):
        i=max(j for j,x in enumerate(SC) if t>=x[0]); t0,f=SC[i]; o=1-cl((t-ends[i]+.13)/.13); FN[f](cv,t-t0,o,t0)
    def cover(cv):
        a,b=[w.cutw(n,680) for n in C['cov']]; paste(cv,a,MID-205,905,1); paste(cv,b,MID+205,905,1); u=B.up(C['badge']); paste(cv,u.resize((round(u.width*1.3),round(u.height*1.3)),Image.LANCZOS),MID,1580)
    def sfx(n,SR):
        v=np.zeros(n+SR,'f4')
        def tk(t,f,a,dc):
            if not 0<=t<n/SR-.1: return
            x=np.arange(int(.08*SR))/SR; i=int(t*SR); v[i:i+len(x)]+=np.sin(2*np.pi*f*x)*np.exp(-x/dc)*a
        for (t0,f),t1 in zip(SC,ends):
            if t0>1e8: continue
            if f=='pct': [tk(.05+.075*k,900+55*k,.08,.007) for k in range(12)]; tk(1.0,880,.17,.05); tk(1.06,1320,.13,.06)
            if f=='one': b=at(C['one'][4]); tk(b,880,.16,.05); tk(b+.06,1320,.13,.06)
            if f=='grid': [(tk(t0+.2+.18*i,420,.18,.035),tk(t0+.27+.18*i,620,.12,.03)) for i in range(4)]
            if f in ('rows','last'): [tk(t0+.2+.2*i,900-90*i,.12,.03) for i in range(len(C['rows']))]
            if f=='items': [( [tk(at(s['now'])-.08+.07*k,1500+60*k,.07,.006) for k in range(10)],tk(at(s['now'])+.7,880,.16,.05),tk(at(s['now'])+.76,1320,.13,.06)) for s in C['its']]
            if f=='tease': [(tk(at(x[2])-.05,420,.2,.035),tk(at(x[2])+.02,620,.14,.03)) for x in C['tz']]
            if f=='join':
                k=w.TMP+w.NAME+'_tp.wav'; w.biolink.taps(k,n/SR,t0,min(t1,n/SR+.3)-t0); x=np.frombuffer(w.subprocess.check_output(['ffmpeg','-v','error','-i',k,'-ac','1','-ar',str(SR),'-f','s16le','-']),'<i2').astype('f4')/32768; v[:min(n,len(x))]+=x[:n]
        return v[:n]
    class R: pass
    R.init,R.draw,R.cover,R.sfx=init,draw,cover,sfx; R.B,R.FN,R.SC,R.ends,R.Q,R.at=B,FN,SC,ends,Q,at; return R

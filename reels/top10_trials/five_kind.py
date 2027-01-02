"""five_tests: 5 checks on a used watch (Datejust Jubilee sag, Submariner bezel, crown, date, Daytona reset). Real store photos, moving parts cut from them. Used by win.py (kind='five')."""
import math,random
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageChops
def get(w):
    R=type('K',(),{})(); P={}; SPL=w.C.get('only')   # only = one part of the 5 checks (parts in win_reels.py); phrases that are not said are 'never' (1e5)
    def at(p):
        try: return w.at(p)
        except KeyError: return 1e5
    MID=w.MID; e=w.e; W,M,RD=w.WHITE,w.MINT,w.RED; D=w.HERE+'five_tests/'; L=Image.LANCZOS; BI=Image.BICUBIC
    ST=[at(x)-.08 for x in (('Rotate','Wind','Move','Got a','Failing','So before','What is the date on') if SPL else ('Two','Three','Four','Five Got','Failing','So before','What is the date on'))]; ORD=w.C['checks'] if w.C.get('checks') else ({'bracelet':[0],'bezel':[1,2],'date':[3,4]}[SPL] if SPL else [0,1,2,3,4])
    if SPL and ORD[0]!=0: ST[ORD[0]-1]=-1   # checks in win_reels = any list of NM, in the order he says them (5 = the card)
    NM=['THE BRACELET','THE BEZEL','THE CROWN','THE DATE','THE CHRONOGRAPH','THE GUARANTEE CARD']; Z=.58
    F0=min(ST)   # end of the bracelet check
    def poly(size,pts,r=.7):
        m=Image.new('L',size); ImageDraw.Draw(m).polygon(pts,fill=255); return m.filter(ImageFilter.GaussianBlur(r))
    def inpaint(im,mask,r=5):
        a=np.array(im.convert('RGB')); a=cv2.inpaint(a,np.array(mask.point(lambda v:255 if v>20 else 0)),r,cv2.INPAINT_TELEA); o=Image.fromarray(a).convert('RGBA'); o.putalpha(im.getchannel('A')); return o
    def lift(im,m): o=im.copy(); o.putalpha(ImageChops.darker(m,im.getchannel('A'))); return o
    def turn(base,sp,deg,c,sh=9):   # hand sprite with a soft shadow
        h=sp.rotate(-deg,BI,center=c); s=Image.new('RGBA',h.size,(0,0,0,255)); s.putalpha(h.getchannel('A').filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.5))); base.paste(s,(sh//2,sh),s); base.alpha_composite(h)
    # ---- Datejust on its side: rigid Jubilee links along a curve
    def initdj():
        im=Image.open(D+'dj.png'); al=im.getchannel('A'); m=Image.new('L',im.size,0); d=ImageDraw.Draw(m); d.rectangle((0,236,972,1312),fill=255); d.rectangle((0,0,215,1892),fill=0) if 0 else None
        hd=im.copy(); hd.putalpha(ImageChops.darker(al,m)); P['djhead']=hd.crop((0,236,972,1312)).resize((round(972*Z),round(1076*Z)),L)
        rows=[im.crop((180,1312,780,1437)),im.crop((180,1437,780,1557))]; P['rows']=[]
        for k in range(16):
            r=rows[k%2]; b=r.getchannel('A').getbbox(); r=r.crop((b[0],0,b[2],r.height)); wd=472*(.982**k)*Z; r=r.resize((round(wd),round(124*Z)+3),L); P['rows'].append(r.rotate(90,expand=True))
        up=[im.crop((180,138,780,236)),im.crop((180,62,780,138))]; P['up']=[]
        for k in range(8):
            r=up[0]; b=r.getchannel('A').getbbox(); r=r.crop((b[0],0,b[2],r.height)); P['up'].append(r.resize((round(472*(.982**k)*Z),round(124*Z)+3),L).rotate(90,expand=True))
    def strap(cv,rows,x,y,sd,droop,gap,n):
        """rows from (x,y) to the side sd (+1 right), total bend = droop degrees, gap = extra space between links"""
        th=0; stp=124*Z+gap; tiles=[]
        for k in range(n):
            th=math.radians(droop*((k+1)/n)**.8); x2=x+sd*math.cos(th)*stp; y2=y+math.sin(th)*stp; tiles.append((rows[k],(x+x2)/2,(y+y2)/2,-sd*math.degrees(th))); x,y=x2,y2
        for r,a,b,g in reversed(tiles):
            q=r.rotate(g,BI,expand=True); X,Y=round(a-q.width/2),round(b-q.height/2)
            if X<cv.width and Y<cv.height and X+q.width>0 and Y+q.height>0:
                sx,sy=max(0,-X),max(0,-Y); cv.alpha_composite(q.crop((sx,sy,q.width,q.height)),(X+sx,Y+sy))
    def side(droop,gap,n=10,cx=250,cy=760,up=6,ww=1080):   # the whole watch lying on its side on a transparent layer
        o=Image.new('RGBA',(ww,w.H)); strap(o,P['rows'],cx+(1312-756)*Z-6,cy,1,droop,gap,n); strap(o,P['up'],cx-(756-236)*Z+6,cy,-1,droop*.8,gap,up)
        h=P['djhead'].rotate(90,expand=True); X,Y=round(cx-(756-236)*Z),round(cy-486*Z+(486-458)*Z); sx=max(0,-X); o.alpha_composite(h.crop((sx,0,h.width,h.height)),(X+sx,Y)); return o
    def shadow(o,a=.5): s=Image.new('RGBA',o.size,(0,0,0,255)); s.putalpha(o.getchannel('A').filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*a))); r=Image.new('RGBA',o.size); r.paste(s,(8,24),s); r.alpha_composite(o); return r
    def spring(x): return 0 if x<=0 else 1-math.exp(-5.5*x)*math.cos(11*x)
    # ---- Datejust hands + date
    C1=(458,756)
    def initdate():
        im=Image.open(D+'dj.png'); S=im.size; o=378; q=lambda p:[(x,y+o) for x,y in p]
        hp=q([(293,272),(307,259),(386,308),(470,355),(515,402),(494,427),(440,388),(372,330)]); mp=q([(728,236),(725,262),(560,346),(478,392),(424,422),(400,402),(440,362),(545,318),(645,262)])
        fat=lambda p,r:poly(S,p,.1).point(lambda v:255 if v>20 else 0).filter(ImageFilter.MaxFilter(r))
        sec=Image.new('L',S); d=ImageDraw.Draw(sec); d.line((466,275+o,458,378+o,426,690+o),fill=255,width=7); d.line((464,280+o,459,370+o),fill=255,width=15)
        top=lift(im,ImageChops.lighter(sec,(lambda m:(ImageDraw.Draw(m).ellipse((C1[0]-20,C1[1]-20,C1[0]+20,C1[1]+20),fill=255),m)[1])(Image.new('L',S))).filter(ImageFilter.GaussianBlur(.6)))
        base=im.copy(); rot=im.rotate(180,BI,center=C1); mm=ImageChops.lighter(fat(hp,17),fat(mp,17)); base.paste(rot,(0,0),mm.filter(ImageFilter.GaussianBlur(2)))
        c=Image.new('L',S); d=ImageDraw.Draw(c); d.ellipse((C1[0]-78,C1[1]-78,C1[0]+78,C1[1]+78),fill=255); base=inpaint(base,ImageChops.lighter(c,fat([(466,275+o),(470,275+o),(462,378+o),(454,378+o)],9)),4); base.putalpha(im.getchannel('A'))
        P.update(dbase=base,dh=lift(im,poly(S,hp)),dm=lift(im,poly(S,mp)),dtop=top)
        # date window: numbers on a moving disc
        f=ImageFont.truetype(w.L.INTER_M,62); P['num']={}
        for n in (28,29):
            t=Image.new('RGBA',(110,66),(238,238,238,255)); d=ImageDraw.Draw(t); b=d.textbbox((0,0),str(n),font=f); x=Image.new('RGBA',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(x).text((-b[0],-b[1]),str(n),font=f,fill=(30,34,38)); x=x.resize((88,48),L); t.alpha_composite(x,(11,9)); P['num'][n]=t
    def dj(h24,roll,sec=True):
        """h24 = minutes since noon, roll 0..1 = date disc from 28 to 29"""
        im=P['dbase'].copy(); d=Image.new('RGBA',(110,132)); d.paste(P['num'][28],(0,66)); d.paste(P['num'][29],(0,0)); y=round(66*(1-roll)); win=d.crop((0,y,110,y+66)); im.paste(win,(634,352+378))
        turn(im,P['dh'],h24*.5-305.6,C1); turn(im,P['dm'],h24*6-63.9,C1); im.alpha_composite(P['dtop']); return im
    # ---- Daytona hand + pushers
    C2=(453,745)
    def initdt():
        im=Image.open(D+'dt.png').convert('RGBA'); S=im.size; base=Image.open(D+'dt_clean.png').convert('RGBA')   # dt_clean.png: dial without the seconds hand (dt_clean.py)
        cap=Image.new('L',S); ImageDraw.Draw(cap).ellipse((C2[0]-15,C2[1]-15,C2[0]+15,C2[1]+15),fill=255); P['tcap']=lift(im,cap.filter(ImageFilter.GaussianBlur(.6)))
        k=3; h=Image.new('RGBA',(S[0]*k,900*k)); d=ImageDraw.Draw(h); cx,cy=C2[0]*k,450*k
        pts=lambda p:[(cx+x*k,cy+y*k) for x,y in p]
        d.polygon(pts([(-3.4,95),(-3.4,-300),(0,-306),(3.4,-300),(3.4,95)]),fill=(70,74,80,255)); d.polygon(pts([(-2,94),(-2,-298),(.2,-303),(.2,94)]),fill=(214,218,222,255)); d.polygon(pts([(-9,-262),(0,-300),(9,-262),(0,-270)]),fill=(70,74,80,255)); d.ellipse((cx-9*k,cy+84*k,cx+9*k,cy+102*k),fill=(70,74,80,255)); d.ellipse((cx-22*k,cy-22*k,cx+22*k,cy+22*k),fill=(120,124,130,255)); d.ellipse((cx-19*k,cy-19*k,cx+19*k,cy+19*k),fill=(222,225,228,255))
        h=h.resize((S[0],900),L); f=Image.new('RGBA',S); f.alpha_composite(h,(0,C2[1]-450)); P['th']=f
        P['tbase']=base; P['push']=[im.crop((848,b0,960,b1)) for b0,b1 in ((445,600),(910,1070))]
    def dt(ang,p1=0,p2=0):
        im=P['tbase'].copy()
        turn(im,P['th'],ang,C2,8); im.alpha_composite(P['tcap']); return im
    # ---- gears
    def gear(r,n,col,hole=6):
        k=2; s=int((r+14)*2*k); yy,xx=np.mgrid[0:s,0:s]-s/2; a=np.arctan2(yy,xx); q=np.hypot(xx,yy)/k; tri=np.clip(1.6*np.cos(a*n),-1,1); edge=r+7*tri; body=np.clip((edge-q)*k,0,1)
        sp=((q>r*.27)&(q<r*.74)&(np.abs(((a*hole/(2*np.pi))%1)-.5)<.5-10/np.maximum(q,1)*hole/6.28)); mask=body*(1-cv2.GaussianBlur(sp.astype('f4'),(0,0),1.1)); mask*=np.clip((q-r*.07)*k,0,1)
        lum=.72+.2*np.cos(2*a-.9)+.07*np.cos(5*a+1); lum+=.28*np.exp(-((q-r*.93)/2.2)**2)-.25*np.exp(-((q-r*.86)/2)**2)+.22*np.exp(-((q-r*.77)/1.8)**2)+.05*np.sin(q*1.9)
        rgb=np.clip(np.array(col)[None,None]*lum[...,None],0,255); jw=q<r*.12; rgb[jw]=np.array((190,34,62))*(.8+.5*np.clip((-xx[jw]-yy[jw])/(r*.2*k)+.4,0,1))[:,None]; mask=np.maximum(mask,jw*1.)
        return Image.fromarray(np.dstack([rgb,mask*255]).astype('uint8')).resize((s//k,s//k),L)
    def initgear():
        P['g']=[gear(240,40,(226,184,112)),gear(138,23,(206,210,214),5),gear(96,16,(226,184,112),4)]
        rd=random.Random(4); P['grit']=[(rd.uniform(-1,1),rd.uniform(-1,1),rd.randint(5,13),rd.random()) for _ in range(75)]
        g=w.glass(900,760,(120,130,126),40,(12,18,17,240)); m=Image.new('L',g.size); ImageDraw.Draw(m).rounded_rectangle((3,3,896,756),38,fill=255); P['gp']=g; P['gpm']=m
    def gears(t,bad):
        u=t; a=u*62
        if bad: a=u*20+7*math.sin(u*41)*max(0,math.sin(u*13)); 
        c=P['gp'].copy(); ov=Image.new('RGBA',c.size); X1,Y1=290,390; r=[240,138,96]
        a2=math.radians(-12); X2,Y2=X1+math.cos(a2)*(r[0]+r[1]+4),Y1+math.sin(a2)*(r[0]+r[1]+4); a3=math.radians(98); X3,Y3=X2+math.cos(a3)*(r[1]+r[2]+4),Y2+math.sin(a3)*(r[1]+r[2]+4)
        for g,x,y,k,f in ((0,X1,Y1,1,0),(1,X2,Y2,-40/23,3),(2,X3,Y3,40/16,6)):
            j=(3*math.sin(u*57+g) if bad else 0); q=P['g'][g].rotate(-(a*k)+f,BI); s=Image.new('RGBA',q.size,(0,0,0,255)); s.putalpha(q.getchannel('A').filter(ImageFilter.GaussianBlur(7)).point(lambda v:int(v*.6))); px,py=round(x-q.width/2+j),round(y-q.height/2); ov.paste(s,(px+6,py+12),s); ov.alpha_composite(q,(px,py))
        if bad:
            d=ImageDraw.Draw(ov); mx,my=X1+math.cos(a2)*r[0],Y1+math.sin(a2)*r[0]
            for i,(gx,gy,s,v) in enumerate(P['grit']):
                f=(u*.9+v)%1; x=mx+gx*(60+150*f)+4*math.sin(u*50+i); y=my-90+gy*70+f*330*v; k=(60+int(70*v),50+int(56*v),38+int(40*v)); d.polygon([(x-s,y),(x-s*.2,y-s),(x+s,y-s*.3),(x+s*.5,y+s*.8)],fill=k+(255,),outline=(20,16,12,255))
        ov.putalpha(ImageChops.darker(ov.getchannel('A'),P['gpm'])); c.alpha_composite(ov); return c
    # ---- Submariner
    def initsub():
        T=w.T; O=w.OWN; O.setup(T); keep=(T.at,T.head,T.pill,T.C,T.D); T.D=w.HERE+'sub_bezel/'; T.at=lambda p:0; T.head=lambda *a:None; T.pill=lambda *a:None; T.C=dict(hook=('','')); O.initsub(); T.at,T.head,T.pill,T.C,T.D=keep; P['Q']=O.Q; P['O']=O
    def sub(a,dx=0):
        Q,O=P['Q'],P['O']; im=Q['base'].copy(); r=Q['ring'].rotate(a,BI,center=(O.CX,O.CY)); 
        if dx: im.alpha_composite(r)
        im.alpha_composite(r if not dx else ImageChops.offset(r,round(dx),0)); s=Image.new('RGBA',im.size,(0,0,0,255)); s.putalpha(Q['hand'].getchannel('A').filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.5))); im.paste(s,(5,9),s); im.alpha_composite(Q['hand']); im.alpha_composite(Q['top']); c=im.crop((0,268,im.width,1248)); c.putalpha(ImageChops.multiply(c.getchannel('A'),Q['fade'])); return c.resize((round(c.width*.93),round(c.height*.93)),Image.BILINEAR)
    CL=[at('Rotate')+.02+.17*i for i in range(4)]+[at('each')+.13*i for i in range(8)]
    def bez(t):
        a=0
        for c in CL: a+=9*e((t-c)/.07)
        return a
    def pl(t,ok): # pill with tick or cross
        c=M if ok else RD; x=w.fitl([(t,W)],62,660); g=w.glass(x.width+160,112,c,56); g.alpha_composite(x,(44,56-x.height//2)); g.alpha_composite(w.tick(72,ok),(g.width-94,20)); return g
    def init():
        initdj(); initdate(); initdt(); initgear(); initsub()
        P['n']=[w.fitl(([(f'#{ORD.index(i)+1 if i in ORD else 0}  ',M)] if len(ORD)>1 else [])+[(x,W)],100,900) for i,x in enumerate(NM)]
        P['p']={k:pl(*v) for k,v in dict(chain=('LIKE A LOOSE CHAIN',False),str=('STRETCHED LINKS',False),ok1=('TIGHT',True),ok2=('SHARP CLICKS',True),play=('ANY PLAY?',False),smooth=('SMOOTH',True),sand=('SAND IN A GEARBOX',False),svc=('IT NEEDS A SERVICE',False),jump=('JUMPS IN ONE GO',True),stuck=('STUCK HALFWAY',False),zero=('RIGHT AT TWELVE',True)).items()}
        P['q']={k:w.pillt(v,c,c,62) for k,v,c in (('five','5 CHECKS BEFORE YOU BUY',M),('gent','WIND IT GENTLY',W),('start','START',M),('stop','STOP',W),('reset','RESET',M),('one','ONE FAIL? NOT THE END',W))}
        for h in ('10:10 PM',): pass
        P['q']['war']=w.pillt('5-YEAR WARRANTY STARTS HERE',M,M,60); P['yr']=[w.fitl([(x,W)],52,300) for x in ('DAY 1','5 YEARS')]
        g=w.glass(860,540,(196,160,90),40,(8,70,46,255)); d=ImageDraw.Draw(g); x=w.fitl([('GUARANTEE CARD',(232,206,140))],92,760); g.alpha_composite(x,(430-x.width//2,34)); f=ImageFont.truetype(w.L.INTER_M,40)
        for k,(a,bw) in enumerate((('Model',300),('Serial number',240))):
            d.text((60,188+k*84),a,font=f,fill=(205,222,212)); d.rounded_rectangle((800-bw,194+k*84,800,228+k*84),14,fill=(70,118,96,255))
        d.rounded_rectangle((44,382,816,496),22,fill=tuple(M)+(255,)); x=w.TI([('DATE OF PURCHASE:  ?',(8,40,28))],w.osw(76),shadow=False); g.alpha_composite(x,(430-x.width//2,439-x.height//2)); P['card']=g
        P['ch']={}
        for i in range(5):
            for s in ('ok','no'):
                k=Image.new('RGBA',(150,190)); k.alpha_composite(w.tick(120,s=='ok'),(15,0)); x=w.TI([(str(i+1),W)],w.osw(56)); k.alpha_composite(x,(75-x.width//2,126)); P['ch'][i,s]=k
        g=w.glass(620,560,(214,210,200),24,(250,248,242,255)); d=ImageDraw.Draw(g); d.rounded_rectangle((3,3,616,112),22,fill=(10,60,42,255)); x=w.TI([('REPAIR BILL',W)],w.osw(70),shadow=False); g.alpha_composite(x,(310-x.width//2,58-x.height//2)); f=ImageFont.truetype(w.L.INTER_M,38)
        for i,(a,b) in enumerate((('Bracelet','$$'),('Full service','$$$'),('Labour','$$'))): d.text((46,150+i*74),a,font=f,fill=(30,36,34)); d.text((574,150+i*74),b,font=f,fill=(30,36,34),anchor='ra'); d.line((46,208+i*74,574,208+i*74),fill=(214,210,200),width=3)
        x=w.TI([('WHO PAYS?',(196,40,34))],w.osw(100),shadow=False); g.alpha_composite(x,(310-x.width//2,465-x.height//2)); P['bill']=g
        P['who']=[]
        for a,ok in (('THE SELLER',True),('YOU',False)):
            c=M if ok else RD; g=w.glass(430,200,c,34); x=w.fitl([(a,W)],84,360); g.alpha_composite(x,(215-x.width//2,100-x.height//2)); P['who'].append((g,w.tick(110,ok)))
        P['end']=[w.fitl([('BEFORE YOU TALK PRICE',W)],96,900),w.fitl([('TIP IT ON ITS SIDE',M)],122,900)]
    def tlabel(m): h=int(m//60)%12 or 12; return w.pillt(f'{h}:{int(m%60):02d} '+('PM' if m<720 else 'AM'),W,M,70)
    def draw(cv,t):
        z=lambda p:t-at(p)+.06; o_=lambda end:1-w.cl((t-end+.13)/.13)
        if t<F0:
            td=at('drop')-.02; q=e((t-.1)/.75); dr=62*spring(t-td) if t<at('links')-.1 else 62; s2=at('links')-.12
            if t<s2:
                if q<1:   # tips over
                    c=side(0,0); P['tw']=c.crop((0,0,1080,1500)); k=c.rotate(-90*(1-q),BI,center=(250,760),translate=(round(290*(1-q)),round(160*(1-q)))); 
                else: c=k=side(dr,3.5*w.cl(dr/62)); 
                cv.alpha_composite(shadow(k).crop((0,0,1080,1760)),(0,160))
                for i,x in enumerate(w.A['title']): w.paste(cv,x,MID,315+i*138)
                w.pop(cv,P['p']['chain'],MID,1455,z('like a loose'))
            else:
                a=e((t-s2)/.3); o=o_(F0); w.paste(cv,w.A['head'],MID,262); w.paste(cv,P['n'][0],MID,385,a*o)
                for dr,gp,y,k,al in ((3,0,690,'ok1',a),(66,5,1110,'str',a)):
                    c=shadow(side(dr,gp,n=11,cx=320,cy=430,ww=1742)).resize((1080,1190),Image.BILINEAR); lay=Image.new('RGBA',cv.size); lay.alpha_composite(c.crop((0,0,1080,min(1190,1920-(y-267)))),(0,y-267)); lay.putalpha(lay.getchannel('A').point(lambda v:int(v*al*o))); cv.alpha_composite(lay)
                w.pop(cv,P['p']['ok1'],800,875,t-s2-.15,o); w.pop(cv,P['p']['str'],560,1470,z('stretched'),o)
            return
        i=max((j for j,s in enumerate(ST) if t>=s),key=lambda j:ST[j]); d=t-(0 if ST[i]<0 else ST[i]); end=min([x for x in ST+[w.GS[0]] if x>ST[i] and x<9e4]+[1e6]); o=o_(end) if end<1e5 else 1; HK=2.3 if ST[i]<0 else 0
        if t<HK:   # split reels open on the big title over the first check
            for k,x in enumerate(w.A['title']): w.paste(cv,x,MID,290+k*116,1-w.cl((t-HK+.13)/.13),.86)
        else:
            w.paste(cv,w.A['head'],MID,262)
            if i<4 or i==6: w.paste(cv,P['n'][i+1 if i<4 else 5],MID,385,e((t-HK if HK else d)/.2)*o)
        if i==0:
            pt=at('no play')-.06; dx=(9*math.sin((t-pt)*38)*math.exp(-1.5*(t-pt)) if t>pt else 0); w.paste(cv,sub(bez(t),dx),MID+25,930,e(d/.25)*o,.96+.04*e(d/.4)); a=z('sharp'); b=t-pt; w.pop(cv,P['p']['ok2' if b<0 else 'play'],MID,1470,a if b<0 else b,o)
        elif i==1:
            g=at('You want')-.1; sd=at('sand')-.1; sv=at('needs a')-.1
            if t<g:
                q=e(d/.9); s=1.0+.75*q; im,(cx0,cy0),(tx,ty),(bx,by)=P['cw']; a=max(0,t-at('Wind')); y=int((a*46)%22); c=im.copy(); r=P['crn']; c.paste(ImageChops.offset(r,0,y),(bx,by),P['crm']); fx,fy=cx0+(tx-cx0)*q,cy0+(ty-cy0)*q; ww,hh=1080/s,1000/s; k=c.crop((round(fx-ww/2),round(fy-hh/2),round(fx+ww/2),round(fy+hh/2))).resize((1080,1000),BI); k.putalpha(ImageChops.multiply(k.getchannel('A'),P['ff'])); w.paste(cv,k,MID,940,e(d/.2)*o)
                w.pop(cv,P['q']['gent'],MID,1470,z('gently'),o)
            else:
                bad=t>sd; w.paste(cv,gears(t-g,bad),MID,900,e((t-g)/.2)*o); k='svc' if t>sv else 'sand' if bad else 'smooth'; w.pop(cv,P['p'][k],MID,1420,t-(sv if t>sv else sd if bad else at('smooth')-.06),o)
        elif i==2:
            j=at('jump')-.02; a=w.cl((t-at('Move'))/(at('midnight')+.25-at('Move'))); a=a*a*(3-2*a); m=610+109*a+(1+min(3,(t-j)*3) if t>j else 0); roll=e((t-j)/.09); q=e((t-at('midnight')-.2)/.45)
            if q<=0 or t<at('The date')-.05:
                s=1.08+1.5*q*0; k=dj(m,roll).crop((0,240,972,1290)); w.paste(cv,P['fd'](k),MID+10,938,e(d/.25)*o,.94); w.pop(cv,tlabel(m),MID,1470,z('Move')+.1,o)
            else:
                b=t-at('The date')+.05
                for n,(rl,k,y) in enumerate(((roll,'jump',700),(.0 if t<j else .5*e((t-j)/.12),'stuck',1160))):
                    c=dj(m,rl).crop((560,660,820,840)).resize((910,630),L).crop((0,100,910,530)); mk=Image.new('L',c.size); ImageDraw.Draw(mk).rounded_rectangle((0,0,909,429),36,fill=255); c.putalpha(mk); ImageDraw.Draw(c).rounded_rectangle((2,2,907,427),36,outline=((M if n==0 else RD) if t>j else (120,130,126))+(255,),width=5)
                    w.paste(cv,c,MID,y,e((b-.05*n)/.2)*o)
                w.pop(cv,P['p']['jump'],MID,882,t-j-.05,o); w.pop(cv,P['p']['stuck'],MID,1342,t-j-.17,o); w.paste(cv,tlabel(m),MID,1486,e(b/.2)*o)
        elif i==3:
            s0,s1,s2=at('Start it'),at('stop it')+.1,at('reset it')+.1; run=lambda x:max(0,min(x,s1)-s0)*150
            a=run(t); 
            if t>s2: f=e((t-s2)/.13); a=a+(360-a)*f+(7*math.exp(-14*(t-s2-.1))*math.sin(60*(t-s2-.1)) if t>s2+.1 else 0)
            q=e((t-at('The hand'))/.7); k=dt(a); pr=[max(0,1-abs(t-x-.03)/.1) for x in (s0,s1,s2)]; 
            for (bx,by,ex,ey),c,p in (((860,455,948,585),0,max(pr[0],pr[1])),((840,925,950,1060),1,pr[2])):
                if p>0:
                    dv=ImageDraw.Draw(k,'RGBA'); cx,cy=(912,520) if c==0 else (905,1000); r=70+40*(1-p); dv.ellipse((cx-r,cy-r,cx+r,cy+r),outline=M+(int(255*p),),width=9)
            s=1+.55*q; fy=745-110*q; hh=1050/s; ww=1000/s; fx=490-30*q; k=k.crop((round(fx-ww/2),round(fy-hh/2),round(fx+ww/2),round(fy+hh/2))).resize((1000,1050),Image.BILINEAR); w.paste(cv,P['fd'](k),MID,962,e(d/.25)*o)
            if z('right to')>0: w.pop(cv,P['p']['zero'],MID,1470,z('right to'),o)
            elif z('Start it')>0 and t<at('The hand'): k='reset' if t>s2-.1 else 'stop' if t>s1-.1 else 'start'; w.pop(cv,P['q'][k],MID,1470,t-{'reset':s2,'stop':s1,'start':s0}[k]+.1,o)
        elif i==4:
            b=at('It raises')-.05
            if t<b:
                oo=o_(b); w.paste(cv,P['one'],MID,410,e(d/.2)*oo)
                w.paste(cv,P['mt'],MID,1140,e(d/.3)*oo)
                N=len(ORD); [w.pop(cv,P['ch'][n,'no' if n==(ORD.index(2) if 2 in ORD else N-1) else 'ok'],MID+(n-(N-1)/2)*178,610,d-.08*n,oo) for n in range(N)]
            else:
                x=t-b; k=at('Clue')-.05; mv=e((t-at("it shouldn't"))/.45); w.paste(cv,P['bill'],MID,935,e(x/.25)*o,.95)
                for n,(g,tk) in enumerate(P['who']):
                    y=465 if n==0 else 1405; w.paste(cv,g,MID,y,e((x-.1-.1*n)/.25)*o)
                    if mv>0: w.pop(cv,tk,MID+225,y-80,t-at("it shouldn't")-.12*(1-n)-(0 if n else .1),o)
        elif i==6:
            w.paste(cv,P['mt'],MID,1000,.22*e(d/.3)*o); w.paste(cv,P['card'],MID,860+(1-e(d/.35))*260+5*math.sin(d*2),e(d/.25)*o,1+.02*max(0,math.sin(d*6))*(1 if d<1.8 else 0)); b=z('5-year'); w.pop(cv,P['q']['war'],MID,1290,b,o)
            if b>0:
                x0,x1=150,930; f=e(b/1.3); g=Image.new('RGBA',cv.size); dv=ImageDraw.Draw(g); dv.rounded_rectangle((x0,1404,x1,1420),8,fill=(90,98,94,255)); dv.rounded_rectangle((x0,1404,x0+(x1-x0)*f+1,1420),8,fill=tuple(M)+(255,))
                for j in range(6):
                    x=x0+(x1-x0)*j/5; on=f>=j/5-.01; dv.ellipse((x-17,1395,x+17,1429),fill=(tuple(M) if on else (90,98,94))+(255,))
                g.putalpha(g.getchannel('A').point(lambda v:int(v*o))); cv.alpha_composite(g)
                for j,l in enumerate(P['yr']): w.paste(cv,l,(x0+14,x1-20)[j],1472,e(b/.2)*o)
        else:
            dr=62*spring(t-at('tip the watch')-.05); c=shadow(side(dr,3.5*w.cl(dr/62))); w.paste(cv,P['end'][0],MID,415,e(d/.2)*o); w.paste(cv,P['end'][1],MID,550,e((t-at('tip the watch')+.1)/.2)*o); lay=Image.new('RGBA',cv.size); lay.alpha_composite(c.crop((0,0,1080,1760)),(0,160)); lay.putalpha(lay.getchannel('A').point(lambda v:int(v*e(d/.2)*o))); cv.alpha_composite(lay)
    def init2():
        init(); im=P['dbase'].copy(); im=dj(610,0); P['dbase2']=im; cw=w.C.get('crown','dj')
        if cw=='sub': im=Image.open(w.HERE+'sub_bezel/sub.png').convert('RGBA'); P['cw']=(im,(470,757),(760,766),(CB:=(968,692,1034,840))[:2])
        elif cw=='dt': im=dt(0); P['cw']=(im,C2,(735,752),(CB:=(924,680,990,826))[:2])
        else: P['cw']=(im,(458,756),(700,766),(CB:=(906,714,972,826))[:2])
        P['crn']=im.crop(CB); cm=Image.new('L',P['crn'].size); ImageDraw.Draw(cm).rectangle((8,8,56,cm.height-9),fill=255); P['crm']=ImageChops.darker(cm.filter(ImageFilter.GaussianBlur(3)),P['crn'].getchannel('A'))
        def fd(k,n=90):
            g=np.ones((k.height,1),'f4'); r=np.linspace(0,1,n)[:,None]; g[:n]=r; g[-n:]=r[::-1]; m=Image.fromarray((np.repeat(g,k.width,1)*255).astype('uint8')); k.putalpha(ImageChops.multiply(k.getchannel('A'),m)); return k
        P['fd']=fd; f=np.ones((1000,1080),'f4'); r=np.linspace(0,1,110); f[:110]*=r[:,None]; f[-110:]*=r[::-1][:,None]; f[:,:70]*=np.linspace(0,1,70); P['ff']=Image.fromarray((f*255).astype('uint8')); P['one']=w.fitl([("ONE FAIL DOESN'T ",W),('KILL THE DEAL',M)],96,920); P['mt']=w.cutw(w.C['hook'][0],800)
    def cover(cv):
        initdj(); c=shadow(side(62,3.5,cx=300)); cv.alpha_composite(c.crop((0,0,1080,1700)),(0,150))
    def sfx(n,SR):
        """our own clicks: bezel, pushers, date jump"""
        v=np.zeros(n+SR,'f4'); rg=np.random.default_rng(3)
        def tk(t,f=2600,a=.2,dc=.006,L_=.05):
            m=int(L_*SR); x=np.arange(m)/SR
            if t>len(v)/SR-1: return
            s=(np.sin(2*np.pi*f*x)*.6+rg.standard_normal(m)*.5)*np.exp(-x/dc)*a; i=int(t*SR); v[i:i+m]+=s
        for c in CL: tk(c,3000,.17)
        tk(at('jump'),1500,.3,.012); [tk(x,1900,.26,.009) for x in (at('Start it'),at('stop it')+.1,at('reset it')+.1)]; k=at('drop'); [tk(k+.05*j,4200,.09,.004) for j in range(6)]
        a,b=at('sand'),at('needs a')-.15; m=int((b-a)*SR)
        if a>9e4: return v[:n]
        g=np.convolve(rg.standard_normal(m),[1,-.9],'same')*(.5+.5*np.sign(np.sin(np.arange(m)/SR*2*np.pi*13)))*.028; v[int(a*SR):int(a*SR)+m]+=g; return v[:n]
    R.init,R.draw,R.cover,R.sfx=init2,draw,cover,sfx; return R

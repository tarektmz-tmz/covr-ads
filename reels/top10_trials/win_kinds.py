"""Own scenes of the winner style: pepsi (bezel turns), sub (one-way bezel), dealer (4 questions), airport. Used by win.py."""
import math
from PIL import Image,ImageDraw,ImageFont
def get(w):
    k=w.C['kind']; R=type('K',(),{})(); at=w.at; MID=w.MID; e=w.e; W,M,RD=w.WHITE,w.MINT,w.RED; P={}
    def pills(cv,L,t,end,y):
        S=[at(p)-.06 for p,_,_ in L]; i=max([j for j,s in enumerate(S) if t>=s],default=-1)
        if i>=0 and t<end: w.pop(cv,P[i],MID,y,t-S[i]+.02)
    dealers=[('We are real','WE ARE REAL DEALERS',W),('what sells','WE KNOW WHAT SELLS',M),('what makes','WE KNOW WHAT MAKES MONEY',M)]
    if k in ('pepsi','sub'):
        LP=[('goes around','THE RED HAND: 1 TURN = 24 HOURS',W),('Red half','RED HALF = DAY',W),('blue half','BLUE HALF = NIGHT',W),('Say you','DUBAI 10:10  >  TOKYO ?',W),('Tokyo is five','TOKYO = +5 HOURS',M),('five clicks','1 CLICK = 1 HOUR',W),('The red hand','THE BEZEL READS 15:10 IN TOKYO',M),('This is one','ONE OF THE MOST DEMANDED ROLEX',M)]+dealers if k=='pepsi' else [('And that','IT CAN SAVE A LIFE',W),('turn the triangle','TRIANGLE TO THE MINUTE HAND',W),('Now the','IT READS YOUR DIVE TIME',M),('Ten minutes','10 MINUTES',M),('Twenty','20 MINUTES',M),('Thirty','30 MINUTES',M),('So why','WHY ONLY ONE WAY?',W),('If you knock','KNOCKED BY MISTAKE?',RD),('it can only','IT ONLY SHOWS MORE TIME',W),('So you come','YOU COME UP EARLY, NEVER LATE',M),('holds its','IN STEEL, IT HOLDS ITS VALUE',M)]
        def init(): P.update({i:w.pillt(x,c,M if c!=RD else RD,58) for i,(_,x,c) in enumerate(LP)})
        def img(t): return w.T.pep(t) if k=='pepsi' else w.OWN.watch(t)
        def draw(cv,t):
            h=(at('This red hand') if k=='pepsi' else at('Before the dive'))-.1; q=e((t-h)/.35); z=1.14; out=1-w.cl((t-w.GS[0]+.14)/.14)
            if t<h+.3: [w.paste(cv,x,MID,330+i*138,1-q) for i,x in enumerate(w.A['title'])]
            c=img(t); w.paste(cv,c,MID+(45 if k=='pepsi' else 25)*(1+.1*q),1130-170*q,out,.98+(.05*q)); 
            if q>0: w.paste(cv,w.A['head'],MID,262,q*out)
            pills(cv,LP,t,w.GS[0]-.1,1482)
        def cover(cv):
            w.T.pepinit() if k=='pepsi' else (w.OWN.setup(w.T),w.T.A.update(N0=None),setattr(w.T,'head',lambda *a:None),setattr(w.T,'pill',lambda *a:None),w.OWN.initsub())
            c=img(.02 if k=='pepsi' else at('Before the dive')-.3); w.paste(cv,c,MID+40,880,1,.86)
        R.init,R.draw,R.cover=init,draw,cover
    if k=='dealer':
        ST=[at(x)-.08 for x in ('One is it','Two is it','Three what','Four will')]; NM=['BRAND NEW? WHAT DATE?','IS IT A FULL SET?','THE PRICE OF THIS DIAL','THE INVOICE']
        def init():
            P['w']=w.cutw('subdate',930); P['n']=[w.fitl([(f'#{i+1}  ',M),(x,W)],88,900) for i,x in enumerate(NM)]
            g=w.glass(640,400,(196,160,90),26,(18,78,52,255)); d=ImageDraw.Draw(g); g.alpha_composite(w.fitl([('WARRANTY CARD',(226,200,130))],44,500),(44,40)); f=ImageFont.truetype(w.L.INTER_M,27)
            for y,a in ((140,'MODEL'),(200,'SERIAL NO.')): d.text((46,y),a,font=f,fill=(190,215,202)); [d.ellipse((250+i*34,y+8,264+i*34,y+22),fill=(235,240,236)) for i in range(8)]
            d.rounded_rectangle((34,278,606,362),20,fill=M+(255,)); x=w.TI([('DATE OF PURCHASE: ?',(10,40,28))],w.osw(50),shadow=False); g.alpha_composite(x,(320-x.width//2,320-x.height//2)); P['card']=g
            P['set']=[]
            for t in ('BOX','BOOKLETS','WARRANTY CARD','TAGS'):
                c=w.glass(760,150); c.alpha_composite(w.tick(84),(40,33)); x=w.TI([(t,W)],w.osw(72)); c.alpha_composite(x,(158,75-x.height//2)); P['set'].append(c)
            P['d']=[(w.cutw(n,600),w.pillt(x,size=42)) for n,x in (('djblue','BLUE'),('mint','MINT GREEN'),('wimb','WIMBLEDON'))]
            c=Image.new('RGBA',(700,760)); d=ImageDraw.Draw(c); d.rounded_rectangle((0,0,699,759),24,fill=(250,249,245,255)); c.alpha_composite(w.TI([('INVOICE',(20,26,24))],w.osw(96),shadow=False),(60,60)); [d.line((60,200+j*26,60+[380,300,340][j],200+j*26),fill=(212,210,204),width=7) for j in range(3)]; P['inv']=c
            P['r']=[]
            for t in ('MODEL','SERIAL NUMBER','DATE'):
                r=Image.new('RGBA',(580,120)); x=w.TI([(t,(20,26,24))],w.osw(60),shadow=False); r.alpha_composite(x,(0,60-x.height//2)); r.alpha_composite(w.tick(74),(500,22)); ImageDraw.Draw(r).line((0,116,580,116),fill=(212,210,204),width=4); P['r'].append(r)
            P['y']=w.pillt('5-YEAR WARRANTY STARTS HERE',M,size=54); P['no']=w.pillt('ONE "NO"? WALK AWAY',W,RD,58); P['same']=w.pillt('SAME MODEL, DIFFERENT PRICE',M,size=54)
        def draw(cv,t):
            if t<ST[0]: return w.hook(cv,t,ST[0])
            i=max(j for j,s in enumerate(ST) if t>=s); d=t-ST[i]; end=(ST+[w.GS[0]])[i+1]; o=1-w.cl((t-end+.13)/.13); w.paste(cv,w.A['head'],MID,262); w.paste(cv,P['n'][i],MID,385,e(d/.25)*o)
            z=lambda p:t-at(p)+.06
            if i==0:
                c=z('what is the date'); w.paste(cv,P['w'],MID,960,e(d/.3)*o*(1-.72*e(c/.3)));  w.pop(cv,P['card'],MID,930,c,o); w.pop(cv,P['y'],MID,1240,z('The 5-year'),o)
            elif i==1:
                w.paste(cv,P['w'],MID,960,.28*o); [w.pop(cv,P['set'][j],MID,640+j*180,z(p),o) for j,p in enumerate(('Box booklets','booklets warranty','warranty card and','tags Three'))]
            elif i==2:
                for j,(m,l) in enumerate(P['d']): q=e((d-.1*j)/.3)*o; w.paste(cv,m,MID+(j-1)*312,890+math.sin(t*2+j)*5,q); w.paste(cv,l,MID+(j-1)*312,1260,e((d-.3-.1*j)/.2)*o,.86)
                w.pop(cv,P['same'],MID,1440,z('Not the model'),o)
            else:
                w.paste(cv,P['inv'],MID,900+(1-e(d/.3))*160,e(d/.3)*o); [w.pop(cv,P['r'][j],MID,850+j*135,z(p),o) for j,p in enumerate(('the model the','the serial number','the date If'))]; w.pop(cv,P['no'],MID,1430,z('If the answer'),o)
        def cover(cv):
            init(); w.paste(cv,w.cutw('subdate',720),MID-165,870); w.paste(cv,P['card'].rotate(-7,Image.BICUBIC,expand=True),MID+205,1010,1,.68)
        R.init,R.draw,R.cover=init,draw,cover
    if k=='airport':
        ST=[at(x)-.08 for x in ('Airport dealers','If you are flying','But when they','We are real')]
        def init():
            P['c']=[]
            for a,b,c in (('CITY DEALERS','RUN AN ALLOCATION LIST',W),('AIRPORT DEALERS',"CAN'T RUN ONE",M)): g=w.glass(900,230,c); x=w.TI([(a,c)],w.osw(52,b'Medium')); y=w.fitl([(b,W)],82,820); g.alpha_composite(x,(450-x.width//2,34)); g.alpha_composite(y,(450-y.width//2,112)); P['c'].append(g)
            P['p']=w.pillt('THEY PASS THROUGH ONCE',W,size=58); P['q']=w.pillt('AND USUALLY NEVER COME BACK',M,size=58)
            g=w.glass(940,560,(120,130,126),30,(6,10,10,225)); d=ImageDraw.Draw(g); g.alpha_composite(w.TI([('DEPARTURES',M),('  ROLEX DEALERS',W)],w.osw(60)),(50,44)); d.line((50,140,890,140),fill=(255,255,255,90),width=3); P['b']=g; P['r']=[]
            for a,b in (('GENEVA','BUCHERER'),('HEATHROW T2','WATCHES OF SWITZERLAND')): r=Image.new('RGBA',(860,150)); ImageDraw.Draw(r).rounded_rectangle((0,0,859,149),18,fill=(255,255,255,22)); x=w.fitl([(a,W)],62,330); y=w.fitl([(b,M)],62,440); r.alpha_composite(x,(26,75-x.height//2)); r.alpha_composite(y,(396,75-y.height//2)); P['r'].append(r)
            P['bp']=w.pillt('YOU NEED A BOARDING PASS',W,size=60); P['w']=[w.cutw(n,690) for n in ('subdate','batman')]; P['of']=w.fitl([('THEY OFFER YOU ',W),('A WATCH',M)],92,900); P['ok']=w.pillt('IS IT THE RIGHT ONE?',M,size=66); P['w3']=[w.cutw(n,470) for n in ('subdate','batman','mint')]
            P['rd']=w.fitl([('WE ARE ',W),('REAL DEALERS',M)],110,900); P['k']=[w.pillt('WE KNOW WHAT SELLS',W,size=60),w.pillt('WE KNOW WHAT MAKES MONEY',M,size=60)]
        def draw(cv,t):
            if t<ST[0]: return w.hook(cv,t,ST[0])
            i=max(j for j,s in enumerate(ST) if t>=s); d=t-ST[i]; end=(ST+[w.GS[0]])[i+1]; o=1-w.cl((t-end+.13)/.13); w.paste(cv,w.A['head'],MID,262); z=lambda p:t-at(p)+.06
            row=lambda y,a:[w.paste(cv,m,MID+(j-1)*290,y+5*math.sin(t*2+j),a) for j,m in enumerate(P['w3'])]
            if i==0:
                w.pop(cv,P['c'][1],MID,480,d,o); w.pop(cv,P['c'][0],MID,745,z('the way'),o); row(1145,e((d-.2)/.4)*o); c=z('and usually'); (w.pop(cv,P['p'],MID,1465,z('Customers pass'),o) if c<=0 else w.pop(cv,P['q'],MID,1465,c,o))
            elif i==1:
                w.paste(cv,P['b'],MID,640,e(d/.3)*o); w.pop(cv,P['r'][0],MID,600,z('Geneva'),o); w.pop(cv,P['r'][1],MID,780,z('Heathrow'),o); row(1190,e((d-.15)/.4)*o); w.pop(cv,P['bp'],MID,1465,z('You will need'),o)
            elif i==2:
                w.paste(cv,P['of'],MID,430,e(d/.25)*o); [w.paste(cv,m,MID+(j*2-1)*215,930+5*math.sin(t*2+j),e((d-.1*j)/.3)*o) for j,m in enumerate(P['w'])]; w.pop(cv,P['ok'],MID,1420,z('do you know'),o)
            else: w.paste(cv,P['rd'],MID,430,e(d/.25)*o); [w.paste(cv,m,MID+(j*2-1)*215,930+5*math.sin(t*2+j),e((d-.1*j)/.3)*o) for j,m in enumerate(P['w'])]; c=z('what makes'); (w.pop(cv,P['k'][0],MID,1420,z('what sells'),o) if c<=0 else w.pop(cv,P['k'][1],MID,1420,c,o))
        R.init,R.draw=init,draw
    return R

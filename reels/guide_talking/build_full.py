"""Guide sales video WITHOUT his avatar (Tarek 31 Dec): same voice, same words, visuals fill the whole screen. 0 credits, no music.
TMPD=<tmp> python3 build_full.py OUT.mp4 [t1,t2 stills] | cover OUT.jpg TIME"""
import os,sys,math,subprocess
os.environ.setdefault('AVATAR',os.path.dirname(os.path.abspath(__file__)))
import build as b
from build import *
from build import X,WD
import numpy as np
b.V[:]=[0,at('And nobody')-.08,at('Now')-.08,at('But how')-.08,at('Sounds')-.08,at('The problem')-.08,at('So for the')-.08,at('Real dealers')-.08,at('We put')-.08,at('You get full')-.08,at('And you will')-.08,at('So you know')-.08,at('Tap')-.08,TOTAL]
V=b.V; LAST=len(V)-2; w=b.w
SB=['05_wave_wall','03_green_chairs','01_wave_counter','05_wave_wall','02_round_table','06_window','05_wave_wall','02_round_table','01_wave_counter','05_wave_wall','03_green_chairs','02_round_table','05_wave_wall']   # one background per scene
UPS=('skygreen','mint','panda'); DNS=('1_gmt_126715chnr_black','3_submariner_126618ln_black','4_skydweller_336239_black_oysterflex')
def line(p,mode,W_=900,H_=430):
    """big value line, no card: white then red fall / mint rise"""
    o=Image.new('RGBA',(W_,H_)); d=ImageDraw.Draw(o); f=(lambda u:60 if u<.42 else 60+290*(1-math.exp(-(u-.42)/.17))) if mode=='drop' else (lambda u:H_-60-(H_-120)*u**1.4+14*math.sin(u*17)*(1-u)); n=max(2,int(120*cl(p))); P=[(40+(W_-80)*i/120,f(i/120)) for i in range(n)]; k=[q for q in P if mode=='up' or q[0]<=40+(W_-80)*.42]; r=P[len(k)-1:]
    for c,z,wd in ((None,k,30),(None,r,30),(MINT if mode=='up' else WHITE,k,17),(RED,r,17)):
        if len(z)>1 and not (mode=='up' and z is r): d.line(z,fill=(0,0,0,110) if c is None else c+(255,),width=wd,joint='curve')
    q=P[-1]; d.ellipse((q[0]-22,q[1]-22,q[0]+22,q[1]+22),fill=WHITE+(255,)); return o
def init():
    b.init(); g=lambda a,h,c: glass(a,h,c,40,(8,14,12,222))
    for n in set(SB)-{'course'}:
        z=Image.open(b.HERE+f'../backgrounds/rolex/rolex_{n}.jpg').convert('RGB').resize((1166,2074),Image.LANCZOS).filter(ImageFilter.GaussianBlur(2)); X['bg'+n]=ImageEnhance.Brightness(z).enhance(.5 if n[:2] in('03','06') else .62)
    X['big']=cutw(DNS[1],1130); X['mid']=cutw(DNS[1],640); X['like']=cutw('mint',930); X['likeS']=cutw('mint',500); X['heartL']=heart(200); X['heartM']=heart(130)
    X['s0']=ttl('THOUSANDS','ON A ROLEX',MINT,130); X['chc']=g(960,600,RED); t=fitl([('WHAT IT IS WORTH',GREY)],56,600,b'SemiBold'); X['chc'].alpha_composite(t,(48,38)); X['door']=w.pillt('THE DAY YOU WALK OUT',RED,RED,60)
    X['s1']=ttl('NOBODY IN THE BOUTIQUE','WILL TELL YOU',RED,124)
    for k,t,s,c in (('r1','THE PRICE','THEY TELL YOU',True),('r2','WHAT IT IS WORTH AFTER','NOBODY TELLS YOU',False)):
        q=g(960,330,MINT if c else RED); q.alpha_composite(tick(150,c),(52,90)); a=fitl([(t,WHITE)],92,680); z=fitl([(s,MINT if c else RED)],64,680,b'SemiBold'); q.alpha_composite(a,(240,120-a.height//2)); q.alpha_composite(z,(240,226-z.height//2)); X[k]=q
    X['q']=ttl('"I JUST BUY','WHAT I LIKE"',WHITE,130); X['agree']=w.pillt('WE AGREE',MINT,MINT,84)
    for k,t,c in (('cA','WHAT YOU LIKE',WHITE),('cB','MAKES YOU MONEY',MINT)):
        q=g(960,560,MINT); z=fitl([(t,c)],84,480); z=fitl([(t,c)],84,820) if k=='cB' else z; q.alpha_composite(z,(430,280-z.height//2) if k=='cA' else (56,34)); X[k]=q
    X['s4']=ttl('A WATCH YOU LIKE','THAT MAKES YOU MONEY',MINT,120); X['sky']=cutw('skygreen',900)
    X['wall']=[cutw(n,600) for n in ('skygreen','panda',DNS[0],'mint',DNS[1],'pepsi')]; X['s5']=ttl('NOBODY TAUGHT YOU','WHICH ONES',MINT,130)
    k=Image.new('L',(1,H)); [k.putpixel((0,y),int(200*cl(1.3-y/420))) for y in range(H)]; X['topd']=Image.new('RGBA',(W,H),(3,12,10,0)); X['topd'].putalpha(k.resize((W,H)))
    X['s6']=ttl('FOR THE FIRST TIME','WE ARE OPENING IT UP',MINT,116); z=Image.open(b.HERE+'../backgrounds/rolex/rolex_05_wave_wall.jpg').convert('RGB').resize((W,H),Image.LANCZOS); z=ImageEnhance.Brightness(z).enhance(.8).convert('RGBA'); z.alpha_composite(X['topd']); X['dl']=z.crop((0,0,MID,H)); X['dr']=z.crop((MID,0,W,H))
    for k,x in (('dl',MID-9),('dr',0)): ImageDraw.Draw(X[k]).rectangle((x,0,x+9,H),fill=GOLD+(255,))
    X['s7']=ttl('REAL DEALERS','TEACHING YOU WHAT WE KNOW',MINT,124); X['tw']=cutw('panda',1000); X['lb']=[w.pillt(t,WHITE,MINT,54) for t in ('BEZEL','DIAL','METAL','BRACELET')]
    X['s8']=ttl('ALL IN ONE GUIDE','THE ROLEX BUYING GUIDE',MINT,124)
    X['row']=[cutw(n,320) for n in ('skygreen','panda','mint',DNS[1],DNS[0])]
    X['s9']=ttl('ALL THE WATCHES THAT','MAKE YOU MONEY',MINT,132); X['s10']=ttl('ALL THE WATCHES THAT','LOSE THEIR VALUE',RED,132); X['up3']=[cutw(n,640) for n in UPS]; X['dn3']=[cutw(n,640) for n in DNS]
    X['s11']=ttl('KNOW WHAT IS BEST','BEFORE YOU PAY',MINT,124); X['s12']=ttl('TAP THE BUTTON','BELOW',MINT,150); X['pick']=[cutw(n,760) for n in ('panda','mint','skygreen')]
    v=np.zeros((H,W),'f4'); y=np.linspace(0,1,H)[:,None]; v[:]=np.clip(1.15-2.5*y,0,1)*.9+np.clip((y-.7)/.3,0,1)*.6; X['vig']=Image.new('RGBA',(W,H),(3,12,10,0)); X['vig'].putalpha(Image.fromarray((np.clip(v,0,.85)*255).astype('u1')))
def T2(o,k,t,t0,t1=None,y=285,g=142): pop(o,X[k][0],MID,y,t-t0+.12); pop(o,X[k][1],MID,y+g,t-(t0+.12 if t1 is None else t1))
def trio(o,L,t,t0,y,sx=315): [pop(o,L[j],MID+(j-1)*sx,y+7*math.sin(t*2.2+j),t-t0-.1*j,1,1.06 if j==1 else .94) for j in (0,2,1)]
def scene(o,i,t):
    u=t-V[i]
    if i==0:
        a=t-at('with no idea')+.1; q=e(a/.4) if a>0 else 0
        if q<1: paste(o,X['big'],MID,1015+5*math.sin(t*2),1-q,.9+.012*u); [paste(o,x,MID,285+j*142,(1-q)*e((t-at(p)+.1)/.15)) for j,(x,p) in enumerate(zip(X['s0'],('thousands','on a')))]
        if a>0:
            k=t-at('walk'); paste(o,X['mid'],MID,560,q); c=X['chc'].copy(); c.alpha_composite(line(min(.42,.42*a/.7)+(.58*cl(k/.5) if k>0 else 0),'drop'),(30,140)); paste(o,c,MID,1190+(1-q)*200,q); pop(o,X['door'],410,1432,t-at('the day')+.05)
    elif i==1: T2(o,'s1',t,V[1],at('will tell')-.05); pop(o,X['r1'],MID,760,t-at('in the')+.05); pop(o,X['r2'],MID,1160,t-at('will tell')+.05)
    elif i==2:
        h=t-at('like')+.1; pop(o,X['like'],MID,1010,u+.05); T2(o,'q',t,at('I just')-.05,at('what I')-.05); pop(o,X['heartL'],800,700,h,1,1+.09*math.sin(t*9)); pop(o,X['agree'],MID,1430,t-at('agree')+.12)
    elif i==3:
        pop(o,X['cA'],MID,560,u); pop(o,X['likeS'],265,560,u-.06); pop(o,X['heartM'],880,370,t-at('like#2')+.1,1,1+.08*math.sin(t*9)); a=t-at('and it can')+.06
        if a>0: c=X['cB'].copy(); c.alpha_composite(line((a-.1)/.7,'up',900,400),(30,140)); pop(o,c,MID,1190,a); pop(o,X['plus'],MID,876,a-.08,1,1.15)
    elif i==4: T2(o,'s4',t,V[4],y=285,g=135); pop(o,X['sky'],MID,1000,u+.05); paste(o,line(u/.8,'up',1000,620),MID,1130,1)
    elif i==5:
        T2(o,'s5',t,at('nobody ever')-.05,at('which ones')-.05)
        for j,x in enumerate(X['wall']): pop(o,x,MID+(j%3-1)*330,745+(j//3)*505+7*math.sin(t*2.3+j),u-.07*j,1,.79)
    elif i==6:
        d=e((t-at('opening')+.12)/.75); paste(o,w.T.laptop(max(0,u)+.6),MID,960,1,.9+.05*d); s=round(MID*d)
        if d<1: o.alpha_composite(X['dl'].crop((s,0,MID,H)),(0,0)); o.alpha_composite(X['dr'].crop((0,0,MID-s,H)),(MID+s,0))
        T2(o,'s6',t,V[6],at('we are')-.05)
    elif i==7:
        T2(o,'s7',t,V[7],at('teaching')-.05); pop(o,X['tw'],MID,980,u+.05)
        for j,(x,(px,py),(lx,ly)) in enumerate(zip(X['lb'],((672,722),(440,880),(400,1070),(560,1360)),((885,600),(190,790),(200,1210),(850,1290)))):
            a=t-V[7]-.35-.27*j
            if a>0: q=e(a/.2); d=ImageDraw.Draw(o); d.line((px,py,px+(lx-px)*q,py+(ly-py)*q),fill=MINT+(255,),width=6); d.ellipse((px-13,py-13,px+13,py+13),fill=WHITE+(255,)); pop(o,x,lx,ly,a-.06)
    elif i==8: T2(o,'s8',t,V[8],at('one guide')-.05); paste(o,w.T.laptop(u*1.4+1.7),MID,850,1,.95+.02*u); [pop(o,x,MID+(j-2)*200,1385+6*math.sin(t*2.4+j),u-.25-.08*j,1,.95) for j,x in enumerate(X['row'])]
    elif i in(9,10):
        up=i==9; T2(o,'s9' if up else 's10',t,V[i],at('make money')-.05 if up else at('lose their')-.05); trio(o,X['up3' if up else 'dn3'],t,V[i]+.1,850); a=t-(at('make money') if up else at('lose their'))+.05
        a>0 and paste(o,line(a/.55,'up' if up else 'drop',1000,400),MID,1360,1)
    elif i==11: T2(o,'s11',t,V[11],at('before you')-.05); pop(o,X['buy'],MID,745,u-.05,1,1.06); pop(o,X['skip'],MID,1265,u-.3,1,1.06)
    else: T2(o,'s12',t,V[12],at('below')-.05,y=300,g=170); trio(o,X['pick'],t,V[12]+.1,1000,320)
def frame(t):
    i=max(k for k in range(LAST+1) if t>=V[k]); u=t-V[i]; z=1.02+.012*u; q=X['bg'+SB[i]]; q=q.resize((round(W*z),round(H*z)),Image.BILINEAR); x,y=(q.width-W)//2,(q.height-H)//2; c=q.crop((x,y,x+W,y+H)).convert('RGBA'); c.alpha_composite(X['vig']); scene(c,i,t)
    if i and u<.16: c=Image.blend(X.setdefault(('p',i),raw(V[i]-.001,i-1)),c,e(u/.16))   # short cross-fade between scenes
    if t>=V[LAST]: [paste(c,X['chev'],MID,1735+k*62+14*math.sin(u*7),cl(u/.2)*(.55+.45*math.sin(u*7-k*.9)**2),.8) for k in (0,1)]
    b.cap(c,t); return c.convert('RGB')
def raw(t,i):
    u=t-V[i]; z=1.02+.012*u; q=X['bg'+SB[i]].resize((round(W*z),round(H*z)),Image.BILINEAR); x,y=(q.width-W)//2,(q.height-H)//2; c=q.crop((x,y,x+W,y+H)).convert('RGBA'); c.alpha_composite(X['vig']); scene(c,i,t); return c
def chunk(a):
    b.frame=frame; return b.chunk(a)
if __name__=='__main__':
    out=sys.argv[1]
    if out=='cover': init(); frame(float(sys.argv[3])).save(sys.argv[2],quality=94); sys.exit()
    if len(sys.argv)>2:
        init(); ts=[float(x) for x in sys.argv[2].split(',')]; n=min(6,len(ts)); o=Image.new('RGB',(400*n,711*math.ceil(len(ts)/n)))
        for i,x in enumerate(ts): o.paste(frame(x).resize((400,711),Image.LANCZOS),(i%n*400,i//n*711))
        o.save(out,quality=90); sys.exit()
    n=round(TOTAL*FPS); st=math.ceil(n/16); b.sound(b.TMP+'gf.wav')
    with Pool(4,initializer=init) as p: ps=p.map(chunk,[(k*st,min(n,(k+1)*st),b.TMP+f'gf_{k:02d}.mp4') for k in range(16)],1)
    open(b.TMP+'gf.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',b.TMP+'gf.txt','-i',b.TMP+'gf.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',out],check=True); print('done',TOTAL)

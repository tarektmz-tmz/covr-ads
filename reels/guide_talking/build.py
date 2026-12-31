"""Guide sales-page video (Tarek 31 Dec): he is the main character, large faded cut-out in the middle, Rolex store behind, visuals above him while he talks, words running below. NO music.
AVATAR=<dir from cut.py> TMPD=<tmp> python3 build.py OUT.mp4 [t1,t2 stills] | cover OUT.jpg"""
import sys,os,math,json,subprocess,wave
import numpy as np
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,HERE+'../top10_trials'); os.environ['REEL']='five_tests_reel'; ARG=sys.argv; sys.argv=['x']
import win as w
sys.argv=ARG
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
W,H,FPS,SR=1080,1920,30,48000; MID=540; MINT,WHITE,RED,GREY=w.MINT,w.WHITE,w.RED,w.GREY; paste,e,back,cl,fitl,glass,cutw,tick,TI,osw=w.paste,w.e,w.back,w.cl,w.fitl,w.glass,w.cutw,w.tick,w.TI,w.osw; GOLD=(232,196,112)
AV=os.environ['AVATAR']; TMP=os.environ.get('TMPD','/tmp')+'/'; NF=len([f for f in os.listdir(AV) if f.endswith('.png')])
WD=json.load(open(HERE+'words.json')); TOTAL=round(WD[-1][2]+.25,2); X={}
cln=lambda s:''.join(c for c in s.lower() if c.isalnum())
def at(p):
    p,_,n=p.partition('#'); n=int(n or 1); q=[cln(x) for x in p.split()]
    for i in range(len(WD)-len(q)+1):
        if [cln(x[0]) for x in WD[i:i+len(q)]]==q:
            n-=1
            if n==0: return WD[i][1]
    raise KeyError(p)
V=[at('spend')-.1,at('And nobody')-.08,at('say')-.05,at('But how')-.08,at('The problem')-.08,at('So for the')-.08,at('Real dealers')-.08,at('We put')-.08,at('You get full')-.08,at('And you will')-.08,at('So you know')-.08,at('Tap')-.08,TOTAL]
BGT=[(0,'05_wave_wall'),(V[4],'01_wave_counter'),(V[7],'02_round_table'),(V[11],'05_wave_wall')]
# words below: groups of up to 3, the spoken word in mint
PUN={'Rolex,','out.','you.','Now,','say,','like.','agree.','like,','too?','better,','right?','is,','ones.','time,','up.','dealers,','know.','guide.','with.','value,','pay.','below,'}
def groups():
    txt=open(HERE+'script.txt').read().split(); g=[];c=[]
    for i,x in enumerate(txt):
        c.append(i); L=sum(len(txt[j]) for j in c)
        if x[-1] in '.,?' or len(c)==3 or (len(c)==2 and L>11) : g.append(c);c=[]
    if c: g.append(c)
    return txt,g
def pop(cv,im,x,y,a,al=1,z=1):
    if a>0: paste(cv,im,x,y,e(a/.15)*al,z*(.82+.18*back(a/.28)))
def ttl(a,b=None,c=MINT,s=104): return [fitl([(a,WHITE)],s,940,stroke=5)]+([fitl([(b,c)],s,940,stroke=5)] if b else [])
def heart(s):
    k=4; o=Image.new('RGBA',(s*k,s*k)); P=[]
    for i in range(200): q=i/200*2*math.pi; P.append(((.5+.029*16*math.sin(q)**3)*s*k,(.47-.029*(13*math.cos(q)-5*math.cos(2*q)-2*math.cos(3*q)-math.cos(4*q)))*s*k))
    ImageDraw.Draw(o).polygon(P,fill=RED+(255,)); return o.resize((s,s),Image.LANCZOS)
def chart(cv,x0,y0,p,mode,al=1):
    """value line in a glass card 430x330: 'drop' = flat, then falls at the door; 'up'"""
    o=X['ch_'+mode].copy(); d=ImageDraw.Draw(o); f=(lambda u:105 if u<.42 else 105+150*(1-math.exp(-(u-.42)/.16))) if mode=='drop' else (lambda u:255-150*u**1.5+9*math.sin(u*16)*(1-u)); n=max(2,int(80*cl(p))); P=[(45+340*i/80,f(i/80)) for i in range(n)]
    A=[q for q in P if mode=='up' or q[0]<=45+340*.42]; B=[q for q in P if q not in A]
    d.line(A,fill=(MINT if mode=='up' else WHITE)+(255,),width=11,joint='curve'); len(B)>1 and d.line([A[-1]]+B,fill=RED+(255,),width=11,joint='curve'); q=P[-1]; d.ellipse((q[0]-14,q[1]-14,q[0]+14,q[1]+14),fill=WHITE+(255,)); paste(cv,o,x0,y0,al)
def init():
    w.init(); g=lambda W_,H_,c: glass(W_,H_,c,30,(8,14,12,215))
    for _,n in BGT:
        b=Image.open(HERE+f'../backgrounds/rolex/rolex_{n}.jpg').convert('RGB').resize((1166,2074),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)); X['bg'+n]=ImageEnhance.Brightness(b).enhance(.74)
    v=np.zeros((H,W),'f4'); y=np.linspace(0,1,H)[:,None]; v[:]=np.clip(.55-1.6*y,0,1)*.75+np.clip((y-.68)/.32,0,1)*.62; X['vig']=Image.new('RGBA',(W,H),(3,12,10,0)); X['vig'].putalpha(Image.fromarray((np.clip(v,0,.8)*255).astype('u1')))
    f=np.ones((H,W),'f4'); xs=np.arange(W); f*=np.clip(np.minimum(xs,W-1-xs)/70.,0,1)[None]**.8; ys=np.arange(H)[:,None]; f*=1-.72*np.clip((ys-1330)/520.,0,1)**1.3; X['fade']=f*.97
    for m in ('drop','up'): X['ch_'+m]=g(430,330,RED if m=='drop' else MINT); t=fitl([('VALUE',GREY)],34,200,b'SemiBold'); X['ch_'+m].alpha_composite(t,(36,18))
    X['w1']=cutw('3_submariner_126618ln_black',500); X['w2']=cutw('mint',285); X['w2b']=cutw('mint',250); X['heart']=heart(110); X['heart2']=heart(84); X['ok']=tick(100); X['no']=tick(110,False)
    X['door']=w.pillt('WALK OUT',RED,RED,46); X['t2']=ttl('NOBODY WILL','TELL YOU',RED,124); X['t5']=ttl('WHICH ONES','MAKE YOU MONEY?'); X['t6']=ttl('FOR THE FIRST TIME','WE ARE OPENING IT UP'); X['t7']=ttl('REAL DEALERS','TEACHING YOU',MINT,124); X['t8']=[fitl([('THE ROLEX ',WHITE),('BUYING GUIDE',MINT)],96,900,stroke=5)]; X['t11']=ttl('KNOW WHAT IS BEST','BEFORE YOU PAY'); X['t12']=ttl('TAP THE BUTTON','BELOW',MINT,136)
    q=g(900,300,MINT); a=fitl([('"I JUST BUY',WHITE)],96,560); b=fitl([('WHAT I LIKE"',WHITE)],96,560); q.alpha_composite(a,(290,48)); q.alpha_composite(b,(290,158)); X['bub']=q; X['agree']=w.pillt('WE AGREE',MINT,MINT,60)
    for k,t,c in (('c1','WHAT YOU LIKE',WHITE),('c2','MAKES YOU MONEY',MINT)):
        q=g(430,430,MINT); s=fitl([(t,c)],56,380); q.alpha_composite(s,((430-s.width)//2,340)); X[k]=q
    X['plus']=fitl([('+',GOLD)],150,200,stroke=5); X['five']=[cutw(n,320) for n in ('skygreen','panda','mint','3_submariner_126618ln_black','1_gmt_126715chnr_black')]
    for k in ('buy','skip'): m=w.A[k+'m']; m=m.resize((round(m.width*.9),round(m.height*.9)),Image.LANCZOS); X[k]=w.A[k].copy(); X[k].alpha_composite(m,(892-m.width,185))
    k=Image.new('L',(W,900),0); ImageDraw.Draw(k).rounded_rectangle((40,60,W-40,650),120,fill=185); X['dim']=Image.new('RGBA',(W,900),(2,16,13,0)); X['dim'].putalpha(k.filter(ImageFilter.GaussianBlur(70)))
    k=Image.new('RGBA',(300,150)); ImageDraw.Draw(k).line([(30,30),(150,118),(270,30)],fill=MINT+(255,),width=30,joint='curve'); X['chev']=k
    T,G=groups(); X['cap']=[]
    for c in G:
        fs=osw(92); im=[[TI([(T[j].strip('.,').upper(),q)],fs,stroke=6) for q in (WHITE,MINT)] for j in c]; tw=sum(z[0].width for z in im)-6*(len(im)-1); s=min(1,960/tw); X['cap'].append((c,im,tw,s))
def dy(t):
    """he sits higher (bigger presence) when there is no visual, lower when something is above him"""
    lo,hi=265,150; K=[(0,hi),(V[0],lo),(V[1],lo),(V[5],lo),(V[7],lo),(V[11],lo)]; v=hi
    for a,b in K: v+=(b-v)*e((t-a)/.35)
    return v
def me(cv,t):
    n=min(NF-1,int(t*FPS)); c=Image.open(f'{AV}/{n:05d}.jpg'); a=np.asarray(Image.open(f'{AV}/{n:05d}.png')).astype('f4')*X['fade']; c.putalpha(Image.fromarray(a.astype('u1'))); z=1.0+.035*(.5-.5*math.cos(t*.55)); y=dy(t); cw,ch=round(W*z),round(H*z); c=c.resize((cw,ch),Image.BILINEAR); cv.alpha_composite(c.crop(((cw-W)//2,0,(cw-W)//2+W,H-round(y))),(0,round(y)))
def cap(cv,t):
    for i,(c,im,tw,s) in enumerate(X['cap']):
        a=WD[c[0]][1]-.04; b=WD[X['cap'][i+1][0][0]][1]-.04 if i+1<len(X['cap']) else 1e9
        if a<=t<b:
            o=Image.new('RGBA',(tw+20,im[0][0].height+10)); x=0
            for j,z in zip(c,im): o.alpha_composite(z[1 if WD[j][1]-.04<=t<(WD[j+1][1]-.04 if j+1<len(WD) else 1e9) else 0],(x,0)); x+=z[0].width-6
            paste(cv,o,MID,1610,1,s*(.92+.08*back((t-a)/.18)))
def two(cv,L,t,t0,y=250,g=128):
    for i,x in enumerate(L): pop(cv,x,MID,y+i*g,t-t0-.07*i,1)
def vis(cv,t):
    i=max([k for k in range(12) if t>=V[k]],default=-1)
    if i<0: return
    u=t-V[i]; al=1-cl((t-V[i+1]+.1)/.1) if i<11 else 1; o=Image.new('RGBA',(W,H))
    if i==0:
        pop(o,X['w1'],275,425,u); a=t-at('no idea')+.1; k=t-at('walk')
        if a>0: chart(o,745,430,min(.42,.42*a/.5)+(.58*cl(k/.45) if k>0 else 0),'drop',e(a/.2)); pop(o,X['door'],745,640,k+.05)
    elif i==1: two(o,X['t2'],t,V[1],300,150); 
    elif i==2: pop(o,X['bub'],MID,360,u); pop(o,X['w2b'],190,360,u-.05); pop(o,X['heart2'],285,265,t-at('like')+.1,1,1+.08*math.sin(t*9)); pop(o,X['agree'],MID,590,t-at('agree')+.12)
    elif i==3:
        pop(o,X['c1'],285,430,u); pop(o,X['w2'],285,375,u-.05); pop(o,X['heart'],420,270,t-at('like#2')+.1,1,1+.08*math.sin(t*9)); a=t-at('and it can')
        if a>0: pop(o,X['plus'],MID,415,a); pop(o,X['c2'],795,430,a-.08); a>.2 and chart(o,795,365,(a-.2)/.6,'up',e((a-.2)/.15)); 
    elif i==4:
        [pop(o,x,MID+(j-2)*200,560+8*math.sin(t*2.5+j),u-.08*j) for j,x in enumerate(X['five'])]; two(o,X['t5'],t,at('which ones')-.35 if False else V[4]+.05,190,112)
    elif i==5: two(o,X['t6'],t,V[5],330,130)
    elif i==6: two(o,X['t7'],t,V[6],320,150)
    elif i==7: two(o,X['t8'],t,V[7],165); q=e(u/.35); paste(o,w.T.laptop(u*1.3),MID,478+(1-q)*160,q,.64)
    elif i==8: pop(o,X['buy'],MID,435,u)
    elif i==9: pop(o,X['skip'],MID,435,u)
    elif i==10: two(o,X['t11'],t,V[10],205,118); pop(o,X['buy'],290,555,u-.1,1,.5); pop(o,X['skip'],790,555,u-.2,1,.5)
    else: two(o,X['t12'],t,V[11],320,165)
    if al<1: o.putalpha(o.getchannel('A').point(lambda v:int(v*al)))
    cv.alpha_composite(o)
def bg(t):
    i=max(k for k,(a,_) in enumerate(BGT) if t>=a); a,n=BGT[i]; z=lambda n,u:X['bg'+n].resize((round(1080*(1.03+.006*u)),round(1920*(1.03+.006*u))),Image.BILINEAR)
    def g(n,u): b=z(n,u); x,y=(b.width-W)//2,(b.height-H)//2; return b.crop((x,y,x+W,y+H))
    c=g(n,t-a)
    if i and t-a<.25: c=Image.blend(g(BGT[i-1][1],t-BGT[i-1][0]),c,e((t-a)/.25))
    return c.convert('RGBA')
def frame(t):
    cv=bg(t); cv.alpha_composite(X['vig']); q=e((t-V[0])/.3); d=X['dim'].copy(); d.putalpha(d.getchannel('A').point(lambda v:int(v*q))); cv.alpha_composite(d); me(cv,t); vis(cv,t)
    if t>=V[11]: [paste(cv,X['chev'],MID,1745+k*62+14*math.sin((t-V[11])*7),cl((t-V[11])/.2)*(.55+.45*math.sin((t-V[11])*7-k*.9)**2),.62) for k in (0,1)]
    cap(cv,t); return cv.convert('RGB')
def sound(p):
    v=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',HERE+'voice.wav','-ac','1','-ar','48000','-f','s16le','-']),'<i2').astype('f4')/32768; n=int(TOTAL*SR); v=np.pad(v,(0,max(0,n-len(v))))[:n].copy(); v*=.125/np.sqrt((v[np.abs(v)>.02]**2).mean()); g=np.random.default_rng(3)
    def add(x,t,k): i=int(max(0,t)*SR); x=x[:max(0,n-i)]; v[i:i+len(x)]+=(x*k).astype('f4')
    tt=lambda d:np.arange(int(d*SR))/SR
    def whoosh(t):
        d=.3; a=tt(d); z=np.fft.rfft(g.standard_normal(len(a))); f=np.fft.rfftfreq(len(a),1/SR); z=np.fft.irfft(z/(1+(350/np.maximum(f,1))**4)/(1+(f/2600)**4),len(a))*np.sin(np.pi*a/d)**2; add(z/np.abs(z).max(),t-.1,.07)
    def pp(t): a=tt(.12); add(np.sin(2*np.pi*np.cumsum(520+380*np.clip(a/.05,0,1))/SR)*np.exp(-a*38)*np.clip(a/.003,0,1),t,.075)
    def down(t): a=tt(.45); add(np.sin(2*np.pi*np.cumsum(420-300*a/.45)/SR)*np.exp(-a*5)*np.clip(a/.01,0,1),t,.1)
    def ting(t): a=tt(.4); add((np.sin(2*np.pi*2350*a)+.5*np.sin(2*np.pi*3720*a))*np.exp(-a*13),t,.04)
    [whoosh(x) for x in V[:-1]]; down(at('walk')); [pp(at(x)-.05) for x in ('no idea','like','like#2','and it can')]; ting(at('agree')); ting(at('money too')); ting(at('make money')); down(at('lose money')); pp(at('button')); v=np.tanh(v*1.05); v[-900:]*=np.linspace(1,0,900)
    f=wave.open(p,'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(v,-.97,.97)*32767).astype('<i2').tobytes()); f.close()
def chunk(a):
    i0,i1,p=a; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for i in range(i0,i1): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
if __name__=='__main__':
    out=sys.argv[1]
    if out=='cover': init(); frame(float(sys.argv[3])).save(sys.argv[2],quality=94); sys.exit()
    if len(sys.argv)>2:
        init(); ts=[float(x) for x in sys.argv[2].split(',')]; n=min(6,len(ts)); o=Image.new('RGB',(400*n,711*math.ceil(len(ts)/n)))
        for i,x in enumerate(ts): o.paste(frame(x).resize((400,711),Image.LANCZOS),(i%n*400,i//n*711))
        o.save(out,quality=90); sys.exit()
    n=round(TOTAL*FPS); st=math.ceil(n/16); sound(TMP+'gt.wav')
    with Pool(4,initializer=init) as p: ps=p.map(chunk,[(k*st,min(n,(k+1)*st),TMP+f'gt_{k:02d}.mp4') for k in range(16)],1)
    open(TMP+'gt.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+'gt.txt','-i',TMP+'gt.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',out],check=True); print('done',TOTAL)

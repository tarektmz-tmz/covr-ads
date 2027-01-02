"""WINNER STYLE (Tarek 31 Dec): the look of his most viewed reels (5 best Datejust, Turn this bezel, 4 things to check, Dec 2026): dark boutique, white + mint title, real watches always visible (never '?' or silhouettes), big watch, name + price pill, one-word captions.
Voice = the trial's existing voice up to the guide part + guide_voice/ (one clear guide section for all). 0 credits.
REEL=<name> python3 win.py OUT.mp4 [t1,t2 | count = stills] | cover OUT.jpg | words      (what is on screen: win_reels.py)"""
import os,sys,re,math,json,subprocess,wave,importlib.util,types
import numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageFont,ImageEnhance,ImageOps
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,HERE); TMP=os.environ.get('TMPD','/tmp')+'/'; NAME=os.environ['REEL']
L=types.ModuleType('lib'); exec(open(HERE+'../engine/ref2/lib.py').read().replace(re.search(r"D = '.*?'",open(HERE+'../engine/ref2/lib.py').read()).group(0),"D = %r"%(HERE+'../engine/ref2/')),L.__dict__)
from win_reels import WIN
C=WIN[NAME]; SRC=C.get('src',NAME); from reels import REELS; os.environ['REEL']=SRC if SRC in REELS else 'best_datejust'
_a=sys.argv; sys.argv=['x']; sp=importlib.util.spec_from_file_location('tp',HERE+'build.py'); T=importlib.util.module_from_spec(sp); sys.modules['tp']=T; sp.loader.exec_module(T); sys.argv=_a
import biolink,own as OWN
W,H,FPS=1080,1920,30; MID=W/2; SR=48000; L.MINT=C.get('accent',L.MINT); MINT,WHITE,GREY=L.MINT,L.WHITE,(205,208,206); RED=(255,92,84); TI=L.text_img; osw=L.osw; paste=L.paste; e=L.ease_out; cl=lambda x:max(0.,min(1.,x))
back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
# ---- words: body + shared guide section
VSP=C.get('sp',1.10); VOFF=C.get('off',.12); RAW=json.load(open(HERE+SRC+'/words.json')); BW=[dict(w=x['w'],s=(x['s']-VOFF)/VSP,e=(x['e']-VOFF)/VSP) for x in RAW]
if C.get('parts'):   # [(from,to) in seconds of the recording]: words and sound of only these parts, .28 s apart
    _n=[];_o=0
    for a,b in C['parts']: _n+=[dict(w=x['w'],s=x['s']-a+_o,e=x['e']-a+_o) for x in RAW if a<=x['s']<b]; _o+=b-a
    BW=_n
def find(ws,p):
    p,_,n=p.partition('#'); n=int(n or 1); p=[T.cln(x) for x in p.split()]
    for i in range(len(ws)-len(p)+1):
        if all(T.cln(ws[i+j]['w'])==p[j] for j in range(len(p))):
            n-=1
            if n==0: return i
    raise KeyError(NAME+': '+' '.join(p))
CUTI=find(BW,C['cut']) if C.get('cut') else len(BW); BE=BW[CUTI-1]['e']+.40; BE=min(BE,BW[CUTI]['s']-.02) if CUTI<len(BW) else BE; G0=BW[CUTI-1]['e']+.48; GAP=G0-BE; BW=BW[:CUTI]   # the last word sounds until about .35 s after its marked end: never cut earlier
GW=[dict(w=x['w'],s=x['s']+G0,e=x['e']+G0) for x in json.load(open(HERE+C.get('gv','guide_voice')+'/words.json'))]; words=BW+GW; TOTAL=round(GW[-1]['e']+.25,2)
at=lambda p:words[find(words,p)]['s']; gat=lambda p:GW[find(GW,p)]['s']
T.words[:]=[dict(w) for w in BW+GW]; T.TOTAL=TOTAL; CAP=None; A={}
NOG=bool(C.get('noguide')); GS=[G0-.12,gat('It teaches')-.08,gat('We also')-.08,gat('The link for')-.1]   # guide section: title + laptop / buy, avoid / lists / link in bio
if NOG: words=BW; TOTAL=round(BE+.1,2); GS=[1e6]*4   # normal reel without the guide part
def voice(out):
    pc=lambda p,sp:np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-af',f'atempo={sp}','-ac','1','-ar','48000','-f','s16le','-']),'<i2').astype('f4')/32768
    b=pc(HERE+SRC+'/voice.wav',VSP); b=b if not C.get('parts') else np.concatenate([b[round(x*SR):round(y*SR)]*np.minimum(1,np.minimum(np.arange(round(y*SR)-round(x*SR)),np.arange(round(y*SR)-round(x*SR))[::-1])/240) for x,y in C['parts']]); b=b[:int(BE*SR)].copy(); b=np.pad(b,(0,max(0,int(BE*SR)-len(b)))); b[-1200:]*=np.linspace(1,0,1200); b*=.115/np.sqrt((b[np.abs(b)>.02]**2).mean()) if (np.abs(b)>.02).any() else 0; g=pc(HERE+C.get('gv','guide_voice')+'/voice.wav',1); v=np.concatenate([b]+([] if NOG else [np.zeros(int(GAP*SR),'f4'),g])); v=np.pad(v,(0,SR))[:int(TOTAL*SR)]
    if hasattr(KIND,'sfx'): v=v+KIND.sfx(len(v),SR)
    if C.get('gphone'): k=phone_part().sfx(len(v),SR).astype('f4'); k[:int((GS[0]-.05)*SR)]=0
    elif NOG: k=np.zeros(len(v),'f4')
    else: k=TMP+NAME+'_tap.wav'; biolink.taps(k,TOTAL,GS[3],TOTAL-GS[3]); k=pc(k,1); k=np.pad(k,(0,max(0,len(v)-len(k))))[:len(v)]
    v=np.tanh((v*1.12+k)*.98); f=wave.open(out,'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(v,-.98,.98)*32767).astype('<i2').tobytes()); f.close()
# ---- drawing
def fitl(parts,size,w,weight=b'Bold',stroke=0):
    im=TI(parts,osw(size,weight),stroke=stroke); return im if im.width<=w else im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
def cutw(n,h):
    if n=='sub': im=Image.open(T.D+'sub.png').convert('RGBA')
    else: im=T.src(n)
    im=im.crop(im.getchannel('A').getbbox()); im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS); p=50; o=Image.new('RGBA',(im.width+2*p,h+2*p)); a=Image.new('L',o.size,0); a.paste(im.getchannel('A').point(lambda v:int(v*.6)),(p+6,p+16)); o.putalpha(a.filter(ImageFilter.GaussianBlur(16))); o.alpha_composite(im,(p,p)); return o
def glass(w,h,line=MINT,r=26,fill=(8,14,12,205)):
    s=2; o=Image.new('RGBA',(w*s,h*s)); ImageDraw.Draw(o).rounded_rectangle((3,3,w*s-4,h*s-4),r*s,fill=fill,outline=line+(255,),width=3*s); return o.resize((w,h),Image.LANCZOS)
def pillt(t,col=WHITE,line=MINT,size=52):
    x=fitl([(t,col)],size,860,b'SemiBold'); g=glass(x.width+76,92,line,46); g.alpha_composite(x,(38,(92-x.height)//2)); return g
def money(a,b,up,half=False):
    """boutique | market, both prices on one glass pill"""
    c=MINT if up else RED; g=glass(860,150,MINT if up else RED,34); d=ImageDraw.Draw(g); half or d.line((430,26,430,124),fill=(255,255,255,90),width=2)
    for x,k,v,q in ((215,'BOUTIQUE',a,WHITE),(645,'MARKET',b,c))[:1 if half else 2]:
        s=TI([(k,GREY)],osw(32,b'Medium'),shadow=False); m=TI([(v,q)],osw(72),shadow=False); g.alpha_composite(s,(x-s.width//2,20)); g.alpha_composite(m,(x-m.width//2,62))
    return g
def aed(v): return L.price_pill(f'{v:,}',f'{round(v/3.6725):,}')
def tick(s,ok=True):
    k=3; o=Image.new('RGBA',(s*k,s*k)); d=ImageDraw.Draw(o); d.ellipse((0,0,s*k-1,s*k-1),fill=(MINT if ok else RED)+(255,)); z=lambda *p:[(x*s*k,y*s*k) for x,y in p]
    if ok: d.line(z((.27,.52),(.44,.69),(.75,.34)),fill=(10,30,22),width=s*k//9,joint='curve')
    else: d.line(z((.32,.32),(.68,.68)),fill=(255,255,255),width=s*k//9); d.line(z((.32,.68),(.68,.32)),fill=(255,255,255),width=s*k//9)
    return o.resize((s,s),Image.LANCZOS)
def init():
    global CAP
    T.gvideo(); T.lapinit(); A['bg']=L.background(*([HERE+'../'+C['bg']] if C.get('bg') else []),bright=C.get('bgb',1.12)); d=[]; CAP=L.Captions([dict(w=x['w'].replace('ombre','ombré'),s=x['s'],e=x['e']) for x in words],y=1612)
    A['title']=[fitl(p,132 if len(C['title'])<4 else 118,900) for p in C['title']]; hp=[]
    for p in C['title']: hp+=[(p[0][0]+' ',p[0][1])]
    A['head']=fitl([(p[0],p[1]) for p in (C.get('head') or hp)],56,880)
    k=len(C['hook']); A['hook']=[cutw(n,{1:760,2:720}.get(k,640)) for n in C['hook']]
    for i,s in enumerate(C.get('items',[])):
        s['im']=[cutw(n,790 if len(s['w'])==1 else 640) for n in s['w']] if s.get('w') else []
        s['nm']=fitl(s['name'],66,900); s['sp']=TI([(s['spec'],GREY)],ImageFont.truetype(L.INTER_M,33)) if s.get('spec') else None; s['no']=TI([('#',MINT),(str(s['n']),WHITE)],osw(135)) if s.get('n') else None
        z=[]
        for k,p,*v in s.get('pills',[]):   # boutique price first, market price when he says it
            if k in ('up','down'): z+=[(v[2],money(v[0],v[1],k=='up',True),True),(v[3],money(v[0],v[1],k=='up'),True)]
            else: z.append((p,aed(v[0]) if k=='aed' else pillt(v[0],*({'red':(WHITE,RED),'mint':(MINT,MINT),'w':(WHITE,MINT)}[k])),False))
        s['pl']=z
    A['gt']=[fitl(C.get('gt') or [('WANT TO LEARN MORE?',WHITE)],70,900),fitl([('THE ROLEX ',WHITE),('BUYING GUIDE',MINT)],100,920)]
    A['gt2']=fitl([('WHAT THE GUIDE ',WHITE),('SHOWS YOU',MINT)],80,900); A['gt3']=[fitl([('LISTS TO CHOOSE',WHITE)],96,900),fitl([('YOUR BEST WATCH',MINT)],96,900)]; A['gt4']=[fitl([('THE ROLEX ',WHITE),('BUYING GUIDE',MINT)],84,900),fitl([('LINK IN OUR BIO',WHITE)],70,900)]
    for k,ok,a,b,ws in (('buy',True,'WHICH WATCH TO BUY','MAKES YOU MONEY',('skygreen','mint','panda')),('skip',False,'WHICH WATCH TO AVOID','COSTS YOU MONEY',('1_gmt_126715chnr_black','3_submariner_126618ln_black','4_skydweller_336239_black_oysterflex'))):
        c=MINT if ok else RED; g=glass(920,470,c,36); g.alpha_composite(tick(76,ok),(40,34)); x=fitl([(a,WHITE)],64,720); g.alpha_composite(x,(140,72-x.height//2)); im=[cutw(n,285) for n in ws]
        for j,w in enumerate(im): g.alpha_composite(w,(round(138+j*150-w.width/2),470-w.height+30))
        A[k]=g; t=TI([(b.split(' ')[0],c)],osw(74),shadow=False); u=TI([(' '.join(b.split(' ')[1:]),c)],osw(74),shadow=False); m=max(t.width,u.width); o=Image.new('RGBA',(m,t.height+u.height+34)); o.alpha_composite(t,(0,0)); o.alpha_composite(u,(0,t.height+34)); A[k+'m']=o
    lg=Image.open(HERE+'../engine/ref2/awc_white.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); A['awc']=lg.resize((round(lg.width*92/lg.height),92),Image.LANCZOS)
    if C.get('kind')=='sub': OWN.setup(T); T.A['N0']=None; T.head=lambda *a:None; T.pill=lambda *a:None; OWN.initsub()
    if C.get('kind')=='pepsi': T.pepinit()
    if hasattr(KIND,'init'): KIND.init()
    if C.get('gphone'): phone_part().init()
def head(cv,t,sub=None): paste(cv,A['head'],MID,262)
def pop(cv,im,x,y,a,al=1): 
    if a>0: paste(cv,im,x,y,e(a/.15)*al,.82+.18*back(a/.28))
def hook(cv,t,end):
    out=1-cl((t-end+.16)/.16); y=C.get('ty',400)
    for i,x in enumerate(A['title']): paste(cv,x,MID,y+i*158,out,.96+.04*back(cl(t/.3+.5)))
    n=len(A['hook']); sx={1:0,2:400,3:318}.get(n,1); y0=C.get('hy',1195 if n==2 else 1165)
    for j in sorted(range(n),key=lambda j:-abs(j-(n-1)/2)): c=abs(j-(n-1)/2)<.6; paste(cv,A['hook'][j],MID+(j-(n-1)/2)*sx,y0+6*math.sin(t*2.2+j),out,(1.0 if c or n<3 else .88)*(.97+.03*e(t/.5)))
def item(cv,s,t,t0,t1):
    d=t-t0; out=1-cl((t-t1+.13)/.13); q=e(d/.3)*out; head(cv,t); pls=[x for x in s['pl'] if t>=at(x[0])-.08]; big=any(x[2] for x in s['pl'])
    if s['no']: paste(cv,s['no'],195 if s['n']!=1 else 185,400,q)
    y=905; n=len(s['im'])
    for j,im in enumerate(s['im']):
        a=at(s['wat'][j])-.1 if s.get('wat') else t0
        if t>=a: paste(cv,im,MID+(j-(n-1)/2)*{1:0,2:430,3:310}[n],y-(34 if big else 0)+math.sin(d*1.8+j)*4,e((t-a)/.3)*out,(1 if n<3 else .88)*(1.04-.04*e((t-a)/.35)+.004*d))
    yn=1348-(44 if big else 0); paste(cv,s['nm'],MID,yn,e((d-.08)/.25)*out)
    if s['sp']: paste(cv,s['sp'],MID,yn+68,e((d-.16)/.25)*out)
    if pls:
        p=pls[-1]; hold=[x for x in pls if x[2]]
        if hold and not p[2]: paste(cv,hold[-1][1],MID,1474,out); pop(cv,p[1],MID,1040+170,t-at(p[0])+.08,out)
        elif p[2] and len([x for x in pls if x[2]])==2: paste(cv,p[1],MID,1474,out)
        else: pop(cv,p[1],MID,1474 if p[2] else 1492,t-at(p[0])+.08,out)
def guide(cv,t):
    a,b,c,d_=GS
    if t<b or c<=t<d_:
        u=t-(a if t<b else c); q=e(u/.35); o=1-cl((t-((b if t<b else d_)-.14))/.14)
        for i,x in enumerate(A['gt'] if t<b else A['gt3']): paste(cv,x,MID,(360 if t<b else 350)+i*(122 if t<b else 132),e((u-.06*i)/.25)*o)
        paste(cv,T.laptop(u if t<b else u*1.6+5.2),MID,985+(1-q)*240,q*o,.93)
    elif t<c:
        u=t-b; o=1-cl((t-c+.14)/.14); paste(cv,A['gt2'],MID,330,e(u/.25)*o)
        for k,y,p,m in (('buy',690,'which watch to buy','make you money'),('skip',1200,'which watch to avoid','cost you money')):
            z=t-gat(p)+.1
            if z>0: paste(cv,A[k],MID,y+(1-e(z/.3))*140,e(z/.3)*o)
            z=t-gat(m)+.05
            if z>0: pop(cv,A[k+'m'],790,y+92,z,o)
    else:
        u=t-d_; q=e(u/.3); [paste(cv,x,MID,(275,372)[i],e((u-.05*i)/.2)) for i,x in enumerate(A['gt4'])]; paste(cv,biolink.phone(u,TOTAL-d_),MID,1000+(1-q)*260,q)
PH=None
def phone_part():
    """the shared guide part with his own recording of the guide inside an iPhone (gphone=1), scenes in win_reels.GPH"""
    global PH
    if PH is None:
        import types,g28; from win_reels import GPH,_gold
        GPH=_gold(GPH) if C.get('accent') else GPH
        w=types.SimpleNamespace(**{k:v for k,v in globals().items() if not k.startswith('__')}); w.C=dict(GPH,title=C['title'],accent=C.get('accent'),**(C.get('gx') or {})); w.CAP=None; PH=g28.get(w)
    return PH
def frame(t):
    cv=L.bg_frame(A['bg'],t,TOTAL).convert('RGBA')
    if t>=GS[0] and C.get('gphone'): P=phone_part(); P.draw(cv,max(t,P.SC[1][0]+.001))
    elif t>=GS[0]: guide(cv,t)
    elif C.get('kind') in ('list',None):
        S=[at(s['at'])-.08 for s in C['items']]
        if t<S[0]: hook(cv,t,S[0])
        else: i=max(j for j,x in enumerate(S) if t>=x); item(cv,C['items'][i],t,S[i],(S+[GS[0]])[i+1])
    else: KIND.draw(cv,t)
    if C.get('gphone'): CAP.y=1655 if t>=GS[0] else 1612
    CAP.draw(cv,t); paste(cv,A['awc'],MID,1752,.85); return cv.convert('RGB')
def cover(out):
    cv=L.background(bright=.82).convert('RGBA')
    if C.get('cbg',C.get('bg')): cv=ImageEnhance.Brightness(ImageOps.fit(Image.open(HERE+'../'+C.get('cbg',C.get('bg'))).convert('RGB'),(W,H))).enhance(C['bgb']).convert('RGBA')
    sh=Image.new('L',(1,H)); [sh.putpixel((0,y),int(190*cl((y-1050)/500))) for y in range(H)]; k=Image.new('RGBA',(W,H),(0,0,0,255)); k.putalpha(sh.resize((W,H))); cv.alpha_composite(k)
    lg=Image.open(HERE+'../engine/ref2/awc-logo3-rolex.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); r=Image.new('RGBA',(540,540)); ImageDraw.Draw(r).ellipse((0,0,539,539),fill=(255,255,255,255)); r=r.resize((250,250),Image.LANCZOS); z=min(165/lg.width,165/lg.height); lg=lg.resize((round(lg.width*z),round(lg.height*z)),Image.LANCZOS); r.alpha_composite(lg,((250-lg.width)//2,(250-lg.height)//2)); paste(cv,r,855,405)
    if hasattr(KIND,'cover') and C.get('only') in (None,'bracelet'): KIND.cover(cv)
    else:
        n=len(C['hook']); h={1:690,2:640,3:610}[n]; sx={1:0,2:400,3:318}[n]
        for j in sorted(range(n),key=lambda j:-abs(j-(n-1)/2)): paste(cv,cutw(C['hook'][j],h),MID+(j-(n-1)/2)*sx,870,1,1 if n<3 or j==1 else .9)
    y=1330
    for p in C['title']: x=fitl(p,122,900); paste(cv,x,MID,y); y+=118
    cv.convert('RGB').save(out,quality=94)
class KIND: pass
if C.get('kind') not in ('list',None):
    import win_kinds,five_kind,p27,p27b,g27,g28; KIND=(five_kind if C['kind']=='five' else g27 if C['kind']=='g27' else g28 if C['kind']=='g28' else p27b if C['kind']=='p27b' else p27 if C['kind']=='p27' else win_kinds).get(sys.modules[__name__])
def chunk(a):
    i0,i1,p=a; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for i in range(i0,i1): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); return p
def main():
    if sys.argv[1]=='words': print(NAME,TOTAL,GS,' '.join(x['w']+'|%.1f'%x['s'] for x in words)); return
    if sys.argv[1]=='cover': cover(sys.argv[2]); return
    if sys.argv[1]=='guide':   # only the guide section (for repeats.py)
        init(); i0=round((G0-.12)*FPS); n=round(TOTAL*FPS); voice(TMP+NAME+'_mix.wav'); chunk((i0,n,TMP+'gs_v.mp4')); subprocess.run(['ffmpeg','-v','error','-y','-i',TMP+'gs_v.mp4','-ss',str(i0/FPS),'-i',TMP+NAME+'_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','pcm_s16le',sys.argv[2]],check=True); return
    if sys.argv[1]=='audio':   # new sound on a finished video, same timing: audio IN.mp4 OUT.mp4
        voice(TMP+NAME+'_mix.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[2],'-i',TMP+NAME+'_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',sys.argv[3]],check=True); return
    if len(sys.argv)>2:
        init(); ts=[float(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else [TOTAL*(i+.5)/int(sys.argv[2]) for i in range(int(sys.argv[2]))]; n=min(8,len(ts)); o=Image.new('RGB',(300*n,533*math.ceil(len(ts)/n)))
        for i,x in enumerate(ts): o.paste(frame(x).resize((300,533)),(i%n*300,i//n*533))
        o.save(sys.argv[1],quality=90); return
    n=round(TOTAL*FPS); K=16; st=math.ceil(n/K); voice(TMP+NAME+'_mix.wav')
    with Pool(int(os.environ.get('JOBS','4')),initializer=init) as p: ps=p.map(chunk,[(k*st,min(n,(k+1)*st),TMP+f'w_{NAME}_{k:02d}.mp4') for k in range(K)],1)
    open(TMP+NAME+'.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+NAME+'.txt','-i',TMP+NAME+'_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',sys.argv[1]],check=True); [os.remove(x) for x in ps]; print('done',NAME,TOTAL)
if __name__=='__main__': main()

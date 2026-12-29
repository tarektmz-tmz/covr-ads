"""'6 Rolex watches that make you money' (29 Dec): rebuild of the 433K-view reel, his voice, look of ../lost_value_reel, ends with the usual guide pitch.
0 credits, no music. python3 voice.py ; python3 build.py OUT.mp4 [t1,t2 -> stills sheet]"""
import sys, os, re, math, json, subprocess, importlib.util
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; LV=HERE+'../lost_value_reel/'; sys.path.insert(0,LV)
sp=importlib.util.spec_from_file_location('lv',LV+'build.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
W,H,FPS=1080,1920,30; T=json.load(open(HERE+'timing.json')); GUIDE=T['pitch']; TOTAL=round(T['end']+2.2,2); MID=W/2
words=[dict(w=a,s=c,e=d) for a,c,d in json.load(open(HERE+'words.json'))]
C=[('DAYTONA','FULL STEEL',10.5,[('panda','WHITE DIAL "PANDA"',140000,14.44),('dayblack','BLACK DIAL',119000,15.0)]),
 ('GMT-MASTER II','STEEL ONLY',15.46,[('pepsi','"PEPSI"',115000,17.24),('batman','"BATMAN"',68000,17.88),('wayne','"BRUCE WAYNE"',84000,18.62)]),
 ('SUBMARINER','STEEL ONLY',19.46,[('nodate','BLACK, NO DATE',51500,21.2),('subdate','BLACK, DATE',59000,22.16),('starbucks','GREEN',60000,22.95)]),
 ('DATEJUST 41','WHITE GOLD FLUTED BEZEL, JUBILEE ONLY',23.54,[('mint','MINT GREEN DIAL',68500,27.92),('ombre','GREEN OMBRÉ DIAL',70000,28.72),('wimb','"WIMBLEDON" DIAL',65000,29.64),('djblue','BLUE DIAL',64000,30.8)]),
 ('OYSTER PERPETUAL','STEEL',31.6,[('tiffany','TIFFANY BLUE DIAL, 36 MM',56000,32.65),('pist','PISTACHIO DIAL, 41 MM',45500,33.5)]),
 ('SKY-DWELLER','STEEL & WHITE GOLD, JUBILEE',34.5,[('skyblue','BLUE DIAL',97000,36.64),('skygreen','GREEN DIAL',100000,37.25)])]
OTH=38.22; ST=[c[2] for c in C]+[OTH]
BGN=['rolex_05_wave_wall','rolex_02_round_table','rolex_01_wave_counter','rolex_03_green_chairs','rolex_06_window','rolex_04_green_chairs_sq','rolex_02_round_table','rolex_05_wave_wall']; BGT=[0]+ST
A={}; GREEN,WHITE,YEL,RED,INK,GREY=b.GREEN,b.WHITE,b.YEL,b.RED,b.INK,b.GREY; F,fit,txt,box,put,e,cl,back=b.F,b.fit,b.txt,b.box,b.put,b.e,b.cl,b.back; paste=b.paste; PALE=(214,236,224)
def cut(n,h):
    im=Image.open(HERE+f'img/{n}.png'); im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS); p=60; o=Image.new('RGBA',(im.width+2*p,h+2*p)); a=Image.new('L',o.size,0); a.paste(im.getchannel('A').point(lambda v:int(v*.55)),(p+10,p+20)); o.putalpha(a.filter(ImageFilter.GaussianBlur(16))); o.alpha_composite(im,(p,p)); return o
def init():
    b.init(); m0=b.screens.market; b.screens.market=lambda u:m0(u,True)   # Panda rises to 140,000 here
    A['bg']={n:b.bgload(n) for n in set(BGN)}
    for c in C:
        k=len(c[3]); h=460 if k==4 else 560
        for v in c[3]: A['L'+v[0]]=cut(v[0],670); A['S'+v[0]]=cut(v[0],{2:620,3:540,4:430}[k]); A['G'+v[0]]=cut(v[0],330)
        n=box(900,150,GREEN+(255,),28); g=txt(str(C.index(c)+1),F(100),YEL); n.alpha_composite(g,(75,(n.height-g.height)//2)); put(n,fit(c[0],660,78,WHITE),82,540); put(n,fit(c[1],660,38,PALE,'SemiBold'),146,540); A[c[0]]=n
        for v in c[3]:
            l=fit(v[1],780,58,WHITE); q=box(l.width+90,96,GREEN+(255,),26); put(q,l,q.height/2); A['T'+v[0]]=q
            t=txt(f'AED {v[2]:,}',F(82),INK); u=txt(f'${round(v[2]/3.6725):,}',F(54,'SemiBold'),GREY); q=box(t.width+u.width+140,128,WHITE,26); q.alpha_composite(t,(80,94-t.height//2)); q.alpha_composite(u,(80+t.width+40,94-u.height//2)); A['P'+v[0]]=q
    c=box(920,350,GREEN+(255,),34); put(c,fit('6 ROLEX WATCHES THAT',820,112,WHITE),120); y=box(820,150,YEL+(255,),20,pad=0); put(y,fit('MAKE YOU MONEY',760,128,INK),75); put(c,y,275); A['hook']=c
    def pill(t,bg,fg): x=fit(t,820,62,fg); c=box(x.width+80,108,bg+(255,),28); put(c,x,c.height/2); return c
    A['h']=[(.05,2.45,pill('FROM A FORMER ROLEX EMPLOYEE',WHITE,GREEN)),(2.45,4.45,pill('THEY HOLD THEIR VALUE',WHITE,GREEN)),(4.45,7.0,pill('CASH OUT ANYTIME, ANYWHERE',WHITE,GREEN)),(7.0,10.5,pill('EX-ROLEX: LIFETIME ADVICE',WHITE,GREEN))]
    c=box(900,270,RED+(255,),34); put(c,txt('OTHER DIALS',F(62,'SemiBold'),WHITE),92); put(c,fit('LOSE VALUE OVER TIME',820,120,WHITE),205); A['oth']=c; A['right']=pill('THESE ONES HOLD IT',GREEN,WHITE)
def bg(t):
    i=max(j for j,s in enumerate(BGT) if t>=s-.05 or j==0); e1=BGT[i+1] if i+1<len(BGT) else GUIDE; im=A['bg'][BGN[i]]; z=1+.06*cl((t-BGT[i])/(e1-BGT[i])); cw,ch=W*1.06/z,H*1.06/z; x,y=(im.width-cw)/2,(im.height-ch)/2
    return im.resize((W,H),Image.BILINEAR,box=(x,y,x+cw,y+ch))
G=[]
for i,w in enumerate(words):
    if G and len(G[-1])<3 and not re.search(r'[.,?]$',words[i-1]['w']) and w['s']-words[i-1]['e']<.25 and not any(words[i-1]['s']<x-.04<=w['s']+.0 for x in ST+[c[3][0][3] for c in C]) and len(' '.join(words[j]['w'] for j in G[-1]+[i]))<=20: G[-1].append(i)
    else: G.append([i])
def caption(cv,t):
    g=[g for g in G if words[g[0]]['s']-.03<=t]
    if not g or t>words[g[-1][-1]]['e']+.3: return
    g=g[-1]; ims=[txt(words[j]['w'].strip('.,?').upper(),F(80),YEL if words[j]['s']-.03<=t and (j==g[-1] or t<words[j+1]['s']-.03) else WHITE,7) for j in g]; x=(W-sum(i.width for i in ims)-16*(len(ims)-1))/2
    for im in ims: paste(cv,im,x+im.width/2,1590); x+=im.width+16
HERO=['panda','pepsi','starbucks','ombre','tiffany','skyblue','dayblack','wayne','pist','skygreen','batman','wimb']
def mine(t):
    cv=bg(t).convert('RGBA')
    if t<ST[0]:
        o=1-cl((t-ST[0]+.12)/.12); s=.62; i=int((t+.3)/s); d=(t+.3)%s
        for n,x,q in ((HERO[(i-1)%12],1-e(d/.22),0),(HERO[i%12],e(d/.22),1)):
            if x>0: paste(cv,A['L'+n],MID+(1-x)*700*(1 if q else -1),1200,o*x,.92+.08*x)
        paste(cv,A['hook'],MID,560,o,.95+.05*back(t/.3+.5))
        for a0,a1,p in A['h']:
            if a0<=t<a1: paste(cv,p,MID,1500 if 0 else 800,o*e((t-a0+.05)/.2),.85+.15*back((t-a0)/.25))
    for ci,c in enumerate(C):
        s0,s1=c[2],ST[ci+1]
        if not s0-.02<=t<s1: continue
        d=t-s0; paste(cv,A[c[0]],MID-(1-e(d/.25))*900,490); vs=c[3]; k=len(vs); cur=[v for v in vs if t>=v[3]-.06]
        if not cur:
            f=1-cl((t-vs[0][3]+.16)/.1); w=W/k*.93
            for j,v in enumerate(vs): q=e((d-.07*j)/.3); paste(cv,A['S'+v[0]],MID+(j-(k-1)/2)*w,960+(1-q)*200+6*math.sin(t*2.5+j),q*f)
        else:
            v=cur[-1]; a=t-v[3]+.06; q=e(a/.2); paste(cv,A['L'+v[0]],MID,922+math.sin(a*2)*4,q,1.18-.18*q); paste(cv,A['T'+v[0]],MID,1312,e(a/.15)); paste(cv,A['P'+v[0]],MID,1438,e((a-.04)/.15),.8+.2*back((a-.04)/.22))
    if t>=OTH-.02:
        d=t-OTH; paste(cv,A['oth'],MID,560,e(d/.2),.85+.15*back(d/.25))
        for j,n in enumerate(HERO[:6]): q=e((d-.25-.06*j)/.25); paste(cv,A['G'+n],MID+(j%3-1)*300,900+(j//3)*350+(1-q)*90,q)
        paste(cv,A['right'],MID,1450,e((d-.7)/.2),.85+.15*back((d-.7)/.25))
    paste(cv,b.A['plq'],MID,316 if t>=ST[0] else 290); caption(cv,t); paste(cv,b.A['awc'],MID,1735); return cv.convert('RGB')
def frame(t):
    if t<GUIDE-.1: return mine(t)
    g=b.frame(min(T['src']+t-GUIDE,b.S[2]['s']-.3)); return Image.blend(mine(t),g,cl((t-GUIDE+.1)/.15)) if t<GUIDE+.05 else g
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
    open(TMP+'mm.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+'mm.txt','-i',HERE+'voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=3.5dB,alimiter=limit=0.9:level=false,apad','-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',sys.argv[1]],check=True); print('done',TOTAL)

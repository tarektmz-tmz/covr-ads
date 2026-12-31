"""Voice-only guide video, last part = ONLY the guide itself (Tarek 31 Dec: no watches or store once he talks about the guide). First part = build_full.py unchanged.
Screens: the recording that is already public on the sales page. TMPD=<tmp> python3 build_course.py OUT.mp4 [t1,t2 stills]"""
import os,sys,subprocess
import build_full as f
from build_full import *
from build_full import X,V
b=f.b; w=f.w; REC='https://cdn.shopify.com/videos/c/o/v/e39a98ffca0c4bf39fd86147725d597a.mp4'; MEM=b.TMP+'mem/'
if not os.path.exists(MEM+'0800.jpg'):
    os.makedirs(MEM,exist_ok=True); subprocess.run(['curl','-sfL',REC,'-o',b.TMP+'mem.mp4'],check=True); subprocess.run(['ffmpeg','-v','error','-y','-i',b.TMP+'mem.mp4','-vf','crop=1200:828:240:72,fps=30','-q:v','2',MEM+'%04d.jpg'],check=True)
rec=lambda t: Image.open(MEM+f'{max(1,min(810,int(t*30)+1)):04d}.jpg')
PAN=dict(prog=(12.4,(15,276,600,744),780),bonus=(12.4,(600,276,1178,606),740),pay=(7.4,(15,190,602,694),960),up=(3.2,(22,72,596,553),960),cost=(8.6,(15,55,602,556),960),down=(3.2,(602,72,1176,553),960),first=(25.4,(15,133,602,492),960),buy=(18.0,(15,22,602,512),960),lists=(5.4,(15,112,1185,580),1000))
def panel(t,box,W_):
    im=rec(t).crop(box).convert('RGB'); h=round(im.height*W_/im.width); im=im.resize((W_,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2)); p=46; o=Image.new('RGBA',(W_+2*p,h+2*p)); s=Image.new('L',o.size,0); ImageDraw.Draw(s).rounded_rectangle((p,p+16,p+W_,p+h+16),36,fill=190); o.putalpha(s.filter(ImageFilter.GaussianBlur(20))); k=2; m=Image.new('L',(W_*k,h*k),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W_*k-1,h*k-1),36*k,fill=255); o.paste(im,(p,p),m.resize((W_,h),Image.LANCZOS)); g=Image.new('RGBA',(W_*k,h*k)); ImageDraw.Draw(g).rounded_rectangle((3,3,W_*k-4,h*k-4),35*k,outline=GOLD+(255,),width=4*k); o.alpha_composite(g.resize((W_,h),Image.LANCZOS),(p,p)); return o
_init,_scene=f.init,f.scene
def init():
    _init()
    for k,v in PAN.items(): X['p_'+k]=panel(*v)
    z=Image.open(b.HERE+'../backgrounds/rolex/rolex_05_wave_wall.jpg').convert('RGB').resize((1166,2074),Image.LANCZOS)
    X['bgcourse']=ImageEnhance.Brightness(z.filter(ImageFilter.GaussianBlur(26))).enhance(.55)
    d=ImageEnhance.Brightness(z.filter(ImageFilter.GaussianBlur(60))).enhance(.75).resize((W,H)).convert('RGBA'); d.alpha_composite(X['topd']); [paste(d,x,MID,y) for x,y in ((fitl([('THE ROLEX',GOLD)],150,900,stroke=5),900),(fitl([('BUYING GUIDE',GOLD)],150,900,stroke=5),1075))]; X['dl']=d.crop((0,0,MID,H)); X['dr']=d.crop((MID,0,W,H))   # plain doors, no store
    for k,x in (('dl',MID-9),('dr',0)): ImageDraw.Draw(X[k]).rectangle((x,0,x+9,H),fill=GOLD+(255,))
    X['ch4']=[w.pillt(t,WHITE,MINT,56) for t in ('LIVE MARKET','BUY OR SKIP','24 LISTS','BONUS COURSE')]
    X['s9']=ttl('ALL THE WATCHES THAT','MAKE YOU MONEY',MINT,124); X['s10']=ttl('ALL THE WATCHES THAT','LOSE THEIR VALUE',RED,124)
for k in range(6,len(f.SB)): f.SB[k]='course'
def lap(t):
    c=w.T.A['lap'].copy(); c.paste(rec(t).resize((w.T.SW,w.T.SH),Image.LANCZOS),(70,40),w.T.A['lapm']); return c
def swap(o,A,B,t,t0,t1,y=985):
    """panel A, then B slides in from the right and pushes A out"""
    q=e((t-t1)/.32) if t>t1 else 0
    if q<1: a=t-t0; paste(o,A,MID-1100*q,y,e(a/.15),(.86+.14*back(a/.3))*(1+.012*a))
    if q>0: paste(o,B,MID+1100*(1-q),y,1,1+.012*(t-t1))
def scene(o,i,t):
    if i<6: return _scene(o,i,t)
    u=t-V[i]
    if i==6:
        d=e((t-at('opening')+.12)/.75); paste(o,lap(.1+max(0,u-1)*1.0),MID,960,1,.9+.05*d); s=round(MID*d)
        if d<1: o.alpha_composite(X['dl'].crop((s,0,MID,H)),(0,0)); o.alpha_composite(X['dr'].crop((0,0,MID-s,H)),(MID+s,0))
        T2(o,'s6',t,V[6],at('we are')-.05)
    elif i==7: T2(o,'s7',t,V[7],at('teaching')-.05); pop(o,X['p_prog'],MID,785,u,1,1+.01*u); pop(o,X['p_bonus'],MID,1308,t-at('teaching')+.05,1,1+.01*u)
    elif i==8: T2(o,'s8',t,V[8],at('one guide')-.05); paste(o,lap(4.55+u*1.1),MID,865,1,.94+.02*u); [pop(o,x,MID+(-1 if j%2==0 else 1)*235,1310+(j//2)*125,u-.2-.16*j) for j,x in enumerate(X['ch4'])]
    elif i==9: T2(o,'s9',t,V[9],at('make money')-.05); swap(o,X['p_pay'],X['p_up'],t,V[9],at('you can make')-.1)
    elif i==10: T2(o,'s10',t,V[10],at('lose their')-.05); swap(o,X['p_cost'],X['p_down'],t,V[10],at('lose their')-.1)
    elif i==11: T2(o,'s11',t,V[11],at('before you')-.05); swap(o,X['p_first'],X['p_buy'],t,V[11],at('before you')-.15)
    else: T2(o,'s12',t,V[12],at('below')-.05,y=285,g=160); paste(o,lap(21.2+u*.9),MID,850,e((u+.1)/.25),.86+.008*u); pop(o,X['p_lists'],MID,1345,t-at('pick')+.1,1,.86)
f.init,f.scene=init,scene
if __name__=='__main__':
    out=sys.argv[1]
    if len(sys.argv)>2:
        init(); ts=[float(x) for x in sys.argv[2].split(',')]; n=min(6,len(ts)); o=Image.new('RGB',(400*n,711*math.ceil(len(ts)/n)))
        for i,x in enumerate(ts): o.paste(f.frame(x).resize((400,711),Image.LANCZOS),(i%n*400,i//n*711))
        o.save(out,quality=90); sys.exit()
    n=round(TOTAL*FPS); st=math.ceil(n/16); b.sound(b.TMP+'gc.wav')
    with Pool(4,initializer=init) as p: ps=p.map(f.chunk,[(k*st,min(n,(k+1)*st),b.TMP+f'gc_{k:02d}.mp4') for k in range(16)],1)
    open(b.TMP+'gc.txt','w').write(''.join(f"file '{x}'\n" for x in ps)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',b.TMP+'gc.txt','-i',b.TMP+'gc.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(TOTAL),'-movflags','+faststart',out],check=True); print('done',TOTAL)

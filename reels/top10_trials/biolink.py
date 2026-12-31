"""Link-in-bio ending (Tarek 31 Dec): his profile -> tap the bio link -> Links screen, The Rolex Guide lit and Our Website dark -> tap -> the guide page opens.
screen(t,D): what the phone shows, t from 0 to D.  phone(t,D): the phone with the finger, RGBA.  python3 biolink.py OUT.jpg = stills"""
import os,math
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))+'/'; W,HH=1320,1749; PW,PH=800,1060; YEL=(255,214,0); P={}
cl=lambda x:max(0.,min(1.,x)); e=lambda x:1-(1-cl(x))**3
T1,S1,L1,T2,S2=.235,.275,.375,.60,.64   # tap bio, sheet opens, guide lights up, tap guide, page opens (share of D)
COV=['make_money','trial_never_buy_retail','trial_always_going_up','trial_best_datejust','trial_pepsi_bezel','trial_airport']   # his approved new-style covers, darkened so the link stands out
def rr(size,r,col): m=Image.new('L',(size[0]*2,size[1]*2)); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]*2-1,size[1]*2-1),r*2,fill=255); m=m.resize(size,Image.LANCZOS); o=Image.new('RGBA',size,col); o.putalpha(m); return o
def init():
    a=Image.open(H+'bio/profile.jpg'); s=Image.new('RGB',(W,HH),(12,15,20)); s.paste(a,(0,0)); d=ImageDraw.Draw(s)
    for i,c in enumerate(COV): im=Image.open(H+f'../publish/{c}_cover_9x16.jpg').convert('RGB').crop((0,240,1080,1680)).resize((436,581),Image.LANCZOS); im=Image.blend(im,Image.new('RGB',im.size,(12,15,20)),.45); s.paste(im,(i%3*442,1000+i//3*587))
    P['prof']=s; l=Image.open(H+'bio/links.jpg'); sh=Image.new('RGB',(W,1000),l.getpixel((20,500))); sh.paste(l,(0,0)); m=rr((W,1100),60,(0,0,0,255)).getchannel('A').crop((0,0,W,1000)); q=sh.convert('RGBA'); q.putalpha(m)
    w=Image.new('RGBA',(1224,240),(8,10,13,175)); w.putalpha(rr((1224,240),62,(0,0,0,255)).getchannel('A').point(lambda v:v*175//255)); dk=q.copy(); dk.alpha_composite(w,(48,444)); P['sheet']=q; P['sheetd']=dk
    r=l.crop((48,180,1272,420)); r=Image.blend(r,Image.new('RGB',r.size,(92,80,34)),.0).convert('RGBA'); px=r.load()
    for y in range(240):
        for x in range(1224):
            v=px[x,y]
            if max(v[:3])<46 and not 30<x<210: px[x,y]=(62,54,24,255)
    r.putalpha(rr(r.size,62,(0,0,0,255)).getchannel('A')); g=rr((1244,260),72,YEL+(255,)); o=Image.new('RGBA',(1344,360)); gl=Image.new('RGBA',o.size); gl.alpha_composite(g,(50,50)); o.alpha_composite(gl.filter(ImageFilter.GaussianBlur(22))); o.alpha_composite(g,(50,50)); o.alpha_composite(r,(60,60)); P['row']=o
    P['page']=Image.open(H+'bio/page.jpg').crop((0,0,W,HH)); P['mask']=rr((PW,PH),58,(0,0,0,255)).getchannel('A')
    f=rr((PW+36,PH+36),76,(18,18,20,255)); g=rr((PW+44,PH+44),80,(120,122,126,255)); o=Image.new('RGBA',(PW+160,PH+160)); b=Image.new('RGBA',o.size); b.paste((0,0,0,150),(70,84),f.getchannel('A')); o.alpha_composite(b.filter(ImageFilter.GaussianBlur(20))); o.alpha_composite(g,(58,58)); o.alpha_composite(f,(62,62)); P['frame']=o
    h=Image.new('RGBA',(520,520)); d=ImageDraw.Draw(h)
    def ol(f,k):
        for b,r in (((200,60,280,360),40),((270,220,345,380),36),((335,240,405,390),34),((200,270,405,470),70)): d.rounded_rectangle((b[0]-k,b[1]-k,b[2]+k,b[3]+k),r+k,fill=f)
        d.line((215,400,140,310),fill=f,width=66+2*k); d.ellipse((107-k,277-k,173+k,343+k),fill=f)
    ol((20,24,24,255),12); ol((255,255,255,255),0); d.line((274,250,274,330),fill=(170,170,170),width=5); d.line((340,262,340,335),fill=(170,170,170),width=5); P['hand']=h.resize((290,290),Image.LANCZOS)
def al(im,a): im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*cl(a)))); return im
def pr(t,at): return max(0,1-abs(t-at)/.13)
def phone(t,D):
    if not P: init()
    k=t/D; t1,t2=T1*D,T2*D; s=P['prof'].convert('RGBA'); a=e((t-.12)/.25)   # bio link gets a yellow ring
    if t<S1*D+.3: r=Image.new('RGBA',(980,116)); ImageDraw.Draw(r).rounded_rectangle((5,5,974,110),40,outline=YEL+(int(255*a),),width=9,fill=YEL+(int((40+110*pr(t,t1))*a),)); s.alpha_composite(r,(24,766))
    f=(0,850); z=1+.2*e((t-.1)/(t1)); q=e((t-S1*D)/.32); top=HH-1000*q
    if q>0:
        s.alpha_composite(Image.new('RGBA',s.size,(0,0,0,int(170*q)))); lit=e((t-L1*D)/.25); y=int(HH-1000*q); s.alpha_composite(P['sheet'],(0,y)) if y<HH else 0
        if lit>0: s.alpha_composite(al(P['sheetd'],lit),(0,y)); m=1+.035*math.sin(math.pi*lit)-.03*pr(t,t2); w=P['row'].resize((round(1344*m),round(360*m)),Image.BILINEAR); w=al(w,lit); x0=660-w.width//2; s.alpha_composite(w.crop((max(0,-x0),0,max(0,-x0)+W,w.height)),(max(0,x0),y+300-w.height//2))
        z=z+(1-z)*q; f=(0,850)
    g=e((t-S2*D)/.34)
    if g>0:   # the guide page opens, then a slow push in on the headline
        u=cl((t-S2*D)/(D-S2*D)); n=Image.new('RGBA',s.size); pg=P['page']; zz=1+.04*u; cw,ch=W/zz,HH/zz; pg=pg.resize((W,HH),Image.BILINEAR,box=((W-cw)*.5,0,(W-cw)*.5+cw,ch)); s.paste(pg,(round(W*(1-g)),0)); z=1
    cw,ch=W/z,HH/z; bx=min(max(f[0]-cw*f[0]/W,0),W-cw); by=min(max(f[1]-ch*f[1]/HH,0),HH-ch); scr=s.convert('RGB').resize((PW,PH),Image.LANCZOS,box=(bx,by,bx+cw,by+ch))
    o=P['frame'].copy(); o.paste(scr,(80,80),P['mask']); m=lambda x,y:(80+(x-bx)*PW/cw,80+(y-by)*PH/ch)
    # finger
    A=m(640,850); yy=HH-1000+315; B=m(900,yy); st=(PW-20,PH-60)
    if t<S1*D+.12: j=e((t-.15)/(t1-.25)); p=(st[0]+(A[0]-st[0])*j,st[1]+(A[1]-st[1])*j)
    else: j=e((t-S1*D-.12)/(t2-S1*D-.3)); p=(A[0]+(B[0]-A[0])*j,A[1]+(B[1]-A[1])*j)
    pp=max(pr(t,t1),pr(t,t2)); lt=t1 if t<S1*D+.35 else t2; u=(t-lt)/.4
    if 0<=u<1: c=Image.new('RGBA',o.size); r=40+120*u; ImageDraw.Draw(c).ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),outline=YEL+(int(255*(1-u)),),width=12); o.alpha_composite(c)
    v=cl((t-.1)/.15)*(1-cl((t-S2*D-.02)/.15)); hz=1-.12*pp; h=P['hand']; h=al(h.resize((round(290*hz),)*2,Image.BILINEAR),v); x,y=round(p[0]-134*hz),round(p[1]-34*hz)
    if v>0: o.alpha_composite(h.crop((0,0,min(h.width,o.width-x),min(h.height,o.height-y))),(x,y))
    return o
def taps(out,total,start,D):
    '''two soft tap sounds and one swipe, as a wav the length of the reel'''
    import numpy as np,wave; SR=44100; o=np.zeros(int(total*SR)+SR); g=np.random.default_rng(3)
    def add(x,t): i=int(t*SR); o[i:i+len(x)]+=x
    for q in (T1,T2): a=np.arange(int(.09*SR))/SR; add((.30*np.sin(2*np.pi*1150*a)+.22*np.sin(2*np.pi*430*a)+.10*g.standard_normal(len(a))*np.exp(-a*400))*np.exp(-a*62),start+q*D-.01)
    a=np.arange(int(.3*SR))/SR; n=np.convolve(g.standard_normal(len(a)),np.ones(14)/14,'same'); add(n*.16*np.sin(np.pi*a/.3)**2,start+S2*D)
    f=wave.open(out,'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(o[:int(total*SR)],-1,1)*32767).astype('<i2').tobytes()); f.close()
if __name__=='__main__':
    import sys; D=3.8; ts=[.5,.92,1.2,1.75,2.3,2.55,3.6]; o=Image.new('RGB',(330*len(ts),420),(60,90,75))
    for i,t in enumerate(ts): x=phone(t,D).resize((330,419),Image.LANCZOS); o.paste(x,(330*i,0),x)
    o.save(sys.argv[1],quality=92)

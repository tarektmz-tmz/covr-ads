"""Storyboard for the 'Many Rolex drop in value' guide reel (Tarek 29 Dec). Red half = money falling, green half = the guide. python3 storyboard.py me.png OUT.jpg"""
import sys, os, math
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,HERE+'../lost_value_reel')
import build as B, screens as SC
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
LG=Image.open(HERE+'../remakes/assets/awc_white.png').convert('RGBA'); LG=LG.crop(LG.getbbox())
def lg(w,col=None):
    i=LG.resize((w,round(LG.height*w/LG.width)),Image.LANCZOS)
    if col: x=Image.new('RGBA',i.size,col+(255,)); x.putalpha(i.getchannel('A')); return x
    return i
W,H=1080,1920; F,fit,txt,box,put,paste=B.F,B.fit,B.txt,B.box,B.put,B.paste; W_=B.WHITE; RED,GREEN,YEL,INK,GREY=B.RED,B.GREEN,B.YEL,B.INK,B.GREY; GOLD=(214,178,96)
me=Image.open(sys.argv[1]); mk=me.getchannel('A'); d=ImageDraw.Draw(mk); d.rectangle((316,0,400,122),fill=0); d.rectangle((0,0,168,128),fill=0); me.putalpha(mk.filter(ImageFilter.GaussianBlur(1)))
def bg(n,tint=None):
    im=B.bgload(n); x=(im.width-W)//2; y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H)).convert('RGBA')
    if tint: im=ImageChops.multiply(im.convert('RGB'),Image.new('RGB',(W,H),(158,62,58))).convert('RGBA'); im=ImageEnhance.Contrast(im).enhance(1.12)
    return im
def him(cv,h=1010,x=540,top=None):
    m=me.resize((round(me.width*h/me.height),h),Image.LANCZOS); y=(H-h+190) if top is None else top; a=m.getchannel('A'); g=Image.linear_gradient('L').resize(m.size).point(lambda v:255 if v<190 else max(0,int(255-(v-190)*4))); from PIL import ImageChops; m.putalpha(ImageChops.multiply(a,g))
    s=Image.new('RGBA',(W,H)); q=Image.new('L',(W,H)); q.paste(m.getchannel('A').point(lambda v:int(v*.45)),(x-m.width//2+8,y+14)); s.putalpha(q.filter(ImageFilter.GaussianBlur(20))); cv.alpha_composite(s); t=Image.new('RGBA',(W,H)); t.paste(m,(x-m.width//2,y)); cv.alpha_composite(t)
def cap(cv,words,hi):
    f=F(84); ims=[txt(w,f,YEL if i==hi else W_,8) for i,w in enumerate(words)]; x=(W-sum(i.width for i in ims)-16*(len(ims)-1))/2
    for im in ims: paste(cv,im,x+im.width/2,1625); x+=im.width+16
def watch(n,h,rot=0): w=B.cut(n,h); return w.rotate(rot,Image.BICUBIC,expand=True) if rot else w
def pill(t,c,s=84,fg=W_): i=txt(t,F(s),fg); b=box(i.width+80,i.height+56,c+(255,),30); put(b,i,b.height/2); return b
def line(cv,pts,c,w=16):
    l=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(l); d.line(pts,fill=c+(255,),width=w,joint='curve'); g=l.filter(ImageFilter.GaussianBlur(16)); cv.alpha_composite(g); cv.alpha_composite(l)
    (a,b),(x,y)=pts[-2:]; t=math.atan2(y-b,x-a); d=ImageDraw.Draw(cv); d.polygon([(x+46*math.cos(t),y+46*math.sin(t))]+[(x+44*math.cos(t+k),y+44*math.sin(t+k)) for k in (2.3,-2.3)],fill=c)
def phone(im,h=None): return B.A['phone'](im,0)
B.A['phone']=None
def ph(im):
    im=im.convert('RGB'); c=box(648,im.height+28,(18,18,16),46); m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),34,fill=255); c.paste(im,(44,44),m); return c
GOLDW=['4_skydweller_336239_black_oysterflex','2_skydweller_336938_black_jubilee','3_submariner_126618ln_black']; S=[]
# 1 hook
c=bg('rolex_01_wave_counter',(120,0,0,70)); line(c,[(60,330),(250,420),(380,380),(560,640),(680,600),(960,960)],RED,18); w=watch(GOLDW[1],560,-24)
for k in (3,2,1): paste(c,w,560-k*46,640-k*80,.16)
paste(c,w,560,640); paste(c,pill('MANY ROLEX',INK,110),540,300); him(c,950); paste(c,pill('DROP IN VALUE',RED,110),540,1010); cap(c,['DROP','IN','VALUE'],2); S.append((c,'1  "Many Rolex drop in value."','Gold Rolex falls through the screen, red line crashes'))
# 2 blind
c=bg('rolex_05_wave_wall',(120,0,0,45)); w=watch(GOLDW[2],620); w=w.filter(ImageFilter.GaussianBlur(17)); paste(c,w,300,640); paste(c,txt('?',F(300),W_,10),300,640); paste(c,pill('BUYING BLIND',INK,96),540,300)
b=box(420,430,W_,30); put(b,txt('YOUR SAVINGS',F(48,'SemiBold'),GREY),85); d=ImageDraw.Draw(b); d.rounded_rectangle((80,150,400,230),40,fill=(232,228,220)); d.rounded_rectangle((80,150,190,230),40,fill=RED); put(b,fit('-$10,000',360,120,RED),340); paste(c,b,770,640); him(c); cap(c,['RISKING','THEIR','SAVINGS'],2); S.append((c,'2  "…buy watches blindly, risking their savings…"','Hidden watch, savings bar drains to -$10,000'))
# 3 boutique
c=bg('rolex_02_round_table',(120,0,0,35)); b=box(720,620,W_,30); put(b,B.crownimg(120),95); put(b,txt('BOUGHT AT THE BOUTIQUE',F(56,'SemiBold'),INK),205); d=ImageDraw.Draw(b); [d.line((80,y,700,y),fill=(214,208,196),width=3) for y in (260,470)]; put(b,txt('NEW   ·   BOX   ·   PAPERS',F(50,'SemiBold'),GREY),310); put(b,txt('VALUE NOW',F(50,'SemiBold'),GREY),405); put(b,txt('-$10,000',F(130),RED),540); paste(c,b,540,570)
st=Image.new('RGBA',(560,170)); d=ImageDraw.Draw(st); d.rounded_rectangle((6,6,553,163),22,fill=(255,255,255,255),outline=RED+(255,),width=12); put(st,txt('STILL LOST',F(104),RED),85); paste(c,st.rotate(9,Image.BICUBIC,expand=True),660,935); him(c); cap(c,['THE','ROLEX','BOUTIQUE'],2); S.append((c,'3  "…even if they buy it from the Rolex boutique."','Boutique receipt, then the stamp lands on it'))
# 4 three losses
c=bg('rolex_06_window',(120,0,0,35)); paste(c,pill('FROM THE ROLEX STORE',INK,84),540,290)
for i,(n,t,s,v) in enumerate(zip(GOLDW,('SKY-DWELLER','SKY-DWELLER','SUBMARINER'),('WHITE GOLD','YELLOW GOLD','YELLOW GOLD'),('-$13,240','-$13,300','-$12,240'))):
    x=205+i*335; w=watch(n,430); paste(c,w,x,610); b=box(300,215,W_,24); put(b,fit(t,270,50,INK),62); put(b,txt(s,F(34,'SemiBold'),GREY),112); put(b,fit(v,270,84,RED),190); paste(c,b,x,930)
him(c,930); cap(c,['$12,000','TO','$15,000'],2); S.append((c,'4  "…many sport models that lose $12,000 to $15,000…"','Watches drop in one by one, the loss counts up'))
# 5 guide
def gr(n): return bg(n)
c=gr('rolex_03_green_chairs'); g=Image.open(HERE+'../retail_reel/guide/g1.png').convert('RGB'); g=g.resize((620,round(g.height*620/g.width)),Image.LANCZOS).crop((0,0,620,900)); p=ph(g); gl=Image.new('RGBA',(W,H)); ImageDraw.Draw(gl).ellipse((60,240,1020,1150),fill=(255,214,120,150)); c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(110)))
for a,x,k in ((14,215,SC.winners(9)),(-14,865,SC.lists(2))): paste(c,ph(k).resize((520,804),Image.LANCZOS).rotate(a,Image.BICUBIC,expand=True),x,690)
paste(c,p,540,700); him(c,930); cap(c,['A','COMPLETE','GUIDE'],2); S.append((c,'5  "In fact, I even built a complete guide…"','Red turns green, the guide opens up with light behind it'))
# 6 buy skip
c=gr('rolex_04_green_chairs_sq'); paste(c,ph(SC.verdict(9,0,0)).resize((640,980),Image.LANCZOS),540,690); him(c,900); cap(c,['WHICH','TO','SKIP'],2); S.append((c,'6  "Which Rolex to buy and which to skip…"','BUY and SKIP stamps slam onto the watches'))
# 7 value
c=gr('rolex_01_wave_counter'); line(c,[(50,1080),(250,960),(400,1000),(620,720),(760,740),(970,330)],(30,170,105),18); paste(c,ph(SC.winners(9)).resize((600,919),Image.LANCZOS),540,690); him(c,900); cap(c,['MAKE','YOU','MONEY'],2); S.append((c,'7  "…hold their value and… make you money."','Green line climbs, the ranking fills in'))
# 8 course
c=gr('rolex_02_round_table'); b=Image.new('RGBA',(820,520)); d=ImageDraw.Draw(b); d.rounded_rectangle((0,0,819,519),44,fill=(20,19,15,255),outline=GOLD+(255,),width=7); b.alpha_composite(lg(130,GOLD),(56,46)); i=txt('FREE COURSE',F(52,'SemiBold'),W_); b.alpha_composite(i,(764-i.width,74)); put(b,fit('PRIORITY CLIENT',700,130,GOLD),290); put(b,txt('AT ANY AUTHORIZED DEALER',F(52,'SemiBold'),W_),420); sh=box(820,520,(0,0,0,0)); paste(c,sh.rotate(5,expand=True),540,650); paste(c,b.rotate(5,Image.BICUBIC,expand=True),540,630); him(c); cap(c,['A','PRIORITY','CLIENT'],2); S.append((c,'8  "Plus a free course on becoming a priority client…"','Black and gold client card flips toward the viewer'))
# 9 cta
c=gr('rolex_05_wave_wall'); b=box(880,190,W_,95); d=ImageDraw.Draw(b); d.ellipse((60,60,190,190),fill=GREEN); b.alpha_composite(lg(84),(83,125-lg(84).height//2)); i=txt('ROLEX',F(110),INK); b.alpha_composite(i,(230,125-i.height//2)); i=txt('Post',F(66),(0,120,240)); b.alpha_composite(i,(770,125-i.height//2)); paste(c,pill('COMMENT ROLEX',YEL,130,INK),540,370); paste(c,b,540,620)
b=box(640,170,(0,120,240),60); put(b,txt("YOU GOT THE LINK",F(72),W_),b.height/2); paste(c,b,640,850); him(c); cap(c,['COMMENT','ROLEX'],1); S.append((c,'9  "Comment ROLEX and we\'ll send you the link."','Comment gets typed, the link pops into the DMs'))
k=.5; cw,ch=int(W*k),int(H*k); g=26; sheet=Image.new('RGB',(3*cw+4*g,3*(ch+110)+g),(18,18,18)); d=ImageDraw.Draw(sheet)
for i,(c,a,b) in enumerate(S):
    x=g+(i%3)*(cw+g); y=g+(i//3)*(ch+110); sheet.paste(c.convert('RGB').resize((cw,ch),Image.LANCZOS),(x,y))
    for t,yy,f,col in ((a,18,F(30),W_),(b,58,F(26,'SemiBold'),(170,200,185))): d.text((x+4,y+ch+yy-8),t,font=B.F(min(f.size,int(f.size*cw/max(cw,f.getlength(t)+8))),'SemiBold'),fill=col)
sheet.save(sys.argv[2],quality=90); print(sheet.size)

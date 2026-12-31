"""python3 cover.py OUT.jpg : opening card of the reel + 3 faded watches on the light boutique (Tarek 29 Dec)."""
import sys, build as X
from PIL import Image, ImageFilter
b=X.b; W,H=1080,1920; cv=b.bgload('rolex_04_green_chairs_sq').filter(ImageFilter.GaussianBlur(26)); a=(cv.width-W)//2; c=(cv.height-H)//2; cv=cv.crop((a,c,a+W,c+H)).convert('RGBA')
sh=Image.new('L',(1,H)); [sh.putpixel((0,y),int(150*min(1,max(0,(y-1250)/420)))) for y in range(H)]; k=Image.new('RGBA',(W,H),(4,40,26,255)); k.putalpha(sh.resize((W,H))); cv.alpha_composite(k)
for n,x,y,h,r in (('mint',215,1190,600,8),('pepsi',865,1190,600,-8),('panda',540,1180,740,0)):
    w=X.cut(n,h).rotate(r,Image.BICUBIC,expand=True)
    b.paste(cv,w,x,y)
b.paste(cv,b.plaque(230),540,330)
t=b.box(920,350,b.GREEN+(255,),34); b.put(t,b.fit('6 ROLEX WATCHES THAT',820,112,b.WHITE),120); y=b.box(820,150,b.YEL+(255,),20,pad=0); b.put(y,b.fit('MAKE YOU MONEY',760,128,b.INK),75); b.put(t,y,275); b.paste(cv,t,540,610)
p=b.box(620,92,(12,28,21,255),24); b.put(p,b.fit('REAL WATCH DEALERS, DUBAI',550,54,b.WHITE,'SemiBold'),76); b.paste(cv,p,540,1600)
cv.convert('RGB').save(sys.argv[1],quality=94)

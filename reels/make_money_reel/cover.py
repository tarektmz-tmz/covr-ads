"""python3 cover.py OUT.jpg : one Rolex logo, 3 blurred watches, clear title."""
import sys, build as X
from PIL import Image, ImageDraw, ImageFilter
b=X.b; W,H=1080,1920; cv=b.bgload('rolex_05_wave_wall'); a=(cv.width-W)//2; c=(cv.height-H)//2; cv=cv.crop((a,c,a+W,c+H)).convert('RGBA')
sh=Image.new('L',(1,H)); [sh.putpixel((0,y),int(215*min(1,max(0,(y-980)/260)))) for y in range(H)]; k=Image.new('RGBA',(W,H),(4,24,17,255)); k.putalpha(sh.resize((W,H))); cv.alpha_composite(k)
for n,x,h,r in (('starbucks',205,560,9),('skyblue',875,560,-9),('panda',540,640,0)): b.paste(cv,X.cut(n,h).rotate(r,Image.BICUBIC,expand=True).convert('RGBa').filter(ImageFilter.GaussianBlur(10)).convert('RGBA'),x,735)
b.paste(cv,b.plaque(230),540,335)
b.paste(cv,b.fit('6 ROLEX WATCHES',900,190,b.WHITE),540,1155); b.paste(cv,b.fit('THAT MAKE YOU',900,130,b.WHITE),540,1300)
y=b.box(900,200,b.YEL+(255,),26); b.put(y,b.fit('MONEY',800,178,b.INK),130); b.paste(cv,y,540,1475)
b.paste(cv,b.fit('FORMER ROLEX EMPLOYEE',600,52,(226,190,110),'SemiBold'),540,1622)
cv.convert('RGB').save(sys.argv[1],quality=94)

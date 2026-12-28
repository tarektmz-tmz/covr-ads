"""Knowledge cover: green boutique, ONE Rolex logo (white circle), the watch with the bezel turned one click, white + mint headline."""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D=os.path.dirname(os.path.abspath(__file__))+'/'; R=D+'../../'; sys.path.insert(0,D); from watch import watch
W,H=1080,1920; f=lambda s:(lambda x:(x.set_variation_by_name('Bold'),x)[1])(ImageFont.truetype(D+'../assets/oswald.ttf',s))
b=Image.open(R+'backgrounds/rolex/rolex_05_wave_wall.jpg').convert('RGB'); u=b.width/1080; b=b.crop((round(330*u),round(430*u),round(797*u),round(1260*u))).resize((W,H),Image.LANCZOS)   # wave wall without its own logo
cv=ImageEnhance.Brightness(b.filter(ImageFilter.GaussianBlur(5))).enhance(.95).convert('RGBA')
w=Image.fromarray(watch(bez=-30,pull=30).clip(0,255).astype(np.uint8)); w=w.crop(w.getbbox()); w=w.resize((round(w.width*960/w.height),960),Image.LANCZOS)
sh=Image.new('RGBA',(W,H)); a=Image.new('L',(W,H)); X,Y=(W-w.width)//2-10,275; a.paste(w.getchannel('A').point(lambda v:int(v*.6)),(X+14,Y+26)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(20))); cv.alpha_composite(sh); cv.alpha_composite(w,(X,Y))
ref=Image.open(R+'publish/sky_dweller_saros_cover_9x16.jpg').convert('RGB'); r=134; S=4; m=Image.new('L',(2*r*S,)*2); ImageDraw.Draw(m).ellipse((0,0,2*r*S-1,2*r*S-1),fill=255); c=ref.crop((860-r,420-r,860+r,420+r)).convert('RGBA'); c.putalpha(m.resize((2*r,2*r),Image.LANCZOS)); cv.alpha_composite(c,(722,285))
g=np.clip((np.arange(H)-1080)/260,0,1)[:,None]*np.ones((1,W)); cv.alpha_composite(Image.fromarray(np.dstack([np.zeros((H,W,3),np.uint8),(g*205).astype(np.uint8)]),'RGBA'))
def line(t,y,col,s=128):
    while f(s).getlength(t)>860: s-=2
    q=Image.new('RGBA',(W,H)); ImageDraw.Draw(q).text((W/2+3,y+5),t,font=f(s),fill=(0,0,0,220),anchor='mm'); cv.alpha_composite(q.filter(ImageFilter.GaussianBlur(6))); ImageDraw.Draw(cv).text((W/2,y),t,font=f(s),fill=col,anchor='mm')
line('THIS ROLEX HAS',1335,(255,255,255)); line('A GEAR SHIFT.',1490,(120,230,180)); cv.convert('RGB').save(sys.argv[1],quality=93)

"""Daytona dial without its central seconds hand: mirrored minute track, white dial, DAYTONA re-lettered. dt.png -> dt_clean.png"""
import numpy as np,cv2,math,sys
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageOps
im=Image.open('dt.png').convert('RGBA'); S=im.size; cx=453; b=im.copy()
def mask(p,r=1.): m=Image.new('L',S); ImageDraw.Draw(m).polygon(p,fill=255); return m.filter(ImageFilter.GaussianBlur(r))
mir=Image.new('RGBA',S); f=ImageOps.mirror(im); mir.paste(f,(2*cx-S[0]+1,0))
b.paste(mir,(0,0),mask([(262,488),(280,484),(296,515),(306,545),(300,562),(268,548)]))
b.paste((251,251,251,255),(0,0),mask([(284,520),(300,520),(350,592),(428,700),(434,712),(424,712),(404,686),(396,672),(330,600),(278,545)],1.2))
g=(453,905); m=Image.new('L',S); d=ImageDraw.Draw(m); d.polygon([(492,820),(500,806),(530,838),(520,846),(500,838)],fill=255); b.paste(mir,(0,0),m.filter(ImageFilter.GaussianBlur(.8)))
yy,xx=np.mgrid[0:S[1],0:S[0]]; R=np.hypot(xx-g[0],yy-g[1]); A=np.degrees(np.arctan2(xx-g[0],g[1]-yy)); z=((R>103.5)&(R<120.5)&(A>12.6)&(A<36)); a=np.array(b); a[z]=(250,250,250,255); b=Image.fromarray(a)
k=6; t=Image.new('RGBA',(40*k,40*k)); q=ImageDraw.Draw(t); q.text((20*k,20*k),'N',font=ImageFont.truetype(sys.argv[1],int(18*k)),fill=(222,40,38,255),anchor='mm',stroke_width=3,stroke_fill=(222,40,38,255)); t=t.rotate(-18.6,3).resize((40,40),1); r=111; b.alpha_composite(t,(round(g[0]+r*math.sin(math.radians(18.6))-20),round(g[1]-r*math.cos(math.radians(18.6))-20)))
A2=np.array(im); red=((A2[...,0].astype(int)-A2[...,1])>25)&(R>103)&(R<121)&(A>-22)&(A<-12.2); al=(np.clip((A2[...,0].astype(int)-A2[...,1])/180,0,1)*255*red).astype('uint8'); L=Image.new('RGBA',S,(222,40,38,255)); L.putalpha(Image.fromarray(al)); b.alpha_composite(L.rotate(-42.6,3,center=g)); b.putalpha(im.getchannel('A')); b.save('dt_clean.png')

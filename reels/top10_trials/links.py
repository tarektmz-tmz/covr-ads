"""python3 links.py PHOTO : clean 'links in bio' panel from Tarek's own phone screenshot (29 Dec). Edit icons and the WhatsApp number are painted out. -> links_top.png, row1..3.png"""
import sys
from PIL import Image, ImageDraw
im=Image.open(sys.argv[1]).convert('RGB'); W=im.width; k=W/1320; d=ImageDraw.Draw(im)
def wipe(x0,y0,x1,y1): b=[round(v*k) for v in (x0,y0,x1,y1)]; d.rectangle(b,fill=im.getpixel((b[0]-3,b[1]+3)))
wipe(1120,580,1230,680); wipe(1030,850,1240,940); wipe(1030,1110,1240,1205); wipe(284,897,740,952)
im.crop((0,0,W,round(140*k))).save('links_top.png')
for i,(a,z) in enumerate(((511,749),(774,1013),(1038,1277))):
    c=im.crop((round(48*k),round(a*k),round(1272*k),round(z*k))).convert('RGBA'); m=Image.new('L',c.size); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),round(44*k),fill=255); c.putalpha(m); c.save(f'row{i+1}.png')

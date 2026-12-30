"""Weekly content plan as a story picture (Tarek 30 Dec: to show people how he plans his content). python3 build.py OUT.jpg   Public: no internal notes."""
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=os.path.dirname(os.path.abspath(__file__))+'/../../reels/'; W,H=1080,1920
def F(s,w='Bold'): f=ImageFont.truetype(R+'remakes/assets/oswald.ttf',s); f.set_variation_by_name(w); return f
GOLD=(217,185,106); CREAM=(246,242,234); GREY=(150,145,132)
c=lambda n:R+f'publish/{n}_cover_9x16.jpg'; k=lambda n:R+f'cards/slide_{n}.jpg'
t=lambda n:c('trial_'+n)
DAYS=[('WED','30 DEC',[('10:37',t('lose_money_walk_out')),('13:37',t('always_going_up')),('17:37',k('09_nautilus_5811')),('19:39',t('lost_value')),('21:37',c('patek_japan_part1_v2')),('23:41',t('make_you_money_2'))]),
('THU','31 DEC',[('10:37',t('ranking_availability')),('13:39',t('pepsi_bezel')),('17:37',k('04_offshore_26238st')),('19:41',t('best_datejust')),('21:37',c('datejust_box_papers'))]),
('FRI','1 JAN',[('10:37',t('airport')),('13:39',t('first_rolex')),('17:37',k('07_gmt_sprite')),('19:37',c('remake_sky_dweller_bezel'))]),
('SAT','2 JAN',[('10:37',c('lost_value_v3')),('13:37',c('remake_airport')),('17:37',k('03_nautilus_5711')),('19:37',c('nautilus5'))]),
('SUN','3 JAN',[('10:37',c('never_buy_retail_v4')),('13:37',c('remake_datejust_top5')),('17:37',k('11_gmt_pepsi')),('19:37',c('rolex_guide_store_offer'))]),
('MON','4 JAN',[('10:37',c('remake_top5_first_rolex')),('13:37',c('going_up_v1')),('17:37',k('10_daydate_olive')),('21:37',c('remake_ranking_12_tier_list'))]),
('TUE','5 JAN',[('10:37',c('make_money')),('13:37',c('remake_long_game')),('17:37',k('01_daytona_panda')),('21:37',c('remake_four_checks'))])]
LOW=('patek_japan','datejust_box','remake_','never_buy_retail_v4','going_up')   # covers with the title at the bottom
def thumb(p,w,h):
    if p=='S':
        im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),10,fill=GOLD+(255,)); ct(d,w/2,14,'6',F(62),(20,18,14)); ct(d,w/2,94,'STORIES',F(25),(20,18,14)); return im
    im=Image.open(p).convert('RGB'); r=w/h; card='/cards/' in p
    if card: s=min(w/im.width,h/im.height)*1.0; bg=im.resize((1,1)).resize((w,h)); x=im.resize((round(im.width*s),round(im.height*s)),3); bg=Image.new('RGB',(w,h),im.getpixel((8,8))); bg.paste(x,((w-x.width)//2,(h-x.height)//2)); im=bg
    else: ch=im.width/r; y=min(max(0,440 if any(q in p for q in LOW) and 'trial_' not in p else im.height*.1),im.height-ch); im=im.resize((w,h),3,box=(0,y,im.width,y+ch))
    m=Image.new('L',(w*4,h*4)); ImageDraw.Draw(m).rounded_rectangle((0,0,w*4-1,h*4-1),40,fill=255); im=im.convert('RGBA'); im.putalpha(m.resize((w,h),3)); return im
def ct(d,x,y,s,f,col): b=d.textbbox((0,0),s,font=f); d.text((x-(b[2]-b[0])/2-b[0],y),s,font=f,fill=col)
def build(out):
    bg=Image.open(R+'backgrounds/rolex/rolex_06_window.jpg').convert('RGB').resize((W,H)).filter(ImageFilter.GaussianBlur(40)); cv=Image.blend(bg,Image.new('RGB',(W,H),(12,11,9)),.86).convert('RGBA'); d=ImageDraw.Draw(cv)
    ct(d,540,225,'HOW I PLAN MY CONTENT',F(34,'Medium'),GOLD); ct(d,540,268,'ONE WEEK, ALREADY PLANNED',F(74),CREAM)
    y0,rh,tw,th=400,180,109,138
    for i,(a,b,L) in enumerate(DAYS):
        y=y0+i*rh; ov=Image.new('RGBA',cv.size); ImageDraw.Draw(ov).rounded_rectangle((60,y,1020,y+rh-10),22,fill=(255,250,235,20),outline=(217,185,106,60),width=2); cv.alpha_composite(ov); d=ImageDraw.Draw(cv)
        ct(d,125,y+32,a,F(50),GOLD); ct(d,125,y+98,b,F(28,'Medium'),CREAM)
        L=sorted(L+[('12:17','S')])
        for j,(h,p) in enumerate(L): x=192+j*117; cv.alpha_composite(thumb(p,tw,th),(x,y+5)); d=ImageDraw.Draw(cv); ct(d,x+tw/2,y+139,h,F(19,'Medium'),GREY)
        n=len(L)
    lg=Image.open(R+LOGO).convert('RGBA'); lg=lg.crop(lg.getbbox()); lg=lg.resize((round(lg.width*70/lg.height),74),3); cv.alpha_composite(lg,((W-lg.width)//2,1700)); cv.convert('RGB').save(out,quality=94)
LOGO='engine/ref2/awc_white.png'
if __name__=='__main__': build(sys.argv[1])

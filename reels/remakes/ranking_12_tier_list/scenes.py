# 12-watch tier board: big watch + verdict stamp on top, board fills up below, him bottom right
R=['rolex_03_green_chairs.jpg','rolex_01_wave_counter.jpg','rolex_06_window.jpg','rolex_02_round_table.jpg']
TIER={'IMPOSSIBLE':(RED,0),'HARD':(ORANGE,1),'MEDIUM':(YELLOW,2),'EASY':(GREEN,3)}
ITEMS=[('choc','Chocolate','Hard',['DAYTONA','CHOCOLATE'],'Oysterflex','TRADING CLOSE TO RETAIL','close to'),
('wimb2t','Two tone Wimbledon','Easy',['DATEJUST','WIMBLEDON'],'Two-tone','SECOND-HAND PRICES DROPPING','second hand'),
('batgirl','Bad Batgirl','Hard',['GMT-MASTER II','BATGIRL'],'Jubilee','A LONG WAITLIST','waitlist is a'),
('dj36','Datejust 36','Medium',['DATEJUST 36','BLUE'],'Jubilee','NOT MUCH ABOVE RETAIL','not trading'),
('oppink','Oyster perpetual 36','Hard',['OYSTER PERPETUAL','CANDY PINK'],'36 mm','YOU NEED A GOOD STORY','good story'),
('day2t','Two tone Daytona','Medium',['DAYTONA','TWO-TONE'],'Steel & yellow gold','3 OR 4 BOUTIQUES','three or'),
('panda','Daytona Panda','Impossible',['DAYTONA','PANDA'],'Steel','EVERYONE WANTS IT','Everyone wants'),
('skygreen','Sky dweller green','Impossible',['SKY-DWELLER','GREEN'],'Jubilee','BARELY ALLOCATED','barely getting'),
('pepsi','GMT Master II','Impossible',['GMT-MASTER II','PEPSI'],'Jubilee','DISCONTINUED','discontinued'),
('bluesy','Submariner two tone','Medium',['SUBMARINER','BLUESY'],'Two-tone','EASIER THAN STEEL','easier to'),
('ddrose','Day Date 40','Impossible',['DAY-DATE 40','OMBRÉ'],'Rose gold','LONG BUYING HISTORY','long buying'),
('air','Air King','Easy',['ROLEX','AIR-KING'],'Steel','WALK OUT WITH ONE TODAY','walk out')]
T=[at(i[1]) for i in ITEMS]; T[0]-=.12; END=at('If you want')
BY=912; RH=88
def row(name):
    c,i=TIER[name]; im=Image.new('RGBA',(900,RH-10),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,899,RH-11],16,fill=(12,14,13,205),outline=c+(150,),width=2)
    d.rounded_rectangle([0,0,232,RH-11],16,fill=c+(255,)); f=osw(42,'Bold'); d.text((116,(RH-10)/2),name,font=f,fill=DARK+(255,),anchor='mm'); return im
def stamp(name):
    c=TIER[name][0]; f=osw(84,'Bold'); w=int(f.getlength(name)); im=Image.new('RGBA',(w+64,124),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([2,2,w+61,121],18,fill=c+(255,)); d.text(((w+64)/2,62),name,font=f,fill=DARK+(255,),anchor='mm'); return im
# hook
scene(0,R[0],.3); h=T[0]
title([([('CAN YOU WALK IN',WHITE)],ser(96)),([('AND BUY IT?',YELLOW)],ser(128))],250,-1,h,0)
el(text([('12 ROLEX, RANKED BY A FORMER ROLEX EMPLOYEE',MINT)],osw(42)),W/2,560,-1,h)
show('panda',235,900,540,-1,h); show('pepsi',540,890,600,-1,h); show('ddrose',845,900,540,-1,h)
for n in TIER: el(row(n),W/2,BY+TIER[n][1]*RH+RH/2,T[0],END,'fade')
cnt=dict.fromkeys(TIER,0)
for k,(w_,_,v,nm,sub,note,np_) in enumerate(ITEMS):
    a=T[k]; b=T[k+1] if k<11 else END; V=v.upper(); c,r=TIER[V]
    scene(a,R[(k+1)%4],.27); tv=at(v,a+.3)
    show(w_,265,590,600,a,b)
    el(text([(f'{k+1} / 12',c if False else MINT)],osw(44)),690,318,a,b)
    y=385
    for j,s in enumerate(nm): el(text([(s,WHITE)],ser(78 if j==0 else 104),520),690,y+(0 if j==0 else 92),a+.08*j,b); 
    el(text([(sub,GOLD)],osw(44),520),690,562,a+.16,b)
    el(stamp(V),690,672,tv,b,'stamp')
    el(pill(note,size=40) if len(note)<24 else pill(note,size=36),690,792,max(at(np_,tv),tv+.3),b,'pop')
    x=90+232+62+cnt[V]*118; cnt[V]+=1; m=watch(w_,150); m=m.crop((0,int(m.height*.24),m.width,int(m.height*.24)+76))
    el(m,x,BY+r*RH+RH/2-5,tv+.15,END,'pop')
# end of voice: any of these, then guide card
scene(END,R[0],.28); e=LAST+.35
el(text([('ANY OF THESE',WHITE)],ser(110)),W/2,310,END,e); el(text([('WITHOUT THE WAIT',YELLOW)],osw(84)),W/2,430,at('without having'),e)
for i,n in enumerate(['panda','batgirl','skygreen','bluesy']): show(n,222+i*212,760,440,END+.1*i,e)
el(text('DM OR WHATSAPP  ·  LINK IN BIO',osw(48)),W/2,1110,at('reach out'),e)
ending(['WANT TO KNOW WHICH','ROLEX TO BUY NEXT?'],'NEXT',['panda','batgirl','skygreen'],e,True)

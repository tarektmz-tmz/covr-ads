R=['rolex_06_window.jpg','rolex_02_round_table.jpg','rolex_01_wave_counter.jpg','rolex_03_green_chairs.jpg']
def head(k,ti,t0,t1,y=250,size=92,hi=MINT):
    a=text([(k,hi)],osw(46)); el(a,W/2,y,t0,t1)
    im=text(ti,ser(size)); el(im,W/2,y+95,t0+.12,t1)
# hook
t=0; n=at('Not the end' if False else 'not the end')
scene(0,R[0],.3)
title([([('IS THE STEEL ROLEX',WHITE)],ser(88)),([('ERA ENDING?',YELLOW)],ser(112))],250,-1,n,0)
el(text([('A FORMER ROLEX EMPLOYEE EXPLAINS',MINT)],osw(44)),W/2,540,-1,n)
show('sub',245,930,600,-1,n); show('panda',540,910,650,-1,n); show('pepsi',825,930,600,-1,n)
m=at('the end of the mania')
scene(n,R[1],.3); head('NOT THE END OF','THESE TWO',n,m)
show('sub',330,850,760,at('Submariner'),m); show('panda',750,850,760,at('Daytona',4),m)
p=at('During the pandemic')
scene(m,R[1],.18); el(text([('THE END OF',WHITE)],osw(80)),W/2,620,m,p); el(text([('THE MANIA',YELLOW)],ser(170),940),W/2,790,m+.25,p,'stamp')
# pandemic
q=at('Then the market peaked'); s=at('Submariners and GMTs')
scene(p,R[2],.3); head('DURING THE PANDEMIC','STEEL WENT CRAZY',p,q)
d=at('sold for')-.4
show('dayblk',330,800,680,p+.4,s); show('panda',750,800,680,p+.55,s)
el(pill('SOLD FOR MULTIPLES OF RETAIL',size=50),W/2,1235,d+.4,s,'pop')
show('sub',230,800,620,s,q); show('batman',540,800,620,at('GMTs'),q); show('pepsi',850,800,620,at('GMTs')+.15,q)
el(pill('ALMOST IMPOSSIBLE TO BUY',size=50),W/2,1235,at('almost impossible'),q,'pop')
# market chart (illustration: peak 2022, down more than a third)
h=at("Hype doesn't last"); scene(q,R[0],.2); head('PRE-OWNED MARKET','PEAKED SPRING 2022',q,h,hi=GOLD)
def curve(k):
    im=Image.new('RGBA',(900,620),(0,0,0,0)); dr=ImageDraw.Draw(im); pts=[]
    for i in range(int(k*100)+1):
        u=i/100; v=.35+.65*math.exp(-((u-.42)/.17)**2) if u<.42 else .62+.38*math.exp(-((u-.42)/.16)**2); pts.append((30+u*840,590-v*540))
    dr.line([(30,590),(870,590)],fill=(255,255,255,120),width=3)
    if len(pts)>1: dr.line(pts,fill=(GREEN if k<=.42 else RED)+(255,),width=12,joint='curve')
    if k>.42: dr.line(pts[:43],fill=GREEN+(255,),width=12,joint='curve')
    x,y=pts[-1]; dr.ellipse([x-15,y-15,x+15,y+15],fill=WHITE+(255,)); return im
N=60; dur=at('since')-q-.2
for i in range(N):
    a=q+.2+dur*i/N; E.append(dict(im=np.asarray(curve((i+1)/N)),x=W/2,y=820,t0=a,t1=(a+dur/N if i<N-1 else h),a='cut',d=0))
el(pill('MORE THAN A THIRD DOWN',fg=WHITE,bg=(120,20,20),line=RED,size=54),W/2,1235,at('more than a third'),h,'pop')
k=at('The market is getting')
scene(h,R[3],.2); el(text([('HYPE DOESN\'T LAST.',WHITE)],ser(98)),W/2,560,h,k); el(text([('TASTE CHANGES.',MINT)],ser(98)),W/2,710,at('taste changes'),k); el(text([('AND ROLEX KNOWS IT.',YELLOW)],osw(76)),W/2,870,at('And Rolex knows'),k)
r=at('Rolex noticed') if False else at('noticed')-.9
scene(k,R[3],.3); head('TODAY','THE MARKET IS DRESSIER',k,r,size=80)
show('dj36',260,790,560,at('Smaller watches'),r); el(text([('SMALLER',WHITE)],osw(44)),260,1115,at('Smaller watches'),r)
show('n1908b',640 if False else 540,790,560,at('gold'),r); el(text([('GOLD',GOLD)],osw(44)),540,1115,at('gold'),r)
show('n1908l',820,790,560,at('tank'),r); el(text([('DRESS',WHITE)],osw(44)),820,1115,at('tank'),r)
el(pill('YOUNG BUYERS: MORE DRESS WATCHES',size=46),W/2,1235,at('Young buyers'),r,'pop')
l=at('and launched the Land'); g=at('In 2025',33); 
scene(r,R[1],.3); head('2023','THE ROLEX 1908',r,g); show('n1908l',W/2,790,740,r+.3,g)
el(pill('A REAL DRESS WATCH',size=50),W/2,1225,at('a real'),g,'pop')
scene(g,R[1],.3); head('2025','NEW GOLD BRACELET',g,l); show('n1908b',W/2,810,760,g+.2,l)
b=at('In 2025',40)
scene(l,R[2],.3); head('2025','LAND-DWELLER',l,b); show('ld',W/2,760,640,l+.2,b)
el(pill('SLIMMER',size=46),270,1140,at('slimmer'),b,'pop'); el(pill('INTEGRATED BRACELET',size=46),680,1140,at('integrated'),b,'pop'); el(pill('ALSO 36 MM',size=46),W/2,1230,at('36'),b,'pop')
o=at('Rolex also bought'); bb=at('the boring')
scene(b,R[0],.26); head('BEST PERFORMING IN 2025','NOT THE DAYTONA. NOT THE GMT.',b,o,size=62)
ty=at('They were')
show('panda',360,820,560,b+.6,ty); show('pepsi',720,820,560,at('GMT',44),ty)
for t_,na,y_,yy in((at('Date',45),'DATE','1',600),(at('Cellini'),'CELLINI','2',780),(at('Datejust'),'DATEJUST','3',960)):
    el(text([(na,WHITE)],ser(120)),W/2,yy-20,t_,o)
el(text([('"THE BORING ONES"',YELLOW)],osw(72)),W/2,1160,bb,o,'pop')
v=at('And Rolex has no'); f=at("That's the long game")
scene(o,R[3],.22); head('ROLEX ALSO BOUGHT','BUCHERER',o,v,y=480,size=130)
el(text("One of the world's biggest",osw(56)),W/2,790,at('one of'),v); el(text('watch retailers',osw(56)),W/2,865,at('one of')+.1,v)
el(pill('IT SEES WHAT PEOPLE BUY',size=52),W/2,1020,at('it can see'),v,'pop')
scene(v,R[2],.2); el(text([('NO SHAREHOLDERS',YELLOW)],ser(100)),W/2,480,v+.4,f)
el(text('Owned by the',osw(54)),W/2,640,at("It's owned"),f); el(text([('HANS WILSDORF FOUNDATION',MINT)],osw(76)),W/2,730,at('Hans'),f)
el(text([('ROLEX CAN THINK',WHITE)],osw(66)),W/2,930,at('Rolex can think'),f); el(text([('IN DECADES',WHITE)],ser(120)),W/2,1040,at('decades'),f)
z=at('Land',63); scene(f,R[2],.16); el(text([("THAT'S THE",WHITE)],osw(80)),W/2,620,f,z); el(text([('LONG GAME',YELLOW)],ser(160),940),W/2,780,f+.2,z,'stamp')
# land-dweller available
e=LAST+2.4
scene(z,R[0],.3); el(text([('DUBAI, UAE  ·  AVAILABLE NOW',MINT)],osw(56)),W/2,290,z,e); show('ld',W/2,680,640,z+.1,e)
el(text([('LAND-DWELLER 40  ·  127334',WHITE)],osw(54)),W/2,1040,z+.2,e); el(text([('AED 85,000',YELLOW)],ser(96)),W/2,1140,z+.4,e); el(text('DM OR WHATSAPP  ·  LINK IN BIO',osw(44)),W/2,1235,z+.6,e)
ending(['STOP BUYING LIKE A CUSTOMER.','START BUYING LIKE A DEALER.'],'DEALER',[],e,True)

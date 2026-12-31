"""What each trial shows in the winner style (win.py). pills: ('aed',phrase,price) ('up'/'down',phrase,boutique,market) ('red'/'mint'/'w',phrase,text). cut = where the old guide part starts (replaced by guide_voice)."""
W=(255,255,255); M=(126,224,184); ln=lambda t,c=W:[(t,c)]; nm=lambda a,b:[(a+'  ',W),(b,M)]
G,S,B,P5='1_gmt_126715chnr_black','4_skydweller_336239_black_oysterflex','3_submariner_126618ln_black','5_daydate40_228348rbr_black_diamond'
WIN=dict(
daydate5=dict(cut='The full list',title=[ln('THE 5 BEST'),ln('ROLEX DAY-DATE',M),ln('MODELS')],hook=['yg_green','rg_slate','rg_olive'],items=[
 dict(n=5,at='Number five',w=['yg_champ'],name=nm('DAY-DATE 40','CHAMPAGNE DIAL'),spec='Yellow gold  ·  Fluted bezel  ·  President',pills=[('aed','210,000',210000)]),
 dict(n=4,at='Number four',w=['rg_olive'],name=nm('DAY-DATE 40','OLIVE GREEN DIAL'),spec='Rose gold  ·  Fluted bezel  ·  President',pills=[('aed','229,000',229000)]),
 dict(n=3,at='Number three',w=['yg_green'],name=nm('DAY-DATE 40','GREEN DIAL'),spec='Yellow gold  ·  Fluted bezel  ·  President',pills=[('aed','242,000',242000)]),
 dict(n=2,at='Number two',w=['yg_gombre'],name=nm('DAY-DATE 40','GREEN OMBRÉ DIAL'),spec='Yellow gold  ·  Fluted bezel  ·  President',pills=[('aed','250,000',250000)]),
 dict(n=1,at='And number one',w=['rg_slate'],name=nm('DAY-DATE 40','SLATE OMBRÉ DIAL'),spec='Rose gold  ·  Fluted bezel  ·  President',pills=[('up','in the boutique','$59,450','$64,100','$59,000','$64,000')])]),

rosegold5=dict(cut='Want to know',title=[ln('5 ROSE GOLD'),ln('DAY-DATES',M),ln('WHICH DIAL COSTS MORE?')],head=[('5 ROSE GOLD ',W),('DAY-DATE',M),(' DIALS',W)],hook=['rg_olive','rg_eisen','rg_slate'],items=[
 dict(n=5,at='Number five',w=['rg_white'],name=nm('DAY-DATE 40','WHITE DIAL'),spec='Rose gold  ·  Fluted bezel  ·  President',pills=[('aed','220,000',220000)]),
 dict(n=4,at='Number four',w=['rg_olive'],name=nm('DAY-DATE 40','OLIVE GREEN DIAL'),spec='Rose gold  ·  Fluted bezel  ·  President',pills=[('aed','229,000',229000)]),
 dict(n=3,at='Number three',w=['rg_chocd'],name=nm('DAY-DATE 40','CHOCOLATE DIAMOND DIAL'),spec='Rose gold  ·  Fluted bezel  ·  President',pills=[('aed','230,000',230000)]),
 dict(n=2,at='Number two',w=['rg_slate'],name=nm('DAY-DATE 40','SLATE OMBRÉ DIAL'),spec='Rose gold  ·  Fluted bezel  ·  President',pills=[('aed','240,000',240000)]),
 dict(n=1,at='And number one',w=['rg_eisen'],name=nm('DAY-DATE 40','EISENKIESEL DIAMOND DIAL'),spec='Rose gold  ·  Fluted bezel  ·  President',pills=[('aed','280,000',280000),('mint','just for the','+ AED 60,000 FOR THE DIAL')])]),
daydate_retail=dict(cut='Before you say',title=[ln('3 DAY-DATES'),ln('NEVER BUY THESE',M),ln('AT RETAIL')],head=[('3 DAY-DATES ',W),('NEVER BUY AT RETAIL',M)],hook=['wg_blue','pt_ice',P5],items=[
 dict(n=3,at='Platinum',w=['pt_ice'],name=nm('DAY-DATE 40','ICE BLUE DIAL'),spec='Platinum  ·  President',pills=[('down','the market','$75,200','$69,500','$75,000','$69,000')]),
 dict(n=2,at='White gold',w=['wg_blue'],name=nm('DAY-DATE 40','BLUE OMBRÉ DIAL'),spec='White gold  ·  Fluted bezel  ·  President',pills=[('down','the market#2','$59,200','$53,150','$59,000','$53,000')]),
 dict(n=1,at='And the worst',w=[P5],name=nm('DAY-DATE 40','DIAMOND DIAL & BEZEL'),spec='Yellow gold  ·  Diamond bezel  ·  President',pills=[('down','the market#3','$85,100','$71,980','$85,000','$72,000'),('red','You lose','YOU LOSE $13,120')])]),
wrong_metal=dict(cut='We have the full',title=[ln('SAME ROLEX'),ln('WRONG METAL',M),ln('YOU LOSE MONEY')],head=[('SAME ROLEX, ',W),('WRONG METAL',M)],hook=['skygreen',S,B],items=[
 dict(at='Sky-Dweller',w=['skygreen'],name=nm('SKY-DWELLER','GREEN DIAL'),spec='Steel & white gold  ·  Jubilee',pills=[('up','the market','$19,600','$28,600','$19,000','$28,000')]),
 dict(at='Same watch',w=[S],name=nm('SKY-DWELLER','WHITE GOLD'),spec='Full white gold  ·  Oysterflex',pills=[('down','the market#2','$58,340','$45,100','$58,000','$45,000')]),
 dict(at='Submariner in',w=['subdate'],name=nm('SUBMARINER','STEEL'),spec='Black dial  ·  Date',pills=[('mint','holds its','HOLDS ITS VALUE')]),
 dict(at='In full',w=[B],name=nm('SUBMARINER','YELLOW GOLD'),spec='Full yellow gold  ·  Black dial',pills=[('down','the market#3','$55,640','$43,400','$55,000','$43,000'),('red','More gold','MORE GOLD IS NOT MORE MONEY')])]),
boarding2=dict(cut='Know it',title=[ln('YOUR FLIGHT'),ln('IS BOARDING',M),ln('WHICH ROLEX?')],head=[('YOUR FLIGHT IS BOARDING: ',W),('WHICH ROLEX?',M)],hook=['batman',G],items=[
 dict(n=1,at='Watch one',w=['batman'],name=nm('GMT-MASTER II','"BATMAN"'),spec='Steel  ·  Black & blue bezel'),
 dict(n=2,at='Watch two',w=[G],name=nm('GMT-MASTER II','ROSE GOLD'),spec='Full rose gold',pills=[('w','Most people','MOST PEOPLE TAKE THIS ONE'),('down','the market','$58,100','$47,000','$58,000','$47,000')]),
 dict(n=1,at='The steel one',w=['batman'],name=nm('GMT-MASTER II','"BATMAN"'),spec='Steel  ·  Black & blue bezel',pills=[('mint','everyone is','EVERYONE IS ASKING FOR IT'),('mint','Take the steel','TAKE THE STEEL')])]),
worth_wait=dict(cut="It's all in",title=[ln('ROLEX SAID "WAIT"?'),ln('WORTH IT',M),ln('OR WALK AWAY?')],head=[('WORTH THE WAIT, ',W),('OR WALK AWAY?',M)],hook=['mint','panda',G],items=[
 dict(at='The Datejust',w=['mint'],name=nm('DATEJUST 41','GREEN DIAL'),spec='Steel & white gold  ·  Fluted bezel  ·  Jubilee',pills=[('up','the market','$13,050','$18,900','$13,000','$19,000'),('mint','Wait for it','WAIT FOR IT')]),
 dict(at='The GMT-Master',w=[G],name=nm('GMT-MASTER II','ROSE GOLD'),spec='Full rose gold',pills=[('down','the market#2','$58,100','$47,000','$58,000','$47,000'),('red','Walk away','WALK AWAY')]),
 dict(at='And this one',w=['panda'],name=nm('DAYTONA','"PANDA"'),spec='Steel  ·  White dial',pills=[('mint','Wait or walk','TELL US IN THE COMMENTS')])]),
best_datejust=dict(cut='The wrong dial',title=[ln('THE BEST'),ln('ROLEX DATEJUST 41',M),ln('DIALS')],hook=['wimb','mint','djblue'],items=[
 dict(at='If you are going',w=['wimb','mint'],name=nm('DATEJUST 41','FLUTED BEZEL'),spec='White gold fluted bezel  ·  Jubilee bracelet',pills=[('mint','And you need','GO FOR ONE OF THESE TWO DIALS')]),
 dict(n=2,at='The Wimbledon',w=['wimb'],name=nm('DATEJUST 41','WIMBLEDON'),spec='Steel & white gold  ·  Fluted bezel  ·  Jubilee',pills=[('mint','one of the most','ONE OF THE MOST LOVED DIALS')]),
 dict(n=1,at='Or the mint',w=['mint'],name=nm('DATEJUST 41','MINT GREEN DIAL'),spec='Steel & white gold  ·  Fluted bezel  ·  Jubilee',pills=[('mint','stands out','STANDS OUT ON THE WRIST')]),
 dict(at='We are real dealers',w=['wimb','mint'],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what sells','WE KNOW WHAT SELLS'),('mint','what makes','WE KNOW WHAT MAKES MONEY')])]),
first_rolex=dict(cut='We have prepared',title=[ln('YOUR'),ln('FIRST ROLEX?',M),ln("DON'T GET IT WRONG")],head=[('YOUR FIRST ROLEX: ',W),("DON'T GET IT WRONG",M)],hook=['mint','subdate','wimb'],items=[
 dict(n=1,at='If you are going',w=['mint','wimb'],name=nm('DATEJUST','EVERYDAY WATCH'),spec='Green dial or Wimbledon',pills=[('mint',"That's the perfect",'THE PERFECT EVERYDAY CLASSIC')]),
 dict(n=2,at='If you are going#2',w=['subdate','starbucks'],name=nm('SUBMARINER','SPORT WATCH'),spec='Black or green',pills=[('mint',"It's the ultimate",'THE ULTIMATE SPORT ROLEX'),('mint','and it holds','HOLDS VALUE LIKE A ROCK')]),
 dict(at='We are real dealers',w=['mint','subdate','starbucks'],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what sells','WE KNOW WHAT SELLS'),('mint','what makes','WE KNOW WHAT MAKES MONEY')])]),
ranking_availability=dict(cut='And if you want',title=[ln('ROLEX AT RETAIL'),ln('IMPOSSIBLE',M),ln('TO EASY')],head=[('ROLEX AT RETAIL: ',W),('IMPOSSIBLE TO EASY',M)],hook=['ombre_rose','batman','panda'],items=[
 dict(at='If you are going',w=['ombre_rose'],name=nm('DAY-DATE','OMBRÉ DIAL'),spec='Rose gold  ·  President',pills=[('red','almost impossible','ALMOST IMPOSSIBLE'),('red','You need a very','NEEDS PURCHASE HISTORY'),('red','two to three','WAIT 2 TO 3 YEARS')]),
 dict(at='If you are going#2',w=['batman'],name=nm('GMT-MASTER II','"BATMAN"'),spec='Steel  ·  Black & blue bezel',pills=[('red',"it's a hard",'HARD TO GET'),('w','Now that the','THE PEPSI IS GONE'),('mint','everyone is asking','EVERYONE IS ASKING FOR IT')]),
 dict(at='We are real dealers',w=['panda','batman','ombre_rose'],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what sells','WE KNOW WHAT SELLS'),('mint','what makes','WE KNOW WHAT MAKES MONEY')])]),
pepsi_bezel=dict(kind='pepsi',cut='If you want to know',title=[ln('TURN THIS BEZEL.'),ln('THE TIME STAYS,',M),ln('THE CITY CHANGES.',M)],head=[('ROLEX ',W),('GMT-MASTER II "PEPSI"',M)],hook=['pepsi']),
sub_bezel=dict(kind='sub',cut='Want to know',title=[ln('THIS BEZEL'),ln('ONLY TURNS',M),ln('ONE WAY.',M)],head=[('ROLEX ',W),('SUBMARINER',M)],hook=['sub']),
dealer4=dict(kind='dealer',cut='We are real dealers',title=[ln('4 QUESTIONS TO ASK'),ln('BEFORE YOU PAY',M),ln('A WATCH DEALER')],head=[('4 QUESTIONS TO ASK ',W),('BEFORE YOU PAY',M)],hook=['subdate']),
airport=dict(kind='airport',cut='We have a guide',title=[ln('THE ROLEX COUNTER'),ln('WITH NO',M),ln('WAITING LIST',M)],head=[('THE ROLEX COUNTER WITH ',W),('NO WAITING LIST',M)],hook=['subdate','batman','mint']),
datejust5b=dict(sp=1.0,off=0,title=[ln('THE 5 BEST'),ln('ROLEX DATEJUST',M),ln('MODELS')],hook=['wimb','mint','dj_choc'],items=[
 dict(n=5,at='Number five',w=['dj_blue'],name=nm('DATEJUST 41','BLUE DIAL'),spec='Steel  ·  Smooth bezel  ·  Jubilee  ·  Ref. 126300',pills=[('aed','49,500',49500)]),
 dict(n=4,at='Number four',w=['wimb'],name=nm('DATEJUST 41','WIMBLEDON'),spec='Steel & white gold  ·  Fluted bezel  ·  Ref. 126334',pills=[('aed','65,000',65000)]),
 dict(n=3,at='Number three',w=['mint'],name=nm('DATEJUST 41','MINT GREEN DIAL'),spec='Steel & white gold  ·  Fluted bezel  ·  Ref. 126334',pills=[('aed','68,500',68500)]),
 dict(n=2,at='Number two',w=['dj_wimbtt'],name=nm('DATEJUST 41','WIMBLEDON TWO-TONE'),spec='Steel & yellow gold  ·  Fluted bezel  ·  Ref. 126333',pills=[('aed','76,000',76000)]),
 dict(n=1,at='And number one',w=['dj_choc'],name=nm('DATEJUST 41','CHOCOLATE DIAMOND DIAL'),spec='Steel & Everose gold  ·  Fluted bezel  ·  Ref. 126331',pills=[('aed','diamond dial',89000)])]),
)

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
five_tests=dict(kind='five',sp=1.0,off=0,title=[ln('USED DATEJUST?'),ln('TIP IT ON ITS SIDE',M)],head=[('5 CHECKS ',W),('BEFORE YOU BUY USED',M)],hook=['mint']),
five_tests_reel=dict(src='five_tests',noguide=1,kind='five',sp=1.0,off=0,title=[ln('USED DATEJUST?'),ln('TIP IT ON ITS SIDE',M)],head=[('5 CHECKS ',W),('BEFORE YOU BUY USED',M)],hook=['mint']),
check_bracelet=dict(src='five_tests',kind='five',only='bracelet',sp=1.0,off=0,parts=[(.15,4.62),(25.72,33.97)],gt=[('WE TEACH YOU ',W),('WHAT TO BUY, AND HOW',M)],title=[ln('USED DATEJUST?'),ln('TIP IT ON ITS SIDE',M)],head=[('CHECK THE BRACELET ',W),('BEFORE YOU BUY USED',M)],hook=['mint']),
check_bezel_crown=dict(cbg='backgrounds/rolex/rolex_03_green_chairs.jpg',bg='backgrounds/rolex/rolex_05_wave_wall.jpg',bgb=.38,src='five_tests',kind='five',only='bezel',sp=1.0,off=0,parts=[(6.43,10.40),(10.96,16.35),(25.72,31.55)],gt=[('WE TEACH YOU ',W),('WHAT TO BUY, AND HOW',M)],title=[ln('USED SUBMARINER?'),ln('TURN THE BEZEL FIRST',M)],head=[('2 CHECKS ',W),('BEFORE YOU BUY USED',M)],hook=["subdate"]),
check_date_chrono=dict(cbg='backgrounds/rolex/rolex_04_green_chairs_sq.jpg',bg='backgrounds/rolex/rolex_01_wave_counter.jpg',bgb=.42,src='five_tests',kind='five',only='date',sp=1.0,off=0,parts=[(17.24,20.0),(20.78,25.70),(25.72,31.55)],gt=[('WE TEACH YOU ',W),('WHAT TO BUY, AND HOW',M)],title=[ln('USED ROLEX?'),ln('GO PAST MIDNIGHT',M)],head=[('2 CHECKS ',W),('BEFORE YOU BUY USED',M)],hook=['mint']),
guide_sky=dict(src='best_datejust',bg='backgrounds/rolex/rolex_02_round_table.jpg',bgb=.5,gt=[('ONE WATCH ',W),('IS NOT ENOUGH?',M)],cut='The wrong dial',title=[ln('THE BEST')],hook=['wimb'],items=[dict(at='If you are going',w=['wimb'],name=ln('X'))]),
guide_box=dict(src='best_datejust',bg='backgrounds/rolex/rolex_04_green_chairs_sq.jpg',bgb=.5,gt=[('KNOW BEFORE ',W),('YOU BUY',M)],cut='The wrong dial',title=[ln('THE BEST')],hook=['wimb'],items=[dict(at='If you are going',w=['wimb'],name=ln('X'))]),
guide_rank=dict(src='best_datejust',bg='backgrounds/rolex/rolex_06_window.jpg',bgb=.5,gt=[('WHICH ROLEX ',W),('IS NEXT?',M)],cut='The wrong dial',title=[ln('THE BEST')],hook=['wimb'],items=[dict(at='If you are going',w=['wimb'],name=ln('X'))]),
guide_pepsi=dict(src='best_datejust',bg='backgrounds/rolex/rolex_03_green_chairs.jpg',bgb=.5,gt=[('LEARN TO BUY ',W),('LIKE A DEALER',M)],cut='The wrong dial',title=[ln('THE BEST')],hook=['wimb'],items=[dict(at='If you are going',w=['wimb'],name=ln('X'))]),
patek_guide=dict(src='best_datejust',bg='backgrounds/patek/patek_01_salon.jpg',bgb=.45,gt=[('FROM PATEK ',W),('TO ROLEX',M)],cut='The wrong dial',title=[ln('THE BEST')],hook=['wimb'],items=[dict(at='If you are going',w=['wimb'],name=ln('X'))]),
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

retail5=dict(sp=1.0,off=0,title=[ln('5 ROLEX WATCHES'),ln('NEVER BUY THESE',M),ln('AT RETAIL')],head=[('5 ROLEX ',W),('NEVER BUY AT RETAIL',M)],hook=['2_skydweller_336938_black_jubilee',G,P5],items=[
 dict(n=1,at='One the',w=[G],name=nm('GMT-MASTER II','ROSE GOLD'),spec='Full rose gold',pills=[('down','$58,100','$58,100','$47,000','$58,100','$47,000'),('red',"That's",'YOU LOSE $11,100')]),
 dict(n=2,at='Two the',w=[S],name=nm('SKY-DWELLER','WHITE GOLD'),spec='Full white gold  ·  Oysterflex',pills=[('down','$58,340','$58,340','$45,100','$58,340','$45,100'),('red',"That's#2",'YOU LOSE $13,240')]),
 dict(n=3,at='Three the',w=['2_skydweller_336938_black_jubilee'],name=nm('SKY-DWELLER','YELLOW GOLD'),spec='Full yellow gold  ·  Jubilee',pills=[('down','$67,200','$67,200','$53,900','$67,200','$53,900'),('red',"that's#3",'YOU LOSE $13,300')]),
 dict(n=4,at='Four the',w=[B],name=nm('SUBMARINER','YELLOW GOLD'),spec='Full yellow gold  ·  Black dial',pills=[('down','$55,640','$55,640','$43,400','$55,640','$43,400'),('red','You lose','YOU LOSE $12,240')]),
 dict(n=5,at='Five the',w=[P5],name=nm('DAY-DATE 40','DIAMOND DIAL & BEZEL'),spec='Yellow gold  ·  Diamond bezel  ·  President',pills=[('down','$85,100','$85,100','$71,980','$85,100','$71,980'),('red',"That's over",'YOU LOSE $13,120')])]),
lost6=dict(sp=1.0,off=0,title=[ln('6 ROLEX WATCHES'),ln('THAT LOST',M),ln('THEIR VALUE',M)],hook=['lv3_explorer_224270','lv2_milgauss_116400gv','lv4_seadweller_126603'],items=[
 dict(n=1,at='One Rolex',w=['lv1_airking_126900'],name=nm('AIR-KING','STEEL'),spec='Oystersteel  ·  Black dial',pills=[('red','It peaked','2022 PEAK: $8,500'),('red','Today','TODAY: $7,600'),('red','High supply','HIGH SUPPLY, NO DEMAND')]),
 dict(n=2,at='Two Rolex',w=['lv2_milgauss_116400gv'],name=nm('MILGAUSS','STEEL'),spec='Oystersteel  ·  Green crystal',pills=[('red','It hit','2022: $22,000'),('red',"Now it's",'NOW: UNDER $11,000'),('red',"That's a",'52% DROP')]),
 dict(n=3,at='Three Rolex',w=['lv3_explorer_224270'],name=nm('EXPLORER','STEEL'),spec='Oystersteel  ·  Black dial',pills=[('red','No color','NO COLOR, NO STORY'),('red','There is no','NO HYPE'),('red','It lost its','LOST ITS DEMAND')]),
 dict(n=4,at='Four two-tone',w=['lv4_seadweller_126603'],name=nm('SEA-DWELLER','TWO-TONE'),spec='Steel & yellow gold',pills=[('red','A big','BIG AND CHUNKY'),('red','The price is','COSTS MORE THAN STEEL'),('red','no demand for it','NO DEMAND')]),
 dict(n=5,at='Five full',w=['2_skydweller_336938_black_jubilee'],name=nm('SKY-DWELLER','YELLOW GOLD'),spec='Full yellow gold  ·  Jubilee',pills=[('red','Another big','BIG AND FLASHY'),('red','the market price','20 TO 30% LESS THAN RETAIL')]),
 dict(n=6,at='Six Rolex#2',w=['lv6_deepsea_challenge_126067'],name=nm('DEEPSEA CHALLENGE','50 MM'),spec='Titanium',pills=[('red','a 50','50 MM ON THE WRIST?'),('red','a real challenge','HARD TO FIND A BUYER')])]),
going5=dict(sp=1.0,off=0,title=[ln('5 ROLEX WATCHES'),ln('ALWAYS GOING UP',M),ln('IN VALUE')],hook=['skygreen','panda','pepsi'],items=[
 dict(n=1,at='One the',w=['pepsi'],name=nm('GMT-MASTER II','"PEPSI"'),spec='Steel  ·  Jubilee',pills=[('up','$13,000','$13,000','$35,400','$13,000','$35,400'),('mint','172%','172% UP IN VALUE')]),
 dict(n=2,at='Two the',w=['panda'],name=nm('DAYTONA','"PANDA"'),spec='Steel  ·  White dial',pills=[('up','$18,300','$18,300','$38,700','$18,300','$38,700'),('mint','111%','111% UP IN VALUE')]),
 dict(n=3,at='Three the',w=['skygreen'],name=nm('SKY-DWELLER','GREEN DIAL'),spec='Steel & white gold  ·  Jubilee',pills=[('up','$19,600','$19,600','$28,600','$19,600','$28,600'),('mint','45%','45% UP IN VALUE')]),
 dict(n=4,at='Four the',w=['mint'],name=nm('DATEJUST 41','GREEN DIAL'),spec='Steel & white gold  ·  Fluted bezel  ·  Jubilee',pills=[('up','$13,050','$13,050','$18,900','$13,050','$18,900'),('mint','45%#2','45% UP IN VALUE')]),
 dict(n=5,at='Five the',w=['ombre_rose'],name=nm('DAY-DATE 40','OMBRÉ DIAL'),spec='Rose gold  ·  President',pills=[('up','$59,450','$59,450','$64,100','$59,450','$64,100'),('mint','8% up','8% UP IN VALUE')])]),
money5=dict(sp=1.0,off=0,title=[ln('ROLEX WATCHES'),ln('THAT MAKE YOU',M),ln('MONEY',M)],hook=['pepsi','panda','batman'],items=[
 dict(at='Pay attention',w=['batman','panda','pepsi'],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what sells','WE KNOW WHAT SELLS'),('mint','what makes','WE KNOW WHAT MAKES MONEY')]),
 dict(n=1,at='If you are',w=['panda','dayblack'],name=nm('DAYTONA','GO FOR FULL STEEL'),spec='White dial "Panda" or black dial',pills=[('mint','high demand','IN HIGH DEMAND'),('mint','that will make','THEY MAKE YOU MONEY')]),
 dict(n=2,at='If you are#2',w=['pepsi','batman','wayne'],name=nm('GMT-MASTER II','GO FOR STEEL ONLY'),spec='"Pepsi", "Batman" or "Bruce Wayne"',pills=[('mint','Everyone is','EVERYONE IS ASKING FOR THEM'),('mint','easy to sell','EASY TO SELL ANYTIME')])]),
first5=dict(sp=1.0,off=0,title=[ln('TOP 5 PICKS FOR'),ln('YOUR FIRST ROLEX',M),ln('ENTRY TO LUXURY')],head=[('TOP 5 PICKS FOR ',W),('YOUR FIRST ROLEX',M)],hook=['mint','panda','yg_gombre'],items=[
 dict(n=1,at='One the',w=['mint','wimb'],name=nm('DATEJUST 41','ENTRY LEVEL'),spec='Mint green or Wimbledon dial',pills=[('w','or Wimbledon','AED 68,500  |  AED 65,000'),('mint','the perfect everyday','THE PERFECT EVERYDAY CLASSIC')]),
 dict(n=2,at='Two the',w=['subdate','starbucks'],name=nm('SUBMARINER','SPORT'),spec='Black or green',pills=[('w','black or','AED 59,000  |  AED 60,000'),('mint','The Ultimate','THE ULTIMATE SPORT ROLEX'),('mint','it holds','HOLDS VALUE LIKE A ROCK')]),
 dict(n=3,at='Three the',w=['batman','wayne'],name=nm('GMT-MASTER II','STATEMENT'),spec='"Batman" or "Bruce Wayne"',pills=[('w','Batman or','AED 68,000  |  AED 84,000'),('mint','the high demand','EVERYONE IS CHASING IT')]),
 dict(n=4,at='Four the',w=['panda','dayblack'],name=nm('DAYTONA','ICON'),spec='"Panda" or black dial',pills=[('w','Panda or','AED 140,000  |  AED 119,000'),('mint','one of the greatest','ONE OF THE GREATEST ROLEX')]),
 dict(n=5,at='Five the',w=['rg_slate','yg_gombre'],name=nm('DAY-DATE 40','LUXURY'),spec='Rose gold slate or yellow gold green ombré',pills=[('w','gold slate','AED 240,000  |  AED 250,000'),('mint','with the presidential','THE PRESIDENT BRACELET'),('mint','Start anywhere',"YOU CAN'T GO WRONG")])]),
offer5=dict(sp=1.0,off=0,title=[ln('OFFERED A ROLEX?'),ln('IS IT A',M),ln('GOOD BUY?',M)],hook=['mint','subdate',S],items=[
 dict(at='Will it',w=[S],name=ln('WILL IT LOSE ITS VALUE?',M),spec='From the boutique'),
 dict(at='Or a',w=['subdate'],name=ln('OVERCHARGED?',M),spec='From a dealer',pills=[('w','paying market','OR PAYING MARKET PRICE?')])]),
steel_era=dict(sp=1.0,off=0,title=[ln('IS THE STEEL'),ln('ROLEX ERA',M),ln('OVER?')],hook=['subdate','panda','batman'],items=[
 dict(at='During the',w=['subdate','panda','batman'],name=nm('STEEL SPORTS','WENT CRAZY'),spec='During the pandemic',pills=[('mint','Daytona sold','DAYTONA: MULTIPLES OF RETAIL'),('mint','Submariners and','ALMOST IMPOSSIBLE TO BUY')]),
 dict(at='Then the market',w=['panda'],name=nm('THE MARKET','PEAKED'),spec='Spring 2022',pills=[('red','fallen more','DOWN MORE THAN A THIRD'),('w',"Hype doesn't","HYPE DOESN'T LAST")]),
 dict(at='The market is getting',w=['n1908','mint'],name=nm('THE MARKET IS','GETTING DRESSIER'),spec='Smaller watches, gold, dress watches',pills=[('mint','Young buyers','YOUNG BUYERS CHOOSE DRESS')]),
 dict(at='In 2023',w=['n1908'],name=nm('ROLEX 1908','2023'),spec='A real dress watch',pills=[('mint','brand new gold','2025: NEW GOLD BRACELET')]),
 dict(at='launched the Land',w=['land'],name=nm('LAND-DWELLER','2025'),spec='Slimmer  ·  Integrated bracelet',pills=[('mint','36 millimeters','IN 36 MM TOO')]),
 dict(at='In 2025#2',w=['mint','wimb'],name=nm('BEST PERFORMING','IN 2025'),spec='Source: WatchCharts',pills=[('mint','They were','DATE, CELLINI, DATEJUST')]),
 dict(at='Rolex also',w=['land','n1908'],name=nm('ROLEX BOUGHT','BUCHERER'),spec="One of the world's biggest watch retailers",pills=[('mint','it can see','IT SEES WHAT PEOPLE BUY')]),
 dict(at='And Rolex has no',w=['subdate','n1908','land'],name=nm('NO','SHAREHOLDERS'),spec='Owned by the Hans Wilsdorf Foundation',pills=[('mint','think in decades','IT CAN THINK IN DECADES')]),
 dict(at='Land Dweller#2',w=['land'],name=nm('LAND-DWELLER 40','WHITE DIAL'),spec='Steel & white gold  ·  Ref. 127334',pills=[('aed','available now',85000)])]),
# ---- the 5 trials of 30 Dec, rebuilt in the same style (Tarek 31 Dec: all trials consistent)
never_buy_retail=dict(cut='And we have a guide',title=[ln('ROLEX WATCHES'),ln('NEVER BUY THESE',M),ln('AT RETAIL')],head=[('ROLEX WATCHES: ',W),('NEVER BUY AT RETAIL',M)],hook=[S,G,B],items=[
 dict(n=1,at='If you are',w=[G],name=nm('GMT-MASTER II','ROSE GOLD'),spec='Full rose gold',pills=[('down','$58,100','$58,100','$47,000','$58,100','$47,000'),('red',"That's",'YOU LOSE $11,100')]),
 dict(n=2,at='If you are#2',w=[S],name=nm('SKY-DWELLER','WHITE GOLD'),spec='Full white gold  ·  Oysterflex',pills=[('down','$58,340','$58,340','$45,100','$58,340','$45,100'),('red',"That's#2",'YOU LOSE $13,240')]),
 dict(at='We are real',w=[S,G],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what makes','WE KNOW WHAT MAKES MONEY')])]),
lose_money_walk_out=dict(cut='So before you buy',title=[ln('YOU LOSE MONEY'),ln('THE SECOND',M),ln('YOU WALK OUT',M)],hook=['2_skydweller_336938_black_jubilee',B,P5],items=[
 dict(n=1,at='If you are',w=['2_skydweller_336938_black_jubilee'],name=nm('SKY-DWELLER','YELLOW GOLD'),spec='Full yellow gold  ·  Jubilee',pills=[('down','$67,200','$67,200','$53,900','$67,200','$53,900'),('red','You lose#2','YOU LOSE $13,300')]),
 dict(n=2,at='If you are#2',w=[B],name=nm('SUBMARINER','YELLOW GOLD'),spec='Full yellow gold  ·  Black dial',pills=[('down','$55,640','$55,640','$43,400','$55,640','$43,400'),('red','You lose#3','YOU LOSE $12,240')]),
 dict(at='We are real',w=['2_skydweller_336938_black_jubilee',B],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what makes','WE KNOW WHAT MAKES MONEY')])]),
always_going_up=dict(cut='And if you want',title=[ln('THESE ROLEX ARE'),ln('ALWAYS GOING UP',M),ln('IN VALUE')],hook=['skygreen','pepsi','mint'],items=[
 dict(n=1,at='If you are',w=['skygreen'],name=nm('SKY-DWELLER','GREEN DIAL'),spec='Steel & white gold  ·  Jubilee',pills=[('up','$19,600','$19,600','$28,600','$19,600','$28,600'),('mint',"That's",'45% UP IN VALUE')]),
 dict(n=2,at='If you are#2',w=['mint'],name=nm('DATEJUST 41','GREEN DIAL'),spec='Steel & white gold  ·  Fluted bezel  ·  Jubilee',pills=[('up','$13,050','$13,050','$18,900','$13,050','$18,900'),('mint',"That's#2",'45% UP IN VALUE')]),
 dict(at='We are real',w=['skygreen','mint'],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what makes','WE KNOW WHAT MAKES MONEY')])]),
lost_value=dict(cut='We have a full',title=[ln('THESE ROLEX'),ln('LOST THEIR VALUE',M)],hook=['lv3_explorer_224270','lv6_deepsea_challenge_126067','lv2_milgauss_116400gv'],items=[
 dict(n=1,at='If you are',w=['lv3_explorer_224270'],name=nm('EXPLORER','STEEL'),spec='Oystersteel  ·  Black dial',pills=[('red','No color','NO COLOR, NO STORY'),('red','It lost','LOST ITS DEMAND'),('red','and no one','NO ONE IS ASKING FOR IT')]),
 dict(n=2,at='If you are#2',w=['lv6_deepsea_challenge_126067'],name=nm('DEEPSEA CHALLENGE','50 MM'),spec='Titanium',pills=[('red','50 millimeters','50 MM ON THE WRIST'),('red','a real challenge','HARD TO FIND A BUYER')]),
 dict(at='We are real',w=['lv3_explorer_224270','lv6_deepsea_challenge_126067'],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what makes','WE KNOW WHAT MAKES MONEY')])]),
make_you_money_2=dict(cut='If you want to learn',title=[ln('ROLEX THAT HOLD'),ln('YOUR MONEY',M),ln('AND MAKE YOU MORE',M)],head=[('ROLEX THAT ',W),('HOLD YOUR MONEY',M)],hook=['skyblue','subdate','skygreen'],items=[
 dict(n=1,at='If you are',w=['nodate','subdate','starbucks'],name=nm('SUBMARINER','GO FOR STEEL ONLY'),spec='Black no date, black date or green',pills=[('mint','one of these','PICK ONE OF THESE THREE')]),
 dict(n=2,at='If you are#2',w=['skyblue','skygreen'],name=nm('SKY-DWELLER','STEEL & WHITE GOLD'),spec='Blue dial or green dial',pills=[('mint','the blue','BLUE OR GREEN DIAL ONLY'),('red','Other dials','OTHER DIALS LOSE VALUE')]),
 dict(at='We are real',w=['subdate','skygreen'],name=ln('WE ARE REAL DEALERS'),spec='In the market, in Dubai',pills=[('mint','what makes','WE KNOW WHAT MAKES MONEY')])]),
)

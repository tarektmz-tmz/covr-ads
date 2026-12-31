"""Estimated word times for the SILENT preview (replaced by the real ones when the voice exists)."""
import json,os
T="""Warning. Before you buy a Rolex in the new year, watch this. | It is reported that on January first, steel Rolex prices go up, by up to 15%/fifteen_percent. | The steel Daytona, from $16,900/sixteen_thousand_nine_hundr to $19,100/nineteen_thousand_one_hund. | The Submariner Date, from $11,350/eleven_thousand_three_fifty to $12,400/twelve_thousand_four_hund. | But be careful. A higher price in the boutique does not mean you make money. Some watches go up, and some still lose their value. | We are real dealers in the market. And we put it all in one guide. You will get to know the watches that make you money, and the watches that lose their value, and you can lose money with. | Comment guide, and we will send you the link. Start the new year with the right watch."""
t=.15; out=[]
for w in T.split():
    if w=='|': t+=.3; continue
    s,_,v=w.partition('/'); v=(v+'.' if v and s[-1]=='.' else v) or s; d=.10+.047*len(v); out.append(dict(w=s,s=round(t,3),e=round(t+d,3))); t+=d+(.42 if s[-1] in '.?' or v[-1]=='.' else .16 if s[-1]==',' else .02)
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/../top10_trials/newyear/words.json','w')); print(round(t/1.1,1),'s')

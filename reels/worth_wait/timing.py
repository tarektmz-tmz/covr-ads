"""Estimated word times for the SILENT preview (replace top10_trials/worth_wait/words.json with the real ones when the voice exists)."""
import json,os
T="""Rolex told you to wait? Some watches are worth it. Some will cost you money. | The Datejust with the green dial. $13,000/thirteen_thousand_dollars in the boutique. Almost $19,000/nineteen_thousand in the market. Wait for it. | The GMT-Master in full rose gold. $58,000/fifty-eight_thousand in the boutique. $47,000/forty-seven_thousand in the market. Walk away. | And this one? Wait, or walk away? | We are real dealers in the market. We know what to buy, and we know what to skip. It's all in the guide. The link is in our bio. Tap it before you say yes to the boutique."""
t=.15; out=[]
for w in T.split():
    if w=='|': t+=.35; continue
    s,_,v=w.partition('/'); v=v or s; d=.10+.047*len(v); out.append(dict(w=s,s=round(t,3),e=round(t+d,3))); t+=d+(.42 if s[-1] in '.?' else .16 if s[-1]==',' else .02)
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/../top10_trials/worth_wait/words.json','w')); print(round(t/1.1,1),'s at 1.10')

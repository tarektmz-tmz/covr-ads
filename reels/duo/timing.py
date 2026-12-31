"""Estimated word times for the SILENT previews (replaced by the real ones when the voice exists)."""
import json,os
R=dict(makelose="""Here are Rolex watches that make you money, versus Rolex watches that make you lose money. Daytona Panda, makes you money. GMT Master, full rose gold, makes you lose money. GMT Master Bruce Wayne, makes you money. Submariner, full yellow gold, makes you lose money. | How do we know this? We are real dealers. We know what makes you money, and what loses it. | And we built, for the first time, a guide that teaches you how to avoid losing money with watches, and how to make money with them. | Comment guide, and we will send you the link.""",
resolution="""My 2027/twenty_twenty_seven resolution. Never buy a watch that loses money again. | Most people buy the first Rolex the boutique offers them. | The moment they walk out, it drops. | Because they were sold a watch that most people in the market know loses value. They did not know, and they fell for it. | So we built, for the first time, a guide for real buyers. To buy the right watch, and to understand luxury watches and the market. Instead of buying something that loses money, and having a bad experience. | Comment guide, and we will send you the link.""")
for k,T in R.items():
    t=.15; out=[]
    for w in T.split():
        if w=='|': t+=.3; continue
        s,_,v=w.partition('/'); v=v or s; d=.10+.047*len(v); out.append(dict(w=s,s=round(t,3),e=round(t+d,3))); t+=d+(.3 if s[-1] in '.?' else .1 if s[-1]==',' else .02)
    json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+f'/../top10_trials/{k}/words.json','w')); print(k,round(t/1.1,1),[(x['w'],round((x['s']-.12)/1.1,1)) for x in out][::4])

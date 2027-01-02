"""Scripts of the 4 retail price reels. Estimated word times for the SILENT preview; the real ones replace words.json when the voice exists.   python3 p27_make.py"""
import json,os,wave
H=os.path.dirname(os.path.abspath(__file__))+'/'
END="""If you want to see the full list and know all the watches and which prices changed, what went up and what stayed the same, join our guide now. | The link is in the bio. | You'll see all the new 2027/twenty_twentyseven prices, and you'll know what's a good buy and what to stay away from."""
Y='2027/twenty_twentyseven'; Z='2026,/twenty_twentysix'
N={'67,450':'sixtyseven_thousand_four_fifty','76,350':'seventysix_thousand_three_fifty','45,450':'fortyfive_thousand_four_fifty','49,650':'fortynine_thousand_six_fifty','48,000':'fortyeight_thousand','53,800':'fiftythree_thousand_eight_hundred','50,300':'fifty_thousand_three_hundred','55,600':'fiftyfive_thousand_six_hundred','47,650':'fortyseven_thousand_six_fifty','52,950':'fiftytwo_thousand_nine_fifty','40,350':'forty_thousand_three_fifty','44,750':'fortyfour_thousand_seven_fifty','52,050':'fiftytwo_thousand_fifty','33,550':'thirtythree_thousand_five_fifty','38,550':'thirtyeight_thousand_five_fifty'}
def body(hook,w1,a1,b1,w2,a2,b2): return f"{hook} | {w1} | In {Z} it was {a1}/{N[a1]} dirhams. Now, in {Y[:4]},/{Y[5:]} it's {b1}/{N[b1]}. | {w2} | In {Z} it was {a2}/{N[a2]} dirhams. Now, in {Y[:4]},/{Y[5:]} it's {b2}/{N[b2]}. | {END}"
S=dict(
price27_r1=body(f'We have the real {Y} Rolex prices. Here are two of them.','The Daytona, in steel.','67,450','76,350','The Submariner Date, in steel.','45,450','49,650'),
price27_r2=body(f"The new {Y} Rolex prices just came in, and we've got them.",'The Pepsi, on the Jubilee.','48,000','53,800','The Sprite, on the Jubilee.','50,300','55,600'),
price27_r3=body(f'Did you know Rolex just raised its prices? We have the real {Y} list.','The Datejust 41/fortyone with the fluted bezel, on the Jubilee.','47,650','52,950','The Submariner, no date.','40,350','44,750'),
price27_r4=body(f"We got the new {Y} Rolex store prices. Let's look at two.",'The green Submariner.','47,650','52,050','The Datejust 36,/thirtysix on the Jubilee.','33,550','38,550'))
if __name__=='__main__':
    for n,x in S.items():
        t=.15; o=[]
        for w in x.split():
            if w=='|': t+=.22; continue
            s,_,v=w.partition('/'); v=v or s; d=.09+.043*len(v); o.append(dict(w=s,s=round(t,3),e=round(t+d,3))); t+=d+(.3 if s[-1] in '.?' else .13 if s[-1]==',' else .02)
        os.makedirs(H+n,exist_ok=True)
        if not os.path.exists(H+n+'/voice_real'): json.dump(o,open(H+n+'/words.json','w'),indent=0); f=wave.open(H+n+'/voice.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(48000); f.writeframes(b'\0\0'*int((t+1)*48000)); f.close()
        print(n,round(t,1),'s |',' '.join(w.partition('/')[0] for w in x.replace('|','').split()),'| spoken characters',len(x))

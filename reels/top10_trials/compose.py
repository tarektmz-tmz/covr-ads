"""Cut his existing recordings into one voice per reel (0 credits): python3 compose.py -> <name>/voice.wav + words.json at final speed. Parts = (first words, last words) of the source."""
import json,os,re,subprocess,wave,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; R=H+'../'; SR=48000; c=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
S=dict(   # source voice, words file, parts
 retail5=('retail_reel/voice.wav','retail_reel/words.json',[('From a former','13000 lost'),('Three the full','and overpay')]),
 lost6=('lost_value_reel/voice_v3.wav','lost_value_reel/words_v3.json',[('From a former','collector is interested'),('Three Rolex Explorer','finding a buyer')]),
 going5=('going_up_reel/voice.wav','going_up_reel/words.json',[('From a former','111% up in value'),('Three the Sky-Dweller','8% up in value')]),
 money5=('make_money_reel/voice.wav','make_money_reel/words.json',[('These Rolex','sell anytime')]),
 first5=('publish/remake_top5_first_rolex_reel_9x16.mp4','top10_trials/first5/src.json',[('From a former','never go wrong')]),
 offer5=('publish/rolex_guide_store_offer_reel_9x16.mp4','top10_trials/offer5/src.json',[('Ever walked','paying market price')]),
 steel_era=('publish/remake_long_game_reel_9x16.mp4','top10_trials/steel_era/src.json',[('I think Rolex','available now in Dubai')]))
def load(f):
    o=[]
    for x in json.load(open(R+f)):
        x=dict(w=x[0],s=x[1],e=x[2]) if isinstance(x,list) else x
        if o and x['w'][0] in ',-' : o[-1]['w']+=x['w']; o[-1]['e']=x['e']
        else: o.append(x)
    return o
def find(W,p,after=0):
    p=[c(x) for x in p.split()]; n=[c(w['w']) for w in W]
    for i in range(after,len(n)-len(p)+1):
        if n[i:i+len(p)]==p: return i
    raise KeyError(p)
for name,(a,wf,parts) in S.items():
    W=load(wf); x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',R+a,'-ac','1','-ar','48000','-f','s16le','-']),'<i2').astype('f4')/32768; out=[]; words=[]; t=0; k=0
    q=lambda lo,hi:min(range(int(lo*SR),max(int(lo*SR)+1,int(hi*SR)),240),key=lambda i:float(np.abs(x[i:i+1440]).mean()))/SR+.015
    for f,l in parts:
        i=find(W,f,k); j=find(W,l,i)+len(l.split())-1; k=j; s=max(0,W[i]['s']-.07); nx=W[j+1]['s'] if j+1<len(W) else len(x)/SR; e=q(W[j]['e'],max(W[j]['e']+.02,min(nx-.03,W[j]['e']+.3))); y=x[int(s*SR):int(e*SR)].copy(); y[:240]*=np.linspace(0,1,240); y[-960:]*=np.linspace(1,0,960)
        words+=[dict(w=w['w'],s=round(w['s']-s+t,3),e=round(w['e']-s+t,3)) for w in W[i:j+1]]; out+=[y,np.zeros(int(.3*SR),'f4')]; t+=len(y)/SR+.3
    v=np.concatenate(out); os.makedirs(H+name,exist_ok=True); f=wave.open(H+name+'/voice.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((v*32767).astype('<i2').tobytes()); f.close(); json.dump(words,open(H+name+'/words.json','w'),indent=0); print(name,round(t,1),words[-1])

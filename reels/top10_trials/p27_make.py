"""Voices of the 4 retail price reels (2 Jan 2027, Daytona + Batman only). Cut from his existing recordings: price27_src/r1..r4 (hooks, price lines, endings) + price27_extra (Batman line, 4 teasers). 0 credits.   python3 p27_make.py"""
import json,os,wave,subprocess
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; SR=48000
def load(d):
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',H+d+'/voice.wav','-ac','1','-ar',str(SR),'-f','s16le','-']),'<i2').astype('f4')/32768
    W=json.load(open(H+d+'/words.json')); o=[]
    for w in W:                                   # "Day" "-Date?" is one word on screen
        if w['w'].startswith('-'): o[-1]=dict(w=o[-1]['w']+w['w'],s=o[-1]['s'],e=w['e'])
        else: o.append(dict(w))
    return a,o
A={k:load(d) for k,d in dict(r1='price27_src/r1',r2='price27_src/r2',r3='price27_src/r3',r4='price27_src/r4',x='price27_extra',n1='price27_n1',n2='price27_n2',a='g27_a',b='g27_b',c='g27_c',d='g28_a',f='g28_b').items()}
def idx(W,p):
    k=1                                            # 'phrase#2' = the second time he says it
    if p[-2:-1]=='#': k=int(p[-1]); p=p[:-2]
    p=p.split(); return [i for i in range(len(W)) if [w['w'] for w in W[i:i+len(p)]]==p][k-1]
def cutpt(a,W,i):
    """quietest moment between word i-1 and word i"""
    if i==0: return max(0,W[0]['s']-.12)
    if i>=len(W): return min(len(a)/SR,W[-1]['e']+.45)
    lo,hi=W[i-1]['e']-.06,W[i]['s']+.10; t=np.arange(lo,hi,.005); r=[np.sqrt((a[int((x-.02)*SR):int((x+.02)*SR)]**2).mean()) for x in t]; return float(t[int(np.argmin(r))])
def seg(k,a0,a1=None):
    a,W=A[k]; i=idx(W,a0); j=idx(W[i:],a1)+i if a1 else len(W); x,y=cutpt(a,W,i),cutpt(a,W,j); s=a[round(x*SR):round(y*SR)].copy(); f=int(.008*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    q=np.where(np.abs(s)>.012)[0]; l,r=max(0,q[0]-int(.03*SR)),min(len(s),q[-1]+int(.09*SR)); s=s[l:r]; s=s*(.1/np.sqrt((s[np.abs(s)>.02]**2).mean())); return s,[dict(w=w['w'],s=w['s']-x-l/SR,e=w['e']-x-l/SR) for w in W[i:j]]
D=('r1','The Daytona,','The Submariner'); B1=('x','The Batman,','Want the'); B2=('r2','In 2026, it was 48,000','The Sprite,')
R=dict(price27_r1=[('r1','We have','The Daytona,'),D,B1,B2,('x','Want the','And the'),('r1','If you')],
price27_r2=[('r2','The new','The Pepsi,'),B1,B2,D,('x','And the','What about'),('r2','If you')],
price27_r3=[('r3','Did you','The Datejust'),D,B1,B2,('x','What about',"The Day-Date? The Submariner? The Datejust?"),('r3','If you')],
price27_r4=[('r4','We got','The green'),B1,B2,D,('x',"The Day-Date? The Submariner? The Datejust?"),('r4','If you')])
J=('join our','You\'ll see')
R.update(story27_daytona=[('r1','We have','Here are'),D,('r1',)+J],story27_batman=[('r3','Did you','We have'),B1,B2,('r3',)+J],story27_locked=[('x','Want the','And the'),('r4',)+J],story27_list=[('r2','The new','The Pepsi,'),('r2','join our')])   # guide stories
K=('n2','How do','In our'); N=('n1','If you')                          # "How do we know this? We're real dealers."
R.update(price27_r5=[('n1','Rolex Datejust','Rolex sport'),K,N],price27_r6=[('n1','Rolex sport','If you'),K,N],price27_r7=[('n2','Rolex raised')])
# guide push, 2 Jan (Tarek's own script): 'join our guide' twice in every reel and story. a = reel 1, b = openings, c = second guide part
WD=('a','If you want','We work'); GA=('a','We work'); DT=('r1','In 2026, it was 67,450','The Submariner'); BT=('r2','In 2026, it was 48,000','The Sprite,'); SW=('a','Some watches','The Rolex Daytona,'); EX=('a','The Rolex Daytona,','If you want'); AD=('c','We work','Join our guide'); IN=('c','Inside,'); SEE=('c','Join our guide','Inside,'); LB=('c','Join the guide'); HK=('a','Rolex just','Some watches')
R.update(g27_r1=[('a','Rolex just')],g27_r2=[('b','The Daytona','If you want'),DT,AD,WD,IN],g27_r3=[('b','If you want','We just'),BT,AD,WD,IN],g27_r4=[('b','We just','Now is'),SW,EX,WD,GA],g27_r5=[('b','Now is','Would you'),EX,AD,WD,IN],g27_r6=[('b','Would you','Which Rolex'),DT,AD,WD,IN],g27_r7=[('b','Which Rolex',"Don't buy"),SW,('x','The Batman,','Want the'),BT,WD,GA],
g27_s1=[HK,WD,LB],g27_s2=[('b','We just','Now is'),SEE,LB],g27_s3=[('r1','In 2026, it was 67,450','Now, in'),('gap',2.2),('r1','Now, in','The Submariner'),SEE,LB],g27_s4=[('b','If you want','We just'),BT,SEE,LB],g27_s5=[('b','Would you','Which Rolex'),SEE,LB],g27_s6=[SEE,('c','Inside,','People are'),LB],g27_s7=[('b',"Don't buy"),HK,SEE,LB])
# Tarek's own 7 scripts, 2 Jan (word by word). d = reels 1 to 3
TE=('d','We also teach which','It is all'); LI=('d',"We've also prepared",'So before')
R.update(g28_r1=[('d','Rolex just','The Rolex Daytona')],g28_r2=[('d','The Rolex Daytona',"We've also prepared"),TE,LI,('d','So before','Thinking about')],g28_r3=[('d','Thinking about','We also teach you'),('d','We also teach you','Everything is'),LI,('d','Everything is available')])
TY=('d','We also teach you','Everything is'); FI=('d','Everything is available')
R.update(g28_r4=[('f','We were','Thinking about'),TY,LI,FI],g28_r5=[('f','Thinking about','Would you'),('d',"It's all inside",'We also teach you'),TY,LI,FI],g28_r6=[('f','Would you','Which Rolex'),('d','We were the first to#3','We also teach you'),TY,LI,FI],g28_r7=[('f','Which Rolex'),('d','You can find the link in our','We also teach you'),TY,LI,FI])
if __name__=='__main__':
    import sys
    for n,L in R.items():
        if len(sys.argv)>1 and not n.startswith(sys.argv[1]): continue
        V=[np.zeros(int(.05*SR),'f4')]; t=.05; O=[]
        for k,z in enumerate(L):
            if z[0]=='gap': V.append(np.zeros(int(z[1]*SR),'f4')); t+=int(z[1]*SR)/SR; continue
            s,w=seg(*z); O+=[dict(w=x['w'],s=round(max(0,t+x['s']),3),e=round(t+x['e'],3)) for x in w]; g=.20 if z==B1 else .27; V+=[s,np.zeros(int(g*SR),'f4')]; t+=len(s)/SR+int(g*SR)/SR
        for i,w in enumerate(O): w['w']=w['w'].replace('Submariner?','Submariner,').replace('Datejust?','Datejust.').replace('Day-Date?','Day-Date,') if n.endswith('r4') else w['w']
        v=np.concatenate(V); os.makedirs(H+n,exist_ok=True); f=wave.open(H+n+'/voice.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(v,-.98,.98)*32767).astype('<i2').tobytes()); f.close(); json.dump(O,open(H+n+'/words.json','w'),indent=0); print(n,round(t,1),' '.join(w['w'] for w in O))

"""v2 (Tarek 29 Dec): hook, Daytona, GMT, Submariner (3 watches, same 3 on the cover), guide, NEW LINE, comment GUIDE. LINE wav missing -> silent gap of 3.4 s (draft). -> voice2.wav, timing2.json"""
import json,os,wave,numpy as np
import voice as V
H=V.H; SR=V.SR; L=V.L; rd=V.rd; q=V.quiet; ft=lambda p,i=V.a:next(j for j in range(i,len(L)) if L[j][0].strip('.,').lower()==p)
v=rd(H+'../publish/remake_dont_just_make_money_reel_9x16.mp4'); p=rd(H+'../lost_value_reel/voice_v3.wav')
v1=q(v,23.55,23.72); w=ft('if',V.a+3); c=ft('comment',w); s0=V.p0; s1=q(p,L[w-1][2]-.02,L[w][1]+.03); s2=q(p,L[c-1][2]-.05,L[c][1]+.03); s3=V.p1
fx=V.fx; ln=H+'voice_new_line.wav'
n=fx(rd(ln)) if os.path.exists(ln) else np.zeros(int(3.4*SR),np.float32)
g=lambda s:np.zeros(int(s*SR),np.float32)
o=np.concatenate([fx(v[:int(v1*SR)]),g(.1),fx(p[int(s0*SR):int(s1*SR)]),g(.08),n,g(.06),fx(p[int(s2*SR):int(s3*SR)])])
x=wave.open(H+'voice2.wav','wb'); x.setparams((1,2,SR,0,'NONE','')); x.writeframes((o*32767).astype('<i2').tobytes()); x.close()
P=v1+.1; N=P+s1-s0+.08; K=N+len(n)/SR+.06; T=dict(v1=v1,pitch=P,src=s0,src1=s1,line=N,line_end=N+len(n)/SR,com=K,src2=s2,end=len(o)/SR); json.dump(T,open(H+'timing2.json','w')); print(T)

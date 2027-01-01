"""31 Dec: exact repeats of his winners for the trials: 'Comment GUIDE' cut out, link-in-bio ending added with his existing voice (0 credits). python3 repeats.py <name> -> ../publish/bio_<name>_reel_9x16.mp4"""
import os,sys,subprocess,re,wave,importlib.util,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; TMP=os.environ.get('TMPD','/tmp')+'/'; P=H+'../publish/'
# file, [kept parts (from,to) - cut points are moved to the quietest spot within .25 s], voice of which reel, first words, last word
R=dict(
 four_checks=('rolex_4_checks',[(0,27.45,.12)],'guide',None,None),
 never_buy_retail_v4=('never_buy_retail_v4',[(0,39.35),(42.75,76.78,.04)],'never_buy_retail','And we have a','bio.'),
 lost_value_v3=('lost_value_v3',[(0,41.22,.05),(44.55,83.38,.05)],'lost_value','We have a full',None),
 rolex_guide_store_offer=('rolex_guide_store_offer',[(0,20.22,.06)],'ranking_availability','The link is',None),
 top5_first_rolex=('remake_top5_first_rolex',[(0,39.2)],'guide',None,None),
 going_up_v1=('going_up_v1',[(0,46.05),(-49.5,88.12,.05)],'always_going_up','The link for',None),
 make_money=('make_money',[(0,48.12,.12)],'always_going_up','The link for',None),
# 1 Jan (Tarek: every reel must end with the guide + link in bio): normal reels, kept part = everything before the old ending; run on the ORIGINAL file only (SRCDIR)
 remake_sky_dweller_bezel=('remake_sky_dweller_bezel',[(0,38.98,.15)],'guide_sky',None,None),
 nautilus5=('nautilus5',[(0,41.1,.1)],'patek_guide',None,None),
 datejust_box_papers=('datejust_box_papers',[(0,34.2,.1)],'guide_box',None,None),
 remake_ranking_12_tier_list=('remake_ranking_12_tier_list',[(0,73.35,.1)],'guide_rank',None,None),
 remake_pepsi_bezel=('remake_pepsi_bezel',[(0,36.6,.1)],'guide_pepsi',None,None),
 long_game=('remake_long_game',[(0,64.95)],'guide',None,None))
def pcm(p,af=None): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,*(['-af',af] if af else []),'-ac','1','-ar','48000','-f','s16le','-']),'<i2').astype('f4')/32768
def quiet(x,t,r=.25):
    n=int(.04*48000); b=max(0,int((t-r)*48000)); c=[(float(np.abs(x[i:i+n]).mean()),i) for i in range(b,min(len(x)-n,int((t+r)*48000)),480)]; return round((min(c)[1]+n/2)/48000*30)/30
def lufs(p): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
if __name__=='__main__':
    name=sys.argv[1]; f,parts,src,first,last=R[name]; base=os.environ.get('SRCDIR',P)+f+'_reel_9x16.mp4'; HK=TMP+f'hk_{f}.mp4'; base=HK if os.path.exists(HK) else base; GC=src if 'guide' in src else None; GD=bool(GC); src='best_datejust' if GD else src; os.environ['REEL']=src; sys.argv=['x']
    sp=importlib.util.spec_from_file_location('tp',H+'build.py'); T=importlib.util.module_from_spec(sp); sys.modules['tp']=T; sp.loader.exec_module(T); import biolink
    if GD: tv=TMP+('guide_clip.mov' if GC=='guide' else GC+'.mov'); v=pcm(tv); n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',tv])); D=n/30
    else:
        t0=T.at(first)-.06; t1=min(T.TOTAL,next(w['e'] for w in T.words if w['w']==last and w['s']>t0)+.12) if last else T.TOTAL; D=t1-t0
        T.LINK=T.GUI=T.REAL=t0; T.TOTAL=t0+D; T.init(); tv=TMP+f'rp_{name}_t.mp4'; n=round(D*30)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',tv],stdin=subprocess.PIPE)
        for i in range(n): ff.stdin.write(T.frame(t0+i/30).tobytes())
        ff.stdin.close(); ff.wait()
    v=v if GD else pcm(T.D+'voice.wav',f'atempo={T.SP}')[int(t0*48000):int(t1*48000)]; tail=np.zeros(round(n/30*48000),'f4'); v=v[:len(tail)]; tail[:len(v)]=v; taps=TMP+f'rp_{name}_k.wav'; biolink.taps(taps,D,0,D) if not GD else subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',str(D),taps],check=True)
    x=pcm(base); g=lambda a:np.clip(a,-1,1); wr=lambda p,a:(lambda w:(w.setnchannels(1),w.setsampwidth(2),w.setframerate(48000),w.writeframes((g(a)*32767).astype('<i2').tobytes()),w.close()))(wave.open(p,'wb'))
    wr(TMP+f'rp_{name}_v.wav',tail); gb=10**((-19-lufs(base))/20); gt=10**((-19-lufs(TMP+f'rp_{name}_v.wav'))/20); k=pcm(taps); k=np.pad(k,(0,max(0,len(tail)-len(k))))[:len(tail)]
    pp=[(0 if a==0 else -a if a<0 else quiet(x,a),quiet(x,b,*r)) for a,b,*r in parts]; print(name,pp,'tail',round(D,2),'gain',round(gb,2),round(gt,2)); au=[]
    for a,b in pp: y=x[round(a*48000):round(b*48000)].copy()*gb; m=240; y[:m]*=np.linspace(0,1,m) if a else 1; y[-m:]*=np.linspace(1,0,m); au.append(y)
    wr(TMP+f'rp_{name}_a.wav',np.tanh(np.concatenate(au+[tail*gt+k])*.98))
    fc=''.join(f'[0:v]trim=start_frame={round(a*30)}:end_frame={round(b*30)},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[p{i}];' for i,(a,b) in enumerate(pp))+'[1:v]setsar=1,format=yuv420p[z];'+''.join(f'[p{i}]' for i in range(len(pp)))+f'[z]concat=n={len(pp)+1}:v=1:a=0[o]'
    out=os.environ.get('OUTDIR',P)+f'bio_{name}_reel_9x16.mp4'; subprocess.run(['ffmpeg','-v','error','-y','-i',base,'-i',tv,'-i',TMP+f'rp_{name}_a.wav','-filter_complex',fc,'-map','[o]','-map','2:a','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True); print('ok',out)

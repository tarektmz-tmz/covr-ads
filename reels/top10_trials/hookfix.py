"""Tarek 31 Dec: 3 real watches in the hook instead of '?' cards. python3 hookfix.py <build folder> <published name> <end s> -> TMPD/hk_<name>.mp4 (hook rendered again, the rest untouched, same voice). repeats.py picks it up."""
import sys,os,subprocess
H=os.path.dirname(os.path.abspath(__file__))+'/'; T=os.environ['TMPD']+'/'; d,n,end=sys.argv[1],sys.argv[2],float(sys.argv[3]); os.chdir(H+'../'+d); sys.path.insert(0,os.getcwd()); sys.argv=['x']
import build as b
b.init(); N=round(end*30); p=T+f'hkp_{n}.mp4'; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
for i in range(N): ff.stdin.write(b.frame(i/30).convert('RGB').tobytes())
ff.stdin.close(); ff.wait(); src=H+f'../publish/{n}_reel_9x16.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-i',src,'-filter_complex',f'[0:v]setsar=1,fps=30,format=yuv420p[a];[1:v]trim=start_frame={N},setpts=PTS-STARTPTS,setsar=1,fps=30,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[o]','-map','[o]','-map','1:a','-c:v','libx264','-crf','16','-preset','fast','-c:a','copy',T+f'hk_{n}.mp4'],check=True); print('hook ok',n,N)

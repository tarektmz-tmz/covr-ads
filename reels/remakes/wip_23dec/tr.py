import sys,json,subprocess,numpy as np
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8',cpu_threads=4)
for f in sys.argv[1:]:
    s,i=m.transcribe(ld(f),word_timestamps=True); w=[[x.word.strip(),round(x.start,2),round(x.end,2)] for g in s for x in g.words]
    json.dump(w,open(f+'.json','w')); print('##',f,round(i.duration,1),' '.join(x[0] for x in w),flush=True)

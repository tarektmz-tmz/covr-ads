"""Large cut-out of him (hair clean): MODNet matte x MediaPipe guard, background colour removed from the edges.
python3 cut.py avatar.mp4 OUTDIR [frame for a test]     needs MOD=modnet.onnx MPM=selfie_multiclass_256x256.tflite"""
import sys,os,subprocess
import numpy as np
from PIL import Image,ImageFilter
from multiprocessing import Pool
src,out=sys.argv[1:3]; W,H=1080,1920; FPS=30
def run(a):
    k,i0,i1=a; import onnxruntime as ort,mediapipe as mp
    from mediapipe.tasks.python import vision,BaseOptions
    from pymatting import estimate_foreground_ml
    so=ort.SessionOptions(); so.intra_op_num_threads=1; net=ort.InferenceSession(os.environ['MOD'],so)
    seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=os.environ['MPM']),output_confidence_masks=True))
    s0=max(0,i0-4); p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(s0/FPS),'-i',src,'-vf',f'fps={FPS},scale={W}:{H}','-frames:v',str(i1-s0),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); prev=None; i=s0
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        fr=np.frombuffer(b,np.uint8).reshape(H,W,3); im=Image.fromarray(fr); sm=np.asarray(im.resize((576,1024),Image.LANCZOS))
        m=net.run(None,{'input':((sm.astype('f4')/255-.5)/.5).transpose(2,0,1)[None]})[0][0,0]
        g=1-seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(sm))).confidence_masks[0].numpy_view().astype('f4').squeeze()
        gi=Image.fromarray((np.clip(g*2.2,0,1)*255).astype('u1')).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(5)); inner=np.asarray(Image.fromarray(((g>.85)*255).astype('u1')).filter(ImageFilter.MinFilter(21)).filter(ImageFilter.GaussianBlur(5)))/255.
        m=np.maximum(m*(np.asarray(gi)/255.),inner); m=np.clip((m-.06)/.88,0,1)
        if prev is not None: d=np.abs(m-prev); w=np.clip(d*4,.6,1); m=w*m+(1-w)*prev
        prev=m
        if i>=i0:
            F=estimate_foreground_ml(sm.astype('f8')/255,m.astype('f8')); D=(F-sm/255.)*255
            up=lambda z:np.asarray(Image.fromarray(z.astype('f4')).resize((W,H),Image.BILINEAR))
            c=np.clip(fr+np.dstack([up(D[...,j]) for j in range(3)]),0,255).astype('u1'); Image.fromarray(c).save(f'{out}/{i:05d}.jpg',quality=94,subsampling=0); Image.fromarray(np.clip(up(m)*255,0,255).astype('u1')).save(f'{out}/{i:05d}.png',compress_level=1)
        i+=1
        if i>=i1: break
    p.kill(); return i
if __name__=='__main__':
    os.makedirs(out,exist_ok=True)
    if len(sys.argv)>3: f=int(sys.argv[3]); run((0,f,f+1)); sys.exit()
    n=int(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))*FPS); st=-(-n//8)
    with Pool(4) as p: p.map(run,[(k,k*st,min(n,(k+1)*st)) for k in range(8)],1)
    print('frames',n)

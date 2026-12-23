import re,json,subprocess,os,concurrent.futures as c
import pillow_avif
from PIL import Image
t=open('/root/.claude/projects/-home-user-covr-ads/7aa344a6-5d0d-530f-bdec-06bca0fdfd88.jsonl').read()
os.makedirs('w',exist_ok=True)
want={'pepsi':'m126710blro-0001','bruce':'m126710grnr-0003_1','sprite':'m126720vtnr-0002','batgirl':'m126710blnr-0002','batman':'m126710blnr-0003','gmt2t':'m126713grnr-0001','root':'m126711chnr-0002','panda':'m126500ln-0001','dayblk':'m126500ln-0002','day2t':'m126503-0004','choc':'m126515ln-0010','skygreen':'m336934-0002','skyblue':'m336934-0005','bluesy':'m126613lb-0002','sub':'m126610ln-0001','air':'m126900-0001','ld':'m127334-0001','ddrose':'m228235-0055','oppink':'m126000-0008','dj36':'m126234-0017','n1908':'52508_intense-white_0008','n1908b':'52508_intense-black_0007','djg':'m126234-0051'}
def g(k):
    m=re.search(r'https://cdn\.shopify\.com/[^"\\ ]*?/'+want[k]+r'[^"\\ ]*',t)
    if not m: return k+' MISSING'
    subprocess.run(['curl','-s','-o','w/'+k+'.avif',m[0]]); im=Image.open('w/'+k+'.avif').convert('RGBA'); im=im.crop(im.getbbox()); im.save('w/'+k+'.png'); return f'{k} {im.size} {im.getpixel((0,0))[3]}'
with c.ThreadPoolExecutor(8) as p: print('\n'.join(p.map(g,want)))

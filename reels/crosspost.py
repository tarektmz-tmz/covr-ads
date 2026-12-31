"""Windsor calls for TikTok, YouTube Shorts and Threads, for a reel that is live on Instagram.
python3 crosspost.py NAME   (NAME = publish/<NAME>_reel_9x16.mp4)
Prints connector, action and params for execute_action. Posts nothing itself."""
import json,sys,subprocess,pathlib
R=pathlib.Path(__file__).parent
def threads(cap,n=480):
    ls=cap.split('\n'); first=next(l for l in ls if l.strip())
    keep=lambda l: l==first or any(k in l for k in ('AED','🇦🇪','📍','📲','📘','ink in bio','link in our bio'))
    pick={i for i,l in enumerate(ls) if l.strip() and not l.startswith('#') and keep(l)}
    size=lambda s: len('\n\n'.join(ls[i] for i in sorted(s)).encode('utf-16-le'))//2
    while size(pick)>n: pick.remove(max(p for p in pick if ls[p]!=first))
    for i,l in enumerate(ls):
        if l.strip() and not l.startswith('#') and i not in pick and size(pick|{i})<=n: pick.add(i)
    return '\n\n'.join(ls[i] for i in sorted(pick))
def title(cap):
    t=next(l for l in cap.split('\n') if l.strip()).strip()
    if len(t)<=88: return t
    import re; m=re.match(r'.{15,86}?[\U0001F300-\U0001FAFF✈⌚✅⚙]️?',t)
    if m: return m[0]
    c=t[:88]; k=max(c.rfind('. '),c.rfind('? '),c.rfind('! '))
    return c[:k+1] if k>15 else c[:c.rfind(' ')]
def make(name):
    sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
    v=f'https://raw.githubusercontent.com/tarektmz-tmz/covr-ads/{sha}/reels/publish/{name}_reel_9x16.mp4'
    cap=(R/f'publish/{name}_caption.txt').read_text().strip()
    return [('tiktok_organic','create_video_post',dict(video_url=v,caption=cap,is_brand_organic=True,is_ai_generated=True)),
            ('youtube','upload_video',dict(video_url=v,title=title(cap),description=cap,made_for_kids=False,privacy_status='public',default_language='en',default_audio_language='en')),
            ('threads','create_video_post',dict(video_url=v,text=threads(cap)))]
if __name__=='__main__':
    for c,a,p in make(sys.argv[1]): print(c,a,json.dumps(p,ensure_ascii=False))

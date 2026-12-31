"""Make the 2 Metricool posts (TikTok+YouTube, Threads) for a reel that is live on Instagram.
python3 crosspost.py NAME [YYYY-MM-DDTHH:MM:SS Dubai]   (default: now + 10 min; NAME = publish/<NAME>_reel_9x16.mp4)
Prints date + two info JSONs for createScheduledPost, blogId 8141175. Posts nothing itself."""
import json,sys,subprocess,datetime as D,pathlib
R=pathlib.Path(__file__).parent; TZ=D.timezone(D.timedelta(hours=4))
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
def make(name,when):
    sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
    u=f'https://raw.githubusercontent.com/tarektmz-tmz/covr-ads/{sha}/reels/publish/{name}'
    cap=(R/f'publish/{name}_caption.txt').read_text().strip()
    base=dict(autoPublish=True,draft=False,media=[u+'_reel_9x16.mp4'],publicationDate=dict(dateTime=when,timezone='Asia/Dubai'))
    a=dict(base,text=cap,videoThumbnailUrl=u+'_cover_9x16.jpg',providers=[{'network':'tiktok'},{'network':'youtube'}],
        tiktokData=dict(title=title(cap),commercialContentOwnBrand=True,autoAddMusic=False,privacyOption='PUBLIC_TO_EVERYONE'),
        youtubeData=dict(title=title(cap),type='short',privacy='public',madeForKids=False))
    return a,dict(base,text=threads(cap),providers=[{'network':'threads'}],threadsData={})
if __name__=='__main__':
    w=sys.argv[2] if len(sys.argv)>2 else (D.datetime.now(TZ)+D.timedelta(minutes=10)).strftime('%Y-%m-%dT%H:%M:00')
    print('date:',w+'+04:00')
    for x in make(sys.argv[1],w): print(json.dumps(x,ensure_ascii=False))

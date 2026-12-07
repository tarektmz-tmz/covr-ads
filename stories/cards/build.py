"""AVAILABLE story (1080x1920), same design as the product cards (reels/cards). One watch per story.
Output: day<D>_<N>.jpg for stories.json. Safe zone x 90-990, y 230-1700."""
import json, os, subprocess, sys, urllib.request
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); T = D + '/../../reels/howtobuy_template'
items = json.load(open(D + '/stories.json'))
only = sys.argv[1:] or None
def money(x): return f'{x:,}'
os.makedirs(D + '/img', exist_ok=True)
names = []
for c in items:
    sid = f"day{c['day']}_{c['n']}"
    if only and sid not in only: continue
    src = f"{D}/img/{c['product_id']}.png"
    if not os.path.exists(src):
        raw = src[:-4] + '.avif'; urllib.request.urlretrieve(c['img'], raw)
        im = Image.open(raw).convert('RGBA'); im = im.crop(im.getbbox()); im.save(src); os.remove(raw)
    usd = round(c['aed'] / 3.6725)
    rolex = c['brand'] == 'Rolex'
    info = [('CONDITION', 'Brand new, unworn'), ('INCLUDED', 'Original box &amp; certificates')]
    info.append(('WARRANTY', '5-year international warranty') if rolex else ('BRAND', c['brand']))
    cols = ''.join(f'<div class="b"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in info)
    fs = min(70, int(900 / (0.6 * len(c['name']))))
    h = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}}
@font-face{{font-family:I;font-weight:800;src:url(file:///usr/share/fonts/opentype/inter/Inter-ExtraBold.otf)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:I,'Noto Color Emoji',sans-serif;text-align:center;color:#111;position:relative}}
.fl{{font-family:'Noto Color Emoji';margin-right:14px}}
.p{{flex:1;background:#fff;border-radius:24px;padding:22px 20px;box-shadow:0 6px 20px rgba(0,0,0,.06)}}
.b{{flex:1;background:#fff;border-radius:22px;padding:24px 12px;box-shadow:0 6px 20px rgba(0,0,0,.05)}}
.k{{font-size:19px;letter-spacing:3px;color:#A8894A;font-weight:600}} .v{{font-size:25px;font-weight:800;color:#111;margin-top:8px;line-height:1.25}}
</style></head><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,#ffffff 0%,#F3EFE8 55%,#E9E2D6 100%)"></div>
<img src="file://{T}/assets/awc_black.png" style="position:absolute;top:250px;left:50%;transform:translateX(-50%);height:66px">
<div style="position:absolute;top:360px;left:0;right:0"><span style="display:inline-block;background:#2E7D55;color:#fff;font-weight:800;font-size:32px;letter-spacing:8px;padding:13px 32px 13px 40px;border-radius:40px">AVAILABLE</span></div>
<div style="position:absolute;top:448px;left:90px;right:90px">
 <div style="font-size:{fs}px;font-weight:800;line-height:1.05;white-space:nowrap">{c['name']}</div>
 <div style="font-size:29px;color:#6b6257;margin-top:14px">{c['ref']}</div>
</div>
<div style="position:absolute;top:625px;left:90px;right:90px;height:640px;display:flex;align-items:center;justify-content:center">
 <img src="file://{src}" style="max-height:640px;max-width:860px;object-fit:contain;filter:drop-shadow(0 30px 30px rgba(0,0,0,.22))">
</div>
<div style="position:absolute;top:1290px;left:90px;right:90px">
 <div style="display:flex;gap:20px">
  <div class="p"><div style="font-size:21px;color:#8a8073;letter-spacing:3px">PRICE IN AED</div><div style="font-size:52px;font-weight:800;margin-top:6px"><span class="fl">🇦🇪</span>{money(c['aed'])}</div></div>
  <div class="p"><div style="font-size:21px;color:#8a8073;letter-spacing:3px">PRICE IN USD</div><div style="font-size:52px;font-weight:800;margin-top:6px"><span class="fl">🇺🇸</span>${money(usd)}</div></div>
 </div>
 <div style="display:flex;gap:16px;margin-top:20px">{cols}</div>
</div>
<div style="position:absolute;top:1618px;left:90px;right:90px;font-size:27px;font-weight:800;color:#111">DM to order · WhatsApp in bio</div>
<div style="position:absolute;top:1664px;left:90px;right:90px;font-size:19px;color:#8a8073">Independent dealer · Not affiliated with {c['brand']}</div>
</body></html>"""
    open(f"{D}/slide_{sid}.html", 'w').write(h); names.append(sid)
js = D + '/shot.js'
open(js, 'w').write("""const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(const n of process.argv[3].split(',')){await p.goto('file://'+process.argv[2]+'/slide_'+n+'.html');await p.waitForTimeout(700);await p.screenshot({path:process.argv[2]+'/'+n+'.jpg',type:'jpeg',quality:92});}
await b.close()})();""")
subprocess.run(['node', js, D, ','.join(names)], check=True)
for n in names: os.remove(f"{D}/slide_{n}.html")
os.remove(js)
print('ok', len(names))

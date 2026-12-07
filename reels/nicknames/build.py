"""Rolex nicknames carousel (1080x1350): cover grid + one slide per watch + closing slide. Our store watches and prices."""
import json, os, subprocess, urllib.request
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); T = D + '/../howtobuy_template'
W = json.load(open(D + '/watches.json'))
os.makedirs(D + '/img', exist_ok=True)
for w in W:
    src = f"{D}/img/{w['id']}.png"
    if not os.path.exists(src):
        raw = src[:-4] + '.avif'; urllib.request.urlretrieve(w['img'], raw)
        im = Image.open(raw).convert('RGBA'); im = im.crop(im.getbbox()); im.save(src); os.remove(raw)
    w['src'] = src; w['usd'] = round(w['aed'] / 3.6725)
def money(x): return f'{x:,}'
HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}}
@font-face{{font-family:I;font-weight:800;src:url(file:///usr/share/fonts/opentype/inter/Inter-ExtraBold.otf)}}
@font-face{{font-family:S;src:url(file:///usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:I,'Noto Color Emoji',sans-serif;text-align:center;color:#111;position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#ffffff 0%,#F3EFE8 55%,#E9E2D6 100%)}}
.logo{{position:absolute;top:46px;left:50%;transform:translateX(-50%);height:58px}}
.gold{{color:#A8894A}} .fl{{font-family:'Noto Color Emoji';margin-right:12px}}
.p{{flex:1;background:#fff;border-radius:22px;padding:18px 24px;box-shadow:0 6px 20px rgba(0,0,0,.06)}}
.foot{{position:absolute;bottom:38px;left:0;right:0;font-size:21px;color:#8a8073}}
</style></head><body><div class="bg"></div><img class="logo" src="file://{T}/assets/awc_black.png">"""
FOOT = '<div class="foot">Independent dealer · Not affiliated with Rolex · <b style="color:#111">DM to order · WhatsApp in bio</b></div></body></html>'
ids = []
# cover: 3x3 grid
cells = ''.join(f"""<div style="display:flex;flex-direction:column;align-items:center">
 <div style="height:212px;display:flex;align-items:flex-end"><img src="file://{w['src']}" style="height:205px;max-width:300px;object-fit:contain;filter:drop-shadow(0 14px 14px rgba(0,0,0,.2))"></div>
 <div style="font-weight:800;font-size:27px;margin-top:10px;letter-spacing:.5px;letter-spacing:.5px">“{w['nick'].upper()}”</div>
 <div style="font-size:19px;color:#6b6257;margin-top:4px;letter-spacing:1px">{w['ref']}</div></div>""" for w in W)
open(D + '/slide_00_cover.html', 'w').write(HEAD + f"""
<div style="position:absolute;top:132px;left:0;right:0">
 <div style="font-size:24px;letter-spacing:10px;font-weight:600" class="gold">ROLEX</div>
 <div style="font-weight:800;font-size:64px;line-height:1.05;margin-top:6px;letter-spacing:1px">ICONIC NICKNAMES</div>
 <div style="display:flex;align-items:center;justify-content:center;gap:18px;margin-top:12px;font-size:20px;letter-spacing:6px;color:#6b6257"><span style="width:120px;height:2px;background:#A8894A"></span>ALL AVAILABLE NOW<span style="width:120px;height:2px;background:#A8894A"></span></div>
</div>
<div style="position:absolute;top:312px;left:50px;right:50px;display:grid;grid-template-columns:1fr 1fr 1fr;row-gap:30px">{cells}</div>
<div style="position:absolute;bottom:88px;left:0;right:0;font-size:24px;font-weight:800;letter-spacing:4px">SWIPE TO SEE EACH ONE →</div>
""" + FOOT); ids.append('00_cover')
# one slide per watch
for i, w in enumerate(W, 1):
    open(D + f"/slide_{w['id']}.html", 'w').write(HEAD + f"""
<div style="position:absolute;top:44px;right:56px;font-size:22px;color:#8a8073;font-weight:600">{i}/{len(W)}</div>
<div style="position:absolute;top:138px;left:0;right:0"><span style="display:inline-block;background:#2E7D55;color:#fff;font-weight:800;font-size:26px;letter-spacing:7px;padding:10px 26px 10px 33px;border-radius:40px">AVAILABLE</span></div>
<div style="position:absolute;top:212px;left:40px;right:40px">
 <div style="font-weight:800;font-size:92px;line-height:1;letter-spacing:1px">“{w['nick'].upper()}”</div>
 <div style="font-size:30px;font-weight:600;margin-top:16px">{w['model']}</div>
 <div style="font-size:25px;color:#6b6257;margin-top:8px">Ref. {w['ref']} · {w['detail']}</div>
</div>
<img src="file://{w['src']}" style="position:absolute;top:470px;left:50%;transform:translateX(-50%);height:560px;max-width:880px;object-fit:contain;filter:drop-shadow(0 30px 30px rgba(0,0,0,.22))">
<div style="position:absolute;top:1066px;left:80px;right:80px;display:flex;gap:22px">
 <div class="p"><div style="font-size:19px;color:#8a8073;letter-spacing:3px">PRICE IN AED</div><div style="font-size:48px;font-weight:800;margin-top:4px"><span class="fl">🇦🇪</span>{money(w['aed'])}</div></div>
 <div class="p"><div style="font-size:19px;color:#8a8073;letter-spacing:3px">PRICE IN USD</div><div style="font-size:48px;font-weight:800;margin-top:4px"><span class="fl">🇺🇸</span>${money(w['usd'])}</div></div>
</div>
""" + FOOT); ids.append(w['id'])
# closing slide
open(D + '/slide_99_end.html', 'w').write(HEAD + f"""
<div style="position:absolute;top:330px;left:60px;right:60px">
 <div style="font-weight:800;font-size:82px;line-height:1.1">WHICH ONE<br>IS YOURS?</div>
 <div style="font-size:30px;color:#6b6257;margin-top:30px;line-height:1.5">All {len(W)} are brand new, unworn,<br>with original box &amp; certificates.</div>
 <div style="margin-top:60px"><span style="display:inline-block;background:#2E7D55;color:#fff;font-weight:800;font-size:34px;letter-spacing:5px;padding:20px 46px;border-radius:50px">DM TO ORDER</span></div>
 <div style="font-size:28px;margin-top:28px;font-weight:600">or WhatsApp · link in bio</div>
 <div style="font-size:24px;color:#8a8073;margin-top:70px">Tell me your favourite nickname in the comments 👇</div>
</div>
""" + FOOT); ids.append('99_end')
subprocess.run(['node', T + '/shot.js', D, ','.join(ids)], check=True)
for n in ids: os.remove(f'{D}/slide_{n}.html')
print('ok', ids)

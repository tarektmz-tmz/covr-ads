"""AVAILABLE product card (1080x1350) + caption, same design as the Datejust 41 post of 6 Dec."""
import json, os, sys, subprocess, urllib.request
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); T = D + '/../howtobuy_template'
cards = json.load(open(D + '/cards.json'))
if sys.argv[1:]: cards = [c for c in cards if c['id'] in sys.argv[1:]]  # python3 build.py <ID> ... = only these
def money(x): return f'{x:,}'
for c in cards:
    os.makedirs(D + '/img', exist_ok=True); src = f"{D}/img/{c['id']}.png"
    if not os.path.exists(src):
        raw = f"{D}/img/{c['id']}.avif"; urllib.request.urlretrieve(c['img'], raw)
        im = Image.open(raw).convert('RGBA'); im = im.crop(im.getbbox()); im.save(src); os.remove(raw)
    usd = round(c['aed'] / 3.6725)
    rolex = c['brand'] == 'Rolex'
    info = [('CONDITION', 'Brand new, unworn'), ('INCLUDED', 'Original box &amp; certificates')]
    info.append(('WARRANTY', '5-year international warranty') if rolex else ('BRAND', c['brand']))
    cols = ''.join(f'<div class="b"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in info)
    fs = 62 if len(c['name']) <= 26 else 54
    h = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}}
@font-face{{font-family:I;font-weight:800;src:url(file:///usr/share/fonts/opentype/inter/Inter-ExtraBold.otf)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:I,'Noto Color Emoji',sans-serif;text-align:center;color:#111;position:relative}}
.fl{{font-family:'Noto Color Emoji';margin-right:14px}}
.p{{flex:1;background:#fff;border-radius:22px;padding:18px 24px;box-shadow:0 6px 20px rgba(0,0,0,.06)}}
.b{{flex:1;background:#fff;border-radius:20px;padding:22px 14px;box-shadow:0 6px 20px rgba(0,0,0,.05)}}
.k{{font-size:19px;letter-spacing:3px;color:#A8894A;font-weight:600}} .v{{font-size:25px;font-weight:800;color:#111;margin-top:8px;line-height:1.25}}
</style></head><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#ffffff 0%,#F3EFE8 55%,#E9E2D6 100%)"></div>
<img src="file://{T}/assets/awc_black.png" style="position:absolute;top:50px;left:50%;transform:translateX(-50%);height:60px">
<div style="position:absolute;top:150px;left:0;right:0"><span style="display:inline-block;background:#2E7D55;color:#fff;font-weight:800;font-size:30px;letter-spacing:8px;padding:12px 30px 12px 38px;border-radius:40px">AVAILABLE</span></div>
<div style="position:absolute;top:232px;left:50px;right:50px">
 <div style="font-size:{fs}px;font-weight:800;line-height:1.05">{c['name']}</div>
 <div style="font-size:27px;color:#6b6257;margin-top:12px">{c['ref']}</div>
</div>
<img src="file://{src}" style="position:absolute;top:370px;left:50%;transform:translateX(-50%);height:540px;max-width:860px;object-fit:contain;filter:drop-shadow(0 30px 30px rgba(0,0,0,.22))">
<div style="position:absolute;top:938px;left:80px;right:80px">
 <div style="display:flex;gap:22px">
  <div class="p"><div style="font-size:20px;color:#8a8073;letter-spacing:3px">PRICE IN AED</div><div style="font-size:50px;font-weight:800;margin-top:6px"><span class="fl">🇦🇪</span>{money(c['aed'])}</div></div>
  <div class="p"><div style="font-size:20px;color:#8a8073;letter-spacing:3px">PRICE IN USD</div><div style="font-size:50px;font-weight:800;margin-top:6px"><span class="fl">🇺🇸</span>${money(usd)}</div></div>
 </div>
 <div style="display:flex;gap:18px;margin-top:22px">{cols}</div>
</div>
<div style="position:absolute;bottom:40px;left:0;right:0;font-size:21px;color:#8a8073">Independent dealer · Not affiliated with {c['brand']} · <b style="color:#111">DM to order · WhatsApp in bio</b></div>
</body></html>"""
    open(f"{D}/slide_{c['id']}.html", 'w').write(h)
    cap = f"""{c['l1']}
{c['l2']}

AED {money(c['aed'])} (≈ ${money(usd)})
Brand new, unworn · Original box & certificates

📍 Dubai, UAE · Available now. DM to order or WhatsApp (link in bio).

{c['tags']}"""
    open(f"{D}/{c['id']}.txt", 'w').write(cap)
subprocess.run(['node', T + '/shot.js', D, ','.join(c['id'] for c in cards)], check=True)
for c in cards: os.remove(f"{D}/slide_{c['id']}.html")
print('ok', len(cards))

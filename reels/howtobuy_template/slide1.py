import os
D=os.path.dirname(os.path.abspath(__file__))
E=os.environ
d=dict(name=E['S_NAME'], ref=E['S_REF'], aed=E['S_AED'], usd=E['S_USD'])   # e.g. 'Rolex Day-Date 40', 'Ref. 228235 · ...', '240,000', '65,351' (AED / 3.6725)
info=[('CONDITION','Brand new, unworn'),('INCLUDED',E.get('S_INCLUDED','Original box &amp; certificates')),('WARRANTY','5-year international warranty')]
cols=''.join(f'<div style="flex:1;background:#fff;border-radius:20px;padding:20px 14px;box-shadow:0 6px 20px rgba(0,0,0,.05)"><div style="font-size:19px;letter-spacing:3px;color:#A8894A;font-weight:600">{k}</div><div style="font-size:25px;font-weight:800;color:#111;margin-top:8px;line-height:1.25">{v}</div></div>' for k,v in info)
h=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}}
@font-face{{font-family:I;font-weight:800;src:url(file:///usr/share/fonts/opentype/inter/Inter-ExtraBold.otf)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:I,'Noto Color Emoji',sans-serif;text-align:center;color:#111}}
.fl{{font-family:'Noto Color Emoji';margin-right:14px}}
</style></head><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#ffffff 0%,#F3EFE8 55%,#E9E2D6 100%)"></div>
<img src="file://{D}/assets/awc_black.png" style="position:absolute;top:56px;left:50%;transform:translateX(-50%);height:66px">
<div style="position:absolute;top:158px;left:60px;right:60px">
 <div style="font-size:62px;font-weight:800;line-height:1.05">{d['name']}</div>
 <div style="font-size:28px;color:#6b6257;margin-top:12px">{d['ref']}</div>
</div>
<img src="file://{E['S_IMG']}" style="position:absolute;top:292px;left:50%;transform:translateX(-50%);height:570px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.22))">
<div style="position:absolute;top:888px;left:80px;right:80px">
 <div style="display:flex;gap:22px;justify-content:center">
  <div style="flex:1;background:#fff;border-radius:22px;padding:18px 24px;box-shadow:0 6px 20px rgba(0,0,0,.06)"><div style="font-size:20px;color:#8a8073;letter-spacing:3px">PRICE IN AED</div><div style="font-size:48px;font-weight:800;margin-top:6px"><span class="fl">🇦🇪</span>{d['aed']}</div></div>
  <div style="flex:1;background:#fff;border-radius:22px;padding:18px 24px;box-shadow:0 6px 20px rgba(0,0,0,.06)"><div style="font-size:20px;color:#8a8073;letter-spacing:3px">PRICE IN USD</div><div style="font-size:48px;font-weight:800;margin-top:6px"><span class="fl">🇺🇸</span>${d['usd']}</div></div>
 </div>
 <div style="display:flex;gap:18px;margin-top:22px">{cols}</div>
</div>
<div style="position:absolute;bottom:34px;left:0;right:0;font-size:21px;color:#8a8073">Independent dealer · Not affiliated with Rolex · <b style="color:#111">Swipe to see how to buy →</b></div>
</body></html>"""
open(f'{D}/slide_S1.html','w').write(h)

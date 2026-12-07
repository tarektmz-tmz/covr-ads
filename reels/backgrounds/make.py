"""Crop the boutique photos the owner sent (7 Dec) to 9:16 reel backgrounds, 1080x1920. cx = horizontal crop centre (0..1)."""
import os
from PIL import Image, ImageFilter
U = '/root/.claude/uploads/93189403-61cd-525a-9f96-95f43a011838/'
D = os.path.dirname(os.path.abspath(__file__))
L = [('ap', 'ap_01_lights', 'ff75f821-image.png', .40), ('ap', 'ap_02_rock', '35e07a12-image.png', .62),
     ('ap', 'ap_03_lounge', 'e6564e9b-image.jpg', .29), ('ap', 'ap_04_facade', 'bef13aaf-image.jpg', .5),
     ('ap', 'ap_05_counter', '2405a9ce-image.jpg', .55), ('ap', 'ap_06_storefront', 'dff30c47-image.jpg', .55),
     ('patek', 'patek_01_salon', '085539fb-image.jpg', .30), ('patek', 'patek_02_entrance', '6e75ae54-image.jpg', .5),
     ('patek', 'patek_03_storefront', '0aca1fdc-image.jpg', .45),
     ('rolex', 'rolex_01_wave_counter', '2e544b4a-image.webp', .62), ('rolex', 'rolex_02_round_table', 'c2e9fbd4-image.webp', .33),
     ('rolex', 'rolex_03_green_chairs', '6602016e-image.webp', .5), ('rolex', 'rolex_04_green_chairs_sq', 'fe70e3e9-image.webp', .5),
     ('rolex', 'rolex_05_wave_wall', '2997ca63-image.webp', .35), ('rolex', 'rolex_06_window', 'b1a8b14e-image.webp', .5)]
for brand, name, f, cx in L:
    im = Image.open(U + f).convert('RGB'); w, h = im.size
    if w / h > 9 / 16:
        cw = round(h * 9 / 16); x0 = min(max(0, round(w * cx - cw / 2)), w - cw); im = im.crop((x0, 0, x0 + cw, h))
    else:
        ch = round(w * 16 / 9); y0 = (h - ch) // 2; im = im.crop((0, y0, w, y0 + ch))
    up = 1920 / im.height
    im = im.resize((1080, 1920), Image.LANCZOS)
    if up > 2.5: im = im.filter(ImageFilter.GaussianBlur(min(4, up * .6)))   # soften very small sources
    os.makedirs(f'{D}/{brand}', exist_ok=True); im.save(f'{D}/{brand}/{name}.jpg', quality=88)
    print(name, round(up, 1))

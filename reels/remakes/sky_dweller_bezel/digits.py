import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
FONT = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
_g = {}
def glyph(ch, h, stretch):
    key = (ch, h, stretch)
    if key not in _g:
        f = ImageFont.truetype(FONT, 400); big = Image.new('L', (500, 600), 0)
        ImageDraw.Draw(big).text((40, 40), ch, font=f, fill=255); big = big.crop(big.getbbox())
        k = h / big.height; _g[key] = big.resize((max(1, round(big.width * k * stretch)), h), Image.LANCZOS)
    return _g[key]
def digit_mask(txt, h=55, stretch=1.1, gap=4):
    gs = [glyph(c, h, stretch) for c in txt]
    w = sum(g.width for g in gs) + gap * (len(gs) - 1); m = Image.new('L', (w, h), 0); x = 0
    for g in gs: m.paste(g, (x, 0)); x += g.width + gap
    return m
def engraved(m):
    """dark numeral with a darker rim and slightly lighter centre, as printed on the Rolex date disc."""
    a = np.asarray(m).astype(np.float32) / 255; pad = 6; a = np.pad(a, pad)
    dist = ndi.distance_transform_edt(a > .5); inner = np.clip(dist / 4.2, 0, 1)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    grad = .55 + .45 * (yy / a.shape[0])
    col = 18 + 78 * inner * grad
    sh = ndi.gaussian_filter(np.roll(np.roll(a, 2, 0), 1, 1), 1.6) * .28
    alpha = np.clip(a + sh * (1 - a), 0, 1)
    c = (col * a + 30 * sh * (1 - a)) / np.maximum(alpha, 1e-3)
    out = np.zeros(a.shape + (4,), np.float32); out[..., :3] = c[..., None]; out[..., 3] = alpha * 255
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)), pad
if __name__ == '__main__':
    D = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/sky2/'
    base = Image.open(D + 'base.png'); orig = Image.open(D + 'w.png').convert('RGBA')
    tiles = [orig.crop((1140, 755, 1280, 850))]
    for txt in ('28', '30', '31', '1'):
        b = base.copy(); spr, pad = engraved(digit_mask(txt))
        b.alpha_composite(spr, (round(1208 - spr.width / 2), 775 - pad)); tiles.append(b.crop((1140, 755, 1280, 850)))
    W = tiles[0].width * 3; out = Image.new('RGB', (W * len(tiles), tiles[0].height * 3))
    for i, t in enumerate(tiles): out.paste(t.resize((W, t.height * 3), Image.LANCZOS).convert('RGB'), (i * W, 0))
    out.save(D + 'font_cmp.png')

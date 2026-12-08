"""Layers for the 336934 black Jubilee: clean base (no date digits, no red month), digit renderer, month sprite."""
import numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi
D = '/tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/sky2/'
CX, CY = 959.6, 792.0; RWIN = 331.0
im = Image.open(D + 'w.png').convert('RGBA'); a = np.asarray(im).astype(np.float32)
rgb = a[..., :3]; L = rgb.mean(2)
# ---- date window: white disc box and digit mask
X0, X1, Y0, Y1 = 1140, 1290, 760, 860
box = np.zeros(L.shape, bool); box[Y0:Y1, X0:X1] = True
dig = box & (L < 150)
lab, n = ndi.label(dig)
sizes = ndi.sum(dig, lab, range(1, n + 1))
keep = np.zeros_like(dig)
objs = ndi.find_objects(lab)
for i, s in enumerate(sizes):
    sl = objs[i]
    if s > 60 and sl[1].start >= 1155 and sl[1].stop <= 1262 and sl[0].start >= 768 and sl[0].stop <= 836: keep |= lab == i + 1
ys, xs = np.where(keep); print('digits bbox', xs.min(), xs.max(), ys.min(), ys.max())
DIG_BOX = (xs.min(), ys.min(), xs.max(), ys.max())
mask = ndi.binary_dilation(keep, iterations=4).astype(np.uint8) * 255
bgr = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2BGR)
clean = bgr.copy()
RX0, RY0, RX1, RY1 = 1161, 765, 1259, 833
sub = rgb[RY0:RY1, RX0:RX1]; far = ~ndi.binary_dilation(keep, iterations=8)[RY0:RY1, RX0:RX1]
sy, sx = np.mgrid[RY0:RY1, RX0:RX1]
ok = far & (sub.mean(2) > 200)
Amat = np.c_[np.ones(ok.sum()), sx[ok], sy[ok], sx[ok] ** 2, sy[ok] ** 2]
plane = np.zeros(sub.shape, np.float32)
for ch in range(3):
    co, *_ = np.linalg.lstsq(Amat, sub[..., ch][ok], rcond=None)
    plane[..., ch] = co[0] + co[1] * sx + co[2] * sy + co[3] * sx ** 2 + co[4] * sy ** 2
plane += np.random.default_rng(1).normal(0, 1.6, plane.shape[:2])[..., None]
mk = ndi.gaussian_filter(ndi.binary_dilation(keep, iterations=7).astype(np.float32), 2)[RY0:RY1, RX0:RX1][..., None]
newsub = sub * (1 - mk) + plane * mk
clean[RY0:RY1, RX0:RX1] = cv2.cvtColor(newsub.clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
PAPER = plane
# ---- red month window -> dark recess
r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
redm = (r > 70) & (r - g > 22) & (r - b > 22)
yy, xx = np.mgrid[:1920, :1920]
near8 = (xx - 674.7) ** 2 + (yy - 960.9) ** 2 < 30 ** 2
red8 = redm & near8
soft = ndi.gaussian_filter(ndi.binary_dilation(red8, iterations=3).astype(np.float32), .8)
# red-ness weight per pixel -> recolour to dark recess keeping shading
lum = (rgb.max(2) / 255.0)
dark = np.stack([22 + 18 * lum, 22 + 18 * lum, 24 + 18 * lum], -1)
c_rgb = cv2.cvtColor(clean, cv2.COLOR_BGR2RGB).astype(np.float32)
c_rgb = c_rgb * (1 - soft[..., None]) + dark * soft[..., None]
base = np.dstack([c_rgb, a[..., 3]]).clip(0, 255).astype(np.uint8)
Image.fromarray(base).save(D + 'base.png')
# ---- month sprite: the red patch as it is at 8 o'clock (RGBA), centred
S = 40; cx8, cy8 = 674.7, 960.9
x0, y0 = int(cx8 - S), int(cy8 - S)
spr = np.zeros((2 * S, 2 * S, 4), np.uint8)
spr[..., :3] = rgb[y0:y0 + 2 * S, x0:x0 + 2 * S].astype(np.uint8)
spr[..., 3] = (soft[y0:y0 + 2 * S, x0:x0 + 2 * S] * 255).astype(np.uint8)
Image.fromarray(spr).save(D + 'red_spr.png')
open(D + 'geom.txt', 'w').write(f'{CX} {CY} {RWIN} {DIG_BOX} {cx8 - x0} {cy8 - y0}\n')
# comparison of original digits vs inter rendering
orig = im.crop((X0 - 10, Y0 - 10, X1 + 10, Y1 + 10)).resize(((X1 - X0 + 20) * 3, (Y1 - Y0 + 20) * 3))
Image.fromarray(base).crop((X0 - 10, Y0 - 10, X1 + 10, Y1 + 10)).resize(orig.size).save(D + 'date_clean.png')
orig.save(D + 'date_orig.png')

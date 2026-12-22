"""Clean Tarek's screenshots of the reference reel (22 Dec): remove the Instagram UI (status bar, comment bar),
the burned-in captions, name labels and the Patek logo overlay, then save 1080x1920 frames to photos/NN.jpg.
Usage: python3 clean.py <screenshot1.png> ... (in story order)"""
import sys, os, numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/photos'; os.makedirs(OUT, exist_ok=True)
S = 1320 / 921  # screenshot px per display px
def box(x0, y0, x1, y1): return [int(v * S) for v in (x0, y0, x1, y1)]
TEXT = [box(0, 1365, 921, 1500),       # caption lines
        box(30, 470, 520, 525),        # left name label (ANTOINE..., MEIJI EMPEROR, ILLUSTRATION BY...)
        box(0, 280, 230, 330), box(720, 280, 921, 330)]  # PHILIPPE STERN / HENRI STERN labels
LOGO = box(310, 200, 610, 372)
def clean(path, i, logo=True):
    im = cv2.imread(path); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    v, s = hsv[..., 2].astype(int), hsv[..., 1].astype(int)
    white = (v > 185) & (s < 60)
    b, g, r = [im[..., c].astype(int) for c in range(3)]
    gold = (r > 140) & (g > 110) & (r - b > 50)
    m = np.zeros(im.shape[:2], np.uint8)
    for x0, y0, x1, y1 in TEXT: m[y0:y1, x0:x1] |= white[y0:y1, x0:x1].astype(np.uint8)
    if logo:
        x0, y0, x1, y1 = LOGO; m[y0:y1, x0:x1] |= (white | gold)[y0:y1, x0:x1].astype(np.uint8)
    m = cv2.dilate(m * 255, np.ones((7, 7), np.uint8), iterations=2)
    im = cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA)
    im = im[160:2600]  # drop status bar and comment bar
    h = round(im.shape[0] * 1080 / im.shape[1]); im = cv2.resize(im, (1080, h), interpolation=cv2.INTER_LANCZOS4)
    y = (h - 1920) // 2; im = im[y:y + 1920]
    cv2.imwrite(f'{OUT}/{i:02d}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 92])
for i, p in enumerate(sys.argv[1:], 1): clean(p, i, logo=(i != 1))  # 1 = book cover: keep its printed title

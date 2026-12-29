"""Second pass: u2net_human mask (every 3rd frame, neighbours joined) removes sofa ghosts. python3 clean.py src.mp4 av_dir out_dir part/parts"""
import os; os.environ['OMP_NUM_THREADS'] = '1'
import sys, numpy as np, cv2, subprocess; cv2.setNumThreads(1)
import onnxruntime as ort
src, A, O = sys.argv[1:4]; K, N = [int(v) for v in sys.argv[4].split('/')]; os.makedirs(O, exist_ok=True); T = len(os.listdir(A)); a, z = K * T // N // 3 * 3, (K + 1) * T // N // 3 * 3 if K < N - 1 else T
o = ort.SessionOptions(); o.intra_op_num_threads = 1; s = ort.InferenceSession(os.path.expanduser('~/.u2net/u2net_human_seg.onnx'), o); nm = s.get_inputs()[0].name
def mask(f):
    x = cv2.resize(f, (320, 320), interpolation=cv2.INTER_AREA).astype(np.float32); x /= x.max(); x = ((x - (.485, .456, .406)) / (.229, .224, .225)).transpose(2, 0, 1)[None].astype(np.float32)
    m = s.run(None, {nm: x})[0][0, 0]; m = (m - m.min()) / (m.max() - m.min()); m = cv2.resize(m, (672, 1040)); m = np.clip((m - .35) / .4, 0, 1); return cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9))), (0, 0), 2.2)
v = cv2.VideoCapture(src); M = {}; i = -1
while v.grab():
    i += 1
    if i > z + 3: break
    if i >= a and (i % 3 == 0 or i == T - 1): M[i] = mask(cv2.cvtColor(v.retrieve()[1], cv2.COLOR_BGR2RGB)[330:1690, 100:980])
for i in range(a, z):
    im = cv2.imread(f'{A}/{i:05d}.png', -1); im = cv2.resize(im, (672, 1040)) if im.shape[1] != 672 else im; b = i // 3 * 3; q = M[b] if i == b else np.maximum(M[b], M.get(b + 3, M[b]))
    al = np.minimum(im[..., 3] / 255., q); n, l, st, _ = cv2.connectedComponentsWithStats((al > .25).astype(np.uint8)); al = al * cv2.dilate((l == 1 + np.argmax(st[1:, 4])).astype(np.uint8), np.ones((5, 5)))
    im[..., 3] = (al * 255).astype(np.uint8); cv2.imwrite(f'{O}/{i:05d}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 1])
print(K, 'ok', z - a)

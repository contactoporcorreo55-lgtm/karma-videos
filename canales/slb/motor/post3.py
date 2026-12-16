# Acabado "día" del estilo HUMANO 3.0: luz cálida, halo suave, viñeta ligera y grano fino.
import numpy as np, cv2
_C = {}
def _vig(h, w, k=.30):
    if (h, w, k) not in _C:
        yy, xx = np.mgrid[0:h, 0:w]; d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
        v = np.clip(1 - k * np.clip(d - .5, 0, None) ** 1.5, 0, 1).astype(np.float32); _C[(h, w, k)] = cv2.merge([v, v, v])
    return _C[(h, w, k)]
_G = [np.random.default_rng(i).normal(0, 3.0, (1080, 1920)).astype(np.float32) for i in range(6)]
def day_post(bgr, i=0, bloom=.22, warm=True):
    f = bgr.astype(np.float32)
    small = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(small, (0, 0), 7); b = cv2.resize(b, (f.shape[1], f.shape[0]))
    f = 255 - (255 - f) * (255 - b * bloom) / 255                      # halo suave (pantalla)
    if warm: f = f * np.array([.96, 1.0, 1.03], np.float32) + np.array([0, 2, 6], np.float32)
    f = f * _vig(f.shape[0], f.shape[1])
    g = _G[i % 6]
    if g.shape[:2] == f.shape[:2]: f += g[..., None]
    return np.clip(f, 0, 255).astype(np.uint8)

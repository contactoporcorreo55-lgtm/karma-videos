import sys, cv2, numpy as np, os
import shotlist_crumbl as S
sh = S.split(S.build())
ths = []
for s in sh:
    d = s.t1 - s.t0; lt = min(d * .5, 1.0) if d > 1 else d * .5
    fr = s.frame(lt, 0)
    th = cv2.resize(fr, (320, 180), interpolation=cv2.INTER_AREA)
    cv2.putText(th, f'{s.t0:.1f}', (4, 176), cv2.FONT_HERSHEY_SIMPLEX, .45, (0, 255, 255), 1)
    ths.append(th)
os.makedirs('out/crumbl/rev', exist_ok=True)
while len(ths) % 36: ths.append(np.zeros_like(ths[0]))
for k in range(0, len(ths), 36):
    g = ths[k:k + 36]
    cv2.imwrite(f'out/crumbl/rev/r_{k//36:02d}.jpg', np.vstack([np.hstack(g[i:i + 6]) for i in range(0, 36, 6)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
print(len(sh))

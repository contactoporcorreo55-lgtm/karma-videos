import time, sys, os
from shotlist import build
import cv2, numpy as np
t=time.time(); shots=build()
os.makedirs('/home/claude/doritos/contact', exist_ok=True)
ths=[]
for i,s in enumerate(shots):
    lt=min((s.t1-s.t0)*float(os.environ.get("FR","0.75")), 4.0)
    fr=s.frame(lt,0)
    th=cv2.resize(fr,(384,216),interpolation=cv2.INTER_AREA)
    cv2.putText(th,f'{i} {s.t0:.0f}s',(6,18),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,255,255),1)
    ths.append(th)
cols=6
while len(ths)%cols: ths.append(np.zeros_like(ths[0]))
rows=[np.hstack(ths[i:i+cols]) for i in range(0,len(ths),cols)]
for k in range(0,len(rows),7):
    cv2.imwrite(f'/home/claude/doritos/contact/c{k//7:02d}.jpg',np.vstack(rows[k:k+7]),[cv2.IMWRITE_JPEG_QUALITY,78])
print('ok',len(shots),round(time.time()-t,1))

import time, sys
t=time.time()
import importlib, os as _os; build = importlib.import_module(_os.environ.get("SL", "shotlist")).build
from engine import split_long, W, H
import cv2, numpy as np
shots=build()
print('built',len(shots),round(time.time()-t,1)); t=time.time()
sub=split_long(shots)
print('split',len(sub))
ths=[]
for i,s in enumerate(shots):
    lt=(s.t1-s.t0)*0.7
    fr=s.frame(lt,0)
    th=cv2.resize(fr,(384,216),interpolation=cv2.INTER_AREA)
    cv2.putText(th,f'{s.t0:.0f}s',(6,18),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,255,255),1)
    ths.append(th)
print('frames',round(time.time()-t,1))
cols=6
while len(ths)%cols: ths.append(np.zeros_like(ths[0]))
rows=[np.hstack(ths[i:i+cols]) for i in range(0,len(ths),cols)]
for k in range(0,len(rows),6):
    cv2.imwrite(f'out/crumbl/contact_{k//6}.jpg',np.vstack(rows[k:k+6]),[cv2.IMWRITE_JPEG_QUALITY,80])
print('ok')

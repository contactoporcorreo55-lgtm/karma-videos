# Texturas propias de Selbst Schuld (procedurales)
import numpy as np, cv2
W,H=2112,1188; rg=np.random.default_rng(7)
def noise(sc,amp):
    n=rg.normal(0,1,(H//sc+2,W//sc+2)).astype(np.float32); n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC); return n*amp
# papel crema arrugado
h=sum(noise(s,a) for s,a in [(260,1),(110,.5),(40,.25)])
gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=5); gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=5)
shade=np.clip(1+ (gx*-.6+gy*-.8)*0.010,0.88,1.08)
base=np.zeros((H,W,3),np.float32); base[:]=(161,202,224)  # BGR de #E0CAA1
yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
burn=np.clip((d-0.75)*1.6,0,1)[...,None]
p=base*shade[...,None]*(1-burn*np.array([.55,.45,.35]))
for _ in range(7):
    cx,cy,r=rg.uniform(0,W),rg.uniform(0,H),rg.uniform(40,160)
    m=((xx-cx)**2+(yy-cy)**2<r*r).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),r*.25)
    ring=cv2.GaussianBlur(m,(0,0),3)-cv2.GaussianBlur(m,(0,0),10)
    p=p*(1-0.10*m[...,None])-np.clip(ring,0,1)[...,None]*np.array([40,30,10])*0.8
p+=rg.normal(0,4,(H,W,1)); cv2.imwrite('tex/papel.png',np.clip(p,0,255).astype(np.uint8))
# negro texturizado (cálido, con polvo)
k=np.zeros((H,W,3),np.float32); k[:]=(12,11,13)
k+= (noise(160,6)+noise(20,3))[...,None]*np.array([.9,.9,1.2])
k*=np.clip(1.25-d*.6,0.4,1.2)[...,None]
dust=(rg.random((H,W))<0.0009).astype(np.float32); dust=cv2.GaussianBlur(dust,(0,0),1.2)*400
k+=dust[...,None]*np.array([.7,.8,.9])
glow=np.exp(-((xx-W*.5)**2+(yy-H*1.05)**2)/(2*(W*.35)**2))[...,None]*np.array([14,22,40])
k+=glow*.6; cv2.imwrite('tex/negro.png',np.clip(k,0,255).astype(np.uint8))
# cuadrícula azul (líneas #2D0BA5 sobre #040628, perspectiva suave)
g=np.zeros((H,W,3),np.float32); g[:]=(40,6,4)
lay=np.zeros((H,W,3),np.float32); step=110
for x in range(0,W+step,step): cv2.line(lay,(x,0),(x,H),(165,11,45),3,cv2.LINE_AA)
for y in range(0,H+step,step): cv2.line(lay,(0,y),(W,y),(165,11,45),3,cv2.LINE_AA)
ys=np.float32([[0,0],[W,0],[0,H],[W,H]]); yd=np.float32([[-60,-40],[W+60,-40],[-260,H+60],[W+260,H+60]])
lay=cv2.warpPerspective(lay,cv2.getPerspectiveTransform(ys,yd),(W,H))
g+=lay+cv2.GaussianBlur(lay,(0,0),8)*1.4
g*=np.clip(1.2-d*.55,0.35,1.2)[...,None]; cv2.imwrite('tex/cuadricula.png',np.clip(g,0,255).astype(np.uint8))
print('ok')

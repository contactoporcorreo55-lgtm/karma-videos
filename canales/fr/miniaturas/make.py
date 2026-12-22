import cv2,numpy as np
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
from PIL import Image,ImageDraw,ImageFont
rng=np.random.default_rng(7)
W,H=1280,720
# ---------- 1. background from Crumbl ----------
c=cv2.imread('/mnt/user-data/uploads/52d9b62b-image.png')
hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); hh,ss,vv=[hsv[...,i].astype(int) for i in range(3)]
g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY)
xx=np.tile(np.arange(W),(H,1)); yy=np.tile(np.arange(H)[:,None],(1,W))
text=((yy<178)&(g<125)).astype(np.uint8); text=cv2.dilate(text,np.ones((9,9),np.uint8))
grn=(hh>35)&(hh<95)&(ss>90)&(vv>40)&(xx<330)&(yy>200)
red=((hh<12)|(hh>168))&(ss>110)&(vv>40)&(xx>900)&(yy>200)
arr=cv2.dilate((grn|red).astype(np.uint8),np.ones((31,31),np.uint8))
poly=np.array([(228,165),(980,160),(1080,550),(1235,555),(1240,710),(0,714),(0,455),(228,455)],np.int32)
box=np.zeros((H,W),np.uint8); cv2.fillPoly(box,[poly],1)
mask=((text|arr|box)>0).astype(np.uint8)
clean=mask==0
P=28;T=56;S=28
plain=[]
for sy in range(150,560-T,4):
  for sx in range(40,1230-T,4):
    if clean[sy:sy+T,sx:sx+T].all() and ss[sy:sy+T,sx:sx+T].max()<95 and vv[sy:sy+T,sx:sx+T].min()>170: plain.append((sx,sy))
plain=np.array(plain)
out=np.zeros((H,W,3)); ws=np.zeros((H,W))
win=np.outer(np.hanning(T+2)[1:-1],np.hanning(T+2)[1:-1])+1e-3
mz=cv2.dilate(mask,np.ones((5,5),np.uint8))
for y in range(-S,H,S):
  for x in range(-S,W,S):
    y0=max(0,y);x0=max(0,x);y1=min(H,y+T);x1=min(W,x+T)
    if mz[y0:y1,x0:x1].sum()==0: continue
    ok=plain[((plain[:,0]-x)%P==0)&((plain[:,1]-y)%P==0)]
    if len(ok)==0: ok=plain
    sx,sy=ok[rng.integers(len(ok))]
    src=c[sy+(y0-y):sy+(y1-y),sx+(x0-x):sx+(x1-x)].astype(float); w_=win[(y0-y):(y1-y),(x0-x):(x1-x)]
    out[y0:y1,x0:x1]+=src*w_[...,None]; ws[y0:y1,x0:x1]+=w_
fill=out/np.maximum(ws,1e-6)[...,None]
cl=clean.astype(float); cf=c.astype(float)*cl[...,None]
def lf(k):
    return cv2.GaussianBlur(cf,(k,k),0)/np.maximum(cv2.GaussianBlur(cl,(k,k),0),1e-4)[...,None], cv2.GaussianBlur(cl,(k,k),0)
l1,w1=lf(101); l2,w2=lf(301); l3,w3=lf(801)
lt=np.where((w1>0.15)[...,None],l1,np.where((w2>0.08)[...,None],l2,l3))
lt=cv2.GaussianBlur(lt,(61,61),0)
lfF=cv2.GaussianBlur(fill,(101,101),0)
fill2=np.clip(fill*lt/np.maximum(lfF,1),0,255)
m=np.maximum(cv2.GaussianBlur(mask.astype(float),(11,11),0),mask)[...,None]
bg=c.astype(float)*(1-m)+fill2*m
# ---------- 2. arrows (Crumbl geometry + style) ----------
def arrow(pts,w,head_len,head_half):
    pts=np.array(pts,float); d=pts[-1]-pts[-2]; d/=np.linalg.norm(d); n=np.array([-d[1],d[0]])
    base=pts[-1]; tip=base+d*head_len
    shaft=LineString([tuple(p) for p in pts[:-1]]+[tuple(base+d*2)]).buffer(w/2,cap_style=2,join_style=2,mitre_limit=5)
    head=Polygon([tuple(base+n*head_half),tuple(tip),tuple(base-n*head_half)])
    return unary_union([shaft,head])
SS=4
def rast(geom):
    im=np.zeros((H*SS,W*SS),np.uint8)
    ext=np.array(geom.exterior.coords)*SS
    cv2.fillPoly(im,[ext.astype(np.int32)],255,lineType=cv2.LINE_AA)
    return cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype(float)/255
gpts=[(-45,560),(12,470),(67,494),(138,361),(207,393),(266,283)]
rpts=[(930,226),(1042,423),(1112,383),(1204,552)]
Wd=46
garr=arrow(gpts,Wd,104,64); rarr=arrow(rpts,Wd,120,66)
def paint(base,geom,col):
    a=rast(geom)
    big=rast(geom.buffer(4.5,join_style=2,mitre_limit=5))
    # shadow
    sh=cv2.GaussianBlur(np.roll(np.roll(big,6,0),3,1),(0,0),5)*0.55
    base=base*(1-sh[...,None])
    # outline
    base=base*(1-big[...,None])+np.array([12,10,8])[None,None,:]*big[...,None]
    # bevel shading
    bl=cv2.GaussianBlur(a,(0,0),3.0)
    gy=cv2.Sobel(bl,cv2.CV_64F,0,1,ksize=5); gx=cv2.Sobel(bl,cv2.CV_64F,1,0,ksize=5)
    shade=np.clip(-(gy*0.8+gx*0.3)*1.6,-0.45,0.55)
    colimg=np.array(col,float)[None,None,:]*np.ones((H,W,1))
    lighten=np.clip(shade,0,1)[...,None]; darken=np.clip(-shade,0,1)[...,None]
    colimg=colimg*(1-darken*0.9)+255*lighten*0.55*(1-colimg/255*0.3)
    # soft top gloss
    base=base*(1-a[...,None])+colimg*a[...,None]
    return base
bg=paint(bg,garr,(12,196,18))   # BGR
bg=paint(bg,rarr,(6,10,238))
# ---------- 3. products ----------
A=cv2.imread('/mnt/user-data/uploads/63f70241-image.png'); HA,WA=A.shape[:2]
fg=np.load('fg.npy')
# fix M orientation (rotate the logo 90 deg CCW)
x0,y0,x1,y1=118,498,252,628
hsvA=cv2.cvtColor(A,cv2.COLOR_BGR2HSV)
ym=((hsvA[...,0]>15)&(hsvA[...,0]<38)&(hsvA[...,1]>120)&(hsvA[...,2]>140)).astype(np.uint8)
ym[:y0]=0;ym[y1:]=0;ym[:,:x0]=0;ym[:,x1:]=0
ymd=cv2.dilate(ym,np.ones((5,5),np.uint8))
patch=A[y0:y1,x0:x1].copy(); pm=ymd[y0:y1,x0:x1].astype(float)
A2=cv2.inpaint(A,ymd,7,cv2.INPAINT_TELEA)
cx,cy=(x1-x0)/2,(y1-y0)/2
R=cv2.getRotationMatrix2D((cx,cy),90,1.0)
rp=cv2.warpAffine(patch,R,(x1-x0,y1-y0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
rm=cv2.warpAffine(cv2.GaussianBlur(pm,(3,3),0),R,(x1-x0,y1-y0))
reg=A2[y0:y1,x0:x1].astype(float); A2[y0:y1,x0:x1]=(reg*(1-rm[...,None])+rp*rm[...,None]).astype(np.uint8)
A=A2
# add patty that grabcut missed
pat=np.zeros((HA,WA),np.uint8); cv2.ellipse(pat,(1110,548),(90,52),-8,0,360,1,-1)
hp=cv2.cvtColor(A,cv2.COLOR_BGR2HSV)
pat&=((hp[...,1]>70)&(hp[...,2]<200)).astype(np.uint8)
fg=np.maximum(fg,cv2.morphologyEx(pat,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)))
# vibrance + contrast
hsvA=cv2.cvtColor(A,cv2.COLOR_BGR2HSV).astype(float)
s_=hsvA[...,1]; hsvA[...,1]=np.clip(s_+ (255-s_)*0.28*(s_/255),0,255)
hsvA[...,2]=np.clip((hsvA[...,2]-128)*1.08+132,0,255)
A=cv2.cvtColor(hsvA.astype(np.uint8),cv2.COLOR_HSV2BGR)
A=cv2.addWeighted(A,1.35,cv2.GaussianBlur(A,(0,0),2),-0.35,0)
# mold spots on bun
def mold(img,cx,cy,r):
    hh_,ww_=img.shape[:2]
    yy_,xx_=np.mgrid[0:hh_,0:ww_]
    ang=np.arctan2(yy_-cy,xx_-cx)
    rr=r*(1+0.18*np.sin(3*ang+rng.random()*6)+0.1*np.sin(5*ang+rng.random()*6))
    d=np.hypot(xx_-cx,yy_-cy)
    n1=cv2.GaussianBlur(rng.random((hh_,ww_)),(0,0),1.5); n1=(n1-n1.min())/(np.ptp(n1)+1e-6)
    al=np.clip((rr-d)/(r*0.55),0,1)*(0.6+0.6*n1); al=np.clip(al,0,1)
    fib=cv2.GaussianBlur((rng.random((hh_,ww_))>0.80).astype(float),(0,0),0.8)*np.clip((rr*1.15-d)/(r*0.3),0,1)
    core=np.clip((rr*0.55-d)/(r*0.35),0,1)
    base=np.array([88,150,120.])  # BGR olive grey-green
    col=np.ones((hh_,ww_,3))*base
    col=col*(1-core[...,None]*0.45)+np.array([45,95,70.])*core[...,None]*0.45
    col=col*(1-np.clip(fib*1.4,0,1)[...,None])+np.array([225,232,228.])*np.clip(fib*1.4,0,1)[...,None]
    a_=np.clip(al+np.clip(fib,0,1)*0.6,0,1)*0.95
    return (img.astype(float)*(1-a_[...,None])+col*a_[...,None]).astype(np.uint8)
for (mx,my,mr) in [(522,410,24),(703,478,20),(1000,448,19),(880,512,13)]:
    sub=A[my-50:my+50,mx-50:mx+50]; A[my-50:my+50,mx-50:mx+50]=mold(sub,50,50,mr)
# scale & place
sc=0.875; ox,oy=65,9
As=cv2.resize(A,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
fa=cv2.GaussianBlur(fg.astype(float),(0,0),1.0)
fa=cv2.resize(fa,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
hs,ws_=As.shape[:2]
canvasP=np.zeros((H,W,3)); canvasA=np.zeros((H,W))
ys,ye=oy,min(H,oy+hs); xs,xe=ox,min(W,ox+ws_)
canvasP[ys:ye,xs:xe]=As[:ye-ys,:xe-xs]; canvasA[ys:ye,xs:xe]=fa[:ye-ys,:xe-xs]
# contact shadow
sh=cv2.GaussianBlur(np.roll(canvasA,10,0),(0,0),14)*0.45
bg=bg*(1-sh[...,None]*np.array([1,1,1]))
img=bg*(1-canvasA[...,None])+canvasP*canvasA[...,None]
# ---------- 4. text ----------
pil=Image.fromarray(cv2.cvtColor(np.clip(img,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB))
F='/root/.fonts/Anton-Regular.ttf'; txt='PLUS LES MOYENS'
font=ImageFont.truetype(F,200)
tmp=Image.new('L',(2600,400),0); ImageDraw.Draw(tmp).text((10,10),txt,font=font,fill=255)
bb=tmp.getbbox(); tmp=tmp.crop(bb)
tw,th=1244,122
tmp=tmp.resize((tw,th),Image.LANCZOS)
blk=Image.new('RGB',(tw,th),(8,8,8))
pil.paste(blk,((W-tw)//2,14),tmp)
pil.save('/tmp/thumb/McDonalds_FR_PLUS_LES_MOYENS_1280x720.png')
print('ok')

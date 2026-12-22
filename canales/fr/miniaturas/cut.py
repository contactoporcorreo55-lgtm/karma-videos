import cv2,numpy as np
a=cv2.imread('/mnt/user-data/uploads/63f70241-image.png'); H,W=a.shape[:2]
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); h,s,v=[hsv[...,i].astype(int) for i in range(3)]
xx=np.tile(np.arange(W),(H,1)); yy=np.tile(np.arange(H)[:,None],(1,W))
gm=np.full((H,W),cv2.GC_PR_BGD,np.uint8)
label=np.array([(580,200),(948,232),(938,458),(578,428)],np.int32)
lab=np.zeros((H,W),np.uint8); cv2.fillPoly(lab,[label],1)
oldg=(h>45)&(h<85)&(s>150)
oldr=((h<8)|(h>165))&(s>140)&(xx>940)
paper=(s<95)&(v>185)&(h>=8)&(h<=30)&(lab==0)
prodish=(s>110)&~oldg&~oldr&(yy>190)
gm[prodish]=cv2.GC_PR_FGD
gm[paper]=cv2.GC_PR_BGD
gm[(yy<185)|oldg|oldr]=cv2.GC_BGD
gm[(xx<3)|(xx>W-4)|(yy>H-4)]=cv2.GC_BGD
gm[cv2.erode(lab,np.ones((9,9),np.uint8))>0]=cv2.GC_FGD
# burger core and fries box core
core=np.zeros((H,W),np.uint8)
cv2.ellipse(core,(800,600),(300,110),0,0,360,1,-1)
cv2.fillPoly(core,[np.array([(40,560),(330,470),(400,560),(150,700),(30,690)],np.int32)],1)
gm[core>0]=cv2.GC_FGD
bgd=np.zeros((1,65)); fgd=np.zeros((1,65))
cv2.grabCut(a,gm,None,bgd,fgd,6,cv2.GC_INIT_WITH_MASK)
fg=((gm==cv2.GC_FGD)|(gm==cv2.GC_PR_FGD)).astype(np.uint8)
fg[oldg|oldr]=0
n,l,st,_=cv2.connectedComponentsWithStats(fg)
keep=np.zeros_like(fg)
for i in range(1,n):
    if st[i,4]>800: keep[l==i]=1
fg=cv2.morphologyEx(keep,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
np.save('fg.npy',fg)
vis=a.copy(); vis[fg==0]=(vis[fg==0]*0.25+np.array([255,0,255])*0.75).astype(np.uint8)
cv2.imwrite('cutvis.jpg',cv2.resize(vis,(1092,614)))

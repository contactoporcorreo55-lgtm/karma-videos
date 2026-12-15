VIG=None; GR=None
def finish(fr):
    global VIG,GR
    if VIG is None:
        yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
        VIG=np.clip(1-0.42*(d-0.45).clip(0)**1.6,0,1)[...,None].astype(np.float32)
        rg=np.random.default_rng(1); GR=[rg.normal(0,6,(H,W,1)).astype(np.float32) for _ in range(6)]
    a=np.asarray(fr.convert("RGB")).astype(np.float32)
    finish.i=getattr(finish,'i',0)+1
    return np.clip(a*VIG+GR[finish.i%6],0,255).astype(np.uint8)

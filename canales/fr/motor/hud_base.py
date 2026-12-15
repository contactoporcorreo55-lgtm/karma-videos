def fnt(name,sz):
    c=glob.glob(FD+f"Montserrat-{name}.ttf") or glob.glob(f"/usr/share/fonts/**/Montserrat-{name}.ttf",recursive=True)
    return ImageFont.truetype(c[0],sz)
F_BIG=fnt("ExtraBold",96); F_CAP=fnt("Bold",22) if glob.glob(FD+"Montserrat-Bold.ttf") else fnt("ExtraBold",22); F_LT=fnt("ExtraBold",40); F_TITLE=fnt("ExtraBold",88)
_c={}
def spaced(txt,font,fill,spacing=0,glow=0,glowcol=None):
    key=(txt,id(font),fill,spacing,glow)
    if key in _c: return _c[key]
    d=ImageDraw.Draw(Image.new("RGBA",(4,4)))
    ws=[d.textlength(ch,font=font) for ch in txt]; tw=int(sum(ws)+spacing*max(0,len(txt)-1))+80; asc,desc=font.getmetrics(); th=asc+desc+80
    im=Image.new("RGBA",(tw,th),(0,0,0,0)); dr=ImageDraw.Draw(im); x=40
    for ch,w in zip(txt,ws): dr.text((x,40),ch,font=font,fill=fill); x+=w+spacing
    if glow:
        g=im.copy().filter(ImageFilter.GaussianBlur(glow)); 
        if glowcol:
            r,gg,b,a=g.split(); col=Image.new("RGBA",g.size,glowcol); col.putalpha(a.point(lambda v:min(255,int(v*1.6)))); g=col
        im=Image.alpha_composite(g,Image.alpha_composite(g,im))
    _c[key]=im; return im
def put(fr,im,cx,cy,alpha=1.0,scale=1.0,anchor="c"):
    if scale!=1: im=im.resize((max(1,int(im.width*scale)),max(1,int(im.height*scale))),Image.BICUBIC)
    if alpha<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*alpha)))
    x=int(cx-im.width/2) if anchor=="c" else int(cx-40)
    fr.alpha_composite(im,(x,int(cy-im.height/2)))
def hud_counter(fr,big,cap,a,cy=170,pop=1.0):
    put(fr,spaced(big,F_BIG,GOLD,2,glow=14,glowcol=(255,170,80,255)),960,cy,a,0.85+0.15*pop)
    put(fr,spaced(cap,F_CAP,(245,236,226,235),6),960,cy+68,a)
def hud_lower(fr,title,sub,lt):
    a=ease(lt/0.4); dx=(1-a)*-40
    d=ImageDraw.Draw(fr); 
    bar=Image.new("RGBA",(5,92),(255,195,107,int(255*a))); fr.alpha_composite(bar,(int(70+dx),912))
    put(fr,spaced(title,F_LT,(244,237,230,255),3),88+dx,940,a,anchor="l")
    put(fr,spaced(sub,F_CAP,(215,199,192,210),5),90+dx,985,a,0.8,anchor="l")
def hud_corner(fr,txt,a=1):
    im=spaced(txt,F_CAP,(255,195,107,230),5); put(fr,im,1860-im.width+40,72,a,anchor="l")
def hud_title(fr,txt,a):
    put(fr,spaced(txt,F_TITLE,(255,248,240,255),3,glow=18,glowcol=(255,220,190,200)),960,540,a,0.94+0.06*a)

# Motor HUMANO 2.0 recoloreado para Ils l'ont cherché (FR): nuit parisienne, bleu électrique + framboise.
import math, random, io, subprocess, glob, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
src=open('rig_base.py').read()
recolor=[
 ('LEG="#16152a"; HEAD="#0b0a14"; RIM="#ffb27a"; GOLD="#ffc36b"','LEG="#10132e"; HEAD="#07081a"; RIM="#8fb0ff"; GOLD="#ff3d7f"'),
 ('<stop offset="0" stop-color="#241d3a"/><stop offset=".38" stop-color="#5e4473"/><stop offset=".55" stop-color="#b06d82"/><stop offset=".64" stop-color="#eea06a"/>',
  '<stop offset="0" stop-color="#020309"/><stop offset=".38" stop-color="#0c1440"/><stop offset=".55" stop-color="#36306e"/><stop offset=".64" stop-color="#c96a96"/>'),
 ('<stop offset="0" stop-color="#120f24"/><stop offset=".6" stop-color="#33244a"/><stop offset="1" stop-color="#5a3552"/>',
  '<stop offset="0" stop-color="#010208"/><stop offset=".6" stop-color="#0a0f2e"/><stop offset="1" stop-color="#181a46"/>'),
 ('<stop offset="0" stop-color="#6a4a52"/><stop offset=".35" stop-color="#47333f"/><stop offset="1" stop-color="#211a29"/>',
  '<stop offset="0" stop-color="#262a52"/><stop offset=".35" stop-color="#151834"/><stop offset="1" stop-color="#040510"/>'),
 ('<stop offset="0" stop-color="#160f1c"/><stop offset=".7" stop-color="#3a2432"/><stop offset="1" stop-color="#4a2e38"/>',
  '<stop offset="0" stop-color="#020309"/><stop offset=".7" stop-color="#0b1030"/><stop offset="1" stop-color="#141a42"/>'),
 ('<stop offset="0" stop-color="#4a2e36"/><stop offset="1" stop-color="#170f18"/>',
  '<stop offset="0" stop-color="#151a40"/><stop offset="1" stop-color="#03040c"/>'),
 ('<stop offset="0" stop-color="#fff6dc"/><stop offset=".12" stop-color="#ffe2a8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffb070" stop-opacity=".45"/><stop offset="1" stop-color="#ff9060" stop-opacity="0"/>',
  '<stop offset="0" stop-color="#fff0f6"/><stop offset=".12" stop-color="#ffc4dc" stop-opacity=".95"/><stop offset=".35" stop-color="#ff7fb0" stop-opacity=".45"/><stop offset="1" stop-color="#b05cff" stop-opacity="0"/>'),
 ('<stop offset="0" stop-color="#ffe0a8" stop-opacity=".55"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/>',
  '<stop offset="0" stop-color="#dfe8ff" stop-opacity=".55"/><stop offset="1" stop-color="#7d9bff" stop-opacity="0"/>'),
 ('<stop offset="0" stop-color="#ff6fa3" stop-opacity=".5"/><stop offset="1" stop-color="#ff6fa3" stop-opacity="0"/>',
  '<stop offset="0" stop-color="#ff3d7f" stop-opacity=".5"/><stop offset="1" stop-color="#ff3d7f" stop-opacity="0"/>'),
 ('stop-color="#ffc58a" stop-opacity="0"/><stop offset=".5" stop-color="#ffc58a" stop-opacity=".33"/><stop offset="1" stop-color="#ffc58a"',
  'stop-color="#b9a8ff" stop-opacity="0"/><stop offset=".5" stop-color="#b9a8ff" stop-opacity=".28"/><stop offset="1" stop-color="#b9a8ff"'),
 ('<stop offset="0" stop-color="#ffe0a8" stop-opacity=".22"/><stop offset="1" stop-color="#ffe0a8" stop-opacity="0"/>',
  '<stop offset="0" stop-color="#e4ecff" stop-opacity=".22"/><stop offset="1" stop-color="#e4ecff" stop-opacity="0"/>'),
 ('stroke="#f0a35e" stroke-width="2.2"','stroke="#8fb0ff" stroke-width="2.2"'),
 ('stroke="#ffe2b0"','stroke="#dbe5ff"'),('fill="#fff1d6"','fill="#eef2ff"'),('fill="#fff6e6"','fill="#f6f8ff"'),
 ('fill="#ffe7c4"','fill="#e6ecff"'),('fill="#ffe7b8" filter','fill="#e8eeff" filter'),('fill="#2a1e1a"','fill="#151a36"'),
]
for a,b in recolor:
    assert a in src, a[:60]; src=src.replace(a,b)
exec(src)
BLEU="#3f6fff"; FRAMB="#ff3d7f"; ICE="#8fb0ff"; TXT="#f4f1ff"
F={'bebas':'/root/.fonts/BebasNeue.ttf','sorab':'/root/.fonts/Sora-Bold.ttf','sorax':'/root/.fonts/Sora-ExtraBold.ttf','sora':'/root/.fonts/Sora-SemiBold.ttf',
   'play':'/root/.fonts/PlayfairDisplay-Black.ttf','brush':'/root/.fonts/CaveatBrush.ttf'}
def fnt(n,s): return ImageFont.truetype(F[n],s)
F_BIG=fnt('bebas',150); F_CAP=fnt('sorab',22); F_LT=fnt('sorax',40); F_TITLE=fnt('bebas',140)
_c={}
def spaced(txt,font,fill,spacing=0,glow=0,glowcol=None):
    d=ImageDraw.Draw(Image.new("RGBA",(4,4)))
    ws=[d.textlength(ch,font=font) for ch in txt]; tw=int(sum(ws)+spacing*max(0,len(txt)-1))+80; asc,desc=font.getmetrics(); th=asc+desc+80
    im=Image.new("RGBA",(tw,th),(0,0,0,0)); dr=ImageDraw.Draw(im); x=40
    for ch,w in zip(txt,ws): dr.text((x,40),ch,font=font,fill=fill); x+=w+spacing
    if glow:
        g=im.copy().filter(ImageFilter.GaussianBlur(glow))
        if glowcol:
            r,gg,b,a=g.split(); col=Image.new("RGBA",g.size,glowcol); col.putalpha(a.point(lambda v:min(255,int(v*1.6)))); g=col
        im=Image.alpha_composite(g,Image.alpha_composite(g,im))
    return im
def put(fr,im,cx,cy,alpha=1.0,scale=1.0,anchor="c"):
    if scale!=1: im=im.resize((max(1,int(im.width*scale)),max(1,int(im.height*scale))),Image.BICUBIC)
    x=int(cx-im.width/2) if anchor=="c" else int(cx-40)
    fr.alpha_composite(im,(x,int(cy-im.height/2)))
def hud_counter(fr,big,cap,cy=170):
    put(fr,spaced(big,F_BIG,(255,92,150,255),3,glow=9,glowcol=(255,40,120,170)),960,cy)
    put(fr,spaced(cap,F_CAP,(236,240,255,235),7),960,cy+92)
def hud_lower(fr,title,sub):
    # étiquette: pastille framboise + barre bleue
    fr.alpha_composite(Image.new("RGBA",(6,96),(79,125,255,255)),(70,906))
    d=ImageDraw.Draw(fr); d.ellipse((60,900,82,922),fill=(255,61,127,255))
    put(fr,spaced(title,F_LT,(244,241,255,255),3),94,940,anchor="l")
    put(fr,spaced(sub,F_CAP,(170,190,255,220),6),96,986,0.8 and 1,0.8,anchor="l")
def hud_corner(fr,txt):
    im=spaced(txt,F_CAP,(143,176,255,235),6); put(fr,im,1860-im.width+40,72,anchor="l")
def hud_title(fr,txt,sub=None):
    put(fr,spaced(txt,F_TITLE,(255,255,255,255),4,glow=20,glowcol=(79,125,255,220)),960,520)
    if sub: put(fr,spaced(sub,fnt('play',54),(255,61,127,255),1),960,640)
exec(open('fin_base.py').read()) if False else None
VIG=None; GR=None
def finish(fr):
    global VIG,GR
    if VIG is None:
        yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
        VIG=np.clip(1-0.45*(d-0.45).clip(0)**1.6,0,1)[...,None].astype(np.float32)
        rg=np.random.default_rng(1); GR=[rg.normal(0,6,(H,W,1)).astype(np.float32) for _ in range(6)]
    a=np.asarray(fr.convert("RGB")).astype(np.float32); finish.i=getattr(finish,'i',0)+1
    return np.clip(a*VIG+GR[finish.i%6],0,255).astype(np.uint8)
BR=random.Random(7)
def haussmann():
    o='';x=-30
    while x<1960:
        w=BR.randint(150,230); h=BR.randint(230,330); top=640-h
        o+=f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="#0e1336"/>'
        o+=f'<path d="M{x-6},{top} L{x+w/2},{top-46} L{x+w+6},{top} Z" fill="#0a0e2c"/>'  # toit mansardé
        for r,wy in enumerate(range(top+26,630,52)):
            o+=f'<rect x="{x}" y="{wy+34}" width="{w}" height="4" fill="#2c3570"/>'  # balcons
            for wx in range(x+14,x+w-24,34):
                o+=f'<rect x="{wx}" y="{wy}" width="18" height="30" rx="2" fill="#ffd9ec" opacity="{BR.uniform(.12,.7) if BR.random()<.45 else .06:.2f}"/>'
        x+=w+BR.randint(0,6)
    return o
def bg_paris(shop=True):
    crowd=''; cols=['#2b3160','#333a6e','#262c58','#3a4278']
    for i,x in enumerate([90,240,1420,1560,1740,1860]):
        crowd+=person(x,830+BR.randint(-6,6),0.62,cols[i%4],face="neutral",hood=False,rim=False,dim=0.25,flip=BR.random()<.5)
    sh=''
    if shop:
        sh='<rect x="640" y="430" width="660" height="360" fill="#121736"/><rect x="620" y="408" width="700" height="52" fill="#0b0f2a"/>'
        sh+='<rect x="690" y="480" width="560" height="310" fill="#ffd6e8" opacity=".22" filter="url(#glow)"/>'
        sh+='<text x="970" y="446" text-anchor="middle" font-family="Sora" font-weight="800" font-size="32" fill="#ff7fb0" letter-spacing="12" filter="url(#glow)">FAST-FOOD · DRIVE</text>'
        sh+='<g transform="translate(1180 560)"><rect x="-95" y="-38" width="190" height="76" rx="10" fill="#0b0f2a" stroke="#ff3d7f" stroke-width="4"/><text x="0" y="16" text-anchor="middle" font-family="Sora" font-weight="800" font-size="40" fill="#ff8fb6">9,90 €</text></g>'
    tour='<path d="M1650,640 L1700,260 L1715,120 L1730,260 L1780,640 Z" fill="none" stroke="#3a4690" stroke-width="7" opacity=".7"/><path d="M1672,470 L1758,470 M1690,350 L1740,350" stroke="#3a4690" stroke-width="7" opacity=".7"/>'
    return f'''<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="380" cy="600" r="480" fill="url(#sun)"/>
<g filter="url(#blur40)" opacity=".5"><ellipse cx="420" cy="170" rx="420" ry="34" fill="#6a5fb8"/><ellipse cx="1350" cy="120" rx="520" ry="30" fill="#4f4a9a"/></g>
{tour}{haussmann()}{sh}<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="790" width="1920" height="290" fill="url(#ground)"/>
<rect x="0" y="782" width="1920" height="10" fill="#0a0c20" opacity=".6"/>{street_lamps().replace('#ffd9a0','#dfe6ff').replace('#1d1626','#0c1030')}<g filter="url(#blur3)">{crowd}</g>
<path d="M0,990 L1920,990" stroke="#dbe5ff" stroke-opacity=".12" stroke-width="4" stroke-dasharray="80 60"/>{parts(60)}'''
def bg_room(vals,labels,colors):
    o='<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o+='<rect x="560" y="150" width="800" height="420" rx="14" fill="#0a0d26" stroke="#4f7dff" stroke-width="5" filter="url(#glow)"/>'
    mx=max(vals)
    for i,(v,l,c) in enumerate(zip(vals,labels,colors)):
        h=300*v/mx
        o+=f'<rect x="{(960-len(vals)*85+30)+i*170}" y="{520-h}" width="110" height="{h}" rx="6" fill="{c}" opacity=".92"/><text x="{(960-len(vals)*85+85)+i*170}" y="{505-h}" text-anchor="middle" font-family="Sora" font-weight="800" font-size="30" fill="#f4f1ff">{l}</text>'
    o+=lamp(960,0,60,cone=True)+'<rect x="420" y="760" width="1080" height="26" rx="10" fill="#1a2150"/><path d="M480,786 L480,900 M1440,786 L1440,900" stroke="#070918" stroke-width="14"/>'+parts(50,.4)
    return o
def frame(bg_svg,fg_svg,hudf,blur=0,name='x'):
    bg=post_bg(rsvg(wrap(bg_svg)),blur=blur); can=bg.convert("RGBA")
    if fg_svg: can.alpha_composite(rsvg(wrap(fg_svg)))
    fr=can.resize((W,H),Image.BICUBIC); hudf(fr); Image.fromarray(finish(fr)).save(name,quality=92)

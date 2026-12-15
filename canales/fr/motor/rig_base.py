import json, math, os, sys, subprocess, glob, random, io, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1920,1080; SW,SH=2112,1188; FPS=30; SR=44100
LEG="#16152a"; HEAD="#0b0a14"; RIM="#ffb27a"; GOLD="#ffc36b"
def ease(a): a=max(0.0,min(1.0,a)); return a*a*(3-2*a)
def lerp(a,b,t): return a+(b-a)*t
DEFS='''<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="blur40"><feGaussianBlur stdDeviation="40"/></filter><filter id="blur3"><feGaussianBlur stdDeviation="2.5"/></filter><filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#241d3a"/><stop offset=".38" stop-color="#5e4473"/><stop offset=".55" stop-color="#b06d82"/><stop offset=".64" stop-color="#eea06a"/></linearGradient>
<linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120f24"/><stop offset=".6" stop-color="#33244a"/><stop offset="1" stop-color="#5a3552"/></linearGradient>
<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4a52"/><stop offset=".35" stop-color="#47333f"/><stop offset="1" stop-color="#211a29"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#160f1c"/><stop offset=".7" stop-color="#3a2432"/><stop offset="1" stop-color="#4a2e38"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2e36"/><stop offset="1" stop-color="#170f18"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fff6dc"/><stop offset=".12" stop-color="#ffe2a8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffb070" stop-opacity=".45"/><stop offset="1" stop-color="#ff9060" stop-opacity="0"/></radialGradient>
<radialGradient id="lampg"><stop offset="0" stop-color="#ffe0a8" stop-opacity=".55"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/></radialGradient>
<radialGradient id="neon"><stop offset="0" stop-color="#ff6fa3" stop-opacity=".5"/><stop offset="1" stop-color="#ff6fa3" stop-opacity="0"/></radialGradient>
<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc58a" stop-opacity="0"/><stop offset=".5" stop-color="#ffc58a" stop-opacity=".33"/><stop offset="1" stop-color="#ffc58a" stop-opacity="0"/></linearGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe0a8" stop-opacity=".22"/><stop offset="1" stop-color="#ffe0a8" stop-opacity="0"/></linearGradient>'''
def wrap(body,transparent=True):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{SH}" viewBox="0 0 1920 1080"><defs>{DEFS}</defs>{body}</svg>'
def rsvg(svgtxt):
    r=subprocess.run(["rsvg-convert"],input=svgtxt.encode(),capture_output=True,check=True)
    return Image.open(io.BytesIO(r.stdout)).convert("RGBA")
# ---------------- RIG
def person(x,y,s=1,shirt="#e8582c",phase=None,arm="down",armt=0.0,face="smile",hood=True,rim=True,dim=0.0,flip=False,blink=False,vest=None,bow=False,scarf=None):
    o=[f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})" opacity="{1-dim:.2f}">']
    bob=0
    if phase is not None: bob=-3*abs(math.cos(phase))
    o.append(f'<g transform="translate(0,{bob:.1f})">')
    hip=(0,-112)
    def foot(fx,fy,col,sole=True):
        r=f'<path d="M{fx-7:.1f},{fy-3:.1f} q8,-9 22,-2 q4,5 0,8 l-22,0 q-4,-1 0,-6z" fill="{col}"/>'
        if sole: r+=f'<path d="M{fx-7:.1f},{fy+3:.1f} l21,0" stroke="#f0a35e" stroke-width="2.2" stroke-linecap="round" opacity=".85"/>'
        return r
    if phase is None:
        for hx,kx,fx in [(-3,-2,-1),(4,6,8)]:
            o.append(f'<path d="M{hx},-112 Q{kx},-56 {fx},-4" stroke="{LEG}" stroke-width="11" stroke-linecap="round" fill="none"/>'+foot(fx,-4,LEG))
    else:
        legs=[]
        for k in (1,0):
            ph=phase+k*math.pi; t1=0.42*math.sin(ph); b=0.55*max(0,-math.cos(ph))
            kx=hip[0]+56*math.sin(t1); ky=hip[1]+56*math.cos(t1)
            t2=t1-b; fx=kx+54*math.sin(t2); fy=ky+54*math.cos(t2)
            col="#100f1f" if k==1 else LEG
            o.append(f'<path d="M0,-112 L{kx:.1f},{ky:.1f} L{fx:.1f},{fy:.1f}" stroke="{col}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'+foot(fx,fy,col,k==0))
    sh=(8,-182)
    def armpath(e,h,col=HEAD):
        return f'<path d="M{sh[0]},{sh[1]} Q{e[0]:.1f},{e[1]:.1f} {h[0]:.1f},{h[1]:.1f}" stroke="{col}" stroke-width="6.5" stroke-linecap="round" fill="none"/><circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="5" fill="{col}"/>'
    if arm=="swing" and phase is not None:
        a=-0.45*math.sin(phase+math.pi)
        e=(sh[0]+32*math.sin(a),sh[1]+32*math.cos(a)); h=(e[0]+30*math.sin(a+0.35),e[1]+30*math.cos(a+0.35))
        o.append(armpath(e,h,"#100f1f"))
    # torso
    o.append(f'<path d="M-13,-188 Q2,-194 15,-186 L17,-112 Q2,-106 -14,-111 Z" fill="{shirt}"/>')
    if vest:
        o.append(f'<path d="M-13,-188 Q-2,-192 4,-190 L8,-140 L4,-110 L-14,-111 Z" fill="{vest}"/>')
    if hood:
        o.append(f'<path d="M-13,-188 Q-24,-182 -20,-166 Q-14,-170 -9,-180 Z" fill="{shirt}"/><path d="M-13,-188 Q-24,-182 -20,-166" stroke="#000" stroke-opacity=".25" stroke-width="2" fill="none"/>')
    o.append('<path d="M-14,-150 L17,-150" stroke="#000" stroke-opacity=".10" stroke-width="3"/>')
    if scarf: o.append(f'<path d="M-12,-191 Q3,-186 17,-192 L17,-184 Q3,-178 -12,-183 Z" fill="{scarf}"/><path d="M-10,-186 Q-20,-170 -16,-150 L-8,-152 Q-11,-168 -3,-182 Z" fill="{scarf}"/>')
    if bow: o.append('<path d="M8,-190 l8,-5 l0,10 z M8,-190 l-6,-4 l0,8z" fill="#d8344a"/>')
    # near arm
    if arm=="swing" and phase is not None:
        a=-0.45*math.sin(phase)
        e=(sh[0]+32*math.sin(a),sh[1]+32*math.cos(a)); h=(e[0]+30*math.sin(a+0.35),e[1]+30*math.cos(a+0.35)); o.append(armpath(e,h))
    elif arm=="ear":
        t=ease(armt); e=(lerp(19,34,t),lerp(-152,-196,t)); h=(lerp(17,-4,t),lerp(-120,-226,t)); o.append(armpath(e,h))
    elif arm=="hold":
        o.append(armpath((26,-150),(40,-168)))
    else:
        o.append(armpath((19,-152),(17,-120)))
    o.append(f'<path d="M2,-190 L3,-200" stroke="{HEAD}" stroke-width="8"/><circle cx="4" cy="-222" r="25" fill="{HEAD}"/>')
    if rim:
        o.append(f'<path d="M-14,-205 A25,25 0 0 1 -12,-240" stroke="{RIM}" stroke-width="2.6" fill="none" opacity=".75" stroke-linecap="round"/><path d="M-13,-186 L-14,-114" stroke="{RIM}" stroke-width="2" opacity=".45"/>')
    if blink:
        o.append('<path d="M10,-225 l6,0 M19,-225 l6,0" stroke="#fff" stroke-width="2" stroke-linecap="round"/>')
    elif face in ("smile","angry","neutral","sly"):
        o.append('<circle cx="13" cy="-225" r="2.6" fill="#fff"/><circle cx="22" cy="-225" r="2.6" fill="#fff"/>')
    if face=="smile": o.append('<path d="M12,-215 Q18,-210 24,-216" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    if face=="sly": o.append('<path d="M9,-231 l9,1 M19,-231 l8,-2" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="M13,-214 Q20,-211 25,-217" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    if face=="angry": o.append('<path d="M8,-233 L17,-229 M19,-229 L27,-233" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/><path d="M13,-213 L23,-213" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>')
    o.append('</g></g>'); return ''.join(o)
def bust(cx,cy,r,shirt="#e8582c",expr="neutral",blink=False,look=0.0,rimop=.85):
    o=f'<path d="M{cx-265},1080 Q{cx-255},{cy+r*0.98} {cx},{cy+r*1.0} Q{cx+255},{cy+r*0.98} {cx+265},1080Z" fill="{shirt}"/><path d="M{cx-265},1080 Q{cx-255},{cy+r*0.98} {cx},{cy+r}" stroke="{RIM}" stroke-width="4" fill="none" opacity=".45"/><path d="M{cx-120},{cy+r*1.0} Q{cx},{cy+r*1.18} {cx+120},{cy+r*1.0}" stroke="#000" stroke-opacity=".18" stroke-width="10" fill="none"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r+6}" fill="none" stroke="{RIM}" stroke-width="7" opacity="{rimop}" filter="url(#glow)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{HEAD}"/>'
    ex=r*0.33; ey=cy-r*0.05; er=r*0.12; lx=look*r*0.08
    if blink:
        o+=f'<path d="M{cx-ex-er+lx},{ey} l{2*er},0 M{cx+ex-er+lx},{ey} l{2*er},0" stroke="#fff" stroke-width="{r*.05}" stroke-linecap="round"/>'
    else:
        o+=f'<circle cx="{cx-ex+lx}" cy="{ey}" r="{er}" fill="#fff"/><circle cx="{cx+ex+lx}" cy="{ey}" r="{er}" fill="#fff"/>'
        if expr=="smug":
            o+=f'<rect x="{cx-ex-er*1.3+lx}" y="{ey-er*1.4}" width="{er*2.6}" height="{er*1.0}" fill="{HEAD}"/><rect x="{cx+ex-er*1.3+lx}" y="{ey-er*1.4}" width="{er*2.6}" height="{er*1.05}" fill="{HEAD}"/>'
    sw=r*.065
    if expr=="neutral":
        o+=f'<path d="M{cx-ex-r*.16},{ey-r*.33} l{r*.32},0 M{cx+ex-r*.16},{ey-r*.33} l{r*.32},0" stroke="#fff" stroke-width="{sw}" stroke-linecap="round"/><path d="M{cx-r*.12},{cy+r*.38} l{r*.24},0" stroke="#fff" stroke-width="{sw*.9}" stroke-linecap="round"/>'
    elif expr=="focus":
        o+=f'<path d="M{cx-ex-r*.18},{ey-r*.36} L{cx-ex+r*.16},{ey-r*.28} M{cx+ex+r*.18},{ey-r*.36} L{cx+ex-r*.16},{ey-r*.28}" stroke="#fff" stroke-width="{sw}" stroke-linecap="round"/><path d="M{cx-r*.1},{cy+r*.38} l{r*.2},0" stroke="#fff" stroke-width="{sw*.9}" stroke-linecap="round"/>'
    elif expr=="smug":
        o+=f'<path d="M{cx-ex-r*.16},{ey-r*.26} l{r*.32},0" stroke="#fff" stroke-width="{sw}" stroke-linecap="round"/><path d="M{cx+ex-r*.18},{ey-r*.34} Q{cx+ex},{ey-r*.46} {cx+ex+r*.18},{ey-r*.38}" stroke="#fff" stroke-width="{sw}" fill="none" stroke-linecap="round"/><path d="M{cx-r*.16},{cy+r*.36} Q{cx+r*.06},{cy+r*.44} {cx+r*.2},{cy+r*.3}" stroke="#fff" stroke-width="{sw*.9}" fill="none" stroke-linecap="round"/>'
    return o
NR=random.Random(11)
def make_neural(n,cx,cy,r0,minL,maxL,targets=None):
    lines=[]
    for i in range(n):
        if targets: tx,ty=targets[i%len(targets)]; ang=math.atan2(ty-cy,tx-cx); L=math.hypot(tx-cx,ty-cy)-r0
        else: ang=NR.uniform(0,2*math.pi); L=NR.uniform(minL,maxL)
        pts=[(cx+r0*math.cos(ang),cy+r0*math.sin(ang))]; segs=NR.randint(3,5)
        for j in range(1,segs+1):
            d=r0+L*j/segs; a=ang+NR.uniform(-.22,.22)*(0 if j==segs and targets else 1)
            pts.append((cx+d*math.cos(a),cy+d*math.sin(a)))
        if targets: pts[-1]=(tx,ty)
        lines.append((pts,NR.uniform(0,.35)))
    return lines
def neural_svg(lines,g,width=2.2,dot=4):
    o='<g filter="url(#glow2)">'
    for pts,delay in lines:
        p=max(0,min(1,(g-delay)/(1-delay+1e-6)))
        if p<=0: continue
        segl=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; tot=sum(segl); want=tot*ease(p); acc=0; out=[pts[0]]
        for i,sl in enumerate(segl):
            if acc+sl>=want:
                f=(want-acc)/sl; out.append((lerp(pts[i][0],pts[i+1][0],f),lerp(pts[i][1],pts[i+1][1],f))); break
            acc+=sl; out.append(pts[i+1])
        d='M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in out)
        o+=f'<path d="{d}" stroke="#ffe2b0" stroke-width="{width}" fill="none" opacity=".9" stroke-linecap="round" stroke-linejoin="round"/>'
        for q in out[1:-1]: o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{dot*0.55}" fill="#fff1d6"/>'
        e=out[-1]; o+=f'<circle cx="{e[0]:.1f}" cy="{e[1]:.1f}" r="{dot*(1.4 if p>=1 else 1)}" fill="#fff6e6"/>'
    return o+'</g>'
# ---------------- BACKGROUNDS
BR=random.Random(4)
def parts(n,op=.5):
    return ''.join(f'<circle cx="{BR.uniform(0,1920):.0f}" cy="{BR.uniform(0,1080):.0f}" r="{BR.uniform(1,2.6):.1f}" fill="#ffe7c4" opacity="{BR.uniform(.15,op):.2f}"/>' for _ in range(n))
def skyline():
    o='';x=-20
    while x<1960:
        w=BR.randint(50,120); h=BR.randint(60,230)
        if 1120<x<1300: w,h=180,300
        o+=f'<rect x="{x}" y="{640-h}" width="{w}" height="{h}" fill="#4a3456"/>'
        for wy in range(640-h+14,632,22):
            for wx in range(x+10,x+w-10,18):
                if BR.random()<.35: o+=f'<rect x="{wx}" y="{wy}" width="7" height="9" fill="#ffcf8a" opacity="{BR.uniform(.35,.8):.2f}"/>'
        x+=w+BR.randint(0,14)
    o+='<rect x="1150" y="300" width="150" height="46" rx="6" fill="#2a1830" stroke="#ff6fa3" stroke-width="3" filter="url(#glow)"/><text x="1225" y="333" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#ff8fb8" filter="url(#glow)" letter-spacing="3">CASINO</text>'
    return o
def street_lamps():
    o=''
    for x in (120,700,1300,1880):
        o+=f'<path d="M{x},790 L{x},560 Q{x},540 {x+30},540" stroke="#1d1626" stroke-width="9" fill="none"/><ellipse cx="{x+34}" cy="545" rx="14" ry="6" fill="#ffd9a0" filter="url(#glow)"/><polygon points="{x+22},548 {x+46},548 {x+130},800 {x-60},800" fill="#ffd9a0" opacity=".06"/>'
    return o
def bg_street():
    crowd=''; cols=['#3b3450','#463a52','#34304a','#4a3d55']
    for i,x in enumerate([90,230,330,1060,1190,1600,1760,1850]):
        crowd+=person(x,830+BR.randint(-6,6),0.62,cols[i%4],face="neutral",hood=False,rim=False,dim=0.25,flip=BR.random()<.5)
    return f'''<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1250" cy="575" r="520" fill="url(#sun)"/>
<g filter="url(#blur40)" opacity=".55"><ellipse cx="420" cy="170" rx="420" ry="34" fill="#8d6a9c"/><ellipse cx="1350" cy="120" rx="520" ry="30" fill="#7e6192"/><ellipse cx="900" cy="260" rx="380" ry="22" fill="#a07a9a"/></g>
<path d="M0,640 Q300,600 620,628 T1300,610 T1920,632 L1920,660 L0,660Z" fill="#5a3f63" opacity=".8"/>{skyline()}
<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/>
<rect x="0" y="782" width="1920" height="10" fill="#2a1f2e" opacity=".6"/>{street_lamps()}<g filter="url(#blur3)">{crowd}</g>
<path d="M0,990 L1920,990" stroke="#f0c090" stroke-opacity=".12" stroke-width="4" stroke-dasharray="80 60"/>{parts(60)}'''
def lamp(x,y0=0,y1=200,cone=True,floor=1080):
    o=f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="#0e0a12" stroke-width="5"/><polygon points="{x-60},{y1+40} {x+60},{y1+40} {x+32},{y1} {x-32},{y1}" fill="#2a1e1a"/><ellipse cx="{x}" cy="{y1+40}" rx="58" ry="9" fill="#ffe7b8" filter="url(#glow)"/>'
    if cone: o+=f'<polygon points="{x-58},{y1+42} {x+58},{y1+42} {x+330},{floor} {x-330},{floor}" fill="url(#cone)"/><circle cx="{x}" cy="{y1+60}" r="190" fill="url(#lampg)"/>'
    return o
def slots(y=430):
    o=''
    for x in range(60,1920,170):
        c=BR.choice(['#ff6fa3','#ffc36b','#7fd0ff'])
        o+=f'<g transform="translate({x},{y})"><rect x="0" y="0" width="120" height="290" rx="16" fill="#26192f"/><rect x="16" y="28" width="88" height="66" rx="8" fill="{c}" opacity=".35" filter="url(#glow)"/><rect x="16" y="116" width="88" height="30" rx="5" fill="{c}" opacity=".18"/></g>'
    return o
def ptable(x,y,w=260,s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2}" y="0" width="{w}" height="12" rx="4" fill="#23855c"/><rect x="{-w/2}" y="10" width="{w}" height="12" rx="3" fill="#5a3820"/><path d="M{-w/2+30},20 L{-w/2+30},120 M{w/2-30},20 L{w/2-30},120" stroke="#1a1018" stroke-width="10"/><rect x="{-w/2+20}" y="-6" width="14" height="6" fill="#d8344a"/><rect x="{-w/2+40}" y="-10" width="14" height="10" fill="#ffc36b"/></g>'
def bg_interior(tables=True,people=True):
    o=f'<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="0" width="1920" height="60" fill="#0c080f"/>{slots(440)}<rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o+=''.join(lamp(x) for x in (330,960,1590))
    if tables:
        o+=ptable(300,790)+ptable(1520,790)
    if people:
        cols=['#3b3450','#463a52','#34304a','#4a3d55']
        for i,(x,f) in enumerate([(200,False),(410,True),(1420,False),(1640,True),(1780,False)]):
            o+=f'<g filter="url(#blur3)">'+person(x,905,0.85,cols[i%4],face="neutral",hood=False,rim=False,dim=0.3,flip=f)+'</g>'
    o+=f'<rect x="0" y="600" width="1920" height="200" fill="url(#haze)" opacity=".5"/>{parts(70,.45)}'
    return o
def bg_tables():
    o=f'<rect width="1920" height="1080" fill="url(#wall)"/>{slots(420)}<rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o+=''.join(lamp(x,0,150) for x in (220,700,1180,1660))
    o+='<g filter="url(#blur3)" opacity=".75">'+''.join(ptable(x,705,260,0.45) for x in range(40,1960,130))+'</g>'
    o+=''.join(ptable(x,800,260,0.75) for x in range(110,1960,250))
    o+='<g filter="url(#blur6)">'+''.join(ptable(x,950,260,1.25) for x in range(200,2100,480))+'</g>'
    o+=f'<rect x="0" y="580" width="1920" height="220" fill="url(#haze)" opacity=".45"/>{parts(70,.45)}'
    return o
def bg_exterior():
    wins=''.join(f'<rect x="{x}" y="{y}" width="70" height="56" rx="6" fill="#ffb347" opacity="{BR.uniform(.25,.6):.2f}"/>' for x in range(410,1520,135) if not 830<x<1090 for y in (420,520))
    palm=lambda x,f: f'<g transform="translate({x},905) scale({f},1)"><path d="M0,0 Q20,-200 -10,-420" stroke="#0b0a18" stroke-width="26" fill="none"/>'+''.join(f'<path d="M-10,-420 Q{dx*0.5},{-470+dy} {dx},{-400+dy*1.6}" stroke="#0b0a18" stroke-width="22" fill="none" stroke-linecap="round"/>' for dx,dy in [(-170,0),(170,10),(-120,-60),(130,-50),(-60,40),(80,45)])+'</g>'
    st=''.join(f'<circle cx="{BR.uniform(0,1920):.0f}" cy="{BR.uniform(0,330):.0f}" r="{BR.uniform(1,2.4):.1f}" fill="#fff" opacity="{BR.uniform(.3,.8):.2f}"/>' for _ in range(80))
    return f'''<rect width="1920" height="1080" fill="url(#nsky)"/>{st}<circle cx="960" cy="200" r="420" fill="url(#neon)"/>
<rect x="360" y="330" width="1200" height="580" fill="#22172e"/><rect x="320" y="300" width="1280" height="40" fill="#2e2040"/><rect x="320" y="338" width="1280" height="4" fill="#ffc36b" opacity=".7"/>{wins}
<rect x="690" y="140" width="540" height="150" rx="22" fill="#170d22" stroke="#ff6fa3" stroke-width="8" filter="url(#glow)"/><text x="960" y="250" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="104" fill="#ff8fb8" filter="url(#glow)" letter-spacing="8">CASINO</text>
<rect x="830" y="640" width="260" height="270" rx="10" fill="#ffc785" filter="url(#glow)"/><circle cx="960" cy="800" r="260" fill="url(#lampg)"/>
<rect x="0" y="905" width="1920" height="175" fill="#1a1426"/><polygon points="850,905 1070,905 1150,1080 770,1080" fill="#8e2236"/>{palm(170,1)}{palm(1760,-1)}
<rect x="0" y="760" width="1920" height="200" fill="url(#haze)" opacity=".35"/>{parts(50,.4)}'''
def post_bg(img,bloom=.33,blur=0):
    im=img.convert("RGB")
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
    if bloom:
        b=im.filter(ImageFilter.GaussianBlur(20)); im=ImageChops.screen(im,Image.blend(Image.new("RGB",im.size),b,bloom))
    return im
def build_bgs():
    os.makedirs("bg",exist_ok=True)
    street=rsvg(wrap(bg_street())); post_bg(street).save("bg/street.png"); post_bg(street,blur=26).save("bg/street_blur.png")
    inter=rsvg(wrap(bg_interior())); post_bg(inter).save("bg/interior.png"); post_bg(inter,blur=24).save("bg/interior_blur.png")
    inter2=rsvg(wrap(bg_interior(tables=False,people=False))); post_bg(inter2,blur=3).save("bg/dealer.png")
    post_bg(rsvg(wrap(bg_tables()))).save("bg/tables.png")
    post_bg(rsvg(wrap(bg_exterior()))).save("bg/exterior.png")

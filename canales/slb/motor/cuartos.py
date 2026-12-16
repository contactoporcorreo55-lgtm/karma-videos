# Fondos de día (HUMANO 3.0) — Se Lo Buscaron. Cuartos en perspectiva, luz suave, colores pastel. Dibujo propio, sin logos reales.
import random, math
R = random.Random(7)

GRAD = '''<linearGradient id="sky3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd2f2"/><stop offset="1" stop-color="#e6f4fb"/></linearGradient>
<linearGradient id="wallshade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".10"/><stop offset=".35" stop-color="#000" stop-opacity="0"/></linearGradient>
<linearGradient id="floorshade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".18"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
<radialGradient id="sun3"><stop offset="0" stop-color="#fff8e6" stop-opacity=".55"/><stop offset="1" stop-color="#fff8e6" stop-opacity="0"/></radialGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".0"/><stop offset=".45" stop-color="#ffffff" stop-opacity=".35"/><stop offset=".55" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'''

def shade(hexc, k):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    f = lambda v: max(0, min(255, int(v * k)))
    return f'#{f(r):02x}{f(g):02x}{f(b):02x}'

# ------------------------------------------------------------------ piezas
def window(x, y, w, h, panes=(2, 2), frame='#ffffff', city=True):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#sky3)"/>'
    o += ''.join(f'<ellipse cx="{x + R.uniform(.15,.85)*w:.0f}" cy="{y + R.uniform(.12,.4)*h:.0f}" rx="{R.uniform(30,60):.0f}" ry="{R.uniform(10,18):.0f}" fill="#fff" opacity=".85"/>' for _ in range(2))
    if city:
        bx = x
        while bx < x + w:
            bw = R.randint(30, 70); bh = R.randint(int(h * .15), int(h * .45))
            o += f'<rect x="{bx}" y="{y+h-bh}" width="{bw}" height="{bh}" fill="#b9d3e6"/>'
            bx += bw + R.randint(4, 12)
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#glass)"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{frame}" stroke-width="14"/>'
    for i in range(1, panes[0]): o += f'<line x1="{x+w*i/panes[0]}" y1="{y}" x2="{x+w*i/panes[0]}" y2="{y+h}" stroke="{frame}" stroke-width="8"/>'
    for j in range(1, panes[1]): o += f'<line x1="{x}" y1="{y+h*j/panes[1]}" x2="{x+w}" y2="{y+h*j/panes[1]}" stroke="{frame}" stroke-width="8"/>'
    o += f'<rect x="{x-14}" y="{y+h}" width="{w+28}" height="14" rx="4" fill="{shade(frame,.92)}"/>'
    return o

def door(x, y, w=150, h=330, col='#a8663a'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}"/><rect x="{x+16}" y="{y+18}" width="{w-32}" height="{h*.42}" rx="4" fill="{shade(col,.9)}"/>'
            f'<rect x="{x+16}" y="{y+h*.5}" width="{w-32}" height="{h*.42}" rx="4" fill="{shade(col,.9)}"/><circle cx="{x+w-24}" cy="{y+h*.52}" r="8" fill="#f2c24f"/>'
            f'<rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+8}" fill="none" stroke="#ffffff" stroke-width="8"/>')

def frame_pic(x, y, w, h, col):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f7f2e6" stroke="#c9a46a" stroke-width="6"/><rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" fill="{col}" opacity=".7"/>'

def plant(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-26,0 L26,0 L20,-46 L-20,-46Z" fill="#d9825b"/>'
            + ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="14" ry="34" fill="#4fa36b" transform="rotate({rot} {dx} {dy})"/>' for dx, dy, rot in ((-18, -76, -30), (0, -92, 0), (18, -76, 30), (-8, -60, -60), (10, -60, 60)))
            + '</g>')

def ceiling_lamp(x, y=0, l=90, col='#f4efe6'):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+l}" stroke="#555" stroke-width="3"/><path d="M{x-46},{y+l+36} L{x+46},{y+l+36} L{x+26},{y+l} L{x-26},{y+l}Z" fill="{col}"/>'
            f'<ellipse cx="{x}" cy="{y+l+38}" rx="44" ry="7" fill="#fff6d8"/><circle cx="{x}" cy="{y+l+60}" r="160" fill="url(#sun3)"/>')

def car_side(x, y, s=1, col='#7b4dff', flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><ellipse cx="0" cy="4" rx="150" ry="14" fill="#000" opacity=".15"/>'
            f'<path d="M-150,-20 Q-150,-62 -112,-70 L-60,-76 Q-30,-118 30,-118 Q78,-118 104,-78 L140,-70 Q156,-62 154,-22 Q150,-8 140,-8 L-140,-8 Q-150,-8 -150,-20Z" fill="{col}"/>'
            f'<path d="M-44,-78 Q-22,-108 22,-108 L26,-78Z M36,-78 L34,-108 Q70,-106 90,-78Z" fill="#cfe8f6"/>'
            f'<path d="M-150,-40 H154" stroke="{shade(col,.8)}" stroke-width="4"/><ellipse cx="146" cy="-50" rx="8" ry="6" fill="#fff3c4"/><ellipse cx="-146" cy="-48" rx="6" ry="6" fill="#ff6f6f"/>'
            f'<circle cx="-88" cy="-8" r="30" fill="#25222e"/><circle cx="-88" cy="-8" r="13" fill="#bdbac8"/><circle cx="92" cy="-8" r="30" fill="#25222e"/><circle cx="92" cy="-8" r="13" fill="#bdbac8"/></g>')

def sign_box(x, y, w, h, txt, bg='#7b4dff', fg='#ffffff', size=44):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{bg}"/>'
            f'<text x="{x+w/2}" y="{y+h/2+size*.35}" text-anchor="middle" font-family="SLB UI" font-size="{size}" fill="{fg}" letter-spacing="4">{txt}</text>')

# ------------------------------------------------------------------ cuarto genérico (pared frontal + piso en perspectiva)
def room(wall='#f1e4c8', wain='#e6d3ad', floor='#b9784a', horizon=740, ceiling=True, vp=(960, -900), planks=True, rug=None):
    o = f'<rect width="1920" height="1080" fill="{wall}"/>'
    if ceiling: o += f'<rect width="1920" height="70" fill="{shade(wall,1.04)}"/><rect y="70" width="1920" height="6" fill="{shade(wall,.9)}"/>'
    o += f'<rect width="1920" height="{horizon}" fill="url(#wallshade)"/>'
    o += f'<rect x="0" y="{horizon-170}" width="1920" height="170" fill="{wain}"/><rect x="0" y="{horizon-178}" width="1920" height="10" fill="{shade(wain,1.06)}"/>'
    o += f'<rect x="0" y="{horizon}" width="1920" height="{1080-horizon}" fill="{floor}"/>'
    if planks:
        for i in range(-30, 31):
            x0 = 960 + i * 70; x1 = vp[0] + (x0 - vp[0]) * (1080 - vp[1]) / (horizon - vp[1])
            o += f'<line x1="{x0}" y1="{horizon}" x2="{x1:.0f}" y2="1080" stroke="{shade(floor,.86)}" stroke-width="3"/>'
        y = horizon; d = 26
        while y < 1080:
            o += f'<line x1="0" y1="{y:.0f}" x2="1920" y2="{y:.0f}" stroke="{shade(floor,.9)}" stroke-width="2" opacity=".6"/>'; y += d; d *= 1.18
    o += f'<rect x="0" y="{horizon}" width="1920" height="{1080-horizon}" fill="url(#floorshade)"/>'
    o += f'<rect x="0" y="{horizon-14}" width="1920" height="14" fill="#ffffff"/>'
    if rug: o += f'<path d="M{760},{horizon+40} L{1160},{horizon+40} L{1300},{1040} L{620},{1040}Z" fill="{rug}" opacity=".9"/>'
    return o

def corridor(wall='#efe3c6', wain='#e2cfa6', floor='#a96f45', rug='#c95f4e'):
    """Pasillo en perspectiva de un punto."""
    vx, vy = 960, 430
    bx0, by0, bx1, by1 = 760, 250, 1160, 640
    o = f'<rect width="1920" height="1080" fill="{shade(wall,.96)}"/>'
    o += f'<polygon points="0,0 {bx0},{by0} {bx0},{by1} 0,1080" fill="{shade(wall,.93)}"/><polygon points="1920,0 {bx1},{by0} {bx1},{by1} 1920,1080" fill="{shade(wall,.9)}"/>'
    o += f'<polygon points="0,0 1920,0 {bx1},{by0} {bx0},{by0}" fill="{shade(wall,1.04)}"/>'
    o += f'<polygon points="0,1080 1920,1080 {bx1},{by1} {bx0},{by1}" fill="{floor}"/>'
    o += f'<polygon points="700,1080 1220,1080 {1000},{by1} {920},{by1}" fill="{rug}" opacity=".85"/>'
    o += f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" fill="{wall}"/>' + door(905, 450, 110, 190, '#eef1f4')
    for k in range(6):
        t = .18 + k * .14
        for side in (-1, 1):
            x = vx + side * (960 - (960 - (bx1 - vx)) * t) * (1 - t * .0)
            xx = (0 if side < 0 else 1920) + ((bx0 if side < 0 else bx1) - (0 if side < 0 else 1920)) * t
            yt = 0 + (by0 - 0) * t + 120 * (1 - t); yb = 1080 + (by1 - 1080) * t - 40 * (1 - t)
            if k % 2 == 0:
                o += f'<polygon points="{xx:.0f},{yt+60*(1-t):.0f} {xx + side*-(60*(1-t)+18):.0f},{yt+70*(1-t):.0f} {xx + side*-(60*(1-t)+18):.0f},{yb-10:.0f} {xx:.0f},{yb:.0f}" fill="{shade(floor,1.15)}" opacity=".8"/>'
    o += f'<polygon points="0,{820} {bx0},{by1-60} {bx0},{by1} 0,1080" fill="{wain}" opacity=".7"/><polygon points="1920,{820} {bx1},{by1-60} {bx1},{by1} 1920,1080" fill="{wain}" opacity=".6"/>'
    o += ceiling_lamp(960, 0, 120)
    return o

# ------------------------------------------------------------------ escenarios
def bg_sala():
    o = room('#f3e6c9', '#e7d4ae', '#b77a4c', rug='#c9604f')
    o += window(1180, 170, 420, 330, (3, 2)) + frame_pic(330, 230, 180, 140, '#7fb7d9') + frame_pic(560, 270, 120, 100, '#e9a3b1')
    o += f'<rect x="300" y="610" width="560" height="140" rx="30" fill="#6f8fd6"/><rect x="300" y="560" width="560" height="80" rx="30" fill="#7f9fe6"/><rect x="330" y="620" width="240" height="60" rx="16" fill="#8eaaf0"/><rect x="590" y="620" width="240" height="60" rx="16" fill="#8eaaf0"/>'
    o += plant(1700, 760, 1.3) + ceiling_lamp(760, 0, 60)
    return o

def bg_cocina():
    o = room('#f6f2ea', '#eceae4', '#d8cfc0', horizon=760, planks=False)
    o += ''.join(f'<rect x="{x}" y="120" width="180" height="200" rx="8" fill="#8fc7b5"/><rect x="{x+82}" y="200" width="16" height="40" rx="4" fill="#e8f3ef"/>' for x in (120, 320, 1400, 1600))
    o += window(560, 140, 800, 330, (4, 2), city=True)
    o += '<rect x="0" y="560" width="1920" height="200" fill="#8fc7b5"/><rect x="0" y="540" width="1920" height="30" rx="6" fill="#e9eef0"/>'
    o += ''.join(f'<rect x="{x}" y="590" width="170" height="150" rx="6" fill="#86beac"/><rect x="{x+70}" y="610" width="30" height="8" rx="4" fill="#e8f3ef"/>' for x in range(30, 1900, 190))
    o += '<rect x="700" y="480" width="110" height="60" rx="6" fill="#e2563f"/><rect x="900" y="470" width="150" height="70" rx="6" fill="#3a3a44"/>'
    o += ''.join(f'<line x1="{1150+i*40}" y1="400" x2="{1150+i*40}" y2="440" stroke="#777" stroke-width="3"/><circle cx="{1150+i*40}" cy="452" r="14" fill="{c}"/>' for i, c in enumerate(('#f2b33d', '#e2563f', '#3a3a44', '#f2b33d')))
    return o

def bg_oficina():
    o = room('#e9edf3', '#d9e0ea', '#8f9bb0', horizon=750, planks=False)
    o += window(140, 150, 520, 380, (3, 2)) + window(1260, 150, 520, 380, (3, 2))
    o += '<rect x="760" y="200" width="400" height="260" rx="8" fill="#ffffff" stroke="#c9d1de" stroke-width="6"/>'
    o += ''.join(f'<rect x="{800+i*80}" y="{420-h}" width="50" height="{h}" fill="{c}"/>' for i, (h, c) in enumerate(((60, '#9b8cff'), (110, '#7b4dff'), (160, '#5b2bb5'), (200, '#ff2d95'))))
    o += '<rect x="560" y="700" width="800" height="30" rx="8" fill="#c9a77a"/><path d="M600,730 V900 M1320,730 V900" stroke="#a8875e" stroke-width="16"/>'
    o += '<rect x="880" y="590" width="170" height="110" rx="8" fill="#2a2a34"/><rect x="890" y="600" width="150" height="88" fill="#bcd8ff"/><rect x="950" y="700" width="30" height="10" fill="#2a2a34"/>'
    o += plant(1680, 760, 1.2) + ceiling_lamp(960, 0, 40, '#ffffff')
    return o

def bg_agencia():
    """Agencia de autos seminuevos (genérica, sin logo real)."""
    o = room('#f4f6fa', '#e6eaf2', '#d4d8e2', horizon=760, planks=False)
    o += sign_box(80, 150, 520, 62, 'AUTOS SEMINUEVOS', '#7b4dff', '#ffffff', 34)
    o += ''.join(window(x, 240, 360, 380, (2, 1), frame='#e6eaf2') for x in (100, 560, 1020, 1460))
    o += ''.join(f'<line x1="{x}" y1="760" x2="{x + (x-960)*.4:.0f}" y2="1080" stroke="#c4c9d6" stroke-width="3"/>' for x in range(0, 1921, 160))
    o += car_side(560, 830, 1.15, '#ff7a59') + car_side(1380, 840, 1.15, '#4f8fe6', flip=True)
    o += '<g transform="translate(560,640)"><rect x="-70" y="-40" width="140" height="56" rx="8" fill="#ffffff" stroke="#7b4dff" stroke-width="4"/><text x="0" y="-2" text-anchor="middle" font-family="SLB Display" font-size="34" fill="#7b4dff">OFERTA</text></g>'
    return o

def bg_ventanilla():
    """Ventanilla de atención / quejas."""
    o = room('#eef0e6', '#dfe3d2', '#b7b9a6', horizon=760, planks=False)
    o += '<rect x="280" y="430" width="1360" height="330" rx="10" fill="#cfd6c0"/><rect x="260" y="410" width="1400" height="30" rx="8" fill="#e8ecdf"/>'
    o += ''.join(f'<rect x="{x}" y="180" width="380" height="230" rx="10" fill="#e8f2f7" stroke="#ffffff" stroke-width="10"/>' for x in (330, 770, 1210))
    o += '<rect x="1500" y="210" width="160" height="90" rx="8" fill="#2a2a34"/><text x="1580" y="272" text-anchor="middle" font-family="SLB Mono" font-size="44" fill="#ffb830">A-27</text>'
    o += ceiling_lamp(560, 0, 30, '#ffffff') + ceiling_lamp(1360, 0, 30, '#ffffff')
    return o

def bg_calle():
    o = '<rect width="1920" height="1080" fill="url(#sky3)"/>'
    o += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.28:.0f}" fill="#ffffff" opacity=".9"/>' for x, y, w in ((300, 140, 120), (1300, 110, 160), (1700, 200, 90)))
    xs = [(0, 380, '#e7b98f'), (380, 330, '#f2d7a0'), (710, 420, '#cfe0d2'), (1130, 360, '#f1c4c0'), (1490, 430, '#d7d1ef')]
    for x, w, c in xs:
        h = R.randint(420, 560)
        o += f'<rect x="{x}" y="{780-h}" width="{w}" height="{h}" fill="{c}"/><rect x="{x}" y="{780-h}" width="{w}" height="18" fill="{shade(c,.9)}"/>'
        for wy in range(780 - h + 50, 640, 110):
            for wx in range(x + 40, x + w - 60, 110):
                o += f'<rect x="{wx}" y="{wy}" width="64" height="72" fill="#bfdcef" stroke="#ffffff" stroke-width="6"/>'
        o += f'<rect x="{x+w/2-50}" y="660" width="100" height="120" fill="{shade(c,.7)}"/>'
    o += '<rect x="0" y="780" width="1920" height="70" fill="#d9d4cc"/><rect x="0" y="850" width="1920" height="230" fill="#6b6a73"/>'
    o += ''.join(f'<rect x="{x}" y="950" width="120" height="12" fill="#f4f4f4"/>' for x in range(40, 1920, 260))
    return o

BGS3 = {'sala': bg_sala, 'cocina': bg_cocina, 'oficina': bg_oficina, 'agencia': bg_agencia, 'ventanilla': bg_ventanilla, 'calle': bg_calle, 'pasillo': corridor}

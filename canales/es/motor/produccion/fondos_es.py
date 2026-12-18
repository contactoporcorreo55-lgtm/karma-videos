# Fondos HUMANO 2.0 para Ya Les Tocó (paleta roja). Genéricos: sin logos reales (las marcas van en el material del editor).
from engine import *
R2 = random.Random(31)

STORE_SIGN = 'POLLO FRITO'; PRODUCT = 'bucket'
def burger_svg(x, y, s=1, op=1):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><path d="M-70,-60 Q-70,-130 0,-130 Q70,-130 70,-60Z" fill="#E9A23B" stroke="#141414" stroke-width="5"/>'
            '<path d="M-74,-56 H74 L70,-42 H-70Z" fill="#5BC44F"/><path d="M-72,-42 H72 L66,-30 H-66Z" fill="#FFC21A"/><rect x="-72" y="-32" width="144" height="22" rx="10" fill="#6B3420"/>'
            '<path d="M-70,-8 H70 Q70,0 56,0 H-56 Q-70,0 -70,-8Z" fill="#E9A23B" stroke="#141414" stroke-width="5"/></g>')
def pizza_svg(x, y, s=1, op=1):
    """Pizza entera genérica vista en 3/4 (sin logo)."""
    o = f'<g transform="translate({x},{y-40*s}) scale({s},{s*.62})" opacity="{op}"><circle r="92" fill="#C9822E" stroke="#141414" stroke-width="6"/><circle r="76" fill="#F2B23A"/><circle r="76" fill="#E04A2A" opacity=".35"/>'
    o += ''.join(f'<circle cx="{dx}" cy="{dy}" r="13" fill="#B3202A" stroke="#141414" stroke-width="3"/>' for dx, dy in ((-34, -28), (26, -40), (40, 18), (-12, 30), (-46, 16), (6, -6)))
    o += '<path d="M0,0 L0,-76 M0,0 L66,38 M0,0 L-66,38" stroke="#8a5a1e" stroke-width="3" opacity=".6"/></g>'
    return o
def roof_house(x, y, w=520, s=1, lit=True, op=1, sign_txt='PIZZERÍA'):
    """Restaurante familiar de techo rojo inclinado (arquitectura genérica, sin logotipo)."""
    h = 190; o = f'<g transform="translate({x},{y}) scale({s})" opacity="{op}">'
    o += f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" fill="#2a1418" stroke="#141414" stroke-width="5"/>'
    for i in range(4):
        wx = -w/2 + 40 + i * (w - 80) / 4
        o += f'<path d="M{wx+10},{-h+50} h{(w-80)/4-20} v90 h{-((w-80)/4-20)}z" fill="{"#ffcf8a" if lit else "#3a2a2a"}" opacity="{.75 if lit else .6}"/><path d="M{wx+10},{-h+50} q{((w-80)/4-20)/2},-34 {(w-80)/4-20},0" fill="{"#ffcf8a" if lit else "#3a2a2a"}" opacity="{.75 if lit else .6}"/>'
    o += f'<path d="M{-w/2-50},{-h} L{-w/2+70},{-h-150} L{w/2-70},{-h-150} L{w/2+50},{-h}Z" fill="#E3202F" stroke="#141414" stroke-width="6"/>'
    o += f'<path d="M{-w/2+70},{-h-150} L{-w/2+110},{-h-190} L{w/2-110},{-h-190} L{w/2-70},{-h-150}Z" fill="#B3121F" stroke="#141414" stroke-width="6"/>'
    o += ''.join(f'<path d="M{-w/2-50+k*((w+100)/9)},{-h} L{-w/2+70+k*((w-140)/9)},{-h-150}" stroke="#B3121F" stroke-width="5"/>' for k in range(1, 9))
    if sign_txt: o += f'<rect x="-120" y="{-h+8}" width="240" height="40" rx="6" fill="#14070a"/><text x="0" y="{-h+38}" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="30" fill="#fff1e0" letter-spacing="5">{sign_txt}</text>'
    return o + '</g>'
def bucket(x, y, s=1, op=1):
    """Producto genérico del video (cubeta de pollo / hamburguesa / pizza), sin logo."""
    if PRODUCT == 'burger': return burger_svg(x, y, s, op)
    if PRODUCT == 'pizza': return pizza_svg(x, y, s, op)
    o = f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><path d="M-60,-120 L60,-120 L45,0 L-45,0Z" fill="#fff1e0"/>'
    for i in range(5):
        xa = -60 + i * 24; xb = -45 + i * 18
        o += f'<path d="M{xa},-120 L{xa+12},-120 L{xb+9},0 L{xb},0Z" fill="#e3202f"/>'
    o += '<ellipse cx="0" cy="-120" rx="62" ry="10" fill="#f6e7cf"/>'
    o += ''.join(f'<ellipse cx="{dx}" cy="{-128+dy}" rx="20" ry="13" fill="#c98a3a"/>' for dx, dy in ((-30, 0), (0, -10), (28, -2), (-12, -16), (16, -20)))
    return o + '</g>'

def sign(x, y, w, h, txt, col='#ffcb2e', size=40, glow=True, op=1):
    return (f'<g opacity="{op}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#14070a" stroke="{col}" stroke-width="5" {"filter=\"url(#glow)\"" if glow else ""}/>'
            f'<text x="{x+w/2}" y="{y+h/2+size*.36}" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="{size}" fill="{col}" letter-spacing="6">{txt}</text></g>')

def city(col='#3a141c', win='#ffd9c0', base=640, seed=0):
    r = random.Random(seed); o = ''; x = -20
    while x < 1960:
        w = r.randint(70, 150); h = r.randint(80, 240)
        o += f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{col}"/>'
        for wy in range(base - h + 14, base - 8, 24):
            for wx in range(x + 10, x + w - 10, 20):
                if r.random() < .3: o += f'<rect x="{wx}" y="{wy}" width="8" height="10" fill="{win}" opacity="{r.uniform(.3,.75):.2f}"/>'
        x += w + r.randint(0, 10)
    return o

def crowd(n_xs=(90, 230, 1380, 1520, 1700, 1840), y=830, s=.62):
    return ''.join(person(x, y + R2.randint(-6, 6), s, GREYS[i % 4], face="neutral", hood=False, rim=False, dim=0.25, flip=R2.random() < .5) for i, x in enumerate(n_xs))

def car(x, y, s=1, col='#2a1a1e', lights=True, flip=False):
    sx = -s if flip else s
    o = (f'<g transform="translate({x},{y}) scale({sx},{s})"><path d="M-110,-20 L-100,-60 Q-90,-75 -60,-78 L20,-80 Q50,-80 70,-60 L105,-48 Q118,-44 118,-28 L118,-8 L-110,-8Z" fill="{col}"/>'
         f'<path d="M-70,-62 L-50,-74 L10,-75 L38,-60Z" fill="#ffd2c8" opacity=".25"/><circle cx="-62" cy="-6" r="20" fill="#0a0405"/><circle cx="72" cy="-6" r="20" fill="#0a0405"/>')
    if lights: o += '<ellipse cx="114" cy="-36" rx="8" ry="6" fill="#fff4d8" filter="url(#glow)"/><polygon points="118,-38 420,-80 420,20 118,-30" fill="#fff4d8" opacity=".07"/>'
    return o + '</g>'

def bg_street(store=True, rent=False, bucket_sign=True):
    o = f'''<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1250" cy="575" r="520" fill="url(#sun)"/>
<g filter="url(#blur40)" opacity=".55"><ellipse cx="420" cy="170" rx="420" ry="34" fill="#7a2a36"/><ellipse cx="1350" cy="120" rx="520" ry="30" fill="#6a2230"/></g>{city(seed=1)}
<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/>'''
    if store:
        o += '<rect x="620" y="430" width="680" height="360" fill="#1c0a0e"/><rect x="600" y="410" width="720" height="46" fill="#120407"/>'
        o += '<rect x="660" y="480" width="600" height="310" fill="#ffb0a0" opacity=".10"/><rect x="660" y="480" width="600" height="310" fill="#160609" opacity=".6"/>'
        o += sign(760, 310, 400, 84, STORE_SIGN, '#ffcb2e', 52, op=.9 if not rent else .45)
        if bucket_sign and not rent: o += bucket(1240, 400, .6)
        if rent: o += '<g transform="rotate(-6 1180 470)"><rect x="1010" y="430" width="340" height="86" fill="#f6e7cf"/><text x="1180" y="490" text-anchor="middle" font-family="YLT Display" font-size="56" fill="#c4142a">SE RENTA</text></g>'
        else: o += ''.join(bucket(720 + i * 120, 760, .5) for i in range(5))
    o += street_lamps() + f'<g filter="url(#blur3)">{crowd()}</g>'
    o += '<path d="M0,990 L1920,990" stroke="#ffd2c8" stroke-opacity=".10" stroke-width="4" stroke-dasharray="80 60"/>' + parts(60)
    return o

def bg_highway():
    """Gasolinera junto a la carretera, años 30 (Córbin, Kentáki)."""
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="420" cy="600" r="520" fill="url(#sun)"/>'
    o += '<path d="M0,640 Q400,560 800,610 T1920,600 L1920,660 L0,660Z" fill="#2a0f14"/>'
    for x in range(1250, 1960, 90):
        o += f'<path d="M{x},640 l40,-150 l40,150z" fill="#1e0a0e"/>'
    o += '<rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/><polygon points="760,640 1160,640 1920,1080 0,1080" fill="#1a0a0d"/>'
    o += '<path d="M960,650 L960,1080" stroke="#ffcb2e" stroke-width="10" stroke-dasharray="60 50" opacity=".7"/>'
    # gasolinera
    o += '<rect x="180" y="420" width="420" height="230" fill="#3a1a1e"/><path d="M160,420 L390,330 L620,420Z" fill="#2a0f14"/><rect x="250" y="500" width="120" height="150" fill="#ffd9c0" opacity=".35" filter="url(#glow)"/>'
    o += sign(260, 350, 260, 56, 'CAFÉ · GAS', '#ffcb2e', 32)
    for x in (430, 520):
        o += f'<rect x="{x}" y="540" width="44" height="110" rx="10" fill="#c4142a"/><circle cx="{x+22}" cy="530" r="20" fill="#fff1e0" opacity=".85"/>'
    o += '<line x1="700" y1="650" x2="700" y2="380" stroke="#1e0a0e" stroke-width="8"/><rect x="640" y="330" width="120" height="70" fill="#f6e7cf"/><text x="700" y="377" text-anchor="middle" font-family="YLT Display" font-size="34" fill="#c4142a">GAS</text>'
    return o + parts(50, .4)

def bg_office(chart=None, title=''):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += '<rect x="560" y="150" width="800" height="420" rx="14" fill="#14070a" stroke="#ff3448" stroke-width="5" filter="url(#glow)"/>'
    if title: o += f'<text x="960" y="215" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="40" fill="#ffb3ba" letter-spacing="6">{title}</text>'
    if chart:
        n = len(chart); bw = 560 / n; mx = max(v for _, v, _ in chart)
        for i, (lab, v, c) in enumerate(chart):
            h = 260 * v / mx; x = 650 + i * (bw + 20 * (4 / n))
            o += f'<rect x="{x}" y="{520-h}" width="{bw*0.8}" height="{h}" rx="6" fill="{c}" opacity=".92"/><text x="{x+bw*0.4}" y="{505-h}" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="32" fill="#fff1e0">{lab}</text>'
    o += lamp(960, 0, 60, cone=True)
    o += '<rect x="420" y="760" width="1080" height="26" rx="10" fill="#2a1418"/><path d="M480,786 L480,900 M1440,786 L1440,900" stroke="#120709" stroke-width="14"/>'
    o += '<rect x="120" y="200" width="300" height="420" rx="8" fill="#1a0a0d"/><rect x="140" y="220" width="260" height="380" fill="#2a0f14"/><path d="M140,410 h260 M270,220 v380" stroke="#1a0a0d" stroke-width="8"/>'
    return o + parts(50, .4)

def bg_drive():
    """Carril de autoservicio con fila de autos."""
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>' + city(col='#2a0f14', seed=4, base=600)
    o += '<rect x="0" y="600" width="1920" height="480" fill="url(#ground)"/>'
    o += '<rect x="1350" y="360" width="520" height="300" fill="#1c0a0e"/><rect x="1330" y="340" width="560" height="36" fill="#120407"/><rect x="1380" y="470" width="120" height="90" fill="#ffd9c0" opacity=".45" filter="url(#glow)"/>'
    o += sign(1470, 260, 300, 70, 'AUTOSERVICIO', '#1CB5A6', 38)
    o += '<path d="M0,860 Q900,840 1400,700" stroke="#ffcb2e" stroke-width="6" stroke-dasharray="40 30" fill="none" opacity=".6"/>'
    o += ''.join(car(x, 820 - i * 18, .95 - i * .06, ['#2a1a1e', '#3a2328', '#43282e', '#331f24', '#4a2d33'][i % 5]) for i, x in enumerate((1180, 930, 690, 450, 210)))
    return o + street_lamps() + parts(60, .4)

def bg_kitchen():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += ''.join(lamp(x, 0, 90) for x in (480, 1440))
    o += '<rect x="300" y="520" width="1320" height="220" rx="10" fill="#2a1418"/><rect x="300" y="500" width="1320" height="30" fill="#3a1a1e"/>'
    for i, x in enumerate((380, 700, 1020, 1340)):
        o += f'<rect x="{x}" y="420" width="200" height="110" rx="8" fill="#1a0a0d" stroke="#5a2a32" stroke-width="4"/><rect x="{x+16}" y="436" width="168" height="40" fill="#c98a3a" opacity=".55"/>'
        o += f'<g filter="url(#blur6)" opacity=".35"><ellipse cx="{x+100}" cy="380" rx="70" ry="26" fill="#ffd2c8"/></g>'
    o += sign(780, 200, 360, 80, 'COCINA', '#ff3448', 44)
    return o + parts(40, .35)

def bg_court():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="360" y="420" width="1200" height="260" rx="10" fill="#3a2a1e"/><rect x="340" y="400" width="1240" height="30" rx="8" fill="#4a3626"/>'
    o += sign(700, 160, 520, 150, 'TRIBUNAL', '#ff3448', 70)
    o += lamp(560, 0, 80) + lamp(1360, 0, 80)
    return o + parts(40, .35)

def bg_home():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="1240" y="160" width="420" height="360" rx="8" fill="#1a0a0d"/><rect x="1260" y="180" width="380" height="320" fill="#2a0f14"/><path d="M1450,180 v320 M1260,340 h380" stroke="#1a0a0d" stroke-width="10"/>'
    o += ''.join(f'<circle cx="{1270+R2.uniform(0,360):.0f}" cy="{190+R2.uniform(0,300):.0f}" r="2" fill="#fff" opacity=".7"/>' for _ in range(40))
    o += '<rect x="560" y="760" width="800" height="24" rx="8" fill="#5a3a26"/><path d="M600,784 v120 M1320,784 v120" stroke="#3a2418" stroke-width="16"/>' + bucket(960, 760, .9)
    o += lamp(960, 0, 80) + parts(40, .35)
    return o

def bg_china():
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>' + city(col='#2a0f14', win='#ffcb2e', seed=7, base=660)
    for i, x in enumerate(range(80, 1900, 260)):
        h = 70 + (i % 3) * 20
        o += f'<rect x="{x}" y="{330 + (i%2)*60}" width="{60}" height="{h*2}" rx="6" fill="#14070a" stroke="{["#ff3448","#ffcb2e","#1CB5A6"][i%3]}" stroke-width="4" filter="url(#glow)" opacity=".8"/>'
    o += ''.join(f'<g transform="translate({x},{250})"><path d="M0,0 l0,40" stroke="#1e0a0e" stroke-width="3"/><ellipse cx="0" cy="62" rx="22" ry="26" fill="#ff3448" filter="url(#glow)"/></g>' for x in range(150, 1900, 330))
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="660" width="1920" height="420" fill="url(#ground)"/>'
    o += f'<g filter="url(#blur3)">{crowd((120, 300, 520, 1300, 1500, 1720, 1860))}</g>' + parts(70, .45)
    return o

def bg_counter():
    """Interior de restaurante: mostrador, menú iluminado."""
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="260" y="150" width="1400" height="230" rx="10" fill="#14070a"/>'
    for i in range(4):
        o += f'<rect x="{290+i*345}" y="175" width="320" height="180" rx="8" fill="#2a0f14" stroke="#ffcb2e" stroke-width="3" opacity=".9"/>' + bucket(450 + i * 345, 330, .55)
    o += '<rect x="200" y="560" width="1520" height="180" rx="8" fill="#2a1418"/><rect x="200" y="540" width="1520" height="30" fill="#c4142a"/>'
    o += ''.join(lamp(x, 0, 60, cone=False) for x in (500, 960, 1420)) + parts(40, .35)
    return o

def bg_stage():
    o = '<rect width="1920" height="1080" fill="#120709"/><circle cx="960" cy="600" r="700" fill="#2a0a12" opacity=".8" filter="url(#blur40)"/>'
    for x in (260, 1660):
        o += f'<rect x="{x-45}" y="0" width="90" height="28" rx="6" fill="#2a1a1c"/><ellipse cx="{x}" cy="34" rx="58" ry="8" fill="#fff0e6" filter="url(#glow)"/><polygon points="{x-56},36 {x+56},36 {x+330},1080 {x-330},1080" fill="url(#cone)"/><circle cx="{x}" cy="60" r="190" fill="url(#lampg)"/>'
    return o + parts(60, .4)

def bg_roof(closed=False, night=False):
    """Calle con el clásico restaurante de techo rojo (comedor familiar)."""
    o = f'''<rect width="1920" height="1080" fill="url(#{'nsky' if night else 'sky'})"/><circle cx="1350" cy="560" r="520" fill="url(#sun)" opacity="{.4 if night else 1}"/>{city(seed=3, base=600)}
<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/>'''
    o += roof_house(960, 760, 620, 1.0, lit=not closed, sign_txt='CERRADO' if closed else 'PIZZERÍA')
    if closed: o += '<g transform="rotate(-6 1300 640)"><rect x="1180" y="600" width="260" height="70" fill="#f6e7cf"/><text x="1310" y="650" text-anchor="middle" font-family="YLT Display" font-size="46" fill="#c4142a">SE RENTA</text></g>'
    o += '<rect x="1320" y="700" width="520" height="12" fill="#ffd2c8" opacity=".12"/>' + car(1560, 800, .9, '#3a141c', lights=False) + street_lamps()
    o += '<path d="M0,990 L1920,990" stroke="#ffd2c8" stroke-opacity=".10" stroke-width="4" stroke-dasharray="80 60"/>' + parts(50)
    return o
def bg_dining():
    """Comedor familiar: mesas con manteles a cuadros, jarras y vasos rojos, lámparas colgantes."""
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    for x in (250, 960, 1670):
        o += lamp(x, 0, 70, cone=False)
    o += ''.join(f'<rect x="{x}" y="180" width="200" height="150" rx="10" fill="#2a0f14" stroke="#ffcf8a" stroke-opacity=".35" stroke-width="4"/><rect x="{x+14}" y="194" width="172" height="122" fill="#ffcf8a" opacity=".10"/>' for x in (140, 520, 1200, 1580))
    for cx in (330, 960, 1590):
        o += f'<g transform="translate({cx},790) scale(1.12)"><path d="M-230,0 L230,0 L250,60 L-250,60Z" fill="#fff1e0" stroke="#141414" stroke-width="4"/>'
        o += ''.join(f'<path d="M{-230+i*46},0 l{46},0 l4,60 l-50,0z" fill="#E3202F" opacity="{.85 if i%2==0 else 0}"/>' for i in range(10))
        o += '<path d="M-250,60 v12 h500 v-12" fill="#c4142a"/>'
        o += '<path d="M-150,-70 h50 l-6,70 h-38z" fill="#E3202F" stroke="#141414" stroke-width="3"/><path d="M110,-70 h50 l-6,70 h-38z" fill="#E3202F" stroke="#141414" stroke-width="3"/>'
        o += '<path d="M-30,-90 h60 v90 h-60z" fill="#3a1a12" opacity=".85" stroke="#141414" stroke-width="3"/><path d="M30,-70 q26,4 22,34 l-22,0" fill="none" stroke="#141414" stroke-width="5"/>'
        o += pizza_svg(-10 if cx != 960 else 0, 16, .55) + '</g>'
    return o + parts(40, .35)
def bg_delivery():
    """Local pequeño de reparto: mostrador con hornos y motos estacionadas afuera."""
    o = f'''<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="600" cy="560" r="480" fill="url(#sun)"/>{city(seed=9, base=600)}
<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/>'''
    o += '<rect x="700" y="430" width="520" height="290" fill="#1c0a0e" stroke="#141414" stroke-width="5"/><rect x="740" y="480" width="440" height="200" fill="#ffb0a0" opacity=".14"/>'
    o += ''.join(f'<rect x="{x}" y="520" width="120" height="90" rx="10" fill="#3a1a1e" stroke="#ff8a3a" stroke-width="4"/><rect x="{x+15}" y="545" width="90" height="40" fill="#ff8a3a" opacity=".55"/>' for x in (770, 1030))
    o += sign(780, 350, 360, 70, 'REPARTO', '#ffcb2e', 40)
    for x in (420, 1420, 1600):
        o += f'<g transform="translate({x},820)"><circle cx="-60" cy="0" r="34" fill="#0a0405"/><circle cx="70" cy="0" r="34" fill="#0a0405"/><path d="M-60,0 L-10,-70 H50 L70,0" stroke="#3a1a1e" stroke-width="14" fill="none"/><rect x="-80" y="-120" width="90" height="70" rx="8" fill="#E3202F" stroke="#141414" stroke-width="4"/></g>'
    return o + street_lamps() + parts(50)

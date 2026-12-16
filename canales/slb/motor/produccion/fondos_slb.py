# Fondos HUMANO 2.0 para Se Lo Buscaron (paleta ultravioleta). Genéricos: sin logos reales (las marcas van en el material del editor).
from engine import *
R2 = random.Random(31)

def bucket(x, y, s=1, op=1):
    """Cubeta de pollo genérica (rayas rojas y blancas, sin logo)."""
    o = f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><path d="M-60,-120 L60,-120 L45,0 L-45,0Z" fill="#f5eeff"/>'
    for i in range(5):
        xa = -60 + i * 24; xb = -45 + i * 18
        o += f'<path d="M{xa},-120 L{xa+12},-120 L{xb+9},0 L{xb},0Z" fill="#d61f7f"/>'
    o += '<ellipse cx="0" cy="-120" rx="62" ry="10" fill="#f6e7cf"/>'
    o += ''.join(f'<ellipse cx="{dx}" cy="{-128+dy}" rx="20" ry="13" fill="#c98a3a"/>' for dx, dy in ((-30, 0), (0, -10), (28, -2), (-12, -16), (16, -20)))
    return o + '</g>'

def sign(x, y, w, h, txt, col='#ffb830', size=40, glow=True, op=1):
    return (f'<g opacity="{op}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#120b24" stroke="{col}" stroke-width="5" {"filter=\"url(#glow)\"" if glow else ""}/>'
            f'<text x="{x+w/2}" y="{y+h/2+size*.36}" text-anchor="middle" font-family="SLB UI" font-size="{size}" fill="{col}" letter-spacing="6">{txt}</text></g>')

def city(col='#2a1a48', win='#ffd9c0', base=640, seed=0):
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

def car(x, y, s=1, col='#1e1a2e', lights=True, flip=False):
    sx = -s if flip else s
    o = (f'<g transform="translate({x},{y}) scale({sx},{s})"><path d="M-110,-20 L-100,-60 Q-90,-75 -60,-78 L20,-80 Q50,-80 70,-60 L105,-48 Q118,-44 118,-28 L118,-8 L-110,-8Z" fill="{col}"/>'
         f'<path d="M-70,-62 L-50,-74 L10,-75 L38,-60Z" fill="#e6d6ff" opacity=".25"/><circle cx="-62" cy="-6" r="20" fill="#0a0405"/><circle cx="72" cy="-6" r="20" fill="#0a0405"/>')
    if lights: o += '<ellipse cx="114" cy="-36" rx="8" ry="6" fill="#fff4d8" filter="url(#glow)"/><polygon points="118,-38 420,-80 420,20 118,-30" fill="#fff4d8" opacity=".07"/>'
    return o + '</g>'

def bg_street(store=True, rent=False, bucket_sign=True):
    o = f'''<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1250" cy="575" r="520" fill="url(#sun)"/>
<g filter="url(#blur40)" opacity=".55"><ellipse cx="420" cy="170" rx="420" ry="34" fill="#4a2a7a"/><ellipse cx="1350" cy="120" rx="520" ry="30" fill="#3e2468"/></g>{city(seed=1)}
<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/>'''
    if store:
        o += '<rect x="620" y="430" width="680" height="360" fill="#140c26"/><rect x="600" y="410" width="720" height="46" fill="#0c0818"/>'
        o += '<rect x="660" y="480" width="600" height="310" fill="#d9c2ff" opacity=".10"/><rect x="660" y="480" width="600" height="310" fill="#0c0818" opacity=".6"/>'
        o += sign(760, 310, 400, 84, 'SEMINUEVOS', '#ffb830', 52, op=.9 if not rent else .45)
        pass
        if rent: o += '<g transform="rotate(-6 1180 470)"><rect x="1010" y="430" width="340" height="86" fill="#f6e7cf"/><text x="1180" y="490" text-anchor="middle" font-family="SLB Display" font-size="56" fill="#d61f7f">SE RENTA</text></g>'
        else: o += ''.join(car(760 + i * 200, 780, .6, ['#3e1c84', '#5b2bb5', '#2a1a48', '#4a2a7a'][i % 4], lights=False) for i in range(4))
    o += street_lamps() + f'<g filter="url(#blur3)">{crowd()}</g>'
    o += '<path d="M0,990 L1920,990" stroke="#e6d6ff" stroke-opacity=".10" stroke-width="4" stroke-dasharray="80 60"/>' + parts(60)
    return o

def bg_highway():
    """Gasolinera junto a la carretera, años 30 (Córbin, Kentáki)."""
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="420" cy="600" r="520" fill="url(#sun)"/>'
    o += '<path d="M0,640 Q400,560 800,610 T1920,600 L1920,660 L0,660Z" fill="#1a1230"/>'
    for x in range(1250, 1960, 90):
        o += f'<path d="M{x},640 l40,-150 l40,150z" fill="#120c20"/>'
    o += '<rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/><polygon points="760,640 1160,640 1920,1080 0,1080" fill="#100a1e"/>'
    o += '<path d="M960,650 L960,1080" stroke="#ffb830" stroke-width="10" stroke-dasharray="60 50" opacity=".7"/>'
    # gasolinera
    o += '<rect x="180" y="420" width="420" height="230" fill="#241a40"/><path d="M160,420 L390,330 L620,420Z" fill="#1a1230"/><rect x="250" y="500" width="120" height="150" fill="#ffd9c0" opacity=".35" filter="url(#glow)"/>'
    o += sign(260, 350, 260, 56, 'CAFÉ · GAS', '#ffb830', 32)
    for x in (430, 520):
        o += f'<rect x="{x}" y="540" width="44" height="110" rx="10" fill="#d61f7f"/><circle cx="{x+22}" cy="530" r="20" fill="#f5eeff" opacity=".85"/>'
    o += '<line x1="700" y1="650" x2="700" y2="380" stroke="#120c20" stroke-width="8"/><rect x="640" y="330" width="120" height="70" fill="#f6e7cf"/><text x="700" y="377" text-anchor="middle" font-family="SLB Display" font-size="34" fill="#d61f7f">GAS</text>'
    return o + parts(50, .4)

def bg_office(chart=None, title=''):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += '<rect x="560" y="150" width="800" height="420" rx="14" fill="#120b24" stroke="#a646ff" stroke-width="5" filter="url(#glow)"/>'
    if title: o += f'<text x="960" y="215" text-anchor="middle" font-family="SLB UI" font-size="40" fill="#d7b6ff" letter-spacing="6">{title}</text>'
    if chart:
        n = len(chart); bw = 560 / n; mx = max(v for _, v, _ in chart)
        for i, (lab, v, c) in enumerate(chart):
            h = 260 * v / mx; x = 650 + i * (bw + 20 * (4 / n))
            o += f'<rect x="{x}" y="{520-h}" width="{bw*0.8}" height="{h}" rx="6" fill="{c}" opacity=".92"/><text x="{x+bw*0.4}" y="{505-h}" text-anchor="middle" font-family="SLB UI" font-size="32" fill="#f5eeff">{lab}</text>'
    o += lamp(960, 0, 60, cone=True)
    o += '<rect x="420" y="760" width="1080" height="26" rx="10" fill="#1c1434"/><path d="M480,786 L480,900 M1440,786 L1440,900" stroke="#0b0716" stroke-width="14"/>'
    o += '<rect x="120" y="200" width="300" height="420" rx="8" fill="#100a1e"/><rect x="140" y="220" width="260" height="380" fill="#1a1230"/><path d="M140,410 h260 M270,220 v380" stroke="#100a1e" stroke-width="8"/>'
    return o + parts(50, .4)

def bg_drive():
    """Carril de autoservicio con fila de autos."""
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>' + city(col='#1a1230', seed=4, base=600)
    o += '<rect x="0" y="600" width="1920" height="480" fill="url(#ground)"/>'
    o += '<rect x="1350" y="360" width="520" height="300" fill="#140c26"/><rect x="1330" y="340" width="560" height="36" fill="#0c0818"/><rect x="1380" y="470" width="120" height="90" fill="#ffd9c0" opacity=".45" filter="url(#glow)"/>'
    o += sign(1470, 260, 300, 70, 'AUTOSERVICIO', '#2ce5c3', 38)
    o += '<path d="M0,860 Q900,840 1400,700" stroke="#ffb830" stroke-width="6" stroke-dasharray="40 30" fill="none" opacity=".6"/>'
    o += ''.join(car(x, 820 - i * 18, .95 - i * .06, ['#1e1a2e', '#2c2540', '#352c4a', '#28223a', '#3a3150'][i % 5]) for i, x in enumerate((1180, 930, 690, 450, 210)))
    return o + street_lamps() + parts(60, .4)

def bg_kitchen():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += ''.join(lamp(x, 0, 90) for x in (480, 1440))
    o += '<rect x="300" y="520" width="1320" height="220" rx="10" fill="#1c1434"/><rect x="300" y="500" width="1320" height="30" fill="#241a40"/>'
    for i, x in enumerate((380, 700, 1020, 1340)):
        o += f'<rect x="{x}" y="420" width="200" height="110" rx="8" fill="#100a1e" stroke="#3a2a60" stroke-width="4"/><rect x="{x+16}" y="436" width="168" height="40" fill="#c98a3a" opacity=".55"/>'
        o += f'<g filter="url(#blur6)" opacity=".35"><ellipse cx="{x+100}" cy="380" rx="70" ry="26" fill="#e6d6ff"/></g>'
    o += sign(780, 200, 360, 80, 'COCINA', '#a646ff', 44)
    return o + parts(40, .35)

def bg_court():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="360" y="420" width="1200" height="260" rx="10" fill="#3a2a1e"/><rect x="340" y="400" width="1240" height="30" rx="8" fill="#4a3626"/>'
    o += sign(700, 160, 520, 150, 'TRIBUNAL', '#a646ff', 70)
    o += lamp(560, 0, 80) + lamp(1360, 0, 80)
    return o + parts(40, .35)

def bg_home():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="1240" y="160" width="420" height="360" rx="8" fill="#100a1e"/><rect x="1260" y="180" width="380" height="320" fill="#1a1230"/><path d="M1450,180 v320 M1260,340 h380" stroke="#100a1e" stroke-width="10"/>'
    o += ''.join(f'<circle cx="{1270+R2.uniform(0,360):.0f}" cy="{190+R2.uniform(0,300):.0f}" r="2" fill="#fff" opacity=".7"/>' for _ in range(40))
    o += '<rect x="560" y="760" width="800" height="24" rx="8" fill="#5a3a26"/><path d="M600,784 v120 M1320,784 v120" stroke="#3a2418" stroke-width="16"/>'
    o += lamp(960, 0, 80) + parts(40, .35)
    return o

def bg_china():
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>' + city(col='#1a1230', win='#ffb830', seed=7, base=660)
    for i, x in enumerate(range(80, 1900, 260)):
        h = 70 + (i % 3) * 20
        o += f'<rect x="{x}" y="{330 + (i%2)*60}" width="{60}" height="{h*2}" rx="6" fill="#120b24" stroke="{["#a646ff","#ffb830","#2ce5c3"][i%3]}" stroke-width="4" filter="url(#glow)" opacity=".8"/>'
    o += ''.join(f'<g transform="translate({x},{250})"><path d="M0,0 l0,40" stroke="#120c20" stroke-width="3"/><ellipse cx="0" cy="62" rx="22" ry="26" fill="#a646ff" filter="url(#glow)"/></g>' for x in range(150, 1900, 330))
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="660" width="1920" height="420" fill="url(#ground)"/>'
    o += f'<g filter="url(#blur3)">{crowd((120, 300, 520, 1300, 1500, 1720, 1860))}</g>' + parts(70, .45)
    return o

def bg_counter():
    """Interior de restaurante: mostrador, menú iluminado."""
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="260" y="150" width="1400" height="230" rx="10" fill="#120b24"/>'
    for i in range(4):
        o += f'<rect x="{290+i*345}" y="175" width="320" height="180" rx="8" fill="#1a1230" stroke="#ffb830" stroke-width="3" opacity=".9"/>' + f'<rect x="{340+i*345}" y="215" width="220" height="18" rx="6" fill="#cbb8ec" opacity=".6"/><rect x="{340+i*345}" y="255" width="150" height="18" rx="6" fill="#cbb8ec" opacity=".4"/><text x="{450+i*345}" y="330" text-anchor="middle" font-family="SLB Display" font-size="54" fill="#ffb830">$</text>'
    o += '<rect x="200" y="560" width="1520" height="180" rx="8" fill="#1c1434"/><rect x="200" y="540" width="1520" height="30" fill="#d61f7f"/>'
    o += ''.join(lamp(x, 0, 60, cone=False) for x in (500, 960, 1420)) + parts(40, .35)
    return o

def bg_stage():
    """Sala de interrogatorio: un solo foco colgante al centro (identidad Se Lo Buscaron)."""
    o = '<rect width="1920" height="1080" fill="#0b0716"/><circle cx="960" cy="640" r="720" fill="#1e1238" opacity=".85" filter="url(#blur40)"/>'
    o += '<rect x="0" y="790" width="1920" height="290" fill="#0d0820"/><path d="M0,790 H1920" stroke="#2a1a48" stroke-width="3"/>'
    o += lamp(960, 0, 34, cone=True)
    return o + parts(60, .4)

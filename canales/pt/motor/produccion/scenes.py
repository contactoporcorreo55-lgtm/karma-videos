# Biblioteca de cenas Bem Feito (fundos, objetos e fábricas de planos)
from engine import *
import json as _json
MAPS = _json.load(open(os.path.join(HERE, 'maps.json')))
R = random.Random(21)

# ------------------------------------------------------------------ objetos SVG
def ybox(x, y, s=1, op=1):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><rect x="0" y="0" width="120" height="70" rx="6" fill="#f2c230"/>'
            f'<rect x="0" y="0" width="120" height="12" fill="#ffd95a"/><rect x="18" y="24" width="84" height="28" rx="4" fill="#6b3a1e"/>'
            f'<circle cx="40" cy="38" r="8" fill="#a0612f"/><circle cx="60" cy="38" r="8" fill="#a0612f"/><circle cx="80" cy="38" r="8" fill="#a0612f"/></g>')
def bombom(x, y, s=1, col='#8a4a22', wrap='#f2c230'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46,-10 l-26,-18 l6,28 l-6,28 l26,-18z M46,-10 l26,-18 l-6,28 l6,28 l-26,-18z" fill="{wrap}"/>'
            f'<ellipse cx="0" cy="0" rx="48" ry="34" fill="{wrap}"/><ellipse cx="0" cy="0" rx="34" ry="24" fill="{col}" opacity=".9"/></g>')
def cacau_pod(x, y, s=1, rot=0, col='#d98b2b'):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="26" ry="52" fill="{col}"/>'
            f'<path d="M-10,-48 Q-14,0 -10,48 M10,-48 Q14,0 10,48 M0,-52 L0,52" stroke="#000" stroke-opacity=".18" stroke-width="3" fill="none"/></g>')
def egg(x, y, s=1, col='#7a3b8f', bow='#f2c230'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-70 C40,-70 52,-10 52,20 C52,55 28,74 0,74 C-28,74 -52,55 -52,20 C-52,-10 -40,-70 0,-70z" fill="{col}"/>'
            f'<path d="M-52,10 L52,10" stroke="{bow}" stroke-width="10"/><circle cx="0" cy="10" r="10" fill="{bow}"/></g>')
def bubble(x, y, text, w=None, size=46, fill='#f2fff8', col='#06100f', tail='left'):
    w = w or max(160, int(len(text) * size * 0.74) + 70); h = int(size * 1.9)
    tx = x + 40 if tail == 'left' else x + w - 40
    return (f'<g filter="url(#glow2)" opacity=".0"></g><g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{fill}"/>'
            f'<path d="M{tx},{y+h-2} l{18 if tail=="left" else -18},34 l12,-34z" fill="{fill}"/>'
            f'<text x="{x+w/2}" y="{y+h*0.66}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{size}" fill="{col}">{text}</text></g>')
def thought(x, y, text, size=42):
    w = max(200, int(len(text) * size * 0.74) + 90); h = int(size * 2.0)
    return (f'<g><ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="#eafff3"/><circle cx="{x+40}" cy="{y+h+18}" r="14" fill="#eafff3"/><circle cx="{x+18}" cy="{y+h+46}" r="8" fill="#eafff3"/>'
            f'<text x="{x+w/2}" y="{y+h*0.64}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{size}" fill="#06100f">{text}</text></g>')
def qmark(x, y, s=1, col='#e6ff3c'):
    return f'<text x="{x}" y="{y}" font-family="Anton" font-size="{int(140*s)}" fill="{col}" filter="url(#glow)">?</text>'
def sweat(x, y): return f'<path d="M{x},{y} q-14,26 0,38 q14,-12 0,-38z" fill="#9fe7ff" stroke="#06100f" stroke-width="2"/>'
def tray(): return '<g><rect x="6" y="-176" width="58" height="10" rx="3" fill="#8a5a2e"/><circle cx="18" cy="-182" r="5" fill="#ff8fb8"/><circle cx="32" cy="-182" r="5" fill="#9dffd0"/><circle cx="46" cy="-182" r="5" fill="#ffd95a"/></g>'
def held_box(s=0.42): return f'<g transform="translate(22,-190) scale({s})">' + ybox(0, 0, 1) + '</g>'
def tophat(): return '<rect x="-18" y="-262" width="44" height="12" rx="2" fill="#1a1a1a"/><rect x="-10" y="-296" width="28" height="36" rx="3" fill="#1a1a1a"/>'
def glasses(): return '<path d="M8,-226 h12 M22,-226 h10" stroke="#7dffc4" stroke-width="2.5"/>'
def tie(col='#ff4f5e'): return f'<path d="M2,-186 l4,0 l3,26 l-5,6 l-5,-6z" fill="{col}"/>'
def blindfold(): return '<rect x="-21" y="-232" width="50" height="9" rx="3" fill="#e6ff3c"/>'

# ------------------------------------------------------------------ fundos HUMANO
def bg_street(night=True, pharmacy=True):
    crowd = ''
    for i, x in enumerate([90, 230, 1380, 1520, 1700, 1840]):
        crowd += person(x, 830 + R.randint(-6, 6), 0.62, GREYS[i % 4], face="neutral", hood=False, rim=False, dim=0.25, flip=R.random() < .5)
    bld = ''; x = -20
    while x < 1960:
        w = R.randint(80, 160); h = R.randint(90, 240)
        bld += f'<rect x="{x}" y="{640-h}" width="{w}" height="{h}" fill="#1d3a33"/>'
        for wy in range(640 - h + 16, 630, 26):
            for wx in range(x + 12, x + w - 12, 22):
                if R.random() < .3: bld += f'<rect x="{wx}" y="{wy}" width="9" height="11" fill="#f4f0b0" opacity="{R.uniform(.3,.75):.2f}"/>'
        x += w + R.randint(0, 10)
    ph = ''
    if pharmacy:
        ph = '<rect x="620" y="420" width="700" height="370" fill="#13241f"/><rect x="600" y="400" width="740" height="50" fill="#0c1a17"/>'
        ph += '<rect x="680" y="470" width="580" height="320" fill="#d9ffe9" opacity=".22" filter="url(#glow)"/><rect x="700" y="490" width="540" height="300" fill="#e8fff1" opacity=".18"/>'
        ph += ''.join(ybox(720 + i * 130, 700 - r * 76, 1) for r in range(2) for i in range(4))
        ph += '<text x="1000" y="438" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#9dffd0" letter-spacing="10" filter="url(#glow)">FARMÁCIA</text>'
        ph += '<g transform="translate(1380,360) scale(.8)" filter="url(#glow)"><rect x="-22" y="-60" width="44" height="120" rx="6" fill="#3dffb0"/><rect x="-60" y="-22" width="120" height="44" rx="6" fill="#3dffb0"/></g><circle cx="1380" cy="360" r="260" fill="url(#neon)"/>'
        # luzes de natal
        ph += ''.join(f'<circle cx="{620+i*24}" cy="{452+6*math.sin(i)}" r="5" fill="{["#ff4f5e","#e6ff3c","#3dffb0"][i%3]}" filter="url(#glow)"/>' for i in range(30))
    sky = 'url(#nsky)' if night else 'url(#sky)'
    return f'''<rect width="1920" height="1080" fill="{sky}"/><circle cx="420" cy="590" r="500" fill="url(#sun)" opacity="{.35 if night else 1}"/>
<g filter="url(#blur40)" opacity=".5"><ellipse cx="420" cy="170" rx="420" ry="34" fill="#5d9a86"/><ellipse cx="1350" cy="120" rx="520" ry="30" fill="#4f8a78"/></g>
{bld}{ph}<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="790" width="1920" height="290" fill="url(#ground)"/>
<rect x="0" y="782" width="1920" height="10" fill="#0e1a16" opacity=".6"/>{street_lamps()}<g filter="url(#blur3)">{crowd}</g>
<path d="M0,990 L1920,990" stroke="#d8ffe8" stroke-opacity=".12" stroke-width="4" stroke-dasharray="80 60"/>{parts(60)}'''

def shelves(rows=(150, 300, 450), eggs=False):
    o = ''
    for r, y in enumerate(rows):
        o += f'<rect x="0" y="{y+90}" width="1920" height="14" fill="#2b4a3f"/>'
        for x in range(20, 1920, 96):
            c = R.choice(['#f2c230', '#f2c230', '#5fb3a1', '#d9e7d2', '#e8705f'])
            o += f'<rect x="{x}" y="{y+18}" width="78" height="72" rx="5" fill="{c}" opacity=".55"/>'
    if eggs:
        for x in range(40, 1920, 120):
            o += f'<line x1="{x}" y1="0" x2="{x}" y2="{90+R.randint(0,40)}" stroke="#0b1513" stroke-width="3"/>' + egg(x, 160 + R.randint(0, 40), .8, R.choice(['#7a3b8f', '#c0392b', '#2b6cb0', '#d4a017', '#2fd690']))
    return o

def bg_pharm(table=True, people=True, price=True, eggs=False):
    o = f'<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="0" width="1920" height="60" fill="#050b0a"/>{shelves(eggs=eggs)}<rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += ''.join(lamp(x, 0, 120) for x in (330, 960, 1590))
    if table:
        o += '<rect x="1240" y="770" width="560" height="18" rx="6" fill="#3dffb0" opacity=".9"/><rect x="1260" y="786" width="520" height="140" fill="#1a2b26"/>'
        o += ''.join(ybox(1270 + i * 125 + r * 62, 700 - r * 72, 1) for r in range(3) for i in range(4 - r))
        o += ''.join(f'<circle cx="{1250+i*26}" cy="{770}" r="5" fill="{["#ff4f5e","#e6ff3c","#3dffb0"][i%3]}" filter="url(#glow)"/>' for i in range(21))
    if price:
        o += '<g transform="translate(1530 470)"><rect x="-110" y="-34" width="220" height="68" rx="10" fill="#0b1513" stroke="#ff4f5e" stroke-width="4"/><text x="0" y="16" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#ff7a85">R$ 22,99</text></g>'
    if people:
        for i, (x, f) in enumerate([(160, False), (360, True), (1880, True)]):
            o += '<g filter="url(#blur3)">' + person(x, 905, 0.85, GREYS[i % 3], face="neutral", hood=False, rim=False, dim=0.3, flip=f) + '</g>'
    o += f'<rect x="0" y="600" width="1920" height="200" fill="url(#haze)" opacity=".5"/>{parts(70,.45)}'
    return o

def bg_room(chart=None, title=''):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += '<rect x="560" y="150" width="800" height="420" rx="14" fill="#0b1513" stroke="#3dffb0" stroke-width="5" filter="url(#glow)"/>'
    if title: o += f'<text x="960" y="215" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#9dffd0" letter-spacing="6">{title}</text>'
    if chart:
        n = len(chart); bw = 560 / n
        mx = max(v for _, v, _ in chart)
        for i, (lab, v, c) in enumerate(chart):
            h = 260 * v / mx; x = 650 + i * (bw + 20 * (4 / n))
            o += f'<rect x="{x}" y="{520-h}" width="{bw*0.8}" height="{h}" rx="6" fill="{c}" opacity=".92"/><text x="{x+bw*0.4}" y="{505-h}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#eafff3">{lab}</text>'
    o += lamp(960, 0, 60, cone=True)
    o += '<rect x="420" y="760" width="1080" height="26" rx="10" fill="#1d332c"/><path d="M480,786 L480,900 M1440,786 L1440,900" stroke="#0a1412" stroke-width="14"/>'
    o += '<rect x="120" y="200" width="300" height="420" rx="8" fill="#0e1c18"/><rect x="140" y="220" width="260" height="380" fill="#16302a"/><path d="M140,410 h260 M270,220 v380" stroke="#0e1c18" stroke-width="8"/>'
    o += parts(50, .4)
    return o

def bg_oldtown():
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1500" cy="560" r="480" fill="url(#sun)"/>'
    # morro com convento
    o += '<path d="M1050,640 Q1250,300 1420,320 Q1600,330 1760,640Z" fill="#1d3a33"/><rect x="1360" y="268" width="120" height="60" fill="#2a4a40"/><rect x="1395" y="228" width="40" height="50" fill="#2a4a40"/><path d="M1395,228 l20,-26 l20,26z" fill="#2a4a40"/>'
    # casario colonial
    x = 0
    while x < 1100:
        w = R.randint(110, 170); h = R.randint(120, 180); c = R.choice(['#cfe3c8', '#b9d8c2', '#e3e6c0', '#a8cdb8'])
        o += f'<rect x="{x}" y="{640-h}" width="{w}" height="{h}" fill="{c}" opacity=".55"/><path d="M{x-6},{640-h} L{x+w/2},{640-h-46} L{x+w+6},{640-h}z" fill="#7a4a3a" opacity=".7"/>'
        for wx in range(x + 20, x + w - 30, 46): o += f'<rect x="{wx}" y="{640-h+40}" width="26" height="40" fill="#2a3a34" opacity=".7"/>'
        x += w + 8
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/>'
    o += '<path d="M0,900 L1920,880 M0,930 L1920,910" stroke="#9a8a6a" stroke-width="5" opacity=".6"/>'  # trilhos do bonde
    o += '<path d="M0,560 L1920,540" stroke="#0a1412" stroke-width="2"/>'  # fio do bonde
    # bonde
    o += ('<g transform="translate(1180,700)"><rect x="0" y="0" width="420" height="180" rx="18" fill="#3a6b55"/><rect x="0" y="0" width="420" height="30" rx="12" fill="#2a4a40"/>'
          + ''.join(f'<rect x="{20+i*80}" y="44" width="60" height="60" rx="6" fill="#eaffd0" opacity=".45"/>' for i in range(5)) +
          '<circle cx="80" cy="184" r="22" fill="#111"/><circle cx="340" cy="184" r="22" fill="#111"/><path d="M200,0 L240,-150" stroke="#111" stroke-width="5"/><text x="210" y="148" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" fill="#eafff3">VILA VELHA</text></g>')
    o += parts(60, .4)
    return o

def bg_factory(night=False):
    sky = 'url(#nsky)' if night else 'url(#sky)'
    o = f'<rect width="1920" height="1080" fill="{sky}"/><circle cx="380" cy="560" r="460" fill="url(#sun)" opacity="{.4 if night else 1}"/>'
    o += '<path d="M1300,640 Q1480,330 1640,340 Q1800,350 1920,560 L1920,640Z" fill="#163029"/><rect x="1560" y="290" width="110" height="56" fill="#22423a"/><path d="M1590,290 l25,-30 l25,30z" fill="#22423a"/>'
    o += '<rect x="300" y="330" width="1100" height="330" fill="#1b3530"/><rect x="280" y="300" width="1140" height="40" fill="#0f221e"/>'
    for cx in (420, 560): o += f'<rect x="{cx}" y="150" width="50" height="180" fill="#132a24"/><g filter="url(#blur6)" opacity=".5"><ellipse cx="{cx+25}" cy="120" rx="60" ry="30" fill="#cfe8dc"/><ellipse cx="{cx+55}" cy="80" rx="70" ry="30" fill="#cfe8dc"/></g>'
    for wy in (380, 470, 560):
        for wx in range(330, 1380, 70): o += f'<rect x="{wx}" y="{wy}" width="46" height="50" rx="4" fill="#f4f0b0" opacity="{R.uniform(.35,.8):.2f}"/>'
    o += '<rect x="700" y="250" width="520" height="70" rx="10" fill="#0b1513" stroke="#e6ff3c" stroke-width="4" filter="url(#glow)"/><text x="960" y="300" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#f2ff9a" letter-spacing="8">FÁBRICA · 1929</text>'
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="660" width="1920" height="420" fill="url(#ground)"/><rect x="0" y="652" width="1920" height="10" fill="#0e1a16"/>'
    o += street_lamps() + parts(60, .45)
    return o

def bg_home():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="1240" y="160" width="420" height="360" rx="8" fill="#0a1a2a"/><rect x="1260" y="180" width="380" height="320" fill="#0d2530"/><path d="M1450,180 v320 M1260,340 h380" stroke="#0a1a2a" stroke-width="10"/>'
    o += ''.join(f'<circle cx="{1270+R.uniform(0,360):.0f}" cy="{190+R.uniform(0,300):.0f}" r="2" fill="#fff" opacity=".7"/>' for _ in range(40))
    # sofá + TV
    o += '<rect x="140" y="560" width="520" height="180" rx="40" fill="#1c3a33"/><rect x="110" y="520" width="580" height="90" rx="40" fill="#24483f"/>'
    o += '<rect x="250" y="250" width="300" height="190" rx="12" fill="#0b1513" stroke="#3DFFB0" stroke-width="5" filter="url(#glow)"/><rect x="390" y="440" width="20" height="60" fill="#0b1513"/>'
    # mesa
    o += '<rect x="620" y="760" width="700" height="24" rx="8" fill="#5a3a26"/><path d="M660,784 v120 M1280,784 v120" stroke="#3a2418" stroke-width="16"/>' + '<g transform="translate(960,700) scale(.35)"><path d="M-70,-100 L70,-100 Q80,0 70,100 L-70,100 Q-80,0 -70,-100z" fill="#e8452c"/><path d="M0,-30 L34,30 L-34,30z" fill="#f0a23a"/></g>'
    o += lamp(960, 0, 80) + parts(40, .35)
    return o

def bg_brasilia():
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="960" cy="600" r="520" fill="url(#sun)"/>'
    o += '<rect x="880" y="250" width="70" height="380" fill="#173a33"/><rect x="970" y="250" width="70" height="380" fill="#173a33"/><rect x="940" y="330" width="40" height="18" fill="#173a33"/>'
    o += '<rect x="500" y="600" width="920" height="40" fill="#1b4038"/><path d="M620,600 a110,70 0 0 1 220,0z" fill="#1d443c"/><path d="M1080,600 a110,70 0 0 0 220,0z" fill="#1d443c"/>'
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/>' + parts(60, .4)
    return o

def bg_cacao():
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1400" cy="520" r="520" fill="url(#sun)"/><rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/>'
    o += '<rect x="0" y="700" width="1920" height="380" fill="url(#ground)"/>'
    for i, x in enumerate(range(-40, 2000, 230)):
        s = 1.0 + (i % 2) * .15
        o += f'<g transform="translate({x},{720}) scale({s})"><path d="M0,0 Q10,-200 -6,-330" stroke="#1a120c" stroke-width="22" fill="none"/>'
        o += ''.join(f'<ellipse cx="{R.uniform(-130,130):.0f}" cy="{-330+R.uniform(-90,60):.0f}" rx="{R.uniform(70,120):.0f}" ry="{R.uniform(40,70):.0f}" fill="{R.choice(["#14372c","#1a4535","#0f2e24"])}"/>' for _ in range(6))
        o += ''.join(cacau_pod(R.uniform(-10, 10), -R.uniform(90, 250), .8, R.uniform(-15, 15), R.choice(['#d98b2b', '#c46a1e', '#e0b040'])) for _ in range(3)) + '</g>'
    return o + parts(70, .45)

def bg_lab():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>' + ''.join(lamp(x, 0, 100) for x in (480, 1440))
    for x in (260, 860, 1460):
        o += f'<rect x="{x}" y="760" width="300" height="20" rx="6" fill="#1d332c"/><path d="M{x+30},780 v110 M{x+270},780 v110" stroke="#0a1412" stroke-width="12"/>'
        o += ''.join(bombom(x + 70 + j * 80, 742, .45, wrap=['#ff4f5e', '#e6ff3c', '#3dffb0'][j]) for j in range(3))
    o += '<text x="960" y="200" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#9dffd0" letter-spacing="10">TESTE ÀS CEGAS</text>'
    return o + parts(40, .35)

def bg_court():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="360" y="420" width="1200" height="260" rx="10" fill="#3a2a1e"/><rect x="340" y="400" width="1240" height="30" rx="8" fill="#4a3626"/>'
    o += '<rect x="760" y="160" width="400" height="160" rx="12" fill="#0b1513" stroke="#3dffb0" stroke-width="4" filter="url(#glow)"/><text x="960" y="265" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="78" fill="#9dffd0" letter-spacing="14">CADE</text>'
    o += lamp(560, 0, 80) + lamp(1360, 0, 80)
    return o + parts(40, .35)

def bg_store():
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="300" cy="560" r="460" fill="url(#sun)"/>'
    o += '<rect x="900" y="260" width="900" height="460" fill="#1b3530"/><rect x="880" y="230" width="940" height="44" fill="#0f221e"/>'
    o += '<rect x="1040" y="420" width="220" height="300" fill="#e8fff1" opacity=".3" filter="url(#glow)"/><text x="1350" y="330" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#f2ff9a" letter-spacing="6">LOJA DA FÁBRICA</text>'
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="720" width="1920" height="360" fill="url(#ground)"/>'
    return o + parts(60, .45)

def bg_super():
    return bg_pharm(table=False, people=True, price=False, eggs=True)

def bg_stage():
    o = '<rect width="1920" height="1080" fill="#071812"/><circle cx="960" cy="600" r="700" fill="#0d2a22" opacity=".8" filter="url(#blur40)"/>'
    for x in (260, 1660):
        o += f'<rect x="{x-45}" y="0" width="90" height="28" rx="6" fill="#1d2b26"/><ellipse cx="{x}" cy="34" rx="58" ry="8" fill="#eaffdc" filter="url(#glow)"/><polygon points="{x-56},36 {x+56},36 {x+330},1080 {x-330},1080" fill="url(#cone)"/><circle cx="{x}" cy="60" r="190" fill="url(#lampg)"/>'
    return o + parts(60, .4)

# ------------------------------------------------------------------ plates de textura
def plate_tex(name, svg_body='', dark=1.0):
    base = texture(name).copy()
    if dark != 1.0: base = cv2.convertScaleAbs(base, alpha=dark)
    if svg_body:
        lay = svg_layer(svg_body)
        if lay: blend(base, lay['img'], lay['x'], lay['y'])
    return base

# ------------------------------------------------------------------ fábricas de planos
def L(svg, t_in=0.0, anim='fade', dur=0.35, t_out=None):
    return Layer(svg_layer(svg), t_in, anim, dur, t_out=t_out)

CAMS = [(1.0, 1.08, (.5, .5), (.52, .48)), (1.08, 1.0, (.48, .52), (.5, .5)), (1.04, 1.1, (.45, .5), (.55, .5)),
        (1.1, 1.04, (.56, .5), (.46, .5)), (1.0, 1.06, (.5, .55), (.5, .45)), (1.12, 1.18, (.5, .5), (.5, .5))]
_ci = [0]
def cam():
    _ci[0] += 1; return CAMS[_ci[0] % len(CAMS)]

_plates = {}
def P(key, fn, *a, amt=.33, blur=0, **k):
    kk = (key, a, tuple(sorted(k.items())), amt, blur)
    if kk not in _plates: _plates[kk] = plate_from_svg(fn(*a, **k), amt, blur)
    return _plates[kk]

BGS = {'street': (bg_street, {}), 'street_day': (bg_street, {'night': False}), 'pharm': (bg_pharm, {}), 'room': (bg_room, {}), 'old': (bg_oldtown, {}),
       'factory': (bg_factory, {}), 'factory_n': (bg_factory, {'night': True}), 'home': (bg_home, {}), 'bsb': (bg_brasilia, {}), 'cacao': (bg_cacao, {}),
       'lab': (bg_lab, {}), 'court': (bg_court, {}), 'store': (bg_store, {}), 'super': (bg_super, {}), 'stage': (bg_stage, {})}
def bgplate(name, blur=0):
    fn, kw = BGS[name]
    return P(name, fn, blur=blur, **kw)

def scene(t0, t1, bg, actors=(), svg=(), hud=None, camv=None, flash=False, blur=0, name=''):
    """Cena HUMANO: fundo + atores (Walker/Stander) + camadas SVG [(svg,t_in,anim)] + HUD."""
    lays = []
    for a in actors: lays.append(a)
    for item in svg:
        s, ti, an = (item + (0, 'pop'))[:3] if isinstance(item, tuple) else (item, 0, 'pop')
        lays.append(L(s, ti, an))
    return Shot(t0, t1, bgplate(bg, blur), lays, cam=camv or cam(), hud=hud, flash=flash, name=name)

def closeup(t0, t1, bg='pharm', expr='focus', shirt=GREEN, neural=False, hud=None, svg=(), flash=False, look=0.0, name=''):
    plate = bgplate(bg, blur=24)
    lays = []
    neu = make_neural(14, 960, 560, 300, 180, 520) if neural else None
    cache = {}
    def f(img, lt, dur):
        bl = (lt % 2.7) < 0.12
        g = min(1.0, max(0, (lt - 0.2) / 1.4)) if neural else 0
        gi = int(g * 12)
        key = (bl, gi, round(look * min(1, lt / 1.0), 1))
        if key not in cache:
            body = bust(960, 600, 290, shirt, expr, blink=bl, look=key[2]) + (neural_svg(neu, gi / 12, 3.2, 6) if neural and gi else '')
            cache[key] = svg_layer(body)
        t = cache[key]; bob = 4 * math.sin(lt * 2)
        blend(img, t['img'], t['x'], t['y'] + bob)
    lays.append(Fn(f))
    for item in svg:
        s, ti, an = (item + (0, 'pop'))[:3] if isinstance(item, tuple) else (item, 0, 'pop')
        lays.append(L(s, ti, an))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .48)), hud=hud, flash=flash, name=name)

def paper(t0, t1, kicker, title, items=(), flash=True, name=''):
    body = (f'<text x="960" y="250" text-anchor="middle" font-family="Anton" font-size="96" fill="#1f2a25">{kicker}</text>')
    plate = plate_tex('papel')
    lays = [L(body, 0.1, 'stamp', .3),
            L(f'<text x="960" y="380" text-anchor="middle" font-family="Anton" font-size="110" fill="#0b6b47">{title}</text>', .55, 'up', .4)]
    for s, ti in items: lays.append(L(s, ti, 'pop'))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.07, (.5, .48), (.5, .5)), flash=flash, name=name)

def film(t0, t1, big, sub='', tl='', tr='', flash=True, name=''):
    plate = plate_tex('filme')
    lays = [L(f'<text x="960" y="650" text-anchor="middle" font-family="Anton" font-size="{400 if len(big)<=8 else 300}" fill="#f4f7f3" filter="url(#glow)">{big}</text>', .15, 'stamp', .35)]
    if sub: lays.append(L(f'<text x="960" y="800" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="44" letter-spacing="10" fill="#cfe9dc">{sub}</text>', .6, 'up'))
    if tl: lays.append(L(f'<text x="150" y="140" font-family="Montserrat" font-weight="700" font-size="34" letter-spacing="3" fill="#e8fff2">▶ {tl}</text>', 0, 'fade'))
    if tr: lays.append(L(f'<text x="1770" y="140" text-anchor="end" font-family="Montserrat" font-weight="700" font-size="34" letter-spacing="3" fill="#e8fff2">{tr}</text>', 0, 'fade'))
    def glitch(img, lt, dur):
        if int(lt * 30) % 37 < 2:
            y = int((lt * 977) % 1100); img[y:y + 6] = np.roll(img[y:y + 6], 30, axis=1)
    lays.append(Fn(glitch))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)

ICONS = {
    'bar': '<path d="M54 20 H190 q8 22 26 18 q14 20 24 26 V256 q0 14 -14 14 H54 q-14 0 -14 -14 V34 q0 -14 14 -14 z"/><path d="M40 70h200M40 120h200M40 170h200M40 220h200M106 20v250M174 20v250"/>',
    'scale': '<path d="M140 30 V250 M60 250 H220 M40 80 H240"/><path d="M40 80 L10 160 H70 Z M240 80 L210 160 H270 Z"/>',
    'heart': '<path d="M140 250 C20 160 20 60 80 50 C115 44 135 70 140 90 C145 70 165 44 200 50 C260 60 260 160 140 250Z"/>',
    'tag': '<path d="M30 140 L140 30 H250 V140 L140 250 Z"/><circle cx="205" cy="75" r="16"/>',
    'law': '<path d="M60 250 H220 M80 250 V110 M120 250 V110 M160 250 V110 M200 250 V110 M50 110 H230 L140 40 Z"/>',
    'box': '<rect x="30" y="80" width="220" height="140" rx="10"/><path d="M30 120 H250 M90 150 h100"/>',
    'egg': '<path d="M140 30 C210 30 230 140 230 180 C230 230 190 260 140 260 C90 260 50 230 50 180 C50 140 70 30 140 30Z"/><path d="M55 170 H225"/>',
    'down': '<path d="M40 60 L120 150 L170 110 L250 220"/><path d="M200 220 H250 V170"/>',
    'up': '<path d="M40 230 L120 140 L170 180 L250 70"/><path d="M200 70 H250 V120"/>',
    'cacao': '<ellipse cx="140" cy="145" rx="70" ry="115"/><path d="M110 40 Q100 145 110 250 M170 40 Q180 145 170 250"/>',
}
def neon(t0, t1, icon, l1, l2, col2=MENTA, flash=False, name=''):
    plate = plate_tex('mapa', dark=.6)
    ic = f'<g transform="translate(260,250) scale(2)" fill="none" stroke="#3dffb0" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)">{ICONS[icon]}</g>'
    lays = [L(ic, .05, 'wipe', .7),
            L(f'<text x="900" y="430" font-family="DM Serif Display" font-size="{min(104, int(960/(max(1,len(l1))*0.47)))}" fill="#f6fff9">{l1}</text>', .35, 'up', .4),
            L(f'<text x="900" y="580" font-family="DM Serif Display" font-size="{min(104, int(960/(max(1,len(l2))*0.47)))}" fill="{col2}">{l2}</text>', .9, 'up', .4)]
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.52, .5)), flash=flash, name=name)

def datacard(t0, t1, kicker, big, label, source, bigcol=CORAL, flash=False, name=''):
    plate = plate_tex('mapa')
    panel = (f'<rect x="560" y="210" width="800" height="640" rx="26" fill="#06161299" stroke="#3dffb0" stroke-width="3" filter="url(#glow)"/>')
    lays = [L(panel, 0, 'fade', .3),
            L(f'<g><rect x="{960-len(kicker)*11-30}" y="250" width="{len(kicker)*22+60}" height="56" rx="14" fill="#06201a" stroke="#3dffb0" stroke-width="3"/><text x="960" y="289" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="26" letter-spacing="3" fill="#effff7">{kicker}</text></g>', .1, 'pop'),
            L(f'<text x="960" y="560" text-anchor="middle" font-family="Anton" font-size="{220 if len(big)<=6 else 160}" fill="{bigcol}" filter="url(#glow)">{big}</text>', .35, 'stamp'),
            L(f'<text x="960" y="650" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="38" letter-spacing="2" fill="#effff7">{label}</text>', .7, 'up'),
            L(f'<g><rect x="660" y="700" width="600" height="80" rx="14" fill="#3c0a12aa" stroke="#ff4f5e" stroke-width="3"/><text x="960" y="752" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="26" letter-spacing="1" fill="#ffd9dc">{source}</text></g>', 1.0, 'up')]
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)

def bars(t0, t1, title, data, source='', unit='', flash=False, name='', grow=1.2):
    """data: [(label, value, color)] barras isométricas que crescem."""
    plate = plate_tex('mapa')
    lays = [L(f'<rect x="200" y="150" width="1520" height="760" rx="26" fill="#06161299" stroke="#3dffb0" stroke-width="3" filter="url(#glow)"/>', 0, 'fade'),
            L(f'<text x="960" y="240" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="46" letter-spacing="6" fill="#effff7">{title}</text>', .1, 'up')]
    if source: lays.append(L(f'<text x="960" y="880" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="26" fill="#ff9aa2">{source}</text>', 1.0, 'up'))
    n = len(data); mx = max(d[1] for d in data)
    span = 1200; bw = span / n * .55; gap = span / n
    tiles = {}
    def f(img, lt, dur):
        for i, dd in enumerate(data):
            lab, v, c = dd[:3]; vtxt = dd[3] if len(dd) > 3 else f'{v}{unit}'
            p = eob((lt - .3 - i * .25) / grow * 1.0)
            if lt < .3 + i * .25: continue
            h = 400 * v / mx * max(0, min(1.08, p))
            x = (360 + i * gap) * 1.1; yb = 790 * 1.1; hh = h * 1.1; w = bw * 1.1; d = 26 * 1.1
            col = np.array(hexrgb(c)[::-1], dtype=np.float32)
            front = tuple(int(v_) for v_ in col * .8); top = tuple(int(min(255, v_ * 1.15 + 20)) for v_ in col); side = tuple(int(v_) for v_ in col * .55)
            cv2.rectangle(img, (int(x), int(yb - hh)), (int(x + w), int(yb)), front, -1)
            cv2.fillPoly(img, [np.int32([[x + w, yb - hh], [x + w + d, yb - hh - d * .6], [x + w + d, yb - d * .6], [x + w, yb]])], side, lineType=cv2.LINE_AA)
            cv2.fillPoly(img, [np.int32([[x, yb - hh], [x + d, yb - hh - d * .6], [x + w + d, yb - hh - d * .6], [x + w, yb - hh]])], top, lineType=cv2.LINE_AA)
            k = (lab, 'l'); kv = (vtxt, 'v')
            if k not in tiles: tiles[k] = text_tile(lab, 'sgb', 34, '#cfeee0')
            if kv not in tiles: tiles[kv] = text_tile(vtxt, 'anton', 64, '#f2fff8')
            lt_, vt_ = tiles[k], tiles[kv]
            blend(img, lt_, x + w / 2 - lt_.shape[1] / 2, yb + 18)
            if p > .6: blend(img, vt_, x + w / 2 - vt_.shape[1] / 2 + d / 2, yb - hh - d - vt_.shape[0] - 6, ease((p - .6) / .4))
    lays.append(Fn(f))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.04, (.5, .5), (.5, .5)), flash=flash, name=name)

def linechart(t0, t1, title, pts, labels, source='', col=CORAL, flash=False, name='', marks=()):
    """pts: valores normalizados 0..1; labels: rótulos x; marks: [(idx, texto)]."""
    plate = plate_tex('mapa')
    lays = [L('<rect x="200" y="150" width="1520" height="760" rx="26" fill="#06161299" stroke="#3dffb0" stroke-width="3" filter="url(#glow)"/>', 0, 'fade'),
            L(f'<text x="960" y="240" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="46" letter-spacing="6" fill="#effff7">{title}</text>', .1, 'up'),
            L('<path d="M300,800 H1640 M300,300 V800" stroke="#7dffc4" stroke-opacity=".4" stroke-width="3"/>' + ''.join(f'<text x="{300+i*1340/(len(labels)-1)}" y="850" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="28" fill="#cfeee0">{l}</text>' for i, l in enumerate(labels)), .1, 'fade')]
    if source: lays.append(L(f'<text x="960" y="895" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="24" fill="#ff9aa2">{source}</text>', 1.2, 'up'))
    P_ = [((300 + i * 1340 / (len(pts) - 1)) * 1.1, (800 - 460 * v) * 1.1) for i, v in enumerate(pts)]
    c = tuple(int(x) for x in hexrgb(col)[::-1])
    mt = {i: text_tile(t, 'mont', 34, '#f2fff8', 2, var='ExtraBold') for i, t in marks}
    def f(img, lt, dur):
        p = ease((lt - .4) / max(1.0, dur * .55)); tot = len(P_) - 1; upto = p * tot
        pts_ = [P_[0]]
        for i in range(1, len(P_)):
            if i <= upto: pts_.append(P_[i])
            else:
                fr = upto - (i - 1)
                if fr > 0: pts_.append((lerp(P_[i - 1][0], P_[i][0], fr), lerp(P_[i - 1][1], P_[i][1], fr)))
                break
        arr = np.int32(pts_)
        if len(arr) > 1:
            cv2.polylines(img, [arr], False, tuple(min(255, int(v * .6)) for v in c), 22, cv2.LINE_AA)
            cv2.polylines(img, [arr], False, c, 9, cv2.LINE_AA)
        hx, hy = pts_[-1]; cv2.circle(img, (int(hx), int(hy)), 14, (240, 255, 240), -1, cv2.LINE_AA)
        for i, t in mt.items():
            if i <= upto: blend(img, t, P_[i][0] - t.shape[1] / 2, P_[i][1] - t.shape[0] - 30, ease((upto - i) * 3))
    lays.append(Fn(f))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)

def stage_cards(t0, t1, left, right, title='', kicker='', flash=False, name='', mascot=None, sub=''):
    """left/right: (label, big, small, color)"""
    plate = bgplate('stage')
    def card(x, d, ti):
        lab, big, small, c = d; bc = '#3dffb0' if c == 'g' else '#ff4f5e'
        fill = '#08281ecc' if c == 'g' else '#2a0c10aa'
        return L(f'<g><rect x="{x}" y="300" width="460" height="330" rx="22" fill="{fill}" stroke="{bc}" stroke-width="3" filter="url(#glow2)"/>'
                 f'<text x="{x+230}" y="370" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="28" letter-spacing="3" fill="{bc}">{lab}</text>'
                 f'<text x="{x+230}" y="510" text-anchor="middle" font-family="Anton" font-size="118" fill="#effff7">{big}</text>'
                 f'<text x="{x+230}" y="580" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="24" letter-spacing="2" fill="#cfeee0">{small}</text></g>', ti, 'pop')
    lays = []
    if title: lays.append(L(f'<text x="960" y="170" text-anchor="middle" font-family="Anton" font-size="92" fill="#f3fff9" filter="url(#glow2)">{title}</text>', 0, 'stamp'))
    if kicker: lays.append(L(f'<text x="960" y="240" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="26" letter-spacing="6" fill="#bfe9d8">{kicker}</text>', .3, 'fade'))
    lays += [card(150, left, .4), card(1310, right, 1.0)]
    if mascot is not False:
        lays.append(Stander(960, 960, 1.6, GREEN, face=mascot or 'sly', arm='down'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.04, (.5, .5), (.5, .5)), flash=flash, name=name)
    if sub: sh.screen.append(Layer({'img': text_tile(sub, 'sgb', 34, '#effff7'), 'x': 0, 'y': 0}, 0, 'fade', world=False))
    return sh

def brmap(t0, t1, label='VILA VELHA, ES', pin='es', flash=False, name='', hud=None):
    plate = plate_tex('mapa', dark=.7)
    nb = ''.join(f'<path d="{d}" fill="#0c2a22" stroke="#1f4a3d" stroke-width="2"/>' for d in MAPS['neighbors'])
    lays = [L(nb, 0, 'fade'), L(f'<path d="{MAPS["brazil"]}" fill="#13453a" stroke="#3dffb0" stroke-width="4" filter="url(#glow2)"/>', 0.1, 'fade', .5)]
    x, y = MAPS[pin]
    lays.append(L(f'<g><circle cx="{x}" cy="{y}" r="16" fill="#e6ff3c" filter="url(#glow)"/><circle cx="{x}" cy="{y}" r="44" fill="none" stroke="#e6ff3c" stroke-width="4"/>'
                  f'<path d="M{x},{y} L{x+120},{y-120} H{x+420}" stroke="#e6ff3c" stroke-width="4" fill="none"/>'
                  f'<text x="{x+140}" y="{y-140}" font-family="Montserrat" font-weight="800" font-size="46" fill="#f2fff8">{label}</text></g>', .6, 'pop'))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.2, (.5, .5), (.6, .6)), flash=flash, name=name, hud=hud)

def africa(t0, t1, flash=False, name=''):
    plate = plate_tex('mapa', dark=.7)
    body = ''.join(f'<path d="{a["d"]}" fill="{"#7a3a14" if a["id"] in ("384","288") else "#0f2f26"}" stroke="{"#ffb35a" if a["id"] in ("384","288") else "#2a5a4a"}" stroke-width="3"/>' for a in MAPS['africa'])
    lays = [L(body, 0, 'fade', .5)]
    for k, lab in (('civ', 'COSTA DO MARFIM'), ('gha', 'GANA')):
        x, y = MAPS[k]
        lays.append(L(f'<g><circle cx="{x}" cy="{y}" r="12" fill="#ffb35a" filter="url(#glow)"/><text x="{x-(90 if k=="civ" else -60)}" y="{y+ (70 if k=="civ" else -40)}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#ffe2c0">{lab}</text></g>', .5 if k == 'civ' else .9, 'pop'))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.15, (.5, .5), (.45, .6)), flash=flash, name=name)

def title_card(t0, t1, text, bg='street', flash=False, name=''):
    return Shot(t0, t1, bgplate(bg, blur=20), [], cam=(1.04, 1.0, (.5, .5), (.5, .5)), hud={'title': (text, 0.05)}, flash=flash, name=name)

def real_slot(t0, t1, num, fname, desc, overlay=None, name=''):
    """Marcador do material do editor + overlay de texto (que também sai como MOV com alfa)."""
    base = np.zeros((WH, WW, 3), np.uint8); base[:] = (20, 38, 30)
    cv2.rectangle(base, (60, 60), (WW - 60, WH - 60), (120, 255, 180), 3, cv2.LINE_AA)
    t1_ = text_tile(f'MATERIAL DO EDITOR  {num}', 'mont', 52, '#9dffd0', 4, var='ExtraBold')
    t2_ = text_tile(fname, 'sgb', 40, '#effff7')
    blend(base, t1_, WW / 2 - t1_.shape[1] / 2, 200); blend(base, t2_, WW / 2 - t2_.shape[1] / 2, 300)
    words = desc.split(); lines = []; cur = ''
    for w_ in words:
        if len(cur) + len(w_) > 58: lines.append(cur); cur = w_
        else: cur = (cur + ' ' + w_).strip()
    lines.append(cur)
    for i, ln in enumerate(lines[:4]):
        t = text_tile(ln, 'sg', 34, '#bfe9d8'); blend(base, t, WW / 2 - t.shape[1] / 2, 400 + i * 52)
    sh = Shot(t0, t1, base, [], cam=(1.0, 1.0, (.5, .5), (.5, .5)), name=name or f'real{num}')
    sh.real = (num, fname)
    if overlay: sh.screen += overlay
    return sh

# ------------------------------------------------------------------ overlays (screen space) para material real
def ov_text(txt, y=540, size=190, col='#f4fff9', t_in=.1, anim='stamp', font_='anton', glow=0, shadow=14):
    t = text_tile(txt, font_, size, col, 2, glow=glow, shadow=shadow)
    if t.shape[1] > 1640:
        t = text_tile(txt, font_, int(size * 1640 / t.shape[1]), col, 2, glow=glow, shadow=shadow)
    return Layer({'img': t, 'x': 960 - t.shape[1] / 2, 'y': y - t.shape[0] / 2}, t_in, anim, .35, world=False)
def ov_sticker(txt, x, y, bg=LIMA, col='#0b1f17', t_in=.6, rot=-6, size=58):
    t = text_tile(txt, 'pm', size, col)
    h, w = t.shape[:2]; pad = 22
    card = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.uint8)
    cv2.rectangle(card, (0, 0), (card.shape[1] - 1, card.shape[0] - 1), tuple(hexrgb(bg)[::-1]) + (255,), -1)
    blend(card, t, pad, pad)
    card[..., 3] = np.where(card[..., 3] > 0, 255, 0).astype(np.uint8)
    sh = np.zeros((card.shape[0] + 12, card.shape[1] + 12, 4), np.uint8); sh[12:, 12:, 3] = 90; blend(sh, card, 0, 0)
    sh[..., 3] = np.maximum(sh[..., 3], 0)
    M = cv2.getRotationMatrix2D((sh.shape[1] / 2, sh.shape[0] / 2), -rot, 1.0)
    big = int(max(sh.shape[:2]) * 1.3)
    M[0, 2] += (big - sh.shape[1]) / 2; M[1, 2] += (big - sh.shape[0]) / 2
    rot_ = cv2.warpAffine(sh, M, (big, big), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    return Layer({'img': rot_, 'x': x - big / 2, 'y': y - big / 2}, t_in, 'pop', .35, world=False)
_icache = {}
def ov_icon(kind, x, y, t_in=.4, size=190):
    k = (kind, size)
    if k not in _icache:
        s = size
        if kind == 'x': body = f'<circle cx="0" cy="0" r="{s*0.42}" fill="none" stroke="#fff" stroke-width="{s*0.07}"/><path d="M{-s*.2},{-s*.2} L{s*.2},{s*.2} M{s*.2},{-s*.2} L{-s*.2},{s*.2}" stroke="#ff4f5e" stroke-width="{s*0.09}" stroke-linecap="round"/>'
        elif kind == 'check': body = f'<circle cx="0" cy="0" r="{s*0.42}" fill="none" stroke="#fff" stroke-width="{s*0.07}"/><path d="M{-s*.2},0 L{-s*.05},{s*.15} L{s*.22},{-s*.17}" stroke="#3dffb0" stroke-width="{s*0.09}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == 'arrow': body = f'<path d="M{-s*.6},0 H{s*.45}" stroke="#fff" stroke-width="{s*0.07}" stroke-linecap="round"/><path d="M{s*.2},{-s*.25} L{s*.5},0 L{s*.2},{s*.25}" stroke="#fff" stroke-width="{s*0.07}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == 'q': body = f'<text x="0" y="{s*.35}" text-anchor="middle" font-family="Anton" font-size="{s}" fill="#e6ff3c">?</text>'
        elif kind == 'circle': body = f'<ellipse cx="0" cy="0" rx="{s*.9}" ry="{s*.55}" fill="none" stroke="#e6ff3c" stroke-width="{s*0.05}" stroke-dasharray="1 0"/>'
        else: body = ''
        g = f'<g transform="translate(960,540)" filter="url(#glow)">{body}</g>'
        _icache[k] = svg_layer(g)
    t = _icache[k]
    tile = {'img': t['img'], 'x': x - t['img'].shape[1] / 2, 'y': y - t['img'].shape[0] / 2}
    return Layer(tile, t_in, 'pop', .35, world=False)
def ov_lower(title, sub, t_in=.2):
    class _L:
        world = False
        def draw(self, fr, lt, dur): draw_hud(fr, {'lower': (title, sub, t_in)}, lt)
    return _L()

# ------------------------------------------------------------------ botões
def btn_layer(kind, t_in):
    if kind == 'sub':
        body = ('<g transform="translate(960,860)"><rect x="-300" y="-66" width="600" height="132" rx="66" fill="#ff4f5e"/>'
                '<text x="40" y="22" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="56" letter-spacing="4" fill="#fff">INSCREVA-SE</text>'
                '<path d="M-250,-26 l50,26 l-50,26z" fill="#fff"/></g>')
    else:
        body = ('<g transform="translate(960,860)"><rect x="-320" y="-66" width="660" height="132" rx="66" fill="#06201a" stroke="#3dffb0" stroke-width="5"/>'
                '<text x="60" y="20" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="50" letter-spacing="3" fill="#9dffd0">COMENTE AQUI</text>'
                '<path d="M-280,-34 h80 a12,12 0 0 1 12,12 v40 a12,12 0 0 1 -12,12 h-50 l-20,18 v-18 h-10 a12,12 0 0 1 -12,-12 v-40 a12,12 0 0 1 12,-12z" fill="#9dffd0"/></g>')
    lay = svg_layer(body)
    lay['x'] = lay['x'] / 1.1; lay['y'] = lay['y'] / 1.1
    lay['img'] = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    return Layer(lay, t_in, 'pop', .4, world=False)

# ---- etiqueta do tipo de plano (para o mapa de tempos) ----
def _kind(fn, k):
    def g(*a, **kw):
        sh = fn(*a, **kw); sh.kind = k; return sh
    return g
KIND_ES = {'scene': 'Animación HUMANO (personajes)', 'closeup': 'Primer plano del personaje', 'paper': 'Capítulo en papel', 'film': 'Película/VHS con número',
           'neon': 'Ícono neón + frase', 'datacard': 'Dato con fuente', 'bars': 'Gráfica de barras', 'linechart': 'Gráfica de línea',
           'stage_cards': 'Escenario con tarjetas', 'brmap': 'Mapa de Brasil', 'africa': 'Mapa de África', 'title_card': 'Título en pantalla', 'real_slot': 'MATERIAL DEL EDITOR'}
for _n in KIND_ES:
    globals()[_n] = _kind(globals()[_n], _n)

# ======================= estilo do editor: fundos crema / negro / cuadrícula com recortes =======================
def bg_grid():
    o = '<rect width="1920" height="1080" fill="#03110d"/><rect width="1920" height="560" fill="#04201b"/>'
    o += '<circle cx="960" cy="560" r="420" fill="url(#neon)" opacity=".6"/>'
    for i in range(-14, 15):
        o += f'<line x1="{960+i*40}" y1="560" x2="{960+i*260}" y2="1080" stroke="#3dffb0" stroke-opacity=".55" stroke-width="2"/>'
    y = 560; d = 8
    while y < 1080:
        o += f'<line x1="0" y1="{y:.0f}" x2="1920" y2="{y:.0f}" stroke="#3dffb0" stroke-opacity=".5" stroke-width="2"/>'; y += d; d *= 1.32
    o += '<line x1="0" y1="560" x2="1920" y2="560" stroke="#9dffd0" stroke-width="3" filter="url(#glow)"/>'
    o += ''.join(f'<circle cx="{R.uniform(0,1920):.0f}" cy="{R.uniform(0,520):.0f}" r="{R.uniform(1,2.2):.1f}" fill="#eafff3" opacity="{R.uniform(.3,.8):.2f}"/>' for _ in range(90))
    return o
BGS['grid'] = (bg_grid, {})

PROD = {}
def board(t0, t1, bg='papel', title='', kicker='', slots=(), texts=(), stickers=(), flash=False, name=''):
    """Composição tipo editor: fundo (papel/mapa/grid/stage) + recortes PNG do editor (placeholders) + números/texto.
    slots: [(x, y, w, h, arquivo, t_in)] ; texts: [(svg, t_in, anim)] ; stickers: [(txt, x, y, t_in)] (coords 1920x1080)"""
    if bg in ('papel', 'mapa', 'filme'): plate = plate_tex(bg, dark=.55 if bg == 'mapa' else 1.0)
    else: plate = bgplate(bg)
    ink = '#1f2a25' if bg == 'papel' else '#f3fff9'
    lays = []
    if title: lays.append(L(f'<text x="960" y="{170 if kicker else 190}" text-anchor="middle" font-family="Anton" font-size="96" fill="{ink}">{title}</text>', .05, 'stamp', .3))
    if kicker: lays.append(L(f'<text x="960" y="245" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="30" letter-spacing="6" fill="{"#0b6b47" if bg=="papel" else "#9dffd0"}">{kicker}</text>', .3, 'fade'))
    for (x, y, w, h, fname, ti) in slots:
        if fname in PROD:
            lays.append(L(PROD[fname](x + w / 2, y + h / 2, min(w / 330, h / 470)), ti, 'pop', .4)); continue
        sh = ('rgba(0,0,0,.25)')
        lays.append(L(f'<g><rect x="{x+10}" y="{y+14}" width="{w}" height="{h}" rx="10" fill="#000" opacity=".22"/>'
                      f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{"#fbf6e8" if bg=="papel" else "#0d2a22"}" stroke="{"#9a8f78" if bg=="papel" else "#7dffc4"}" stroke-width="4" stroke-dasharray="18 12"/>'
                      f'<text x="{x+w/2}" y="{y+h/2-10}" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="26" fill="{"#7a6f58" if bg=="papel" else "#9dffd0"}">RECORTE PNG DEL EDITOR</text>'
                      f'<text x="{x+w/2}" y="{y+h/2+30}" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="24" fill="{"#7a6f58" if bg=="papel" else "#cfeee0"}">{fname}</text></g>', ti, 'pop'))
    for s, ti, an in texts: lays.append(L(s, ti, an))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)
    for (txt, x, y, ti) in stickers: sh.screen.append(ov_sticker(txt, x, y, t_in=ti))
    sh.kind = 'board'; sh.cuts = [sl[4] for sl in slots if sl[4] not in PROD]; sh.bgname = bg
    return sh
KIND_ES['board'] = 'Fondo del editor con recortes (crema/negro/cuadrícula)'

def ov_hud(**h):
    class _H:
        world = False
        def draw(self, fr, lt, dur): draw_hud(fr, h, lt)
    return _H()
def bigtxt(x, y, txt, size=200, col='#1f2a25', font_='Anton'):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{font_}" font-size="{size}" fill="{col}">{txt}</text>'

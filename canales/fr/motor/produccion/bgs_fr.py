# Fondos HUMANO 2.0 de Ils l'ont cherché (paleta azul eléctrico + frambuesa) y mascota del escenario.
import engine
from engine import *
R = random.Random(33)

# El protagonista (azul) siempre lleva la bufanda frambuesa del canal.
_person = engine.person
def _person_fr(*a, **k):
    shirt = a[3] if len(a) > 3 else k.get('shirt')
    if shirt in (BLEU, AZUL) and 'scarf' not in k: k['scarf'] = FRAMB
    return _person(*a, **k)
engine.person = _person_fr
person = _person_fr

# ---------------- objetos
def tray_food(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="0" width="180" height="14" rx="4" fill="#b8285a"/>'
            f'<path d="M-70,0 q0,-46 40,-46 q40,0 40,46z" fill="#e0a64a"/><rect x="-72" y="-18" width="84" height="8" fill="#5a2e1a"/><rect x="-72" y="-26" width="84" height="6" fill="#3fbf6a"/>'
            f'<rect x="30" y="-58" width="34" height="58" rx="4" fill="#ff3d7f"/><path d="M34,-58 l4,-18 l6,0 l-2,18" fill="#ffe14d"/>'
            f'<rect x="-10" y="-70" width="30" height="70" rx="6" fill="#dce6ff"/><path d="M5,-70 l6,-26" stroke="#4f7dff" stroke-width="4"/></g>')
def burger(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,-10 q0,-70 80,-70 q80,0 80,70z" fill="#e3a24c"/>'
            f'<rect x="-86" y="-12" width="172" height="16" rx="6" fill="#3fbf6a"/><rect x="-84" y="4" width="168" height="22" rx="8" fill="#5a2e1a"/>'
            f'<rect x="-84" y="24" width="168" height="10" fill="#ffd24d"/><path d="M-80,34 h160 q0,30 -20,30 h-120 q-20,0 -20,-30z" fill="#d89340"/>'
            + ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="5" ry="3" fill="#fff3d6"/>' for dx, dy in ((-40, -50), (0, -60), (35, -48), (-15, -38), (55, -30))) + '</g>')
def coin(x, y, s=1, txt='€'):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="40" fill="#ffe14d"/><circle r="31" fill="none" stroke="#c9a400" stroke-width="5"/><text y="16" text-anchor="middle" font-family="League Gothic" font-size="48" fill="#8a6d00">{txt}</text></g>'
def ticket(x, y, lines, total, s=1, rot=-3):
    h = 150 + 56 * len(lines)
    o = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-200" y="0" width="400" height="{h}" fill="#fbfaf5"/>'
    o += ''.join(f'<path d="M{-200+i*20},{h} l10,14 l10,-14" fill="#fbfaf5"/>' for i in range(20))
    o += '<text x="0" y="56" text-anchor="middle" font-family="Sora" font-weight="800" font-size="30" fill="#0c1440" letter-spacing="6">TICKET</text><path d="M-170,80 H170" stroke="#9aa3c7" stroke-width="3" stroke-dasharray="10 8"/>'
    for i, (a, b) in enumerate(lines):
        o += f'<text x="-170" y="{130+i*56}" font-family="Sora" font-weight="700" font-size="30" fill="#222">{a}</text><text x="170" y="{130+i*56}" text-anchor="end" font-family="Sora" font-weight="700" font-size="30" fill="#222">{b}</text>'
    o += f'<path d="M-170,{h-70} H170" stroke="#9aa3c7" stroke-width="3" stroke-dasharray="10 8"/><text x="-170" y="{h-24}" font-family="Sora" font-weight="800" font-size="40" fill="#0c1440">TOTAL</text><text x="170" y="{h-24}" text-anchor="end" font-family="Sora" font-weight="800" font-size="40" fill="#ff3d7f">{total}</text></g>'
    return o
def sign_post(x, y, txt, col='#ff3d7f', w=260, h=110, size=64, sub=''):
    o = f'<g transform="translate({x},{y})"><rect x="-10" y="0" width="20" height="{600-y if y<600 else 200}" fill="#0a0c1c"/>'
    o += f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="14" fill="#070a1c" stroke="{col}" stroke-width="6" filter="url(#glow)"/>'
    o += f'<text x="0" y="{-h/2+size*0.36}" text-anchor="middle" font-family="League Gothic" font-size="{size}" fill="{col}" filter="url(#glow)">{txt}</text>'
    if sub: o += f'<text x="0" y="{-h-16}" text-anchor="middle" font-family="Sora" font-weight="800" font-size="24" fill="#dce6ff" letter-spacing="4">{sub}</text>'
    return o + '</g>'
def screen_box(x, y, w, h, col='#4f7dff', fill='#060a20'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{col}" stroke-width="5" filter="url(#glow)"/>'
def onion(x, y, s=1, bad=False):
    o = f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-60 C40,-40 50,10 0,40 C-50,10 -40,-40 0,-60z" fill="#e8d7f0"/><path d="M0,-60 C18,-30 20,10 0,40 M0,-60 C-18,-30 -20,10 0,40" stroke="#b79cc8" stroke-width="3" fill="none"/><path d="M0,-60 l-4,-20 M0,-60 l6,-22" stroke="#6a8a3a" stroke-width="4"/>'
    if bad: o += ''.join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#26d07c" opacity=".85"/>' for dx, dy in ((-14, -10), (10, 6), (-4, 22), (16, -24)))
    return o + '</g>'
def suit(): return '<path d="M-13,-188 L2,-160 L17,-188 L17,-112 Q2,-106 -14,-111Z" fill="#0c1030"/><path d="M0,-186 l4,0 l3,26 l-5,6 l-5,-6z" fill="#ff3d7f"/>'
def crown(): return '<path d="M-22,-246 l8,-24 l10,14 l8,-20 l8,20 l10,-14 l8,24z" fill="#ffe14d" stroke="#c9a400" stroke-width="2"/>'
def phone(): return '<g transform="translate(24,-176)"><rect x="0" y="-26" width="18" height="30" rx="3" fill="#0a0c1c" stroke="#8fb0ff" stroke-width="2"/><rect x="3" y="-22" width="12" height="20" fill="#4f7dff" opacity=".8"/></g>'
def bubble(x, y, text, w=None, size=46, fill='#f4f1ff', col='#04050d', tail='left'):
    w = w or max(160, int(len(text) * size * 0.66) + 70); h = int(size * 1.9)
    tx = x + 40 if tail == 'left' else x + w - 40
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{fill}"/>'
            f'<path d="M{tx},{y+h-2} l{18 if tail=="left" else -18},34 l12,-34z" fill="{fill}"/>'
            f'<text x="{x+w/2}" y="{y+h*0.66}" text-anchor="middle" font-family="Sora" font-weight="800" font-size="{size}" fill="{col}">{text}</text></g>')
def thought(x, y, text, size=42):
    w = max(200, int(len(text) * size * 0.66) + 90); h = int(size * 2.0)
    return (f'<g><ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="#eef2ff"/><circle cx="{x+40}" cy="{y+h+18}" r="14" fill="#eef2ff"/><circle cx="{x+18}" cy="{y+h+46}" r="8" fill="#eef2ff"/>'
            f'<text x="{x+w/2}" y="{y+h*0.64}" text-anchor="middle" font-family="Sora" font-weight="800" font-size="{size}" fill="#04050d">{text}</text></g>')
def qmark(x, y, s=1, col='#ffe14d'):
    return f'<text x="{x}" y="{y}" font-family="League Gothic" font-size="{int(160*s)}" fill="{col}" filter="url(#glow)">?</text>'
def sweat(x, y): return f'<path d="M{x},{y} q-14,26 0,38 q14,-12 0,-38z" fill="#9fd4ff" stroke="#04050d" stroke-width="2"/>'

# ---------------- edificios / calle
def haussmann(y_base=640, op=1.0):
    o = ''; x = -30
    while x < 1960:
        w = R.randint(150, 230); h = R.randint(230, 330); top = y_base - h
        o += f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="#0e1336" opacity="{op}"/><path d="M{x-6},{top} L{x+w/2},{top-46} L{x+w+6},{top} Z" fill="#0a0e2c" opacity="{op}"/>'
        for wy in range(top + 26, y_base - 10, 52):
            o += f'<rect x="{x}" y="{wy+34}" width="{w}" height="4" fill="#232b62"/>'
            for wx in range(x + 14, x + w - 24, 34):
                o += f'<rect x="{wx}" y="{wy}" width="18" height="30" rx="2" fill="#ffd9ec" opacity="{R.uniform(.15,.7) if R.random()<.42 else .05:.2f}"/>'
        x += w + R.randint(0, 6)
    return o
def mcdo_front(x=640, w=660, sign='McDO', price=None):
    o = f'<rect x="{x}" y="430" width="{w}" height="360" fill="#121736"/><rect x="{x-20}" y="408" width="{w+40}" height="52" fill="#0b0f2a"/>'
    o += f'<rect x="{x+50}" y="480" width="{w-100}" height="310" fill="#ffe7b8" opacity=".24" filter="url(#glow)"/>'
    o += f'<rect x="{x+50}" y="480" width="{w-100}" height="310" fill="none" stroke="#2a3370" stroke-width="6"/><path d="M{x+w/2},480 v310" stroke="#2a3370" stroke-width="6"/>'
    o += f'<text x="{x+w/2}" y="447" text-anchor="middle" font-family="Sora" font-weight="800" font-size="34" fill="#ffe14d" letter-spacing="10" filter="url(#glow)">{sign}</text>'
    o += f'<g transform="translate({x+w+90},300)"><rect x="-8" y="0" width="16" height="490" fill="#0a0c1c"/><rect x="-70" y="-90" width="140" height="110" rx="16" fill="#070a1c" stroke="#ffe14d" stroke-width="5" filter="url(#glow)"/><text x="0" y="-12" text-anchor="middle" font-family="League Gothic" font-size="74" fill="#ffe14d" filter="url(#glow)">M</text></g>'
    o += f'<circle cx="{x+w/2}" cy="600" r="420" fill="url(#lampg)" opacity=".5"/>'
    if price: o += f'<g transform="translate({x+w-120} 560)"><rect x="-95" y="-38" width="190" height="76" rx="10" fill="#0b0f2a" stroke="#ff3d7f" stroke-width="4"/><text x="0" y="16" text-anchor="middle" font-family="Sora" font-weight="800" font-size="40" fill="#ff8fb6">{price}</text></g>'
    return o
def crowd(xs, y=830, s=0.62, dim=.25):
    return '<g filter="url(#blur3)">' + ''.join(person(x, y + R.randint(-6, 6), s, GREYS[i % 4], face="neutral", hood=False, rim=False, dim=dim, flip=R.random() < .5) for i, x in enumerate(xs)) + '</g>'
def lamps_cold(): return street_lamps().replace('#ffd9a0', '#dfe6ff').replace('#1d1626', '#0c1030')
def eiffel(x=1700, op=.7): return f'<g opacity="{op}"><path d="M{x-50},640 L{x},260 L{x+15},120 L{x+30},260 L{x+80},640 Z" fill="none" stroke="#3a4690" stroke-width="7"/><path d="M{x-28},470 L{x+58},470 M{x-10},350 L{x+40},350" stroke="#3a4690" stroke-width="7"/></g>'

def bg_street(shop=True, people=True, sign='McDO', price=None, tower=True):
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="380" cy="600" r="480" fill="url(#sun)" opacity=".8"/>'
    o += '<g filter="url(#blur40)" opacity=".45"><ellipse cx="420" cy="170" rx="420" ry="34" fill="#4a3f9a"/><ellipse cx="1350" cy="120" rx="520" ry="30" fill="#3a3a8a"/></g>'
    o += (eiffel() if tower else '') + haussmann()
    if shop: o += mcdo_front(sign=sign, price=price)
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="790" width="1920" height="290" fill="url(#ground)"/><rect x="0" y="782" width="1920" height="10" fill="#05060f" opacity=".6"/>'
    o += lamps_cold() + (crowd([90, 240, 1460, 1600, 1760, 1880]) if people else '')
    o += '<path d="M0,990 L1920,990" stroke="#dbe5ff" stroke-opacity=".12" stroke-width="4" stroke-dasharray="80 60"/>' + parts(60)
    return o

def menu_board(x, y, w, h, items, col='#4f7dff'):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#060a20" stroke="{col}" stroke-width="4" filter="url(#glow)"/>'
    for i, (a, b) in enumerate(items):
        yy = y + 54 + i * (h - 40) / len(items)
        o += f'<text x="{x+24}" y="{yy}" font-family="Sora" font-weight="700" font-size="26" fill="#dce6ff">{a}</text><text x="{x+w-24}" y="{yy}" text-anchor="end" font-family="League Gothic" font-size="40" fill="#ffe14d">{b}</text>'
    return o
def bg_resto(people=True, boards=True, kiosks=True):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="0" width="1920" height="60" fill="#03040c"/>'
    if boards:
        o += menu_board(300, 120, 400, 230, [('BIG MAC', '?'), ('MENU BEST OF', '?'), ('HAPPY MEAL', '?')])
        o += menu_board(760, 120, 400, 230, [('McFIRST', '?'), ('NUGGETS x9', '?'), ('FRITES', '?')], '#ff3d7f')
        o += menu_board(1220, 120, 400, 230, [('BOISSON', '?'), ('SUNDAE', '?'), ('McFLURRY', '?')])
    o += '<rect x="200" y="520" width="1520" height="40" rx="8" fill="#4f7dff" opacity=".85"/><rect x="220" y="556" width="1480" height="200" fill="#10152f"/>'
    o += '<rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    if kiosks:
        for kx in (90, 1720):
            o += f'<g transform="translate({kx},470)"><rect x="0" y="0" width="120" height="250" rx="10" fill="#0a0d26" stroke="#8fb0ff" stroke-width="3"/><rect x="12" y="16" width="96" height="140" rx="6" fill="#4f7dff" opacity=".55" filter="url(#glow)"/><rect x="40" y="250" width="40" height="160" fill="#0a0d26"/></g>'
    o += ''.join(lamp(x, 0, 60, cone=False) for x in (400, 960, 1520))
    if people:
        for i, (x, f) in enumerate([(380, False), (560, True), (1360, False), (1540, True)]):
            o += '<g filter="url(#blur3)">' + person(x, 905, 0.85, GREYS[i % 4], face="neutral", hood=False, rim=False, dim=0.3, flip=f) + '</g>'
    return o + f'<rect x="0" y="600" width="1920" height="200" fill="url(#haze)" opacity=".4"/>{parts(60,.4)}'

def bg_table():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += '<rect x="1240" y="150" width="480" height="360" rx="8" fill="#060a20"/><rect x="1260" y="170" width="440" height="320" fill="#0c1440"/><path d="M1480,170 v320 M1260,330 h440" stroke="#060a20" stroke-width="10"/>'
    o += haussmann(490, .0)  # nada visible: solo consume aleatorio de forma estable
    o += '<rect x="420" y="740" width="1080" height="26" rx="10" fill="#1a2150"/><path d="M480,766 L480,900 M1440,766 L1440,900" stroke="#05060f" stroke-width="14"/>'
    o += tray_food(640, 740, 1) + tray_food(1000, 740, 1) + tray_food(1300, 740, .9)
    o += lamp(960, 0, 80) + parts(40, .35)
    return o

def bg_stage():
    o = '<rect width="1920" height="1080" fill="#04050d"/><circle cx="960" cy="640" r="720" fill="#0c1440" opacity=".7" filter="url(#blur40)"/>'
    for x in (300, 1620):
        o += f'<rect x="{x-45}" y="0" width="90" height="28" rx="6" fill="#14182e"/><ellipse cx="{x}" cy="34" rx="58" ry="8" fill="#e8eeff" filter="url(#glow)"/><polygon points="{x-56},36 {x+56},36 {x+330},1080 {x-330},1080" fill="url(#cone)"/><circle cx="{x}" cy="60" r="190" fill="url(#lampg)"/>'
    o += '<ellipse cx="960" cy="1000" rx="700" ry="60" fill="#4f7dff" opacity=".08"/>'
    return o + parts(60, .4)

def bg_room(title=''):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += '<rect x="560" y="140" width="800" height="440" rx="14" fill="#070a1c" stroke="#4f7dff" stroke-width="5" filter="url(#glow)"/>'
    if title: o += f'<text x="960" y="205" text-anchor="middle" font-family="Sora" font-weight="800" font-size="34" fill="#8fb0ff" letter-spacing="6">{title}</text>'
    o += lamp(960, 0, 50, cone=True)
    o += '<rect x="420" y="760" width="1080" height="26" rx="10" fill="#1a2150"/><path d="M480,786 L480,900 M1440,786 L1440,900" stroke="#05060f" stroke-width="14"/>'
    o += '<rect x="120" y="200" width="300" height="420" rx="8" fill="#080b22"/><rect x="140" y="220" width="260" height="380" fill="#0f1640"/><path d="M140,410 h260 M270,220 v380" stroke="#080b22" stroke-width="8"/>'
    o += ''.join(f'<rect x="{150+R.randint(0,230)}" y="{230+R.randint(0,350)}" width="6" height="8" fill="#ffd9ec" opacity=".6"/>' for _ in range(18))
    return o + parts(50, .4)

def bg_kitchen1948():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="0" y="420" width="1920" height="22" fill="#8fb0ff" opacity=".7"/><rect x="0" y="440" width="1920" height="140" fill="#14193a"/>'
    for x in range(120, 1920, 330):
        o += f'<rect x="{x}" y="380" width="220" height="40" rx="6" fill="#2a2f50"/><g filter="url(#blur6)" opacity=".5"><ellipse cx="{x+110}" cy="300" rx="80" ry="40" fill="#c9d6ff"/></g>'
    o += '<rect x="560" y="110" width="800" height="150" rx="14" fill="#070a1c" stroke="#ffe14d" stroke-width="5" filter="url(#glow)"/>'
    o += '<text x="960" y="215" text-anchor="middle" font-family="League Gothic" font-size="96" fill="#fff3a0" filter="url(#glow)">HAMBURGERS · 15 ¢</text>'
    o += ''.join(lamp(x, 0, 40, cone=False) for x in (300, 960, 1620))
    return o + parts(50, .4)

def bg_stand1948():
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1450" cy="600" r="520" fill="url(#sun)"/>'
    o += '<path d="M0,640 Q480,560 960,610 T1920,600 L1920,660 L0,660Z" fill="#141a44"/>'
    palm = lambda x, f: f'<g transform="translate({x},800) scale({f},1)"><path d="M0,0 Q20,-200 -10,-420" stroke="#05060f" stroke-width="22" fill="none"/>' + ''.join(f'<path d="M-10,-420 Q{dx*0.5},{-470+dy} {dx},{-400+dy*1.6}" stroke="#05060f" stroke-width="18" fill="none" stroke-linecap="round"/>' for dx, dy in [(-170, 0), (170, 10), (-120, -60), (130, -50), (-60, 40), (80, 45)]) + '</g>'
    o += palm(180, 1) + palm(1780, -1) + palm(1560, -.8)
    o += '<rect x="560" y="420" width="800" height="380" fill="#1a1f4a"/><path d="M520,420 L960,300 L1400,420Z" fill="#0e1336"/>'
    o += '<rect x="620" y="500" width="680" height="200" fill="#ffe7b8" opacity=".3" filter="url(#glow)"/><path d="M620,600 H1300 M790,500 v200 M960,500 v200 M1130,500 v200" stroke="#1a1f4a" stroke-width="6"/>'
    o += '<rect x="640" y="330" width="640" height="80" rx="12" fill="#070a1c" stroke="#ff3d7f" stroke-width="5" filter="url(#glow)"/><text x="960" y="390" text-anchor="middle" font-family="League Gothic" font-size="64" fill="#ff8fb6" filter="url(#glow)">McDONALD\'S · 1948</text>'
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="800" width="1920" height="280" fill="url(#ground)"/>'
    return o + parts(60, .45)

def bg_highway():
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>' + ''.join(f'<circle cx="{R.uniform(0,1920):.0f}" cy="{R.uniform(0,420):.0f}" r="{R.uniform(1,2.4):.1f}" fill="#fff" opacity="{R.uniform(.3,.8):.2f}"/>' for _ in range(90))
    o += '<path d="M0,640 Q500,600 960,620 T1920,610 L1920,660 L0,660Z" fill="#0e1336"/>'
    o += '<polygon points="760,640 1160,640 1920,1080 0,1080" fill="#0b0e24"/><path d="M960,640 L960,1080" stroke="#ffe14d" stroke-width="10" stroke-dasharray="60 50" opacity=".7"/>'
    o += '<g transform="translate(1450,560)"><rect x="-12" y="0" width="24" height="420" fill="#0a0c1c"/><rect x="-250" y="-280" width="500" height="300" rx="14" fill="#060a20" stroke="#3de0ff" stroke-width="6" filter="url(#glow)"/>'
    o += '<text x="0" y="-210" text-anchor="middle" font-family="Sora" font-weight="800" font-size="30" fill="#8fb0ff" letter-spacing="5">AIRE D\'AUTOROUTE</text><text x="0" y="-110" text-anchor="middle" font-family="League Gothic" font-size="96" fill="#7defff" filter="url(#glow)">MENU BIG MAC</text><text x="0" y="-26" text-anchor="middle" font-family="League Gothic" font-size="80" fill="#ff8fb6" filter="url(#glow)">17,59 $</text></g>'
    o += lamps_cold() + parts(40, .35)
    return o

def bg_rondpoint():
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="960" cy="620" r="520" fill="url(#sun)" opacity=".6"/>' + haussmann(640, .5)
    o += '<rect x="0" y="640" width="1920" height="440" fill="url(#ground)"/><ellipse cx="960" cy="880" rx="520" ry="120" fill="#0b0e24" stroke="#dce6ff" stroke-opacity=".3" stroke-width="6"/><ellipse cx="960" cy="880" rx="200" ry="44" fill="#13204a"/>'
    o += sign_post(380, 520, 'BURGER', '#ffe14d', sub='CONCURRENT')
    o += sign_post(960, 470, 'McDO', '#4f7dff', w=300, size=80)
    o += sign_post(1540, 520, 'POULET FRIT', '#ff3d7f', w=320, size=58, sub='NOUVEAU')
    return o + lamps_cold() + parts(50, .4)

def bg_chicago():
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>'
    x = -20
    while x < 1960:
        w = R.randint(80, 170); h = R.randint(220, 560)
        if 820 < x < 1000: w, h = 260, 640
        o += f'<rect x="{x}" y="{700-h}" width="{w}" height="{h}" fill="#0e1336"/>'
        for wy in range(700 - h + 14, 690, 24):
            for wx in range(x + 10, x + w - 10, 18):
                if R.random() < .3: o += f'<rect x="{wx}" y="{wy}" width="8" height="10" fill="#dce6ff" opacity="{R.uniform(.25,.75):.2f}"/>'
        x += w + R.randint(0, 12)
    o += '<rect x="830" y="80" width="300" height="60" rx="10" fill="#070a1c" stroke="#ffe14d" stroke-width="4" filter="url(#glow)"/><text x="980" y="124" text-anchor="middle" font-family="Sora" font-weight="800" font-size="30" fill="#fff3a0" letter-spacing="8">SIÈGE · CHICAGO</text>'
    o += '<rect x="0" y="600" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="700" width="1920" height="380" fill="#070918"/><path d="M0,760 H1920" stroke="#4f7dff" stroke-opacity=".3" stroke-width="3"/>'
    return o + parts(50, .4)

def bg_court():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="360" y="420" width="1200" height="260" rx="10" fill="#1a1f4a"/><rect x="340" y="400" width="1240" height="30" rx="8" fill="#252b62"/>'
    o += '<g transform="translate(960,230)" fill="none" stroke="#8fb0ff" stroke-width="8" stroke-linecap="round" filter="url(#glow)"><path d="M0,-90 V90 M-90,-50 H90 M-120,90 H120"/><path d="M-90,-50 L-130,30 H-50 Z M90,-50 L50,30 H130 Z"/></g>'
    o += lamp(560, 0, 80) + lamp(1360, 0, 80)
    return o + parts(40, .35)

def bg_lab():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>' + ''.join(lamp(x, 0, 90) for x in (480, 1440))
    for x in (260, 860, 1460):
        o += f'<rect x="{x}" y="760" width="300" height="20" rx="6" fill="#1a2150"/><path d="M{x+30},780 v110 M{x+270},780 v110" stroke="#05060f" stroke-width="12"/>'
        o += ''.join(onion(x + 70 + j * 80, 715, .6, bad=(x == 860)) for j in range(3))
    o += '<rect x="660" y="140" width="600" height="110" rx="12" fill="#070a1c" stroke="#26d07c" stroke-width="5" filter="url(#glow)"/><text x="960" y="215" text-anchor="middle" font-family="League Gothic" font-size="78" fill="#7dffb8" filter="url(#glow)">E. COLI · ALERTE</text>'
    return o + parts(40, .35)

def bg_server():
    o = '<rect width="1920" height="1080" fill="#04050d"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    for x in range(60, 1920, 260):
        o += f'<rect x="{x}" y="200" width="180" height="520" rx="8" fill="#0a0d26" stroke="#1d2660" stroke-width="3"/>'
        for y in range(230, 700, 34): o += f'<rect x="{x+16}" y="{y}" width="148" height="20" rx="3" fill="#10163a"/><circle cx="{x+150}" cy="{y+10}" r="4" fill="{R.choice(["#3de0ff","#4f7dff","#ff3d7f","#26d07c"])}" filter="url(#glow)"/>'
    o += '<rect x="0" y="600" width="1920" height="200" fill="url(#haze)" opacity=".35"/>'
    return o + parts(40, .35)

def bg_home():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="1240" y="160" width="420" height="360" rx="8" fill="#060a20"/><rect x="1260" y="180" width="380" height="320" fill="#0c1440"/><path d="M1450,180 v320 M1260,340 h380" stroke="#060a20" stroke-width="10"/>'
    o += ''.join(f'<circle cx="{1270+R.uniform(0,360):.0f}" cy="{190+R.uniform(0,300):.0f}" r="2" fill="#fff" opacity=".7"/>' for _ in range(40))
    o += '<rect x="620" y="760" width="700" height="24" rx="8" fill="#2a2f50"/><path d="M660,784 v120 M1280,784 v120" stroke="#14182e" stroke-width="16"/>'
    o += coin(820, 740, .6) + coin(870, 744, .6) + coin(845, 722, .6) + '<rect x="980" y="700" width="160" height="60" rx="6" fill="#fbfaf5" transform="rotate(-6 1060 730)"/>'
    o += lamp(960, 0, 80) + parts(40, .35)
    return o

def bg_road():  # ruta de vacaciones
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1400" cy="600" r="520" fill="url(#sun)"/>'
    o += '<path d="M0,640 Q480,580 960,620 T1920,600 L1920,660 L0,660Z" fill="#141a44"/>'
    o += '<polygon points="860,640 1060,640 1920,1080 0,1080" fill="#0b0e24"/><path d="M960,640 L960,1080" stroke="#dce6ff" stroke-width="8" stroke-dasharray="50 50" opacity=".6"/>'
    o += sign_post(1500, 520, 'M', '#ffe14d', w=150, size=90, sub='SORTIE 12')
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/>'
    return o + parts(50, .45)

BGS = {'street': (bg_street, {}), 'street_plain': (bg_street, {'shop': False}), 'street_price': (bg_street, {'price': '9,90 €'}),
       'resto': (bg_resto, {}), 'resto_empty': (bg_resto, {'people': False}), 'table': (bg_table, {}), 'stage': (bg_stage, {}), 'room': (bg_room, {}),
       'room_t': (bg_room, {'title': 'SIÈGE · CONSEIL'}), 'kitchen': (bg_kitchen1948, {}), 'stand': (bg_stand1948, {}), 'highway': (bg_highway, {}),
       'rond': (bg_rondpoint, {}), 'chicago': (bg_chicago, {}), 'court': (bg_court, {}), 'lab': (bg_lab, {}), 'server': (bg_server, {}),
       'home': (bg_home, {}), 'road': (bg_road, {})}

# ---------------- mascota del escenario (cabeza negra, aro azul, cuerpo azul, bufanda frambuesa)
def mascot_svg(expr='smug', blink=False, cx=960, cy=560, r=150):
    o = f'<path d="M{cx-200},{cy+560} Q{cx-190},{cy+r+20} {cx},{cy+r+10} Q{cx+190},{cy+r+20} {cx+200},{cy+560}Z" fill="#3f6fff"/>'
    o += f'<path d="M{cx-90},{cy+r+4} Q{cx},{cy+r+40} {cx+90},{cy+r+4} L{cx+96},{cy+r+38} Q{cx},{cy+r+78} {cx-96},{cy+r+38}Z" fill="#ff3d7f"/><path d="M{cx+50},{cy+r+30} L{cx+96},{cy+r+150} L{cx+66},{cy+r+158} L{cx+28},{cy+r+44}Z" fill="#ff3d7f"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{r+8}" fill="none" stroke="#4f7dff" stroke-width="10" filter="url(#glow)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#05060f"/>'
    ex = r * .34; ey = cy - r * .02; er = r * .13
    if blink: o += f'<path d="M{cx-ex-er},{ey} h{2*er} M{cx+ex-er},{ey} h{2*er}" stroke="#fff" stroke-width="{r*.06}" stroke-linecap="round"/>'
    else: o += f'<circle cx="{cx-ex}" cy="{ey}" r="{er}" fill="#fff"/><circle cx="{cx+ex}" cy="{ey}" r="{er}" fill="#fff"/>'
    sw = r * .065
    if expr == 'smug':
        if not blink: o += f'<rect x="{cx-ex-er*1.3}" y="{ey-er*1.4}" width="{er*2.6}" height="{er*1.0}" fill="#05060f"/><rect x="{cx+ex-er*1.3}" y="{ey-er*1.4}" width="{er*2.6}" height="{er*1.05}" fill="#05060f"/>'
        o += f'<path d="M{cx-ex-r*.17},{ey-r*.28} h{r*.34} M{cx+ex-r*.18},{ey-r*.34} q{r*.18},{-r*.12} {r*.36},{-r*.04}" stroke="#fff" stroke-width="{sw}" stroke-linecap="round" fill="none"/><path d="M{cx-r*.18},{cy+r*.42} q{r*.2},{r*.1} {r*.38},{-r*.08}" stroke="#fff" stroke-width="{sw*.9}" stroke-linecap="round" fill="none"/>'
    elif expr == 'shock':
        o += f'<path d="M{cx-ex-r*.17},{ey-r*.36} q{r*.17},{-r*.1} {r*.34},0 M{cx+ex-r*.17},{ey-r*.36} q{r*.17},{-r*.1} {r*.34},0" stroke="#fff" stroke-width="{sw}" stroke-linecap="round" fill="none"/><ellipse cx="{cx}" cy="{cy+r*.45}" rx="{r*.12}" ry="{r*.16}" fill="#fff"/>'
    elif expr == 'sad':
        o += f'<path d="M{cx-ex-r*.17},{ey-r*.26} l{r*.34},{-r*.08} M{cx+ex-r*.17},{ey-r*.34} l{r*.34},{r*.08}" stroke="#fff" stroke-width="{sw}" stroke-linecap="round"/><path d="M{cx-r*.18},{cy+r*.5} q{r*.18},{-r*.14} {r*.36},0" stroke="#fff" stroke-width="{sw*.9}" stroke-linecap="round" fill="none"/>'
    else:  # neutral / think
        o += f'<path d="M{cx-ex-r*.17},{ey-r*.3} h{r*.34} M{cx+ex-r*.17},{ey-r*.3} h{r*.34}" stroke="#fff" stroke-width="{sw}" stroke-linecap="round"/><path d="M{cx-r*.12},{cy+r*.42} h{r*.24}" stroke="#fff" stroke-width="{sw*.9}" stroke-linecap="round"/>'
    return o
def mascot_fn(expr='smug', cx=960, cy=560, r=150):
    cache = {}
    def f(img, lt, dur):
        bl = (lt % 3.0) < 0.12
        k = (expr, bl)
        if k not in cache: cache[k] = svg_layer(mascot_svg(expr, bl, cx, cy, r))
        t = cache[k]; bob = 5 * math.sin(lt * 2.2)
        blend(img, t['img'], t['x'], t['y'] + bob)
    return f

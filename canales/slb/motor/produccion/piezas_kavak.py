# Piezas propias para el video de Kavak (Se Lo Buscaron, formato C). Todo dibujado por nosotros: sin logos ni fotos reales.
import re as _re
from paneles import *
from scenes import MAPS, btn_layer
from cuartos import shade

ACC = '#a646ff'
FUND = dict(top='#3b3f6b', style='jacket', hair='short', hair_col='#2f2219', pants='#2a2540', accent='#e8e2f5')   # fundador (genérico)
VEND = dict(top='#2a2540', style='suit', accent='#ff2d95')
ISRAEL = dict(top='#f28c5b', style='hoodie', hair='short', hair_col='#2f2219', pants='#4a5a8a')
ANTONIO = dict(top='#5aa9e6', style='shirt', hair='short', hair_col='#2f2219', pants='#2f3a5a')
IVAN = dict(top='#2fbf9b', style='jacket', hair='short', hair_col='#4a2f1f', pants='#3a3550', accent='#f5f2ff')
CLI1 = dict(top='#2fbf9b', style='jacket', hair='long', hair_col='#8a4b2a', pants='#3a3550')
CLI3 = dict(top='#5aa9e6', style='shirt', hair='beanie', hair_col='#f2f2f2', pants='#2f3a5a')
EMP = [dict(top='#9b8cff', style='shirt', hair='short', hair_col='#2f2219', pants='#2f3a5a'),
       dict(top='#ffb830', style='shirt', hair='long', hair_col='#4a2f1f', pants='#3a3550'),
       dict(top='#2ce5c3', style='hoodie', hair='bun', hair_col='#2f2219', pants='#2a2540'),
       dict(top='#ff7a59', style='shirt', hair='short', hair_col='#8a4b2a', pants='#3b4a7a')]

# ------------------------------------------------------------------ props SVG (coordenadas 1920x1080)
def claws(x, y, s=1, col='#ff2d95'):
    """Tenazas de cangrejo saliendo del coche (motivo 'autos cangrejo')."""
    o = ''
    for sx in (-1, 1):
        bx = x + sx * 150 * s
        o += (f'<g transform="translate({bx},{y-40*s}) scale({sx*s},{s})"><path d="M0,0 Q40,-10 60,-50" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>'
              f'<path d="M60,-50 q-8,-56 34,-74 q30,22 18,48 q-22,-6 -30,10 q22,6 24,30 q-34,10 -46,-14z" fill="{col}" stroke="{shade(col,.7)}" stroke-width="4"/></g>')
    # ojos sobre el techo
    for ex in (-26, 26):
        o += (f'<path d="M{x+ex*s},{y-112*s} V{y-150*s}" stroke="{col}" stroke-width="{7*s}"/><circle cx="{x+ex*s}" cy="{y-158*s}" r="{14*s}" fill="#fff" stroke="{shade(col,.7)}" stroke-width="3"/>'
              f'<circle cx="{x+ex*s+3*s}" cy="{y-158*s}" r="{6*s}" fill="#0c0a12"/>')
    return o

def car_crab(x, y, s=1, col='#7b4dff', flip=False):
    return claws(x, y, s) + car_side(x, y, s, col, flip)

def horn(x, y, s=1):
    return (f'<path d="M{x-14*s},{y} L{x+4*s},{y-90*s} L{x+16*s},{y}Z" fill="#ffd27a" stroke="#d99a2b" stroke-width="3"/>'
            f'<path d="M{x-8*s},{y-22*s} L{x+12*s},{y-30*s} M{x-4*s},{y-48*s} L{x+10*s},{y-54*s}" stroke="#d99a2b" stroke-width="3"/>')

def car_unicorn(x, y, s=1, col='#7b4dff', flip=False):
    sparks = ''.join(f'<path d="M{x+dx*s},{y-180*s+dy*s} l6,-16 l6,16 l16,6 l-16,6 l-6,16 l-6,-16 l-16,-6z" fill="#ffb830"/>' for dx, dy in ((-120, -20), (110, 10), (60, -80)))
    return car_side(x, y, s, col, flip) + horn(x + 20 * s * (-1 if flip else 1), y - 116 * s, s) + sparks

def bill(x, y, s=1, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-90" y="-44" width="180" height="88" rx="6" fill="#7fd39b" stroke="#3f8f5a" stroke-width="4"/>'
            f'<rect x="-78" y="-32" width="156" height="64" rx="4" fill="none" stroke="#3f8f5a" stroke-width="2"/><circle cx="0" cy="0" r="24" fill="#a8e6bd" stroke="#3f8f5a" stroke-width="3"/>'
            f'<text x="0" y="12" text-anchor="middle" font-family="SLB Display" font-size="36" fill="#2c6b42">$</text></g>')

def flames(x, y, s=1, k=0):
    """Fogata estilizada; k = fase para animar (0..3)."""
    o = ''
    for i, (dx, h, c) in enumerate(((-60, 150, '#ff7a3d'), (0, 220, '#ff5a2a'), (60, 160, '#ff7a3d'), (-25, 120, '#ffd27a'), (28, 130, '#ffd27a'))):
        hh = h * (1 + .12 * math.sin(k * 1.7 + i * 2.1))
        o += f'<path d="M{x+dx*s-40*s},{y} Q{x+dx*s-40*s},{y-hh*.5*s} {x+dx*s+6*s*math.sin(k+i)},{y-hh*s} Q{x+dx*s+40*s},{y-hh*.5*s} {x+dx*s+40*s},{y}Z" fill="{c}" opacity=".95"/>'
    return o + f'<rect x="{x-120*s}" y="{y-6}" width="{240*s}" height="22" rx="10" fill="#6a4a2e"/>'

def tow_truck(x, y, s=1, car_col='#4f8fe6'):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="6" rx="330" ry="16" fill="#000" opacity=".15"/>'
            f'<rect x="-320" y="-60" width="420" height="44" rx="6" fill="#5b5f6e"/><path d="M100,-16 V-150 Q100,-176 128,-176 H230 Q262,-176 276,-140 L310,-70 V-16Z" fill="#ffb830"/>'
            f'<path d="M140,-160 H222 L250,-100 H140Z" fill="#cfe8f6"/><rect x="250" y="-60" width="64" height="20" rx="4" fill="#ffffff"/>'
            f'<path d="M-40,-60 L-300,-150" stroke="#3a3d48" stroke-width="12"/><rect x="60" y="-200" width="30" height="24" rx="4" fill="#ff5a2a"/>'
            f'<circle cx="-230" cy="-14" r="34" fill="#25222e"/><circle cx="-230" cy="-14" r="14" fill="#bdbac8"/><circle cx="200" cy="-14" r="34" fill="#25222e"/><circle cx="200" cy="-14" r="14" fill="#bdbac8"/></g>'
            f'<g transform="translate({x-150*s},{y-120*s}) rotate(-12) scale({s*.95})">' + car_side(0, 0, 1, car_col) + '</g>')

def bus(x, y, s=1, col='#2ce5c3'):
    win = ''.join(f'<rect x="{-290+i*100}" y="-170" width="80" height="70" rx="6" fill="#cfe8f6"/>' for i in range(5))
    heads = ''.join(f'<circle cx="{-250+i*100}" cy="-128" r="18" fill="#0c0a12"/><circle cx="{-226+i*100}" cy="-134" r="18" fill="#0c0a12"/>' for i in range(5))
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="6" rx="330" ry="14" fill="#000" opacity=".15"/>'
            f'<rect x="-320" y="-210" width="640" height="200" rx="26" fill="{col}"/>{win}{heads}<rect x="220" y="-170" width="80" height="150" rx="6" fill="#bfe1ee"/>'
            f'<circle cx="-200" cy="-10" r="34" fill="#25222e"/><circle cx="200" cy="-10" r="34" fill="#25222e"/></g>')

def chip(x, y, s=1, col='#3a3d48'):
    pins = ''.join(f'<rect x="{-70+i*30}" y="-100" width="12" height="24" fill="#b9b5c6"/><rect x="{-70+i*30}" y="76" width="12" height="24" fill="#b9b5c6"/>'
                   f'<rect x="-100" y="{-70+i*30}" width="24" height="12" fill="#b9b5c6"/><rect x="76" y="{-70+i*30}" width="24" height="12" fill="#b9b5c6"/>' for i in range(5))
    return f'<g transform="translate({x},{y}) scale({s})">{pins}<rect x="-80" y="-80" width="160" height="160" rx="14" fill="{col}"/><rect x="-46" y="-46" width="92" height="92" rx="8" fill="#5b5f6e"/></g>'

def helmet(x, y, s=1, col='#7b4dff'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-130,60 Q-150,-130 20,-140 Q150,-140 150,0 L150,60 Q20,80 -130,60Z" fill="{col}"/>'
            f'<path d="M-40,-30 H140 V30 H-20 Q-50,30 -40,-30Z" fill="#1b1826"/><path d="M-120,10 Q20,-60 150,-60" stroke="#ffb830" stroke-width="14" fill="none"/>'
            f'<text x="10" y="-70" text-anchor="middle" font-family="SLB Display" font-size="40" fill="#ffffff" transform="rotate(-8 10 -70)">KAVAK</text></g>')

def ball(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="70" fill="#ffffff" stroke="#1e1a2e" stroke-width="5"/>'
            f'<path d="M0,-26 L25,-8 L16,22 L-16,22 L-25,-8Z" fill="#1e1a2e"/><path d="M0,-26 V-68 M25,-8 L64,-22 M16,22 L40,56 M-16,22 L-40,56 M-25,-8 L-64,-22" stroke="#1e1a2e" stroke-width="4"/></g>')

def plate(x, y, txt='•••-••-••', s=1, col='#ffffff'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-170" y="-70" width="340" height="140" rx="14" fill="{col}" stroke="#2a2440" stroke-width="6"/>'
            f'<rect x="-170" y="-70" width="340" height="34" rx="14" fill="#7b4dff"/><text x="0" y="46" text-anchor="middle" font-family="SLB Mono" font-size="54" fill="#1e1a2e">{txt}</text></g>')

def police_tape(y=640, rot=-6, txt='ASEGURADO'):
    seg = ''.join(f'<text x="{i*340+60}" y="{y+18}" font-family="SLB Display" font-size="40" fill="#1e1a2e" letter-spacing="4">{txt}</text>' for i in range(7))
    return f'<g transform="rotate({rot} 960 {y})"><rect x="-200" y="{y-30}" width="2400" height="64" fill="#ffd23a"/>{seg}</g>'

def screens_wall(cx=960, y=150):
    o = ''
    for r in range(3):
        for c in range(5):
            x = cx - 560 + c * 228; yy = y + r * 150
            o += f'<rect x="{x}" y="{yy}" width="210" height="132" rx="6" fill="#1b1826" stroke="#3a3450" stroke-width="4"/>'
            k = (r * 5 + c) % 4
            if k == 0: o += ''.join(f'<rect x="{x+20+i*36}" y="{yy+110-h}" width="24" height="{h}" fill="{["#a646ff","#2ce5c3","#ff2d95","#ffb830","#7b4dff"][i]}"/>' for i, h in enumerate((30, 60, 44, 82, 70)))
            elif k == 1: o += f'<path d="M{x+15},{yy+100} L{x+60},{yy+70} L{x+100},{yy+84} L{x+150},{yy+40} L{x+195},{yy+30}" stroke="#2ce5c3" stroke-width="5" fill="none"/>'
            elif k == 2: o += f'<circle cx="{x+105}" cy="{yy+66}" r="44" fill="none" stroke="#a646ff" stroke-width="16" stroke-dasharray="180 300"/><circle cx="{x+105}" cy="{yy+66}" r="44" fill="none" stroke="#ff2d95" stroke-width="16" stroke-dasharray="60 300" stroke-dashoffset="-180"/>'
            else: o += f'<text x="{x+105}" y="{yy+84}" text-anchor="middle" font-family="SLB Display" font-size="54" fill="#ffb830">{["+12%","8,7","24/7","↑"][(r+c)%4]}</text>'
    return o

def ev_car(x, y, s=1):
    return car_side(x, y, s, '#2ce5c3') + (f'<g transform="translate({x+20*s},{y-170*s}) scale({s})"><circle r="44" fill="#ffffff" stroke="#2ce5c3" stroke-width="6"/>'
                                           f'<path d="M-6,-28 L-18,6 H2 L-4,30 L18,-6 H-2 L6,-28Z" fill="#ffb830"/></g>')

def money_bag(x, y, s=1, txt='$'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-120 Q0,-150 40,-120 L24,-92 H-24Z" fill="#c9a45a"/>'
            f'<path d="M-24,-92 Q-130,-30 -100,50 Q-80,100 0,100 Q80,100 100,50 Q130,-30 24,-92Z" fill="#e0bd6e" stroke="#a8843a" stroke-width="5"/>'
            f'<text x="0" y="50" text-anchor="middle" font-family="SLB Display" font-size="100" fill="#7a5a1a">{txt}</text></g>')

def robot(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-80" y="-70" width="160" height="130" rx="30" fill="#ffffff" stroke="#7b4dff" stroke-width="6"/>'
            f'<circle cx="-32" cy="-8" r="16" fill="#7b4dff"/><circle cx="32" cy="-8" r="16" fill="#7b4dff"/><path d="M-26,32 Q0,46 26,32" stroke="#7b4dff" stroke-width="6" fill="none"/>'
            f'<path d="M0,-70 V-104" stroke="#7b4dff" stroke-width="6"/><circle cx="0" cy="-110" r="12" fill="#ff2d95"/></g>')

def social_post(txt, user='Cliente', likes='2.4 mil'):
    return (f'<rect x="-136" y="-282" width="272" height="70" fill="#1e1238"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff" letter-spacing="2">REDES</text>'
            f'<circle cx="-96" cy="-160" r="28" fill="#f28c5b"/><text x="-58" y="-166" font-family="SLB UI" font-size="22" fill="#1e1a2e">{user}</text><text x="-58" y="-140" font-family="SLB UI Semi" font-size="16" fill="#6b6680">hace 2 min</text>'
            f'<foreignObject/><text x="-112" y="-80" font-family="SLB UI" font-size="24" fill="#1e1a2e">{txt[0]}</text><text x="-112" y="-46" font-family="SLB UI" font-size="24" fill="#1e1a2e">{txt[1] if len(txt)>1 else ""}</text>'
            f'<text x="-112" y="20" font-family="SLB UI" font-size="22" fill="#d61f7f">♥ {likes}</text><text x="20" y="20" font-family="SLB UI Semi" font-size="20" fill="#6b6680">Compartir</text>')

def notif(x, y, txt, col='#d61f7f'):
    w = len(txt) * 17 + 80
    return (f'<g><rect x="{x-w/2+6}" y="{y+8}" width="{w}" height="70" rx="35" fill="#000" opacity=".12"/><rect x="{x-w/2}" y="{y}" width="{w}" height="70" rx="35" fill="#ffffff" stroke="{col}" stroke-width="4"/>'
            f'<circle cx="{x-w/2+36}" cy="{y+35}" r="16" fill="{col}"/><text x="{x-w/2+64}" y="{y+45}" font-family="SLB UI" font-size="28" fill="#1e1a2e">{txt}</text></g>')

def calendar(x, y, top='HOY', big='1', s=1, col='#d61f7f'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-170" width="300" height="320" rx="24" fill="#ffffff"/><rect x="-150" y="-170" width="300" height="90" rx="24" fill="{col}"/>'
            f'<rect x="-150" y="-100" width="300" height="20" fill="{col}"/><circle cx="-80" cy="-170" r="16" fill="#1e1a2e"/><circle cx="80" cy="-170" r="16" fill="#1e1a2e"/>'
            f'<text x="0" y="-110" text-anchor="middle" font-family="SLB UI" font-size="38" letter-spacing="4" fill="#ffffff">{top}</text><text x="0" y="90" text-anchor="middle" font-family="SLB Display" font-size="170" fill="#1e1a2e">{big}</text></g>')

def contract(x, y, w, h, title, rot=-2, sign=True):
    lines = ''.join(f'<rect x="{x+40}" y="{y+120+i*44}" width="{w-80-(i%3)*60}" height="14" rx="7" fill="#e2dcef"/>' for i in range(int((h - 260) / 44)))
    sig = f'<path d="M{x+w-300},{y+h-70} q30,-40 60,0 t60,0 q20,-30 50,-10" stroke="#1e3a8a" stroke-width="5" fill="none"/><line x1="{x+w-320}" y1="{y+h-50}" x2="{x+w-60}" y2="{y+h-50}" stroke="#6b6680" stroke-width="3"/>' if sign else ''
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x+8}" y="{y+12}" width="{w}" height="{h}" rx="10" fill="#000" opacity=".14"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#ffffff"/>'
            f'<text x="{x+w/2}" y="{y+76}" text-anchor="middle" font-family="SLB UI" font-size="32" letter-spacing="3" fill="#1e1a2e">{title}</text>{lines}{sig}</g>')

def hush(x, y, s=1):
    """Dedo sobre la boca (cara negra del rig): símbolo de silencio."""
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="110" fill="#0c0a12"/><circle cx="-38" cy="-22" r="16" fill="#fff"/><circle cx="38" cy="-22" r="16" fill="#fff"/>'
            f'<path d="M-30,46 H30" stroke="#fff" stroke-width="8" stroke-linecap="round"/><rect x="-12" y="-6" width="24" height="110" rx="12" fill="#0c0a12" stroke="#2a2440" stroke-width="4"/></g>')

def building_torre(x, y, s=1):
    win = ''.join(f'<rect x="{-70+c*50}" y="{-520+r*46}" width="30" height="28" fill="#bfdcef"/>' for r in range(10) for c in range(3))
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-100" y="-560" width="200" height="560" fill="#9aa6c2"/>{win}</g>'

def parking_lot():
    """Estacionamiento con tres autos (inicio en la colonia Roma)."""
    o = ''.join(f'<path d="M{x},860 L{x-40},1080" stroke="#ffffff" stroke-width="8"/>' for x in (380, 780, 1180, 1580))
    o += car_side(580, 960, 1.05, '#ff7a59') + car_side(980, 960, 1.05, '#4f8fe6') + car_side(1380, 960, 1.05, '#2fbf9b')
    return o + sign_box(1500, 560, 300, 70, 'SE VENDEN', '#ffb830', '#1e1a2e', 32)

def shelf_cars(n=6, y=930):
    cols = ['#ff7a59', '#4f8fe6', '#2fbf9b', '#7b4dff', '#ffb830', '#d61f7f']
    return ''.join(car_side(220 + i * 300, y, .82, cols[i % len(cols)], flip=i % 2 == 1) for i in range(n))

# ------------------------------------------------------------------ animaciones
class Falling:
    """Billetes que caen (al fuego) — Fn de mundo."""
    world = True
    def __init__(self, n=14, x0=560, x1=1360, y_end=820, t_in=.2, seed=4, s=.8):
        rng = np.random.default_rng(seed); self.items = []
        for i in range(n):
            self.items.append((rng.uniform(x0, x1), rng.uniform(0, 2.4), rng.uniform(-30, 30), rng.uniform(1.4, 2.1)))
        self.tile = layer3(bill(960, 540, s)); self.y_end, self.t_in = y_end, t_in
        self.rot = {}
    def draw(self, img, lt, d):
        if self.tile is None or lt < self.t_in: return
        im = self.tile['img']; h, w = im.shape[:2]
        for i, (x, off, r, sp) in enumerate(self.items):
            t = (lt - self.t_in - off * .5) % sp
            if lt - self.t_in < off * .5: continue
            y = -120 + (self.y_end + 120) * (t / sp)
            a = 1 - max(0, (y - (self.y_end - 120)) / 120)
            key = (i, int(lt * 6) % 6)
            if key not in self.rot:
                ang = r + 25 * math.sin((lt) * 3 + i)
                M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, 1.0); self.rot[key] = cv2.warpAffine(im, M, (w, h), borderValue=(0, 0, 0, 0))
            blend(img, self.rot[key], (x + 30 * math.sin(lt * 2 + i)) * 1.1 - w / 2, y * 1.1 - h / 2, max(0, a))

class Anim:
    """Elemento SVG que se dibuja con fases (k = 0..K-1) para animación de bucle (fuego, pantallas)."""
    world = True
    def __init__(self, fn, K=6, fps=8, t_in=0.0):
        self.tiles = [layer3(fn(k)) for k in range(K)]; self.fps, self.t_in = fps, t_in
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        t = self.tiles[int((lt - self.t_in) * self.fps) % len(self.tiles)]
        if t is not None: blend(img, t['img'], t['x'], t['y'], min(1, (lt - self.t_in) / .2))

class Slide:
    """SVG que entra/cruza de un lado a otro (coche que llega, grúa que se lleva el auto)."""
    world = True
    def __init__(self, svg, dx0, dx1, t_a=0.0, t_b=1.0, dy0=0, dy1=0, easef=True):
        self.t = layer3(svg); self.dx0, self.dx1, self.ta, self.tb, self.dy0, self.dy1, self.e = dx0, dx1, t_a, t_b, dy0, dy1, easef
    def draw(self, img, lt, d):
        if self.t is None: return
        p = min(1, max(0, (lt - self.ta) / max(.01, self.tb - self.ta))); p = ease(p) if self.e else p
        blend(img, self.t['img'], self.t['x'] + lerp(self.dx0, self.dx1, p) * 1.1, self.t['y'] + lerp(self.dy0, self.dy1, p) * 1.1)

class Shake:
    """Sacude un SVG (tenazas, sello) para dar vida."""
    world = True
    def __init__(self, svg, t_in=0, amp=6, f=9, anim_in=.3):
        self.t = layer3(svg); self.t_in, self.amp, self.f, self.ai = t_in, amp, f, anim_in
    def draw(self, img, lt, d):
        if self.t is None or lt < self.t_in: return
        a = min(1, (lt - self.t_in) / self.ai)
        dx = self.amp * math.sin(lt * self.f); dy = self.amp * .5 * math.cos(lt * self.f * 1.3)
        blend(img, self.t['img'], self.t['x'] + dx, self.t['y'] + dy, a)

# ------------------------------------------------------------------ mapas y gráficas oscuras
def _centroid(d):
    pts = np.array([float(v) for v in _re.findall(r'-?\d+\.?\d*', d)]).reshape(-1, 2)
    return pts[:, 0].mean(), pts[:, 1].mean()

_WC = {}
def wc(name):
    if name not in _WC:
        ds = [c['d'] for c in MAPS['world'] if c['n'] == name and c['d']]
        _WC[name] = _centroid(' '.join(ds))
    return _WC[name]

ESN = {'Mexico': 'MÉXICO', 'Argentina': 'ARGENTINA', 'Brazil': 'BRASIL', 'Chile': 'CHILE', 'Colombia': 'COLOMBIA', 'Peru': 'PERÚ', 'Turkey': 'TURQUÍA',
       'United Arab Emirates': 'EMIRATOS', 'Oman': 'OMÁN', 'Saudi Arabia': 'ARABIA SAUDITA', 'United States of America': 'ESTADOS UNIDOS'}
LOFF = {'Saudi Arabia': (-150, 40), 'Oman': (10, 40), 'United Arab Emirates': (14, -14), 'Peru': (-70, 20), 'Chile': (-80, 30), 'Colombia': (12, -12)}

def panel_world(t0, t1, seq, closed=(), cam=None, title='', pins=True):
    """Mapa mundial oscuro: los países se encienden en orden [(pais, t)], 'closed' se tachan [(pais, t)]."""
    base = ''.join(f'<path d="{c["d"]}" fill="#1c1826" stroke="#2c2638" stroke-width=".8"/>' for c in MAPS['world'] if c['d'])
    items = [(base, 0, 'fade')]
    for n, t in seq:
        ds = ''.join(f'<path d="{c["d"]}" fill="#5b2bb5" stroke="#d7b6ff" stroke-width="1.5"/>' for c in MAPS['world'] if c['n'] == n and c['d'])
        items.append((ds, t, 'fade'))
        if pins:
            x, y = wc(n)
            ox, oy = LOFF.get(n, (12, -10))
            items.append((f'<g><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#ffb830"/><text x="{x+ox:.0f}" y="{y+oy:.0f}" font-family="SLB UI" font-size="18" fill="#f5eeff">{ESN.get(n, n)}</text></g>', t + .1, 'pop'))
    for n, t in closed:
        x, y = wc(n)
        ds = ''.join(f'<path d="{c["d"]}" fill="#4a1030" stroke="#ff2d95" stroke-width="2"/>' for c in MAPS['world'] if c['n'] == n and c['d'])
        items.append((ds, t, 'fade'))
        items.append((f'<g><circle cx="{x:.0f}" cy="{y:.0f}" r="26" fill="#ff2d95"/><path d="M{x-12:.0f},{y-12:.0f} L{x+12:.0f},{y+12:.0f} M{x+12:.0f},{y-12:.0f} L{x-12:.0f},{y+12:.0f}" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>', t + .15, 'stamp'))
    if title: items.append((pill(960, 60, title, ACC, size=24), .05, 'pop'))
    sh = panel_shot(t0, t1, items, name='mundo', cam=cam or (1.0, 1.04, (.5, .5), (.5, .5)))
    return sh

def panel_bars(t0, t1, kicker, bars, source='', acc=ACC, title=''):
    """bars: [(etiqueta, valor_rel 0..1, texto, color, t_in)] — barras que crecen y cifra que cuenta."""
    n = len(bars); gap = 1200 / n; bw = min(200, gap * .62)
    items = [(frame(300, 210, 1320, 700, acc), 0, 'fade'), (pill(960, 195, kicker, acc), .05, 'pop'),
             ('<path d="M360,820 H1560" stroke="#3a3450" stroke-width="3"/>', .05, 'fade')]
    if title: items.append((f'<text x="960" y="290" text-anchor="middle" font-family="SLB UI" font-size="34" letter-spacing="4" fill="#cbb8ec">{title}</text>', .1, 'fade'))
    for i, (lab, v, txt, col, ti) in enumerate(bars):
        cx = 360 + gap * (i + .5)
        items.append((f'<text x="{cx:.0f}" y="870" text-anchor="middle" font-family="SLB Mono" font-size="26" fill="#cbb8ec">{lab}</text>', ti, 'up'))
    if source: items.append((f'<text x="960" y="960" text-anchor="middle" font-family="SLB Mono" font-size="22" letter-spacing="2" fill="#8f86a8">{source}</text>', .8, 'up'))
    sh = panel_shot(t0, t1, items, name='barras')
    sh.layers.insert(0, mg.Rays(960, 520, t_in=.1, amt=.12, r=900))
    def mk(i, lab, v, txt, col, ti):
        cx = (360 + gap * (i + .5)) * 1.1; c = tuple(int(q) for q in hexrgb(col)[::-1])
        def f(img, lt, d):
            if lt < ti: return
            p = ease(min(1, (lt - ti) / .8)); hh = 460 * v * p * 1.1
            x0, x1 = int((cx - bw * .55) * 16), int((cx + bw * .55) * 16); yb = int(820 * 1.1 * 16); yt = int((820 * 1.1 - hh) * 16)
            if hh > 1:
                cv2.rectangle(img, (x0, yt), (x1, yb), c, -1, cv2.LINE_AA, shift=4)
            has = bool(mg.NUM_RE.match(txt)); s_ = mg.roll_text(txt, p) if has else txt
            t, dx, dy, wc_, hc = roll_tile(s_, txt, 'anton', 70, '#f5eeff', 1)
            blend(img, t, cx - wc_ / 2 + dx, (820 * 1.1 - hh) - hc - 14 + dy, min(1, (lt - ti) / .2))
        fn = Fn(f); fn.roll = (ti, .8, bool(mg.NUM_RE.match(txt))); return fn
    for i, b in enumerate(bars): sh.layers.append(mk(i, *b))
    return sh

def panel_fall(t0, t1, kicker, top_lab, bot_lab, col='#ff2d95', pts=(.95, .98, .8, .55, .3, .12, .04), source=''):
    """Gráfica que se desploma con etiquetas de inicio y final."""
    sh = panel_line(t0, t1, kicker, '', list(pts), col)
    x0, y0 = 380, 780 - 420 * pts[0]; x1, y1 = 1540, 780 - 420 * pts[-1]
    sh.layers.append(LS(pill(x0 + 90, y0 - 70, top_lab, '#2ce5c3', size=26), .3, 'pop'))
    sh.layers.append(LS(pill(x1 - 110, y1 - 80, bot_lab, col, size=26), 1.6, 'stamp'))
    if source: sh.layers.append(LS(f'<text x="960" y="940" text-anchor="middle" font-family="SLB Mono" font-size="22" fill="#8f86a8">{source}</text>', 1.0, 'up'))
    sh.layers = [L_ for L_ in sh.layers if not (isinstance(L_, Layer) and L_.tile is None)]
    return sh

def panel_icon(t0, t1, svg, kicker='', big='', caption='', acc=ACC, rays=True, extra=(), numcol='#f5eeff', source=''):
    """Ícono grande ilustrado al centro + dato corto (poco texto)."""
    items = [(svg, .1, 'pop')]
    if kicker: items.append((pill(960, 120, kicker, acc, size=22), .05, 'pop'))
    if caption: items.append((f'<text x="960" y="980" text-anchor="middle" font-family="SLB UI" font-size="38" letter-spacing="4" fill="#cbb8ec">{caption}</text>', .6, 'up'))
    if source: items.append((f'<text x="960" y="1040" text-anchor="middle" font-family="SLB Mono" font-size="20" fill="#8f86a8">{source}</text>', .9, 'up'))
    items += list(extra)
    sh = panel_shot(t0, t1, items, name='icono')
    if rays: sh.layers.insert(0, mg.Rays(960, 540, t_in=.05, amt=.18, r=1000))
    if big:
        def f(img, lt, d):
            if lt < .4: return
            p = min(1, (lt - .4) / .9); has = bool(mg.NUM_RE.match(big))
            t, dx, dy, wc_, hc = roll_tile(mg.roll_text(big, p) if has else big, big, 'anton', 170, numcol, 2, glow=6, glowcol=acc)
            blend(img, t, 960 * 1.1 - wc_ / 2 + dx, 900 * 1.1 - hc + dy, min(1, (lt - .4) / .15))
        fn = Fn(f); fn.roll = (.4, .9, bool(mg.NUM_RE.match(big))); sh.layers.append(fn)
    return sh

def lupe_dark(t0, t1, title='', expr='shock', kicker='OJO'):
    items = []
    if title: items.append((title_box(960, 140, title, kicker, ACC, 46), 0, 'pop'))
    items.append((lupe(960, 620, 1.1, expr, ang=-12), .2, 'popbob'))
    sh = panel_shot(t0, t1, items, name='lupe'); sh.layers.insert(0, mg.Rays(960, 620, t_in=.05, amt=.3, r=1000)); return sh

def lupe_day(t0, t1, expr='shock', prop_svg='', title=''):
    items = []
    if title: items.append((f'<text x="960" y="190" text-anchor="middle" font-family="SLB Display" font-size="110" fill="#1e1a2e">{title}</text>', .05, 'focus'))
    items.append((lupe(760 if prop_svg else 960, 580, 1.0, expr, ang=-12), .1, 'popbob'))
    if prop_svg: items.append((prop_svg, .4, 'pop'))
    sh = inserto(t0, t1, items, name='lupe_dia'); sh.layers.insert(0, mg.Rays(960, 560, t_in=.05, amt=.16, col=(255, 200, 225), r=1200)); return sh

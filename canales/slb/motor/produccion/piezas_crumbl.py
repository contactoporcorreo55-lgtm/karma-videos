# Piezas propias para el video de Crumbl (Se Lo Buscaron). Todo dibujado por nosotros: sin logos ni fotos reales.
from piezas_kavak import *
import re as _re
import cuartos as _C
from cuartos import room, window, plant, ceiling_lamp, shade

ROSA = '#ff9cc2'; ROSA_D = '#e8649c'; ROSA_L = '#ffd3e4'; MASA = '#e9b77a'; MASA_D = '#c98d4c'; CHOC = '#4a2a1c'

# ------------------------------------------------------------------ galletas, cajas, tienda
def cookie(x, y, s=1, kind='choco', rot=0, bite=False):
    """Galleta gigante vista desde arriba. kind: choco | rosa | tajin | blanca | oscura."""
    base = {'choco': MASA, 'rosa': '#f3c79a', 'tajin': '#f0b06a', 'blanca': '#f2dcb3', 'oscura': '#6b3b26'}[kind]
    o = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><ellipse cx="6" cy="14" rx="128" ry="120" fill="#000" opacity=".14"/>'
    if bite:
        o += f'<path d="M-120,0 A120,120 0 1 1 84,86 Q70,60 90,40 Q60,40 66,12 Q40,10 46,-20 Q90,-30 118,-30 A120,120 0 0 0 -120,0Z" fill="{base}" stroke="{shade(base,.78)}" stroke-width="6"/>'
    else:
        o += f'<circle r="120" fill="{base}" stroke="{shade(base,.78)}" stroke-width="6"/>'
    o += f'<circle r="96" fill="{shade(base,1.06)}" opacity=".55"/>'
    if kind == 'rosa':
        o += '<path d="M-92,-20 Q-80,-96 0,-98 Q86,-96 94,-16 Q96,60 20,82 Q-60,96 -92,40Z" fill="#ffb8d4" stroke="#f08ab4" stroke-width="5"/>'
        o += ''.join(f'<rect x="{dx}" y="{dy}" width="16" height="6" rx="3" fill="{c}" transform="rotate({r} {dx} {dy})"/>' for dx, dy, r, c in ((-40, -40, 20, '#7b4dff'), (20, -60, -30, '#2ce5c3'), (40, 10, 50, '#ffb830'), (-30, 30, -10, '#ffffff'), (0, -10, 70, '#ff2d95')))
    elif kind == 'tajin':
        o += ''.join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#d9381e" opacity=".85"/>' for dx, dy, r in ((-50, -30, 9), (30, -60, 7), (60, 20, 10), (-20, 40, 8), (10, -10, 6), (-70, 20, 6), (40, 60, 7)))
        o += '<path d="M-40,-70 Q-10,-80 20,-70" stroke="#ffe066" stroke-width="10" fill="none" stroke-linecap="round"/>'
    elif kind == 'blanca':
        o += ''.join(f'<rect x="{dx-8}" y="{dy-6}" width="18" height="13" rx="3" fill="#fff8ec" stroke="#e5d3b0" stroke-width="2"/>' for dx, dy in ((-50, -30), (30, -60), (60, 20), (-20, 40), (10, -10)))
    else:
        cc = '#f2dcb3' if kind == 'oscura' else CHOC
        o += ''.join(f'<path d="M{dx-11},{dy+6} L{dx},{dy-10} L{dx+12},{dy+5} Q{dx},{dy+12} {dx-11},{dy+6}Z" fill="{cc}"/>' for dx, dy in ((-50, -30), (30, -60), (60, 20), (-20, 40), (10, -10), (-70, 20), (40, 64), (-30, -76), (76, -20)))
    return o + '</g>'

def pink_box(x, y, s=1, n=4, kinds=('choco', 'rosa', 'blanca', 'oscura'), lid=True, label='', rot=0):
    """Caja rosa alargada vista desde arriba con galletas en fila (genérica, sin logo)."""
    w = 290 * n + 60
    o = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="{-w/2+14}" y="-150" width="{w}" height="320" rx="26" fill="#000" opacity=".15"/>'
    o += f'<rect x="{-w/2}" y="-160" width="{w}" height="320" rx="26" fill="{ROSA}" stroke="{ROSA_D}" stroke-width="8"/><rect x="{-w/2+24}" y="-136" width="{w-48}" height="272" rx="18" fill="#fff4f8"/>'
    for i in range(n):
        o += cookie(-w / 2 + 175 + i * 290, 0, .95, kinds[i % len(kinds)], rot=i * 37)
    if lid:
        o += f'<path d="M{-w/2},-160 L{-w/2+40},-250 H{w/2-40} L{w/2},-160Z" fill="{ROSA_L}" stroke="{ROSA_D}" stroke-width="8"/>'
    if label:
        o += f'<text x="0" y="-188" text-anchor="middle" font-family="SLB Display" font-size="56" letter-spacing="6" fill="{ROSA_D}">{label}</text>'
    return o + '</g>'

def box_closed(x, y, s=1, rot=0):
    """Caja rosa cerrada vista de lado (para pilas, coches cargados, etc.)."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-200" y="-56" width="400" height="112" rx="16" fill="{ROSA}" stroke="{ROSA_D}" stroke-width="7"/>'
            f'<rect x="-200" y="-56" width="400" height="30" rx="14" fill="{ROSA_L}"/><circle cx="0" cy="10" r="26" fill="#ffffff" opacity=".85"/><path d="M-12,10 a12,12 0 1 0 24,0" stroke="{ROSA_D}" stroke-width="5" fill="none"/></g>')

def box_stack(x, y, n=5, s=.7):
    return ''.join(box_closed(x + ((i % 2) * 18 - 9) * s, y - i * 100 * s, s, rot=(i % 3 - 1) * 3) for i in range(n))

def store(x, y, s=1, sign='GALLETAS', lit=True, closed=False, sign_off=False):
    """Fachada de galletería genérica: letrero rosa, vitrina con galletas, puerta."""
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-330" y="-470" width="660" height="470" fill="#fbf3f6" stroke="#e2cfd8" stroke-width="6"/>'
    o += f'<rect x="-330" y="-470" width="660" height="40" fill="{ROSA_L}"/>'
    if not sign_off:
        o += f'<rect x="-250" y="-420" width="500" height="96" rx="48" fill="{ROSA if lit else "#c9b8c0"}" stroke="{ROSA_D if lit else "#9a8a92"}" stroke-width="6"/>'
        o += f'<text x="0" y="-354" text-anchor="middle" font-family="SLB Display" font-size="62" letter-spacing="6" fill="#ffffff">{sign}</text>'
    else:
        o += '<rect x="-250" y="-420" width="500" height="96" rx="48" fill="none" stroke="#d9c8d0" stroke-width="5" stroke-dasharray="14 12"/>'
        o += ''.join(f'<circle cx="{cx}" cy="-372" r="8" fill="#b9a8b0"/>' for cx in (-200, 200))
    o += f'<rect x="-290" y="-290" width="360" height="250" rx="10" fill="{"#ffe9f2" if lit else "#d6d0d8"}" stroke="#ffffff" stroke-width="10"/>'
    if lit and not closed:
        o += ''.join(cookie(-220 + i * 110, -170, .38, k) for i, k in enumerate(('choco', 'rosa', 'oscura', 'blanca')))
        o += '<rect x="-280" y="-120" width="340" height="16" fill="#f3c6d8"/>'
    o += f'<rect x="110" y="-290" width="180" height="290" rx="8" fill="{"#f7d6e4" if lit else "#c4bcc4"}" stroke="#ffffff" stroke-width="10"/><circle cx="260" cy="-140" r="9" fill="#e8b84f"/>'
    if closed:
        o += f'<g transform="rotate(-8 -110 -165)"><rect x="-260" y="-215" width="300" height="100" rx="10" fill="#ffffff" stroke="#d61f7f" stroke-width="6"/><text x="-110" y="-148" text-anchor="middle" font-family="SLB Display" font-size="56" fill="#d61f7f">CERRADO</text></g>'
        o += '<path d="M120,-280 L280,-10 M280,-280 L120,-10" stroke="#8f8790" stroke-width="10"/>'
    o += '<rect x="-350" y="-6" width="700" height="18" rx="6" fill="#d9cdd2"/>'
    return o + '</g>'

def store_row(y=1000, n=4, s=.62, closed=()):
    return ''.join(store(260 + i * 470, y, s, closed=i in closed, lit=i not in closed) for i in range(n))

def oven(x, y, s=1, glow=True):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-300" width="300" height="300" rx="16" fill="#c9ced8" stroke="#9aa1ad" stroke-width="6"/>'
            f'<rect x="-120" y="-250" width="240" height="160" rx="12" fill="{"#ffb347" if glow else "#3a3d48"}" stroke="#5b5f6e" stroke-width="8"/>'
            + (''.join(cookie(-70 + i * 70, -165, .2) for i in range(3)) if glow else '') +
            f'<rect x="-120" y="-70" width="240" height="20" rx="10" fill="#9aa1ad"/>' + ''.join(f'<circle cx="{cx}" cy="-280" r="10" fill="#5b5f6e"/>' for cx in (-90, -50, 90)) + '</g>')

def soda_cup(x, y, s=1, col='#7a3b2e', cream=True, big=False):
    k = 1.25 if big else 1
    o = f'<g transform="translate({x},{y}) scale({s*k})"><path d="M-110,-300 L-80,60 Q-78,80 -58,80 H58 Q78,80 80,60 L110,-300Z" fill="#e8f4fb" stroke="#9cc7de" stroke-width="6" opacity=".95"/>'
    o += f'<path d="M-104,-230 L-82,52 Q-80,70 -60,70 H60 Q80,70 82,52 L104,-230Z" fill="{col}"/>'
    if cream: o += '<path d="M-100,-200 Q-40,-240 0,-200 Q40,-160 100,-205" stroke="#f7efe2" stroke-width="22" fill="none" stroke-linecap="round"/>'
    o += ''.join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="#ffffff" opacity=".6"/>' for dx, dy in ((-40, -100), (30, -40), (-10, 10), (50, -150)))
    o += f'<rect x="-128" y="-330" width="256" height="40" rx="14" fill="#ffffff" stroke="#9cc7de" stroke-width="5"/><path d="M30,-330 L80,-470" stroke="{ROSA_D}" stroke-width="18" stroke-linecap="round"/>'
    return o + '</g>'

def cctv(x, y, s=1, rec=True):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 V60" stroke="#5b5f6e" stroke-width="14"/><rect x="-40" y="50" width="80" height="20" rx="6" fill="#5b5f6e"/>'
            f'<g transform="rotate(14)"><rect x="-150" y="-70" width="240" height="110" rx="20" fill="#e9ecf2" stroke="#9aa1ad" stroke-width="6"/><circle cx="-150" cy="-15" r="40" fill="#1e1a2e"/><circle cx="-150" cy="-15" r="16" fill="#5aa9e6"/></g>'
            + (f'<circle cx="70" cy="-90" r="16" fill="#ff2d4d"/><text x="100" y="-80" font-family="SLB UI" font-size="30" fill="#ff2d4d">REC</text>' if rec else '') + '</g>')

def fine_ticket(x, y, amount, reason, rot=-4, s=1):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-210" y="-150" width="420" height="300" rx="14" fill="#ffffff" stroke="#d61f7f" stroke-width="6"/>'
            f'<rect x="-210" y="-150" width="420" height="70" rx="14" fill="#d61f7f"/><rect x="-210" y="-100" width="420" height="20" fill="#d61f7f"/>'
            f'<text x="0" y="-102" text-anchor="middle" font-family="SLB UI" font-size="34" letter-spacing="6" fill="#ffffff">MULTA</text>'
            f'<text x="0" y="20" text-anchor="middle" font-family="SLB Display" font-size="96" fill="#1e1a2e">{amount}</text>'
            f'<text x="0" y="96" text-anchor="middle" font-family="SLB UI Semi" font-size="28" fill="#6b6680">{reason}</text>'
            + ''.join(f'<circle cx="{-190+i*38}" cy="150" r="10" fill="#f3ecf6"/>' for i in range(11)) + '</g>')

def hq(x, y, s=1, label='LA CENTRAL'):
    """Edificio corporativo de la central (genérico)."""
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-210" y="-620" width="420" height="620" fill="#e6e2f5" stroke="#b9b0d6" stroke-width="6"/>'
    o += ''.join(f'<rect x="{-170+c*90}" y="{-560+r*90}" width="60" height="60" fill="#bcd8ff" stroke="#ffffff" stroke-width="5"/>' for r in range(5) for c in range(4))
    o += f'<rect x="-60" y="-110" width="120" height="110" fill="#8f86b8"/><rect x="-240" y="-690" width="480" height="80" rx="14" fill="#1e1238"/>'
    o += f'<text x="0" y="-634" text-anchor="middle" font-family="SLB Display" font-size="50" letter-spacing="6" fill="#ffd27a">{label}</text>'
    return o + '</g>'

def coin(x, y, s=1, sym='$'):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="40" fill="#ffd27a" stroke="#d99a2b" stroke-width="7"/><text y="17" text-anchor="middle" font-family="SLB Display" font-size="50" fill="#a8743a">{sym}</text></g>'

def phone_vid(x, y, s=1, inner='', likes='9.8 M'):
    """Celular con un video vertical genérico (corazón, comentarios, compartir), sin marca."""
    scr = (f'<rect x="-136" y="-282" width="272" height="564" rx="30" fill="#1b1826"/>{inner}'
           f'<g transform="translate(104,40)"><path d="M0,10 C-26,-16 -26,-40 0,-28 C26,-40 26,-16 0,10Z" fill="#ff2d95"/><text y="34" text-anchor="middle" font-family="SLB UI" font-size="16" fill="#fff">{likes}</text>'
           '<rect x="-16" y="54" width="32" height="26" rx="8" fill="#ffffff"/><path d="M-14,104 L14,92 L-14,80Z" fill="#ffffff"/></g>'
           '<rect x="-116" y="214" width="150" height="14" rx="7" fill="#ffffff" opacity=".8"/><rect x="-116" y="238" width="100" height="12" rx="6" fill="#ffffff" opacity=".5"/>')
    return phone(x, y, s, scr)

def clock_big(x, y, s=1, label='CADA LUNES'):
    o = f'<g transform="translate({x},{y}) scale({s})"><circle r="200" fill="#ffffff" stroke="{ROSA_D}" stroke-width="26"/>'
    o += ''.join(f'<path d="M{170*math.cos(a):.1f},{170*math.sin(a):.1f} L{186*math.cos(a):.1f},{186*math.sin(a):.1f}" stroke="#1e1a2e" stroke-width="8"/>' for a in [k * math.pi / 6 for k in range(12)])
    o += '<circle r="16" fill="#ff2d95"/>'
    if label: o += f'<rect x="-150" y="230" width="300" height="70" rx="35" fill="#1e1238"/><text y="278" text-anchor="middle" font-family="SLB UI" font-size="34" letter-spacing="4" fill="#ffffff">{label}</text>'
    return o + '</g>'

class ClockHands:
    """Manecillas que giran rápido (reloj de la semana)."""
    world = True
    def __init__(self, x, y, s=1, speed=3.0, t_in=.2):
        self.x, self.y, self.s, self.sp, self.t_in = x * 1.1, y * 1.1, s * 1.1, speed, t_in
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        a = (lt - self.t_in) * self.sp; b = a / 12
        for ang, L, th in ((a, 150, 10), (b, 100, 16)):
            x2 = self.x + L * self.s * math.sin(ang); y2 = self.y - L * self.s * math.cos(ang)
            cv2.line(img, (int(self.x * 16), int(self.y * 16)), (int(x2 * 16), int(y2 * 16)), (46, 26, 30), int(th * self.s), cv2.LINE_AA, shift=4)

def contract_doc(x, y, w=620, h=780, title='CONTRATO DE FRANQUICIA', rows=(), rot=-2, head=ROSA_D):
    return doc_card(x, y, w, h, title, rows, rot=rot, head=head)

def pie10(x, y, r=210, frac=.1, col='#ff2d95', lab='10 %'):
    a = 2 * math.pi * frac; ex, ey = x + r * math.sin(a), y - r * math.cos(a)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{MASA}" stroke="{MASA_D}" stroke-width="8"/>'
            + ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="12" fill="{CHOC}"/>' for dx, dy in ((-80, 40), (60, 90), (-40, -80), (90, 10), (-110, -20)))
            + f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 0 1 {ex:.1f},{ey:.1f}Z" fill="{col}" stroke="#ffffff" stroke-width="6"/>'
            f'<text x="{x+r*.55:.0f}" y="{y-r*.72:.0f}" text-anchor="middle" font-family="SLB Display" font-size="54" fill="#ffffff" stroke="#1e1a2e" stroke-width="8" paint-order="stroke">{lab}</text>')

def vinyl(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="200" fill="#1b1826"/>' + ''.join(f'<circle r="{r}" fill="none" stroke="#2f2a3c" stroke-width="4"/>' for r in (170, 140, 110)) +
            f'<circle r="70" fill="#ff7a3d"/><circle r="12" fill="#1b1826"/></g>')

def note(x, y, s=1, col='#7b4dff'):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="30" ry="22" fill="{col}" transform="rotate(-20)"/><path d="M26,-6 V-120 Q60,-100 70,-70" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/></g>'

def gavel(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><g transform="rotate(-30)"><rect x="-40" y="-140" width="200" height="90" rx="16" fill="#a8663a"/><rect x="-60" y="-150" width="30" height="110" rx="8" fill="#8a4f2a"/>'
            f'<rect x="130" y="-150" width="30" height="110" rx="8" fill="#8a4f2a"/><rect x="40" y="-50" width="30" height="260" rx="12" fill="#c98d4c"/></g><rect x="-160" y="150" width="320" height="50" rx="14" fill="#8a4f2a"/></g>')

def chili(x, y, s=1, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-80,0 Q-60,-50 40,-40 Q90,-34 100,0 Q60,50 -40,30 Q-90,20 -80,0Z" fill="#d9381e"/><path d="M96,-10 Q120,-40 140,-30" stroke="#2fbf9b" stroke-width="14" fill="none" stroke-linecap="round"/></g>'

def wrecking(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-400 V-60" stroke="#3a3d48" stroke-width="8"/><circle cy="0" r="70" fill="#3a3d48"/><circle cx="-20" cy="-20" r="16" fill="#5b5f6e"/></g>')

def building_old(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-420" width="520" height="420" fill="#d8c3a5" stroke="#b49a78" stroke-width="6"/>'
            + ''.join(f'<rect x="{-220+c*120}" y="{-380+r*110}" width="80" height="70" fill="#9fb8c9" stroke="#ffffff" stroke-width="5"/>' for r in range(2) for c in range(4)) +
            f'<rect x="-200" y="-150" width="400" height="150" fill="#fbf3f6"/><rect x="-180" y="-140" width="360" height="56" rx="28" fill="{ROSA}"/>'
            f'<text x="0" y="-100" text-anchor="middle" font-family="SLB Display" font-size="36" fill="#ffffff">GALLETAS</text><rect x="-60" y="-70" width="120" height="70" fill="#f7d6e4"/>'
            '<path d="M-150,-300 L-90,-260 L-120,-230 M120,-390 L80,-330 L130,-300" stroke="#7a6a58" stroke-width="5" fill="none"/></g>')

def menu_board(x, y, s=1, title='SABORES DE LA SEMANA', kinds=('choco', 'rosa', 'tajin', 'oscura')):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-420" y="-200" width="840" height="400" rx="20" fill="#1e1a2e" stroke="#3a3450" stroke-width="10"/>'
    o += f'<text x="0" y="-130" text-anchor="middle" font-family="SLB UI" font-size="40" letter-spacing="6" fill="#ffd3e4">{title}</text>'
    o += ''.join(cookie(-300 + i * 200, 30, .55, k) for i, k in enumerate(kinds))
    return o + '</g>'

def dollar_sign(x, y, size=200, col='#2ca58d'):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="SLB Display" font-size="{size}" fill="{col}" stroke="#ffffff" stroke-width="10" paint-order="stroke">$</text>'

def arrow(x0, y0, x1, y1, col='#1e1a2e', w=12):
    ang = math.atan2(y1 - y0, x1 - x0); a1, a2 = ang + 2.6, ang - 2.6
    return (f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x1+40*math.cos(a1):.0f},{y1+40*math.sin(a1):.0f} L{x1},{y1} L{x1+40*math.cos(a2):.0f},{y1+40*math.sin(a2):.0f}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

def head_txt(txt, y=150, size=96, col='#1e1a2e', hl=None):
    """Titular grande arriba (para que ningún inserto se vea vacío)."""
    o = f'<text x="960" y="{y}" text-anchor="middle" font-family="SLB Display" font-size="{size}" letter-spacing="3" fill="{col}">{txt}</text>'
    if hl: o = f'<rect x="{960-len(txt)*size*.3:.0f}" y="{y-size*.28:.0f}" width="{len(txt)*size*.6:.0f}" height="{size*.34:.0f}" fill="{hl}" opacity=".55"/>' + o
    return o

# ------------------------------------------------------------------ animaciones
class Flow:
    """Monedas que viajan por una ruta (de las tiendas a la central)."""
    world = True
    def __init__(self, pts, n=8, period=2.2, t_in=.4, s=.8, sym='$'):
        self.pts = np.array(pts, float); self.n, self.per, self.t_in = n, period, t_in
        self.tile = layer3(coin(960, 540, s, sym))
        seg = np.sqrt(((self.pts[1:] - self.pts[:-1]) ** 2).sum(1)); self.cum = np.concatenate([[0], np.cumsum(seg)]); self.L = self.cum[-1]
    def at(self, u):
        d = u * self.L; i = min(len(self.cum) - 2, np.searchsorted(self.cum, d, 'right') - 1); f = (d - self.cum[i]) / max(1e-6, self.cum[i + 1] - self.cum[i])
        return self.pts[i] + (self.pts[i + 1] - self.pts[i]) * f
    def draw(self, img, lt, d):
        if self.tile is None or lt < self.t_in: return
        im = self.tile['img']; h, w = im.shape[:2]
        for k in range(self.n):
            u = ((lt - self.t_in) / self.per + k / self.n)
            if (lt - self.t_in) / self.per < k / self.n * 0: continue
            u %= 1; x, y = self.at(u); a = min(1, u / .08, (1 - u) / .08)
            blend(img, im, x * 1.1 - w / 2, y * 1.1 - h / 2, max(0, a))

class Bob:
    """SVG que flota (sube y baja suave) para que nada se vea quieto."""
    world = True
    def __init__(self, svg, t_in=0, amp=10, f=2.2, ph=0, anim_in=.35):
        self.t = layer3(svg); self.t_in, self.amp, self.f, self.ph, self.ai = t_in, amp, f, ph, anim_in
    def draw(self, img, lt, d):
        if self.t is None or lt < self.t_in: return
        p = min(1, (lt - self.t_in) / self.ai); s = .6 + .4 * eob(p)
        im = self.t['img']; h, w = im.shape[:2]
        dy = self.amp * math.sin((lt) * self.f + self.ph)
        blend(img, im, self.t['x'] + w * (1 - s) / 2, self.t['y'] + h * (1 - s) / 2 + dy, min(1, p * 3), s)

class Spin:
    """SVG que gira lento alrededor de su centro (galleta, disco)."""
    world = True
    def __init__(self, svg, t_in=0, speed=40, K=24):
        self.t_in, self.sp = t_in, speed
        t = layer3(svg); self.t = t
        if t is not None:
            im = t['img']; h, w = im.shape[:2]; D = int(math.hypot(w, h)) + 4
            pad = np.zeros((D, D, 4), np.uint8); oy, ox = (D - h) // 2, (D - w) // 2; pad[oy:oy + h, ox:ox + w] = im
            self.frames = [cv2.warpAffine(pad, cv2.getRotationMatrix2D((D / 2, D / 2), k * 360 / K, 1), (D, D), borderValue=(0, 0, 0, 0)) for k in range(K)]
            self.cx, self.cy, self.D, self.K = t['x'] + w / 2, t['y'] + h / 2, D, K
    def draw(self, img, lt, d):
        if self.t is None or lt < self.t_in: return
        k = int(((lt - self.t_in) * self.sp / 360 * self.K)) % self.K
        a = min(1, (lt - self.t_in) / .25)
        blend(img, self.frames[k], self.cx - self.D / 2, self.cy - self.D / 2, a)

class Rise:
    """SVG que sube y sale de cuadro (letrero que se descuelga)."""
    world = True
    def __init__(self, svg, t_a=.6, t_b=2.0, dy=-700):
        self.t = layer3(svg); self.ta, self.tb, self.dy = t_a, t_b, dy
    def draw(self, img, lt, d):
        if self.t is None: return
        p = ease(min(1, max(0, (lt - self.ta) / max(.01, self.tb - self.ta))))
        blend(img, self.t['img'], self.t['x'], self.t['y'] + self.dy * p * 1.1, 1 - max(0, p - .85) / .15)

# ------------------------------------------------------------------ fondos nuevos
def bg_galleteria():
    """Interior de galletería: paredes rosas, mostrador con vitrina y cocina a la vista con hornos."""
    o = room('#fde7ef', '#f9d6e3', '#e9c9d4', horizon=770, planks=False)
    o += '<rect x="0" y="120" width="1920" height="40" fill="#ffc2da"/>'
    o += ''.join(oven(x, 560, .78) for x in (330, 600, 1320, 1590))
    o += menu_board(960, 330, .78)
    o += '<rect x="120" y="600" width="1680" height="170" rx="10" fill="#ffffff" stroke="#f2bcd2" stroke-width="6"/><rect x="100" y="580" width="1720" height="30" rx="10" fill="#ffd3e4"/>'
    o += ''.join(cookie(240 + i * 180, 690, .4, ('choco', 'rosa', 'oscura', 'blanca', 'tajin')[i % 5]) for i in range(9))
    o += '<rect x="120" y="610" width="1680" height="40" fill="#e8f4fb" opacity=".6"/>'
    o += ceiling_lamp(560, 0, 30, '#ffffff') + ceiling_lamp(1360, 0, 30, '#ffffff')
    return o

def bg_tribunal():
    o = room('#efe6d8', '#e2d4bd', '#b9a27f', horizon=770, planks=True)
    o += ''.join(f'<rect x="{x}" y="160" width="140" height="440" fill="#c9a77a" stroke="#a8875e" stroke-width="6"/>' for x in (120, 1660))
    o += '<rect x="560" y="380" width="800" height="300" fill="#a8663a"/><rect x="540" y="360" width="840" height="40" rx="8" fill="#c98d4c"/>'
    o += '<circle cx="960" cy="230" r="90" fill="#ffd27a" stroke="#c99a3b" stroke-width="10"/><path d="M900,230 H1020 M960,170 V290 M915,200 L1005,260" stroke="#c99a3b" stroke-width="8"/>'
    o += '<rect x="260" y="620" width="300" height="150" fill="#b77a4c"/><rect x="1360" y="620" width="300" height="150" fill="#b77a4c"/>'
    return o

def bg_bodega():
    """Local vacío / en renta (cierre)."""
    o = room('#e8e4ea', '#d9d4dc', '#bdb6c2', horizon=770, planks=False)
    o += window(140, 180, 600, 420, (3, 2), city=True) + window(1180, 180, 600, 420, (3, 2), city=True)
    o += '<rect x="820" y="300" width="280" height="460" fill="#a8a2b0"/><rect x="860" y="400" width="200" height="110" rx="8" fill="#ffffff" stroke="#d61f7f" stroke-width="6"/><text x="960" y="470" text-anchor="middle" font-family="SLB Display" font-size="50" fill="#d61f7f">SE RENTA</text>'
    o += ''.join(f'<rect x="{x}" y="700" width="120" height="70" fill="#c9a77a" stroke="#a8875e" stroke-width="4"/>' for x in (300, 460, 1400))
    return o

_C.BGS3.update({'galleteria': bg_galleteria, 'tribunal': bg_tribunal, 'bodega': bg_bodega})

# ------------------------------------------------------------------ cuadrícula (plantilla tipo pizarrón)
_GRID = {}
def grid_bg():
    if 'g' not in _GRID:
        body = '<rect width="1920" height="1080" fill="#f7f4ec"/>'
        body += ''.join(f'<path d="M{x},0 V1080" stroke="#9fc4e8" stroke-width="{3 if x % 240 == 0 else 1.4}" opacity=".75"/>' for x in range(0, 1921, 48))
        body += ''.join(f'<path d="M0,{y} H1920" stroke="#9fc4e8" stroke-width="{3 if y % 240 == 0 else 1.4}" opacity=".75"/>' for y in range(0, 1081, 48))
        body += '<path d="M150,0 V1080" stroke="#ff8fb3" stroke-width="4" opacity=".8"/>'
        im = rsvg3(body, WW, WH, '0 0 1920 1080')[..., :3].copy()
        _GRID['g'] = im
    return _GRID['g'].copy()

def grid_shot(t0, t1, items=(), extra=(), screen=(), name='cuadricula', cam=(1.0, 1.05, (.5, .5), (.51, .5))):
    sh = Shot(t0, t1, grid_bg(), [LS(s, t, a) for s, t, a in items] + list(extra), screen=list(screen), cam=cam, name=name)
    sh.postfn = lambda fr, i: day_post(fr, i, bloom=.08); sh.kind = 'papel'
    return sh

def marker(txt, x, y, size=60, col='#1e1a2e', rot=0):
    return f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="SLB Display" font-size="{size}" letter-spacing="2" fill="{col}">{txt}</text>'

def hl_box(x, y, w, h, col='#ffe066'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" opacity=".7" transform="rotate(-1 {x} {y})"/>'

def scr_layer(body, t_in=0.0, anim='pop'):
    lay = svg_layer(body); lay['x'] = lay['x'] / 1.1; lay['y'] = lay['y'] / 1.1
    lay['img'] = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    return Layer(lay, t_in, anim, .35, world=False)

# ------------------------------------------------------------------ mapas
def _cent(name):
    ds = ' '.join(s_['d'] for s_ in MAPS['us_states'] if s_['name'] == name)
    pts = np.array([float(v) for v in _re.findall(r'-?\d+\.?\d*', ds)]).reshape(-1, 2); return pts[:, 0].mean(), pts[:, 1].mean()

ESTADOS = {'Utah': 'YUTA', 'Alabama': 'ALABAMA', 'Kentucky': 'KENTUCKY', 'Ohio': 'OHIO', 'Texas': 'TEXAS', 'New York': 'NUEVA YORK', 'California': 'CALIFORNIA', 'Florida': 'FLORIDA', 'Arizona': 'ARIZONA', 'Idaho': 'IDAHO'}
def panel_us(t0, t1, seq=(), dots=0, title='', closed=(), cam=None, dots_t=.3, dots_col='#ff9cc2'):
    """Mapa de EE. UU. oscuro: estados que se encienden [(estado, t)], puntitos rosas (tiendas) que aparecen, cierres tachados."""
    base = ''.join(f'<path d="{s_["d"]}" fill="#1c1826" stroke="#3a2f52" stroke-width="1.5"/>' for s_ in MAPS['us_states'])
    items = [(base, 0, 'fade')]
    for n, t in seq:
        ds = ''.join(f'<path d="{s_["d"]}" fill="#5b2bb5" stroke="#d7b6ff" stroke-width="2"/>' for s_ in MAPS['us_states'] if s_['name'] == n)
        x, y = _cent(n)
        items += [(ds, t, 'fade'), (f'<g><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#ffb830"/>' + pill(x, y + 18, ESTADOS.get(n, n.upper()), '#a646ff', size=22) + '</g>', t + .1, 'pop')]
    for n, t in closed:
        x, y = _cent(n)
        items.append((f'<g><circle cx="{x:.0f}" cy="{y:.0f}" r="30" fill="#ff2d95"/><path d="M{x-14:.0f},{y-14:.0f} L{x+14:.0f},{y+14:.0f} M{x+14:.0f},{y-14:.0f} L{x-14:.0f},{y+14:.0f}" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>', t, 'stamp'))
    sh = panel_shot(t0, t1, items, name='mapa_us', cam=cam or (1.0, 1.06, (.5, .5), (.5, .5)))
    if title: sh.screen.append(scr_layer(pill(960, 40, title, '#a646ff', size=30), .05))
    if dots:
        rr = np.random.default_rng(5); allp = ' '.join(s_['d'] for s_ in MAPS['us_states'])
        nums = np.array([float(v) for v in _re.findall(r'-?\d+\.?\d*', allp)]).reshape(-1, 2)
        pts = nums[rr.integers(0, len(nums), dots)] + rr.uniform(-18, 18, (dots, 2))
        c = tuple(int(v) for v in hexrgb(dots_col)[::-1])
        def f(img, lt, d, pts=pts):
            n = int(len(pts) * min(1, max(0, (lt - dots_t) / 1.4)))
            for (x, y) in pts[:n]: cv2.circle(img, (int(x * 1.1 * 16), int(y * 1.1 * 16)), (6 if len(pts) > 40 else 11) * 16, c, -1, cv2.LINE_AA, shift=4)
        sh.layers.append(Fn(f))
    return sh

def panel_mx(t0, t1, pins=(('cdmx', 'CIUDAD DE MÉXICO', .6),), title=''):
    nb = ''.join(f'<path d="{d}" fill="#141020" stroke="#2c2638" stroke-width="2"/>' for d in MAPS['mexico_nb'])
    items = [(nb, 0, 'fade'), (f'<path d="{MAPS["mexico"]}" fill="#1e1238" stroke="#a646ff" stroke-width="5" filter="url(#glow2)"/>', .1, 'fade')]
    sh = panel_shot(t0, t1, items, name='mapa_mx2', cam=(1.0, 1.1, (.5, .5), (.48, .5)))
    for k, lab, t in pins:
        x, y = MAPS['mx_pins'][k]
        sh.layers.append(LS(f'<g><path d="M{x},{y} L{x+160},{y-120} H{x+560}" stroke="#f5eeff" stroke-width="3" fill="none"/>' + pill(x + 380, y - 170, lab, '#ff2d95', size=28) + '</g>', t, 'pop'))
        sh.layers.append(LS(box_closed(x, y - 60, .35), t + .2, 'popbob'))
        sh.layers.append(mg.PinPulse(x, y, t, col=(149, 45, 255)))
    if title: sh.layers.append(LS(pill(960, 70, title, '#a646ff', size=28), .05, 'pop'))
    return sh

# ------------------------------------------------------------------ personajes del video
JASON = dict(top='#2a2540', style='suit', hair='short', hair_col='#2f2219', pants='#2a2540', accent=ROSA)
SAWYER = dict(top='#ff9cc2', style='hoodie', hair='cap', hair_col='#4a2f1f', pants='#3a3550')
DUENA = dict(top='#7b4dff', style='dress', hair='long', hair_col='#2f2219')
DUENO = dict(top='#5aa9e6', style='shirt', hair='short', hair_col='#2f2219', pants='#2f3a5a')
EMPL = [dict(top=ROSA, style='shirt', hair='bun', hair_col='#2f2219', pants='#3a3550'), dict(top=ROSA, style='shirt', hair='short', hair_col='#8a4b2a', pants='#3a3550'),
        dict(top=ROSA, style='shirt', hair='long', hair_col='#4a2f1f', pants='#3a3550')]
FAN = [dict(top='#2ce5c3', style='hoodie', hair='short', hair_col='#2f2219', pants='#2f3a5a'), dict(top='#ffb830', style='jacket', hair='long', hair_col='#8a4b2a', pants='#3a3550'),
       dict(top='#9b8cff', style='hoodie', hair='beanie', hair_col='#2a2a34', pants='#2a2a34'), dict(top='#f28c5b', style='shirt', hair='bun', hair_col='#2f2219', pants='#4a5a8a'),
       dict(top='#5aa9e6', style='jacket', hair='short', hair_col='#4a2f1f', pants='#3a3550')]
EJEC = dict(top='#1e1a2e', style='suit', hair='short', hair_col='#8a8a8a', pants='#1e1a2e', accent='#ffb830')
JUEZ = dict(top='#1e1a2e', style='suit', hair='short', hair_col='#d9d9d9', pants='#1e1a2e', accent='#1e1a2e')

# --- copiadas del motor de Kavak ---
class Confetti:
    world = True
    def __init__(self, t_in=.3, n=90, seed=2):
        rng = np.random.default_rng(seed)
        self.p = [(rng.uniform(300, 1700), rng.uniform(-300, 0), rng.uniform(140, 260), rng.uniform(-1, 1), tuple(int(v) for v in hexrgb(rng.choice(['#ff2d95', '#ffb830', '#2ce5c3', '#a646ff']))[::-1])) for _ in range(n)]
        self.t_in = t_in
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        t = lt - self.t_in
        for x, y0, v, w, c in self.p:
            y = y0 + v * t * 2.2; xx = x + 30 * math.sin(t * 3 + w * 5)
            if 0 < y < 1080:
                a = .5 + .5 * math.sin(t * 8 + w * 9)
                cv2.rectangle(img, (int(xx * 1.1), int(y * 1.1)), (int(xx * 1.1 + 14), int(y * 1.1 + 6 + 10 * a)), c, -1)

class Checks:
    """Palomitas/X que aparecen una a una sobre una fila de coches."""
    world = True
    def __init__(self, xs, y, t0=.4, step=.35, col='#2ce5c3', mark='✓', r=40):
        pts = [(x, y) if not isinstance(x, tuple) else x for x in xs]
        self.tiles = [layer3(f'<g><circle cx="{x}" cy="{yy}" r="{r}" fill="{col}"/><text x="{x}" y="{yy+r*.42:.0f}" text-anchor="middle" font-family="SLB UI" font-size="{int(r*1.2)}" fill="#ffffff">{mark}</text></g>') for x, yy in pts]
        self.t0, self.step = t0, step
    def draw(self, img, lt, d):
        for i, t in enumerate(self.tiles):
            ti = self.t0 + i * self.step
            if lt >= ti and t is not None:
                p = eob(min(1, (lt - ti) / .3)); h, w = t['img'].shape[:2]; s = .5 + .5 * p
                blend(img, t['img'], t['x'] + w * (1 - s) / 2, t['y'] + h * (1 - s) / 2, min(1, (lt - ti) / .15), s)


def crack(x, y, s=1):
    return f'<path transform="translate({x},{y}) scale({s})" d="M-300,-200 L-120,-60 L-180,20 L20,120 L-40,200 L160,320 M-120,-60 L60,-120 L140,-40 M20,120 L200,60" stroke="#1e1a2e" stroke-width="10" fill="none" stroke-linejoin="round"/>'

# Guion de planos — Se Lo Buscaron · "A Kavak (por fin) le está llegando su KARMA…" · formato C (documental ilustrado).
# Cada plano se ancla a una frase del guion (tiempos de la narración). Escenas de día con personajes + paneles oscuros + expediente.
from piezas_kavak import *
from tiempos import T, END
import mg

# ------------------------------------------------------------------ piezas extra
def pickup(x, y, s=1, col='#c0392b', flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><ellipse cx="0" cy="4" rx="170" ry="14" fill="#000" opacity=".15"/>'
            f'<path d="M-170,-20 V-70 H-10 V-120 Q-10,-130 0,-130 H80 Q110,-130 126,-100 L160,-72 Q172,-62 172,-24 Q170,-8 156,-8 H-158 Q-170,-8 -170,-20Z" fill="{col}"/>'
            f'<path d="M8,-120 H76 Q96,-120 108,-96 L118,-78 H8Z" fill="#cfe8f6"/><path d="M-170,-70 H-10" stroke="{shade(col,.7)}" stroke-width="5"/>'
            f'<circle cx="-100" cy="-8" r="32" fill="#25222e"/><circle cx="-100" cy="-8" r="14" fill="#bdbac8"/><circle cx="110" cy="-8" r="32" fill="#25222e"/><circle cx="110" cy="-8" r="14" fill="#bdbac8"/></g>')

def suv(x, y, s=1, col='#3b6fd6', flip=False):
    return car_side(x, y, s * 1.08, col, flip) + f'<rect x="{x-60*s}" y="{y-128*s}" width="{120*s}" height="10" rx="5" fill="#2a2440"/>'

def sale_sign(x, y): return f'<g transform="rotate(-6 {x} {y})"><rect x="{x-80}" y="{y-36}" width="160" height="72" rx="6" fill="#ffffff" stroke="#d61f7f" stroke-width="5"/><text x="{x}" y="{y+16}" text-anchor="middle" font-family="SLB Display" font-size="42" fill="#d61f7f">SE VENDE</text></g>'

def suitcase(x, y): return f'<g><rect x="{x-50}" y="{y-80}" width="100" height="80" rx="10" fill="#c97b3b"/><path d="M{x-20},{y-80} v-16 h40 v16" stroke="#8a5222" stroke-width="7" fill="none"/></g>'

def keys_icon(x, y, s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="40" fill="none" stroke="#ffb830" stroke-width="14"/><path d="M30,20 L120,100 M90,72 l20,-20 M108,88 l20,-20" stroke="#ffb830" stroke-width="14" stroke-linecap="round"/></g>'

def gift(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-80" width="300" height="220" rx="12" fill="#a646ff"/><rect x="-170" y="-130" width="340" height="70" rx="12" fill="#c58bff"/>'
            f'<rect x="-22" y="-130" width="44" height="270" fill="#ffb830"/><path d="M0,-130 q-90,-90 -120,-20 q40,30 120,20 q90,-90 120,-20 q-40,30 -120,20" fill="#ffb830"/></g>')

def jersey(x, y, s=1, col='#2e9e5b'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,-150 L-170,-100 L-130,-20 L-100,-40 V150 H100 V-40 L130,-20 L170,-100 L90,-150 Q0,-100 -90,-150Z" fill="{col}"/>'
            f'<path d="M-40,-140 Q0,-100 40,-140" stroke="#ffffff" stroke-width="10" fill="none"/><text x="0" y="60" text-anchor="middle" font-family="SLB Display" font-size="130" fill="#ffffff">1</text></g>')

def mic(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-50" y="-200" width="100" height="170" rx="50" fill="#3a3d48"/><path d="M-50,-140 h100 M-50,-110 h100 M-50,-80 h100" stroke="#5b5f6e" stroke-width="6"/>'
            f'<path d="M-80,-90 Q-80,10 0,10 Q80,10 80,-90" stroke="#3a3d48" stroke-width="12" fill="none"/><path d="M0,10 V90 M-60,90 H60" stroke="#3a3d48" stroke-width="12"/></g>')

def flask(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-180 V-80 L-120,90 Q-130,120 -100,120 H100 Q130,120 120,90 L30,-80 V-180Z" fill="#e8f2f7" stroke="#2a2440" stroke-width="8"/>'
            f'<path d="M-92,40 L92,40 L112,90 Q116,108 96,108 H-96 Q-116,108 -112,90Z" fill="#a646ff"/><circle cx="-20" cy="0" r="12" fill="#c58bff"/><circle cx="20" cy="-30" r="8" fill="#c58bff"/><rect x="-44" y="-196" width="88" height="22" rx="8" fill="#2a2440"/></g>')

def laptop_call(x, y, s=1):
    faces = ''
    for i, (fx, fy) in enumerate(((-150, -170), (50, -170), (-150, -40), (50, -40))):
        faces += f'<rect x="{fx}" y="{fy}" width="190" height="120" rx="8" fill="{["#dfe7f5","#f5e6df","#e6f5df","#efe2f7"][i]}"/><circle cx="{fx+95}" cy="{fy+60}" r="34" fill="#0c0a12"/><circle cx="{fx+83}" cy="{fy+54}" r="6" fill="#fff"/><circle cx="{fx+107}" cy="{fy+54}" r="6" fill="#fff"/><path d="M{fx+82},{fy+80} Q{fx+95},{fy+70} {fx+108},{fy+80}" stroke="#fff" stroke-width="4" fill="none"/>'
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-220" width="440" height="300" rx="14" fill="#1b1826"/>{faces}'
            f'<path d="M-260,80 H300 L270,120 H-230Z" fill="#5b5f6e"/></g>')

def tower(x, y, s=1):
    cars = ''.join(car_side(0, -60 - k * 120, .42, c) for k, c in enumerate(('#ff7a59', '#4f8fe6', '#2fbf9b', '#ffb830', '#d61f7f')))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-700" width="240" height="700" fill="#d9ecf7" stroke="#8fb3cc" stroke-width="8"/>'
            + ''.join(f'<path d="M-120,{-120*k} H120" stroke="#8fb3cc" stroke-width="6"/>' for k in range(1, 6)) + cars + '</g>')

def crack(x, y, s=1):
    return f'<path transform="translate({x},{y}) scale({s})" d="M-300,-200 L-120,-60 L-180,20 L20,120 L-40,200 L160,320 M-120,-60 L60,-120 L140,-40 M20,120 L200,60" stroke="#1e1a2e" stroke-width="10" fill="none" stroke-linejoin="round"/>'

def pie(x, y, r=230, frac=.01, col='#ff2d95'):
    a = 2 * math.pi * frac; ex, ey = x + r * math.sin(a), y - r * math.cos(a)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2a2438" stroke="#3a3450" stroke-width="4"/>'
            f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 0 1 {ex:.1f},{ey:.1f}Z" fill="{col}"/><path d="M{x},{y} L{x},{y-r-30}" stroke="{col}" stroke-width="5"/>')

def medal(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,-200 L-20,-60 M60,-200 L20,-60" stroke="#a646ff" stroke-width="40"/>'
            f'<circle cx="0" cy="20" r="110" fill="#ffd27a" stroke="#d99a2b" stroke-width="10"/><path d="M-40,20 L-10,50 L50,-20" stroke="#7a5a1a" stroke-width="16" fill="none" stroke-linecap="round"/></g>')

def cycle_arrows(cx=960, cy=560, r=300):
    o = ''
    for k in range(3):
        a0 = math.radians(k * 120 - 80); a1 = math.radians(k * 120 + 10)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0); x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        o += f'<path d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f}" stroke="#a646ff" stroke-width="16" fill="none"/>'
        ax, ay = math.cos(a1 + math.pi / 2), math.sin(a1 + math.pi / 2)
        o += f'<path d="M{x1-ax*-0:.0f},{y1:.0f} l{-ax*40+ay*24:.0f},{-ay*40-ax*24:.0f} M{x1:.0f},{y1:.0f} l{-ax*40-ay*24:.0f},{-ay*40+ax*24:.0f}" stroke="#a646ff" stroke-width="16" stroke-linecap="round"/>'
    return o

def org_chart():
    o = '<path d="M960,300 V380 M560,380 H1360 M560,380 V440 M960,380 V440 M1360,380 V440" stroke="#2a2440" stroke-width="6" fill="none"/>'
    for x, y, c in ((960, 230, '#7b4dff'), (560, 500, '#d8d2ea'), (960, 500, '#d8d2ea'), (1360, 500, '#ffb830')):
        o += f'<rect x="{x-150}" y="{y-70}" width="300" height="140" rx="16" fill="#ffffff" stroke="{c}" stroke-width="6"/><circle cx="{x}" cy="{y-8}" r="34" fill="#0c0a12"/><rect x="{x-60}" y="{y+34}" width="120" height="16" rx="8" fill="{c}"/>'
    return o

def thumbs(x, y, n=6, w=1600, col='#2ce5c3', mark='✓'):
    o = ''
    for i in range(n):
        cx = x - w / 2 + w / (n - 1) * i
        o += f'<g><circle cx="{cx:.0f}" cy="{y}" r="38" fill="{col}"/><text x="{cx:.0f}" y="{y+16}" text-anchor="middle" font-family="SLB UI" font-size="44" fill="#ffffff">{mark}</text></g>'
    return o

def grid_phones():
    return ''.join(phone(260 + c * 280, 260 + r * 330, .42, app_listing('App', '$', '')) for r in range(2) for c in range(6))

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

def bigcheck(x, y, r=110): return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#2ca58d"/><path d="M{x-r*.45},{y} L{x-r*.1},{y+r*.36} L{x+r*.5},{y-r*.36}" stroke="#fff" stroke-width="{r*.24}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def xmark(x, y, r=60): return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#d61f7f"/><path d="M{x-r*.42},{y-r*.42} L{x+r*.42},{y+r*.42} M{x+r*.42},{y-r*.42} L{x-r*.42},{y+r*.42}" stroke="#fff" stroke-width="{r*.22}" stroke-linecap="round"/></g>'
def qmark_big(x, y, s=1, col='#a646ff'): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="SLB Display" font-size="{int(260*s)}" fill="{col}">?</text>'

SHADY = dict(top='#5b5f6e', style='jacket', hair='beanie', hair_col='#2a2a34', pants='#2a2a34', accent='#3a3d48')
HERMANA = dict(top='#ff7cc0', style='dress', hair='long', hair_col='#2f2219')
SOCIO = dict(top='#9b8cff', style='shirt', hair='short', hair_col='#8a4b2a', pants='#2f3a5a')

# ------------------------------------------------------------------ fábricas cortas
def E(bg, actors=(), props=(), screen=(), cam=None, name='', over=()):
    return lambda a, b: escena(a, b, bg, actors, over=over, screen=screen, cam=cam, name=name, props=props)

def I(items=(), extra=(), screen=(), cam=None, name='', rays=False):
    def f(a, b):
        sh = inserto(a, b, items, screen=screen, name=name, **({'cam': cam} if cam else {}))
        sh.layers += list(extra)
        if rays: sh.layers.insert(0, mg.Rays(960, 540, t_in=.05, amt=.16, col=(255, 200, 225), r=1200))
        return sh
    return f

def PP(bg, keys=(), screen=(), name='', **kw):
    kw = {k: v for k, v in kw.items() if k in ('top', 'style', 'hair', 'hair_col')}
    return lambda a, b: primer_plano(a, b, bg, keys=keys, screen=screen, name=name, **kw)

def PAPER(lines=(), items=(), pol=(), name='papel'):
    return lambda a, b: paper_shot(a, b, serif_lines=lines, items=items, polaroids=pol, name=name)

def PN(*a, **k): return lambda t0, t1: panel_number(t0, t1, *a, **k)
def PI(*a, **k): return lambda t0, t1: panel_icon(t0, t1, *a, **k)
def PB(*a, **k): return lambda t0, t1: panel_bars(t0, t1, *a, **k)
def PW(*a, **k): return lambda t0, t1: panel_world(t0, t1, *a, **k)
def PQ(*a, **k): return lambda t0, t1: panel_quote(t0, t1, *a, **k)
def PC(*a, **k): return lambda t0, t1: panel_compare(t0, t1, *a, **k)
def PL(*a, **k): return lambda t0, t1: panel_list(t0, t1, *a, **k)
def LD(*a, **k): return lambda t0, t1: lupe_dark(t0, t1, *a, **k)
def LY(*a, **k): return lambda t0, t1: lupe_day(t0, t1, *a, **k)

def crab_panel(title='AUTOS CANGREJO', kicker='APODO INTERNO'):
    def f(a, b):
        sh = panel_shot(a, b, [(title_box(960, 110, title, kicker, '#ff2d95', 50), .6, 'pop')], name='cangrejo', cam=(1.0, 1.08, (.5, .55), (.5, .52)))
        sh.layers.insert(0, mg.Rays(960, 640, t_in=.05, amt=.3, r=1100, col=(149, 45, 255)))
        sh.layers.append(Shake(claws(960, 860, 1.7), t_in=.1, amp=7, f=7))
        sh.layers.append(LS(car_side(960, 860, 1.7, '#7b4dff'), .1, 'pop'))
        return sh
    return f

def burn_panel(big='$1,000,000', caption='CADA DÍA', source=''):
    def f(a, b):
        sh = panel_icon(a, b, '', '', big, caption, source=source, numcol='#ffd27a', acc='#ff7a3d')
        sh.layers = [L_ for L_ in sh.layers if not (isinstance(L_, Layer) and L_.tile is None)]
        sh.layers.insert(1, Anim(lambda k: flames(960, 760, 1.5, k), K=8, fps=10, t_in=.05))
        sh.layers.insert(2, Falling(16, 640, 1280, 720, t_in=.05))
        return sh
    return f

def two_icons(left_svg, right_svg, kl, kr):
    def f(a, b):
        items = [(left_svg, .1, 'pop'), (right_svg, .9, 'pop'), (pill(560, 180, kl, '#2ce5c3', size=26), .2, 'pop'), (pill(1360, 180, kr, '#ff2d95', size=26), 1.0, 'pop'),
                 ('<path d="M880,560 H1040 M1000,520 L1040,560 L1000,600" stroke="#f5eeff" stroke-width="10" fill="none" stroke-linecap="round"/>', .6, 'wipe')]
        sh = panel_shot(a, b, items, name='dos_iconos'); sh.layers.insert(0, mg.Rays(960, 540, t_in=.05, amt=.16, r=1000)); return sh
    return f

def calendar_ins(top, big, col='#d61f7f'): return I([(calendar(960, 560, top, big, 1.5, col), 0, 'up')], rays=True, name='calendario')

def endcard_dark(a, b):
    sh = panel_shot(a, b, [(f'<text x="960" y="250" text-anchor="middle" font-family="SLB Display" font-size="170" fill="#f5eeff" letter-spacing="4">SE LO BUSCARON</text>', .1, 'focus'),
                           (lupe(960, 600, .95, 'smug', ang=-12), .3, 'popbob')], name='cierre')
    sh.layers.insert(0, mg.Rays(960, 600, t_in=.05, amt=.3, r=1100)); sh.screen.append(btn_layer('sub', 1.0)); return sh

# ------------------------------------------------------------------ PLANOS (frase del guion -> plano)
B = []
def at(phrase, fn, dt=-.12):
    B.append((max(0.0, T(phrase) + dt) if B else 0.0, fn))

# — GANCHO —
at('Dentro de una de las empresas', E('oficina', [P(700, 2.0, 975, keys=((0, dict(expr='worried', arm_r='ear', look=(.6, 0))),), view='right', **EMP[0]),
                                                  P(1080, 2.0, 975, keys=((0, dict(expr='smug', arm_l='front', arm_r='front', look=(-.6, 0))), (1.6, dict(expr='shock'))), view='left', **EMP[1])],
                                       cam=(1.0, 1.1, (.5, .55), (.47, .5)), name='susurro'))
at('existía un apodo que nunca apareció', I([('<g><rect x="560" y="260" width="800" height="500" rx="30" fill="#1e1a2e"/><rect x="600" y="300" width="720" height="420" rx="12" fill="#5aa9e6"/>'
                                               + car_side(960, 640, 1.2, '#7b4dff') + '<path d="M900,760 L860,860 M1020,760 L1060,860" stroke="#1e1a2e" stroke-width="16"/></g>', 0, 'up'), (xmark(1340, 280, 80), .7, 'stamp')], name='comercial'))
at('Algunos empleados lo usaban', PP('oficina', keys=((0, dict(expr='smug', look=(.6, 0))),), screen=[SAY('Psst… ese es un…', 700, .3)], name='psst', **EMP[1]))
at('Coches con fallas mecánicas graves', I([(car_side(960, 720, 2.2, '#7b4dff'), 0, 'up'),
                                            (''.join(f'<circle cx="{1260+dx}" cy="{470+dy}" r="{r}" fill="#9a96a8" opacity=".8"/>' for dx, dy, r in ((0, 0, 60), (60, -70, 78), (-30, -150, 88), (50, -240, 100))), .3, 'pop')], name='humo'))
at('Coches con papeles que no cuadraban', I([(doc_card(660, 170, 600, 760, 'FACTURA', (('Vehículo', 'Seminuevo'), ('Serie', '••••••'), ('Folio', '••••'), ('Origen', '¿?'))), 0, 'up'),
                                             (stamp3('NO CUADRA', 960, 600, -12, size=96), .6, 'stamp')], name='papeles'))
at('coches con reporte de robo', E('calle', [], props=((car_side(960, 930, 2.0, '#7b4dff'), 0, 'fade'), (police_tape(700, -5, 'REPORTE DE ROBO'), .4, 'wipe')), name='robo'))
at('Les decían autos cangrejo', crab_panel())
at('Así lo publicó en abril', PAPER((('Abril de 2026.', 640, 330, 110, .1),), ((pill(640, 400, 'FUENTE: EL CEO', '#5b2bb5', size=24), .6, 'pop'),),
                                    (Polaroid('oficina', person3(800, 1000, 2.2, view='back', **EMP[0]) + person3(1150, 1000, 2.2, view='back', **EMP[3]), 1330, 540, 620, 4, .3),), 'revista'))
at('La empresa responde que ese término', PQ('KAVAK RESPONDE', 'NO ES UNA CATEGORÍA', 'NI REFLEJA SUS PROCESOS'))
at('Pero los casos que documentó', PAPER((), ((pill(960, 920, 'CASOS DOCUMENTADOS', '#d61f7f', size=26), 1.0, 'stamp'),),
                                         (Polaroid('calle', pickup(960, 930, 2.0), 560, 500, 560, -5, .1), Polaroid('calle', car_side(960, 930, 2.0, '#2fbf9b') + police_tape(760, -4, 'ASEGURADO'), 1340, 520, 560, 4, .5)), 'casos'))
at('Lo verdaderamente irónico', LY('smug'))
at('nació con una promesa muy clara', I([(f'<g><rect x="{250+i*520+8}" y="372" width="420" height="340" rx="18" fill="#000" opacity=".12"/><rect x="{250+i*520}" y="360" width="420" height="340" rx="18" fill="#ffffff"/>'
                                          f'<text x="{460+i*520}" y="470" text-anchor="middle" font-family="SLB UI" font-size="34" letter-spacing="4" fill="#6b6680">ADIÓS A LOS</text>'
                                          f'<text x="{460+i*520}" y="590" text-anchor="middle" font-family="SLB Display" font-size="90" fill="#1e1a2e">{w}</text></g>', .1 + i * .6, 'up') for i, w in enumerate(('FRAUDES', 'ABUSOS', 'COYOTES'))], name='promesa'))
at('Se llama Kavak', lambda a, b: (lambda sh: (sh.layers.insert(0, mg.Rays(960, 560, t_in=.05, amt=.35, r=1100)), sh)[1])(
    panel_shot(a, b, [('<text x="960" y="640" text-anchor="middle" font-family="SLB Display" font-size="300" fill="#f5eeff" letter-spacing="12">KAVAK</text>', .05, 'focus'),
                      (pill(960, 700, 'FUNDADA EN 2016 · CIUDAD DE MÉXICO', ACC, size=26), .7, 'pop')], name='kavak')))
at('Kavak llegó a valer ocho mil setecientos', PN('VALOR MÁXIMO · 2021', '$8,700', 'MILLONES DE DÓLARES', '', 'FUENTE: BLOOMBERG LÍNEA, 2021', numcol='#7ff0d8'))
at('Era la segunda empresa emergente', PL('LATINOAMÉRICA · 2021', 'LAS EMPRESAS NUEVAS MÁS VALIOSAS', ['NUBANK', 'KAVAK'], hl=1, source='FUENTE: BLOOMBERG LÍNEA, 2021'))
at('Tenía como accionistas', I([(helmet(620, 560, 1.4), .05, 'pop'), (ball(1300, 600, 1.6), .5, 'pop')], rays=True, name='accionistas'))
at('Patrocinaba a la Selección', I([(jersey(960, 560, 1.6), .05, 'up'), (ball(1350, 760, .9), .5, 'pop')], rays=True, name='seleccion'))
at('Y en el papel valía más', I([(scale_icon(960, 600, 14, 'KAVAK', 'TELEVISA · LIVERPOOL · VOLARIS', '#7b4dff'), .1, 'fade'), (source_line('FUENTE: EL CEO, 2021'), .9, 'up')], name='balanza'))
at('Menos de cuatro años después', lambda a, b: panel_fall(a, b, 'VALUACIÓN DE KAVAK', '$8,700 M · 2021', '$2,200 M · 2025', source='FUENTE: BLOOMBERG, 2025'))
at('se evaporaron', burn_panel('-$6,500', 'MILLONES DE DÓLARES MENOS'))
at('Cerró operaciones en dos países', PW([('Mexico', 0), ('Colombia', .2), ('Peru', .3)], closed=[('Colombia', .9), ('Peru', 1.3)], cam=(2.0, 2.15, (.3, .58), (.31, .6))))
at('Se quedó con la mitad de sus empleados', E('oficina', [P(520, 1.85, 975, keys=((0, dict(expr='neutral')),), **EMP[0]), P(820, 1.85, 975, keys=((0, dict(expr='neutral')),), **EMP[2]),
                                                           Actor(1150, 975, 1.85, walk=(1150, 1900, .5, 3.2), keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),), prop='<rect x="-40" y="-190" width="80" height="56" rx="6" fill="#c9a77a"/>', view='right', **EMP[1]),
                                                           Actor(1450, 975, 1.85, walk=(1450, 2100, .2, 3.0), keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),), prop='<rect x="-40" y="-190" width="80" height="56" rx="6" fill="#c9a77a"/>', view='right', **EMP[3])], name='mitad'))
at('Las quejas de sus clientes llegaron', E('ventanilla', [P(620, 1.95, 975, keys=((0, dict(expr='angry', arm_l='hips', arm_r='hips')),), **ISRAEL), P(1000, 1.95, 975, keys=((0, dict(expr='worried', arm_l='front', arm_r='front')),), **CLI1),
                                                           P(1380, 1.95, 975, view='left', keys=((0, dict(expr='angry', arm_r='point')),), **CLI3)], name='quejas'))
at('Y algunos de los coches que vendió', E('calle', [P(560, 2.0, 975, keys=((0, dict(expr='shock', arm_l='up', arm_r='up')),), **IVAN)],
                                            props=((car_side(1200, 930, 2.0, '#2fbf9b'), 0, 'fade'), (police_tape(760, -4, 'ASEGURADO'), .5, 'wipe')), name='fiscalia'))
at('Cómo la empresa que juró', two_icons(car_unicorn(560, 700, 1.6), car_crab(1360, 700, 1.6), 'LO QUE PROMETIÓ', 'LO QUE SE ENCONTRARON'))
at('En este video vas a descubrir', LD('TRES COSAS', 'focus', kicker='EN ESTE VIDEO'))
at('Cuánto dinero quemaba', burn_panel('$ ???', 'CUÁNTO QUEMABA AL DÍA'))
at('La historia de un cliente', I([(contract(560, 170, 620, 760, 'ACUERDO', rot=-3), 0, 'up'), (hush(1400, 560, 1.4), .7, 'pop')], name='silencio'))
at('y lo que pasó después con su camioneta', I([(pickup(900, 760, 2.2), 0, 'up'), (qmark_big(1480, 560, 1.3), .5, 'pop')], rays=True, name='camioneta'))
at('Y el giro de dos mil veintiséis', LD('EL GIRO', 'shock', kicker='2026'))
at('Porque esta es la historia de un hombre', E('calle', [P(640, 2.0, 975, keys=((0, dict(expr='happy', arm_r='hold')), (1.8, dict(expr='shock', arm_l='up', arm_r='up'))), view='right', **FUND),
                                                         P(1240, 2.0, 975, keys=((0, dict(expr='smug', arm_r='point')),), view='left', **SHADY)],
                                                props=((car_side(1250, 930, 1.6, '#9a96a8'), 0, 'fade'),), name='estafa'))
at('cuando su propia empresa empezó a parecerse', PP('oficina', keys=((0, dict(expr='worried', look=(-.5, .2))),), name='parecerse', **FUND))
# — ORIGEN —
at('Todo empieza con su fundador', E('calle', [Actor(300, 975, 2.0, walk=(-100, 760, .1, 3.2), keys=((0, dict(expr='happy', arm_r='hold')),), prop=suitcase(60, -60), view='right', **FUND)],
                                    screen=[TAG('DE COLOMBIA A', 'MÉXICO')], name='llega'))
at('le pasó algo que a millones de mexicanos', E('calle', [P(420, 1.85, 975, keys=((0, dict(expr='worried', arm_l='hips', arm_r='hips')),), **CLI1), P(1500, 1.85, 975, keys=((0, dict(expr='sad')),), **CLI3)],
                                                 props=((car_side(820, 940, 1.3, '#ff7a59'), 0, 'fade'), (sale_sign(820, 830), .2, 'pop'), (car_side(1160, 960, 1.3, '#2fbf9b', flip=True), 0, 'fade'), (sale_sign(1160, 850), .5, 'pop')), name='se_vende'))
at('intentó vender su coche y no pudo', E('calle', [P(620, 2.0, 975, keys=((0, dict(expr='worried', arm_l='hips', arm_r='hips')), (2.0, dict(expr='sad'))), **FUND)],
                                          props=((car_side(1200, 930, 1.9, '#4f8fe6'), 0, 'fade'), (sale_sign(1200, 780), .3, 'pop')), name='no_vende'))
at('un amigo tardó seis meses', calendar_ins('MESES', '6', '#7b4dff'))
at('Y cuando quiso comprar un auto usado aquí', E('calle', [P(640, 2.0, 975, keys=((0, dict(expr='happy', arm_r='hold')),), view='right', **FUND), P(1220, 2.0, 975, keys=((0, dict(expr='smug', arm_r='hold')),), view='left', **SHADY)],
                                                  props=((keys_icon(930, 640, .8), .4, 'pop'),), name='compra'))
at('lo estafaron', E('calle', [P(560, 2.0, 975, keys=((0, dict(expr='shock', arm_l='up', arm_r='up')),), **FUND)],
                     props=((car_side(1250, 930, 1.9, '#9a96a8', flip=True), 0, 'fade'), (''.join(f'<circle cx="{1440+dx}" cy="{720+dy}" r="{r}" fill="#9a96a8" opacity=".75"/>' for dx, dy, r in ((0, 0, 50), (50, -60, 64), (-30, -120, 72))), .3, 'pop')), name='estafado'))
at('Ahí vio un negocio', PP('oficina', keys=((0, dict(expr='think', look=(.6, -.4))), (1.2, dict(expr='happy'))), name='idea', **FUND))
at('Kavak te compra tu auto rápido', I([(phone(960, 560, 1.0, app_listing('Tu auto', 'OFERTA', 'Precio calculado')), 0, 'up')], extra=[mg.Rays(960, 560, t_in=.05, amt=.12, col=(255, 200, 225), r=900)], name='app'))
at('Lo revisa, lo repara', I([(doc_card(560, 170, 800, 760, 'INSPECCIÓN', (('Motor', ''), ('Frenos', ''), ('Papeles', ''), ('Robo', ''), ('Llantas', '')), rot=1), 0, 'up')],
                             extra=[Checks([(1290, 300 + i * 56) for i in range(5)], 0, .5, .3, r=22)], name='inspeccion'))
at('Y si no te alcanza', I([(phone(960, 560, 1.0, '<rect x="-136" y="-282" width="272" height="70" fill="#7b4dff"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff">CRÉDITO</text>'
                                       + ''.join(f'<rect x="-110" y="{-170+i*80}" width="220" height="60" rx="12" fill="#f1ecfb"/><text x="0" y="{-130+i*80}" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#1e1a2e">Mes {i+1}</text>' for i in range(5))), 0, 'up')], name='credito'))
at('Sin regatear y sin sorpresas', PP('agencia', keys=((0, dict(expr='happy')),), name='feliz', **PROTA))
at('Y aquí entra el número', burn_panel('$1,000,000', 'CADA DÍA'))
at('Pero para entender cómo una empresa', LD('PERO PRIMERO…', 'focus', kicker='ESPERA'))
at('En dos mil dieciséis, junto con su hermana', E('calle', [P(560, 1.9, 975, keys=((0, dict(expr='happy', arm_r='wave')),), **FUND), P(820, 1.85, 975, keys=((0, dict(expr='happy')),), **HERMANA), P(1080, 1.9, 975, keys=((0, dict(expr='happy', arm_l='hips')),), **SOCIO)],
                                                     props=((parking_lot(), 0, 'fade'),), screen=[TAG('COLONIA ROMA', '2016')], cam=(1.0, 1.06, (.45, .55), (.5, .55)), name='inicio'))
at('Empezaron con apenas tres autos', E('calle', [], props=((parking_lot(), 0, 'fade'),), cam=(1.25, 1.32, (.5, .75), (.52, .74)), name='tres_autos'))
at('Y desde el primer día, la promesa', PQ('LA PROMESA', 'CONFIANZA'))
at('Kavak no vendía coches', E('agencia', [P(760, 2.0, 975, keys=((0, dict(expr='happy', arm_r='point')),), **VEND), P(1260, 2.0, 975, view='left', keys=((0, dict(expr='neutral')), (1.4, dict(expr='happy'))), **PROTA)],
                                screen=[SAY('Aquí nadie te ve la cara.', 760, .4)], name='certeza'))
at('Guarda bien esa promesa', LY('focus'))
# — PANDEMIA Y ASCENSO —
at('En dos mil veinte llegó la pandemia', calendar_ins('MARZO', '2020', '#1e1238'))
at('Y lo que para casi todos los negocios', E('calle', [P(960, 1.9, 975, keys=((0, dict(expr='sad')),), **CLI3)],
                                               props=((sign_box(150, 560, 260, 70, 'CERRADO', '#d61f7f', '#ffffff', 32), .2, 'pop'), (sign_box(760, 560, 260, 70, 'CERRADO', '#d61f7f', '#ffffff', 32), .4, 'pop'), (sign_box(1500, 560, 260, 70, 'CERRADO', '#d61f7f', '#ffffff', 32), .6, 'pop')), name='cerrado'))
at('para Kavak fue un regalo', I([(gift(960, 600, 1.6), 0, 'pop'), (car_side(960, 400, .9, '#7b4dff'), .6, 'up')], rays=True, name='regalo'))
at('De pronto, millones de personas', E('calle', [P(400, 1.9, 975, keys=((0, dict(expr='worried', arm_l='cross', arm_r='cross')),), **PROTA)], props=((bus(1200, 930, 1.5), 0, 'left'),), name='camion'))
at('Querían su propio coche', E('calle', [P(560, 2.0, 975, keys=((0, dict(expr='happy', arm_r='wave')),), **PROTA)], over=[Slide(car_side(1320, 930, 1.9, '#7b4dff', flip=True), 1100, 0, 0, .9)], name='propio'))
at('Y con las fábricas frenadas', PI(chip(960, 520, 2.2), 'ESCASEZ DE CHIPS', extra=((xmark(1180, 320, 70), .7, 'stamp'),)))
at('los usados se volvieron oro', I([(car_side(960, 700, 2.3, '#f2c12e'), 0, 'pop'), (''.join(f'<path d="M{x},{y} l10,-26 l10,26 l26,10 l-26,10 l-10,26 l-10,-26 l-26,-10z" fill="#ffb830"/>' for x, y in ((560, 360), (1380, 330), (1460, 560), (480, 600))), .4, 'pop')], rays=True, name='oro'))
at('En octubre de dos mil veinte', I([(money_bag(560 + i * 400, 620, 1.2), .1 + i * .25, 'pop') for i in range(3)], rays=True, screen=[TAG('OCTUBRE', '2020')], name='ronda2020'))
at('alcanzó una valuación de mil ciento cincuenta', PN('OCTUBRE 2020', '$1,150', 'MILLONES DE DÓLARES', 'PRIMER UNICORNIO DE MÉXICO', 'FUENTE: EXPANSIÓN, 2020'))
at('Se convirtió en el primer unicornio de México', lambda a, b: panel_map_mx(a, b, 'PRIMER UNICORNIO · 2020'))
at('Así se le llama a una empresa nueva', I([(car_unicorn(960, 760, 2.3), 0, 'pop')], rays=True, name='unicornio'))
at('Y entonces empezó una carrera', E('calle', [], over=[Slide(car_unicorn(960, 930, 1.8, flip=True), 1300, -900, 0, 5.5, easef=False)], props=((''.join(f'<path d="M{x},{y} H{x+260}" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".8"/>' for x, y in ((200, 820), (700, 860), (1300, 800))), .2, 'left'),), name='carrera'))
at('En febrero de dos mil veintiuno, Checo', I([(helmet(960, 560, 2.0), 0, 'pop')], rays=True, screen=[TAG('FEBRERO', '2021')], name='casco'))
at('En abril, la empresa levantó', PB('VALUACIÓN', [('OCT 2020', .13, '$1,150 M', '#7b4dff', .1), ('ABR 2021', .46, '$4,000 M', '#a646ff', .5)], 'FUENTE: BLOOMBERG, 2021'))
at('En junio se sumó Memo Ochoa', I([(ball(960, 560, 2.4), 0, 'pop')], rays=True, screen=[TAG('JUNIO', '2021')], name='balon'))
at('Y en septiembre llegó el golpe', PB('VALUACIÓN', [('OCT 2020', .13, '$1,150 M', '#7b4dff', .05), ('ABR 2021', .46, '$4,000 M', '#a646ff', .1), ('SEP 2021', 1.0, '$8,700 M', '#2ce5c3', .5)], 'FUENTE: BLOOMBERG LÍNEA, 2021'))
at('Según Blúmberg Línea, eso la convertía', PL('LATINOAMÉRICA · 2021', 'LAS PRIVADAS MÁS VALIOSAS', ['NUBANK', 'KAVAK'], hl=1, source='FUENTE: BLOOMBERG LÍNEA, 2021'))
at('una empresa de autos usados con cinco años', I([(scale_icon(960, 600, 16, 'KAVAK', 'GIGANTES DE LA BOLSA', '#7b4dff'), .1, 'fade'), (source_line('FUENTE: EL CEO, 2021'), .9, 'up')], name='balanza2'))
at('Era la empresa de moda', E('agencia', [P(520, 1.85, 975, keys=((0, dict(expr='happy')),), **CLI1), P(860, 1.95, 975, keys=((0, dict(expr='happy', arm_r='wave')),), **ISRAEL),
                                            P(1200, 1.9, 975, keys=((0, dict(expr='happy', arm_l='point')),), **VEND), P(1540, 1.85, 975, view='left', keys=((0, dict(expr='happy')),), **CLI3)], name='moda'))
at('La prueba de que en México', E('oficina', [P(560 + i * 270, 1.8, 975, keys=((0, dict(expr='happy', arm_l='up', arm_r='up')),), **EMP[i]) for i in range(4)], over=[Confetti(.2)], name='festejo'))
at('Y si te gustan estas historias', lambda a, b: (lambda sh: (sh.screen.append(btn_layer('sub', .5)), sh)[1])(lupe_day(a, b, 'wink')))
at('Porque lo que viene es el momento', E('calle', [], over=[Slide(car_side(960, 930, 1.9, '#7b4dff', flip=True), 1300, -900, 0, 4.5, easef=False)], name='acelera'))
# — CRECIMIENTO SIN FRENO —
at('Por dentro, el crecimiento era igual', E('oficina', [Actor(-200 + i * 10, 975, 1.8, walk=(-200, 380 + i * 300, .1 + i * .35, 1.6 + i * .35), keys=((0, dict(expr='happy')),), view='right', **EMP[i]) for i in range(4)], name='contrata'))
at('pasó de unos trescientos empleados', PB('EMPLEADOS', [('ANTES', .04, '300', '#7b4dff', .1), ('UN AÑO DESPUÉS', .62, '+5,000', '#a646ff', .5), ('INICIO 2022', 1.0, '8,000', '#2ce5c3', 1.0)], 'FUENTE: KAVAK / BLOOMBERG LÍNEA'))
at('Y aquí es donde aparece la primera grieta', I([(car_side(960, 700, 2.2, '#7b4dff'), 0, 'fade'), (crack(960, 540, 1.3), .4, 'wipe')], name='grieta'))
at('Porque crecer así de rápido en un negocio de tecnología', I([(grid_phones(), 0, 'pop')], name='apps'))
at('Pero crecer así de rápido en un negocio de coches', E('agencia', [P(760, 2.0, 975, keys=((0, dict(expr='worried', arm_l='front', arm_r='front')),), **EMP[3])], props=((car_side(1260, 900, 1.6, '#ff7a59'), 0, 'fade'),), name='taller'))
at('Una aplicación la copias mil veces', I([(phone(560, 560, .9, app_listing('App', '$', '')), 0, 'up'), (car_side(1360, 760, 1.6, '#ff7a59'), .6, 'up'),
                                           ('<text x="960" y="580" text-anchor="middle" font-family="SLB Display" font-size="120" fill="#1e1a2e">≠</text>', .9, 'pop')], name='app_vs_auto'))
at('Cada auto es dinero parado', I([(car_side(760, 760, 1.8, '#4f8fe6'), 0, 'up'), (money_bag(1380, 640, 1.3), .4, 'pop'), (calendar(1380, 300, 'DÍAS', '∞', .6, '#7b4dff'), .8, 'pop')], name='parado'))
at('En dos mil veintidós, Kavak decidió acelerar', PP('oficina', keys=((0, dict(expr='smug', look=(.4, -.2))),), name='acelerar', **FUND))
at('En julio anunció que llegaría', PW([('Mexico', 0), ('Argentina', 0), ('Brazil', 0), ('Colombia', .5), ('Chile', .8), ('Peru', 1.1)], cam=(1.55, 1.62, (.28, .55), (.29, .57)), title='JULIO 2022'))
at('Y que cruzaría el océano hasta Turquía', PW([('Mexico', 0), ('Argentina', 0), ('Brazil', 0), ('Colombia', 0), ('Chile', 0), ('Peru', 0), ('Turkey', .5)], cam=(1.25, 1.3, (.48, .5), (.5, .5))))
at('Después vinieron los Emiratos', PW([('Mexico', 0), ('Argentina', 0), ('Brazil', 0), ('Colombia', 0), ('Chile', 0), ('Peru', 0), ('Turkey', 0), ('United Arab Emirates', .3), ('Oman', .7), ('Saudi Arabia', 1.1)], cam=(1.5, 1.58, (.58, .42), (.59, .43))))
at('Kavak ya operaba en diez países', PN('FINALES DE 2022', '10', 'PAÍSES', '+8,500 EMPLEADOS', 'FUENTE: EXPANSIÓN, 2022'))
at('Por dentro, las metas eran enormes', E('oficina', [P(700, 2.0, 975, keys=((0, dict(expr='happy', arm_r='point', look=(.6, -.4))),), view='right', **VEND)], cam=(1.0, 1.08, (.55, .4), (.5, .42)), name='metas'))
at('la dirección se había propuesto vender', PB('AUTOS AL MES · 2022', [('LA META', 1.0, '17,000', '#2ce5c3', .2), ('LA REALIDAD', .21, '3,500', '#ff2d95', 1.2)], 'FUENTE: EXEMPLEADOS VÍA BLOOMBERG LÍNEA'))
at('Menos de una cuarta parte', LD('', 'shock'))
at('Y cómo se pagaba todo eso', I([(money_bag(560 + i * 400, 620, 1.2), .1 + i * .3, 'pop') for i in range(3)], rays=True, name='inversionistas'))
at('habló de esa etapa en el pódcast', I([(mic(960, 680, 1.6), 0, 'up')], rays=True, name='podcast'))
at('describió aquella expansión como un laboratorio', I([(flask(960, 620, 1.6), 0, 'pop'), (''.join(f'<circle cx="{960+dx}" cy="{300+dy}" r="{r}" fill="#c58bff" opacity=".7"/>' for dx, dy, r in ((-40, 0, 18), (30, -60, 24), (-10, -130, 30))), .5, 'up')], name='laboratorio'))
at('Y reconoció que le estaba costando', burn_panel('$1,000,000', 'DIARIOS', 'FUENTE: EL CEO, 2026'))
at('La misma investigación recoge testimonios', PAPER((('Testimonios', 600, 320, 110, .1),), ((pill(600, 390, 'EXEMPLEADOS · EL CEO', '#5b2bb5', size=22), .5, 'pop'),),
                                                     (Polaroid('oficina', person3(960, 1000, 2.3, view='back', **EMP[2]), 1320, 560, 600, 3, .3),), 'testimonios'))
at('Hablan de una oficina en Polanco', E('oficina', [P(700, 1.9, 975, view='back', **EMP[0]), P(1200, 1.9, 975, view='back', **EMP[1])], props=((screens_wall(960, 120), 0, 'fade'),), cam=(1.0, 1.08, (.5, .4), (.5, .45)), name='sala_nasa'))
at('Hoy ese lugar, según esas fuentes', E('calle', [], props=((shelf_cars(6, 960), 0, 'fade'), (sign_box(760, 560, 420, 80, 'ESTACIONAMIENTO', '#1e1238', '#ffffff', 38), .4, 'pop')), name='estacionamiento'))
at('La empresa responde que se mudó', I([(building_torre(960, 980, 1.5), 0, 'up')], name='torre'))
at('Y hablan de un proyecto', I([(ev_car(960, 760, 2.2), 0, 'pop')], rays=True, name='electrico'))
at('Kavak asegura que la idea se descartó', I([(ev_car(960, 760, 2.2), 0, 'fade'), (stamp3('DESCARTADO', 960, 560, -10, size=100), .4, 'stamp')], name='descartado'))
at('Y mientras el dinero se iba', lambda a, b: (lambda sh: (sh.layers.insert(1, Falling(18, 300, 1620, 1100, t_in=0)), sh)[1])(panel_shot(a, b, [], name='dinero_vuela')))
at('Los clientes', E('ventanilla', [P(400 + i * 300, 1.85, 975, view='left', keys=((0, dict(expr='sad')),), **c) for i, c in enumerate((ISRAEL, CLI1, ANTONIO, CLI3, IVAN))], name='fila'))
# — QUEJAS —
at('En dos mil veintidós, las quejas empezaron', I([(phone(760, 560, 1.0, social_post(('¿Dónde está mi', 'auto? 😡'), 'Cliente')), 0, 'up')] +
                                                  [(notif(1380, 240 + i * 120, t, '#d61f7f'), .4 + i * .35, 'left') for i, t in enumerate(('#ServicioPésimo', 'Sin respuesta', '¿Y mis placas?', 'Me quedé sin auto'))], name='redes'))
at('Gente que pagaba un enganche', E('calle', [P(760, 2.0, 975, keys=((0, dict(expr='worried', arm_l='hips', arm_r='hips', look=(.7, 0))),), **CLI1)],
                                     props=(('<path d="M1100,940 H1700" stroke="#ffffff" stroke-width="8" stroke-dasharray="40 30"/>', 0, 'fade'), (qmark_big(1400, 860, 1.0, '#7b4dff'), .5, 'pop')), name='sin_auto'))
at('Gente con placas que nunca llegaban', I([(plate(960, 520, '¿¿¿-??-???', 1.8), 0, 'up'), (calendar(1520, 500, 'ESPERA', '30+', .7, '#7b4dff'), .6, 'pop')], name='placas'))
at('Gente con garantías que no se cumplían', I([(doc_card(660, 170, 600, 760, 'GARANTÍA', (('Cobertura', '3 meses'), ('Motor', '✓'), ('Transmisión', '✓')), rot=2), 0, 'up'), (stamp3('NO CUMPLIDA', 960, 640, -10, size=84), .6, 'stamp')], name='garantia'))
at('Y los números de la Profeco', I([(doc_card(560 + i * 40, 200 + i * 30, 760, 640, 'QUEJA', (('Proveedor', 'Kavak'), ('Motivo', '••••••')), rot=-6 + i * 4, head='#1e1238'), i * .25, 'up') for i in range(4)], name='pila_quejas'))
at('en todo dos mil diecinueve hubo una sola queja', PB('QUEJAS ANTE PROFECO', [('2019', .01, '1', '#7b4dff', .1), ('2021', .6, '93', '#a646ff', .5), ('ENE–SEP 2022', 1.0, '154', '#ff2d95', 1.0)], 'FUENTE: EXPANSIÓN CON DATOS DE PROFECO, 2022'))
at('Un aumento de sesenta y seis', PN('ENE–SEP 2022 VS. 2021', '+66 %', 'MÁS QUEJAS', 'Y FALTABAN TRES MESES', 'FUENTE: EXPANSIÓN, 2022', numcol='#ff7cc0'))
at('Los motivos más comunes', PL('PROFECO', 'LOS MOTIVOS', ['NO CAMBIAN EL AUTO', 'NO DEVUELVEN DEPÓSITOS', 'GARANTÍA INCUMPLIDA', 'ENTREGAS TARDE'], hl=-1, cross=False))
# — ISRAEL —
at('Uno de los casos que contó Expansión', PAPER((('El caso de Israel', 640, 320, 96, .1),), ((pill(640, 390, 'FUENTE: EXPANSIÓN, 2022', '#5b2bb5', size=22), .5, 'pop'),),
                                                 (Polaroid('agencia', person3(960, 1000, 2.3, expr='happy', **ISRAEL), 1330, 560, 600, -3, .3),), 'israel'))
at('Israel apartó un Yip Renegueid', E('agencia', [P(600, 2.0, 975, keys=((0, dict(expr='happy', arm_r='point')),), **ISRAEL)], props=((suv(1240, 900, 1.6, '#3b6fd6', flip=True), 0, 'fade'),), name='jeep'))
at('Primero le dijeron que el cambio de placas', I([(doc_card(660, 170, 600, 760, 'PLACAS', (('Trámite', 'Reemplacamiento'), ('Tiempo', '1 semana')), ('COSTO', '$3,500')), 0, 'up')], name='placas1'))
at('Luego le pidieron nueve mil pesos', I([(doc_card(660, 170, 600, 760, 'PLACAS', (('Trámite', 'Reemplacamiento'), ('Tiempo', '1 MES')), ('COSTO', '$9,000'), rot=3), 0, 'up'), (stamp3('¿QUÉ?', 1500, 300, 12, size=90), .6, 'stamp')], name='placas2'))
at('Cuando se negó', E('sala', [P(900, 2.1, 975, keys=((0, dict(expr='worried', arm_r='ear')), (1.4, dict(expr='angry'))), **ISRAEL)], screen=[SAY('¿Hola? ¿Hola?', 900, .3)], name='sin_respuesta'))
at('Solo después de que se quejó públicamente', I([(phone(960, 560, 1.0, social_post(('Kavak, ¿y mi', 'auto? #fraude'), 'Israel', '5.1 mil')), 0, 'up')], name='tuit'))
at('En la sucursal le dieron una disculpa', E('agencia', [P(700, 2.0, 975, keys=((0, dict(expr='happy', arm_l='hold', arm_r='hold')),), prop='<path d="M-10,-250 h20 v40 q14,10 14,30 v70 h-48 v-70 q0,-20 14,-30z" fill="#7a1f3d"/>', **VEND),
                                                       P(1240, 2.0, 975, view='left', keys=((0, dict(expr='neutral')), (2.0, dict(expr='smug'))), **ISRAEL)], over=[Confetti(.6, 70)], name='vino'))
at('Pero el permiso para circular estaba vencido', I([(doc_card(660, 170, 600, 760, 'PERMISO', (('Para circular', 'Temporal'), ('Vigencia', '—')), rot=-2), 0, 'up'), (stamp3('VENCIDO', 960, 600, -12, size=110), .5, 'stamp')], name='permiso'))
at('Al día siguiente, el auto le llegó en grúa', E('calle', [P(420, 2.0, 975, keys=((0, dict(expr='shock', arm_l='up', arm_r='up')),), **ISRAEL)], over=[Slide(tow_truck(1250, 930, 1.3, '#3b6fd6'), 1200, 0, 0, 1.6)], name='grua'))
at('Todo el proceso duró casi dos meses', calendar_ins('MESES', '2', '#d61f7f'))
at('Expansión lo resumió con una ironía brutal', PAPER((('La misma sensación.', 960, 230, 100, .1),), (),
                                                       (Polaroid('calle', person3(960, 1000, 2.3, expr='shock', **FUND), 560, 620, 560, -4, .3), Polaroid('calle', person3(960, 1000, 2.3, expr='shock', **ISRAEL), 1360, 640, 560, 4, .8)), 'ironia'))
# — PREGUNTA —
at('Ahora te quiero preguntar algo a ti', LY('focus'))
at('Alguna vez compraste o vendiste', E('agencia', [P(960, 2.1, 975, keys=((0, dict(expr='think', look=(.5, -.4))),), **PROTA)], name='piensa'))
at('Y si nunca lo has hecho', two_icons(phone(560, 600, .75, app_listing('Seminuevo', 'EN LÍNEA', '')), person3(1360, 860, 1.6, expr='smug', arm_r='point', **SHADY), 'PLATAFORMA', 'VENDEDOR DE SIEMPRE'))
at('Cuéntamelo en los comentarios', lambda a, b: (lambda sh: (sh.screen.append(btn_layer('com', .3)), sh)[1])(lupe_dark(a, b, '', 'smug')))
# — LA CAÍDA —
at('Porque a finales de dos mil veintidós, se acabó', E('oficina', [P(560 + i * 270, 1.8, 975, keys=((0, dict(expr='happy', arm_l='up', arm_r='up')), (1.0, dict(expr='shock', arm_l='down', arm_r='down'))), **EMP[i]) for i in range(4)], name='fin_fiesta'))
at('Las tasas de interés subieron', lambda a, b: panel_line(a, b, 'TASAS DE INTERÉS · 2022', 'SUBIERON EN TODO EL MUNDO', [.08, .12, .3, .62, .95], '#ffb830'))
at('y los fondos dejaron de repartir', I([(money_bag(960, 620, 1.8), 0, 'pop'), ('<g><rect x="860" y="360" width="200" height="150" rx="20" fill="#5b5f6e"/><path d="M900,360 V300 Q960,230 1020,300 V360" stroke="#5b5f6e" stroke-width="26" fill="none"/></g>', .5, 'stamp')], name='candado'))
at('Y una empresa que gastaba un millón', burn_panel('$1,000,000', 'AL DÍA · SIN SER RENTABLE'))
at('Empezaron los despidos', E('oficina', [P(1300, 2.0, 975, keys=((0, dict(expr='smug', arm_l='hips', arm_r='hips')),), **VEND),
                                          Actor(700, 975, 1.95, walk=(780, 160, .6, 3.2), keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),), prop='<rect x="-40" y="-190" width="80" height="56" rx="6" fill="#c9a77a"/>', view='left', **EMP[2])], name='despidos'))
at('en junio de dos mil veintidós salieron', PN('JUNIO 2022', '150', 'PERSONAS', 'OPERACIÓN EN MÉXICO Y BRASIL', 'FUENTE: BLOOMBERG LÍNEA, 2022', numcol='#ff7cc0'))
at('En noviembre llegó una tercera ola', PW([('Mexico', .1), ('Brazil', .4), ('Chile', .7), ('Argentina', 1.0)], cam=(1.55, 1.62, (.28, .55), (.29, .57)), title='TERCERA OLA DE RECORTES'))
at('En México salieron varios directivos', E('oficina', [Actor(900 + i * 300, 975, 1.9, walk=(500 + i * 330, 2200, .3 + i * .5, 6.5 + i * .5), keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),), prop='<rect x="-40" y="-190" width="80" height="56" rx="6" fill="#c9a77a"/>', view='right', **VEND) for i in range(3)], name='directivos'))
at('y el propio García Otati tuvo que regresar', E('oficina', [P(960, 2.1, 975, t_in=.05, enter=-600, keys=((0, dict(expr='angry', arm_l='hips', arm_r='hips')),), **FUND)], name='regresa'))
at('Exempleados también hablaron de nepotismo', I([(org_chart(), 0, 'fade')], extra=[mg.HandCircle(1360, 500, 330, 170, t_in=.9, seed=5, col=(127, 31, 214))], name='nepotismo'))
at('En noviembre de dos mil veintitrés, Kavak anunció', PW([('Mexico', 0), ('Colombia', 0), ('Peru', 0), ('Chile', 0), ('Brazil', 0), ('Argentina', 0)], closed=[('Colombia', .6), ('Peru', 1.0)], cam=(2.0, 2.12, (.3, .58), (.31, .6)), title='NOVIEMBRE 2023'))
at('Había llegado ahí con bombo y platillo', E('agencia', [P(760, 2.0, 975, keys=((0, dict(expr='happy', arm_l='up', arm_r='up')),), **VEND)], over=[Confetti(.1)], screen=[TAG('LLEGADA A COLOMBIA Y PERÚ ·', '2022')], name='bombo'))
at('Para junio de dos mil veintitrés, según Vanguardia', PB('PATIOS DE EXHIBICIÓN EN MÉXICO', [('2022', 1.0, '24', '#7b4dff', .1), ('JUNIO 2023', .62, '15', '#ff2d95', .7)], 'FUENTE: VANGUARDIA, 2023'))
at('Y sus empleados, de más de seis mil', PB('EMPLEADOS', [('MAYO 2022', 1.0, '+6,000', '#7b4dff', .1), ('JUNIO 2023', .73, '4,400', '#ff2d95', .6)], 'FUENTE: VANGUARDIA, 2023'))
at('Y en abril de dos mil veinticinco se conoció', PAPER((('Abril de 2025.', 960, 500, 140, .1),), ((pill(960, 580, 'FUENTE: BLOOMBERG', '#5b2bb5', size=24), .6, 'pop'),), (), 'abril2025'))
at('Kavak había levantado ciento veintisiete', PN('RONDA PEQUEÑA · 2025', '$127', 'MILLONES DE DÓLARES', 'SOLO INVERSIONISTAS DE ADENTRO', 'FUENTE: BLOOMBERG, 2025'))
at('El precio de esa ronda puso a la empresa', PB('VALUACIÓN DE KAVAK', [('2020', .13, '$1,150 M', '#7b4dff', .05), ('ABR 2021', .46, '$4,000 M', '#a646ff', .1), ('SEP 2021', 1.0, '$8,700 M', '#2ce5c3', .15), ('MAR 2025', .25, '$2,200 M', '#ff2d95', .8)], 'FUENTE: BLOOMBERG, 2025'))
at('Setenta y cinco por ciento menos', PN('DESDE SU MÁXIMO', '-75 %', 'DE VALOR', '', 'FUENTE: BLOOMBERG, 2025', numcol='#ff7cc0'))
at('Y en esa misma entrevista', PP('oficina', keys=((0, dict(expr='worried', look=(-.4, .3))),), name='admite', **FUND))
at('La estrella de la tecnología mexicana', I([(car_side(960, 760, 2.2, '#9a96a8'), 0, 'fade'), (f'<g transform="rotate(75 1450 860)">{horn(1450, 860, 2.6)}</g>', .4, 'up')], name='sin_brillo'))
# — CARVANA —
at('Y no era la única', PW([('Mexico', .1), ('United States of America', .5)], cam=(1.9, 2.0, (.22, .36), (.23, .38))))
at('Se llama Carvana', I([(phone(960, 560, 1.0, app_listing('Sedán', 'EN LÍNEA', 'Entrega a domicilio')), 0, 'up')], rays=True, screen=[TAG('ESTADOS UNIDOS ·', 'CARVANA')], name='carvana_app'))
at('con torres de cristal', I([(tower(960, 1000, 1.25), 0, 'up')], rays=True, screen=[TAG('ESTADOS UNIDOS ·', 'CARVANA')], name='torre_cristal'))
at('En la pandemia, sus acciones se fueron', lambda a, b: panel_line(a, b, 'CARVANA · ACCIONES', 'SE FUERON AL CIELO', [.05, .12, .3, .62, .97], '#2ce5c3'))
at('En agosto de dos mil veintiuno valían', PN('CARVANA · AGOSTO 2021', '$377', 'POR ACCIÓN', '', 'FUENTE: CNBC, 2022', numcol='#7ff0d8'))
at('para noviembre de dos mil veintidós', lambda a, b: panel_fall(a, b, 'CARVANA · PRECIO POR ACCIÓN', '$377 · AGO 2021', '$6.50 · NOV 2022', source='FUENTE: CNBC, 2022'))
at('Una caída de noventa y ocho', PN('CARVANA', '-98 %', 'EN SU ACCIÓN', '', 'FUENTE: CNBC, 2022', numcol='#ff7cc0'))
at('Ese mismo año despidió a miles', I([(laptop_call(960, 640, 1.8), 0, 'up')], name='videollamada'))
at('Dos empresas, dos países', PC('LA MISMA LECCIÓN', ('MÉXICO', 'KAVAK', 'VALUACIÓN -75 %'), ('EE. UU.', 'CARVANA', 'ACCIÓN -98 %'), 'MISMA HISTORIA'))
at('Cuando vendes coches como si fueran aplicaciones', I([(phone(960, 560, 1.1, car_side(0, 0, .8, '#7b4dff')), 0, 'up'), (crack(960, 520, .7), .8, 'wipe')], name='coche_app'))
# — LA INVESTIGACIÓN —
at('Y hablando de facturas', lambda a, b: (lambda sh: (sh.layers.insert(0, mg.Rays(960, 560, t_in=.05, amt=.25, r=1000, col=(80, 30, 200))), sh)[1])(
    panel_shot(a, b, [(doc_card(660, 170, 600, 760, 'FACTURA', (('Vehículo', 'Camioneta'), ('Folio', '•••• ••'), ('Monto', '$ •••')), rot=-3), 0, 'up')], name='oscura')))
at('El Si i óu publicó la investigación'.replace('El Si i óu ', ''), PAPER((('La investigación.', 640, 320, 110, .1),), ((pill(640, 390, 'EL CEO · ABRIL 2026', '#5b2bb5', size=24), .5, 'pop'),),
                                                     (Polaroid('ventanilla', person3(960, 1000, 2.3, view='back', **ANTONIO), 1330, 560, 600, 4, .3),), 'investigacion'))
at('Y empieza con un cliente al que la revista llamó', E('calle', [P(620, 2.0, 975, keys=((0, dict(expr='happy', arm_l='hips')),), **ANTONIO)], props=((pickup(1240, 930, 1.7, '#c0392b', flip=True), 0, 'fade'),),
                                                                   screen=[TAG('“ANTONIO”', '(NOMBRE FICTICIO)')], name='antonio'))
at('Antonio le compró una camioneta', E('agencia', [P(640, 2.0, 975, keys=((0, dict(expr='happy', arm_r='hold')),), **VEND), P(1220, 2.0, 975, view='left', keys=((0, dict(expr='happy', arm_r='hold')),), **ANTONIO)],
                                         props=((keys_icon(930, 640, .7), .3, 'pop'),), name='compra_antonio'))
at('Un día, al hacer un trámite', E('ventanilla', [P(960, 2.1, 975, view='back', keys=((0, dict(arm_r='hold')),), **ANTONIO)], name='tramite'))
at('las autoridades de movilidad le dijeron', I([(doc_card(660, 170, 600, 760, 'FACTURA', (('Vehículo', 'Camioneta'), ('Folio', 'A-•••'), ('Monto', '$ •••'))), 0, 'up'), (stamp3('FALSA', 960, 600, -12, size=130), .5, 'stamp')], name='falsa'))
at('El folio estaba alterado', I([(doc_card(220, 200, 680, 680, 'FACTURA', (('Folio', 'A-7741'), ('Monto', '$ 6•• •••')), rot=-2), 0, 'up'),
                                  (doc_card(1020, 200, 680, 680, 'REGISTRO SAT', (('Folio', 'A-1174'), ('Monto', '$ 4•• •••')), rot=2, head='#1e1238'), .4, 'up')],
                                 extra=[mg.HandCircle(560, 400, 300, 120, t_in=1.2, seed=2, col=(127, 31, 214)), mg.HandCircle(1360, 400, 300, 120, t_in=1.8, seed=8, col=(127, 31, 214))], name='folio'))
at('La revista lo verificó', PAPER((('Verificado.', 960, 480, 150, .1),), ((pill(960, 560, 'EL CEO REVISÓ LOS REGISTROS', '#5b2bb5', size=26), .6, 'pop'),), (), 'verificado'))
at('Antonio llegó a temer', PP('calle', keys=((0, dict(expr='worried', look=(-.5, .2))), (1.6, dict(expr='shock'))), name='teme', **ANTONIO))
at('Después de meses de pelea', E('oficina', [P(640, 2.0, 975, view='right', keys=((0, dict(expr='angry', arm_r='point')),), **ANTONIO), P(1260, 2.0, 975, view='left', keys=((0, dict(expr='worried', arm_l='front', arm_r='front')),), **VEND)], name='pelea'))
at('la empresa le devolvió el dinero', I([(money_bag(760, 640, 1.5), 0, 'pop'), (bill(1300, 520, 1.3, -10), .3, 'pop'), (bill(1360, 700, 1.3, 8), .5, 'pop')], rays=True, name='devolucion'))
at('A cambio, según la investigación, él firmó', I([(contract(560, 150, 620, 800, 'ACUERDO', rot=-2), 0, 'up'), (hush(1420, 540, 1.3), .9, 'pop'), (stamp3('SILENCIO', 870, 760, -8, size=80), 1.5, 'stamp')], name='acuerdo'))
at('Y la camioneta', LY('focus', qmark_big(1300, 700, 1.4)))
at('meses después Kavak la volvió a vender', E('agencia', [P(640, 2.0, 975, keys=((0, dict(expr='happy', arm_r='point')),), **VEND), P(1500, 1.9, 975, view='left', keys=((0, dict(expr='happy')),), **CLI1)],
                                                props=((pickup(1080, 900, 1.5, '#c0392b'), 0, 'fade'), (sign_box(950, 620, 260, 70, 'OFERTA', '#ffb830', '#1e1a2e', 34), .4, 'pop')), name='reventa'))
at('Hoy está registrada con placas', I([(plate(960, 540, 'EDOMEX', 2.0), 0, 'up')], rays=True, name='placa_edomex'))
at('El segundo caso es el de Iván', E('sala', [P(900, 2.1, 975, keys=((0, dict(expr='happy', arm_r='wave')),), **IVAN)], screen=[TAG('SEGUNDO', 'CASO')], name='ivan'))
at('Compró un auto en Kavak y, meses después', E('calle', [P(560, 2.0, 975, keys=((0, dict(expr='shock', arm_l='up', arm_r='up')),), **IVAN)],
                                                   props=((car_side(1200, 930, 2.0, '#2fbf9b'), 0, 'fade'), (police_tape(760, -4, 'ASEGURADO'), .5, 'wipe')), screen=[TAG('QUERÉTARO')], name='asegurado'))
at('El motor tenía reporte de robo', I([(doc_card(660, 170, 600, 760, 'MOTOR', (('Número', '••••••••'), ('Estado', '—')), rot=2), 0, 'up'), (stamp3('ROBADO · 2023', 960, 600, -10, size=84), .5, 'stamp')], name='motor'))
at('Al momento de la publicación', E('sala', [P(900, 2.1, 975, keys=((0, dict(expr='worried', arm_r='ear')), (2.0, dict(expr='sad'))), **IVAN)], screen=[SAY('…', 900, .4)], name='espera'))
at('estos casos no eran aislados', PAPER((), (), (Polaroid('calle', pickup(960, 930, 2.0), 420, 420, 480, -6, .1), Polaroid('calle', car_side(960, 930, 2.0, '#2fbf9b') + police_tape(760, -4, 'ASEGURADO'), 960, 600, 480, 3, .4),
                                                   Polaroid('agencia', suv(960, 900, 1.8, '#3b6fd6'), 1500, 420, 480, -3, .7)), 'no_aislados'))
at('Uno de ellos aseguró que la mayoría', I([(doc_card(150 + i * 595, 230, 430, 560, 'FACTURA', (('Vehículo', 'Seminuevo'), ('Serie', '••••••')), rot=(-4, 2, -1)[i]), i * .15, 'up') for i in range(3)] +
                                            [(stamp3('FALSA', 365 + i * 595, 600, (-12, 8, -6)[i]), 1.0 + i * .5, 'stamp') for i in range(3)], name='facturas_falsas'))
at('Y aquí es donde aparece el apodo', crab_panel())
at('se vendían, regresaban y se volvían a vender', I([(cycle_arrows(960, 560, 320), 0, 'fade'), (car_crab(960, 640, .9), .3, 'pop')], name='ciclo'))
at('Algunos con fallas mecánicas graves', E('calle', [], props=((bus(960, 930, 1.6, '#9b8cff'), 0, 'fade'), (''.join(f'<circle cx="{1340+dx}" cy="{700+dy}" r="{r}" fill="#9a96a8" opacity=".75"/>' for dx, dy, r in ((0, 0, 50), (50, -60, 64), (-30, -120, 72))), .4, 'pop')), name='flotilla'))
at('Un exgerente explicó cómo', E('oficina', [P(960, 2.2, 975, view='back', **VEND)], cam=(1.05, 1.12, (.5, .55), (.5, .5)), name='exgerente'))
at('Kavak llegó a vender hasta seis mil', PN('EN SU MEJOR MOMENTO', '6,000', 'AUTOS AL MES', '', 'FUENTE: EXGERENTE VÍA EL CEO'))
at('Para poder crecer tan rápido, las inspecciones', I([(doc_card(560, 170, 800, 760, 'INSPECCIÓN', (('Motor', ''), ('Frenos', ''), ('Papeles', ''), ('Robo', ''), ('Peritaje', '')), rot=-1), 0, 'up')],
                                                       extra=[Checks([(1290, 300 + i * 56) for i in range(2)], 0, .4, .3, r=22), Checks([(1290, 412 + i * 56) for i in range(3)], 0, 1.2, .35, '#d61f7f', '✕', r=22)], name='inspeccion_rapida'))
at('Exempleados de compras agregaron', I([(car_side(860, 760, 2.0, '#4f8fe6'), 0, 'fade'), (lupe(1300, 560, .9, 'focus', ang=-20), .4, 'pop'), (qmark_big(1600, 380, .8), .9, 'pop')], name='remarcado'))
at('Y que había muy pocos inspectores', E('agencia', [P(960, 1.8, 975, keys=((0, dict(expr='worried', arm_l='hips', arm_r='hips')),), **EMP[3])], props=((shelf_cars(6, 1010), 0, 'fade'),), name='pocos'))
at('Y qué dice Kavak', PQ('KAVAK RESPONDE', 'REVISAMOS CADA AUTO', 'MECÁNICA · ESTÉTICA · LEGAL'))
at('que consulta las bases de datos oficiales', I([(plate(760, 560, '•••-••-••', 1.5), 0, 'up'), (lupe(1300, 560, .9, 'focus', ang=-20), .4, 'pop')], extra=[Checks([960], 360, 1.0)], name='consulta'))
at('y que solo publica los vehículos', I([(phone(960, 560, 1.0, app_listing('Verificado', '✓', 'Inspección completa')), 0, 'up')], name='publica'))
at('Según la empresa, alrededor del cinco por ciento', PN('SEGÚN KAVAK · PRIMEROS 3 MESES', '5 %', 'REGRESA AL TALLER', 'CUBIERTO POR GARANTÍA', 'FUENTE: KAVAK VÍA EL CEO, 2026'))
at('y cerca del uno y medio por ciento', PN('SEGÚN KAVAK', '1.5 %', 'DEVUELVE O CAMBIA SU AUTO', '', 'FUENTE: KAVAK VÍA EL CEO, 2026'))
at('Pero, según la revista, la empresa no negó', PAPER((('No negó los incidentes.', 960, 500, 110, .1),), ((pill(960, 580, 'SEGÚN EL CEO', '#5b2bb5', size=24), .6, 'pop'),), (), 'no_nego'))
at('Ahora piensa en lo que significa esto', PAPER((), (), (Polaroid('calle', person3(960, 1000, 2.3, expr='shock', **FUND) + person3(1400, 1000, 2.3, expr='smug', **SHADY), 960, 560, 760, -2, .1),), 'callback'))
at('sus propios clientes cuentan historias', PAPER((), (), (Polaroid('calle', person3(960, 1000, 2.3, expr='shock', **ISRAEL), 420, 520, 460, -5, .1), Polaroid('ventanilla', person3(960, 1000, 2.3, expr='worried', **ANTONIO), 960, 600, 460, 3, .4),
                                                             Polaroid('sala', person3(960, 1000, 2.3, expr='sad', **IVAN), 1500, 520, 460, -3, .7)), 'clientes'))
at('Kavak se convirtió, al menos para esos clientes', two_icons(car_unicorn(560, 700, 1.6), car_crab(1360, 700, 1.6), 'LO QUE PROMETIÓ', 'EN LO QUE SE CONVIRTIÓ'))
at('Eso es el karma', LD('EL KARMA', 'smug', kicker='NO LLEGA DE AFUERA'))
at('Cada vez que eliges crecer más rápido', I([(scale_icon(960, 600, -16, 'CRECER', 'REVISAR', '#7b4dff'), .1, 'fade')], name='crecer_revisar'))
# — EL GIRO —
at('Y si crees que la historia termina en ruina', LD('EL GIRO', 'shock', kicker='ESPERA'))
at('En febrero de dos mil veintiséis, Kavak anunció', PN('FEBRERO 2026', '$300', 'MILLONES DE DÓLARES', 'NUEVA RONDA DE INVERSIÓN', 'FUENTE: REUTERS / KAVAK, 2026', numcol='#7ff0d8'))
at('Doscientos los puso', PI(money_bag(960, 520, 2.0), 'UN SOLO FONDO DE EE. UU.', '$200', 'MILLONES DE DÓLARES', source='FUENTE: REUTERS, 2026'))
at('Kavak dice que en diciembre de dos mil veinticinco', I([(calendar(760, 560, 'DIC 2025', '✓', 1.3, '#2ca58d'), 0, 'up'), (money_bag(1300, 640, 1.2), .5, 'pop')], name='rentable'))
at('Que cerró ese año con cerca de ciento veinte mil', PN('2025 · SEGÚN KAVAK', '120,000', 'OPERACIONES', '+40 % VS. 2024', 'FUENTE: KAVAK / EL CEO, 2026'))
at('Y que hoy la inteligencia artificial', I([(robot(760, 560, 1.8), 0, 'pop')] + [(notif(1340, 300 + i * 130, t, '#7b4dff'), .4 + i * .35, 'left') for i, t in enumerate(('Hola, ¿en qué te ayudo?', 'Tu cita está lista', 'Crédito preaprobado'))], name='ia'))
at('Entonces, ¿Kavak se salvó?', LY('focus', qmark_big(1300, 700, 1.4)))
at('Mira con atención lo que cambió', PP('sala', keys=((0, dict(expr='think', look=(.4, -.3))),), name='mira', **PROTA))
at('Kavak ya no presume solo de vender coches', I([(car_side(560, 700, 1.5, '#7b4dff'), 0, 'up'), ('<path d="M860,620 H1060 M1010,570 L1060,620 L1010,670" stroke="#1e1a2e" stroke-width="12" fill="none" stroke-linecap="round"/>', .5, 'wipe'), (money_bag(1360, 640, 1.4, '%'), .9, 'pop')], name='presta'))
at('entre sesenta y sesenta y cinco por ciento', PI(car_side(960, 560, 1.6, '#7b4dff'), 'SEGÚN KAVAK', '60–65 %', 'DE LOS AUTOS SE PAGAN A CRÉDITO', source='FUENTE: KAVAK VÍA EL CEO, 2026'))
at('y su brazo financiero ya ha prestado', PN('CRÉDITOS OTORGADOS', '+$1,000', 'MILLONES DE DÓLARES', '', 'FUENTE: KAVAK, 2026'))
at('En su propio portal de transparencia', PN('COSTO ANUAL TOTAL PROMEDIO', '26.8 %', 'SIN IVA', 'CRÉDITO PARA AUTOS', 'FUENTE: PORTAL DE TRANSPARENCIA DE KAVAK, 2026', numcol='#ffd27a'))
at('En otras palabras, el gran negocio', I([(calendar(260 + (i % 6) * 280, 330 + (i // 6) * 400, f'MES {i+1}', '$', .55, '#7b4dff'), .1 + i * .12, 'pop') for i in range(12)], name='pagos'))
at('Y el dinero nuevo no borró el golpe', lambda a, b: panel_fall(a, b, 'VALUACIÓN DE KAVAK', '$8,700 M · 2021', '$2,200 M · 2025', source='FUENTE: BLOOMBERG, 2025'))
at('Cuando le preguntaron a la empresa cuánto vale', I([('<g transform="rotate(-8 960 560)"><path d="M620,380 H1200 L1360,560 L1200,740 H620Z" fill="#ffffff" stroke="#2a2440" stroke-width="8"/><circle cx="1220" cy="560" r="26" fill="#2a2440"/></g>', 0, 'up'), (qmark_big(900, 660, 1.2), .5, 'pop')], name='cuanto_vale'))
at('Para abril de este año, según El Cronista', PC('UNICORNIOS DE MÉXICO', ('ANTES', 'KAVAK', 'EL MÁS VALIOSO'), ('ABRIL 2026', 'PLATA', 'YA LA REBASÓ'), 'FUENTE: EL CRONISTA, 2026'))
at('En cuanto a las quejas, según la oficina de prensa', PN('PROFECO · 2025', '218', 'QUEJAS CONTRA KAVAK', '', 'FUENTE: PROFECO VÍA EL CEO, 2026', numcol='#ff7cc0'))
at('Para ser justos, la propia Profeco', I([(medal(960, 560, 1.6), 0, 'pop')], rays=True, screen=[TAG('PROFECO:', 'ALTA CONCILIACIÓN')], name='medalla'))
at('Pero una cosa es resolver una queja', I([(scale_icon(960, 600, 0, 'RESOLVER', 'QUE NO EXISTA', '#7b4dff'), .1, 'fade')], name='resolver'))
at('Y para un cliente como Antonio', PAPER((), ((hush(1400, 560, 1.0), .6, 'pop'),), (Polaroid('ventanilla', person3(960, 1000, 2.3, expr='sad', **ANTONIO), 760, 560, 620, -3, .1),), 'antonio2'))
at('Para Iván, al cierre de esa investigación', E('sala', [P(900, 2.1, 975, keys=((0, dict(expr='sad', arm_r='ear')),), **IVAN)], name='ivan2'))
at('En enero de este año, un columnista', I([(doc_card(560, 150, 800, 800, 'COLUMNA', (('Diario', 'La Razón'), ('Fecha', 'Enero 2026')), rot=-2, head='#1e1238'), 0, 'up')], name='periodico'))
at('lo resumió con un título demoledor', PAPER((('La decadencia anunciada.', 960, 500, 110, .1),), ((pill(960, 580, 'LA RAZÓN · ENERO 2026', '#5b2bb5', size=24), .6, 'pop'),), (), 'columna'))
at('Hoy Kavak sigue viva', E('agencia', [P(960, 2.0, 975, keys=((0, dict(expr='neutral', arm_l='front', arm_r='front')),), **VEND)], name='sigue'))
at('tiene apenas uno por ciento', PI(pie(960, 520, 260, .01), 'MERCADO DE AUTOS USADOS', '1 %', 'SEGÚN LA PROPIA KAVAK', rays=False))
at('Y de aquel unicornio', I([(car_unicorn(960, 760, 2.2, '#b9b0d0'), 0, 'fade')], name='unicornio_gris'))
at('La propia empresa la reconoció', PAPER((('Crecer antes de tiempo.', 960, 480, 110, .1),), ((pill(960, 560, 'LO QUE KAVAK RECONOCIÓ', '#5b2bb5', size=24), .6, 'pop'),), (), 'reconoce'))
at('Porque la confianza no se compra con rondas', I([(money_bag(960, 620, 1.8), 0, 'pop'), (xmark(1180, 360, 80), .5, 'stamp')], name='no_dinero'))
at('No se compra con pilotos', I([(helmet(960, 560, 1.8), 0, 'pop'), (xmark(1230, 330, 80), .4, 'stamp')], name='no_casco'))
at('ni con porteros de la Selección', I([(ball(960, 560, 2.2), 0, 'pop'), (xmark(1180, 330, 80), .3, 'stamp')], name='no_balon'))
at('ni con salas llenas de pantallas', lambda a, b: panel_shot(a, b, [(screens_wall(960, 260), 0, 'fade'), (xmark(1560, 230, 80), .3, 'stamp')], name='no_pantallas'))
at('La confianza se construye coche por coche', E('calle', [], props=((shelf_cars(6, 960), 0, 'fade'),), over=[Checks([220 + i * 300 for i in range(6)], 820, .3, .3)], name='coche_por_coche'))
at('Y se pierde exactamente igual', E('calle', [], props=((shelf_cars(6, 960), 0, 'fade'),), over=[Checks([220 + i * 300 for i in range(6)], 820, .1, .25, '#d61f7f', '✕')], name='se_pierde'))
at('Kavak nació porque a su fundador', PAPER((), (), (Polaroid('calle', person3(760, 1000, 2.3, expr='shock', **FUND) + person3(1240, 1000, 2.3, expr='smug', **SHADY), 960, 560, 760, 2, .1),), 'origen2'))
at('Y cuando decidió crecer más rápido de lo que podía revisar', E('calle', [P(420, 2.0, 975, keys=((0, dict(expr='sad')),), **ISRAEL)], over=[Slide(tow_truck(1250, 930, 1.3, '#3b6fd6'), 0, 1300, .4, 7.0, easef=False)], name='grua2'))
at('Y en el próximo video', I([('<g><rect x="560" y="420" width="800" height="440" rx="20" fill="#ffb3cf"/><rect x="540" y="380" width="840" height="90" rx="20" fill="#ff8fb8"/></g>', 0, 'up'),
                               (''.join(f'<circle cx="{700+i*170}" cy="{620+(i%2)*60}" r="80" fill="#d9a066" stroke="#a8743a" stroke-width="6"/><circle cx="{680+i*170}" cy="{600+(i%2)*60}" r="10" fill="#4a2f1f"/><circle cx="{720+i*170}" cy="{640+(i%2)*60}" r="9" fill="#4a2f1f"/>' for i in range(4)), .5, 'pop')],
                              screen=[TAG('PRÓXIMO', 'VIDEO')], rays=True, name='proximo'))
at('Esto fue Se Lo Buscaron', endcard_dark)
at('Y recuerda: ninguna empresa cae', PQ('Y RECUERDA', 'NINGUNA EMPRESA CAE', 'POR CASUALIDAD'))
at('Todas, de una forma u otra', lambda a, b: (lambda sh: (sh.screen.append(btn_layer('sub', .8)), sh)[1])(lupe_dark(a, b, 'SE LO BUSCARON', 'wink', kicker='TODAS, DE UNA FORMA U OTRA')))


# ------------------------------------------------------------------ cortes extra dentro de paneles largos (nunca más de ~4 s sin cambio de imagen)
from tiempos import TT
EX = [
 (22, 'con base en testimonios de exempleados', E('oficina', [P(760, 2.0, 975, view='back', **EMP[0]), P(1160, 2.0, 975, view='back', **EMP[3])], name='testimonio')),
 (30, 'y que no refleja sus procesos', E('oficina', [P(960, 2.1, 975, keys=((0, dict(expr='smug', arm_l='cross', arm_r='cross')),), **VEND)], name='vend_niega')),
 (37, 'y te los voy a contar', LY('wink')),
 (79, 'su valor había caído a dos mil doscientos', PN('2025', '$2,200', 'MILLONES DE DÓLARES', '', 'FUENTE: BLOOMBERG, 2025', numcol='#ff7cc0')),
 (104, 'terminó señalada por algunos de ellos', E('ventanilla', [P(700, 2.0, 975, keys=((0, dict(expr='angry', arm_r='point')),), **CLI1), P(1220, 2.0, 975, view='left', keys=((0, dict(expr='angry', arm_l='point')),), **IVAN)], name='senalada')),
 (112, 'según lo reconoció su propio fundador', PP('oficina', keys=((0, dict(expr='worried', look=(.4, .2))),), name='fund_reconoce', **FUND)),
 (126, 'que te va a hacer dudar', PP('sala', keys=((0, dict(expr='think', look=(.5, -.4))),), name='dudar', **PROTA)),
 (195, 'El propio fundador lo reconoció', PP('oficina', keys=((0, dict(expr='worried', look=(-.4, .3))),), name='fund_millon', **FUND)),
 (195, 'un millón de dólares. Cada día', I([(calendar(700, 560, 'CADA', 'DÍA', 1.2, '#d61f7f'), 0, 'up'), (money_bag(1300, 640, 1.4), .3, 'pop')], extra=[Falling(8, 1000, 1600, 900, t_in=.4)], name='cada_dia')),
 (204, 'primero tienes que ver lo alto', I([], extra=[Slide(car_unicorn(960, 700, 2.0), 0, 0, 0, 1.2, dy0=420, dy1=-60)], rays=True, name='alto')),
 (289, 'y su valor se cuadruplicó', I([(money_bag(420 + i * 360, 640, 1.0), .05 + i * .25, 'pop') for i in range(4)], rays=True, name='x4')),
 (301, 'y una valuación de ocho mil setecientos', PN('SEPTIEMBRE 2021', '$8,700', 'MILLONES DE DÓLARES', 'SU VALOR MÁXIMO', 'FUENTE: BLOOMBERG LÍNEA, 2021', numcol='#7ff0d8')),
 (309, 'después del banco digital brasileño', I([(phone(960, 560, 1.0, app_listing('Banco', 'DIGITAL', 'Brasil')), 0, 'up')], rays=True, name='banco')),
 (356, 'a principios de dos mil veintidós ya eran', E('oficina', [P(330 + i * 250, 1.7, 975, keys=((0, dict(expr='happy')),), **EMP[i % 4]) for i in range(6)], name='ocho_mil')),
 (396, 'con una inversión de ciento veinte', PN('JULIO 2022', '$120', 'MILLONES DE DÓLARES', 'COLOMBIA · CHILE · PERÚ', 'FUENTE: EXPANSIÓN, 2022')),
 (403, 'con al menos sesenta millones más', PN('TURQUÍA', '$60', 'MILLONES DE DÓLARES', 'COMO MÍNIMO', 'FUENTE: EXPANSIÓN, 2022')),
 (409, 'para finales de ese año, según Expansión', E('calle', [Actor(300, 975, 2.0, walk=(-100, 900, .1, 2.6), keys=((0, dict(expr='smug', arm_r='hold')),), prop=suitcase(60, -60), view='right', **FUND)], name='viaja')),
 (428, 'la dirección se había propuesto vender', PN('LA META · 2022', '17,000', 'AUTOS AL MES', '', 'FUENTE: EXEMPLEADOS VÍA BLOOMBERG LÍNEA', numcol='#7ff0d8')),
 (428, 'La cifra real, según esas mismas fuentes', PB('AUTOS AL MES · 2022', [('LA META', 1.0, '17,000', '#2ce5c3', .05), ('LA REALIDAD', .21, '3,500', '#ff2d95', .6)], 'FUENTE: EXEMPLEADOS VÍA BLOOMBERG LÍNEA')),
 (463, 'sobre a qué se iba parte de ese dinero', I([(money_bag(860, 640, 1.5), 0, 'pop'), (qmark_big(1300, 640, 1.2), .4, 'pop')], name='a_que')),
 (505, 'había algo que se estaba quedando atrás', PP('ventanilla', keys=((0, dict(expr='sad', look=(.3, .3))),), name='atras', **CLI1)),
 (531, 'en todo dos mil diecinueve hubo una sola queja', PN('2019', '1', 'QUEJA EN TODO EL AÑO', '', 'FUENTE: EXPANSIÓN CON DATOS DE PROFECO')),
 (531, 'En dos mil veintiuno, noventa y tres', PN('2021', '93', 'QUEJAS', '', 'FUENTE: EXPANSIÓN CON DATOS DE PROFECO', numcol='#ff7cc0')),
 (531, 'Y solo entre enero y septiembre', PB('QUEJAS ANTE PROFECO', [('2019', .01, '1', '#7b4dff', .05), ('2021', .6, '93', '#a646ff', .1), ('ENE–SEP 2022', 1.0, '154', '#ff2d95', .6)], 'FUENTE: EXPANSIÓN CON DATOS DE PROFECO, 2022')),
 (542, 'y eso que todavía faltaban', calendar_ins('FALTABAN', '3', '#7b4dff')),
 (548, 'que no regresaba depósitos', I([(doc_card(660, 170, 600, 760, 'DEPÓSITO', (('Monto', '$ ••••'), ('Estado', 'Pendiente'))), 0, 'up'), (stamp3('NO DEVUELTO', 960, 600, -10, size=84), .5, 'stamp')], name='deposito')),
 (548, 'que no cumplía garantías', I([(doc_card(660, 170, 600, 760, 'GARANTÍA', (('Cobertura', '3 meses'), ('Estado', '—')), rot=2), 0, 'up'), (stamp3('INCUMPLIDA', 960, 600, -10, size=84), .5, 'stamp')], name='garantia2')),
 (548, 'y que no entregaba a tiempo', E('sala', [P(900, 2.1, 975, keys=((0, dict(expr='worried', arm_l='cross', arm_r='cross', look=(.6, 0))),), **CLI3)], name='espera_entrega')),
 (603, 'que había tenido su fundador cuando lo estafaron', E('calle', [P(640, 2.0, 975, keys=((0, dict(expr='shock', arm_l='up', arm_r='up')),), **FUND), P(1240, 2.0, 975, view='left', keys=((0, dict(expr='smug', arm_r='point')),), **SHADY)], name='eco_estafa')),
 (620, 'o prefieres al vendedor de siempre', E('calle', [P(620, 2.0, 975, keys=((0, dict(expr='happy', arm_r='point')),), **SOCIO)], props=((car_side(1220, 930, 1.8, '#ff7a59', flip=True), 0, 'fade'), (sale_sign(1220, 780), .3, 'pop')), name='vendedor')),
 (630, 'porque lo que viene ahora', I([(car_crab(960, 700, 1.6), 0, 'pop'), (qmark_big(1500, 460, 1.0, '#ff2d95'), .4, 'pop')], rays=True, name='teaser')),
 (646, 'tenía, de pronto, un problema', PP('oficina', keys=((0, dict(expr='shock', look=(0, .2))),), name='problema', **FUND)),
 (657, 'del área operativa en México y Brasil', E('agencia', [Actor(800 + i * 400, 975, 1.9, walk=(800 + i * 400, 2200, .2 + i * .4, 5.0 + i * .4), keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),), prop='<rect x="-40" y="-190" width="80" height="56" rx="6" fill="#c9a77a"/>', view='right', **EMP[i + 1]) for i in range(2)], name='operativos')),
 (664, 'y que en Argentina', PN('ARGENTINA', '200', 'PERSONAS, APROX.', '', 'SEGÚN UN EXEMPLEADO, VÍA BLOOMBERG LÍNEA', numcol='#ff7cc0')),
 (693, 'de manera indefinida', I([(sign_box(960, 560, 640, 150, 'PAUSA INDEFINIDA', '#d61f7f', '#ffffff', 64), 0, 'stamp')], rays=True, name='pausa')),
 (706, 'sus patios de exhibición en México', E('agencia', [P(960, 1.9, 975, keys=((0, dict(expr='sad', arm_l='hips', arm_r='hips')),), **VEND)], name='patio_vacio')),
 (717, 'se conoció la cifra que resume', LY('focus')),
 (724, 'solo con inversionistas que ya estaban dentro', E('oficina', [P(640 + i * 320, 1.9, 975, view=('right', 'left', 'left')[i], keys=((0, dict(expr='neutral')),), **VEND) for i in range(3)], name='junta')),
 (758, 'su gemela ya había recorrido', two_icons(car_side(560, 700, 1.6, '#7b4dff'), car_side(1360, 700, 1.6, '#2ce5c3'), 'KAVAK', 'CARVANA')),
 (909, 'A los autos con problemas técnicos', I([(car_side(860, 760, 2.0, '#7b4dff'), 0, 'up'), (doc_card(1260, 200, 480, 560, 'FACTURA', (('Folio', '¿?'),), rot=4), .4, 'up')], name='problemas')),
 (909, 'internamente y de manera informal', E('oficina', [P(700, 2.0, 975, keys=((0, dict(expr='smug', arm_r='ear')),), view='right', **EMP[1]), P(1080, 2.0, 975, keys=((0, dict(expr='happy')),), view='left', **EMP[0])], name='informal')),
 (909, 'les decían autos cangrejo', I([(car_crab(960, 760, 2.0), 0, 'pop')], extra=[Shake(claws(960, 760, 2.0), t_in=0, amp=6, f=8)], rays=True, name='cangrejo_dia')),
 (958, 'que cada auto pasa por una inspección', E('agencia', [P(640, 2.0, 975, keys=((0, dict(expr='happy', arm_r='point')),), **EMP[3])], props=((car_side(1250, 900, 1.6, '#4f8fe6'), 0, 'fade'),), over=[Checks([1250], 640, .6)], name='inspecciona')),
 (972, 'para algún trabajo extra', E('agencia', [P(760, 2.0, 975, keys=((0, dict(expr='worried', arm_l='front', arm_r='front')),), **EMP[0])], props=((car_side(1260, 900, 1.6, '#ff7a59'), 0, 'fade'),), name='taller2')),
 (990, 'construyó una empresa de miles de millones', I([(car_unicorn(860, 760, 1.8), 0, 'pop'), (money_bag(1450, 640, 1.2), .4, 'pop')], rays=True, name='imperio')),
 (1013, 'lo construyes tú', PP('oficina', keys=((0, dict(expr='think', look=(.4, -.3))),), name='decision', **FUND)),
 (1033, 'uno de los fondos de inversión más famosos', E('oficina', [P(700, 2.0, 975, keys=((0, dict(expr='happy', arm_r='point')),), view='right', **VEND), P(1220, 2.0, 975, view='left', keys=((0, dict(expr='happy', arm_l='wave')),), **FUND)], name='fondo')),
 (1033, 'Fue la mayor inversión', PQ('RÉCORD', 'SU MAYOR INVERSIÓN', 'EN UNA SOLA EMPRESA DE LATAM')),
 (1052, 'alrededor de cuarenta por ciento más', PN('2025 VS. 2024', '+40 %', 'OPERACIONES', '', 'FUENTE: KAVAK, 2026', numcol='#7ff0d8')),
 (1086, 'sin contar el impuesto', I([(phone(960, 560, 1.0, '<rect x="-136" y="-282" width="272" height="70" fill="#7b4dff"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff">CRÉDITO</text>'
                                       + ''.join(f'<rect x="-110" y="{-170+i*80}" width="220" height="60" rx="12" fill="#f1ecfb"/><text x="0" y="{-130+i*80}" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#1e1a2e">Pago {i+1}</text>' for i in range(5))), 0, 'up')], name='pagos2')),
 (1121, 'según la oficina de prensa', E('ventanilla', [P(960, 2.0, 975, view='back', **CLI3)], name='profeco')),
 (1144, 'la solución llegó demasiado tarde', PP('ventanilla', keys=((0, dict(expr='sad', look=(.2, .3))),), name='tarde', **ANTONIO)),
 (1181, 'antes de expandirse', PW([('Mexico', 0), ('Brazil', 0), ('Argentina', 0), ('Chile', 0), ('Colombia', 0), ('Peru', 0), ('Turkey', 0)], closed=[('Colombia', .3), ('Peru', .5)], cam=(1.15, 1.2, (.42, .52), (.43, .52)))),
 (1181, 'y entender mejor cada mercado', PP('oficina', keys=((0, dict(expr='think', look=(.5, -.4))),), name='entender', **FUND)),
]
for hint, ph, fn in EX: B.append((max(0.0, TT(ph, hint) - .12), fn))
B.sort(key=lambda b: b[0])
B = [b for i, b in enumerate(B) if i + 1 == len(B) or B[i + 1][0] - b[0] > .3]
EX2 = [
 (49, 'en la compra y venta de autos usados', E('calle', [P(960, 1.9, 975, keys=((0, dict(expr='worried', arm_l='hips', arm_r='hips')),), **CLI3)], props=((car_side(480, 940, 1.3, '#ff7a59'), 0, 'fade'), (sale_sign(480, 830), .2, 'pop'), (car_side(1440, 940, 1.3, '#2fbf9b', flip=True), 0, 'fade'), (sale_sign(1440, 830), .4, 'pop')), name='compraventa')),
 (132, 'que construyó un imperio', I([(car_unicorn(860, 760, 1.8), 0, 'pop'), (money_bag(1450, 640, 1.2), .4, 'pop')], rays=True, name='imperio0')),
 (132, 'Y del karma que le llegó', LY('smug')),
 (154, 'Según ha contado la prensa de negocios', I([(doc_card(560, 150, 800, 800, 'PRENSA', (('Sección', 'Negocios'), ('Tema', 'El fundador')), rot=-2, head='#1e1238'), 0, 'up')], name='prensa')),
 (170, 'Si la gente le tenía miedo', E('calle', [P(640, 2.0, 975, keys=((0, dict(expr='worried', arm_l='front', arm_r='front')),), view='right', **CLI1), P(1240, 2.0, 975, view='left', keys=((0, dict(expr='smug', arm_r='hold')),), **SHADY)], name='miedo')),
 (170, 'alguien podía cobrar por quitarle ese miedo', I([(money_bag(760, 640, 1.4), 0, 'pop'), (bigcheck(1300, 560), .4, 'pop')], rays=True, name='cobrar_miedo')),
 (256, 'cerró una ronda de inversión con fondos', E('oficina', [P(700, 2.0, 975, keys=((0, dict(expr='happy', arm_r='front')),), view='right', **VEND), P(1220, 2.0, 975, view='left', keys=((0, dict(expr='happy', arm_l='front')),), **FUND)], name='trato')),
 (282, 'y Kavak apareció en su casco', I([(helmet(960, 600, 2.8), 0, 'up')], rays=True, cam=(1.1, 1.25, (.52, .5), (.5, .45)), name='casco2')),
 (320, 'como Televisa, Peñoles', I([(building_torre(560 + i * 400, 1000, (1.2, 1.4, 1.1)[i % 3]), i * .2, 'up') for i in range(3)] + [(car_unicorn(1520, 920, 1.3), .8, 'pop')], name='bolsa')),
 (377, 'Un coche hay que comprarlo', E('agencia', [P(760, 2.0, 975, keys=((0, dict(expr='worried', arm_l='front', arm_r='front')),), **EMP[0])], props=((car_side(1260, 900, 1.6, '#4f8fe6'), 0, 'fade'),), over=[Checks([(1100, 600), (1260, 600), (1420, 600)], 0, .6, .5)], name='pieza')),
 (469, 'con datos en tiempo real', lambda a, b: panel_shot(a, b, [(screens_wall(960, 250), 0, 'fade')], name='pantallas', cam=(1.3, 1.4, (.5, .45), (.5, .5)))),
 (469, 'a la que internamente llamaban', LY('shock')),
 (489, 'el fundador habría propuesto', PP('oficina', keys=((0, dict(expr='happy', look=(.5, -.3))),), name='propone', **FUND)),
 (489, 'su propio coche eléctrico', I([(ev_car(960, 760, 2.4), 0, 'up')], rays=True, cam=(1.1, 1.2, (.5, .55), (.5, .5)), name='electrico2')),
 (742, 'que todavía no había logrado ser rentable', I([(calendar(860, 560, 'UN AÑO', '12', 1.3, '#7b4dff'), 0, 'up'), (xmark(1300, 330, 80), .5, 'stamp')], name='no_rentable')),
 (751, 'cuando la valuación crece más rápido', I([(scale_icon(960, 600, 16, 'VALUACIÓN', 'NEGOCIO', '#7b4dff'), .1, 'fade')], name='valua_negocio')),
 (812, 'se pone más oscura', LD('LO MÁS OSCURO', 'shock', kicker='AHORA SÍ')),
 (823, 'un nombre ficticio para proteger', PP('ventanilla', keys=((0, dict(expr='neutral', look=(.3, 0))),), name='ficticio', **ANTONIO)),
 (863, 'y se comprometía a guardar silencio', I([(hush(960, 560, 2.2), 0, 'pop')], rays=True, name='silencio2')),
 (892, 'seguía sin respuesta de la empresa', I([(phone(760, 560, 1.0, social_post(('Hola, sigo', 'esperando…'), 'Iván', '0')), 0, 'up')] + [(notif(1380, 300 + i * 130, 'Sin respuesta', '#7b4dff'), .4 + i * .4, 'left') for i in range(3)], name='sin_resp')),
 (935, 'se sacrificaron algunas revisiones', I([(doc_card(560, 170, 800, 760, 'REVISIÓN LEGAL', (('Factura', ''), ('Robo', ''), ('Peritaje', '')), rot=1), 0, 'up'), (stamp3('OMITIDO', 960, 640, -10, size=100), .5, 'stamp')], name='omitido')),
 (946, 'para detectar autos remarcados', I([(doc_card(660, 170, 600, 760, 'NÚMERO DE SERIE', (('Original', '3VW•••••41'), ('En el auto', '3VW•••••14'))), 0, 'up')], extra=[mg.HandCircle(1060, 470, 240, 80, t_in=.8, seed=6, col=(127, 31, 214))], name='serie')),
 (1044, 'gracias sobre todo a México', lambda a, b: panel_map_mx(a, b, 'MÉXICO, SU MOTOR')),
 (1069, 'Presume de prestar dinero', I([(money_bag(960, 620, 2.0, '%'), 0, 'pop')], rays=True, name='presta2')),
 (1112, 'en el ranking de los unicornios', I([(car_unicorn(960, 760, 2.0, '#b9b0d0'), 0, 'up'), (xmark(1500, 400, 100), .5, 'stamp')], name='ranking')),
 (1129, 'por resolver muchas de esas quejas', E('ventanilla', [P(700, 2.0, 975, keys=((0, dict(expr='happy', arm_r='front')),), view='right', **VEND), P(1220, 2.0, 975, view='left', keys=((0, dict(expr='neutral')), (1.5, dict(expr='happy'))), **CLI3)], name='concilia')),
 (1163, 'Es más pequeña, más cuidadosa', E('agencia', [P(760, 1.9, 975, keys=((0, dict(expr='neutral')),), **EMP[3])], props=((car_side(1300, 900, 1.4, '#7b4dff'), 0, 'fade'),), name='pequena')),
 (1163, 'por fin gana dinero', I([(money_bag(860, 640, 1.5), 0, 'pop'), (bigcheck(1400, 560), .4, 'pop')], rays=True, name='gana')),
 (1213, 'terminó viendo cómo algunos', PAPER((), (), (Polaroid('calle', person3(960, 1000, 2.3, expr='shock', **ISRAEL), 420, 520, 460, -5, .1), Polaroid('ventanilla', person3(960, 1000, 2.3, expr='worried', **ANTONIO), 960, 600, 460, 3, .3),
                                                     Polaroid('sala', person3(960, 1000, 2.3, expr='sad', **IVAN), 1500, 520, 460, -3, .5)), 'clientes2')),
 (1221, 'y que ahora están pagando la cuenta', I([(doc_card(660, 170, 600, 760, 'LA CUENTA', (('Concepto', 'Karma'), ('Estado', 'Pendiente')), ('TOTAL', '$$$')), 0, 'up')], name='cuenta')),
 (1232, 'porque cada semana te contamos', I([(calendar(960, 560, 'SEMANA', '▶', 1.4, '#7b4dff'), 0, 'up')], rays=True, name='semana')),
]
for hint, ph, fn in EX2: B.append((max(0.0, TT(ph, hint) - .12), fn))
B.sort(key=lambda b: b[0])
B = [b for i, b in enumerate(B) if i + 1 == len(B) or B[i + 1][0] - b[0] > .3]

S = B
from dinamica import split_fast as split

class _Dummy:
    def __init__(self, t0, t1, kind, name):
        self.t0, self.t1, self.kind, self.name = t0, t1, kind, name
        self.layers, self.screen, self.cam, self.flash, self.hud, self.nosplit = [], [], (1, 1, (.5, .5), (.5, .5)), False, {}, False

def build():
    import os, json
    rg = os.environ.get('RANGE'); kc = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'kavak_kinds.json')
    kinds = json.load(open(kc)) if rg and os.path.exists(kc) else None
    if rg: ra, rb = map(float, rg.split())
    shots = []
    for i, (t0, fn) in enumerate(S):
        t1 = S[i + 1][0] if i + 1 < len(S) else END
        if kinds and len(kinds) == len(S) and (t1 < ra - 1 or t0 > rb + 1):
            shots.append(_Dummy(round(t0, 3), round(t1, 3), *kinds[i])); continue
        sh = fn(round(t0, 3), round(t1, 3)); sh.name = sh.name or f'p{i:03d}'
        sh.layers = [L_ for L_ in sh.layers if not (isinstance(L_, Layer) and L_.tile is None)]
        sh.screen = [L_ for L_ in sh.screen if not (isinstance(L_, Layer) and L_.tile is None)]
        shots.append(sh)
    if not rg:
        json.dump([[getattr(x, 'kind', ''), x.name] for x in shots], open(kc, 'w'))
    from dinamica import dinamizar
    from tiempos import ST, TS
    ns, nk = dinamizar(shots, list(zip(TS, ST)))
    print('dinamismo: stickers', ns, 'palabras', nk)
    return shots

if __name__ == '__main__':
    import time; t = time.time(); sh = build()
    d = [s.t1 - s.t0 for s in sh]
    print(len(sh), 'planos', round(time.time() - t, 1), 's; dur media', round(sum(d) / len(d), 2), 'min', round(min(d), 2), 'max', round(max(d), 2), 'END', END)
    for s in sh:
        if s.t1 - s.t0 < .9 or s.t1 - s.t0 > 12: print('  revisar', s.name, round(s.t0, 1), round(s.t1 - s.t0, 2))

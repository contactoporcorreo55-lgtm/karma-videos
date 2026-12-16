# Guion de planos — Se Lo Buscaron · PRUEBA 2 (estilo HUMANO 3.0 de día) · Kavak (1:46). 100 % animación propia.
# Historia con personajes que actúan + inserciones de documentos/celulares/datos sobre crema. Cortes secos casi siempre.
from estilo3 import *
from scenes import MAPS, btn_layer
import mg, re as _re

VEND = dict(top='#2a2540', style='suit', accent='#ff2d95')          # vendedor / directivo
CLI1 = dict(top='#2fbf9b', style='jacket', hair='long', hair_col='#8a4b2a', pants='#3a3550')
CLI2 = dict(top='#f28c5b', style='hoodie', hair='short', hair_col='#2f2219', pants='#4a5a8a')
CLI3 = dict(top='#5aa9e6', style='shirt', hair='beanie', hair_col='#f2f2f2', pants='#2f3a5a')

def roll(x, y, txt, t_in=.2, col='#7b4dff', size=230, dur=.9):
    """Cifra que cuenta desde 0 (dígitos de ancho fijo) en tinta ultravioleta."""
    has = bool(mg.NUM_RE.match(txt))
    def f(img, lt, d):
        if lt < t_in: return
        p = min(1, (lt - t_in) / dur); a = ease(min(1, (lt - t_in) / .15))
        if has:
            t, dx, dy, wc, hc = roll_tile(mg.roll_text(txt, p), txt, 'anton', int(size * 1.1), col, 2)
            blend(img, t, x * 1.1 - wc / 2 + dx, y * 1.1 - hc + dy, a)
        else:
            t = text_tile(txt, 'anton', int(size * 1.1), col, 2); blend(img, t, x * 1.1 - t.shape[1] / 2, y * 1.1 - t.shape[0], a)
    fn = Fn(f); fn.roll = (t_in, dur, has); return fn

def mexico_light(pin_lab):
    nb = ''.join(f'<path d="{d}" fill="#ece6f6" stroke="#d6cce8" stroke-width="2"/>' for d in MAPS['mexico_nb'])
    x, y = MAPS['mx_pins']['cdmx']
    return [(nb, 0, 'fade'), (f'<path d="{MAPS["mexico"]}" fill="#d9ccff" stroke="#7b4dff" stroke-width="5"/>', .1, 'fade'),
            (f'<g><circle cx="{x}" cy="{y}" r="16" fill="#ff2d95"/><circle cx="{x}" cy="{y}" r="34" fill="none" stroke="#ff2d95" stroke-width="5"/>'
             f'<path d="M{x},{y} L{x-150},{y+130} H{x-560}" stroke="#1e1a2e" stroke-width="4" fill="none"/>'
             f'<text x="{x-560}" y="{y+115}" font-family="SLB Display" font-size="62" fill="#1e1a2e">{pin_lab}</text></g>', .7, 'pop')]

def americas_light(t0, t1):
    body = ''.join(f'<path d="{c["d"]}" fill="{"#b9a3ff" if c["n"] in ("Mexico", "Brazil", "Chile") else "#ebe5f5"}" stroke="#cfc4e6" stroke-width=".8"/>' for c in MAPS['world'] if c['d'])
    pins = [(502, 454, 'MÉXICO', .1, -1), (735, 662, 'BRASIL', 1.8, 1), (652, 738, 'CHILE', 2.4, -1)]
    items = [(body, 0, 'fade')]
    for x, y, lab, ti, side in pins:
        tx, anc = (x + 14, 'start') if side > 0 else (x - 14, 'end')
        items.append((f'<g><circle cx="{x}" cy="{y}" r="7" fill="#ff2d95"/><text x="{tx}" y="{y+24}" text-anchor="{anc}" font-family="SLB Display" font-size="24" fill="#1e1a2e">{lab}</text></g>', ti, 'pop'))
    sh = inserto(t0, t1, items, cam=(2.15, 2.3, (618 / 1920, 600 / 1080), (628 / 1920, 620 / 1080)), name='mapa_america')
    sh.layers.append(mg.Route([(p[0], p[1]) for p in pins], t_in=1.5, dur=1.5, col=(149, 45, 255)))
    return sh

def three_docs(t0, t1):
    items = [(doc_card(150, 230, 430, 560, 'FACTURA', (('Vehículo', 'Seminuevo'), ('Serie', '••••••'), ('Motor', '••••')), rot=-4), 0, 'up'),
             (doc_card(745, 210, 430, 560, 'FACTURA', (('Vehículo', 'Seminuevo'), ('Serie', '••••••'), ('Motor', '••••')), rot=2), .15, 'up'),
             (doc_card(1340, 230, 430, 560, 'FACTURA', (('Vehículo', 'Seminuevo'), ('Serie', '••••••'), ('Motor', '••••')), rot=-1), .3, 'up'),
             (stamp3('IRREGULAR', 365, 600, -12), 1.5, 'stamp'), (stamp3('ALTERADA', 960, 600, 8), 2.7, 'stamp'), (stamp3('INVÁLIDA', 1555, 600, -6), 3.6, 'stamp')]
    sh = inserto(t0, t1, items, screen=[TAG('AUTOS SEMINUEVOS CON FACTURAS…', t=.1)], name='facturas', cam=(1.0, 1.06, (.5, .5), (.5, .52)))
    sh.nosplit = True; return sh

def cards_no(t0, t1):
    items = []
    for i, (txt, ti) in enumerate((('COYOTES', .05), ('REGATEOS', 1.1), ('SORPRESAS', 2.1))):
        x = 250 + i * 520
        items.append((f'<g><rect x="{x+8}" y="372" width="420" height="340" rx="18" fill="#000" opacity=".12"/><rect x="{x}" y="360" width="420" height="340" rx="18" fill="#ffffff"/>'
                      f'<text x="{x+210}" y="470" text-anchor="middle" font-family="SLB UI" font-size="34" letter-spacing="4" fill="#6b6680">NADA DE</text>'
                      f'<text x="{x+210}" y="580" text-anchor="middle" font-family="SLB Display" font-size="84" fill="#1e1a2e">{txt}</text></g>', ti, 'up'))
        items.append((f'<g><circle cx="{x+390}" cy="390" r="52" fill="#d61f7f"/><path d="M{x+368},368 L{x+412},412 M{x+412},368 L{x+368},412" stroke="#ffffff" stroke-width="13" stroke-linecap="round"/></g>', ti + .45, 'stamp'))
    return inserto(t0, t1, items, name='nada_de')

def lines_light(t0, t1, title, col, pts):
    P_ = [((330 + i * 1260 / (len(pts) - 1)) * 1.1, (840 - 500 * v) * 1.1) for i, v in enumerate(pts)]
    c = tuple(int(v) for v in hexrgb(col)[::-1])
    def f(img, lt, dur):
        p = ease((lt - .3) / max(1.0, dur * .7)); upto = p * (len(P_) - 1); out = [P_[0]]
        for i in range(1, len(P_)):
            if i <= upto: out.append(P_[i])
            else:
                fr = upto - (i - 1)
                if fr > 0: out.append((lerp(P_[i - 1][0], P_[i][0], fr), lerp(P_[i - 1][1], P_[i][1], fr)))
                break
        if len(out) > 1: cv2.polylines(img, [np.int32(np.array(out) * 16)], False, c, 12, cv2.LINE_AA, shift=4)
        hx, hy = out[-1]; cv2.circle(img, (int(hx * 16), int(hy * 16)), 15 * 16, c, -1, cv2.LINE_AA, shift=4)
    items = [('<g><rect x="250" y="180" width="1420" height="760" rx="20" fill="#ffffff"/><path d="M330,840 H1600 M330,320 V840" stroke="#d8d4e6" stroke-width="4"/></g>', 0, 'fade'),
             (f'<text x="960" y="260" text-anchor="middle" font-family="SLB Display" font-size="64" fill="#1e1a2e">{title}</text>', .1, 'focus')]
    sh = inserto(t0, t1, items, name='linea'); sh.layers.append(Fn(f)); return sh

def ranking_light(t0, t1):
    items = [('<g><rect x="430" y="150" width="1060" height="790" rx="20" fill="#ffffff"/><rect x="430" y="150" width="1060" height="90" rx="20" fill="#7b4dff"/><rect x="430" y="210" width="1060" height="30" fill="#7b4dff"/></g>', 0, 'fade'),
             ('<text x="960" y="212" text-anchor="middle" font-family="SLB UI" font-size="40" letter-spacing="6" fill="#ffffff">LISTA DE INCONFORMIDADES</text>', .1, 'fade')]
    for i in range(4):
        y = 300 + i * 130
        if i == 0:
            items.append((f'<g><rect x="500" y="{y}" width="920" height="104" rx="14" fill="#fde7f2" stroke="#d61f7f" stroke-width="4"/><text x="560" y="{y+74}" font-family="SLB Display" font-size="70" fill="#d61f7f">1</text><text x="660" y="{y+76}" font-family="SLB Display" font-size="74" fill="#1e1a2e">KAVAK</text></g>', 1.5, 'stamp'))
        else:
            items.append((f'<g><rect x="500" y="{y}" width="920" height="104" rx="14" fill="#f4f1fa"/><text x="560" y="{y+74}" font-family="SLB Display" font-size="70" fill="#b9b0d0">{i+1}</text><rect x="660" y="{y+40}" width="{420-i*70}" height="26" rx="10" fill="#e2dcef"/></g>', .4 + (3 - i) * .2, 'left'))
    items.append((source_line('FUENTE: AMÉRICA RETAIL, 2026', 905), 1.0, 'up'))
    sh = inserto(t0, t1, items, name='ranking'); sh.layers.append(mg.HandCircle(860, 352, 400, 76, t_in=2.1, seed=7, col=(127, 31, 214)))
    sh.layers.insert(0, Layer(None)); return sh

def lupe_inter(t0, t1, expr='shock', title=''):
    items = [(lupe(960, 560, 1.15, expr, ang=-12), .1, 'popbob')]
    if title: items.insert(0, (f'<text x="960" y="200" text-anchor="middle" font-family="SLB Display" font-size="120" fill="#1e1a2e">{title}</text>', .05, 'focus'))
    sh = inserto(t0, t1, items, name='lupe')
    sh.layers.insert(0, mg.Rays(960, 560, t_in=.05, amt=.18, col=(255, 200, 225), r=1200)); return sh

def endcard(t0, t1):
    items = [('<text x="960" y="250" text-anchor="middle" font-family="SLB Display" font-size="160" fill="#1e1a2e" letter-spacing="4">SE LO BUSCARON</text>', .1, 'focus'),
             (lupe(960, 600, .95, 'wink', ang=-12), .3, 'popbob')]
    sh = inserto(t0, t1, items, name='cierre'); sh.layers.insert(0, mg.Rays(960, 600, t_in=.05, amt=.2, col=(255, 200, 225), r=1200))
    sh.screen.append(btn_layer('sub', 1.2)); return sh

def car_arrives(t0, t1):
    car = layer3(car_side(1320, 930, 1.9, '#7b4dff', flip=True))
    class Arrive:
        world = True
        def draw(self, img, lt, d):
            p = ease(min(1, lt / .9)); blend(img, car['img'], car['x'] + (1 - p) * 1100, car['y'])
    return escena(t0, t1, 'calle', [P(520, 2.0, 975, keys=((0, dict(expr='happy', arm_r='wave')),), **PROTA), Arrive()], cam=(1.0, 1.04, (.5, .55), (.52, .55)), name='entrega')

def car_smoke(t0, t1):
    car = car_side(1250, 930, 1.9, '#7b4dff', flip=True)
    smoke = ''.join(f'<circle cx="{1500+dx}" cy="{720+dy}" r="{r}" fill="#9a96a8" opacity=".75"/>' for dx, dy, r in ((0, 0, 50), (50, -60, 64), (-30, -120, 72), (40, -190, 84)))
    return escena(t0, t1, 'calle', [P(560, 2.0, 975, keys=((0, dict(expr='shock', arm_l='up', arm_r='up')),), **PROTA)],
                  props=((car, 0, 'fade'), (smoke, .4, 'pop')), screen=[TAG('FALLAS EN LA', 'ENTREGA')], name='humo')

E = END = 106.4
S = [
    (0.0,  lambda a, b: escena(a, b, 'sala', [P(760, 2.05, 975, keys=((0, dict(expr='happy', arm_l='front', arm_r='front')), (2.2, dict(look=(.6, -.3)))), **PROTA)],
                               screen=[TAG('TU PRIMER AUTO'), SAY('Ya casi junto para mi primer auto…', 760, .6)], name='ahorro')),
    (4.4,  lambda a, b: inserto(a, b, [(phone(960, 560, 1.0, app_listing('Sedán seminuevo', 'PRECIO FIJO', 'Entrega a domicilio')), 0, 'up')], screen=[TAG('LO ELIGES EN UNA', 'APP')], name='app')),
    (6.3,  lambda a, b: primer_plano(a, b, 'sala', keys=((0, dict(expr='happy')),), top='#7b4dff', hair='cap', screen=[SAY('¡Pagado!', 960, .15)], name='pagado')),
    (7.9,  car_arrives),
    (9.0,  lambda a, b: inserto(a, b, [(doc_card(660, 170, 600, 760, 'FACTURA', (('Vehículo', 'Seminuevo'), ('Comprador', 'Tú'), ('Serie', '••••••'), ('Origen', '¿?')), ('TOTAL', '$ •••••')), 0, 'up'),
                                      (stamp3('NO CUADRA', 960, 560, -12, size=96), .7, 'stamp')], name='factura')),
    (10.9, lambda a, b: inserto(a, b, [(doc_card(560, 150, 800, 760, 'INVESTIGACIÓN', (('Medio', 'El CEO'), ('Publicada', 'Este año'), ('Tema', 'Autos seminuevos')), head='#1e1238', rot=1), 0, 'up'),
                                      (source_line('FUENTE: EL CEO, 2026'), .8, 'up')], name='investigacion')),
    (14.9, lambda a, b: escena(a, b, 'ventanilla', [P(560, 1.95, 975, view='back', **CLI1), P(960, 1.95, 975, view='back', **CLI2), P(1360, 1.95, 975, view='back', **CLI3)],
                               screen=[TAG('CLIENTES DE', 'KAVAK')], name='fila')),
    (17.5, three_docs),
    (22.5, lambda a, b: primer_plano(a, b, 'agencia', keys=((0, dict(expr='smug')), (2.0, dict(expr='think', look=(.7, -.4)))), top='#7b4dff', hair='cap', name='ironico')),
    (26.6, lambda a, b: escena(a, b, 'agencia', [P(760, 2.0, 975, keys=((0, dict(expr='happy', arm_r='point')),), **VEND)],
                               screen=[TAG('LA', 'PROMESA'), SAY('¡Aquí no hay sorpresas!', 760, .5)], name='promesa')),
    (29.3, lambda a, b: escena(a, b, 'agencia', [P(700, 2.0, 975, keys=((0, dict(expr='happy', arm_l='hips')),), **VEND),
                                                 P(1260, 2.0, 975, view='left', keys=((0, dict(expr='neutral')), (1.6, dict(expr='happy'))), **PROTA)],
                               screen=[SAY('¿Así de fácil?', 1260, .9)], name='facil')),
    (33.8, lambda a, b: inserto(a, b, [(phone(960, 560, 1.0, '<rect x="-136" y="-282" width="272" height="70" fill="#ff7a59"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff">COMIDA</text>'
                                             '<circle cx="0" cy="-60" r="90" fill="#ffd27a"/><text x="0" y="90" text-anchor="middle" font-family="SLB UI" font-size="28" fill="#1e1a2e">Llega en 20 min</text>'
                                             '<rect x="-116" y="170" width="232" height="56" rx="28" fill="#2ce5c3"/><text x="0" y="207" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#0b2a26">PEDIR</text>'), 0, 'up')],
                                screen=[TAG('TAN FÁCIL COMO PEDIR', 'COMIDA')], name='comida')),
    (36.7, cards_no),
    (40.3, lambda a, b: escena(a, b, 'agencia', [P(520, 1.85, 975, keys=((0, dict(expr='happy')),), **CLI1), P(860, 1.95, 975, keys=((0, dict(expr='happy', arm_r='wave')),), **CLI2),
                                                 P(1200, 1.9, 975, keys=((0, dict(expr='happy', arm_l='point')),), **VEND), P(1540, 1.85, 975, view='left', keys=((0, dict(expr='happy')),), **CLI3)],
                               screen=[TAG('Y LA IDEA', 'FUNCIONÓ')], name='funciono')),
    (42.1, lambda a, b: inserto(a, b, mexico_light('PRIMER UNICORNIO · 2020'), screen=[TAG('MÉXICO', '2020')], cam=(1.0, 1.12, (.5, .5), (.47, .5)), name='mapa_mx')),
    (46.0, lambda a, b: (lambda sh: (sh.layers.append(roll(960, 600, '$8,700', .3)), sh)[1])(
        inserto(a, b, [('<text x="960" y="270" text-anchor="middle" font-family="SLB UI" font-size="40" letter-spacing="6" fill="#6b6680">LLEGÓ A VALER MÁS DE</text>', .05, 'fade'),
                       ('<text x="960" y="720" text-anchor="middle" font-family="SLB Display" font-size="86" fill="#1e1a2e">MILLONES DE DÓLARES</text>', 1.1, 'up'),
                       (source_line('FUENTE: BLOOMBERG LÍNEA, 2022'), 1.4, 'up')], name='valor'))),
    (50.0, lambda a, b: lines_light(a, b, 'LA EMPRESA CRECÍA…', '#2ce5c3', [.05, .2, .35, .62, .92])),
    (52.7, lambda a, b: lines_light(a, b, '…Y LAS QUEJAS TAMBIÉN', '#d61f7f', [.05, .15, .42, .72, .98])),
    (55.1, lambda a, b: (lambda sh: (sh.layers.append(roll(960, 640, '+65 %', .4, '#d61f7f')), sh)[1])(
        inserto(a, b, [('<g><rect x="460" y="170" width="1000" height="760" rx="20" fill="#ffffff"/><rect x="460" y="170" width="1000" height="90" rx="20" fill="#1e1238"/><rect x="460" y="230" width="1000" height="30" fill="#1e1238"/></g>', 0, 'fade'),
                       ('<text x="960" y="232" text-anchor="middle" font-family="SLB UI" font-size="36" letter-spacing="5" fill="#ffffff">QUEJAS ANTE PROFECO · 2022</text>', .1, 'fade'),
                       ('<text x="960" y="760" text-anchor="middle" font-family="SLB UI" font-size="38" letter-spacing="4" fill="#6b6680">CONTRA EL AÑO ANTERIOR</text>', .9, 'up'),
                       (source_line('FUENTE: EXPANSIÓN / EL CEO, 2022', 880), 1.2, 'up')], name='profeco'))),
    (58.5, lambda a, b: escena(a, b, 'ventanilla', [P(620, 1.95, 975, keys=((0, dict(expr='angry', arm_l='hips', arm_r='hips')),), **CLI2),
                                                    P(1000, 1.95, 975, keys=((0, dict(expr='worried', arm_l='front', arm_r='front')),), **CLI1),
                                                    P(1380, 1.95, 975, view='left', keys=((0, dict(expr='angry', arm_r='point')),), **CLI3)],
                               screen=[SAY('¡Mi auto llegó con fallas!', 620, .3), SAY('¿Y mi factura?', 1380, 1.6)], name='quejas')),
    (62.6, lambda a, b: escena(a, b, 'oficina', [P(1300, 2.0, 975, keys=((0, dict(expr='smug', arm_l='hips', arm_r='hips')),), **VEND),
                                                 Actor(700, 975, 1.95, walk=(780, 160, .6, 3.2), keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),),
                                                       prop='<rect x="-40" y="-190" width="80" height="56" rx="6" fill="#c9a77a"/><rect x="-40" y="-190" width="80" height="12" fill="#a8875e"/>', view='left', **CLI2)],
                               screen=[TAG('LLEGARON LOS', 'DESPIDOS')], name='despidos')),
    (66.0, americas_light),
    (69.4, lambda a, b: inserto(a, b, [('<g><rect x="660" y="190" width="600" height="640" rx="24" fill="#ffffff"/><rect x="660" y="190" width="600" height="130" rx="24" fill="#d61f7f"/><rect x="660" y="290" width="600" height="30" fill="#d61f7f"/>'
                                         '<circle cx="770" cy="190" r="22" fill="#1e1a2e"/><circle cx="1150" cy="190" r="22" fill="#1e1a2e"/></g>', 0, 'up'),
                                        (big_number(960, 640, '2026', '#1e1a2e', 220), .3, 'stamp'), ('<text x="960" y="760" text-anchor="middle" font-family="SLB UI" font-size="40" letter-spacing="5" fill="#d61f7f">TODAVÍA PEOR</text>', .9, 'up')], name='2026')),
    (73.4, car_smoke),
    (75.4, lambda a, b: inserto(a, b, [(doc_card(610, 170, 700, 740, 'FINANCIAMIENTO', (('Plazo', '¿?'), ('Tasa', '¿?'), ('Pago mensual', '¿?'), ('Seguro', '¿?')), rot=2), 0, 'up'),
                                       (stamp3('PROBLEMAS', 960, 640, -10, size=90), .6, 'stamp')], name='financiamiento')),
    (77.3, lambda a, b: escena(a, b, 'sala', [P(900, 2.1, 975, keys=((0, dict(expr='worried', arm_r='ear')), (1.0, dict(expr='angry'))), **PROTA)],
                               screen=[SAY('¿Hola? ¿Hay alguien?', 900, .3), TAG('ATENCIÓN AL', 'CLIENTE')], name='llamada')),
    (79.3, ranking_light),
    (85.7, lambda a, b: lupe_inter(a, b, 'shock', 'Y AUN ASÍ…')),
    (88.5, lambda a, b: inserto(a, b, [('<g><rect x="700" y="230" width="520" height="560" rx="24" fill="#ffffff"/><rect x="700" y="230" width="520" height="120" rx="24" fill="#7b4dff"/><rect x="700" y="320" width="520" height="30" fill="#7b4dff"/></g>', 0, 'up'),
                                       ('<text x="960" y="315" text-anchor="middle" font-family="SLB UI" font-size="48" letter-spacing="6" fill="#ffffff">FEBRERO</text>', .1, 'fade'), (big_number(960, 620, '2026', '#1e1a2e', 190), .3, 'stamp')], name='febrero')),
    (90.2, lambda a, b: (lambda sh: (sh.layers.append(roll(960, 600, '$300', .3, '#2ca58d')), sh)[1])(
        inserto(a, b, [('<text x="960" y="270" text-anchor="middle" font-family="SLB UI" font-size="40" letter-spacing="6" fill="#6b6680">NUEVA INVERSIÓN</text>', .05, 'fade'),
                       ('<text x="960" y="720" text-anchor="middle" font-family="SLB Display" font-size="86" fill="#1e1a2e">MILLONES DE DÓLARES MÁS</text>', 1.1, 'up'),
                       (source_line('FUENTE: EL CEO, 2026'), 1.4, 'up')], name='inversion'))),
    (94.3, lambda a, b: inserto(a, b, [('<text x="960" y="170" text-anchor="middle" font-family="SLB Display" font-size="96" fill="#1e1a2e">¿CÓMO PASÓ?</text>', .05, 'focus'),
                                       (scale_icon(960, 600, -12, 'CONFIANZA', 'QUEJAS', '#7b4dff'), .4, 'fade')], name='balanza')),
    (99.8, lambda a, b: sobre_hombro(a, b, 'agencia', P(1250, 2.1, 975, keys=((0, dict(expr='worried', arm_l='front', arm_r='front')),), **VEND), PROTA,
                                     screen=[TAG('¿SE LO', 'BUSCARON?')], name='hombro')),
    (102.7, endcard),
]
for i, (t, fn) in enumerate(S): pass

def build():
    shots = []
    for i, (t0, fn) in enumerate(S):
        t1 = S[i + 1][0] if i + 1 < len(S) else END
        sh = fn(round(t0, 3), round(t1, 3)); sh.name = sh.name or f'p{i:02d}'
        sh.layers = [L_ for L_ in sh.layers if not (isinstance(L_, Layer) and L_.tile is None)]
        shots.append(sh)
    # el estilo usa casi siempre corte seco; transición animada solo al cambiar de bloque
    TRS = {10.9: mg.tr_whip, 22.5: mg.tr_zoom, 42.1: mg.tr_whip, 55.1: mg.tr_zoom, 66.0: mg.tr_whip, 79.3: mg.tr_zoom, 94.3: mg.tr_whip, 102.7: mg.tr_zoom}
    for sh in shots:
        fn = TRS.get(round(sh.t0, 1))
        if fn:
            tr = Fn(lambda fr, lt, d, fn=fn: fn(fr, lt), world=False); tr.trans = fn.__name__; sh.screen.append(tr)
        if getattr(sh, 'kind', '') in ('inserto',) and sh.name in ('valor', 'inversion', 'profeco'):
            sh.layers.insert(0, mg.Rays(960, 520, t_in=.05, amt=.14, col=(255, 200, 225), r=1200))
    return shots

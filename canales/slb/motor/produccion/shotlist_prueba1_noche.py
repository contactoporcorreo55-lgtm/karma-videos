# Guion de planos — Se Lo Buscaron · PRUEBA DE FORMATO · Kavak (1:46). 100 % animación propia, cero material de terceros.
# Ficha de variación (prueba): apertura = escena 2D en plena acción · capítulos en carpeta manila · transiciones zoom/barrido/falla/humo/iris
from scenes import *
import mg

ICONS.update({
    'phone': '<rect x="90" y="30" width="110" height="220" rx="18"/><path d="M125 220 h40"/><path d="M110 70 h70 M110 100 h50"/>',
    'car': '<path d="M30 190 L50 120 Q60 100 90 100 H190 Q220 100 235 125 L255 190 Z"/><circle cx="85" cy="200" r="26"/><circle cx="205" cy="200" r="26"/>',
    'doc': '<path d="M70 30 H180 L220 70 V250 H70 Z"/><path d="M180 30 V70 H220"/><path d="M100 110 h90 M100 150 h90 M100 190 h60"/>',
    'cal': '<rect x="40" y="60" width="200" height="180" rx="16"/><path d="M40 110 H240 M90 40 V80 M190 40 V80"/><path d="M80 150 h30 M130 150 h30 M180 150 h30 M80 195 h30 M130 195 h30"/>',
    'bag': '<path d="M50 100 H230 L210 250 H70 Z"/><path d="M100 100 Q100 40 140 40 Q180 40 180 100"/>',
})

def CAPPED(x=900, face='smile', arm='down', s=1.6, y=900, flip=False, **k):
    """Protagonista: sudadera ultravioleta + gorra ámbar."""
    return Stander(x, y, s, VIOLETA, face=face, arm=arm, extra=CAP, flip=flip, **k)
def EXE(x, face='sly', flip=False, s=1.45, y=900, **k):
    return Stander(x, y, s, EJEC, face=face, arm='down', extra=TIE, flip=flip, **k)
def GG(x, face='neutral', flip=False, s=1.3, y=900, col=None, **k):
    return Stander(x, y, s, col or GREYS[int(x) % 4], face=face, flip=flip, **k)

def stamp(txt, x, y, rot=-8, col='#ff2d95', size=96, w=None):
    w = w or int(len(txt) * size * .48 + 80)
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-w/2}" y="{y-size*.72}" width="{w}" height="{size*1.3}" rx="14" fill="none" stroke="{col}" stroke-width="10"/>'
            f'<text x="{x}" y="{y+size*.34}" text-anchor="middle" font-family="SLB Display" font-size="{size}" fill="{col}" letter-spacing="3">{txt}</text></g>')

def coins(x, y, n=6):
    return ''.join(f'<g><ellipse cx="{x}" cy="{y-i*16}" rx="46" ry="14" fill="#c98710"/><ellipse cx="{x}" cy="{y-i*16-5}" rx="46" ry="14" fill="#ffb830"/></g>' for i in range(n))

def car_svg(x, y, s=1.0, col='#5b2bb5', flip=False):
    return car(x, y, s, col, lights=True, flip=flip)

def invoice(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s}) rotate(-3)"><rect x="12" y="16" width="560" height="700" rx="10" fill="#000" opacity=".25"/>'
    o += '<rect x="0" y="0" width="560" height="700" rx="10" fill="#fbf7ff"/><rect x="0" y="0" width="560" height="110" rx="10" fill="#1e1238"/>'
    o += '<text x="40" y="74" font-family="SLB Display" font-size="64" fill="#f5eeff" letter-spacing="4">FACTURA</text>'
    for i in range(7):
        o += f'<rect x="40" y="{160+i*58}" width="{300 - (i*37) % 120}" height="18" rx="4" fill="#cbb8ec"/><rect x="420" y="{160+i*58}" width="100" height="18" rx="4" fill="#d7b6ff"/>'
    o += '<path d="M40 590 H520" stroke="#1e1238" stroke-width="4"/><text x="40" y="650" font-family="SLB Mono" font-size="34" fill="#1e1238">TOTAL</text><rect x="360" y="618" width="160" height="40" rx="6" fill="#1e1238"/>'
    return o + '</g>'

def pills_no(items):
    """Tarjetas 'NADA DE …' con tache, cada una entra en su palabra."""
    out = []
    for i, (txt, ti) in enumerate(items):
        y = 300 + i * 170
        out.append((f'<g><rect x="560" y="{y}" width="800" height="130" rx="65" fill="#120b24" stroke="#a646ff" stroke-width="4" filter="url(#glow2)"/>'
                    f'<text x="1010" y="{y+88}" text-anchor="middle" font-family="SLB Display" font-size="80" fill="#f5eeff" letter-spacing="3">{txt}</text>'
                    f'<circle cx="640" cy="{y+65}" r="44" fill="#ff2d95"/><path d="M618 {y+43} L662 {y+87} M662 {y+43} L618 {y+87}" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>', ti, 'pop'))
    return out

def closeup_cap(t0, t1, expr='focus', neural=False, svg=(), hud=None, look=0.0, bg='street_plain', name='', fly=None, fly_side='left'):
    """Primer plano del protagonista con su gorra ámbar."""
    plate = bgplate(bg, blur=24)
    neu = make_neural(14, 960, 560, 300, 180, 520) if neural else None
    cache = {}; cx, cy, r = 960, 600, 290
    cap = (f'<path d="M{cx-.92*r},{cy-.46*r} Q{cx-.88*r},{cy-1.17*r} {cx},{cy-1.17*r} Q{cx+.88*r},{cy-1.17*r} {cx+.92*r},{cy-.46*r} Z" fill="#ffb830"/>'
           f'<path d="M{cx+.70*r},{cy-.52*r} Q{cx+1.25*r},{cy-.62*r} {cx+1.55*r},{cy-.40*r} Q{cx+1.2*r},{cy-.33*r} {cx+.70*r},{cy-.40*r} Z" fill="#e09a18"/>'
           f'<path d="M{cx-.92*r},{cy-.46*r} Q{cx},{cy-.62*r} {cx+.92*r},{cy-.46*r}" stroke="#b5760c" stroke-width="7" fill="none"/><circle cx="{cx}" cy="{cy-1.17*r}" r="12" fill="#e09a18"/>')
    def f(img, lt, dur):
        bl = (lt % 2.7) < 0.12
        g = min(1.0, max(0, (lt - 0.2) / 1.4)) if neural else 0
        gi = int(g * 36)
        key = (bl, gi, round(look * ease(min(1, lt / 1.0)) * 40) / 40)
        if key not in cache:
            body = bust(cx, cy, r, VIOLETA, expr, blink=bl, look=key[2]) + cap + (neural_svg(neu, gi / 36, 3.2, 6) if neural and gi else '')
            cache[key] = svg_layer(body)
        t = cache[key]; bob = 4 * math.sin(lt * 2)
        blend(img, t['img'], t['x'], t['y'] + bob)
    lays = [mg.Rays(960, 560, t_in=.05, amt=.22, r=1000), Fn(f)]
    for item in svg:
        s, ti, an = (item + (0, 'pop'))[:3] if isinstance(item, tuple) else (item, 0, 'pop')
        lays.append(L(s, ti, an))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.07, (.5, .5), (.5, .47)), hud=hud, name=name)
    if fly: sh.screen.append(mg.FlyWord(fly, t_in=.3, y=96, side=fly_side, size=120))
    sh.kind = 'closeup'
    return sh

def ranking(t0, t1):
    plate = plate_tex('mapa')
    lays = [L('<rect x="430" y="150" width="1060" height="780" rx="26" fill="#120b24" fill-opacity=".9" stroke="#a646ff" stroke-width="3" filter="url(#glow)"/>', 0, 'fade'),
            L('<text x="960" y="250" text-anchor="middle" font-family="SLB UI" font-size="40" letter-spacing="8" fill="#d7b6ff">LISTA DE INCONFORMIDADES</text>', .1, 'up'),
            L('<text x="960" y="300" text-anchor="middle" font-family="SLB Mono" font-size="24" letter-spacing="3" fill="#cbb8ec">SU SECTOR · 2026</text>', .3, 'fade')]
    rows = [('1', 'KAVAK', '#ff2d95'), ('2', '', '#3a2a60'), ('3', '', '#3a2a60'), ('4', '', '#3a2a60')]
    for i, (n, txt, c) in enumerate(rows):
        y = 360 + i * 120
        body = (f'<g><rect x="520" y="{y}" width="880" height="96" rx="16" fill="{"#2a1050" if txt else "#160e2c"}" stroke="{c}" stroke-width="{4 if txt else 2}"/>'
                f'<text x="580" y="{y+68}" font-family="SLB Display" font-size="64" fill="{"#ffb830" if txt else "#4a3a70"}">{n}</text>')
        body += (f'<text x="680" y="{y+70}" font-family="SLB Display" font-size="70" fill="#f5eeff" letter-spacing="4">{txt}</text>' if txt
                 else f'<rect x="680" y="{y+36}" width="{420 - i*60}" height="24" rx="8" fill="#2a1a48"/>')
        lays.append(L(body + '</g>', .5 + (3 - i) * .25 if i else 1.5, 'left' if i else 'stamp'))
    lays += [mg.HandCircle(860, 408, 380, 70, t_in=2.1, seed=7),
             L('<text x="960" y="895" text-anchor="middle" font-family="SLB Mono" font-size="24" fill="#c79bff">FUENTE: AMÉRICA RETAIL, 2026</text>', 1.0, 'up')]
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .48)), name='ranking'); sh.kind = 'datacard'
    return sh

class MiniPulse(mg.PinPulse):
    """Pulso de pin para mapas con mucho acercamiento."""
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        for k in range(2):
            ph = ((lt - self.t_in) * .9 + k / 2) % 1
            r = 10 + 26 * ph
            ov = img.copy(); cv2.circle(ov, (int(self.x * 16), int(self.y * 16)), int(r * 16), self.col, 2, cv2.LINE_AA, shift=4)
            cv2.addWeighted(ov, (1 - ph) * .8, img, 1 - (1 - ph) * .8, 0, dst=img)

def americas(t0, t1, pins):
    plate = plate_tex('mapa', dark=.5)
    body = ''.join(f'<path d="{c["d"]}" fill="{"#3e1c84" if c["n"] in ("Mexico", "Brazil", "Chile") else "#1a1230"}" stroke="#3a2a60" stroke-width=".8"/>' for c in MAPS['world'] if c['d'])
    lays = [L(body, 0, 'fade', .4)]
    pts = []
    for i, (x, y, lab, ti, side) in enumerate(pins):
        pts.append((x, y))
        tx, anc = (x + 14, 'start') if side > 0 else (x - 14, 'end')
        lays.append(L(f'<g><circle cx="{x}" cy="{y}" r="6" fill="#ffb830" filter="url(#glow)"/>'
                      f'<text x="{tx}" y="{y+24}" text-anchor="{anc}" font-family="SLB Display" font-size="24" fill="#f5eeff" letter-spacing="1">{lab}</text></g>', ti, 'pop'))
        lays.append(MiniPulse(x, y, ti, col=(48, 184, 255)))
    lays.append(mg.Route(pts, t_in=pins[1][3] - .3, dur=pins[-1][3] - pins[1][3] + .6, col=(149, 45, 255)))
    cx, cy = 618 / 1920, 600 / 1080
    sh = Shot(t0, t1, plate, lays, cam=(2.15, 2.3, (cx, cy), (cx + .01, cy + .02)), name='mapa_america'); sh.kind = 'worldmap'
    return sh

def endcard(t0, t1):
    sh = Shot(t0, t1, bgplate('stage'), [], cam=(1.0, 1.04, (.5, .5), (.5, .5)), name='cierre')
    sh.layers += [mg.Rays(960, 600, t_in=.05, amt=.34),
                  L('<text x="960" y="230" text-anchor="middle" font-family="SLB Display" font-size="150" fill="#f5eeff" letter-spacing="4" filter="url(#glow2)">SE LO BUSCARON</text>', .1, 'focus', .6),
                  Layer(svg_layer(lupe(960, 560, .95, 'wink', ang=-12)), .3, 'popbob', .45)]
    sh.screen.append(btn_layer('sub', 1.2))
    sh.kind = 'mascot'
    return sh

def home_open(t0, t1):
    """Apertura en plena acción: el protagonista ahorra para su primer auto."""
    acts = [CAPPED(760, face='smile', arm='hold', s=1.75)]
    svg = [(coins(1080, 880, 3), .1, 'pop'), (coins(1180, 880, 5), .5, 'pop'), (coins(1280, 880, 7), .9, 'pop'),
           (thought(940, 250, 'MI PRIMER AUTO', 52), 2.2, 'pop'), (car_svg(1700, 330, .75, '#a646ff'), 2.6, 'pop')]
    return scene(t0, t1, 'home', acts, svg, camv=(1.0, 1.1, (.5, .55), (.53, .5)), name='ahorro')

def street_car(t0, t1):
    acts = [CAPPED(520, face='smile', s=1.7, flip=False)]
    sh = scene(t0, t1, 'street_plain', acts, [], camv=(1.06, 1.0, (.52, .52), (.5, .5)), name='entrega')
    car_l = svg_layer(car_svg(1250, 900, 1.6, '#a646ff', flip=True))
    sh.layers.append(Layer(car_l, 0, 'fade', .01, drift=(0, 0)))
    def slide(img, lt, d, base=car_l):
        pass
    # el auto llega frenando desde la derecha
    class Arrive:
        world = True
        def draw(self, img, lt, d):
            p = ease(min(1, lt / .8)); x = car_l['x'] + (1 - p) * 900
            blend(img, car_l['img'], x, car_l['y'])
    sh.layers[-1] = Arrive()
    return sh

def office_fire(t0, t1):
    acts = [EXE(560, face='sly'), GG(1000, 'neutral', flip=True, extra=f'<g transform="translate(22,-190) scale(.42)"><rect width="120" height="70" rx="6" fill="#6a4a2e"/><rect width="120" height="12" fill="#8a6a44"/></g>'),
            GG(1250, 'neutral', flip=True), GG(1480, 'neutral', flip=True)]
    sh = scene(t0, t1, 'office_plain', acts, [(stamp('DESPIDOS', 960, 370, -6, '#ff2d95', 130), 1.2, 'stamp')], camv=(1.0, 1.08, (.5, .5), (.55, .5)), name='despidos')
    return sh

def phone_call(t0, t1):
    acts = [CAPPED(820, face='angry', arm='ear', armt=1.0, s=1.75)]
    svg = [(bubble(1000, 330, '¿HOLA?', size=60), .3, 'pop'), (bubble(1060, 520, '¿HAY ALGUIEN?', size=50), 1.1, 'pop')]
    return scene(t0, t1, 'home', acts, svg, hud=dict(corner=('ATENCIÓN AL CLIENTE', .2)), camv=(1.08, 1.14, (.45, .5), (.47, .48)), name='llamada')

def complaints(t0, t1):
    acts = [GG(420, 'angry'), CAPPED(700, face='angry', s=1.6), GG(980, 'angry', flip=True), GG(1260, 'angry'), GG(1540, 'angry', flip=True)]
    svg = [(qmark(560, 420, .9, '#ff2d95'), .2, 'pop'), (qmark(1120, 400, 1.1, '#ffb830'), .5, 'pop'), (qmark(1400, 440, .8, '#ff2d95'), .8, 'pop'),
           (bubble(760, 260, 'QUEJA', size=56), 1.0, 'pop')]
    return scene(t0, t1, 'counter', acts, svg, camv=(1.1, 1.0, (.5, .5), (.5, .52)), name='quejas_gente')

def invoice_shot(t0, t1):
    sh = board(t0, t1, bg='papel', texts=[(invoice(680, 200, 1.0), .05, 'up'), (stamp('NO CUADRA', 960, 600, -12, '#ff2d95', 120), .75, 'stamp')], flash=False, name='factura')
    return sh

def irregular(t0, t1):
    texts = [(invoice(160, 230, .85), .0, 'up'),
             (stamp('IRREGULARES', 1290, 330, -6, '#ff2d95', 92), 1.5, 'stamp'),
             (stamp('ALTERADAS', 1290, 560, 4, '#ff2d95', 92), 2.7, 'stamp'),
             (stamp('INVÁLIDAS', 1290, 790, -4, '#ff2d95', 92), 3.6, 'stamp')]
    sh = board(t0, t1, bg='papel', title='', texts=texts, name='facturas')
    sh.layers.insert(0, L('<text x="1290" y="190" text-anchor="middle" font-family="SLB Mono" font-size="34" letter-spacing="4" fill="#1a1424">AUTOS SEMINUEVOS CON FACTURAS…</text>', .1, 'fade'))
    sh.nosplit = True; sh.cam = (1.0, 1.09, (.5, .5), (.55, .5))
    return sh

def paper_chap(t0, t1, kicker, title, items=()):
    sh = paper(t0, t1, kicker, title, items, flash=False)
    return sh

E = END = 106.4
S = [
    (0.0,   home_open),
    (4.4,   lambda a, b: neon(a, b, 'phone', 'LO ELIGES', 'EN UNA APP')),
    (6.3,   lambda a, b: mascot_scene(a, b, title='LO PAGAS…', kicker='', expr='smug')),
    (7.9,   street_car),
    (9.0,   invoice_shot),
    (10.9,  lambda a, b: neon(a, b, 'doc', 'INVESTIGACIÓN', 'PERIODÍSTICA', col2='#ffb830')),
    (14.9,  lambda a, b: mascot_scene(a, b, title='KAVAK', kicker='COMPRAVENTA DE AUTOS SEMINUEVOS', expr='shock')),
    (17.5,  irregular),
    (22.5,  lambda a, b: closeup_cap(a, b, 'smug', fly='IRÓNICO', fly_side='right')),
    (26.6,  lambda a, b: title_card(a, b, 'LA PROMESA', bg='street_plain')),
    (29.3,  lambda a, b: scene(a, b, 'street', [CAPPED(700, face='smile', s=1.6), GG(1250, 'smile', flip=True)],
                               [(car_svg(1000, 905, 1.3, '#a646ff'), .2, 'pop')], hud=dict(lower=('CIUDAD DE MÉXICO', 'COMPRAR UN AUTO USADO', .3)), name='promesa')),
    (33.8,  lambda a, b: neon(a, b, 'bag', 'TAN FÁCIL COMO', 'PEDIR COMIDA', col2='#2ce5c3')),
    (36.7,  lambda a, b: Shot(a, b, bgplate('stage'), [mg.Rays(960, 640, t_in=.05, amt=.25)] + [L(s, t, an) for s, t, an in pills_no([('NADA DE COYOTES', .05), ('NADA DE REGATEOS', 1.1), ('NADA DE SORPRESAS', 2.1)])],
                              cam=(1.0, 1.05, (.5, .5), (.5, .5)), name='nada_de')),
    (40.3,  lambda a, b: closeup_cap(a, b, 'smug', fly='¡FUNCIONÓ!', fly_side='left')),
    (42.1,  lambda a, b: mexmap(a, b, pins=(('cdmx', 'KAVAK · 2020', '#ffb830'),), hud=dict(lower=('PRIMER UNICORNIO', 'DE MÉXICO · 2020', .6)))),
    (46.0,  lambda a, b: datacard(a, b, 'SU VALOR MÁS ALTO', '$8,700', 'MILLONES DE DÓLARES', 'FUENTE: BLOOMBERG LÍNEA, 2022')),
    (50.0,  lambda a, b: linechart(a, b, 'LA EMPRESA CRECÍA…', [.05, .2, .35, .62, .9], ['', '', '', '', ''], col='#2ce5c3')),
    (52.7,  lambda a, b: linechart(a, b, '…Y LAS QUEJAS TAMBIÉN', [.05, .15, .4, .7, .98], ['', '', '', '', ''], col='#ff2d95')),
    (55.1,  lambda a, b: datacard(a, b, 'QUEJAS ANTE PROFECO · 2022', '+65 %', 'CONTRA EL AÑO ANTERIOR', 'FUENTE: EXPANSIÓN / EL CEO, 2022')),
    (58.5,  complaints),
    (62.6,  office_fire),
    (66.0,  lambda a, b: americas(a, b, [(502, 454, 'MÉXICO', .1, -1), (735, 662, 'BRASIL', 1.8, 1), (652, 738, 'CHILE', 2.4, -1)])),
    (69.4,  lambda a, b: film(a, b, '2026', 'TODAVÍA PEOR', tl='REC', tr='SE LO BUSCARON', flash=False)),
    (73.4,  lambda a, b: neon(a, b, 'car', 'FALLAS EN LA', 'ENTREGA DE AUTOS')),
    (75.4,  lambda a, b: paper_chap(a, b, 'PROBLEMAS CON LOS', 'FINANCIAMIENTOS', items=((stamp('¿?', 960, 640, 8, '#5b2bb5', 150, 260), .8),))),
    (77.3,  phone_call),
    (79.3,  ranking),
    (85.7,  lambda a, b: mascot_scene(a, b, title='Y AUN ASÍ…', kicker='LO MÁS CURIOSO', expr='shock')),
    (88.5,  lambda a, b: neon(a, b, 'cal', 'FEBRERO', 'DE 2026', col2='#ffb830')),
    (90.2,  lambda a, b: datacard(a, b, 'NUEVA INVERSIÓN · 2026', '$300', 'MILLONES DE DÓLARES MÁS', 'FUENTE: EL CEO, 2026')),
    (94.3,  lambda a, b: stage_cards(a, b, ('LA PROMESA', 'CONFIANZA', 'PRIMER UNICORNIO · 2020', 'g'), ('LA REALIDAD', 'QUEJAS', 'INCONFORMIDADES · 2026', 'r'),
                                     title='¿CÓMO PASÓ?', kicker='DE PROMETER CONFIANZA A PERDERLA', mascot=False)),
    (99.8,  lambda a, b: title_card(a, b, '¿SE LO BUSCARON?', bg='street_plain')),
    (102.7, endcard),
]

TR = [mg.tr_zoom, mg.tr_whip, mg.tr_glitch, mg.tr_fog, mg.tr_iris, mg.tr_zoom, mg.tr_fog, mg.tr_whip, mg.tr_glitch, mg.tr_iris]
def build():
    shots = []
    for i, (t0, fn) in enumerate(S):
        t1 = S[i + 1][0] if i + 1 < len(S) else END
        sh = fn(round(t0, 3), round(t1, 3)); sh.name = sh.name or f'p{i:02d}'
        shots.append(sh)
    for sh in shots:
        if getattr(sh, 'kind', '') in ('stage_cards', 'mascot', 'title_card'): sh.nosplit = True   # títulos arriba: sin acercamiento que los corte
    for k, sh in enumerate(shots[1:], 1):
        if k % 5 == 3: continue          # algunos cortes secos para que el patrón respire
        fn = TR[k % len(TR)]
        tr = Fn(lambda fr, lt, d, fn=fn: fn(fr, lt), world=False); tr.trans = fn.__name__; sh.screen.append(tr)
    for sh in shots:
        h = sh.hud or {}
        for key in ('counter', 'counter2'):
            if key in h and isinstance(h[key][0], str) and mg.NUM_RE.match(h[key][0]):
                big, cap, t_, *rest = h[key]
                h[key] = (lambda lt, big=big, t_=t_: mg.roll_text(big, min(1, max(0, (lt - t_) / .9))), cap, t_, *rest)
        if getattr(sh, 'kind', '') == 'datacard' and sh.name != 'ranking':
            sh.screen.insert(0, mg.Pulse(960, 470, r0=230, t_in=.4))
    return shots

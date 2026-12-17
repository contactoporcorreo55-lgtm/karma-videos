# Guion de planos — Se Lo Buscaron · "Crumbl se lo buscó (y ahora lo está pagando)" · narración oficial (ElevenLabs).
# Cada plano se ancla a una frase del guion. Escenas de día + paneles oscuros + cuadrícula + expediente. 100 % animación propia.
from piezas_crumbl import *
from tiempos_crumbl import T, END
import mg
import dinamica as DN

# ------------------------------------------------------------------ dinamismo adaptado a este video
DN.S['galleta'] = f'<g {DN.OUT}>' + cookie(0, 0, .8) + '</g>'
DN.S['caja'] = f'<g {DN.OUT}>' + box_closed(0, 0, .5) + '</g>'
DN.S['soda'] = soda_cup(0, 60, .45)
DN.S['play'] = phone(0, 0, .32, '<rect x="-136" y="-282" width="272" height="564" rx="30" fill="#ff9cc2"/><path d="M-50,-80 L80,0 L-50,80Z" fill="#ffffff"/>')
DN.S['tienda'] = store(0, 70, .3)
DN.KEYS = [
 (r'karma', 'karma'), (r'galleta|galletas', 'galleta'), (r'caja|cajas', 'caja'), (r'soda|sodas|refresco', 'soda'),
 (r'demanda|demando|demandada|juez|leyes|ilegal|infantil', 'sirena'), (r'multa|multas|cobra|cobrar|comision|regalias', 'dinero'),
 (r'dolar|pesos|dinero|inversion|ahorros|prestamo|credito|reparti|ganancia|bolsillo|patrimonio', 'dinero'),
 (r'cerro|cerrado|cierra|cerrar|cierres|apag|letrero', 'x'), (r'quiebra|desplom|cayeron|caer|cayo|baja|menos|peor', 'baja'),
 (r'crec|subio|subir|subieron|recuper|acelera|superaron', 'sube'), (r'contrato|documento|firm|carta', 'doc'),
 (r'tienda|tiendas|local|franquicia|franquicias', 'tienda'), (r'semana|domingo|lunes|dias|ano|mes|reloj|horas', 'reloj'),
 (r'fila|gente|personas|clientes|duenos|franquiciados|empleados', 'gente'), (r'video|videos|tiktok|redes|instagram|seguidores|publicaciones|creadores', 'play'),
 (r'culpa|disculpa|fracaso|problema|ironia|raro', 'alerta'), (r'fenomeno|famosas|genialidad|maestra|perfecta', 'feliz'),
 (r'mexico|monterrey|texas|alabama|yuta|kentaqui|ohio', 'mundo'), (r'nunca|ninguno|nada|cero|sin', 'x'), (r'rapido|dia', 'rayo'),
]
DN.KINETIC = {'karma': 'KARMA', 'igual': 'COBRA IGUAL', 'culpa': 'SU CULPA', 'fila': 'LA FILA', 'quiebra': 'QUIEBRA', 'protegido': 'PROTEGIDO',
              'genialidad': '¡GENIAL!', 'desaparecio': 'DESAPARECIÓ', 'demoler': 'A DEMOLER', 'tiktok': 'TIKTOK', 'foto': '¡FOTO!', 'sacudida': 'SACUDIDA'}
DN.ONCE = {'fila', 'semana', 'cobra', 'gratis', 'leccion'}

# ------------------------------------------------------------------ fábricas cortas
def E(bg, actors=(), props=(), screen=(), cam=None, name='', over=()):
    return lambda a, b: escena(a, b, bg, actors, over=over, screen=screen, cam=cam, name=name, props=props)

def I(items=(), extra=(), screen=(), cam=None, name='', rays=True, head=''):
    def f(a, b):
        it = list(items)
        if head: it.insert(0, (head_txt(head), .05, 'focus'))
        sh = inserto(a, b, it, screen=screen, name=name, **({'cam': cam} if cam else {}))
        sh.layers += list(extra)
        if rays: sh.layers.insert(0, mg.Rays(960, 560, t_in=.05, amt=.16, col=(255, 200, 225), r=1200))
        return sh
    return f

def G(items=(), extra=(), name='cuadricula', head=''):
    def f(a, b):
        it = list(items)
        if head: it.insert(0, (marker(head, 960, 140, 84), .05, 'wipe'))
        return grid_shot(a, b, it, extra, name=name)
    return f

def PP(bg, keys=(), screen=(), name='', **kw):
    kw = {k: v for k, v in kw.items() if k in ('top', 'style', 'hair', 'hair_col')}
    return lambda a, b: primer_plano(a, b, bg, keys=keys, screen=screen, name=name, **kw)

def PAPER(lines=(), items=(), pol=(), name='papel'):
    return lambda a, b: paper_shot(a, b, serif_lines=lines, items=items, polaroids=pol, name=name)

def PN(*a, **k): return lambda t0, t1: panel_number(t0, t1, *a, **k)
def PI(*a, **k): return lambda t0, t1: panel_icon(t0, t1, *a, **k)
def PB(*a, **k): return lambda t0, t1: panel_bars(t0, t1, *a, **k)
def PQ(*a, **k): return lambda t0, t1: panel_quote(t0, t1, *a, **k)
def PC(*a, **k): return lambda t0, t1: panel_compare(t0, t1, *a, **k)
def PF(*a, **k): return lambda t0, t1: panel_fall(t0, t1, *a, **k)
def US(*a, **k): return lambda t0, t1: panel_us(t0, t1, *a, **k)
def MX(*a, **k): return lambda t0, t1: panel_mx(t0, t1, *a, **k)
def LD(*a, **k): return lambda t0, t1: lupe_dark(t0, t1, *a, **k)
def LY(*a, **k): return lambda t0, t1: lupe_day(t0, t1, *a, **k)

def bigcheck(x, y, r=110): return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#2ca58d"/><path d="M{x-r*.45},{y} L{x-r*.1},{y+r*.36} L{x+r*.5},{y-r*.36}" stroke="#fff" stroke-width="{r*.24}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def xmark(x, y, r=60): return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#d61f7f"/><path d="M{x-r*.42},{y-r*.42} L{x+r*.42},{y+r*.42} M{x+r*.42},{y-r*.42} L{x-r*.42},{y+r*.42}" stroke="#fff" stroke-width="{r*.22}" stroke-linecap="round"/></g>'
def qmark_big(x, y, s=1, col='#a646ff'): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="SLB Display" font-size="{int(260*s)}" fill="{col}">?</text>'
def sale_sign(x, y, txt='SE VENDE'): return f'<g transform="rotate(-6 {x} {y})"><rect x="{x-100}" y="{y-36}" width="200" height="72" rx="6" fill="#ffffff" stroke="#d61f7f" stroke-width="5"/><text x="{x}" y="{y+16}" text-anchor="middle" font-family="SLB Display" font-size="42" fill="#d61f7f">{txt}</text></g>'
def tag_price(x, y, txt, rot=-8, col='#ff2d95'):
    w = len(txt) * 44 + 80
    return f'<g transform="rotate({rot} {x} {y})"><path d="M{x-w/2},{y-60} H{x+w/2} V{y+60} H{x-w/2} L{x-w/2-50},{y}Z" fill="{col}"/><circle cx="{x-w/2-14}" cy="{y}" r="12" fill="#fff"/><text x="{x+10}" y="{y+28}" text-anchor="middle" font-family="SLB Display" font-size="84" fill="#fff">{txt}</text></g>'
def gear(x, y, r=120, col='#7b4dff'):
    teeth = ''.join(f'<rect x="{-22}" y="{-r-30}" width="44" height="50" rx="8" fill="{col}" transform="rotate({k*30})"/>' for k in range(12))
    return f'<g transform="translate({x},{y})">{teeth}<circle r="{r}" fill="{col}"/><circle r="{r*.4}" fill="#f5eeff"/></g>'
def thermo(x, y, s=1, lvl=.2):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-320" width="80" height="360" rx="40" fill="#ffffff" stroke="#1e1a2e" stroke-width="8"/>'
            f'<circle cy="60" r="70" fill="#5aa9e6" stroke="#1e1a2e" stroke-width="8"/><rect x="-20" y="{40-300*lvl}" width="40" height="{300*lvl+20}" fill="#5aa9e6"/>'
            + ''.join(f'<path d="M40,{-260+i*60} h30" stroke="#1e1a2e" stroke-width="6"/>' for i in range(5)) + '</g>')
def dice(x, y, s=1, rot=0):
    pips = ((-40, -40), (40, 40), (0, 0), (40, -40), (-40, 40))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-90" y="-90" width="180" height="180" rx="30" fill="#ffffff" stroke="#1e1a2e" stroke-width="8"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="16" fill="#d61f7f"/>' for a, b in pips) + '</g>'
def chair(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-380" width="220" height="230" rx="40" fill="#1e1a2e"/><rect x="-130" y="-160" width="260" height="60" rx="20" fill="#2a2440"/>'
            '<path d="M0,-100 V-20 M-90,10 L0,-20 L90,10" stroke="#5b5f6e" stroke-width="14" fill="none"/><circle cx="-90" cy="20" r="14" fill="#5b5f6e"/><circle cx="90" cy="20" r="14" fill="#5b5f6e"/></g>')
def soda_machine(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-460" width="400" height="460" rx="24" fill="#e9ecf2" stroke="#9aa1ad" stroke-width="8"/>'
            f'<rect x="-170" y="-430" width="340" height="120" rx="12" fill="{ROSA}"/><text x="0" y="-352" text-anchor="middle" font-family="SLB Display" font-size="48" fill="#fff">SODAS</text>'
            + ''.join(f'<rect x="{-150+i*80}" y="-290" width="50" height="90" rx="10" fill="{c}"/><path d="M{-125+i*80},-200 V-160" stroke="#5b5f6e" stroke-width="10"/>' for i, c in enumerate(('#7a3b2e', '#ff7a3d', '#2ce5c3', '#7b4dff')))
            + '<rect x="-170" y="-120" width="340" height="80" rx="10" fill="#c9ced8"/></g>')
def flour(x, y, s=1, txt='INGREDIENTES'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-130,-200 Q-150,0 -120,120 H120 Q150,0 130,-200 Q0,-240 -130,-200Z" fill="#f2ead8" stroke="#c9b48a" stroke-width="7"/>'
            f'<rect x="-100" y="-60" width="200" height="90" rx="10" fill="{ROSA}"/><text x="0" y="0" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#fff">{txt}</text></g>')
def truck(x, y, s=1, label='PROVEEDORA'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-300" y="-260" width="420" height="230" rx="12" fill="#ffffff" stroke="#c9b8c0" stroke-width="6"/>'
            f'<text x="-90" y="-130" text-anchor="middle" font-family="SLB Display" font-size="52" fill="{ROSA_D}">{label}</text>'
            '<path d="M120,-200 H220 L290,-120 V-30 H120Z" fill="#7b4dff"/><rect x="150" y="-185" width="70" height="60" fill="#cfe8f6"/>'
            '<circle cx="-180" cy="-20" r="46" fill="#25222e"/><circle cx="-180" cy="-20" r="18" fill="#bdbac8"/><circle cx="200" cy="-20" r="46" fill="#25222e"/><circle cx="200" cy="-20" r="18" fill="#bdbac8"/></g>')
def bubble(x, y, txt, w=None, col='#ffffff', fg='#1e1a2e', size=40):
    w = w or len(txt) * size * .58 + 60
    return f'<g><rect x="{x-w/2}" y="{y-50}" width="{w}" height="100" rx="30" fill="{col}" stroke="#1e1a2e" stroke-width="5"/><path d="M{x-30},{y+48} L{x-50},{y+90} L{x+5},{y+48}" fill="{col}" stroke="#1e1a2e" stroke-width="5"/><text x="{x}" y="{y+14}" text-anchor="middle" font-family="SLB UI" font-size="{size}" fill="{fg}">{txt}</text></g>'
def post_card(x, y, txt1, txt2='', who='Usuario', w=640, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2+8}" y="-112" width="{w}" height="230" rx="20" fill="#000" opacity=".12"/><rect x="{-w/2}" y="-120" width="{w}" height="230" rx="20" fill="#ffffff"/>'
            f'<circle cx="{-w/2+60}" cy="-60" r="30" fill="#1e1a2e"/><text x="{-w/2+110}" y="-50" font-family="SLB UI" font-size="28" fill="#1e1a2e">{who}</text>'
            f'<text x="{-w/2+40}" y="20" font-family="SLB UI Semi" font-size="34" fill="#1e1a2e">{txt1}</text><text x="{-w/2+40}" y="70" font-family="SLB UI Semi" font-size="34" fill="#1e1a2e">{txt2}</text></g>')
def bank_app(amount='-$1,000', label='CARGO AUTOMÁTICO'):
    return (f'<rect x="-136" y="-282" width="272" height="70" fill="#1e1238"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff" letter-spacing="2">MI BANCO</text>'
            f'<text x="0" y="-120" text-anchor="middle" font-family="SLB UI Semi" font-size="22" fill="#6b6680">{label}</text>'
            f'<text x="0" y="-40" text-anchor="middle" font-family="SLB Display" font-size="68" fill="#d61f7f">{amount}</text>'
            + ''.join(f'<rect x="-110" y="{20+i*60}" width="220" height="44" rx="10" fill="#f1ecfb"/>' for i in range(3)))
def app_order():
    return ('<rect x="-136" y="-282" width="272" height="70" fill="#e8649c"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff" letter-spacing="2">TU PEDIDO</text>'
            + cookie(-60, -140, .32) + cookie(60, -140, .32, 'rosa') +
            '<text x="-116" y="-20" font-family="SLB UI Semi" font-size="22" fill="#1e1a2e">Galletas</text><text x="116" y="-20" text-anchor="end" font-family="SLB UI" font-size="22" fill="#1e1a2e">$ $ $</text>'
            '<rect x="-126" y="10" width="252" height="50" rx="8" fill="#ffe066"/><text x="-116" y="44" font-family="SLB UI Semi" font-size="21" fill="#1e1a2e">Cargo de servicio</text><text x="116" y="44" text-anchor="end" font-family="SLB UI" font-size="22" fill="#d61f7f">~3 %</text>'
            '<rect x="-116" y="170" width="232" height="56" rx="28" fill="#2ce5c3"/><text x="0" y="207" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#0b2a26">PAGAR</text>')
def posts_grid():
    o = ''
    for r in range(4):
        for c in range(5):
            x, y = 520 + c * 180, 300 + r * 170
            soda = (r, c) == (2, 3)
            o += f'<rect x="{x-80}" y="{y-75}" width="160" height="150" rx="12" fill="{"#ffe066" if soda else "#ffffff"}" stroke="#e2cfd8" stroke-width="4"/>'
            o += soda_cup(x, y + 40, .28) if soda else cookie(x, y, .45, ('choco', 'rosa', 'oscura', 'blanca')[(r + c) % 4])
    return o
def cake(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-180" width="400" height="180" rx="20" fill="{ROSA}"/><rect x="-170" y="-300" width="340" height="130" rx="20" fill="#ffd3e4"/>'
            '<path d="M-170,-250 Q-120,-210 -80,-250 Q-40,-210 0,-250 Q40,-210 80,-250 Q120,-210 170,-250" stroke="#ffffff" stroke-width="16" fill="none"/>'
            '<rect x="-8" y="-380" width="16" height="80" fill="#ffe066"/><path d="M0,-400 q14,-20 0,-40 q-14,20 0,40" fill="#ff7a3d"/><rect x="-240" y="-10" width="480" height="24" rx="10" fill="#e9ecf2"/></g>')
def line_ppl(x0, n, y=975, s=1.75, walk=False, t0=0.0):
    acts = []
    for i in range(n):
        kw = FAN[i % len(FAN)]
        if walk: acts.append(Actor(x0 + i * 190 + 700, y, s, walk=(x0 + i * 190 + 700, x0 + i * 190, t0 + i * .1, t0 + 1.6 + i * .1), keys=((0, dict(expr='happy', arm_r='hold' if i % 2 else 'down')),), view='left', **kw))
        else: acts.append(P(x0 + i * 190, s, y, view='left', keys=((0, dict(expr=('happy', 'neutral', 'happy', 'smug')[i % 4], arm_r=('hold', 'down', 'front', 'down')[i % 4])),), **kw))
    return acts

def endcard_dark(a, b):
    sh = panel_shot(a, b, [(f'<text x="960" y="250" text-anchor="middle" font-family="SLB Display" font-size="170" fill="#f5eeff" letter-spacing="4">SE LO BUSCARON</text>', .1, 'focus'),
                           (lupe(960, 600, .95, 'smug', ang=-12), .3, 'popbob')], name='cierre')
    sh.layers.insert(0, mg.Rays(960, 600, t_in=.05, amt=.3, r=1100)); sh.screen.append(btn_layer('sub', 1.0)); return sh

def bills(sh, n=8):
    sh.layers.insert(1, Falling(n, 140, 560, 1100, t_in=0, seed=3)); sh.layers.insert(1, Falling(n, 1360, 1780, 1100, t_in=0, seed=8)); return sh

def with_btn(fn, kind='sub', t=.5):
    def f(a, b):
        sh = fn(a, b); sh.screen.append(btn_layer(kind, t)); return sh
    return f

HQ_FLOW = [(420, 760), (700, 640), (1000, 560), (1330, 520)]
def money_flow(head='', n_st=3, label='LA CENTRAL'):
    items = [(store(300, 1000 - i * 0, .45), .05 + i * .15, 'pop') for i in range(0)]
    items = [(store(330, 560 + i * 250, .38, sign='TIENDA'), .05 + i * .15, 'pop') for i in range(n_st)]
    items += [(hq(1450, 960, .95, label), .3, 'up'), (arrow(620, 700, 1180, 620, '#1e1a2e', 10), .6, 'wipe')]
    return G(items, extra=[Flow([(600, 560 + i * 250 - 120) for i in range(n_st)][:1] + [(900, 640), (1250, 560)], n=7, period=2.0, t_in=.8)], head=head, name='flujo')

# ------------------------------------------------------------------ PLANOS (frase del guion -> plano)
B = []
def at(phrase, fn, dt=-.12):
    B.append((max(0.0, T(phrase) + dt) if B else 0.0, fn))

from tiempos_crumbl import TT as _TT
TIENDAS_DT = round(_TT('En dos mil veintiuno, más de trescientas veinte', 250) - _TT('En dos mil diecinueve, Crámbol tenía', 250), 2)
PAGO_DT = round(_TT('En dos mil veintitrés, veinticuatro millones', 480) - _TT('En dos mil veintidós, la empresa de franquicias', 480), 2)
# — GANCHO —
at('Imagina que juntas veinte millones', lambda a, b: bills(panel_icon(a, b, money_bag(960, 470, 1.8), 'IMAGINA', '$20,000,000', 'PESOS', numcol='#7ff0d8')))
at('Todos tus ahorros, más un préstamo', I([(money_bag(560, 600, 1.5), .05, 'popbob'), ('<text x="960" y="640" text-anchor="middle" font-family="SLB Display" font-size="200" fill="#1e1a2e">+</text>', .3, 'pop'),
                                          (building_torre(1360, 900, 1.1), .45, 'up'), (pill(1360, 210, 'PRÉSTAMO DEL BANCO', '#7b4dff', size=30), .6, 'pop'), (pill(560, 210, 'TUS AHORROS', '#2ca58d', size=30), .2, 'pop')], name='ahorros'))
at('Con eso abres una tienda', E('calle', [P(1300, 1.95, 975, keys=((0, dict(expr='happy', arm_l='up', arm_r='up')),), view='left', **DUENA)],
                                  props=((store(700, 850, 1.05), 0, 'fade'),), over=[Confetti(.15)], name='abre'))
at('de las galletas más famosas de Tiktok', I([(phone_vid(760, 560, 1.0, pink_box(0, -40, .2) + cookie(0, 140, .5, 'rosa')), .05, 'up'), (cookie(1350, 420, 1.0, 'choco'), .4, 'popbob'), (cookie(1520, 760, .8, 'rosa', 30), .7, 'popbob')],
                                              head='LAS MÁS FAMOSAS', name='famosas'))
at('Y unos años después', lambda a, b: (lambda sh: (sh.layers.append(Rise(f'<g transform="translate(700,850) scale(1.05)"><rect x="-250" y="-420" width="500" height="96" rx="48" fill="{ROSA}" stroke="{ROSA_D}" stroke-width="6"/><text x="0" y="-354" text-anchor="middle" font-family="SLB Display" font-size="62" letter-spacing="6" fill="#ffffff">GALLETAS</text></g>', .9, 2.6, -700)), sh)[1])(
    escena(a, b, 'calle', [P(1300, 1.95, 975, keys=((0, dict(expr='worried', look=(-.6, -.4))), (1.6, dict(expr='sad'))), view='left', **DUENA)], props=((store(700, 850, 1.05, sign_off=True), 0, 'fade'),), name='baja_letrero')))
at('Eso está pasando ahora mismo', LD('AHORA MISMO', 'shock', kicker='DICIEMBRE 2026'))
at('Esta semana, en Móngomeri', US((('Alabama', .1),), title='MONTGOMERY, ALABAMA', cam=(1.6, 1.75, (.62, .64), (.63, .66))))
at('cerró la última tienda de Crámbol', E('calle', [Actor(1150, 975, 1.9, walk=(1150, 1720, .4, 3.4), keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),), prop='<rect x="-40" y="-190" width="80" height="56" rx="6" fill="#ff9cc2"/>', view='right', **EMPL[0])],
                                          props=((store(700, 850, 1.05, closed=True, lit=False), 0, 'fade'),), name='ultima'))
at('La otra había cerrado en octubre', I([(store(560, 900, .85, closed=True, lit=False), .05, 'up'), (calendar(1360, 520, 'OCTUBRE', '2026', 1.1, '#d61f7f'), .4, 'popbob')], head='LA OTRA, EN OCTUBRE', name='otra'))
at('Y no fue la única', US(dots=160, title='NO FUE LA ÚNICA', dots_t=.1))
at('Según la revista Fórchun, Crámbol empezó', PN('ENERO 2026', '1,101', 'TIENDAS EN ESTADOS UNIDOS', '', 'FUENTE: FORTUNE, 2026', numcol='#ffd3e4'))
at('Hoy le quedan novecientas ochenta y cinco', PB('TIENDAS EN ESTADOS UNIDOS', [('ENERO 2026', 1.0, '1,101', '#a646ff', .1), ('HOY', .894, '985', '#ff2d95', .7)], 'FUENTE: FORTUNE, DICIEMBRE 2026'))
at('Ciento dieciséis letreros rosas menos', lambda a, b: (lambda sh: [sh.layers.append(Rise(store(260 + i * 470, 1000, .62), .3 + i * .25, 1.6 + i * .25, -900)) for i in range(4)] and sh or sh)(
    inserto(a, b, [(head_txt('-116 TIENDAS', 170, 130, '#d61f7f'), .05, 'focus'), (store_row(1000, 4, .62, closed=(0, 1, 2, 3)), 0, 'fade')], name='menos116')))
at('en todo dos mil veinticinco habían cerrado apenas nueve', PB('TIENDAS CERRADAS POR AÑO', [('2025', .078, '9', '#a646ff', .1), ('2026', 1.0, '116', '#ff2d95', .7)], 'FUENTE: FORTUNE'))
at('Pero aquí viene lo raro', LY('focus', title='LO RARO'))
at('la empresa que vende las franquicias le pagó', money_flow('LA EMPRESA PAGA A SU MATRIZ', 3, 'LA MATRIZ'))
at('sesenta millones de dólares por algo', PN('2025', '$60', 'MILLONES DE DÓLARES', '“SERVICIOS DE ADMINISTRACIÓN”', 'FUENTE: DOCUMENTO DE FRANQUICIA VÍA RESTAURANT BUSINESS'))
at('Más de mil millones de pesos', lambda a, b: bills(panel_icon(a, b, money_bag(800, 480, 1.3) + money_bag(1120, 500, 1.1), 'EN PESOS', '+$1,000 M', 'SOLO EN ESA COMISIÓN', numcol='#7ff0d8')))
at('Y a sus dueños les repartió', I([(hq(560, 980, .8, 'DUEÑOS'), .05, 'up'), (money_bag(1150, 640, 1.3), .4, 'popbob'), (money_bag(1450, 680, 1.1), .6, 'popbob'), (tag_price(1350, 330, '$41 M'), .9, 'stamp')], head='REPARTO A DUEÑOS', name='reparto'))
at('Las tiendas se apagan', I([(store_row(980, 4, .62, closed=(0, 2, 3)), .05, 'fade')], head='LAS TIENDAS SE APAGAN', name='apagan'))
at('La central cobra', lambda a, b: grid_shot(a, b, [(hq(1300, 960, 1.0), .05, 'up'), (marker('LA CENTRAL COBRA', 760, 200, 90, '#d61f7f'), .2, 'wipe'), (store(450, 960, .5, lit=False), .1, 'fade')],
                                             [Flow([(450, 700), (800, 600), (1150, 520)], n=6, period=1.6, t_in=.3)], name='cobra'))
at('Cómo es posible', LD('¿CÓMO ES POSIBLE?', 'shock', kicker='OJO'))
at('Si viste nuestro video anterior', I([(phone_vid(760, 560, 1.0, pink_box(0, -40, .2) + '<path d="M-40,60 L50,110 L-40,160Z" fill="#ffffff"/>'), 0, 'up'), (pill(1360, 400, 'VIDEO ANTERIOR', '#7b4dff', size=34), .4, 'pop'), (cookie(1360, 650, .9, 'rosa'), .6, 'popbob')], name='anterior'))
at('ya sabes por qué la gente dejó de hacer fila', E('calle', [P(1250, 1.85, 975, keys=((0, dict(expr='neutral', look=(-.6, 0))),), view='left', **FAN[0])], props=((store(650, 850, 1.0), 0, 'fade'),), name='sin_fila'))
at('Hoy toca la parte que nadie grabó', I([(doc_card(560, 200, 620, 700, 'EL DINERO', (('Comisiones', '$$$'), ('Repartos', '$$$'), ('Multas', '$$$'))), .05, 'up'), (money_bag(1400, 640, 1.3), .5, 'popbob')], head='LO QUE NADIE GRABÓ', name='nadie'))
at('La del dinero', lambda a, b: bills(panel_icon(a, b, money_bag(960, 560, 2.2), 'LA PARTE DEL', '', 'DINERO'), 10))
at('Porque esta no es la historia de una galleta', I([(cookie(960, 560, 2.0, 'choco'), .05, 'popbob'), (xmark(1340, 300, 90), .7, 'stamp')], head='NO ES UNA GALLETA', name='no_galleta'))
at('Es la historia de un negocio diseñado', G([(hq(960, 560, .55, 'CENTRAL'), .05, 'up'), (arrow(960, 590, 960, 760, '#d61f7f', 12), .5, 'wipe'), (marker('EL RIESGO', 1240, 690, 70, '#d61f7f', -4), .7, 'pop')]
                                                + [(store(560 + i * 400, 1030, .36), .9 + i * .15, 'up') for i in range(3)], head='EL DISEÑO DEL NEGOCIO', name='diseno'))
at('Y de lo que pasa cuando ese otro', E('bodega', [P(960, 2.0, 975, keys=((0, dict(expr='sad', arm_l='hips', arm_r='hips')),), **DUENO)], name='no_paga'))
at('En este video vas a ver', LD('EN ESTE VIDEO', 'focus', kicker='TRES COSAS'))
at('cuánto dinero subió a la central', lambda a, b: grid_shot(a, b, [(marker('1', 200, 220, 160, '#a646ff'), .05, 'pop'), (hq(1350, 980, .9), .1, 'up'), (store(500, 980, .5), .1, 'fade'), (marker('¿CUÁNTO SUBIÓ?', 900, 200, 80), .2, 'wipe')],
                                                             [Flow([(520, 720), (900, 600), (1200, 520)], n=6, period=1.6, t_in=.3)], name='uno'))
at('cuánto le cuesta a un dueño atreverse', G([(marker('2', 200, 220, 160, '#a646ff'), .05, 'pop'), (fine_ticket(700, 600, '$10,000', 'POR CERRAR'), .2, 'pop'), (store(1400, 960, .6, closed=True, lit=False), .4, 'up')], name='dos'))
at('y qué significa todo esto para la caja rosa', MX((('cdmx', 'LA CAJA ROSA LLEGÓ A MÉXICO', .4),), title='3 · MÉXICO'))
at('donde la gente todavía hace fila', E('calle', line_ppl(260, 6), props=((store(1600, 850, .9), 0, 'fade'),), screen=[TAG('MÉXICO', 'TODAVÍA HAY FILA')], name='fila_mx'))
# — ORIGEN —
at('Todo empezó en dos mil diecisiete', US((('Utah', .1),), title='LOGAN, UTAH · 2017', cam=(1.6, 1.7, (.3, .45), (.3, .46))))
at('Dos primos, Jason Magáuan', E('cocina', [P(760, 2.0, 975, keys=((0, dict(expr='happy', arm_r='wave')),), view='right', **JASON), P(1160, 2.0, 975, keys=((0, dict(expr='happy', arm_l='hips')),), view='left', **SAWYER)],
                                 screen=[TAG('LOS FUNDADORES', 'DOS PRIMOS')], name='primos'))
at('se propusieron hacer la galleta con chispas', lambda a, b: (lambda sh: (sh.layers.append(Spin(cookie(960, 560, 1.9), .05, 30)), sh)[1])(inserto(a, b, [(head_txt('LA GALLETA PERFECTA'), .05, 'focus')], name='perfecta')))
at('horneaban versión tras versión', I([(cookie(300 + i * 330, 560 + (i % 2) * 120, .9, ('choco', 'oscura', 'blanca', 'choco', 'rosa')[i]), .05 + i * .25, 'pop') for i in range(5)] +
                                       [(pill(300 + i * 330, 760 + (i % 2) * 120, f'VERSIÓN {i+1}', '#7b4dff', size=24), .15 + i * .25, 'pop') for i in range(5)], head='VERSIÓN TRAS VERSIÓN', name='versiones'))
at('salían a la calle a pedirle', E('calle', [P(560, 1.95, 975, keys=((0, dict(expr='happy', arm_l='hold', arm_r='hold')),), view='right', prop=cookie(0, -200, .25), **SAWYER),
                                             P(1050, 1.9, 975, keys=((0, dict(expr='think')), (1.4, dict(expr='happy', arm_r='point'))), view='left', **FAN[1]), P(1400, 1.9, 975, keys=((0, dict(expr='neutral')),), view='left', **FAN[2])],
                                    screen=[SAY('¿Cuál está mejor?', 560, .3)], name='prueba'))
at('La que ganaba se quedaba', I([(cookie(620, 560, 1.4, 'choco'), .05, 'popbob'), (bigcheck(620, 280, 80), .4, 'stamp'), (cookie(1300, 560, 1.4, 'oscura'), .2, 'pop'), (xmark(1300, 280, 80), .9, 'stamp')], head='GANA · PIERDE', name='gana_pierde'))
at('Para abrir, rentaron un local barato', I([(building_old(900, 960, 1.4), .05, 'up'), (wrecking(1500, 500, 1.4), .5, 'up'), (pill(900, 200, 'LO IBAN A DEMOLER', '#d61f7f', size=34), .8, 'stamp')], name='demoler'))
at('Si la idea fracasaba', I([(money_bag(760, 620, .8), .05, 'pop'), (head_txt('PERDÍAN CASI NADA', 180, 96), .1, 'focus'), (scale_icon(1260, 620, 12, 'RIESGO', 'APUESTA', '#7b4dff'), .4, 'fade')], name='riesgo'))
at('En septiembre de ese año abrieron', I([(calendar(620, 560, 'SEPTIEMBRE', '2017', 1.3, ROSA_D), .05, 'up'), (cookie(1320, 560, 1.3), .5, 'popbob'), (pill(1320, 820, 'UNA SOLA GALLETA', '#7b4dff', size=30), .8, 'pop')], name='abren'))
at('y una cocina a la vista', E('galleteria', [P(560, 1.9, 975, keys=((0, dict(expr='happy', arm_l='hold', arm_r='hold')),), **EMPL[0]), P(1360, 1.9, 975, keys=((0, dict(expr='happy', arm_r='point')),), view='left', **EMPL[1])], name='cocina_vista'))
at('La fila apareció desde el primer día', E('calle', line_ppl(320, 6, walk=True), props=((store(1650, 850, .9), 0, 'fade'),), screen=[TAG('DESDE EL', 'PRIMER DÍA')], name='fila1'))
at('Después llegó la caja', I([(pink_box(960, 600, .9), .05, 'popbob')], head='LA CAJA ROSA', name='caja'))
at('Según la empresa, la diseñaron con estudiantes', G([(pink_box(960, 600, .7, lid=False), .1, 'fade'), (marker('ALARGADA', 400, 380, 60, '#7b4dff', -6), .5, 'pop'), (marker('4 GALLETAS', 1500, 380, 60, '#7b4dff', 5), .8, 'pop'),
                                                     (arrow(560, 420, 700, 520, '#7b4dff', 8), .6, 'wipe'), (arrow(1360, 420, 1220, 520, '#7b4dff', 8), .9, 'wipe')], head='EL DISEÑO', name='diseno_caja'))
at('casi nadie la abría sin tomarle antes una foto', lambda a, b: (lambda sh: (sh.screen.append(DN.Tr(DN.tr_flash)), sh)[1])(
    inserto(a, b, [(phone(1180, 560, 1.0, '<rect x="-136" y="-282" width="272" height="564" rx="30" fill="#fff4f8"/>' + pink_box(0, 0, .2) + '<circle cx="0" cy="220" r="34" fill="#ffffff" stroke="#1e1a2e" stroke-width="6"/>'), 0, 'up'),
                   (pink_box(560, 700, .45), .05, 'fade'), (head_txt('PRIMERO, LA FOTO', 170, 96), .1, 'focus')], name='foto')))
at('Y luego, la jugada maestra', LD('LA JUGADA MAESTRA', 'smug'))
at('El menú empezó a cambiar cada semana', I([(menu_board(960, 560, 1.4), .05, 'up')], name='menu'))
at('Cada domingo en la noche', I([(calendar(620, 560, 'DOMINGO', 'NOCHE', .95, '#1e1238'), .05, 'up'), (menu_board(1330, 560, .7, 'NUEVOS SABORES', ('rosa', 'tajin', 'blanca', 'oscura')), .5, 'pop')], name='domingo'))
at('tenías seis días para probarlo', I([(calendar(640, 560, 'DÍAS', '6', 1.3, ROSA_D), .05, 'up'), (cookie(1300, 560, 1.4, 'rosa'), .4, 'popbob')], head='SOLO SEIS DÍAS', name='seis'))
at('Si no ibas, a lo mejor nunca regresaba', I([(cookie(960, 600, 1.6, 'rosa', bite=True), .05, 'pop'), (stamp3('NUNCA REGRESA', 960, 600, -10, size=90), .6, 'stamp')], name='nunca'))
at('Eso no es un menú', I([(menu_board(960, 560, 1.2), .05, 'fade'), (xmark(1450, 330, 80), .5, 'stamp')], head='NO ES UN MENÚ', name='no_menu'))
at('Es un reloj', I([(clock_big(960, 500, 1.4, 'CADA LUNES'), .05, 'pop')], extra=[ClockHands(960, 500, 1.4, 6)], name='reloj'))
at('Y un reloj que se reinicia cada lunes', I([(phone_vid(460 + i * 500, 560, .85, pink_box(0, -40, .2) + cookie(0, 120, .45, ('rosa', 'choco', 'oscura')[i]), ('9.8 M', '4.1 M', '12 M')[i]), .05 + i * .25, 'up') for i in range(3)], head='HECHO PARA REDES', name='redes'))
at('Cada semana había sabores nuevos', I([(cookie(360 + i * 400, 600, 1.0, ('rosa', 'tajin', 'blanca', 'oscura')[i]), .05 + i * .2, 'popbob') for i in range(4)], head='SABORES NUEVOS', name='sabores'))
at('gente calificando galletas en videos', I([(phone_vid(700, 560, 1.0, cookie(0, -60, .7, 'rosa') + '<text x="0" y="120" text-anchor="middle" font-family="SLB Display" font-size="80" fill="#ffe066">8/10</text>'), .05, 'up'),
                                             (cookie(1350, 600, 1.1, 'oscura'), .5, 'popbob'), (bubble(1350, 300, '¡9 DE 10!'), .8, 'pop')], name='califica'))
at('Crámbol llegó a casi diez millones de seguidores', PN('EN REDES', '~10 M', 'SEGUIDORES EN TIKTOK', '', 'FUENTE: CUENTA OFICIAL', numcol='#ffd3e4'))
at('Publicidad que la empresa casi no pagaba', I([(money_bag(760, 620, 1.4), .05, 'pop'), (stamp3('CASI GRATIS', 1260, 560, -8, size=100), .5, 'stamp')], name='gratis'))
at('Y así la conocieron muchos mexicanos', E('sala', [P(760, 1.95, 975, keys=((0, dict(expr='happy', arm_l='hold', arm_r='hold', look=(.3, .4))),), prop=phone(0, -210, .14), **FAN[3]),
                                                     P(1140, 1.95, 975, keys=((0, dict(expr='shock')), (1.2, dict(expr='happy'))), view='left', **FAN[4])], screen=[TAG('MÉXICO', 'POR VIDEOS')], name='mexicanos'))
at('años antes de que existiera una sola tienda', MX((('cdmx', 'AÚN SIN TIENDAS', .5),), title='MÉXICO · ANTES DE 2026'))
at('Pero la verdadera genialidad', I([(oven(760, 800, 1.3), .05, 'up'), (xmark(1000, 360, 70), .6, 'stamp'), (head_txt('NO ESTABA EN EL HORNO', 170, 90), .1, 'focus')], name='horno'))
at('Estaba en el contrato', I([(contract_doc(650, 170, rows=(('Regalías', '8 %'), ('Mercadotecnia', '2 %'), ('Multas', 'Sí'), ('Cierres', 'Con permiso'))), .05, 'up')],
                              extra=[mg.HandCircle(960, 480, 330, 150, t_in=.8, seed=4, col=(149, 45, 255))], name='contrato'))
at('Crámbol casi no abre tiendas propias', G([(hq(960, 560, .5, 'CENTRAL'), .05, 'up')] + [(store(300 + i * 440, 1040, .38, sign='FRANQUICIA'), .4 + i * .15, 'up') for i in range(4)] +
                                           [(arrow(900 - (i - 1.5) * 10, 600, 300 + i * 440, 820, '#7b4dff', 6), .9 + i * .1, 'wipe') for i in range(4)], head='LAS VENDE', name='las_vende'))
at('abrir una cuesta entre ochocientos cuarenta y ocho mil', PN('ABRIR UNA TIENDA CUESTA', '$1.47 M', 'DÓLARES COMO MÁXIMO', 'DESDE $848 MIL', 'FUENTE: DOCUMENTO DE FRANQUICIA 2026'))
at('Entre diecisiete y veintinueve millones de pesos', lambda a, b: bills(panel_icon(a, b, money_bag(960, 480, 1.6), 'EN PESOS', '$17–29 M', 'MILLONES DE PESOS', numcol='#7ff0d8')))
at('El local, los hornos', I([(store(420, 900, .6), .05, 'pop'), (oven(960, 860, .9), .35, 'pop'), (P(1500, 1.8, 975, **EMPL[2]).__class__ and person3(1500, 960, 1.6, expr='happy', **EMPL[2]), .65, 'pop')] +
                             [(pill(x, 230, t, '#7b4dff', size=28), .2 + k * .3, 'pop') for k, (x, t) in enumerate(((420, 'EL LOCAL'), (960, 'LOS HORNOS'), (1500, 'EMPLEADOS')))], name='todo_paga'))
at('Todo eso lo paga el franquiciado', E('galleteria', [P(960, 2.0, 975, keys=((0, dict(expr='worried', arm_l='hold', arm_r='hold')),), prop='<g transform="translate(0,-200) scale(.6)">' + money_bag(0, 0, 1) + '</g>', **DUENA)],
                                       screen=[TAG('LO PAGA', 'EL FRANQUICIADO')], name='paga'))
at('esa inversión subió más de quinientos', PB('INVERSIÓN PARA ABRIR UNA TIENDA', [('2019', .17, 'BASE', '#a646ff', .1), ('2026', 1.0, '+500 %', '#ff2d95', .7)], 'FUENTE: RESTAURANT BUSINESS'))
at('Y qué se queda Crámbol', LD('¿Y QUÉ SE QUEDA?', 'smug', kicker='LA CENTRAL'))
at('El ocho por ciento de todo lo que vende', G([(pie10(760, 580, 280, .08, '#ff2d95', '8 %'), .05, 'pop'), (marker('DE TODO LO', 1420, 500, 64), .4, 'wipe'), (marker('QUE VENDE', 1420, 590, 64), .5, 'wipe'), (hl_box(1250, 545, 340, 64), .7, 'wipe')],
                                              head='REGALÍAS', name='ocho'))
at('Más otro dos por ciento para mercadotecnia', G([(pie10(760, 580, 280, .10, '#ff2d95', '10 %'), .05, 'pop'), (marker('+2 % PUBLICIDAD', 1420, 560, 64, '#7b4dff'), .3, 'wipe')], head='MERCADOTECNIA', name='dos_pc'))
at('Ahora fíjate bien en una palabra', G([(hl_box(560, 470, 800, 160), .3, 'wipe'), (marker('VENDE', 960, 590, 200, '#1e1a2e'), .05, 'pop'), (marker('GANA', 960, 860, 140, '#9a96a8'), .6, 'fade'),
                                          ('<path d="M760,820 L1160,820" stroke="#d61f7f" stroke-width="16" stroke-linecap="round"/>', .9, 'wipe')], extra=[mg.HandCircle(960, 540, 330, 130, t_in=1.0, seed=2, col=(149, 45, 255))], name='palabra'))
at('Si tu tienda pierde dinero', lambda a, b: grid_shot(a, b, [(store(450, 980, .6, lit=False), .05, 'fade'), (hq(1420, 980, .8), .1, 'up'), (marker('PIERDE', 450, 300, 70, '#d61f7f'), .3, 'pop'), (marker('COBRA IGUAL', 1420, 220, 70, '#2ca58d'), .8, 'pop')],
                                                       [Flow([(560, 700), (900, 600), (1250, 560)], n=5, period=1.5, t_in=.4)], name='pierde'))
at('Si la renta sube', I([(doc_card(520, 220, 600, 640, 'RENTA', (('Antes', '$'), ('Ahora', '$$$')), rot=-3), .05, 'up'), (stamp3('COBRA IGUAL', 1360, 560, -8, size=96), .6, 'stamp')], name='renta'))
at('Si un mes no te alcanza para la nómina', E('galleteria', [P(700, 2.0, 975, keys=((0, dict(expr='worried', arm_l='hips', arm_r='hips')),), **DUENA), P(1180, 1.85, 975, keys=((0, dict(expr='neutral')),), view='left', **EMPL[0]),
                                                              P(1450, 1.85, 975, keys=((0, dict(expr='worried')),), view='left', **EMPL[1])], screen=[TAG('LA NÓMINA', 'NO ALCANZA')], name='nomina'))
at('Guarda esa palabra', LY('wink', title='GUÁRDALA'))
at('vas a ver exactamente cuánto dinero subió', lambda a, b: grid_shot(a, b, [(hq(1350, 980, .9), .05, 'up'), (marker('¿CUÁNTO?', 700, 300, 120, '#d61f7f'), .2, 'pop')], [Flow([(300, 800), (800, 650), (1200, 540)], n=8, period=1.4, t_in=.2)], name='cuanto'))
at('Y vas a ver qué le pasaba', I([(fine_ticket(700, 560, '$$$', 'POR CERRAR'), .05, 'pop'), (qmark_big(1350, 700, 1.4), .5, 'pop')], name='que_pasaba'))
at('Durante un tiempo, a nadie le importó', with_btn(E('calle', line_ppl(260, 6), props=((store(1600, 850, .9), 0, 'fade'),), over=[Confetti(.2)], name='a_nadie'), 'sub', .6))
at('Porque había para todos', I([(money_bag(460 + i * 330, 620, 1.0), .05 + i * .2, 'popbob') for i in range(4)], head='HABÍA PARA TODOS', name='para_todos'))
at('En dos mil diecinueve, Crámbol tenía cincuenta y cinco', PB('TIENDAS DE CRUMBL', [('2019', .08, '55', '#a646ff', .2), ('2021', .46, '320', '#a646ff', TIENDAS_DT)], 'FUENTE: DOCUMENTOS DE FRANQUICIA'))
at('Y en dos mil veintidós abrió casi una tienda por día', US(dots=220, title='2022 · CASI UNA TIENDA POR DÍA', dots_t=.1))
at('hasta rondar las setecientas', PB('TIENDAS DE CRUMBL', [('2019', .08, '55', '#a646ff', .05), ('2021', .46, '320', '#a646ff', .1), ('2022', 1.0, '~700', '#2ce5c3', .5)], 'FUENTE: DOCUMENTOS DE FRANQUICIA'))
at('Según sus documentos oficiales, ese año cada tienda', PN('2022 · PROMEDIO POR TIENDA', '$1.84 M', 'DÓLARES EN VENTAS AL AÑO', '', 'FUENTE: DOCUMENTO DE FRANQUICIA'))
at('Y le dejaba a su dueño cerca de trescientos mil', PN('GANANCIA DEL DUEÑO', '$300,000', 'DÓLARES AL AÑO', '', 'FUENTE: DOCUMENTO DE FRANQUICIA', numcol='#7ff0d8'))
at('Con esos números, cualquiera firma', E('oficina', [P(700, 2.0, 975, keys=((0, dict(expr='happy', arm_r='front')),), view='right', **JASON), P(1220, 2.0, 975, keys=((0, dict(expr='happy', arm_l='front')),), view='left', **DUENO)],
                                         props=((doc_card(860, 520, 200, 160, 'FIRMA', (), rot=4, head=ROSA_D), .4, 'pop'),), name='firma'))
at('Y firmaron cientos', I([(contract_doc(330 + i * 190, 270, 360, 470, '', (), rot=-6 + i * 2), .05 + i * .12, 'up') for i in range(6)], extra=[Checks([(510 + i * 190, 820) for i in range(6)], .8, .15, r=36)], head='FIRMARON CIENTOS', name='cientos'))
at('Pero cuando abres una tienda al día', I([(store_row(1000, 4, .62), .05, 'fade'), (head_txt('UNA TIENDA AL DÍA', 170, 100), .1, 'focus')], name='al_dia'))
at('De verdad hay clientes para tantas cajas', E('calle', [P(1000, 1.85, 975, keys=((0, dict(expr='think')),), **FAN[2])], props=((store(420, 850, .7), 0, 'fade'), (store(1500, 850, .7), .1, 'fade'), (qmark_big(1000, 500, 1.0), .5, 'pop')), name='hay_clientes'))
at('La respuesta llegó en dos mil veintitrés', I([(calendar(960, 560, 'LA RESPUESTA', '2023', 1.4, '#d61f7f'), .05, 'up')], name='2023'))
at('las ventas promedio de cada tienda cayeron', PF('VENTAS PROMEDIO POR TIENDA', '2022', '-$700 MIL EN UN AÑO', source='FUENTE: RESTAURANT BUSINESS'))
at('La ganancia promedio por tienda se desplomó', PB('GANANCIA PROMEDIO POR TIENDA', [('2022', 1.0, '$300 MIL', '#2ce5c3', .1), ('2023', .45, '-50 %', '#ff2d95', .7)], 'FUENTE: RESTAURANT BUSINESS'))
at('El pastel no creció', G([(pie10(560, 580, 260, 0, '#ff2d95', ''), .05, 'pop'), (marker('=', 960, 620, 160), .4, 'pop'),
                           (f'<g>{pie10(1360, 580, 260, 0, "#ff2d95", "")}' + ''.join(f'<path d="M1360,580 L{1360+260*math.sin(k*math.pi/5):.0f},{580-260*math.cos(k*math.pi/5):.0f}" stroke="#ffffff" stroke-width="8"/>' for k in range(10)) + '</g>', .7, 'pop')],
                          head='MÁS REBANADAS, MISMO PASTEL', name='pastel'))
at('Y la central', lambda a, b: (lambda sh: (sh.layers.append(Flow([(300, 300), (700, 420), (960, 600)], n=6, period=1.4, t_in=.3)), sh)[1])(
    inserto(a, b, [(hq(960, 1000, 1.05), .05, 'up'), (head_txt('MEJOR QUE NUNCA', 140, 96, '#2ca58d'), .5, 'focus')], name='central_bien')))
at('Porque cobraba sobre las ventas de todas', lambda a, b: grid_shot(a, b, [(store(260 + i * 280, 1020, .3), .05 + i * .1, 'up') for i in range(5)] + [(hq(1680, 1000, .6), .2, 'up')],
                                                                    [Flow([(260 + i * 280, 760), (1000, 560), (1600, 520)], n=4, period=1.8, t_in=.4 + i * .2) for i in range(5)], name='cobraba'))
at('Cada tienda vendía menos', G([(marker('CADA TIENDA', 560, 380, 70), .05, 'wipe'), (arrow(560, 470, 560, 800, '#d61f7f', 18), .3, 'wipe'), (marker('LA SUMA', 1360, 380, 70), .6, 'wipe'), (arrow(1360, 800, 1360, 470, '#2ca58d', 18), .9, 'wipe')], name='suma'))
at('Esa es la primera lección', LD('LECCIÓN #1', 'focus', kicker='APUNTA'))
at('Cuando tu negocio cobra por cada tienda', G([(marker('+ TIENDAS', 600, 520, 110, '#1e1a2e'), .05, 'wipe'), (marker('=', 960, 520, 110), .3, 'pop'), (marker('+ COBRO', 1320, 520, 110, '#2ca58d'), .5, 'wipe'),
                                                (hl_box(1100, 450, 440, 90), .7, 'wipe'), (marker('(SIEMPRE TE CONVIENE)', 960, 700, 56, '#7b4dff'), .9, 'fade')], name='leccion1'))
at('Aunque a cada tienda le convenga cada vez menos', PP('galleteria', keys=((0, dict(expr='worried', look=(-.4, .2))), (1.5, dict(expr='sad'))), name='menos', **DUENA))
at('Y mientras la máquina aceleraba', I([(gear(760, 560, 170), .05, 'pop'), (gear(1130, 420, 110, ROSA_D), .2, 'pop'), (gear(1130, 720, 90, '#ffb830'), .35, 'pop')], head='LA MÁQUINA', name='maquina'))
at('empezaron a salir cosas que no venían en la caja', I([(pink_box(960, 640, .8), .05, 'pop'), (qmark_big(560, 420, 1.0, '#d61f7f'), .5, 'pop'), (qmark_big(1400, 420, 1.0, '#d61f7f'), .7, 'pop')], head='LO QUE NO VENÍA EN LA CAJA', name='no_venia'))
at('En diciembre de dos mil veintidós, el Departamento', I([(doc_card(500, 200, 640, 700, 'DEPTO. DEL TRABAJO', (('País', 'EE. UU.'), ('Tema', 'Trabajo infantil'), ('Fecha', 'Dic. 2022')), head='#1e1238'), .05, 'up'), (calendar(1420, 560, 'DICIEMBRE', '2022', 1.0, '#1e1238'), .5, 'popbob')], name='depto'))
at('once tiendas franquiciadas', US(dots=11, title='11 TIENDAS · 6 ESTADOS', dots_t=.2))
at('Cuarenta y seis menores afectados', PN('INVESTIGACIÓN FEDERAL', '46', 'MENORES AFECTADOS', 'MUCHOS DE 14 Y 15 AÑOS', 'FUENTE: DEPARTAMENTO DEL TRABAJO DE EE. UU., 2022'))
at('Trabajaban más horas de las permitidas', E('galleteria', [P(700, 1.45, 975, keys=((0, dict(expr='worried', arm_l='hold', arm_r='hold')),), **FAN[0]), P(1100, 1.45, 975, keys=((0, dict(expr='sad')),), view='left', **FAN[3])],
                                              props=((clock_big(1500, 300, .5, 'HORAS EXTRA'), .3, 'pop'),), name='horas'))
at('y algunos operaban hornos', I([(oven(800, 820, 1.4), .05, 'up'), (DN.S['alerta'].join(('<g transform="translate(1400,480) scale(1.3)">', '</g>')), .5, 'stamp'), (pill(1400, 700, 'PELIGROSO A SU EDAD', '#d61f7f', size=30), .8, 'pop')], name='hornos'))
at('Las multas sumaron casi cincuenta y ocho mil', I([(fine_ticket(960, 560, '$58 MIL', 'TOTAL DE MULTAS', s=1.3), .05, 'stamp')], name='multas58'))
at('Crámbol pidió disculpas', I([(phone(760, 560, 1.0, '<rect x="-136" y="-282" width="272" height="564" rx="30" fill="#ffffff"/>' + '<text x="0" y="-60" text-anchor="middle" font-family="SLB Display" font-size="54" fill="#1e1a2e">LO</text><text x="0" y="10" text-anchor="middle" font-family="SLB Display" font-size="54" fill="#1e1a2e">SENTIMOS</text>'), .05, 'up'),
                                (pink_box(1350, 640, .35), .4, 'pop')], head='DISCULPAS', name='disculpas'))
at('Y aquí está el detalle', I([(store(960, 1000, 1.25), .05, 'fade')], extra=[mg.HandCircle(960, 420, 330, 90, t_in=.6, seed=7, col=(149, 45, 255))], head='EL MISMO LETRERO', name='detalle'))
at('En dos mil veintitrés llegó la demanda', I([(gavel(760, 640, 1.2), .05, 'pop'), (doc_card(1100, 260, 520, 560, 'CALORÍAS', (('Porción', '¿?'), ('Galleta', 'Completa')), rot=4), .4, 'up')], head='LA DEMANDA (VIDEO ANTERIOR)', name='calorias'))
at('Pero ese mismo año llegó otra demanda colectiva', E('tribunal', [P(960, 1.6, 700, keys=((0, dict(expr='neutral')),), **JUEZ), P(520, 1.95, 975, view='right', keys=((0, dict(expr='angry', arm_r='point')),), **FAN[1]),
                                                                     P(1400, 1.95, 975, view='left', keys=((0, dict(expr='worried')),), **EJEC)], screen=[TAG('DEMANDA COLECTIVA', 'LA APLICACIÓN')], name='colectiva'))
at('cada vez que alguien pedía por la aplicación', I([(phone(960, 560, 1.15, app_order()), .05, 'up')], extra=[mg.HandCircle(960, 600, 230, 70, t_in=.8, seed=5, col=(149, 45, 255))], name='app'))
at('Y los franquiciados, según el mismo documento', I([(contract_doc(560, 200, 620, 700, 'APLICACIÓN', (('Uso', 'Obligatorio'),)), .05, 'up'), (stamp3('OBLIGATORIO', 1350, 560, -8, size=90), .6, 'stamp')], name='obligatorio'))
at('Y luego vino la ironía', LY('smug', title='LA IRONÍA'))
at('Crámbol demandó a dos cadenas rivales', I([(store(460, 960, .6, sign='RIVAL 1'), .05, 'up'), (gavel(960, 640, .9), .3, 'pop'), (store(1460, 960, .6, sign='RIVAL 2'), .2, 'up')], head='CRUMBL DEMANDA', name='rivales'))
at('A una incluso la acusó', I([(doc_card(560, 200, 560, 660, 'RECETA SECRETA', (('Masa', '•••'), ('Chispas', '•••'), ('Horno', '•••')), rot=-3, head='#1e1238'), .05, 'up'), (person3(1360, 960, 2.0, expr='smug', view='left', **EMPL[1]), .4, 'pop')], name='receta'))
at('Un juez ordenó que las recetas se devolvieran', E('tribunal', [P(960, 1.6, 700, keys=((0, dict(expr='neutral', arm_r='point')),), **JUEZ)], props=((stamp3('RECETAS DEVUELTAS', 960, 880, -6, size=70), .5, 'stamp'),), name='juez'))
at('pero se negó a frenar a la competencia', I([(store(560, 960, .65, sign='RIVAL'), .05, 'up'), (bigcheck(1300, 560, 120), .5, 'pop'), (pill(1300, 760, 'SIGUIÓ ABIERTA', '#2ca58d', size=30), .7, 'pop')], name='nego'))
at('Copiar a Crámbol en Tiktok era publicidad gratis', I([(phone_vid(760, 560, 1.0, pink_box(0, -40, .2) + cookie(0, 120, .45)), .05, 'up'), (stamp3('GRATIS', 1360, 560, -8, size=110, col='#2ca58d'), .5, 'stamp')], name='copiar_gratis'))
at('Copiarla con un local propio era motivo de demanda', I([(store(700, 960, .8, sign='COPIA'), .05, 'up'), (gavel(1380, 640, 1.0), .4, 'pop')], head='¿UN LOCAL? DEMANDA', name='copia_demanda'))
at('Y la ironía no termina ahí', LD('NO TERMINA AHÍ', 'shock', kicker='OJO'))
at('la que demandó fue la disquera', lambda a, b: (lambda sh: (sh.layers.append(Spin(vinyl(760, 560, 1.4), .05, 90)), sh.layers.append(Bob(note(1300, 520, 1.3), .4, 12, 2.4)), sh.layers.append(Bob(note(1500, 700, 1.0, ROSA_D), .6, 10, 2.0, 1.2)), sh)[3])(
    inserto(a, b, [(head_txt('LA DISQUERA DEMANDA', 150, 96), .05, 'focus')], name='disquera')))
at('Crámbol usó al menos ciento cincuenta y nueve', PN('DEMANDA · ABRIL 2025', '159', 'CANCIONES SIN LICENCIA', '', 'FUENTE: DEMANDA DE WARNER MUSIC GROUP'))
at('de artistas como Dúa Lipa', I([(phone_vid(460 + i * 500, 560, .85, note(0, -20, 1.4, ('#ff2d95', '#2ce5c3', '#ffb830')[i]) + pink_box(0, 140, .12)), .05 + i * .25, 'up') for i in range(3)], head='MÚSICA EN SUS VIDEOS', name='artistas'))
at('Wórner podía reclamar hasta casi veinticuatro', PN('POSIBLE RECLAMO', '$24 M', 'DÓLARES', '', 'FUENTE: DEMANDA DE WARNER MUSIC GROUP', numcol='#ffd27a'))
at('En mayo de este año llegaron a un acuerdo', I([(contract_doc(640, 200, 640, 700, 'ACUERDO', (('Fecha', 'Mayo 2026'), ('Monto', '???'))), .05, 'up'), (stamp3('MONTO SECRETO', 1360, 600, -8, size=80), .6, 'stamp')], name='acuerdo'))
at('La empresa que construyó su fama con videos virales', I([(phone_vid(760, 560, 1.0, note(0, -20, 1.6)), .05, 'up'), (gavel(1380, 640, 1.0), .5, 'pop')], head='DEMANDADA POR SU MÚSICA', name='virales'))
at('Hasta aquí, todo eso eran golpes a la imagen', I([(pink_box(960, 620, .8), .05, 'fade'), (crack(960, 560, 1.2), .5, 'wipe')], head='GOLPES A LA IMAGEN', name='imagen'))
at('Lo que venía después era un golpe al bolsillo', I([(money_bag(960, 620, 2.0), .05, 'pop'), (crack(960, 560, .9), .5, 'wipe')], head='GOLPE AL BOLSILLO', name='bolsillo'))
at('Pero no al bolsillo de la central', I([(hq(960, 1000, 1.0), .05, 'up'), (bigcheck(1400, 400, 90), .5, 'stamp')], head='LA CENTRAL, INTACTA', name='intacta'))
at('Volvamos a las cifras del principio', LD('LAS CIFRAS', 'focus', kicker='VOLVAMOS'))
at('Crámbol tiene que publicar cada año', I([(contract_doc(560, 160, 640, 800, 'DOCUMENTO DE FRANQUICIA', (('Año', '2026'), ('Páginas', 'Cientos'), ('Estados financieros', 'Auditados'))), .05, 'up'), (lupe(1420, 620, .9, 'focus', ang=-12), .5, 'popbob')], name='fdd'))
at('Ahí aparecen sus estados financieros auditados', G([(f'<rect x="460" y="300" width="1000" height="560" fill="#ffffff" stroke="#1e1a2e" stroke-width="6"/>' + ''.join(f'<path d="M460,{380+i*80} H1460" stroke="#9fc4e8" stroke-width="3"/>' for i in range(6)) +
                                                          ''.join(f'<rect x="{500}" y="{330+i*80}" width="{300+(i*53)%200}" height="26" rx="8" fill="#d8d2ea"/><rect x="{1260}" y="{330+i*80}" width="160" height="26" rx="8" fill="#ffd3e4"/>' for i in range(7)), .05, 'up'),
                                                          (stamp3('AUDITADO', 1300, 860, -8, size=80, col='#2ca58d'), .7, 'stamp')], head='ESTADOS FINANCIEROS', name='auditados'))
at('Y según Réstorant Bísnes y varios analistas', PAPER((('Lo que dicen los documentos', 640, 330, 70, .1),), ((pill(640, 400, 'FUENTE: RESTAURANT BUSINESS Y ANALISTAS', '#5b2bb5', size=22), .5, 'pop'),),
                                                         (Polaroid('oficina', person3(760, 1000, 2.2, expr='think', **EJEC) + person3(1160, 1000, 2.2, expr='focus' if False else 'shock', **DUENO), 1330, 560, 620, 4, .3),), 'analistas'))
at('En dos mil veintidós, la empresa de franquicias le pagaba cero', PB('PAGO A LA MATRIZ · “SERVICIOS DE ADMINISTRACIÓN”', [('2022', .01, '$0', '#a646ff', .2), ('2023', .4, '$24 M', '#a646ff', PAGO_DT)], 'FUENTE: DOCUMENTOS DE FRANQUICIA'))
at('En dos mil veinticuatro, treinta millones', PB('PAGO A LA MATRIZ · “SERVICIOS DE ADMINISTRACIÓN”', [('2022', .01, '$0', '#a646ff', .05), ('2023', .4, '$24 M', '#a646ff', .1), ('2024', .5, '$30 M', '#a646ff', .3)], 'FUENTE: DOCUMENTOS DE FRANQUICIA'))
at('Y en dos mil veinticinco, sesenta millones', PB('PAGO A LA MATRIZ · “SERVICIOS DE ADMINISTRACIÓN”', [('2022', .01, '$0', '#a646ff', .05), ('2023', .4, '$24 M', '#a646ff', .1), ('2024', .5, '$30 M', '#a646ff', .15), ('2025', 1.0, '$60 M', '#ff2d95', .4)], 'FUENTE: DOCUMENTOS DE FRANQUICIA'))
at('Más de ciento quince millones en tres años', PN('2023 – 2025', '+$115 M', 'DÓLARES EN TRES AÑOS', '', 'FUENTE: DOCUMENTOS DE FRANQUICIA', numcol='#ffd27a'))
at('A eso súmale lo que se repartió', E('oficina', [P(620 + i * 340, 1.9, 975, keys=((0, dict(expr='happy', arm_l='hold', arm_r='hold')),), prop='<g transform="translate(0,-200) scale(.5)">' + money_bag(0, 0, 1) + '</g>', **(EJEC if i % 2 == 0 else JASON)) for i in range(3)], name='repartio'))
at('Más de doscientos treinta y cinco millones', PN('REPARTIDO A DUEÑOS DESDE 2022', '+$235 M', 'DÓLARES', '', 'FUENTE: DOCUMENTOS DE FRANQUICIA', numcol='#ffd27a'))
at('Tan solo en dos mil veinticinco, cuarenta y un millones', PB('2025 · LO REPARTIDO VS. LO GANADO', [('REPARTIDO', 1.0, '$41 M', '#ff2d95', .1), ('GANANCIA', .83, '$34 M', '#2ce5c3', .6)], 'FUENTE: DOCUMENTOS DE FRANQUICIA'))
at('Tanto, que terminó el año con poco más de seis millones', I([(f'<g><rect x="660" y="300" width="600" height="520" rx="30" fill="#5b5f6e"/><rect x="700" y="340" width="520" height="440" rx="20" fill="#3a3d48"/><circle cx="1140" cy="560" r="50" fill="#9aa1ad"/></g>', .05, 'up'),
                                                                 (money_bag(880, 680, .6), .5, 'pop')], head='$6 M EN CAJA', name='caja6'))
at('Y eso fue justo el año en que entró dinero de fuera', I([(money_bag(560, 620, 1.1), .05, 'left'), (money_bag(960, 600, 1.3), .25, 'left'), (money_bag(1360, 620, 1.1), .45, 'left')], head='DINERO DE FUERA', name='de_fuera'))
at('el fondo de inversión Ti Es Yi compró', E('oficina', [P(720, 2.0, 975, keys=((0, dict(expr='happy', arm_r='front')),), view='right', **EJEC), P(1200, 2.0, 975, keys=((0, dict(expr='happy', arm_l='front')),), view='left', **JASON)],
                                                screen=[TAG('FONDO TSG', 'SOCIO NUEVO · 2025')], name='tsg'))
at('Blákstoun y Gólub organizaron un crédito', PN('CRÉDITO · SEGÚN REPORTES', '$500 M', 'DÓLARES', 'BLACKSTONE Y GOLUB', 'FUENTE: REPORTES DE PRENSA FINANCIERA'))
at('La central tenía socios nuevos', PC('2025', ('LA CENTRAL', '+$', 'SOCIOS Y CRÉDITO'), ('LAS TIENDAS', '−$', 'VENTAS A LA BAJA')))
at('Y todavía hay más', LY('shock', title='HAY MÁS'))
at('Crámbol tiene su propia empresa proveedora', I([(truck(760, 820, 1.2), .05, 'left'), (flour(1450, 760, 1.1), .5, 'pop')], head='SU PROPIA PROVEEDORA', name='proveedora'))
at('esa empresa ganó más de ciento cuarenta y cinco', PN('PROVEEDORA · DESDE 2021', '+$145 M', 'DÓLARES DE GANANCIA', '', 'FUENTE: RESTAURANT BUSINESS', numcol='#ffd27a'))
at('Para ser justos, nada de esto es ilegal', I([(scale_icon(960, 560, 0, 'LEGAL', 'PERO…', '#7b4dff'), .05, 'fade'), (bigcheck(560, 300, 70), .5, 'pop')], head='NADA ES ILEGAL', name='legal'))
at('El documento no explica qué servicios cubren', I([(contract_doc(640, 200, 640, 680, 'SERVICIOS', (('¿Cuáles?', '???'), ('¿Cuánto cuestan?', '???'))), .05, 'up'), (qmark_big(1450, 700, 1.4), .5, 'pop')], name='no_explica'))
at('hacia dónde corría el dinero', lambda a, b: grid_shot(a, b, [(store(330, 1020, .42), .05, 'up'), (store(760, 1020, .42), .1, 'up'), (hq(1500, 1000, .9), .2, 'up'), (marker('↑ HACIA ARRIBA', 1000, 220, 90, '#d61f7f'), .3, 'wipe')],
                                                                [Flow([(330, 760), (900, 560), (1400, 420)], n=8, period=1.3, t_in=.2), Flow([(760, 760), (1100, 560), (1420, 440)], n=6, period=1.3, t_in=.5)], name='hacia'))
at('Para que lo veas desde el otro lado del mostrador', E('galleteria', [P(960, 2.0, 975, keys=((0, dict(expr='neutral', arm_l='hips')), (1.4, dict(expr='happy'))), **DUENA)], name='mostrador'))
at('Es un ejemplo, pero las cifras son reales', PP('galleteria', keys=((0, dict(expr='neutral')),), screen=[TAG('EJEMPLO', 'CIFRAS REALES')], name='ejemplo', **DUENA))
at('Su tienda vende lo que vendió el promedio', PN('2025 · VENTAS PROMEDIO POR TIENDA', '$1.14 M', 'DÓLARES AL AÑO', '', 'FUENTE: DOCUMENTO DE FRANQUICIA 2026'))
at('el diez por ciento se va a la central', G([(pie10(760, 580, 290, .10, '#ff2d95', '10 %'), .05, 'pop'), (hq(1450, 900, .6), .4, 'up'), (arrow(980, 420, 1290, 520, '#d61f7f', 10), .7, 'wipe')], head='A LA CENTRAL', name='diez'))
at('Ciento catorce mil dólares al año', PN('SE VA A LA CENTRAL', '$114,000', 'DÓLARES AL AÑO', '+2 MILLONES DE PESOS', numcol='#ff9cc2'))
at('Y eso antes de pagar la renta', I([(doc_card(620, 160, 680, 820, 'SUS GASTOS', (('Renta', '$'), ('Sueldos', '$'), ('Luz', '$'), ('Ingredientes', '$')), ('Y LA CENTRAL', '10 %'), rot=-2), .05, 'up')], name='gastos'))
at('que además le compra a la empresa proveedora', I([(truck(760, 820, 1.1), .05, 'left'), (store(1450, 940, .6), .3, 'up'), (arrow(1100, 620, 1250, 700, '#d61f7f', 10), .6, 'wipe')], head='¿A QUIÉN LE COMPRA?', name='compra_prov'))
at('Y eso no es todo', I([(contract_doc(660, 180, 600, 720, 'CONTRATO', (('Cámaras', 'Sí'), ('Multas', 'Sí'), ('Cierres', 'Con permiso'))), .05, 'up')], head='EL CONTRATO APRIETA', name='aprieta'))
at('los franquiciados están obligados a instalar cámaras', E('galleteria', [P(960, 1.95, 975, keys=((0, dict(expr='worried', look=(.5, -.5))),), **EMPL[2])], props=((cctv(300, 200, 1.0), .2, 'pop'), (cctv(1620, 200, 1.0), .4, 'pop')), name='camaras'))
at('Hay multas de doscientos cincuenta dólares', I([(fine_ticket(960, 560, '$250', 'LIMPIEZA O CALIDAD', s=1.3), .05, 'stamp')], name='multa250'))
at('Y de mil dólares por usar empaques', I([(fine_ticket(700, 560, '$1,000', 'EMPAQUE NO AUTORIZADO'), .05, 'stamp'), (box_closed(1400, 560, .9), .4, 'pop'), (xmark(1560, 420, 60), .7, 'stamp')], name='multa1000'))
at('Algunos dueños recibieron multas de mil dólares por quedarse', I([(f'<rect x="360" y="420" width="760" height="300" rx="14" fill="#ffffff" stroke="#f2bcd2" stroke-width="8"/>' + f'<text x="740" y="600" text-anchor="middle" font-family="SLB Display" font-size="80" fill="#9a96a8">AGOTADO</text>', .05, 'up'),
                                                                  (fine_ticket(1450, 560, '$1,000', 'SIN PRODUCTO'), .5, 'stamp')], name='agotado'))
at('Crámbol puede cobrar esas multas directo', I([(phone(960, 560, 1.15, bank_app('-$1,000', 'COBRO DIRECTO')), .05, 'up')], name='cobro_directo'))
at('Y si un franquiciado quiere cerrar', E('calle', [P(1300, 1.95, 975, keys=((0, dict(expr='think', look=(-.6, -.3))),), view='left', **DUENO)], props=((store(700, 850, 1.0, lit=False), 0, 'fade'),), name='quiere_cerrar'))
at('Si cierra sin quitar rápido los letreros', I([(fine_ticket(640, 560, '$10,000', 'LETREROS'), .05, 'stamp'), (calendar(1360, 560, 'CADA DÍA', '+$500', .9, '#d61f7f'), .6, 'popbob')], name='letreros'))
at('Y si cierra sin autorización', PN('CIERRE SIN AUTORIZACIÓN', '3 AÑOS', 'DE REGALÍAS POR PAGAR', '', 'FUENTE: RESTAURANT BUSINESS'))
at('el comité que aprueba los cierres', E('oficina', [P(620 + i * 340, 1.9, 975, keys=((0, dict(expr='smug' if i != 1 else 'neutral', arm_l='cross', arm_r='cross')),), **EJEC) for i in range(3)], props=((stamp3('NINGUNO APROBADO', 960, 330, -4, size=72), .8, 'stamp'),), name='comite'))
at('Ahora te quiero preguntar algo a ti', with_btn(LY('wink', title='TE PREGUNTO'), 'comment', .5))
at('Si tuvieras un millón de dólares', I([(money_bag(560, 620, 1.4), .05, 'popbob'), (store(1300, 960, .75), .3, 'up'), (qmark_big(960, 620, 1.2), .6, 'pop')], head='¿LA ABRIRÍAS HOY?', name='abririas'))
at('O prefieres seguir siendo el que hace la fila', E('calle', line_ppl(260, 6), props=((store(1600, 850, .9), 0, 'fade'),), screen=[TAG('¿O PREFIERES', 'HACER LA FILA?')], name='prefieres'))
at('Cuéntamelo en los comentarios', with_btn(I([(post_card(960, 220 + i * 215, t1, t2, w, 820, .9), .05 + i * .4, 'left') for i, (t1, t2, w) in enumerate((('Yo no firmo ni loco', '', 'Usuario 1'), ('Prefiero hacer la fila', '', 'Usuario 2'), ('¿Y si es en México?', '', 'Usuario 3')))], name='comentarios'), 'comment', .3))
at('Porque lo que vino después lo cambió todo', LD('LO QUE VINO DESPUÉS', 'shock'))
at('En dos mil veinticuatro las ventas por tienda se recuperaron', PB('VENTAS PROMEDIO POR TIENDA', [('2022', 1.0, '$1.84 M', '#a646ff', .05), ('2024', .76, '$1.4 M', '#2ce5c3', .4)], 'FUENTE: DOCUMENTOS DE FRANQUICIA'))
at('Pero en dos mil veinticinco volvieron a caer', PB('VENTAS PROMEDIO POR TIENDA', [('2022', 1.0, '$1.84 M', '#a646ff', .05), ('2024', .76, '$1.4 M', '#2ce5c3', .1), ('2025', .62, '$1.14 M', '#ff2d95', .5)], 'FUENTE: DOCUMENTOS DE FRANQUICIA'))
at('Y en el documento de este año pasó algo', I([(contract_doc(620, 180, 680, 760, 'DOCUMENTO 2026', (('Ventas', '$1.14 M'), ('Ganancia por tienda', '———'))), .05, 'up')], extra=[mg.HandCircle(1060, 480, 330, 70, t_in=.8, seed=3, col=(149, 45, 255))], name='desaparecio'))
at('Ni el promedio, ni la mediana', I([(pill(620, 380, 'EL PROMEDIO', '#7b4dff', size=44), .05, 'pop'), (xmark(1000, 420, 60), .4, 'stamp'), (pill(620, 640, 'LA MEDIANA', '#7b4dff', size=44), .6, 'pop'), (xmark(1000, 680, 60), .9, 'stamp')], head='NADA', name='nada'))
at('Si ese número fuera bueno', I([(contract_doc(560, 200, 600, 660, 'GANANCIA', (('Promedio', '?'),)), .05, 'up'), (qmark_big(1400, 740, 1.6), .4, 'pop')], head='¿NO LO PRESUMIRÍAN?', name='piensalo'))
at('Las galletas ya no alcanzaban', I([(cookie(960, 600, 1.8, 'choco', bite=True), .05, 'pop')], head='YA NO ALCANZABAN', name='no_alcanzan'))
at('Así que la central buscó otra cosa', I([(f'<rect x="300" y="620" width="1320" height="200" rx="14" fill="#ffffff" stroke="#f2bcd2" stroke-width="8"/>', .05, 'up'), (qmark_big(960, 640, 1.4, ROSA_D), .4, 'pop')], head='¿QUÉ MÁS VENDER?', name='otra_cosa'))
at('En la convención de franquiciados de julio', E('oficina', [P(960, 2.05, 975, keys=((0, dict(expr='happy', arm_r='point')),), **JASON)] + [P(300 + i * 440, 2.2, 1150, view='back', **FAN[i]) for i in (0, 1, 3, 4)],
                                                     screen=[TAG('CONVENCIÓN', 'JULIO 2025')], name='convencion'))
at('sodas sucias', lambda a, b: (lambda sh: (sh.layers.append(Bob(soda_cup(960, 760, 1.4), .05, 12, 2.2)), sh)[1])(inserto(a, b, [(head_txt('SODAS SUCIAS', 160, 130, ROSA_D), .05, 'focus')], name='sodas')))
at('Refresco mezclado con jarabes', I([(soda_cup(760, 800, 1.1), .05, 'pop'), (pill(1350, 380, '+ REFRESCO', '#7a3b2e', size=38), .3, 'left'), (pill(1350, 520, '+ JARABES', '#ff7a3d', size=38), .6, 'left'), (pill(1350, 660, '+ CREMA', '#c9a77a', size=38), .9, 'left')], name='mezcla'))
at('una moda muy popular en Yuta', US((('Utah', .1),), title='UNA MODA DE UTAH', cam=(1.6, 1.7, (.3, .45), (.3, .46))))
at('Magáuan aseguró que las sodas subirían', PN('LA PROMESA', '+20 %', 'EN VENTAS POR TIENDA', '', 'FUENTE: RESTAURANT BUSINESS', numcol='#7ff0d8'))
at('Y que serían clave para llevar a cada tienda', PN('LA META', '$2 M', 'POR TIENDA AL AÑO', '', 'FUENTE: RESTAURANT BUSINESS'))
at('Para venderlas, cada franquiciado tenía que comprar', I([(soda_machine(760, 900, 1.1), .05, 'up'), (tag_price(1380, 520, '$30–50 MIL'), .5, 'stamp')], name='equipo'))
at('Otra vez, el riesgo lo ponían ellos', PP('galleteria', keys=((0, dict(expr='worried')),), screen=[TAG('EL RIESGO', 'OTRA VEZ ELLOS')], name='riesgo2', **DUENO))
at('Y en abril de este año, los que no habían instalado', I([(doc_card(560, 180, 680, 760, 'CARTA DE INCUMPLIMIENTO', (('Equipo', 'No instalado'), ('Contrato', 'Sin firmar')), rot=-3, head='#d61f7f'), .05, 'up'), (calendar(1460, 560, 'ABRIL', '2026', .9, '#d61f7f'), .5, 'popbob')], name='incumplimiento'))
at('advirtiendo que podían perder su franquicia', I([(store(960, 1000, 1.1), .05, 'fade'), (stamp3('PUEDES PERDERLA', 960, 620, -8, size=100), .5, 'stamp')], name='perder'))
at('El producto tampoco ayudó', I([(soda_cup(700, 860, 1.3, big=True), .05, 'pop'), (pill(1350, 420, '840 CALORÍAS', '#d61f7f', size=46), .4, 'pop'), (pill(1350, 600, '186 g DE AZÚCAR', '#d61f7f', size=46), .8, 'pop')], head='EL VASO MÁS GRANDE', name='calorias_soda'))
at('menos del cinco por ciento de sus publicaciones', I([(posts_grid(), .05, 'fade'), (head_txt('MENOS DEL 5 %', 150, 96, '#d61f7f'), .3, 'focus')], extra=[mg.HandCircle(1060, 640, 110, 100, t_in=.9, seed=8, col=(149, 45, 255))], name='posts'))
at('Aun así, la apuesta se impuso', PN('HOY', '749', 'DE 985 TIENDAS VENDEN SODAS', '', 'FUENTE: FORTUNE, 2026'))
at('Tres de cada cuatro', I([(store(330 + i * 420, 940, .5), .05 + i * .15, 'up') for i in range(4)] + [(soda_cup(330 + i * 420, 560, .45), .6 + i * .2, 'pop') for i in range(3)] + [(xmark(1590, 560, 60), 1.3, 'stamp')], head='3 DE CADA 4', name='tres_cuatro'))
at('Y no fue el único experimento que salió mal', LY('shock', title='OTRO EXPERIMENTO'))
at('Crámbol también probó una galleta con Tajín', lambda a, b: (lambda sh: (sh.layers.append(Spin(cookie(800, 600, 1.6, 'tajin'), .05, 30)), sh.layers.append(Bob(chili(1400, 560, 1.4, -20), .3, 14, 2.6)), sh)[2])(
    inserto(a, b, [(head_txt('GALLETA CON CHILE', 150, 100, '#d9381e'), .05, 'focus')], name='tajin')))
at('fracasó, no funcionó', I([(cookie(960, 600, 1.6, 'tajin'), .05, 'fade'), (stamp3('FRACASÓ', 960, 600, -10, size=150), .3, 'stamp')], name='fracaso'))
at('y todas nuestras ventas sufrieron', PF('VENTAS', 'ANTES', 'SUFRIERON', pts=(.8, .82, .7, .5, .38, .3, .24)))
at('Entonces llegó la gran apuesta', I([(calendar(560, 560, 'AGOSTO', '2026', 1.1, ROSA_D), .05, 'up'), (soda_cup(1150, 840, .9), .3, 'pop'), (soda_cup(1500, 840, .9, '#ff7a3d'), .5, 'pop')], head='LA SEMANA DE LA SODA', name='semana_soda'))
at('Bebidas gratis y creadores de contenido pagados', I([(phone_vid(460 + i * 500, 560, .85, soda_cup(0, 120, .55, ('#7a3b2e', '#ff7a3d', '#2ce5c3')[i])), .05 + i * .25, 'up') for i in range(3)] + [(stamp3('GRATIS', 960, 900, -6, size=80, col='#2ca58d'), 1.0, 'stamp')], name='creadores'))
at('El resultado, según el propio Magáuan', PP('oficina', keys=((0, dict(expr='worried')), (1.4, dict(expr='sad'))), name='resultado', **JASON))
at('la peor semana en la historia de la empresa', PF('VENTAS SEMANALES', 'ANTES', 'LA PEOR SEMANA DE SU HISTORIA', pts=(.9, .85, .8, .7, .55, .3, .05), source='SEGÚN JASON MCGOWAN'))
at('Y no fue solo una semana', LD('NO FUE SOLO UNA SEMANA', 'shock'))
at('las ventas de agosto fueron setenta por ciento', PB('VENTAS DE AGOSTO', [('AGOSTO 2024', 1.0, '100 %', '#a646ff', .1), ('AGOSTO 2026', .3, '-70 %', '#ff2d95', .7)], 'FUENTE: DOCUMENTO INTERNO VÍA RESTAURANT BUSINESS'))
at('las visitas a sus tiendas cayeron treinta y dos', PN('VISITAS A SUS TIENDAS EN UN AÑO', '-32 %', '', '', 'FUENTE: PLACER.AI', numcol='#ff9cc2'))
at('Ahora mira las fechas', G([('<path d="M200,560 H1720" stroke="#1e1a2e" stroke-width="10"/>', .05, 'wipe'), ('<circle cx="640" cy="560" r="26" fill="#2ca58d"/>', .3, 'pop'), (marker('28 JUL', 640, 480, 70, '#2ca58d'), .4, 'pop'),
                                   (marker('MÉXICO ABRE', 640, 680, 56), .5, 'fade'), ('<circle cx="1280" cy="560" r="26" fill="#d61f7f"/>', .9, 'pop'), (marker('AGOSTO', 1280, 480, 70, '#d61f7f'), 1.0, 'pop'), (marker('PEOR SEMANA', 1280, 680, 56), 1.1, 'fade')],
                                  head='MIRA LAS FECHAS', name='fechas'))
at('Crámbol abrió su primera tienda en México', I([(calendar(620, 560, 'JULIO 2026', '28', 1.3, ROSA_D), .05, 'up'), (store(1350, 960, .7), .4, 'up')], head='PRIMERA TIENDA EN MÉXICO', name='mx_abre'))
at('Su peor semana llegó apenas unos días después', PF('MIENTRAS TANTO, EN EE. UU.', 'JULIO', 'DÍAS DESPUÉS: LA PEOR SEMANA', pts=(.8, .78, .7, .5, .25, .08, .05)))
at('En la colonia Roma Norte', MX((('cdmx', 'ROMA NORTE, CDMX', .4),), title='LA PRIMERA EN MÉXICO'))
at('la apertura fue un fenómeno', E('calle', line_ppl(200, 7, walk=True, s=1.7), props=((store(1650, 850, .9), 0, 'fade'),), over=[Confetti(.4)], screen=[TAG('LA APERTURA', 'UN FENÓMENO')], name='fenomeno'))
at('reportes de hasta diecisiete horas de espera', I([(clock_big(760, 520, 1.3, 'DE ESPERA'), .05, 'pop'), (head_txt('HASTA 17 HORAS', 160, 110, '#d61f7f'), .3, 'focus')], extra=[ClockHands(760, 520, 1.3, 9)], name='17h'))
at('Una sola galleta costaba ochenta y nueve pesos', I([(cookie(760, 580, 1.7, 'rosa'), .05, 'popbob'), (tag_price(1380, 560, '$89'), .5, 'stamp')], head='UNA SOLA GALLETA', name='89'))
at('La caja de doce, ochocientos ochenta y cinco', I([(pink_box(760, 520, .55, 4), .05, 'pop'), (pink_box(760, 760, .55, 4, ('rosa', 'oscura', 'choco', 'blanca'), lid=False), .2, 'pop'), (tag_price(1520, 640, '$885'), .6, 'stamp')], head='CAJA DE 12', name='885'))
at('En la inauguración, Sóier Jémsli contó', PP('galleteria', keys=((0, dict(expr='happy', look=(.4, -.2))),), screen=[TAG('SAWYER HEMSLEY', 'COFUNDADOR')], name='sawyer', **SAWYER))
at('gente que llenaba coches de cajas rosas', E('calle', [P(560, 1.95, 975, keys=((0, dict(expr='happy', arm_l='hold', arm_r='hold')),), prop=box_closed(0, -210, .35), view='right', **FAN[1])],
                                              props=((car_side(1200, 930, 1.9, '#ffffff'), 0, 'fade'), (box_stack(1200, 760, 4, .55), .3, 'up'), (pill(1200, 300, 'TEXAS → MÉXICO', '#7b4dff', size=34), .6, 'pop')), name='coches'))
at('Lo llamaban en broma el cártel de las galletas', I([(car_side(760, 860, 1.6, '#1e1a2e'), .05, 'left'), (box_stack(760, 700, 4, .45), .2, 'up'), (cookie(1450, 600, 1.1, 'rosa'), .4, 'popbob')], head='“EL CÁRTEL DE LAS GALLETAS”', name='cartel'))
at('Así que mientras en Estados Unidos los franquiciados', PC('LA MISMA MARCA', ('MÉXICO', 'FILAS', 'DESDE LA MADRUGADA'), ('ESTADOS UNIDOS', 'PEOR MES', 'TIENDAS VACÍAS')))
at('Era la misma marca', G([(pink_box(560, 560, .4), .05, 'pop'), (marker('=', 960, 600, 140), .3, 'pop'), (pink_box(1360, 560, .4), .5, 'pop'), (marker('MISMA MARCA, OTRA HISTORIA', 960, 900, 70, '#d61f7f'), .8, 'wipe')], name='misma'))
at('Y eso explica mucho de cómo funciona', LY('focus', title='LA CLAVE'))
at('La novedad es su producto principal', I([(pink_box(960, 640, .8), .05, 'popbob'), (''.join(f'<path d="M{x},{y} l10,-26 l10,26 l26,10 l-26,10 l-10,26 l-10,-26 l-26,-10z" fill="#ffb830"/>' for x, y in ((420, 360), (1500, 330), (1560, 760), (380, 780))), .4, 'pop')], head='LA NOVEDAD', name='novedad'))
at('Cuando una ciudad nueva la descubre', US(dots=80, title='CIUDAD NUEVA = FILA NUEVA', dots_t=.1))
at('El problema empieza cuando la novedad se acaba', I([(pink_box(960, 640, .8), .05, 'fade'), (stamp3('SE ACABÓ', 960, 620, -8, size=130), .5, 'stamp')], name='se_acaba'))
at('Y en Estados Unidos, la novedad ya se había acabado', US(dots=60, title='ESTADOS UNIDOS · YA SIN NOVEDAD', closed=(('Alabama', .8), ('Kentucky', 1.1), ('Ohio', 1.4))))
at('La empresa anunció que habrá más tiendas', MX((('cdmx', 'MÁS TIENDAS EN CDMX', .4), ('nuevo_leon', 'MONTERREY', .9)), title='2026 – 2027'))
at('Y ya llegó a las aplicaciones de entrega', I([(phone(760, 560, 1.0, '<rect x="-136" y="-282" width="272" height="70" fill="#2ca58d"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff">A DOMICILIO</text>' + pink_box(0, -40, .2) + '<rect x="-116" y="170" width="232" height="56" rx="28" fill="#2ce5c3"/><text x="0" y="207" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#0b2a26">PEDIR</text>'), .05, 'up'),
                                                   (box_closed(1350, 640, .9), .5, 'left')], name='delivery'))
at('La caja rosa, pero sin fila', I([(pink_box(960, 600, .7), .05, 'popbob'), (stamp3('SIN FILA', 1400, 360, 8, size=80), .5, 'stamp')], name='sin_fila2'))
at('La pregunta para México', LD('¿Y MÉXICO?', 'focus', kicker='LA PREGUNTA'))
at('Qué pasa con la fila cuando ya todos', E('calle', [P(1250, 1.85, 975, keys=((0, dict(expr='neutral', arm_l='hold', arm_r='hold')),), prop=phone(0, -200, .14), view='left', **FAN[0])], props=((store(650, 850, 1.0), 0, 'fade'),), name='fila_mx2'))
at('Mientras tanto, en Estados Unidos, la sacudida', I([(hq(960, 1000, 1.0), .05, 'up')], extra=[Shake(crack(960, 560, .9), .4, 5, 9)], head='LA SACUDIDA', name='sacudida'))
at('En mayo de este año, los dos primos', E('oficina', [P(760, 2.0, 975, keys=((0, dict(expr='sad')),), view='right', **JASON), P(1160, 2.0, 975, keys=((0, dict(expr='sad')),), view='left', **SAWYER)],
                                              screen=[TAG('MAYO 2026', 'DEJAN EL DÍA A DÍA')], name='primos_salen'))
at('Después vinieron los despidos en la sede', E('oficina', [Actor(700 + i * 300, 975, 1.85, walk=(700 + i * 300, 1250 + i * 230, 1.0 + i * .3, 3.6 + i * .3), keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),), prop='<rect x="-40" y="-190" width="80" height="56" rx="6" fill="#c9a77a"/>', view='right', **EMPL[i % 3]) for i in range(3)], name='despidos'))
at('despidieron a casi todo el equipo', PN('EQUIPO DE APOYO A FRANQUICIADOS', '2', 'PERSONAS QUEDARON', '', 'FUENTE: RESTAURANT BUSINESS'))
at('Y después, Magáuan hizo algo', PP('oficina', keys=((0, dict(expr='sad', look=(0, .3))),), name='mcgowan', **JASON))
at('dijo que era su culpa', PQ('JASON MCGOWAN · ANTE SUS FRANQUICIADOS', 'ASUMIÓ LA CULPA', 'SEGÚN RESTAURANT BUSINESS'))
at('Y en Línkedin escribió', I([(person3(420, 1000, 2.3, expr='sad', **JASON), .05, 'up'), (post_card(1140, 560, 'Como líder, debí', 'anticiparlo antes.', 'Jason · en LinkedIn', 760, 1.35), .3, 'up')], head='SU MENSAJE', name='linkedin'))
at('Admitirlo tiene mérito', I([(bigcheck(960, 560, 160), .05, 'pop')], head='TIENE MÉRITO', name='merito'))
at('Pero una disculpa no paga la renta', I([(doc_card(620, 200, 680, 680, 'RENTA DEL LOCAL', (('Mes', 'Diciembre'), ('Estado', 'Pendiente'))), .05, 'up'), (stamp3('NO SE PAGA SOLA', 960, 700, -8, size=80), .6, 'stamp')], name='renta2'))
at('Para octubre, al menos cincuenta y siete', PN('A OCTUBRE DE 2026', '57', 'TIENDAS CERRADAS EN EL AÑO', '', 'FUENTE: RESTAURANT BUSINESS'))
at('y otras cincuenta y cinco estaban a la venta', I([(store_row(1000, 4, .62), .05, 'fade')] + [(sale_sign(260 + i * 470, 560), .3 + i * .2, 'stamp') for i in range(4)], head='55 A LA VENTA', name='a_la_venta'))
at('Un franquiciado de Kentáqui se declaró en quiebra', lambda a, b: (lambda sh: (sh.layers.append(LS(stamp3('QUIEBRA', 1250, 420, -10, size=90), 1.0, 'stamp')), sh)[1])(panel_us(a, b, (('Kentucky', .2),), title='KENTUCKY', cam=(1.6, 1.7, (.62, .5), (.63, .5)))))
at('Personas que pusieron hasta un millón', E('bodega', [P(960, 2.0, 975, keys=((0, dict(expr='sad', arm_l='hips', arm_r='hips')),), **DUENO)], screen=[TAG('HASTA $1 MILLÓN', 'DE SU PATRIMONIO')], cam=(1.0, 1.05, (.5, .5), (.53, .5)), name='patrimonio'))
at('Y a mediados de diciembre llegó el conteo', PN('DICIEMBRE 2026 · EL CONTEO', '-116', 'TIENDAS EN UN SOLO AÑO', '', 'FUENTE: FORTUNE', numcol='#ff9cc2'))
at('Hasta este mes, Crámbol seguía sin nuevo director', I([(chair(960, 860, 1.4), .05, 'up'), (qmark_big(1400, 560, 1.2), .5, 'pop')], head='SIN DIRECTOR GENERAL', name='silla'))
at('Y Crámbol no es la única', US((('New York', .2),), title='CHIP CITY · NUEVA YORK', cam=(1.7, 1.8, (.78, .32), (.79, .33))))
at('cerró las veintidós que le quedaban', PN('1 DE OCTUBRE DE 2026', '22', 'TIENDAS CERRADAS DE GOLPE', 'CHIP CITY', 'FUENTE: PRENSA DE NUEVA YORK'))
at('La fiebre de las galletas gigantes', I([(thermo(760, 600, 1.2, .15), .05, 'up'), (cookie(1350, 600, 1.3), .3, 'popbob')], head='LA FIEBRE SE ENFRÍA', name='fiebre'))
at('Pero no todos tenían mil tiendas', US(dots=200, title='CRUMBL · CERCA DE 1,000 TIENDAS', dots_t=.05))
at('Esa es la segunda lección', LD('LECCIÓN #2', 'focus', kicker='APUNTA'))
at('Cuando cobras sobre lo que se vende', G([(marker('COBRAS SOBRE', 560, 360, 60), .05, 'wipe'), (marker('LO QUE SE VENDE', 560, 460, 76, '#2ca58d'), .2, 'wipe'), (marker('NO SOBRE', 1360, 360, 60), .5, 'wipe'),
                                            (marker('LO QUE SE GANA', 1360, 460, 76, '#d61f7f'), .7, 'wipe'), (marker('→ EL RIESGO LO PONE OTRO', 960, 760, 72, '#7b4dff'), 1.1, 'wipe')], name='leccion2'))
at('Y cuando el riesgo lo pone otro', I([(dice(760, 560, 1.4, -12), .05, 'pop'), (dice(1160, 620, 1.2, 16), .3, 'pop')], head='ES FÁCIL APOSTAR DE MÁS', name='dados'))
at('Crámbol apostó a abrir una tienda por día', I([(dice(460, 560, .8, -10), .05, 'pop'), (store_row(1000, 3, .55).replace('translate(260', 'translate(860').replace('translate(730', 'translate(1230').replace('translate(1200', 'translate(1600'), .3, 'fade')], head='APOSTÓ: UNA TIENDA POR DÍA', name='aposto1'))
at('Apostó a las sodas sucias', I([(dice(460, 560, .8, 10), .05, 'pop'), (soda_cup(1150, 860, 1.0), .3, 'pop'), (soda_cup(1500, 860, .8, '#ff7a3d'), .5, 'pop')], head='APOSTÓ: SODAS SUCIAS', name='aposto2'))
at('Apostó a un equipo de cincuenta mil dólares', I([(dice(460, 560, .8, -6), .05, 'pop'), (soda_machine(1200, 900, .95), .3, 'up'), (tag_price(1550, 400, '$50 MIL', 6), .7, 'stamp')], head='APOSTÓ: $50 MIL POR TIENDA', name='aposto3'))
at('Y en cada apuesta, el dinero en juego', E('galleteria', [P(960, 2.0, 975, keys=((0, dict(expr='sad', arm_l='hold', arm_r='hold')),), prop='<g transform="translate(0,-200) scale(.6)">' + money_bag(0, 0, 1) + '</g>', **DUENA)],
                                             screen=[TAG('EL DINERO', 'ERA DE ALGUIEN MÁS')], name='ajeno'))
at('Ahora, aquí sería fácil decirte', LD('¿VA A DESAPARECER?', 'shock'))
at('Pero los números no dicen eso', I([(contract_doc(660, 200, 600, 680, 'LOS NÚMEROS', (('Tiendas', '~1,000'), ('Ventas', '$1,300 M'))), .05, 'up'), (xmark(1400, 340, 70), .6, 'stamp')], head='NO DICEN ESO', name='no_dicen'))
at('Crámbol todavía tiene cerca de mil tiendas', US(dots=200, title='TODAVÍA: CERCA DE 1,000 TIENDAS', dots_t=.05))
at('sus ventas totales superaron los mil trescientos', PN('2025 · VENTAS TOTALES', '$1,300 M', 'DÓLARES', '', 'FUENTE: TECHNOMIC', numcol='#7ff0d8'))
at('más de cuatro veces lo que vendió la siguiente', PB('VENTAS 2025 · CADENAS DE GALLETAS', [('CRUMBL', 1.0, '4X', '#a646ff', .1), ('LA SIGUIENTE', .24, '1X', '#5b5f6e', .6)], 'FUENTE: TECHNOMIC'))
at('A finales de ese año tenía más de doscientos contratos', I([(contract_doc(330 + i * 190, 270, 360, 470, '', (), rot=-6 + i * 2), .05 + i * .1, 'up') for i in range(6)] + [(tag_price(1480, 860, '+200'), .8, 'stamp')], head='CONTRATOS POR ABRIR', name='200'))
at('la empresa se valuó en casi dos mil millones', PN('VALUACIÓN 2025 · DEUDA INCLUIDA', '~$2,000 M', 'DÓLARES', '', 'FUENTE: BLOOMBERG'))
at('Incluso ahora, está probando un nuevo concepto', lambda a, b: (lambda sh: (sh.layers.append(LS(cake(1350, 760, .9), 1.0, 'popbob')), sh)[1])(panel_us(a, b, (('Ohio', .2),), title='OHIO · PASTELES', cam=(1.5, 1.6, (.6, .42), (.62, .43)))))
at('Crámbol no está muerta', I([(store(960, 1000, 1.2), .05, 'fade'), (bigcheck(1500, 360, 90), .5, 'stamp')], head='NO ESTÁ MUERTA', name='no_muerta'))
at('Lo que se le murió fue otra cosa', LY('focus', title='OTRA COSA'))
at('Se le murió la ilusión', I([(store(960, 1000, 1.1, lit=False), .05, 'fade')], head='LA ILUSIÓN', name='ilusion'))
at('Se le murió la confianza de cientos', E('calle', [P(400 + i * 280, 1.8, 975, keys=((0, dict(expr=('sad', 'angry', 'worried', 'sad', 'angry')[i], arm_l='cross', arm_r='cross')),), **(DUENA if i % 2 else DUENO)) for i in range(5)], screen=[TAG('CIENTOS DE DUEÑOS', 'SIN CONFIANZA')], name='confianza'))
at('y hoy ni siquiera pueden ver', I([(contract_doc(640, 200, 640, 640, 'GANANCIA PROMEDIO', (('2022', '$300 MIL'), ('2026', '———'))), .05, 'up')], extra=[mg.HandCircle(1150, 400, 220, 60, t_in=.6, seed=9, col=(149, 45, 255))], name='ni_siquiera'))
at('Y se le murió la novedad gratis', I([(phone_vid(760, 560, 1.0, pink_box(0, -40, .2), '0'), .05, 'up'), (stamp3('SIN NOVEDAD', 1360, 560, -8, size=90), .6, 'stamp')], name='novedad_gratis'))
at('y los dos primos que lo empezaron todo', E('calle', [Actor(700, 975, 1.95, walk=(700, 1350, .3, 3.6), keys=((0, dict(expr='sad')),), view='right', **JASON), Actor(980, 975, 1.95, walk=(980, 1650, .4, 3.8), keys=((0, dict(expr='sad')),), view='right', **SAWYER)],
                                                props=((store(500, 850, .8, lit=False), 0, 'fade'),), name='se_van'))
at('Ese es el karma de Crámbol', LD('EL KARMA', 'smug', kicker='SE LO BUSCÓ'))
at('Lo construyó semana por semana', I([(menu_board(760, 560, .9), .05, 'up'), (calendar(1500, 560, 'SEMANA', '∞', .9, ROSA_D), .4, 'popbob')], name='semana_x_semana'))
at('con cada tienda que abría sin preguntar', US(dots=200, title='SIN PREGUNTAR SI HABÍA CLIENTES', dots_t=.05))
at('y con cada dólar que subía a la central', lambda a, b: grid_shot(a, b, [(store(330, 1020, .42, lit=False), .05, 'up'), (store(760, 1020, .42, lit=False), .1, 'up'), (hq(1500, 1000, .9), .2, 'up')],
                                                                    [Flow([(330, 760), (900, 560), (1400, 420)], n=8, period=1.3, t_in=.2), Flow([(760, 760), (1100, 560), (1420, 440)], n=6, period=1.3, t_in=.5)], name='cada_dolar'))
at('Durante años, la caja rosa fue un buen negocio', I([(pink_box(960, 640, .8), .05, 'popbob'), (bigcheck(1520, 340, 80), .5, 'pop')], head='UN BUEN NEGOCIO', name='buen_negocio'))
at('quedó claro quién estaba protegido', PC('CUANDO DEJÓ DE SERLO', ('LA CENTRAL', '✓', 'PROTEGIDA'), ('LAS TIENDAS', '✗', 'PAGARON LA CUENTA')))
at('La central siguió cobrando', lambda a, b: grid_shot(a, b, [(hq(1350, 980, .95), .05, 'up'), (marker('SIGUIÓ COBRANDO', 700, 220, 90, '#2ca58d'), .2, 'wipe')], [Flow([(300, 800), (800, 650), (1220, 540)], n=8, period=1.4, t_in=.2)], name='siguio'))
at('fueron los que apagaron la luz', E('bodega', [Actor(900, 975, 2.0, walk=(900, 1600, .8, 3.8), keys=((0, dict(expr='sad')),), view='right', **DUENA)], name='apagan_luz'))
at('Esto fue Se Lo Buscaron', LD('SE LO BUSCARON', 'smug', kicker='ESTO FUE'))
at('Si esta historia te dejó pensando', with_btn(I([(pink_box(760, 540, .5), .05, 'pop'), (lupe(1400, 540, .8, 'wink', ang=-12), .4, 'popbob')], head='UNA MARCA CADA SEMANA', name='suscribete'), 'sub', .3))
at('ninguna empresa cae por casualidad', LD('NINGUNA CAE POR CASUALIDAD', 'focus', kicker='RECUERDA'))
at('Todas, de una forma u otra', endcard_dark)

S = sorted(B, key=lambda b: b[0])
S = [b for i, b in enumerate(S) if i + 1 == len(S) or S[i + 1][0] - b[0] > .3]
import dinamica as _DN
PUNCH_INS = [(1.04, 1.08, (.5, .52), (.5, .5)), (1.08, 1.05, (.48, .5), (.52, .5)), (1.06, 1.1, (.5, .5), (.5, .53)), (1.03, 1.08, (.52, .5), (.49, .51))]
PUNCH_ESC = [(1.12, 1.17, (.44, .55), (.46, .55)), (1.18, 1.14, (.58, .52), (.56, .53)), (1.08, 1.12, (.5, .5), (.5, .52)),
             (1.2, 1.24, (.5, .58), (.5, .57)), (1.15, 1.1, (.4, .53), (.42, .53)), (1.18, 1.22, (.6, .5), (.58, .51))]
def split(shots, maxd=2.9, target=2.15):
    """Como dinamica.split_fast, pero con reencuadres suaves que nunca cortan títulos ni objetos."""
    import math
    from engine import ease
    out = []; k = 0; j = 0
    for s_ in shots:
        d = s_.t1 - s_.t0
        if d <= maxd or getattr(s_, 'nosplit', False):
            out.append(s_); continue
        n = int(math.ceil(d / target)); step = d / n; s_.t1_full = s_.t1
        kind = getattr(s_, 'kind', '')
        cams = _DN.PUNCH_PANEL if kind == 'panel' else PUNCH_INS if kind in ('papel', 'inserto') else PUNCH_ESC
        z0, z1, c0, c1 = s_.cam; p = ease(step / d)
        prev = (z0 + (z1 - z0) * p, (c0[0] + (c1[0] - c0[0]) * p, c0[1] + (c1[1] - c0[1]) * p))
        for i in range(n):
            a, b = s_.t0 + i * step, s_.t0 + (i + 1) * step
            if i == 0: sub = _DN.SubT(s_, a, b, s_.cam, cont=True); sub.flash = s_.flash
            else:
                cam = cams[k % len(cams)]; k += 1; j += 1
                tr = _DN.SUB_TR[j % len(_DN.SUB_TR)] if j % 4 == 0 else None
                sub = _DN.SubT(s_, a, b, cam, tr=tr, prev=prev); sub.trans = tr.__name__ if tr else 'move'
                prev = (cam[1], cam[3])
            out.append(sub)
    return out

class _Dummy:
    def __init__(self, t0, t1, kind, name):
        self.t0, self.t1, self.kind, self.name = t0, t1, kind, name
        self.layers, self.screen, self.cam, self.flash, self.hud, self.nosplit = [], [], (1, 1, (.5, .5), (.5, .5)), False, {}, False

def build():
    import os, json
    rg = os.environ.get('RANGE'); kc = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'crumbl_kinds.json')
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
    from tiempos_crumbl import ST, TS
    ns, nk = dinamizar(shots, list(zip(TS, ST)))
    import marca_crumbl as MC
    from tiempos_crumbl import TT
    starts = []; tf = 0.0
    for n, (ph, tit) in enumerate(MC.CAPS, 1):
        tf = TT(ph, tf); starts.append((tf - .12, n, tit))
    # el capítulo empieza en el plano anclado a esa frase
    st2 = []
    for t, n, tit in starts:
        sh0 = min((x for x in shots), key=lambda x: abs(x.t0 - t)); st2.append((sh0.t0, n, tit))
    MC.brand(shots, st2)
    MC.declutter(shots)
    print('dinamismo: stickers', ns, 'palabras', nk)
    return shots

if __name__ == '__main__':
    import time; t = time.time(); sh = build()
    d = [s.t1 - s.t0 for s in sh]
    print(len(sh), 'planos', round(time.time() - t, 1), 's; dur media', round(sum(d) / len(d), 2), 'min', round(min(d), 2), 'max', round(max(d), 2), 'END', END)
    for s in sh:
        if s.t1 - s.t0 < .9 or s.t1 - s.t0 > 12: print('  revisar', s.name, round(s.t0, 1), round(s.t1 - s.t0, 2))

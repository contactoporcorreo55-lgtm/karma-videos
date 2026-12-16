# Guion de planos — Se Lo Buscaron · PRUEBA 3 (formato C "documental ilustrado") · Kavak (1:46).
# Mezcla: escenas de personajes de día (lo que antes eran clips) + paneles de datos oscuros estilo del canal + hoja de expediente.
import shotlist_prueba2_dia as D
from paneles import *
from shotlist_prueba2_dia import P, PROTA, VEND, CLI1, CLI2, CLI3, END, btn_layer
from humano3 import person3

ACC = '#a646ff'          # acento del video (base del canal)
S2 = dict(D.S)

def lupe_dark(t0, t1, title='', expr='shock'):
    items = []
    if title: items.append((title_box(960, 140, title, 'LO MÁS CURIOSO', ACC, 46), 0, 'pop'))
    items.append((lupe(960, 620, 1.1, expr, ang=-12), .2, 'popbob'))
    sh = panel_shot(t0, t1, items, name='lupe'); sh.layers.insert(0, mg.Rays(960, 620, t_in=.05, amt=.3, r=1000)); return sh

def endcard_dark(t0, t1):
    sh = panel_quote(t0, t1, 'CIERRE', 'TODAS, DE UNA FORMA U OTRA…', '…SE LO BUSCARON.')
    sh.screen.append(btn_layer('sub', 1.6)); return sh

S = dict(S2)
S.update({
    10.9: lambda a, b: paper_shot(a, b, serif_lines=(('Según una investigación…', 640, 300, 84, .1),),
                                  items=((pill(640, 380, 'FUENTE: EL CEO · 2026', '#5b2bb5', size=22), .6, 'pop'),),
                                  polaroids=(Polaroid('ventanilla', person3(960, 1000, 2.0, view='back', **CLI1) + person3(1300, 1000, 2.0, view='back', **CLI3), 1330, 520, 620, 4, .4),),
                                  name='investigacion'),
    36.7: lambda a, b: panel_list(a, b, 'LA PROMESA', 'COMPRAR UN AUTO SIN…', ['COYOTES', 'REGATEOS', 'SORPRESAS'], hl=-1, times=[.05, 1.1, 2.1], cross=True),
    42.1: lambda a, b: panel_map_mx(a, b, 'PRIMER UNICORNIO · 2020'),
    46.0: lambda a, b: panel_number(a, b, 'VALOR MÁXIMO', '$8,700', 'MILLONES DE DÓLARES', 'EL UNICORNIO MÁS VALIOSO', 'FUENTE: BLOOMBERG LÍNEA, 2022'),
    50.0: lambda a, b: panel_line(a, b, 'ANTES DE LA CAÍDA', 'LA EMPRESA CRECÍA…', [.05, .2, .35, .62, .92], '#2ce5c3'),
    52.7: lambda a, b: panel_line(a, b, 'AL MISMO TIEMPO', '…Y LAS QUEJAS TAMBIÉN', [.05, .15, .42, .72, .98], '#ff2d95'),
    55.1: lambda a, b: panel_number(a, b, 'QUEJAS ANTE PROFECO · 2022', '+65 %', 'CONTRA EL AÑO ANTERIOR', '', 'FUENTE: EXPANSIÓN / EL CEO, 2022', numcol='#ff7cc0'),
    69.4: lambda a, b: paper_shot(a, b, serif_lines=(('Y para 2026…', 960, 330, 120, .1),),
                                  items=((pill(960, 420, 'TODAVÍA PEOR', '#d61f7f', size=30), .7, 'stamp'),),
                                  polaroids=(Polaroid('calle', person3(700, 1000, 2.2, expr='shock', arm_l='up', arm_r='up', **PROTA), 960, 720, 520, -3, .9),), name='2026'),
    79.3: lambda a, b: panel_list(a, b, 'AMÉRICA RETAIL · 2026', 'LISTA DE INCONFORMIDADES', ['KAVAK', '—', '—', '—'], hl=0, source='FUENTE: AMÉRICA RETAIL, 2026'),
    85.7: lambda a, b: lupe_dark(a, b, 'Y AUN ASÍ…'),
    88.5: lambda a, b: paper_shot(a, b, serif_lines=(('Febrero, 2026.', 960, 470, 130, .1),), name='febrero'),
    90.2: lambda a, b: panel_number(a, b, 'NUEVA INVERSIÓN · 2026', '$300', 'MILLONES DE DÓLARES MÁS', '', 'FUENTE: EL CEO, 2026', numcol='#7ff0d8'),
    94.3: lambda a, b: panel_compare(a, b, 'DE PROMETER CONFIANZA A PERDERLA', ('LA PROMESA', 'CONFIANZA', 'PRIMER UNICORNIO · 2020'), ('LA REALIDAD', 'QUEJAS', 'INCONFORMIDADES · 2026'), '¿CÓMO PASÓ?'),
    102.7: endcard_dark,
})
S = sorted(S.items())

def build():
    shots = []
    for i, (t0, fn) in enumerate(S):
        t1 = S[i + 1][0] if i + 1 < len(S) else END
        sh = fn(round(t0, 3), round(t1, 3)); sh.name = sh.name or f'p{i:02d}'
        sh.layers = [L_ for L_ in sh.layers if not (isinstance(L_, Layer) and L_.tile is None)]
        shots.append(sh)
    # corte seco entre escenas; transición animada al entrar/salir de un panel oscuro (barrido, zoom, falla) — como el formato anterior
    TR = [mg.tr_whip, mg.tr_zoom, mg.tr_glitch]; k = 0
    for prev, sh in zip(shots, shots[1:]):
        if getattr(prev, 'kind', '') != getattr(sh, 'kind', '') and ('panel' in (prev.kind, sh.kind)):
            fn = TR[k % 3]; k += 1
            tr = Fn(lambda fr, lt, d, fn=fn: fn(fr, lt), world=False); tr.trans = fn.__name__; sh.screen.append(tr)
        if sh.kind == 'panel' and sh.t1 - sh.t0 > 4.6: sh.nosplit = False
    return shots

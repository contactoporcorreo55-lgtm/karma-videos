# Prueba de estilo v2 (no es un video): 12 planos con las piezas nuevas, contenido de Prime.
from piezas_crumbl import *
import motion2 as M2
from motion2 import UV, AMB, MAG, AQUA
import mg, dinamica as DN
def tag_price(x, y, txt, rot=-8, col='#ff2d95'):
    w = len(txt) * 44 + 80
    return f'<g transform="rotate({rot} {x} {y})"><path d="M{x-w/2},{y-60} H{x+w/2} V{y+60} H{x-w/2} L{x-w/2-50},{y}Z" fill="{col}"/><circle cx="{x-w/2-14}" cy="{y}" r="12" fill="#fff"/><text x="{x+10}" y="{y+28}" text-anchor="middle" font-family="SLB Display" font-size="84" fill="#fff">{txt}</text></g>'

D = 2.4
def seq():
    P = []
    P.append(lambda a, b: M2.slam(a, b, 'SE PUSO DE MODA', 'ODIAR A UNA BEBIDA', tag_l='PRIME', tag_r='2026'))
    def s2(a, b):
        sh = M2.neon(a, b, 'NO ES UN CELULAR…', [('phone', 'CELULAR', True, .2), ('shoe', 'TENIS', True, .6), ('game', 'VIDEOJUEGO', True, 1.0)], tag_l='NIÑOS')
        return sh
    P.append(s2)
    P.append(lambda a, b: M2.neon(a, b, 'ES UNA BEBIDA', [('bottle', 'AZUL', False, .1), ('bottle', 'ROJA', False, .3), ('bottle', 'AMARILLA', False, .5)], tag_l='BOTELLA', tag_r='HIDRATACIÓN'))
    P.append(lambda a, b: M2.stage(a, b, 'DOS YOUTUBERS', 'DE LOS MÁS GRANDES DEL MUNDO', cards=((380, 470, 'ESTADOS UNIDOS', 'YOUTUBER 1', 'Logan Paul', '#5aa9e6'), (1540, 470, 'REINO UNIDO', 'YOUTUBER 2', 'KSI', MAG)), tag_l='SOCIOS'))
    def s5(a, b):
        sh = panel_number(a, b, 'VENTAS 2023', '$1,200 M', 'DÓLARES EN UN AÑO', '', 'FUENTE: PRENSA FINANCIERA', numcol='#ffe9c2')
        sh.layers.append(LS(M2.brackets(960, 520, 900, 300, '#ffb830'), .2, 'pop'))
        sh.layers.append(LS(M2.tape('en un solo año', 1440, 300, 7), .9, 'stamp'))
        sh.layers.append(LS(money_bag(1520, 820, .8), .6, 'popbob'))
        sh.screen += M2.tags('MARCA', 'DÓLARES'); return sh
    P.append(s5)
    P.append(lambda a, b: M2.slam(a, b, 'DECEPCIÓN.', '', col='#ffd3e4', glowcol=MAG, tag_l='LA REALIDAD'))
    def s7(a, b):
        sh = M2.stage(a, b, '¿Y HOY?', 'EL HYPE SE ACABÓ', mascot=False, cones=(960,), tag_l='VENTAS')
        f = PF('VENTAS', '2023', '-76 %', pts=(.2, .5, .95, .7, .4, .18, .08))(a, b)
        sh.layers += [L for L in f.layers if type(L).__name__ in ('Fn',)]
        return sh
    P.append(lambda a, b: panel_fall(a, b, 'VENTAS MUNDIALES', 'EL PICO', '-76 %', pts=(.2, .5, .95, .7, .4, .18, .08), source='FUENTE: REPORTES 2025'))
    def s8(a, b):
        sh = M2.stage(a, b, '“MASIVO, MASIVO, MASIVO”', 'LO QUE DIJO DE SU ERROR', expr='shock', tag_l='ERROR', tag_r='MILLONES',
                      items=M2.echo('MASIVO', ((380, 420, -8), (1540, 470, 6), (420, 760, 4))))
        sh.layers.append(M2.ThinkLines(960, 700, .3)); return sh
    P.append(s8)
    def s9(a, b):
        sh = inserto(a, b, [(head_txt('31 PENIQUES'), .05, 'focus'), (M2.line_icon('bottle', 760, 600, 2.2, '#1e1a2e'), .1, 'pop'), (tag_price(1300, 560, '£0.31'), .5, 'stamp'),
                            (M2.tape('en el súper', 1300, 780, -5), .9, 'stamp')], name='peniques')
        sh.screen += M2.tags('REINO UNIDO', 'OFERTA'); return sh
    P.append(s9)
    def s10(a, b):
        sh = paper_shot(a, b, serif_lines=(('La demanda', 960, 250, 90, .1),), items=((stamp3('68 MILLONES', 1250, 700, -8, size=90), .8, 'stamp'), (M2.line_icon('law', 1450, 480, 1.4, '#1e1a2e'), .3, 'pop'), (M2.line_icon('store', 470, 520, 1.4, '#1e1a2e'), .2, 'pop')), name='demanda')
        sh.screen += M2.tags('ESTADOS UNIDOS', 'EMBOTELLADORA'); return sh
    P.append(s10)
    P.append(lambda a, b: M2.slam(a, b, 'SE LO BUSCARON', 'NINGUNA EMPRESA CAE POR CASUALIDAD', col='#f5eeff', glowcol=UV if False else '#a646ff'))
    return P

S = [(k * D, f) for k, f in enumerate(seq())]
END = len(S) * D
TRS = [M2.tr_slash, M2.tr_smoke, DN.tr_push, M2.tr_bars_glitch, mg.tr_whip, M2.tr_slash, DN.tr_flash, M2.tr_smoke, mg.tr_glitch, M2.tr_slash, DN.tr_spin, M2.tr_slash]
import marca_crumbl as MC
MC.BUG_POS = 'br'
def build():
    shots = []
    for i, (t0, f) in enumerate(S):
        sh = f(t0, t0 + D); shots.append(sh)
        if i: sh.screen.append(DN.Tr(TRS[i % len(TRS)]))
        sh.screen.insert(0, DN.Particles(getattr(sh, 'kind', '') == 'panel', seed=i))
        sh.screen.append(MC.BrandBug())
    return shots
split = lambda s: s

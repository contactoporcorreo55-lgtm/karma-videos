# Guion de planos — Se Lo Buscaron · "Prime está pagando las consecuencias (y Logan Paul también)" · estilo v2 (dopamínico).
# 100 % animación propia. Cada plano: elemento central + etiquetas de tema + nota/cinta o corchetes; cambio cada 1.5–2 s al inicio.
from piezas_prime import *
from tiempos_prime import T, END, TT
import motion2 as M2
from motion2 import UV, AMB, MAG, AQUA
import mg
import dinamica as DN
import marca_crumbl as MC
MC.BUG_POS = 'br'

# ------------------------------------------------------------------ dinamismo de este video
DN.S['botella'] = f'<g {DN.OUT}>' + bottle(0, 0, .45, AZUL) + '</g>'
DN.S['lata'] = f'<g {DN.OUT}>' + can(0, 0, .5) + '</g>'
DN.S['play'] = phone(0, 0, .32, '<rect x="-136" y="-282" width="272" height="564" rx="30" fill="#a646ff"/><path d="M-50,-80 L80,0 L-50,80Z" fill="#ffffff"/>')
DN.KEYS = [
 (r'karma', 'karma'), (r'botella|botellas|bebida|bebidas|prime|praim', 'botella'), (r'lata|cafeina|energi', 'lata'),
 (r'demanda|demando|demandada|juez|juicio|acusado|difamacion|abogados', 'sirena'), (r'dolar|dolares|millones|pesos|libras|peniques|dinero|ventas|vendieron', 'dinero'),
 (r'cayeron|caida|desplomo|abajo|quiebra|perdiendo|perdieron', 'baja'), (r'sube|crec|superar|record|cima', 'sube'),
 (r'video|videos|transmision|internet|redes|podcast|podcas|estrimer|estrimers|youtubers', 'play'), (r'odiar|odio|villano|pelea|peleando|golpes|reto', 'enojo'),
 (r'culpa|culpables|culpo|error|problema|mintio|falso|veneno', 'alerta'), (r'nunca|cero|nadie|ninguno|sin', 'x'),
 (r'mexico|inglaterra|australia|canada|kentaqui|latinos|latinoamerica', 'mundo'), (r'niños|ninos|escuelas|papas|alumnos|fila|filas|gente', 'gente'),
 (r'enero|julio|agosto|marzo|junio|octubre|septiembre|meses|ano|años|dias', 'reloj'), (r'contrato|documentos|cuentas|etiqueta|demanda', 'doc'),
]
DN.KINETIC = {'karma': 'KARMA', 'culpables': 'CULPABLES', 'veredicto': 'VEREDICTO', 'agua': 'AGUA', 'atencion': 'ATENCIÓN', 'silencio': 'SILENCIO', 'odiar': 'ODIAR'}
DN.ONCE = {'veredicto', 'atencion', 'culpables'}

CAPS = [('Enero de dos mil veintidós', 'EL ORIGEN'), ('Primer acusado', 'ACUSADO 1 · EL SENADOR'), ('Segundo acusado', 'ACUSADO 2 · EL BOXEADOR'),
        ('Tercer acusado', 'ACUSADO 3 · MESSI'), ('Cuarto acusado', 'ACUSADO 4 · LAS REFRESQUERAS'), ('Volvamos a la botella', 'LA GENTE QUE LA PROBÓ'),
        ('Y aquí es donde esta historia cruza la frontera', 'MÉXICO'), ('Y ahora sí. Quinto acusado', 'ACUSADO 5 · LOS SOCIOS'),
        ('Así que hagamos el recuento', 'EL VEREDICTO'), ('Y aquí está el karma', 'EL KARMA')]

# ------------------------------------------------------------------ envoltura v2: etiquetas + nota de cinta + corchetes
def X(fn, tl='', tr='', note=None, nt=.9, br=None):
    def f(a, b):
        sh = fn(a, b)
        sh.screen += M2.tags(tl, tr)
        if note: sh.layers.append(LS(M2.tape(*note), nt, 'stamp'))
        if br: sh.layers.append(LS(M2.brackets(*br), .2, 'pop'))
        return sh
    return f

def SL(*a, **k): return lambda t0, t1: M2.slam(t0, t1, *a, **k)
def ST(*a, **k): return lambda t0, t1: M2.stage(t0, t1, *a, **k)
def NE(*a, **k): return lambda t0, t1: M2.neon(t0, t1, *a, **k)
def WP(*a, **k): return lambda t0, t1: world_panel(t0, t1, *a, **k)
def card(cx, cy, lab, val, sub='', col=UV): return (cx, cy, lab, val, sub, col)

def think_stage(title, sub='', expr='shock', words=None, tl='', tr=''):
    def f(a, b):
        it = M2.echo(*words) if words else ()
        sh = M2.stage(a, b, title, sub, expr={'think': 'focus', 'angry': 'shock', 'sad': 'shock', 'happy': 'smug'}.get(expr, expr), items=it, tag_l=tl, tag_r=tr)
        sh.layers.append(M2.ThinkLines(960, 720, .3)); return sh
    return f

def cam_for(t): return CAMS3[int(round(t * 10)) % len(CAMS3)]
def E2(bg, actors=(), props=(), screen=(), name='', over=(), tl='', tr='', note=None):
    def f(a, b):
        sh = escena(a, b, bg, actors, over=over, screen=screen, cam=cam_for(a), name=name, props=props)
        sh.screen += M2.tags(tl, tr)
        if note: sh.layers.append(LS(M2.tape(*note), .9, 'stamp'))
        return sh
    return f

def logan_ksi(expr_l='happy', expr_k='happy', arm_l='point', arm_k='hips'):
    return [P(720, 2.0, 975, keys=((0, dict(expr=expr_l, arm_r=arm_l)),), view='right', **LOGAN), P(1200, 2.0, 975, keys=((0, dict(expr=expr_k, arm_l=arm_k)),), view='left', **KSI)]

def verdict(title, line, tl):
    return X(lambda a, b: panel_quote(a, b, 'VEREDICTO', title, line), tl=tl, tr='VEREDICTO')

# ------------------------------------------------------------------ PLANOS
B = []
def at(phrase, fn, dt=-.12):
    B.append((max(0.0, T(phrase) + dt) if B else 0.0, fn))

# — GANCHO (cambio cada ~1.5 s) —
at('Se puso de moda odiar a Práim', SL('SE PUSO DE MODA', 'ODIAR A PRIME', tag_l='PRIME', tag_r='2026'))
at('Esa frase no la dijo un crítico', X(I([(bottle(960, 620, 1.3, AZUL), .05, 'popbob'), (xmark(1350, 330, 80), .5, 'stamp'), (mic(560, 760, .9), .3, 'pop')], head='NO LO DIJO UN CRÍTICO'), 'LA FRASE', 'QUIÉN'))
at('La dijo Lógan Pol, el dueño de la marca', X(E2('podcast', [P(960, 2.1, 975, keys=((0, dict(expr='smug', arm_r='point')),), **LOGAN)], props=((mic(620, 900, .9), .2, 'pop'), (headphones(1330, 640, .7, AZUL), .4, 'pop')), screen=[TAG('LOGAN PAUL', 'DUEÑO DE PRIME')]), 'PÓDCAST', 'SEPTIEMBRE 2026'))
at('Le preguntaron por qué todo el mundo dice', X(I([(bubble(960, 330, '¿PRIME ESTÁ MUERTA?', size=56), .05, 'pop'), (bottle(960, 760, .9, ROJA, rot=-20), .4, 'up')]), 'LA PREGUNTA', note=('todo el mundo lo dice', 1450, 860, 6)))
at('Y él respondió que no era cierto', X(I([(bubble(760, 360, 'NO ES CIERTO', col='#ffe066', size=56), .05, 'pop'), (money_bag(1350, 640, 1.2), .4, 'popbob'), (qmark_big(1350, 440, .8), .7, 'pop')], head='“TE SORPRENDERÍAS”'), 'SU RESPUESTA', 'VENTAS'))
at('Y que el problema era que en internet', SL('ODIARLA', 'SE VOLVIÓ POPULAR', col='#ffd3e4', glowcol=MAG, tag_l='INTERNET'))
at('En esa misma entrevista dijo algo más', X(think_stage('ALGO MÁS', 'EN LA MISMA ENTREVISTA', 'think'), 'PÓDCAST', 'OJO'))
at('Que no vender una parte de la empresa', X(PN('NO VENDER EN LA CIMA', '$100 M', 'DÓLARES QUE PERDIÓ, SEGÚN ÉL', '', 'FUENTE: ENTREVISTA, SEPTIEMBRE 2026', numcol='#ffe9c2'), 'ERROR', 'MILLONES', br=(960, 520, 980, 320, AMB)))
at('Y que esa decisión no fue suya', X(E2('oficina', [P(700, 2.0, 975, keys=((0, dict(expr='angry', arm_r='point')),), view='right', **LOGAN)] + [P(1150 + i * 260, 1.9, 975, keys=((0, dict(expr='neutral', arm_l='cross', arm_r='cross')),), view='left', **EJEC) for i in range(2)]), 'LA CULPA', 'SUS SOCIOS', note=('“no fue mía”', 700, 300, -6)))
at('Primero internet', NE('PRIMERO INTERNET', [('phone', 'INTERNET', False, .1)], tag_l='CULPABLE 1'))
at('Luego los socios', NE('LUEGO LOS SOCIOS', [('phone', 'INTERNET', True, .0), ('people', 'SOCIOS', False, .15)], tag_l='CULPABLE 2'))
at('Y antes de ellos, un senador', NE('Y ANTES…', [('law', 'SENADOR', False, .1), ('warning', 'BOXEADOR', False, .4), ('cookie', 'FUTBOLISTA', False, .75), ('bottle', 'REFRESQUERAS', False, 1.1)], tag_l='MÁS CULPABLES'))
at('Lógan Pol tiene una lista de culpables', X(I([(culpables(260, 170, 860), .05, 'up'),
                                                (person3(1560, 1000, 2.0, expr='smug', arm_r='point', view='left', **LOGAN), .3, 'pop')]), 'LA LISTA', 'LOGAN PAUL'))
at('Y hoy vamos a revisarla, uno por uno', X(ST('UNO POR UNO', 'CON PRUEBAS', expr='focus', cards=(card(330, 520, 'ACUSADOS', '5', '', MAG), card(1590, 520, 'PRUEBAS', '✓', '', AQUA))), 'EXPEDIENTE'))
at('Porque en esa lista falta un nombre', X(I([(culpables(240, 130, 860, unknown=True), .05, 'fade'),
                                              (qmark_big(1520, 760, 1.8, MAG), .4, 'pop')]), 'FALTA UN NOMBRE', note=('¿quién?', 1450, 300, 8)))
at('Y al final del video vas a entender', X(SL('EL ÚNICO', 'QUE EXPLICA TODO', col='#ffe9c2'), 'AL FINAL'))
at('Pero para juzgar a los culpables', X(I([(gavel(760, 640, 1.2), .05, 'pop'), (bottle(1300, 620, 1.0, AZUL), .3, 'popbob')], head='PRIMERO: QUÉ PERDIERON'), 'JUICIO'))
at('Y lo que perdieron fue enorme', SL('ENORME', 'LO QUE PERDIERON', col='#ffd3e4', glowcol=MAG))
at('Porque esta no es la historia de una bebida', X(I([(bottle(760, 620, 1.2, ROJA), .05, 'pop'), (xmark(1000, 330, 70), .5, 'stamp'), (head_txt('NO ES UNA BEBIDA MÁS', 170, 92), .1, 'focus')]), 'LA HISTORIA'))
at('Es la historia de una marca que tuvo todo', X(ST('LA SIGUIENTE GATORADE', 'TUVO TODO PARA SERLO', expr='smug', cards=(card(330, 520, 'OBJETIVO', 'N.º 1', 'bebidas deportivas', AMB), card(1590, 520, 'RESULTADO', '?', '', MAG))), 'META', 'GATORADE'))
at('y que se gastó su mejor momento peleando', X(E2('ring', [P(720, 2.0, 975, keys=((0, dict(expr='angry', arm_r='front', arm_l='front')),), view='right', **LOGAN), P(1200, 2.0, 975, keys=((0, dict(expr='angry', arm_l='front')),), view='left', **BOXEADOR)]), 'PELEAS', 'EN INTERNET'))
# — EL ORIGEN —
at('Enero de dos mil veintidós', X(I([(calendar(620, 560, 'ENERO', '2022', 1.3, UV), .05, 'up'), (bottles_row(640, .7, ('azul', 'roja', 'amarilla'), x0=1150, gap=230), .4, 'pop')]), 'EL INICIO', 'ENERO 2022'))
at('Dos youtubers que se habían agarrado a golpes', X(E2('ring', logan_ksi('angry', 'angry', 'front', 'front'), props=((gloves(960, 380, .8), .5, 'popbob'),)), 'RING', '2 PELEAS'))
at('Lógan Pol y Kei Es Ai, aparecen juntos', X(ST('LOGAN PAUL Y KSI', 'EN VIVO', expr='shock', cards=(card(340, 520, 'ESTADOS UNIDOS', 'LOGAN', 'youtuber', AZUL), card(1580, 520, 'REINO UNIDO', 'KSI', 'youtuber', ROJA))), 'TRANSMISIÓN', 'EN VIVO'))
at('Ya no son enemigos', X(E2('oficina', logan_ksi('happy', 'happy', 'front', 'front'), props=((stamp3('SOCIOS', 960, 300, -6, size=110, col='#2ca58d'), .6, 'stamp'),)), 'ENEMIGOS', 'SOCIOS'))
at('Y presentan una bebida deportiva de colores chillones', lambda a, b: (lambda sh: (sh.screen.extend(M2.tags('NUEVA BEBIDA', 'COLORES')), sh)[1])(
    M2.neon(a, b, 'PRIME', [('bottle', 'AZUL', False, .1), ('bottle', 'ROJA', False, .3), ('bottle', 'AMARILLA', False, .5), ('bottle', 'MORADA', False, .7)])))
at('Lo que vino después fue una locura', SL('UNA LOCURA', 'LO QUE VINO DESPUÉS', tag_l='2022'))
at('Botellas que se agotaban en minutos', X(I([(fridge(760, 960, 1.0, ('azul',)), .05, 'up'), (stamp3('AGOTADO', 760, 560, -10, size=110), .6, 'stamp'), (clock_big(1450, 480, .7, 'MINUTOS'), .3, 'pop')], extra=[ClockHands(1450, 480, .7, 12)]), 'AGOTADO', 'EN MINUTOS'))
at('Niños formados afuera de supermercados en Inglaterra', X(E2('super', [P(380 + i * 280, 1.6, 975, keys=((0, dict(expr='happy', arm_r='hold' if i % 2 else 'down')),), view='left', **NINOS[i]) for i in range(5)]), 'INGLATERRA', 'FILAS DE NIÑOS'))
at('Reventa en las escuelas', X(I([(bottle(700, 620, 1.0, AMAR), .05, 'pop'), (tag_price(1300, 520, '£20'), .4, 'stamp'), (person3(1350, 1000, 1.6, expr='smug', **NINOS[3]), .3, 'pop')], head='REVENTA EN LA ESCUELA'), 'ESCUELAS', 'REVENTA'))
at('Según el despacho de abogados', X(PN('PRIMER AÑO', '+$250 M', 'DÓLARES EN TIENDAS', '', 'FUENTE: DESPACHO DE ABOGADOS (DEMANDA)', numcol='#7ff0d8'), 'VENTAS', 'AÑO 1', br=(960, 520, 980, 320, AQUA)))
at('Y según contó el propio Lógan en una entrevista de radio', X(I([(mic(700, 760, 1.2), .05, 'up'), (bubble(1250, 380, '“45 MILLONES”', size=56), .4, 'pop'), (calendar(1300, 720, 'ENERO', '2023', .7, UV), .6, 'pop')]), 'RADIO', 'AUSTRALIA'))
at('cuarenta y cinco millones de dólares. En un mes', X(PN('SOLO EN ENERO DE 2023', '$45 M', 'DÓLARES EN UN MES', '', 'FUENTE: ENTREVISTA DE RADIO', numcol='#7ff0d8'), 'UN SOLO MES', br=(960, 520, 980, 320, AQUA), note=('en un mes', 1430, 320, 8)))
at('Y los dos fundadores no se medían al hablar', X(E2('podcast', logan_ksi('smug', 'happy', 'point', 'up')), 'LOS FUNDADORES', 'PROMESAS'))
at('Kei Es Ai calculó que la marca valdría', X(PN('LA PREDICCIÓN DE KSI', '$1,000 M', 'DE VALOR EN UN AÑO', '', 'FUENTE: ENTREVISTA DE RADIO', numcol='#ffe9c2'), 'KSI', 'PREDICCIÓN'))
at('Lógan bromeó con que a lo mejor terminarían comprando', X(I([(bottle(620, 620, 1.1, AZUL), .05, 'pop'), ('<text x="960" y="660" text-anchor="middle" font-family="SLB Display" font-size="160" fill="#1e1a2e">→</text>', .3, 'pop'), (bottle(1300, 620, 1.1, '#d61f2e', 'REFRESCO'), .5, 'pop')], head='“COMPRAR COCA-COLA”'), 'BROMA', 'LOGAN'))
at('Y en una transmisión, los dos dijeron que se retirarían', X(E2('podcast', logan_ksi('happy', 'happy', 'up', 'up'), props=((bubble(960, 300, 'NOS RETIRAMOS AL LLEGAR A $1,000 M', size=40), .4, 'pop'),)), 'EL PLAN', 'RETIRO'))
at('Ese era el plan. Un solo paso', SL('LLEGAR A LA B', 'UN SOLO PASO', col='#ffe9c2', tag_l='EL PLAN', tag_r='$1,000 M'))
at('Y durante unos meses, pareció que iban a lograrlo', X(PB('VENTAS ANUALES (CAMINO)', [('2022', .25, '$250 M', UV, .1), ('2023', 1.0, '+$1,000 M', '#2ce5c3', .6)], 'FUENTE: BLOOMBERG'), 'BLOOMBERG', '2023'))
at('Su empresa matriz presumía que en Wálmart', X(I([(bottle(620, 620, 1.1, AZUL), .05, 'pop'), ('<text x="960" y="660" text-anchor="middle" font-family="SLB Display" font-size="140" fill="#2ca58d">&gt;</text>', .3, 'pop'), (bottle(1300, 620, 1.1, '#ff8a2e', 'DEPORTIVA'), .5, 'pop')], head='VENDÍA MÁS QUE GATORADE'), 'WALMART', 'SEGÚN LA EMPRESA'))
at('Y la marca firmó patrocinios con el Arsenal', X(NE('PATROCINIOS', [('cookie', 'ARSENAL', False, .1), ('cookie', 'BARCELONA', False, .4), ('warning', 'UFC', False, .7), ('cookie', 'DODGERS', False, 1.0)], items=[(ball(560, 900, .6), .2, 'popbob')]), 'DEPORTES', 'ESTADIOS'))
at('Por cierto, en aquella entrevista de radio', X(I([(mic(700, 760, 1.2), .05, 'up'), (docb(1100, 200, 560, 620, 'MERCADOTECNIA', (('Presupuesto', '$0'),)), .3, 'up')]), 'POR CIERTO', 'RADIO'))
at('Cero. Mientras su logo aparecía en estadios', X(ST('$0', 'PRESUPUESTO DE MERCADOTECNIA', mascot=True, expr='smug', cards=(card(330, 520, 'ESTADIOS', 'MEDIO MUNDO', '', AMB), card(1590, 520, 'SEGÚN LOGAN', '$0', '', MAG))), 'CERO', '¿EN SERIO?'))
at('Guarda ese detalle', LY('wink', title='GUÁRDALO'))
at('lo que dicen los fundadores y lo que dicen los números', PC('CASI NUNCA COINCIDEN', ('LO QUE DICEN', '“$$$”', 'LOS FUNDADORES'), ('LO QUE DICEN', '#', 'LOS NÚMEROS')))
at('Ahora sí, abramos el expediente', X(PAPER((('El expediente', 960, 220, 110, .1),), ((culpables(560, 300, 800), .3, 'up'), (stamp3('5 ACUSADOS', 1450, 300, -6, size=90), .9, 'stamp'))), 'EXPEDIENTE', 'PRIME'))
# — ACUSADO 1 —
at('Primer acusado: un senador', SL('ACUSADO 1', 'UN SENADOR', col='#ffe9c2', tag_l='EXPEDIENTE', tag_r='1 / 5'))
at('En julio de dos mil veintitrés, el senador', X(E2('oficina', [P(700, 2.0, 975, keys=((0, dict(expr='angry', arm_r='point')),), view='right', **SENADOR)], props=((podium(1300, 975, 1.0), .1, 'up'),), screen=[TAG('CHUCK SCHUMER', 'SENADOR · JULIO 2023')]), 'SENADO', 'EE. UU.'))
at('pidió públicamente a la agencia de alimentos', X(I([(docb(560, 200, 640, 680, 'AGENCIA DE ALIMENTOS', (('Petición', 'Investigar'), ('Producto', 'Prime Energy')), head='#1e1238'), .05, 'up'), (can(1400, 620, 1.1), .4, 'pop')]), 'INVESTIGACIÓN', 'FDA'))
at('Era la versión en lata de la marca', X(I([(bottle(640, 620, 1.1, AZUL), .05, 'pop'), (can(1280, 620, 1.2), .3, 'pop')], head='BOTELLA VS. LATA'), 'LA LATA'))
at('Y cada lata tenía doscientos miligramos', X(I([(can(700, 620, 1.3), .05, 'pop'), ('<text x="1000" y="640" text-anchor="middle" font-family="SLB Display" font-size="140" fill="#1e1a2e">=</text>', .4, 'pop'), (coffee(1300, 620, 1.0), .6, 'pop'), (coffee(1560, 640, .8), .8, 'pop')], head='200 MG DE CAFEÍNA'), 'CAFEÍNA', '+2 TAZAS', br=(700, 620, 360, 560, AMB)))
at('Ese mismo mes, en Canadá', X(WP((('Canada', .1),), title='CANADÁ · RETIRO DE LATAS', extra=((can(1500, 700, .9), .5, 'pop'), (stamp3('RETIRADAS', 1500, 420, -8, size=80), 1.0, 'stamp'))), 'CANADÁ', 'RETIRO'))
at('porque superaban el límite de cafeína', X(I([(can(760, 620, 1.2), .05, 'pop'), (stamp3('SOBRE EL LÍMITE', 1300, 560, -8, size=80), .5, 'stamp')]), 'LÍMITE', 'CANADÁ'))
at('Y en Australia y en Inglaterra, varias escuelas', X(WP((('Australia', .1), ('United Kingdom', .5)), title='ESCUELAS QUE LA PROHIBIERON', extra=((can(420, 760, .7), 1.0, 'pop'), (xmark(420, 520, 70), 1.4, 'stamp'))), 'ESCUELAS', 'PROHIBIDA'))
at('Tres años después, en ese pódcast', X(E2('podcast', [P(960, 2.1, 975, keys=((0, dict(expr='angry', arm_r='point')),), **LOGAN)], props=((mic(620, 900, .9), .2, 'pop'),)), 'PÓDCAST', '2026', note=('“el villano”', 1450, 300, 6)))
at('Le parecía rarísimo que un domingo', X(I([(calendar(640, 560, 'DOMINGO', 'TV', 1.1, UV), .05, 'up'), (person3(1320, 1000, 2.1, expr='angry', arm_r='point', view='left', **SENADOR), .3, 'pop')], head='“RARÍSIMO”'), 'LOGAN', 'SE QUEJA'))
at('Pero aquí está la prueba', SL('LA PRUEBA', 'ACUSADO 1', col='#ffe9c2'))
at('La cafeína no la puso el senador', X(I([(can(760, 620, 1.4), .05, 'pop')], extra=[mg.HandCircle(760, 760, 160, 70, t_in=.6, seed=3, col=(149, 45, 255))], head='IMPRESA EN LA LATA'), 'ETIQUETA', '200 MG'))
at('la lata con cafeína llevaba el mismo nombre', X(G([(bottle(560, 600, .9, AZUL), .05, 'pop'), (can(1360, 600, 1.0, AZUL, AMAR), .3, 'pop'), (marker('MISMO NOMBRE', 960, 900, 64, MAG), .6, 'wipe'), (marker('MISMO LOGO', 960, 980, 54), .9, 'wipe')], head='¿CUÁL ES CUÁL?'), 'DISEÑO', 'CONFUSIÓN'))
at('Es cierto que la lata decía que no era recomendable', X(I([(can(760, 620, 1.3), .05, 'pop'), (bubble(1300, 640, 'no para menores', size=30), .4, 'pop')], extra=[mg.HandCircle(1300, 640, 200, 70, t_in=.8, seed=6, col=(149, 45, 255))], head='LA LETRA PEQUEÑA'), 'ADVERTENCIA'))
at('Pero esa letra pequeña competía', X(I([(bubble(560, 640, 'no para menores', size=22), .05, 'pop'), ('<text x="960" y="660" text-anchor="middle" font-family="SLB Display" font-size="120" fill="#1e1a2e">VS</text>', .3, 'pop'), (bottles_row(640, .55, ('azul', 'roja', 'amarilla'), x0=1250, gap=190), .5, 'pop')], head='DISEÑO PARA NIÑOS'), 'NIÑOS'))
at('Veredicto: el senador no inventó el problema', verdict('EL SENADOR', 'NO INVENTÓ EL PROBLEMA: LO LEYÓ EN VOZ ALTA', 'ACUSADO 1'))
at('Y lo leyó porque la marca le había dejado', X(I([(can(760, 620, 1.3), .05, 'pop'), (stamp3('INOCENTE', 1350, 560, -8, size=110, col='#2ca58d'), .5, 'stamp')]), 'VEREDICTO', 'ACUSADO 1'))
# — ACUSADO 2 —
at('Segundo acusado: un boxeador', SL('ACUSADO 2', 'UN BOXEADOR', col='#ffe9c2', tag_l='EXPEDIENTE', tag_r='2 / 5'))
at('En dos mil veinticuatro, el boxeador Ráian García', X(E2('ring', [P(960, 2.1, 975, keys=((0, dict(expr='angry', arm_r='front', arm_l='front')),), **BOXEADOR)], props=((gloves(960, 330, .7), .3, 'popbob'),), screen=[TAG('RYAN GARCIA', 'BOXEADOR · 2024')]), 'REDES', '2024'))
at('Dijo que sabía horrible', X(I([(bottle(760, 620, 1.2, ROJA), .05, 'pop'), (bubble(1300, 400, '¡SABE HORRIBLE!', size=50), .3, 'pop'), (bubble(1300, 700, '¡TIENE VENENO!', col='#ffd3e4', size=50), .9, 'pop')]), 'ATAQUES', 'REDES'))
at('Eso era falso', SL('FALSO', '', col='#ffd3e4', glowcol=MAG, tag_l='VENENO'))
at('Y Práim lo demandó por difamación', X(I([(gavel(760, 640, 1.2), .05, 'pop'), (docb(1100, 220, 560, 640, 'DEMANDA', (('Motivo', 'Difamación'), ('Contra', 'El boxeador'))), .3, 'up')]), 'DEMANDA', 'DIFAMACIÓN'))
at('En esta, hay que ser justos', X(I([(scale_icon(960, 560, 0, 'LOGAN', 'RAZÓN', UV), .05, 'fade'), (bigcheck(560, 320, 70), .5, 'pop')], head='LOGAN TENÍA RAZÓN'), 'SEAMOS JUSTOS'))
at('Las acusaciones de veneno no tenían ningún sustento', X(I([(bottle(760, 620, 1.2, ROJA), .05, 'pop'), (bigcheck(1300, 600, 110), .4, 'pop')], head='SIN SUSTENTO'), 'VENENO', 'FALSO'))
at('y semanas después García pidió disculpas', X(I([(phone(760, 560, 1.0, '<rect x="-136" y="-282" width="272" height="564" rx="30" fill="#ffffff"/><text x="0" y="-20" text-anchor="middle" font-family="SLB Display" font-size="54" fill="#1e1a2e">PERDÓN</text>'), .05, 'up'), (gloves(1350, 620, .8), .4, 'pop')]), 'DISCULPAS'))
at('Pero el detalle que importa es otro', LY('focus', title='EL DETALLE'))
at('En el video donde anunció la demanda', X(I([(phone_vid(760, 560, 1.0, person3(0, 200, .9, expr='smug', **LOGAN)), .05, 'up'), (bubble(1350, 380, '“MIL EMPLEADOS”', size=44), .4, 'pop'), (PN and money_bag(1350, 720, 1.0), .7, 'popbob')]), 'VIDEO', '2024'))
at('Y que no era solo él', X(I([(person3(560 + i * 200, 1000, 1.45, expr='happy', **(EMPL[i % 3])), .05 + i * .1, 'up') for i in range(5)] + [(head_txt('“UN EQUIPO INCREÍBLE”', 160, 96, UV), .4, 'focus')]), 'SU EQUIPO', '2024'))
at('Guarda esa frase también', X(I([(head_txt('“UN EQUIPO INCREÍBLE”', 300, 110, UV), .05, 'focus'), (M2.tape('guárdala', 960, 600, -4, 60), .4, 'stamp')]), 'GUÁRDALA'))
at('Porque dos años después, esa misma gente', X(I([(docb(300, 300, 860, 420, 'LISTA DE CULPABLES', (('5', 'SUS SOCIOS'),), head='#d61f7f'), .05, 'up'), (person3(1450, 1000, 2.0, expr='smug', **EJEC), .4, 'pop')]), 'DOS AÑOS DESPUÉS'))
at('Y no fue el único pleito de ese año', X(I([(gavel(700, 640, 1.2), .05, 'pop'), (calendar(1300, 560, 'MISMO AÑO', '2024', 1.0, MAG), .4, 'popbob')], head='OTRO PLEITO'), '2024'))
at('el Comité Olímpico de Estados Unidos demandó', X(I([(''.join(f'<circle cx="{560+k*200}" cy="{560 + (k % 2) * 80}" r="90" fill="none" stroke="{c}" stroke-width="18"/>' for k, c in enumerate(('#2f7dff', '#1e1a2e', '#ff3b4f'))), .05, 'pop'), (bottle(1450, 620, 1.0, AMAR), .4, 'pop')], head='COMITÉ OLÍMPICO DE EE. UU.'), 'DEMANDA', 'SIN LICENCIA'))
at('Las dos partes llegaron a un acuerdo', X(I([(docb(660, 200, 600, 640, 'ACUERDO', (('Partes', '2'),)), .05, 'up'), (bigcheck(1400, 560, 100), .4, 'pop')]), 'ACUERDO'))
at('Una marca que demandaba a un boxeador', PC('LA IRONÍA', ('DEMANDÓ', 'AL BOXEADOR', 'por lo que publicó'), ('LA DEMANDARON', 'A ELLA', 'por usar logos sin pagar')))
at('Veredicto: el boxeador mintió', verdict('EL BOXEADOR', 'MINTIÓ, PERO UN CELULAR NO TUMBA UNA MARCA', 'ACUSADO 2'))
at('Si la marca se cayó, no fue por él', X(I([(gloves(760, 620, 1.0), .05, 'pop'), (stamp3('NO FUE ÉL', 1350, 560, -8, size=110, col='#2ca58d'), .5, 'stamp')]), 'VEREDICTO', 'ACUSADO 2'))
# — ACUSADO 3 —
at('Tercer acusado: Lionel Messi', SL('ACUSADO 3', 'EL FUTBOLISTA MÁS FAMOSO', col='#ffe9c2', tag_l='EXPEDIENTE', tag_r='3 / 5'))
at('En junio de dos mil veinticuatro salió a la venta Más Plus', X(I([(bottles_row(640, .8, ('verde', 'naranja', 'morada'), x0=560, gap=260), .05, 'pop'), (ball(1500, 700, 1.0), .4, 'popbob')], head='MÁS+ · JUNIO 2024'), 'MESSI', 'NUEVA BEBIDA'))
at('Y a Práim no le gustó nada', X(G([(bottle(560, 600, .9, AZUL), .05, 'pop'), (marker('≈', 960, 640, 200, MAG), .3, 'pop'), (bottle(1360, 600, .9, '#2ce5a0', 'MÁS+'), .5, 'pop')], head='“SE PARECE DEMASIADO”'), 'COPIA', 'SEGÚN PRIME'))
at('En octubre, la empresa de Messi demandó primero', X(I([(gavel(560, 640, 1.0), .05, 'pop'), (docb(860, 240, 520, 560, 'DEMANDA', (('Primero', 'Más+'),)), .3, 'up'), (docb(1260, 280, 520, 560, 'CONTRADEMANDA', (('Después', 'Prime'),), head=MAG), .7, 'up')]), 'OCTUBRE', 'TRIBUNALES'))
at('Y Lógan subió el tono', X(E2('ring', [P(760, 2.1, 975, keys=((0, dict(expr='angry', arm_r='front', arm_l='front')),), view='right', **LOGAN), P(1200, 2.0, 975, keys=((0, dict(expr='neutral')),), view='left', **FUTBOL)], props=((stamp3('ERA BROMA', 960, 300, -6, size=90), 1.4, 'stamp'),)), 'EL RETO', 'PELEA'))
at('Y aquí viene un detalle que nos toca directamente', X(WP((('Mexico', .1), ('Argentina', .3), ('Colombia', .5), ('Peru', .7), ('Chile', .9)), title='NOS TOCA DIRECTAMENTE'), 'LATINOAMÉRICA'))
at('En una transmisión, Lógan aseguró que en los países latinos', X(I([(phone_vid(760, 560, 1.0, person3(0, 200, .9, expr='smug', **LOGAN)), .05, 'up'), (bubble(1350, 400, '“LA VERSIÓN LATINA”', size=44), .4, 'pop')]), 'TRANSMISIÓN', 'LATINOS'))
at('Como si millones de latinoamericanos', X(think_stage('¿EN SERIO?', 'COMO SI NO SUPIÉRAMOS DISTINGUIR', 'shock', ('¿EN SERIO?', ((380, 420, -8), (1540, 470, 6), (420, 760, 4)))), 'LATINOS', 'OJO'))
at('Cómo terminó la pelea? Sin ganador', SL('SIN GANADOR', '¿CÓMO TERMINÓ?'))
at('En enero de este año, las dos partes retiraron', X(I([(docb(560, 200, 600, 620, 'DEMANDAS', (('Estado', 'Retiradas'), ('Ganador', 'Nadie'))), .05, 'up'), (calendar(1400, 560, 'ENERO', '2026', 1.0, UV), .4, 'popbob')]), 'ENERO 2026', 'CASO CERRADO'))
at('Y ese mismo mes, la empresa detrás de la bebida de Messi', X(I([(bottle(760, 620, 1.1, '#2ce5a0', 'MÁS+'), .05, 'pop'), (stamp3('DESCONTINUADA', 1300, 560, -8, size=90), .5, 'stamp')]), 'MÁS+', 'SE ACABÓ'))
at('Ni siquiera el futbolista más famoso del mundo', X(I([(ball(760, 620, 1.3), .05, 'popbob'), (bottle(1300, 620, 1.0, '#2ce5a0', 'MÁS+'), .3, 'pop'), (xmark(1300, 330, 70), .7, 'stamp')], head='NI SIQUIERA ÉL'), 'BEBIDAS DE MODA'))
at('Veredicto: Messi no le quitó clientes', verdict('MESSI', 'NO LE QUITÓ CLIENTES: LOS DOS PERDÍAN A LA VEZ', 'ACUSADO 3'))
at('Y esa razón la vamos a ver en un momento', X(I([(qmark_big(960, 700, 2.0, MAG), .05, 'pop'), (M2.tape('en un momento…', 1400, 400, 6, 50), .4, 'stamp')]), 'LA RAZÓN', 'PRONTO'))
# — ACUSADO 4 —
at('Cuarto acusado: las refresqueras gigantes', SL('ACUSADO 4', 'LAS REFRESQUERAS GIGANTES', col='#ffe9c2', tag_l='EXPEDIENTE', tag_r='4 / 5'))
at('Lógan ha repetido muchas veces una idea', X(I([(hq(700, 1000, .9, 'GIGANTES'), .05, 'up'), (bottle(1350, 620, 1.0, AZUL), .3, 'pop'), (bubble(1350, 300, '“NO QUERÍAN COMPARTIR”', size=40), .6, 'pop')]), 'LA EXCUSA', 'LOGAN'))
at('También dijo que ninguna gran refresquera podía comprarlos', X(I([(hq(560, 1000, .7, 'REFRESQUERA'), .05, 'up'), (bottle(1350, 620, 1.0, AZUL), .3, 'pop'), (stamp3('¿MONOPOLIO?', 960, 400, -6, size=90), .6, 'stamp')]), 'COMPRA', 'SEGÚN LOGAN'))
at('Pero las pruebas dicen otra cosa', SL('LAS PRUEBAS', 'DICEN OTRA COSA', col='#ffe9c2'))
at('Coca-Cola, por ejemplo, sí compró una bebida deportiva nueva', X(I([(hq(560, 1000, .75, 'REFRESQUERA'), .05, 'up'), (arrow(860, 620, 1100, 620, '#1e1a2e', 12), .3, 'wipe'), (bottle(1400, 620, 1.0, '#ffcf2e', 'BODYARMOR'), .5, 'pop')], head='SÍ COMPRÓ UNA'), 'BODYARMOR', 'COCA-COLA'))
at('Pero fíjate en los tiempos', G([('<path d="M200,560 H1720" stroke="#1e1a2e" stroke-width="10"/>', .05, 'wipe')] + [(f'<circle cx="{x}" cy="560" r="24" fill="{c}"/>', t, 'pop') for x, c, t in ((360, UV, .2), (1000, '#2ca58d', .6), (1560, '#d61f7f', 1.0))] +
                                               [(marker(l, x, 480, 64, c), t, 'pop') for x, l, c, t in ((360, '2011', UV, .3), (1000, '2018', '#2ca58d', .7), (1560, '2021', '#d61f7f', 1.1))] +
                                               [(marker(l, x, 660, 44), t, 'fade') for x, l, t in ((360, 'NACE', .4), (1000, 'COMPRA UNA PARTE', .8), (1560, 'TODA: +$5,000 M', 1.2))], head='FÍJATE EN LOS TIEMPOS', name='tiempos'))
at('Diez años de ventas constantes', X(PB('VENTAS CONSTANTES', [(str(2011 + k), .15 + k * .085, '', '#2ca58d', .05 + k * .1) for k in range(10)], 'DIEZ AÑOS ANTES DEL GRAN CHEQUE'), 'BODYARMOR', '10 AÑOS'))
at('Es decir, los gigantes sí compran marcas nuevas', PC('LO QUE COMPRAN LOS GIGANTES', ('SÍ COMPRAN', 'CLIENTES', 'que regresan'), ('NO COMPRAN', 'FILAS', 'que se acaban')))
at('Y si nadie compró Práim en su mejor momento', X(think_stage('¿CONSPIRACIÓN?', 'LA EXPLICACIÓN MÁS SENCILLA', 'think'), 'NADIE COMPRÓ'))
at('Es que nadie estaba seguro', X(I([(bottle(760, 620, 1.2, AZUL), .05, 'pop'), (qmark_big(1350, 700, 1.6), .4, 'pop')], head='¿IBAN A DURAR?'), 'DUDAS'))
at('Y tenían razón en dudar', SL('TENÍAN RAZÓN', 'EN DUDAR', col='#ffe9c2'))
at('Ahora te quiero preguntar algo a ti', with_btn(LY('wink', title='TE PREGUNTO'), 'comment', .5))
at('quién crees que tiene la culpa de verdad', X(NE('¿QUIÉN TIENE LA CULPA?', [('phone', 'INTERNET', False, .1), ('law', 'SENADOR', False, .3), ('warning', 'BOXEADOR', False, .5), ('cookie', 'MESSI', False, .7), ('people', 'SOCIOS', False, .9)]), 'TU VOTO', 'COMENTARIOS'))
at('Escribe un solo nombre en los comentarios', with_btn(I([(post_card(960, 250 + i * 210, t1, '', w, 820, .85), .05 + i * .4, 'left') for i, (t1, w) in enumerate((('Logan Paul', 'Usuario 1'), ('Los socios', 'Usuario 2'), ('Internet', 'Usuario 3')))]), 'comment', .3))
at('Y quédate, porque el último acusado', X(SL('EL ÚLTIMO', 'ES EL QUE MÁS DUELE', col='#ffd3e4', glowcol=MAG), 'QUÉDATE'))
at('Porque mientras Lógan peleaba en redes', X(I([(phone_vid(460 + i * 500, 560, .85, (gloves(0, 0, .5), ball(0, 0, .7), podium(0, 120, .4))[i]), .05 + i * .25, 'up') for i in range(3)], head='PELEAS EN REDES'), 'MIENTRAS TANTO'))
at('la caída ya había empezado', X(PF('VENTAS', '2023', 'LA CAÍDA YA EMPEZABA', pts=(.3, .7, .95, .8, .55, .35, .2)), 'LA CAÍDA'))
# — LA GENTE —
at('Volvamos a la botella', X(I([(bottle(960, 620, 1.5, AZUL), .05, 'popbob')], head='VOLVAMOS A LA BOTELLA'), 'LA BOTELLA'))
at('Y a otro acusado que Lógan nunca mencionó', SL('LA GENTE', 'QUE LA PROBÓ', col='#ffe9c2', tag_l='OTRO ACUSADO'))
at('Cuando Práim por fin estuvo en todos los refrigeradores', X(I([(fridge(960, 1000, 1.05), .05, 'up')], head='EN TODOS LOS REFRIGERADORES'), 'TIENDAS'))
at('Y muchos no regresaron', X(E2('super', [Actor(960, 975, 1.9, walk=(960, 1600, .5, 3.0), keys=((0, dict(expr='sad')),), view='right', **FAN[2])]), 'CLIENTES', 'NO REGRESARON'))
at('Estrímers famosos la probaron en vivo', X(I([(phone_vid(760, 560, 1.0, person3(0, 200, .9, expr='shock', **STREAMER)), .05, 'up'), (bubble(1350, 380, '¡DEMASIADO DULCE!', size=46), .4, 'pop')]), 'EN VIVO', 'STREAMERS'))
at('Hubo quien la comparó con tomarse un perfume', X(I([(bottle(700, 620, 1.1, MORA), .05, 'pop'), ('<text x="960" y="660" text-anchor="middle" font-family="SLB Display" font-size="140" fill="#1e1a2e">=</text>', .3, 'pop'),
                                                     ('<g transform="translate(1300,640)"><rect x="-90" y="-60" width="180" height="200" rx="40" fill="#ffd3e4" stroke="#e8649c" stroke-width="8"/><rect x="-30" y="-120" width="60" height="60" rx="10" fill="#c9a77a"/></g>', .5, 'pop')], head='¿PERFUME?'), 'SABOR'))
at('Y hay una anécdota que lo resume', LY('focus', title='LA ANÉCDOTA'))
at('El estrímer Lúdwig contó que, durante la grabación', X(E2('podcast', [P(760, 2.0, 975, keys=((0, dict(expr='smug', arm_r='hold')),), prop=bottle(0, -200, .2, AZUL), view='right', **STREAMER)], screen=[TAG('LUDWIG', 'STREAMER')]), 'GRABACIÓN', 'MRBEAST'))
at('Y que lo que había adentro era agua', X(I([(bottle(960, 620, 1.5, AZUL, water=True), .05, 'pop'), (stamp3('AGUA', 1450, 400, 10, size=120), .5, 'stamp')], head='ADENTRO: AGUA'), 'LA BOTELLA', 'DE LOGAN'))
at('Lógan después dio su versión', X(E2('podcast', [P(960, 2.1, 975, keys=((0, dict(expr='smug', arm_r='hold')),), prop=bottle(0, -200, .2, AZUL, water=True), **LOGAN)], props=((bubble(960, 280, '“MERCADOTECNIA BÁSICA”', size=40), .5, 'pop'),)), 'SU VERSIÓN'))
at('Piénsalo. La botella de Práim más famosa', SL('ERA AGUA', 'CON EL LOGO PUESTO', col='#cfe8ff', glowcol='#2f7dff', tag_l='PIÉNSALO'))
at('En marzo de dos mil veinticuatro, en una sucursal de Tésco', X(E2('super', [], props=((shelf_price(960, 860, '31 p', 1.1, '£20'), .2, 'up'),)), 'REINO UNIDO', 'MARZO 2024'))
at('Un año antes, en tiendas pequeñas', PC('EN UN AÑO', ('2023', '£20', 'en tiendas pequeñas'), ('2024', '31 p', 'en el súper')))
at('Más de sesenta veces más', X(SL('60 VECES', 'MÁS CARA ANTES', col='#ffe9c2'), 'PRECIO'))
at('Después llegaron las cuentas oficiales', X(I([(docb(620, 150, 680, 820, 'CUENTAS OFICIALES', (('País', 'Reino Unido'), ('Año', '2024'))), .05, 'up'), (lupe(1450, 620, .9, 'focus', ang=-12), .4, 'popbob')]), 'CUENTAS', 'REINO UNIDO'))
at('La filial británica de Práim reportó que sus ventas cayeron', X(PB('VENTAS EN REINO UNIDO', [('2023', 1.0, '£112 M', UV, .1), ('2024', .29, '£33 M', MAG, .7)], 'FUENTE: CUENTAS OFICIALES DE LA FILIAL'), 'REINO UNIDO', '-70 %'))
at('Y su ganancia se desplomó más del noventa', X(PN('GANANCIA EN REINO UNIDO', '-90 %', 'EN UN AÑO', '', 'FUENTE: CUENTAS OFICIALES', numcol='#ff9cc2'), 'GANANCIA', br=(960, 520, 980, 320, MAG)))
at('La propia empresa escribió que la etapa', X(PQ('LA PROPIA EMPRESA', 'EL CRECIMIENTO ACELERADO TERMINÓ', 'CUENTAS OFICIALES 2024'), 'LO ADMITEN'))
at('En Estados Unidos, la caída tampoco se detuvo', X(WP((('United States of America', .1),), title='ESTADOS UNIDOS', extra=((bottle(1500, 700, .8, AZUL), .5, 'pop'), ('<text x="1500" y="360" text-anchor="middle" font-family="SLB Display" font-size="120" fill="#ff2d95">↓</text>', .9, 'pop'))), 'EE. UU.'))
at('Según Tiubfílter, a mediados de dos mil veinticinco', X(PN('MEDIADOS DE 2025', '-42 %', 'VENTAS CONTRA EL AÑO ANTERIOR', '', 'FUENTE: TUBEFILTER', numcol='#ff9cc2'), 'EE. UU.', '2025'))
at('Y luego, las demandas de sus propios proveedores', SL('SUS PROVEEDORES', 'LA DEMANDARON', tag_l='DEMANDAS'))
at('En agosto de dos mil veinticuatro, la embotelladora Refresco', X(I([(factory(800, 960, 1.1), .05, 'up'), (tag_price(1500, 420, '$70 M'), .5, 'stamp')], head='EMBOTELLADORA · AGOSTO 2024'), 'DEMANDA', 'CASI $70 M'))
at('Según la demanda, Refresco preparó una línea', X(I([(conveyor(960, 760, 1.2, empty=True), .05, 'up'), (stamp3('0 BOTELLAS', 960, 460, -6, size=110), .6, 'stamp')], head='LÍNEA LISTA… VACÍA'), 'EMBOTELLADORA', 'SEGÚN LA DEMANDA'))
at('Práim lo niega', X(I([(bottle(760, 620, 1.2, AZUL), .05, 'pop'), (bubble(1300, 420, 'LO NEGAMOS', size=50), .3, 'pop')]), 'PRIME', 'LO NIEGA'))
at('Pero en esa demanda quedó escrita una frase', X(PQ('LA DEMANDA', 'LAS VENTAS SE ENFRIARON', 'POR LA CAÍDA DEL INTERÉS EN REDES'), 'LA FRASE', 'DEMOLEDORA'))
at('En julio de dos mil veinticinco, su proveedor de agua de coco', X(I([(coconut(700, 620, 1.4), .05, 'pop'), (tag_price(1350, 560, '$13 M'), .5, 'stamp')], head='PROVEEDOR DE COCO · JULIO 2025'), 'AGROVANA', 'DEMANDA'))
at('Piensa en lo que significa esto', X(think_stage('NO ERAN HATERS', 'ERAN SUS FÁBRICAS', 'shock'), 'PIÉNSALO'))
at('Y estaban diciendo ante un juez', X(E2('tribunal', [P(960, 1.6, 700, keys=((0, dict(expr='neutral')),), **JUEZ)], props=((factory(1450, 1000, .5, off=True), .3, 'up'),)), 'ANTE UN JUEZ', note=('ventas que ya no existían', 560, 330, -5)))
at('Y en julio de este año, el golpe más claro', SL('EL GOLPE', 'MÁS CLARO', col='#ffd3e4', glowcol=MAG, tag_l='JULIO 2026'))
at('La empresa que distribuía Práim en Australia', X(WP((('Australia', .1),), title='AUSTRALIA · ADMINISTRACIÓN VOLUNTARIA', extra=((factory(560, 900, .55, 'DISTRIBUIDORA', off=True), .5, 'up'), (stamp3('QUIEBRA', 560, 520, -8, size=90), 1.1, 'stamp'))), 'AUSTRALIA', 'QUIEBRA'))
at('Según sus documentos, tenía apenas unos ochenta y cinco mil', PC('AUSTRALIA · SUS DOCUMENTOS', ('EN EL BANCO', 'A$85 MIL', 'dólares australianos'), ('DEUDAS', 'A$8 M', 'casi ocho millones')))
# — MÉXICO —
at('Y aquí es donde esta historia cruza la frontera', SL('MÉXICO', 'LA HISTORIA CRUZA LA FRONTERA', col='#ffe9c2', tag_l='MÉXICO'))
at('Cuando en Inglaterra la fiebre ya se había apagado', X(MX((('cdmx', 'PRIME APUESTA POR MÉXICO', .4),), title='2024 – 2025'), 'MÉXICO', 'APUESTA'))
at('lanzó ediciones especiales con artistas', X(I([(bottles_row(640, .8, ('morada', 'verde', 'naranja'), x0=560, gap=260), .05, 'pop'), (stamp3('SOLO EN MÉXICO', 1400, 420, -8, size=70), .5, 'stamp'), (tag_price(1450, 760, '$39'), .8, 'stamp')], head='EDICIONES ESPECIALES'), 'MÉXICO', 'EDICIÓN LIMITADA'))
at('Más de lo que cuesta en esas mismas tiendas un Gatoréid', PC('EN LA MISMA TIENDA', ('PRIME', '$39', 'menos bebida'), ('DEPORTIVA CLÁSICA', 'MENOS', 'y más bebida')))
at('Era la misma receta que en Inglaterra', X(NE('LA MISMA RECETA', [('people', 'CARAS FAMOSAS', False, .1), ('clock', 'EDICIÓN LIMITADA', False, .4), ('warning', 'CORRE', False, .7)]), 'RECETA'))
at('Solo que en México llegó cuando', PC('AL MISMO TIEMPO', ('MÉXICO', 'LANZAMIENTO', 'ediciones especiales'), ('OTROS PAÍSES', 'DESCUENTO', 'botellas rematadas')))
at('Ahora, ¿qué respondió la marca', X(I([(bottle(960, 620, 1.4, AZUL), .05, 'popbob'), (qmark_big(1450, 700, 1.2), .4, 'pop')], head='¿Y LA MARCA?'), 'RESPUESTA'))
at('Lo de siempre: sacar productos nuevos', X(I([(bottles_row(640, .75, ('azul', 'roja', 'amarilla', 'morada', 'verde'), gap=280), .05, 'pop')], head='MÁS PRODUCTOS'), 'LO DE SIEMPRE'))
at('Primero, una línea con sabores helados', X(I([(bottle(560, 620, 1.0, '#7ec8ff'), .05, 'pop'), (bottle(960, 620, 1.0, AZUL, 'PROTEÍNA'), .4, 'pop'), (bottle(1360, 620, 1.0, '#1e1a2e', 'ZERO'), .8, 'pop')], head='HELADOS · PROTEÍNA · ZERO'), 'NUEVOS', '2026'))
at('Pero según la revista especializada Bévnet', X(I([(bottle(700, 620, 1.2, '#1e1a2e', 'ZERO'), .05, 'pop'), (coconut(1300, 640, .9), .3, 'pop'), (xmark(1300, 640, 90), .7, 'stamp')], head='SIN AGUA DE COCO'), 'BEVNET', 'PRIME ZERO'))
at('Sí, el ingrediente estrella', X(SL('SIN COCO', 'SU INGREDIENTE ESTRELLA', col='#ffe9c2'), 'ZERO'))
at('Y cuando la marca más necesitaba caras famosas', X(I([(person3(560 + i * 400, 1000, 2.0, expr=('happy', 'smug', 'happy')[i], **(LOGAN, KSI, STREAMER)[i]), .05 + i * .2, 'up') for i in range(3)], head='CARAS FAMOSAS'), 'PATROCINIOS'))
at('Este año, según medios de lucha libre', X(E2('ring', [P(760, 2.1, 975, keys=((0, dict(expr='angry')),), view='right', **LOGAN), P(1200, 2.0, 975, keys=((0, dict(expr='smug', arm_r='front')),), view='left', **STREAMER)], screen=[TAG('ISHOWSPEED', 'SIN RENOVACIÓN')]), 'LUCHA LIBRE', '2026'))
# — ACUSADO 5 —
at('Y ahora sí. Quinto acusado', SL('ACUSADO 5', 'LOS SOCIOS', col='#ffe9c2', tag_l='EXPEDIENTE', tag_r='5 / 5'))
at('Para entender este punto, hay un dato', X(I([(head_txt('UN DATO QUE NADIE SABÍA', 170, 92), .05, 'focus'), (docb(660, 260, 600, 600, 'PRIME', (('Dueños', '¿?'),)), .3, 'up')]), 'DATO'))
at('La empresa que fabrica y distribuye la bebida es Cóngo Brands', X(I([(hq(700, 1000, .9, 'CONGO BRANDS'), .05, 'up'), (factory(1400, 960, .55), .4, 'up')], head='CONGO BRANDS · KENTUCKY'), 'FABRICANTE', 'KENTUCKY'))
at('Según reportes de prensa, cada youtuber tiene', G([(pie10(960, 600, 300, .2, AZUL, '20 %'), .05, 'pop'), (marker('LOGAN ≈ 20 %', 400, 400, 56, AZUL), .4, 'pop'), (marker('KSI ≈ 20 %', 1520, 400, 56, ROJA), .7, 'pop'), (marker('EL RESTO: SOCIOS', 960, 1000, 56, UV), 1.0, 'wipe')], head='¿DE QUIÉN ES PRIME?'))
at('Ellos son la cara. Pero no tienen la última palabra', X(ST('LA CARA', 'NO LA ÚLTIMA PALABRA', expr='focus', cards=(card(330, 520, 'LOGAN Y KSI', 'LA CARA', '', AZUL), card(1590, 520, 'CONGO BRANDS', 'DECIDE', '', MAG))), 'SOCIOS'))
at('Y en septiembre de este año, Lógan los culpó', X(E2('podcast', [P(960, 2.1, 975, keys=((0, dict(expr='angry', arm_r='point')),), **LOGAN)], props=((mic(620, 900, .9), .2, 'pop'),)), 'SEPTIEMBRE 2026', 'LOS CULPA'))
at('que hasta había fondos de inversión dispuestos', X(PN('SEGÚN LOGAN', '$500 M', 'QUE OFRECÍAN FONDOS DE INVERSIÓN', '', 'FUENTE: ENTREVISTA, SEPTIEMBRE 2026', numcol='#ffe9c2'), 'MEDIO BILLÓN', br=(960, 520, 980, 320, AMB)))
at('Que él y Kei Es Ai confiaron en ellos', X(E2('oficina', logan_ksi('sad', 'sad', 'down', 'down'), props=((bubble(960, 300, '“PAGAMOS EL PRECIO”', size=44), .5, 'pop'),)), 'CONFIARON'))
at('Ahora regresa a la frase que te pedí guardar', X(I([(head_txt('“UN EQUIPO INCREÍBLE”', 300, 110, UV), .05, 'focus'), (M2.tape('¿te acuerdas?', 960, 620, -4, 60), .4, 'stamp')]), 'LA FRASE'))
at('En dos mil veinticuatro, cuando Práim demandó al boxeador', PC('EL MISMO EQUIPO', ('2024', 'INCREÍBLE', 'trabajaba muy duro'), ('2026', 'CULPABLE', 'según Logan')))
at('El equipo no cambió', X(SL('LOS NÚMEROS', 'FUE LO QUE CAMBIÓ', col='#ffe9c2'), 'EL EQUIPO'))
at('Y hay un último detalle legal', X(E2('tribunal', [P(960, 1.6, 700, keys=((0, dict(expr='neutral', arm_r='point')),), **JUEZ)], screen=[TAG('KENTUCKY', 'JUICIO 2026')]), 'DETALLE LEGAL'))
at('un juez federal ordenó que en la búsqueda de pruebas', X(I([(phone(620, 560, .9, bank_app('MENSAJES', 'TELÉFONO DE LOGAN').replace('MI BANCO', 'MENSAJES')), .05, 'up'), (phone(1300, 560, .9, bank_app('CORREOS', 'TELÉFONO DE KSI').replace('MI BANCO', 'CORREOS')), .3, 'up')], head='SUS TELÉFONOS, A REVISIÓN'), 'PRUEBAS', 'JUEZ FEDERAL'))
at('Ojo: eso no significa que hayan hecho algo ilegal', X(I([(scale_icon(960, 560, 0, 'PROCESO', 'NO CULPA', UV), .05, 'fade')], head='OJO: NO ES ILEGAL'), 'OJO'))
at('Pero significa que lo que escribieron', X(I([(phone(760, 560, 1.0, '<rect x="-136" y="-282" width="272" height="564" rx="30" fill="#ffffff"/>' + ''.join(f'<rect x="{-110 if k % 2 else -20}" y="{-230+k*90}" width="130" height="60" rx="18" fill="{"#e9ecf2" if k % 2 else "#a646ff"}"/>' for k in range(5))), .05, 'up'),
                                               (gavel(1350, 640, 1.0), .4, 'pop')], head='LO PODRÍA LEER UN ABOGADO'), 'MENSAJES'))
# — VEREDICTO —
at('Así que hagamos el recuento', SL('EL RECUENTO', '', col='#ffe9c2', tag_l='VEREDICTO'))
at('El senador leyó una etiqueta', X(NE('EL RECUENTO', [('law', 'SENADOR', True, .1), ('warning', 'BOXEADOR', True, .6), ('cookie', 'MESSI', True, 1.1), ('bottle', 'REFRESQUERAS', True, 1.6), ('people', 'SOCIOS', True, 2.2)]), 'INOCENTES', 'CASI'))
at('Entonces, ¿quién falta en la lista?', X(I([(culpables(240, 130, 860, unknown=True), .05, 'fade'), (qmark_big(1520, 760, 1.8, MAG), .4, 'pop')]), '¿QUIÉN FALTA?'))
at('Falta el que vendió una bebida deportiva sin pensar en deportistas', X(I([(bottles_row(640, .7, ('azul', 'roja', 'amarilla'), x0=560, gap=220), .05, 'pop'), (person3(1450, 1000, 1.6, expr='happy', **NINOS[0]), .4, 'pop')], head='PARA NIÑOS, NO PARA DEPORTISTAS'), 'FALTA'))
at('Falta el que puso la misma marca en una lata', X(I([(can(760, 620, 1.3), .05, 'pop'), (coffee(1250, 640, .9), .3, 'pop'), (coffee(1500, 640, .9), .5, 'pop')], head='LA MISMA MARCA, CON CAFEÍNA'), 'FALTA'))
at('Falta el que convirtió cada crítica en una pelea pública', X(think_stage('CADA CRÍTICA, UNA PELEA', '', 'angry' if False else 'shock', ('PELEA', ((380, 420, -8), (1540, 470, 6), (420, 760, 4), (1500, 800, -5)))), 'FALTA'))
at('Y falta el que dijo que se retiraría al llegar a los mil millones', X(I([(tag_price(760, 560, '$1,000 M'), .05, 'stamp'), (bottle(1350, 620, 1.1, AZUL), .3, 'pop'), (M2.tape('¿un boleto de lotería?', 1100, 880, -4, 48), .7, 'stamp')]), 'FALTA'))
at('Ese nombre es el de Lógan Pol', SL('LOGAN PAUL', 'EL NOMBRE QUE FALTABA', col='#ffe9c2', glowcol=AMB, tag_l='EL QUE FALTA'))
at('Ojo, no es el único responsable', X(ST('NO ES EL ÚNICO', 'PERO SÍ EL QUE REPARTIÓ CULPAS', expr='focus', cards=(card(330, 520, 'KSI', 'EN CADA', 'transmisión', ROJA), card(1590, 520, 'CONGO BRANDS', 'DECIDÍA', 'sin ellos', UV))), 'OJO', 'RESPONSABLES'))
# — KARMA —
at('Y aquí está el karma', SL('EL KARMA', 'DE PRIME', col='#ffe9c2', glowcol=UV))
at('Práim no se construyó con un buen sabor', X(I([(bottle(700, 620, 1.2, AZUL), .05, 'pop'), (xmark(950, 330, 70), .4, 'stamp'), (head_txt('NO SE CONSTRUYÓ CON SABOR', 170, 88), .1, 'focus')]), 'EL SABOR'))
at('Se construyó con atención', SL('ATENCIÓN', 'EL VERDADERO PRODUCTO', col='#ffe9c2', glowcol=AMB))
at('Con peleas, con escándalos, con prisa', X(NE('LA RECETA', [('warning', 'PELEAS', False, .1), ('law', 'ESCÁNDALOS', False, .4), ('clock', 'PRISA', False, .7), ('people', 'FOMO', False, 1.0)]), 'ATENCIÓN'))
at('Y esta lección no es solo para Lógan', X(MX((('cdmx', 'CREADORES CON SUS PROPIAS BEBIDAS', .4),), title='MÉXICO Y LATINOAMÉRICA'), 'LA LECCIÓN', 'MÉXICO'))
at('Muchos con la misma receta', X(I([(phone_vid(460 + i * 500, 560, .85, bottle(0, 80, .35, SABOR[('morada', 'verde', 'naranja')[i]])), .05 + i * .25, 'up') for i in range(3)], head='SU CARA EN EL EMPAQUE'), 'CREADORES'))
at('Práim demuestra que una cara famosa puede vender la primera botella', PC('LA LECCIÓN', ('1ª BOTELLA', 'FÁCIL', 'la vende una cara famosa'), ('2ª BOTELLA', 'DIFÍCIL', 'la vende el producto')))
at('Y la atención tiene una característica', X(think_stage('NO SE QUEDA', 'LA ATENCIÓN SE VA', 'think'), 'ATENCIÓN'))
at('Cuando la atención se fue, quedó lo que había dentro', X(G([(bottle(760, 600, 1.0, AZUL), .05, 'pop'), (marker('AGUA', 1350, 420, 60), .3, 'pop'), (marker('SABOR', 1350, 520, 60), .5, 'pop'), (marker('ENDULZANTE', 1350, 620, 60), .7, 'pop'), (marker('VITAMINAS', 1350, 720, 60), .9, 'pop')], head='LO QUE QUEDÓ'), 'ADENTRO'))
at('Pero que nadie necesitaba pagar al doble', X(I([(bottle(760, 620, 1.2, AZUL), .05, 'pop'), (tag_price(1350, 560, 'x2'), .4, 'stamp')], head='¿AL DOBLE?'), 'PRECIO'))
at('Y lo más irónico es que Lógan tiene razón', X(SL('SÍ SE PUSO DE MODA', 'ODIAR A PRIME', col='#ffe9c2'), 'IRONÍA'))
at('Pero esa moda la empezó la misma marca', X(I([(bottle(760, 620, 1.2, AZUL), .05, 'pop'), (head_txt('LA EMPEZÓ LA MARCA', 170, 96, MAG), .1, 'focus'), (M2.tape('el ruido > el producto', 1350, 760, -4, 50), .5, 'stamp')]), 'LA MODA'))
at('Para ser justos con la marca, también ganó algunas batallas', X(I([(scale_icon(960, 560, 0, 'GANÓ', 'ALGUNAS', '#2ca58d'), .05, 'fade'), (bigcheck(560, 320, 70), .5, 'pop')], head='TAMBIÉN GANÓ'), 'SEAMOS JUSTOS'))
at('En la demanda colectiva que la acusaba de tener químicos eternos', X(I([(gavel(760, 640, 1.1), .05, 'pop'), (docb(1100, 220, 560, 620, 'QUÍMICOS ETERNOS', (('2024', 'Desechada en su mayoría'),)), .3, 'up')]), 'DEMANDA', 'GANÓ'))
at('Pero ninguna de esas victorias regresó a los clientes', X(E2('super', [], props=((shelf_price(960, 860, '¿?', 1.1), .2, 'up'),)), 'CLIENTES', 'NO REGRESARON'))
at('Práim sigue viva', X(I([(bottle(960, 620, 1.4, AZUL), .05, 'popbob'), (bigcheck(1450, 330, 80), .5, 'pop')], head='SIGUE VIVA'), 'HOY'))
at('y su fundador asegura que el reto ahora es estabilizar', X(PN('LA META, SEGÚN LOGAN', '$1,200 M', 'VOLVER A ESTE NIVEL', '', 'FUENTE: ENTREVISTA, SEPTIEMBRE 2026', numcol='#ffe9c2'), 'META', br=(960, 520, 980, 320, AMB)))
at('Pero no ha mostrado un solo número', X(I([(docb(660, 200, 600, 640, 'NÚMEROS 2026', (('Ventas', '———'), ('Ganancia', '———'))), .05, 'up'), (qmark_big(1450, 700, 1.4), .4, 'pop')]), 'CERO CIFRAS'))
at('Y ese silencio también dice mucho', SL('SILENCIO', 'TAMBIÉN DICE MUCHO', col='#cfe8ff', glowcol='#2f7dff'))
at('En dos mil veintitrés, Lógan presumía en la radio', PC('ANTES Y AHORA', ('2023', '$45 M', 'en un mes, en la radio'), ('2026', '“TE SORPRENDERÍAS”', 'sin una sola cifra')))
at('Cuando los números son buenos, se gritan', X(SL('SE GRITAN', 'CUANDO SON BUENOS', col='#ffe9c2'), 'NÚMEROS'))
at('Cuando no, se esconden', X(SL('SE ESCONDEN', 'CUANDO NO', col='#ffd3e4', glowcol=MAG), 'NÚMEROS'))
at('Y antes de irte, esto no termina aquí', LD('ESTO NO TERMINA AQUÍ', 'smug', kicker='ANTES DE IRTE'))
at('lanzó otro producto para niños', X(I([(pink_box(960, 620, .55, kinds=('choco', 'rosa', 'blanca')).replace('#ff9cc2', '#ffcf2e').replace('#e8649c', '#c9961f'), .05, 'pop'), (head_txt('LUNCHLY', 160, 120, '#c9961f'), .2, 'focus')]), 'PRÓXIMO VIDEO', 'LUNCHLY'))
at('Y su historia salió todavía peor', X(SL('TODAVÍA PEOR', 'TE LA CONTAMOS MUY PRONTO', col='#ffe9c2'), 'PRÓXIMAMENTE'))
at('Esto fue Se Lo Buscaron', LD('SE LO BUSCARON', 'smug', kicker='ESTO FUE'))
at('Si esta historia te dejó pensando', with_btn(I([(bottle(760, 620, .9, AZUL), .05, 'pop'), (lupe(1350, 560, .8, 'wink', ang=-12), .4, 'popbob')], head='UNA MARCA CADA SEMANA', name='suscribete'), 'sub', .3))
at('ninguna empresa cae por casualidad', SL('NINGUNA CAE', 'POR CASUALIDAD', col='#f5eeff', glowcol=UV))
at('Todas, de una forma u otra', endcard_dark)

S = sorted(B, key=lambda b: b[0])
S = [b for i, b in enumerate(S) if i + 1 == len(S) or S[i + 1][0] - b[0] > .3]

TRS = [M2.tr_slash, mg.tr_whip, M2.tr_smoke, DN.tr_push, M2.tr_bars_glitch, mg.tr_zoom, M2.tr_slash, DN.tr_flash, mg.tr_glitch, DN.tr_spin, M2.tr_slash, DN.tr_bars]

class _Dummy:
    def __init__(self, t0, t1, kind, name):
        self.t0, self.t1, self.kind, self.name = t0, t1, kind, name
        self.layers, self.screen, self.cam, self.flash, self.hud, self.nosplit = [], [], (1, 1, (.5, .5), (.5, .5)), False, {}, False

def build():
    import os, json
    rg = os.environ.get('RANGE'); kc = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'prime_kinds.json')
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
        os.makedirs(os.path.dirname(kc), exist_ok=True); json.dump([[getattr(x, 'kind', ''), x.name] for x in shots], open(kc, 'w'))
    from dinamica import dinamizar
    from tiempos_prime import ST as _ST, TS as _TS
    DN.MAIN_TR[:] = TRS
    ns, nk = dinamizar(shots, list(zip(_TS, _ST)))
    print('dinamismo: stickers', ns, 'palabras', nk)
    starts = []; tf = 0.0
    for n, (ph, tit) in enumerate(CAPS, 1):
        tf = TT(ph, tf); sh0 = min(shots, key=lambda x: abs(x.t0 - (tf - .12))); starts.append((sh0.t0, n, tit))
    MC.brand(shots, starts)
    MC.declutter(shots)
    return shots

if __name__ == '__main__':
    import time; t = time.time(); sh = build()
    d = [s.t1 - s.t0 for s in sh]
    print(len(sh), 'planos', round(time.time() - t, 1), 's; dur media', round(sum(d) / len(d), 2), 'END', END)

# Guion de planos — Ya Les Tocó · Pizza Hut (20-dic-2026). ~40 % material real del editor / ~60 % Claude.
# v3: ritmo dopamínico (cambio cada ~3 s, transición en cada corte), marco de marca y destello en tomas reales, etiquetas de sección.
# Reglas v2 (pedido del usuario + editor): escenas llenas (íconos/etiquetas/motion graphics en todo plano), sin recuadros
# para rellenar dentro de la animación, material real siempre a pantalla completa con sus textos en un solo overlay.
import fondos_es as _F
_F.STORE_SIGN = 'PIZZERÍA'; _F.PRODUCT = 'pizza'
from scenes import *
from rich import deco, TAG, ticket, cycle, donut, real_rich, strike_list, brand_pass
from iconos import ICO
from anchors import find
import mg

P = "Pexels/Pixabay (licencia libre)"; PROP = "Grabación propia del editor"; WM = "Wikimedia Commons (revisar licencia CC/dominio público)"
KIT = "Sala de prensa de Pizza Hut (fotos para prensa, con crédito)"; ARCH = "Archivo de dominio público (Wikimedia, Biblioteca del Congreso de EE. UU.)"
IMP, DES = 'IMPRESCINDIBLE', 'DESEABLE'

def RM(key, desc, search, src=P, prio=IMP, ext='mp4', **ov):
    def f(a, b, num): return real_rich(a, b, num, f'{num}_{key}.{ext}', desc, **ov)
    f.spec = dict(key=key, ext=ext, desc=desc, search=search, src=src, prio=prio, ov=ov)
    return f

HAT = '<path d="M-14,-304 h36 l-4,-16 h-28z" fill="#ffffff" stroke="#141414" stroke-width="2"/>'
def C(x=900, face='smile', flip=False, s=1.4, y=900, **k): return Stander(x, y, s, GREEN, face=face, flip=flip, **k)
def EX(x, face='sly', flip=False, s=1.3, y=900, extra=None, **k): return Stander(x, y, s, EJEC, face=face, arm='down', extra=extra or tie('#ff3448'), flip=flip, **k)
def BRO(x, face='smile', flip=False, s=1.3, y=900, **k): return Stander(x, y, s, '#f4f0e8', face=face, extra=HAT, flip=flip, **k)
def G(x, face='neutral', flip=False, s=1.2, y=900, col=None, **k): return Stander(x, y, s, col or R.choice(GREYS + ['#5a3a40', '#6a4048']), face=face, flip=flip, **k)
def WK(x0, x1, s=1.3, shirt=GREEN, y=900, **k): return Walker(x0, x1, y, s, shirt, **k)
def H(**k):
    d = {}
    if 'c' in k: d['counter'] = k['c'] + (0.25,) if len(k['c']) == 2 else k['c']
    if 'lo' in k: d['lower'] = k['lo'] + (0.3,)
    if 'co' in k: d['corner'] = (k['co'], 0.2)
    if 'ti' in k: d['title'] = (k['ti'], 0.05)
    return d
def BT(x, y, txt, size=200, col='#141414'): return bigtxt(x, y, txt, size, col, 'YLT Display')
def STAMP(txt, x=960, y=600, size=130, col='#ff3448', rot=-8):
    if txt in ('✗', '✓'):
        r = size * .5
        d = (f'M{x-r},{y-r} L{x+r},{y+r} M{x+r},{y-r} L{x-r},{y+r}' if txt == '✗' else f'M{x-r},{y} L{x-r*.3},{y+r*.7} L{x+r},{y-r*.8}')
        return f'<g transform="rotate({rot} {x} {y})"><circle cx="{x}" cy="{y}" r="{r*1.45}" fill="none" stroke="{col}" stroke-width="12"/><path d="{d}" stroke="{col}" stroke-width="{size*.16}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    w = len(txt) * size * .5 + 60
    return f'<g transform="rotate({rot} {x} {y})"><rect x="{x-w/2}" y="{y-size*.78}" width="{w}" height="{size*1.1}" rx="12" fill="none" stroke="{col}" stroke-width="10"/><text x="{x}" y="{y+size*.12}" text-anchor="middle" font-family="YLT Display" font-size="{size}" fill="{col}">{txt}</text></g>'
def bub(x, y, t, size=44, tail='left'): return bubble(x, y, t, size=size, tail=tail)
def D(fn, *icons, tags=()):
    """Plano + íconos/etiquetas explícitos (posición automática según el tipo de plano)."""
    def g(a, b): return deco(fn(a, b), icons, tags, kind=_spot_kind(fn(a, b)) if False else None)
    return lambda a, b: deco(fn(a, b), icons, tags)
_paper, _film = paper, film
def paper(a, b, k, t, items=(), flash=False):
    sh = _paper(a, b, k, t, [], flash=flash)
    for it in items: sh.layers.append(L(it[0], it[1], it[2] if len(it) > 2 else 'pop', .3))
    return sh
def film(a, b, big, sub='', tl='', tr='', flash=False): return _film(a, b, big, sub, tl, tr, flash=flash)
SUB = lambda t: btn_layer('sub', t); COM = lambda t: btn_layer('com', t)
def W(fn, *ls):
    def g(a, b):
        sh = fn(a, b); sh.screen += list(ls); return sh
    return g
CU = lambda **k: k
STK = lambda: ICO  # alias

def ST(fn, txt, x=1420, y=800, t=.8, size=96, col='#C4142A', rot=-10):
    def g(a, b):
        sh = fn(a, b); sh.layers.append(L(f'<g>{STAMP(txt, x, y, size, col, rot)}</g>', t, 'stamp', .3)); return sh
    return g
def ECHO(fn, word, t=.5):
    return W(fn, mg.EchoWords(word, t))
def LETTERS(word='PIZZA HUT'):
    """El letrero de 8 letras: casillas que se llenan una por una."""
    out = []; ls = [c for c in word if c != ' ']; n = len(ls); w = 150; x0 = 960 - (n * w + 40) / 2
    for i, c in enumerate(ls):
        x = x0 + i * w + (40 if i >= 5 else 0)
        out.append((f'<g><rect x="{x}" y="470" width="{w-16}" height="190" rx="12" fill="#fff1e0" stroke="#141414" stroke-width="6"/>'
                    f'<text x="{x+(w-16)/2}" y="615" text-anchor="middle" font-family="YLT Display" font-size="150" fill="#C4142A">{c}</text></g>', .35 + .16 * i, 'pop'))
    return out
S = [
# ===================== GANCHO 0:00–1:13 · apertura: cifra/fecha gigante + sello (McD abrió con escena, KFC con mapa) =====================
(0.0, ST(lambda a, b: datacard(a, b, 'PRIMERO DE SEPTIEMBRE', '2026', 'EL DÍA QUE PIZZA HUT CAMBIÓ DE DUEÑO', '', flash=True), 'VENDIDA', 1430, 820, 1.1, 92)),
("Ese día, Pizza Hut dejó de pertenecer", lambda a, b: deco(scene(a, b, 'roof', [G(420, 'neutral', s=1.05, col='#3a2a30'), EX(1480, 'sly', True, s=1.3)], hud=H(lo=('PIZZA HUT', 'DEJÓ DE PERTENECER A SU DUEÑA'))), ['pizza', 'key'])),
("la tuvo durante casi 30 años", RM('fachada_techo_rojo_clasica', 'Restaurante Pizza Hut clásico de techo rojo, fachada exterior de día (toma estable o acercamiento lento).', 'Pizza Hut red roof restaurant exterior', P + ' · ' + PROP, text='CASI 30 AÑOS', icon='roof')),
("Jan Brands, la misma dueña", lambda a, b: deco(paper(a, b, 'YAM BRANDS', 'LA MISMA DUEÑA DE KFC Y TACO BELL', [], flash=True), [('roof', 420, 620, 230), ('nuggets', 960, 620, 230), ('taco', 1500, 620, 230)], [('PIZZA HUT', 420, 850), ('KFC', 960, 850), ('TACO BELL', 1500, 850)])),
("la vendió completa", lambda a, b: mascot_scene(a, b, 'LA VENDIÓ', 'COMPLETA', 'shock')),
("Y uno de sus nuevos dueños", RM('firma_inversion_oficinas', 'Edificio de oficinas de vidrio de una firma de inversión o sala de juntas moderna (sin logos).', 'private equity office building glass; boardroom modern', text='SUS NUEVOS DUEÑOS', icon='building')),
("de una cadena de gimnasios", lambda a, b: deco(paper(a, b, 'TAMBIÉN ES DUEÑA DE...', '', [(STAMP('✓', 560, 720, 120, '#27D36A'), .3, 'stamp'), (STAMP('✓', 1360, 720, 120, '#27D36A'), .8, 'stamp')]), [('dumbbell', 560, 560, 250), ('coffin', 1360, 560, 250)], [('GIMNASIOS', 560, 880), ('ATAÚDES', 1360, 880, '#FF3448')])),
("y de un fabricante de ataúdes", lambda a, b: ECHO(lambda a_, b_: closeup(a_, b_, 'stage', 'focus', look=.4), 'ATAÚDES', .25)(a, b)),
("La pizzería más famosa del mundo", RM('pizza_queso_estirandose', 'Rebanada de pizza de pepperoni levantándose con queso estirado, cámara lenta (genérica).', 'pizza cheese pull slow motion pepperoni', text='LA MÁS FAMOSA DEL MUNDO', icon='pizza')),
("ya ni siquiera es de quienes la hicieron grande", ST(lambda a, b: scene(a, b, 'roof', [BRO(640, 'neutral', s=1.2), BRO(860, 'neutral', s=1.2), EX(1380, 'sly', True, s=1.35)], hud=H(co='YA NI SIQUIERA ES SUYA')), 'SE VENDE', 1450, 420, .7, 88)),
("y no fue de un día para otro", lambda a, b: deco(scene(a, b, 'office', [EX(900, 'neutral', s=1.4)], hud=H(co='NO FUE DE UN DÍA PARA OTRO')), ['calendar', 'chart_down'])),
("Pizza Hut llevaba diez trimestres", lambda a, b: linechart(a, b, 'PIZZA HUT · VENTAS EN EE. UU.', [.86, .8, .82, .74, .7, .66, .6, .55, .47, .4, .32], ['', '', '', '', '', '', '', '', '', '', ''], '', col=CORAL, marks=((10, '10 TRIMESTRES SEGUIDOS VENDIENDO MENOS'),))),
("Cerró cientos de restaurantes", RM('restaurante_cerrado_letrero', 'Restaurante cerrado: ventanas tapadas o letrero de "closed" en la puerta (sin logos legibles).', 'closed restaurant sign door; boarded up restaurant', text='CERRÓ CIENTOS', icon='store_small')),
("Perdió su corona contra un rival", ST(lambda a, b: deco(paper(a, b, 'PERDIÓ SU CORONA', 'ANTE UN RIVAL CON ~2,000 LOCALES MENOS', []), [('crown', 960, 600, 300)]), '✗', 1240, 560, 1.0, 120)),
("y uno de sus operadores más grandes", lambda a, b: deco(film(a, b, 'BANCARROTA', 'UNO DE SUS OPERADORES MÁS GRANDES', 'REC', ''), [('gavel', 1650, 300, 180)])),
("Hoy te voy a contar cómo la marca del techo rojo", RM('techo_rojo_atardecer', 'Restaurante de techo rojo inclinado al atardecer o de noche con luces encendidas.', 'Pizza Hut red roof sunset night', P + ' · ' + PROP, text='LA REINA DE LA PIZZA', icon='crown')),
("a ser la marca que su propio dueño ya no quiso", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'sly', s=1.4)], [(bub(900, 320, 'YA NO LA QUIERO', 44), .4)]), ['roof', 'broken_heart'])),
("Te voy a contar por qué ese techo", lambda a, b: deco(scene(a, b, 'roof', [], hud=H(co='SU GRAN ORGULLO')), [('roof', 330, 300, 200)], [('ESE TECHO', 1580, 280)])),
("terminó siendo su peor carga", lambda a, b: deco(scene(a, b, 'roof_closed', [G(600, 'angry', s=1.15)], hud=H(co='SU PEOR CARGA')), ['warning', 'bills'])),
("Y al final, te voy a mostrar algo", lambda a, b: mascot_scene(a, b, 'AL FINAL', 'ALGO QUE CASI NADIE SABE', 'sly')),
("que mientras Pizza Hut se encoge", lambda a, b: stage_cards(a, b, ('EE. UU.', 'SE ENCOGE', 'CIERRA RESTAURANTES', 'r'), ('MÉXICO', 'CRECE', 'JUSTO LO CONTRARIO', 'g'), 'DOS HISTORIAS', 'LA MISMA MARCA', mascot=False)),
("en México está haciendo justo lo contrario", RM('ciudad_mexico_calle_noche', 'Avenida de una ciudad mexicana de noche con comercios y gente (sin logos dominantes).', 'Mexico city street night shops people', P + ' · ' + PROP, text='EN MÉXICO', icon='mx_flag')),
("Pero primero, una pregunta", lambda a, b: deco(closeup(a, b, 'dining', 'focus', look=.5, hud=H(co='UNA PREGUNTA')), ['question'])),
("Cómo pierde el primer lugar", lambda a, b: deco(title_card(a, b, '¿CÓMO PIERDE EL\nPRIMER LUGAR?', 'roof', flash=True), [('trophy', 230, 250, 190), ('question', 1690, 840, 190)])),
("restaurantes que nadie", RM('carretera_restaurantes_aereo', 'Toma aérea de una avenida de EE. UU. con muchos restaurantes de comida rápida y estacionamientos.', 'aerial fast food restaurants strip USA', text='MÁS RESTAURANTES QUE NADIE', icon='store')),
("Para responderla", lambda a, b: deco(scene(a, b, 'dining', [C(720, 'smile', s=1.2), G(1180, 'smile', True, s=1.05, col='#6a4048')], hud=H(co='¿QUÉ VENDÍA REALMENTE?')), ['magnifier'])),
("Y no, no era pizza", ST(lambda a, b: deco(paper(a, b, 'Y NO...', 'NO ERA PIZZA', []), [('pizza', 960, 620, 300)]), '✗', 1080, 600, .5, 170)),
# ===================== 1958 · WICHITA (capítulo en papel) =====================
("Wichita, Kansas", lambda a, b: usmap(a, b, pins=[('wichita', 'WICHITA, KANSAS', '#ffcb2e')], hud=H(co='1958'), flash=True)),
("Dos hermanos, Dan y Frank", lambda a, b: deco(scene(a, b, 'street_plain', [BRO(760, 'smile', s=1.35), BRO(1080, 'smile', True, s=1.35)], hud=H(lo=('DAN Y FRANK CARNEY', 'DOS HERMANOS'))), ['pizza', 'book'])),
("estudiantes universitarios sin ninguna", RM('universidad_anos_50_archivo', 'Estudiantes universitarios de los años 50 en un campus (foto de archivo de dominio público).', '1950s college students campus photo public domain', ARCH, ext='jpg', text='ESTUDIANTES', icon='book', st='CERO EXPERIENCIA')),
("deciden abrir una pizzería", lambda a, b: deco(paper(a, b, 'DECIDEN ABRIR', 'UNA PIZZERÍA', []), [('store_small', 640, 610, 260), ('pizza', 1280, 610, 260)])),
("Frank tiene 19 años", lambda a, b: stage_cards(a, b, ('FRANK', '19', 'AÑOS', 'g'), ('DAN', '26', 'AÑOS', 'g'), 'LOS HERMANOS', '', mascot=False)),
("Su madre les presta 600 dólares", lambda a, b: deco(datacard(a, b, 'SU MADRE LES PRESTA', '$600', 'DÓLARES', 'WICHITA · 1958', bigcol=VERDE), ['bills', 'family'])),
("Con eso compran equipo usado", RM('horno_pizza_antiguo', 'Horno de pizza antiguo o equipo de cocina viejo de metal (archivo o genérico).', 'old pizza oven vintage kitchen equipment', text='EQUIPO USADO', icon='gear')),
("un pequeño local de ladrillo", RM('local_ladrillo_esquina', 'Pequeño local de ladrillo en una esquina de una ciudad de EE. UU. (estilo antiguo).', 'small brick building corner old town USA', text='UN LOCAL DE LADRILLO', icon='store_small', lo=('WICHITA, KANSAS', 'UN CRUCE MUY TRANSITADO'))),
("El nombre salió casi por accidente", lambda a, b: mascot_scene(a, b, 'POR ACCIDENTE', 'ASÍ NACIÓ EL NOMBRE', 'shock')),
("El letrero sólo tenía espacio", lambda a, b: paper(a, b, 'EL LETRERO', 'SOLO 8 LETRAS', LETTERS() + [(STAMP('✓', 1640, 820, 110, '#27D36A'), 2.2, 'stamp')], flash=True)),
("El negocio funcionó tan rápido", RM('pizza_saliendo_horno', 'Pizza saliendo del horno con pala, close (genérica).', 'pizza coming out of oven peel close up', text='FUNCIONÓ', icon='chart_up')),
("ya tenían varios locales", lambda a, b: usmap(a, b, pins=[('wichita', 'VARIOS LOCALES', '#ffcb2e')], dots=14, dots_col='#ffcb2e', hud=H(co='EN MENOS DE UN AÑO'))),
("la decisión que lo cambiaría todo", lambda a, b: deco(title_card(a, b, 'LA DECISIÓN QUE\nLO CAMBIÓ TODO', 'street_plain', flash=True), [('key', 230, 250, 190), ('store', 1690, 840, 190)])),
("Vender franquicias", lambda a, b: deco(paper(a, b, 'VENDER', 'FRANQUICIAS', []), [('key', 520, 610, 250), ('store', 1000, 610, 250), ('store', 1440, 610, 220)])),
("Otros emprendedores podían abrir", lambda a, b: deco(scene(a, b, 'street_plain', [G(520, 'smile', s=1.2), C(900, 'smile', s=1.3), G(1300, 'smile', True, s=1.2)], [(bub(980, 320, 'RECETA · NOMBRE · SISTEMA', 38), .5)], hud=H(lo=('OTROS EMPRENDEDORES', 'SU PROPIO PIZZA HUT'))), ['pizza'])),
("poniendo su propio dinero", RM('manos_dinero_contrato', 'Manos firmando un contrato y entregando dinero sobre una mesa (sin caras).', 'signing contract money hands table', text='SU PROPIO DINERO', icon='bills')),
("Y para que la reconocieran desde la carretera", RM('carretera_pov_auto', 'Carretera de EE. UU. vista desde un auto en movimiento (POV), de día.', 'driving highway POV USA', text='DESDE LA CARRETERA', icon='car')),
("la marca adoptó un edificio inconfundible", lambda a, b: deco(scene(a, b, 'roof', [WK(200, 700, s=1.2, t1=b - a)], hud=H(co='INCONFUNDIBLE')), ['roof'])),
("un techo rojo inclinado", RM('techo_rojo_close', 'Close del techo rojo inclinado de un Pizza Hut clásico (paneo de lado a lado).', 'Pizza Hut red roof close up', P + ' · ' + PROP, text='UN TECHO ROJO', icon='roof')),
("No necesitabas leer el letrero", lambda a, b: deco(scene(a, b, 'roof', [C(520, 'smile', s=1.3)], [(bub(600, 330, '¡AHÍ ESTÁ!', 50), .5)], hud=H(co='VEÍAS EL TECHO Y SABÍAS')), ['car'])),
("Con los años, ese techo se convirtió en el logo", RM('logo_techo_rojo_kit', 'Logo del techo rojo de Pizza Hut en caja, letrero o vaso (foto del kit de prensa).', 'Pizza Hut logo red roof press kit', KIT, ext='jpg', text='EL LOGO', icon='pizza_box')),
("Y hay un recuerdo que millones", lambda a, b: deco(scene(a, b, 'dining', [G(600, 'smile', s=.95, col='#6a4048'), G(820, 'smile', s=.9, col='#5a3a40'), C(1200, 'smile', True, s=1.25)], hud=H(co='UN RECUERDO')), ['family', 'star'])),
("programa escolar llamado Bookit", lambda a, b: deco(paper(a, b, 'UN PROGRAMA ESCOLAR', 'BOOK IT!', [], flash=True), [('book', 620, 620, 260), ('certificate', 1300, 620, 260)])),
("Si un niño cumplía su meta de lectura", RM('nino_leyendo_libro', 'Niño leyendo un libro con atención (genérico, de lado).', 'kid reading book', text='META DE LECTURA', icon='book')),
("ganaba una pizza personal gratis", lambda a, b: deco(datacard(a, b, 'SU PREMIO', 'GRATIS', 'UNA PIZZA PERSONAL', 'BOOK IT · DESDE MEDIADOS DE LOS 80', bigcol=VERDE), ['slice', 'certificate'])),
("Generaciones enteras de niños", RM('ninos_comiendo_pizza_mesa', 'Niños comiendo pizza en una mesa, alegres (genérico).', 'kids eating pizza table happy', text='GENERACIONES ENTERAS', icon='certificate')),
("La marca no sólo estaba en la calle", lambda a, b: paper(a, b, 'NO SOLO ESTABA...', '', [(STAMP('✓', 560, 640, 150, '#27D36A'), .4, 'stamp'), (STAMP('✓', 1360, 640, 150, '#27D36A'), 1.2, 'stamp'),
    (f'<text x="560" y="880" text-anchor="middle" font-family="YLT Display" font-size="76" fill="#141414">EN LA CALLE</text>', .5, 'pop'), (f'<text x="1360" y="880" text-anchor="middle" font-family="YLT Display" font-size="76" fill="#C4142A">EN LA INFANCIA</text>', 1.3, 'pop')])),
("Debajo de ese techo, Pizza Hut no vendía", lambda a, b: strike_list(a, b, '¿QUÉ VENDÍA?', ['SOLO PIZZA'], 'UN LUGAR', 'DEBAJO DE ESE TECHO')),
("un comedor familiar con mesas", lambda a, b: deco(scene(a, b, 'dining', [C(700, 'smile', s=1.2), G(1220, 'smile', True, s=1.15, col='#5a3a40')], hud=H(lo=('UN COMEDOR FAMILIAR', 'MESAS · JARRAS · VASOS ROJOS'))), ['soda'])),
("manteles acuadros", RM('mantel_cuadros_vasos_rojos', 'Mesa con mantel a cuadros rojos, jarra de refresco y vasos de plástico rojo (estilo pizzería clásica).', 'red checkered tablecloth red plastic cups pitcher pizza', text='MANTELES A CUADROS', icon='soda')),
("El lugar de los cumpleaños", RM('cumpleanos_infantil_pizza', 'Fiesta de cumpleaños infantil con pizza y pastel en un restaurante (genérico).', 'kids birthday party pizza restaurant', text='EL LUGAR DE LOS CUMPLEAÑOS', icon='family')),
("El lugar al que ibas a sentarte", lambda a, b: closeup(a, b, 'dining', 'smug', hud=H(co='SENTARTE Y QUEDARTE'))),
("Esa experiencia era su gran ventaja", lambda a, b: deco(stage_cards(a, b, ('SU GRAN VENTAJA', 'LA EXPERIENCIA', 'EL COMEDOR', 'g'), ('PERO...', 'UN COSTO', 'MUY ALTO', 'r'), 'EL COMEDOR FAMILIAR', '', mascot=False), [])),
("Edificios amplios, terrenos más grandes", lambda a, b: deco(paper(a, b, 'EL COSTO', '', []), [('building', 330, 580, 210), ('house', 760, 580, 210), ('people', 1180, 580, 210), ('bills', 1600, 580, 210)], [('EDIFICIOS AMPLIOS', 330, 820), ('TERRENOS GRANDES', 760, 820), ('MÁS EMPLEADOS', 1180, 820), ('MÁS GASTOS FIJOS', 1600, 820, '#FF3448')])),
("Mientras la gente quisiera salir a cenar", RM('familia_cenando_pizzeria', 'Familia cenando pizza en un restaurante, ambiente cálido.', 'family dinner pizza restaurant warm', text='VALÍA LA PENA', icon='pizza')),
# ===================== PEPSICO 1977–1997 (capítulo en película) =====================
("En 1977 llegó un comprador gigante", lambda a, b: deco(film(a, b, '1977', 'LLEGÓ UN COMPRADOR GIGANTE', 'PLAY', 'PEPSICO', flash=True), [('bag', 1650, 300, 180)])),
("Pepsico compró Pizza Hut", lambda a, b: deco(datacard(a, b, 'PEPSICO COMPRÓ PIZZA HUT', '$300 M', 'ALREDEDOR DE · DÓLARES', '1977'), ['bag', 'roof'])),
("Para Pepsico tenía sentido", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'sly', s=1.4)], [(bub(900, 320, '¡MÁS REFRESCOS!', 46), .4)]), ['soda', 'chart_up'])),
("Miles de mesas donde", RM('refresco_vaso_hielo', 'Refresco sirviéndose en un vaso con hielo, close (sin marca).', 'soda pouring glass ice close up', text='SUS REFRESCOS', icon='soda')),
("después compró también Taco Bell y KFC", lambda a, b: deco(paper(a, b, 'DESPUÉS COMPRÓ TAMBIÉN', '', []), [('roof', 420, 600, 230), ('taco', 960, 600, 230), ('nuggets', 1500, 600, 230)], [('PIZZA HUT', 420, 840), ('TACO BELL', 960, 840), ('KFC', 1500, 840)])),
("En 1997, Pepsico decidió salirse", lambda a, b: film(a, b, '1997', 'PEPSICO SE SALE DE LOS RESTAURANTES', 'REC', 'SEPARA A LAS 3')),
("la que hoy conocemos como Jam Brands", lambda a, b: deco(scene(a, b, 'office', [EX(960, 'smile', s=1.45)], hud=H(lo=('YAM BRANDS', 'UNA EMPRESA INDEPENDIENTE'))), [('roof', 300, 300, 180), ('taco', 1640, 300, 180), ('nuggets', 1680, 760, 180)])),
("Para entonces, la mayoría de los Pizza Hut", RM('dueno_pizzeria_local', 'Dueño de un restaurante de pizza en su local, revisando la cocina (sin logos, de espaldas o perfil).', 'pizza restaurant owner inside shop', text='FRANQUICIATARIOS', icon='store')),
("que pagan por usar la marca", lambda a, b: deco(paper(a, b, 'PAGAN POR LA MARCA...', 'PERO PONEN SU DINERO EN', []), [('store', 420, 620, 220), ('pizza', 960, 620, 220), ('people', 1500, 620, 220)], [('EL LOCAL', 420, 850), ('LOS HORNOS', 960, 850), ('LOS EMPLEADOS', 1500, 850)])),
("Ese modelo permite crecer muy rápido", lambda a, b: usmap(a, b, dots=180, dots_col='#ffcb2e', hud=H(co='CRECER MUY RÁPIDO'))),
("pero tiene una trampa", lambda a, b: deco(mascot_scene(a, b, 'UNA TRAMPA', 'EL MODELO DE FRANQUICIAS', 'sly'), ['warning'])),
("Cuando el mercado cambia", lambda a, b: deco(scene(a, b, 'office', [EX(600, 'angry', s=1.35), G(1150, 'neutral', True, s=1.15), G(1400, 'neutral', True, s=1.15), G(1640, 'neutral', True, s=1.1)], [(bub(680, 320, '¡CAMBIEN TODO!', 44), .4)], hud=H(lo=('NO PUEDE ORDENARLO', 'TIENE QUE CONVENCER')))))
,
("Tiene que convencer a miles de dueños", RM('reunion_empresarios', 'Reunión de empresarios en una sala, de espaldas o fuera de foco (sin logos).', 'business meeting room people discussing', text='CONVENCER A MILES', icon='handshake')),
("Y el mercado estaba a punto de cambiar", lambda a, b: deco(title_card(a, b, 'EL MERCADO ESTABA\nA PUNTO DE CAMBIAR', 'street_plain', flash=True), [('chart_down', 230, 250, 190), ('scooter', 1690, 840, 190)])),
("porque había otra cadena", lambda a, b: deco(scene(a, b, 'delivery', [G(1000, 'sly', s=1.25)], hud=H(co='NO QUERÍA QUE ENTRARAS')), ['scooter'])),
("Quería llegar a tu casa", RM('repartidor_moto_noche', 'Repartidor de pizza en moto de noche en la ciudad (sin logos).', 'pizza delivery scooter night city', text='LLEGAR A TU CASA', icon='scooter')),
# ===================== EL RIVAL (capítulo en película) =====================
("Dóminos nació alrededor del reparto", lambda a, b: deco(film(a, b, 'EL RIVAL', 'NACIÓ PARA EL REPARTO', 'REC', 'DÓMINOS', flash=True), [('scooter', 1650, 300, 180)])),
("Locales pequeños, pensados para cocinar", lambda a, b: deco(scene(a, b, 'delivery', [WK(1200, 400, s=1.2, t1=b - a)], hud=H(lo=('LOCALES PEQUEÑOS', 'COCINAR RÁPIDO · DESPACHAR'))), ['clock', 'pizza_box'])),
("eso parecía una desventaja", lambda a, b: stage_cards(a, b, ('PIZZA HUT', 'COMEDOR', 'AMBIENTE FAMILIAR', 'g'), ('DÓMINOS', 'REPARTO', '¿UNA DESVENTAJA?', 'r'), 'DURANTE AÑOS', '', mascot=False)),
("Y Dóminos tampoco fue", lambda a, b: mascot_scene(a, b, 'TAMPOCO', 'FUE SIEMPRE ADMIRADA', 'sly')),
("A finales de los 2000", lambda a, b: linechart(a, b, 'DÓMINOS · FINALES DE LOS 2000', [.78, .7, .62, .5, .36], ['', '', '', '', ''], '', col=CORAL, marks=((4, 'SUS VENTAS CAÍAN'),))),
("en sus propios estudios de mercado", RM('estudio_mercado_grupo', 'Grupo de personas probando comida en una mesa de estudio de mercado (de espaldas o sin caras claras).', 'focus group tasting food table', text='COSAS MUY DURAS', icon='magnifier')),
("Uno llegó a comparar su masa", lambda a, b: deco(paper(a, b, 'SU MASA', '= CARTÓN', [(STAMP('✗', 1500, 820, 100), 1.0, 'stamp')]), [('slice', 640, 610, 260), ('cardboard', 1280, 610, 260)])),
("En diciembre de 2009, Dóminos hizo algo", lambda a, b: film(a, b, '2009', 'ALGO QUE CASI NINGUNA MARCA SE ATREVE', 'REC', 'DICIEMBRE', flash=True)),
("Lanzó una campaña nacional", RM('camara_grabando_set', 'Cámara de video profesional grabando en un set (sin logos ni personas reconocibles).', 'professional video camera filming set', text='FRENTE A LA CÁMARA', icon='tv')),
("Y anunció que había cambiado por completo", lambda a, b: paper(a, b, 'CAMBIÓ SU RECETA', 'POR COMPLETO', [(STAMP('✓', 420, 640, 130, '#27D36A'), .5, 'stamp'), (STAMP('✓', 960, 640, 130, '#27D36A'), 1.0, 'stamp'), (STAMP('✓', 1500, 640, 130, '#27D36A'), 1.5, 'stamp'),
    ('<text x="420" y="860" text-anchor="middle" font-family="YLT Display" font-size="80" fill="#141414">LA MASA</text>', .55, 'pop'), ('<text x="960" y="860" text-anchor="middle" font-family="YLT Display" font-size="80" fill="#141414">LA SALSA</text>', 1.05, 'pop'), ('<text x="1500" y="860" text-anchor="middle" font-family="YLT Display" font-size="80" fill="#141414">EL QUESO</text>', 1.55, 'pop')])),
("Funcionó", lambda a, b: deco(datacard(a, b, 'PRIMEROS 3 MESES DE 2010', '+14.3 %', 'VENTAS COMPARABLES · EE. UU.', 'DÓMINOS', bigcol=VERDE, flash=True), ['chart_up', 'star'])),
("Y luego aplicó esa misma mentalidad", RM('app_pedido_pizza_celular', 'Mano pidiendo pizza en una app del celular (pantalla genérica, sin marcas).', 'ordering pizza app phone hand', text='LA FORMA DE PEDIR', icon='phone')),
("Su aplicación, su página", lambda a, b: deco(paper(a, b, 'PEDIR DESDE...', 'TODO', []), [('phone', 330, 600, 200), ('tv', 760, 600, 200), ('watch', 1180, 600, 200), ('car', 1600, 600, 200)], [('APP Y PÁGINA', 330, 830), ('TELEVISORES', 760, 830), ('RELOJES', 1180, 830), ('AUTOMÓVILES', 1600, 830)])),
("Cada opción hacía más fácil", RM('boton_pedir_otra_vez', 'Dedo tocando el botón de "pedir otra vez" en una app de comida (pantalla genérica).', 'reorder button food app phone tap', text='MÁS FÁCIL VOLVER A PEDIR', icon='phone')),
("Lanzó su programa de", RM('app_puntos_recompensas', 'Celular mostrando puntos o recompensas en una app genérica.', 'loyalty rewards app phone points', text='PROGRAMA DE LEALTAD', icon='star')),
("Y convenció a sus franquiciatarios de remodelar", RM('remodelacion_local_pequeno', 'Remodelación de un local comercial pequeño (obreros, herramientas, sin logos).', 'small shop renovation construction', text='REMODELAR PARA EL REPARTO', icon='gear')),
("Pizza Hut también tenía reparto", lambda a, b: paper(a, b, 'PIZZA HUT TAMBIÉN TENÍA', '', [(STAMP('✓', 420, 620, 120, '#27D36A'), .3, 'stamp'), (STAMP('✓', 960, 620, 120, '#27D36A'), .7, 'stamp'), (STAMP('✓', 1500, 620, 120, '#27D36A'), 1.1, 'stamp'),
    ('<text x="420" y="840" text-anchor="middle" font-family="YLT Display" font-size="72" fill="#141414">REPARTO</text>', .35, 'pop'), ('<text x="960" y="840" text-anchor="middle" font-family="YLT Display" font-size="72" fill="#141414">APLICACIÓN</text>', .75, 'pop'), ('<text x="1500" y="840" text-anchor="middle" font-family="YLT Display" font-size="72" fill="#141414">PROMOCIONES</text>', 1.15, 'pop')])),
("Pero cargaba con miles de comedores", lambda a, b: deco(scene(a, b, 'roof', [], hud=H(co='MILES DE COMEDORES')), ['empty_chair', 'roof'], [('PARA OTRA ÉPOCA', 1560, 860)])),
("Edificios pensados para que", RM('comedor_restaurante_vacio', 'Comedor de restaurante vacío con mesas y sillas (luz tenue).', 'empty restaurant dining room tables', text='PARA SENTARSE', icon='empty_chair')),
("en un mundo que cada vez más pedía", RM('sillon_pidiendo_celular', 'Persona en el sillón pidiendo comida desde el celular (sin caras claras).', 'person couch ordering food phone', text='DESDE EL SILLÓN', icon='phone')),
("Piénsalo como dos negocios", lambda a, b: stage_cards(a, b, ('NEGOCIO 1', 'UN SALÓN', 'TERRENO · MESAS · MESEROS', 'r'), ('NEGOCIO 2', 'UN CUARTO', 'HORNOS Y UNA PUERTA', 'g'), 'MISMA PIZZA', 'DISTINTA RENTA', mascot=False)),
("Uno paga por un terreno grande", lambda a, b: deco(scene(a, b, 'dining', [G(700, 'neutral', s=1.15, col='#1c1c22'), G(1250, 'neutral', True, s=1.15, col='#1c1c22')], hud=H(lo=('NEGOCIO 1', 'TERRENO · ESTACIONAMIENTO · MESEROS'))), ['house', 'bills'])),
("El otro paga por un cuarto con", lambda a, b: deco(scene(a, b, 'delivery', [], hud=H(lo=('NEGOCIO 2', 'UN CUARTO CON HORNOS'))), ['scooter', 'pizza_box'])),
("Cuando la gente come en el salón", ST(lambda a, b: scene(a, b, 'dining', [C(500, 'smile', s=1.15), G(800, 'smile', s=1.05), G(1200, 'smile', True, s=1.1), G(1500, 'smile', True, s=1.05)], hud=H(co='EL PRIMERO GANA')), '✓', 1650, 300, .5, 110, '#27D36A')),
("Cuando la gente pide desde su casa", lambda a, b: deco(scene(a, b, 'dining', [], hud=H(co='PAGANDO POR UN SALÓN VACÍO')), ['empty_chair', 'bills'], [('SALÓN VACÍO', 960, 300, '#FF3448')])),
("Y Dóminos fue todavía más lejos", lambda a, b: mascot_scene(a, b, 'MÁS LEJOS', 'DÓMINOS NO SE DETUVO', 'shock')),
("Empezó a abrir tiendas muy cerca", lambda a, b: usmap(a, b, dots=260, dots_col='#ff3448', hud=H(co='TIENDAS MUY CERCA UNAS DE OTRAS'))),
("La idea era simple", lambda a, b: (lambda sh: (sh.layers.append(mg.Route([(420, 620), (960, 520), (1500, 620)], t_in=.4, dur=.8)), sh)[1])(deco(paper(a, b, 'LA IDEA ERA SIMPLE', 'MÁS CERCA = MÁS RÁPIDO', []), [('store_small', 420, 640, 220), ('clock', 960, 520, 160), ('house', 1500, 640, 220)]))),
("caliente llega tu pizza", RM('caja_pizza_vapor', 'Caja de pizza abriéndose con vapor saliendo (genérica).', 'pizza box opening steam hot', text='MÁS CALIENTE', icon='pizza_box')),
("Y menos razones tienes", RM('pizza_entregada_puerta', 'Pizza entregada en la puerta de una casa (manos recibiendo la caja).', 'pizza delivered front door hands box', text='MENOS RAZONES PARA CAMBIAR', icon='house')),
("Y luego llegó otro golpe", lambda a, b: deco(title_card(a, b, 'OTRO GOLPE', 'street_plain', flash=True), [('warning', 230, 250, 190), ('phone', 1690, 840, 190)])),
("Las aplicaciones de entrega", RM('repartidor_app_mochila', 'Repartidor de app con mochila térmica en bicicleta o moto (sin logos visibles).', 'food delivery rider thermal backpack', text='APPS DE ENTREGA', icon='phone')),
("cualquier pizzería de", lambda a, b: deco(scene(a, b, 'street', [WK(300, 1500, s=1.2, t1=b - a)], hud=H(lo=('CUALQUIER PIZZERÍA DE BARRIO', 'SIN UN SOLO REPARTIDOR PROPIO'))), ['store_small', 'scooter'])),
("La ventaja de entregar a domicilio", lambda a, b: deco(paper(a, b, 'LA VENTAJA DE UNOS CUANTOS', 'SE VOLVIÓ DE TODOS', []), [('scooter', 600, 620, 240), ('people', 1320, 620, 240)])),
("Y Pizza Hut quedó en medio", lambda a, b: stage_cards(a, b, ('EL COMEDOR', 'YA NO', 'LA COMODIDAD DE ANTES', 'r'), ('EL REPARTO', 'NO ERA', 'LA MÁS RÁPIDA', 'r'), 'QUEDÓ EN MEDIO', '', mascot=False)),
("En febrero de 2018 llegó la respuesta", lambda a, b: film(a, b, '2018', 'LLEGÓ LA RESPUESTA', 'REC', 'FEBRERO', flash=True)),
("Dóminos anunció que con ventas mundiales", lambda a, b: deco(datacard(a, b, 'DÓMINOS · VENTAS MUNDIALES 2017', '$12,200 M', 'ALREDEDOR DE · DÓLARES', ''), ['crown', 'pizza_box'])),
("era la cadena de pizzas más grande", lambda a, b: deco(mascot_scene(a, b, 'LA MÁS GRANDE', 'DEL MUNDO · DÓMINOS', 'shock'), ['crown', 'trophy'])),
("Pizza Hut había vendido unos", lambda a, b: bars(a, b, 'VENTAS MUNDIALES · 2017', [('DÓMINOS', 12.2, TURQ, '~$12,200 M'), ('PIZZA HUT', 12.03, CORAL, '~$12,030 M')], 'MILLONES DE DÓLARES')),
("Y aquí está el detalle más brutal", lambda a, b: ECHO(lambda a_, b_: closeup(a_, b_, 'stage', 'angry', hud=H(co='EL DETALLE MÁS BRUTAL')), 'BRUTAL', .3)(a, b)),
("Pizza Hut seguía teniendo más restaurantes", lambda a, b: bars(a, b, 'RESTAURANTES · FIN DE 2017', [('PIZZA HUT', 16.7, CORAL, '+16,700'), ('DÓMINOS', 14.8, TURQ, '~14,800')], '', flash=True)),
("Pizza Hut perdió la corona teniendo", lambda a, b: deco(datacard(a, b, 'PERDIÓ LA CORONA CON', '~2,000', 'RESTAURANTES MÁS QUE SU RIVAL', ''), ['crown', 'broken_heart'])),
("Si te gusta ver cómo caen los gigantes", RM('pizza_rebanada_camara_lenta', 'Rebanada de pizza cayendo o girando en cámara lenta (genérica).', 'pizza slice falling slow motion', text='¿TE GUSTA ESTO?', sub=.5)),
("Ser el número uno no es solo orgullo", lambda a, b: deco(paper(a, b, 'SER EL NÚMERO UNO', 'ES PODER', []), [('trophy', 960, 470, 180), ('factory', 420, 690, 190), ('tv', 960, 740, 170), ('store', 1500, 690, 190)], [('PROVEEDORES', 420, 900), ('PUBLICIDAD', 960, 920), ('FRANQUICIATARIOS', 1500, 900)])),
("Y Pizza Hut lo acababa de perder", lambda a, b: closeup(a, b, 'roof', 'angry', hud=H(co='LO ACABABA DE PERDER'))),
("Pero lo que vino después fue peor", lambda a, b: deco(title_card(a, b, 'LO QUE VINO\nDESPUÉS FUE PEOR', 'roof_closed', flash=True), [('chart_down', 230, 250, 190), ('warning', 1690, 840, 190)])),
("los primeros en sentirlo", lambda a, b: strike_list(a, b, '¿QUIÉN LO SIENTE PRIMERO?', ['LOS EJECUTIVOS'], 'LOS DUEÑOS DE LOS RESTAURANTES', 'CUANDO UNA MARCA PIERDE FUERZA')),
("Y ahora te quiero preguntar", lambda a, b: mascot_scene(a, b, 'UNA PREGUNTA', 'PARA TI', 'smug')),
("Cuando pides pizza", lambda a, b: W(lambda a_, b_: deco(paper(a_, b_, 'CUANDO PIDES PIZZA', '¿QUÉ ELIGES?', [], flash=True), [('roof', 330, 560, 200), ('pizza_box', 760, 560, 200), ('coin', 1180, 560, 200), ('store_small', 1600, 560, 200)], [('PIZZA HUT', 330, 780), ('DÓMINOS', 760, 780), ('LITTLE CAESARS', 1180, 780), ('LA DE TU COLONIA', 1600, 780)]), COM(2.2))(a, b)),
("Escríbelo en los comentarios", RM('amigos_compartiendo_pizza', 'Amigos compartiendo pizza en casa (manos tomando rebanadas, sin caras claras).', 'friends sharing pizza home hands', text='¿CUÁL ELIGES TÚ?', icon='pizza', com=.3)),
("repetida millones de veces", lambda a, b: deco(scene(a, b, 'street_plain', [G(320, 'neutral', s=1.0), C(620, 'smile', s=1.15), G(920, 'neutral', s=1.05), G(1240, 'smile', True, s=1.1), G(1560, 'neutral', True, s=1.0)], hud=H(co='MILLONES DE VECES')), ['people'])),
# ===================== NPC · EL GIGANTE DENTRO DEL GIGANTE =====================
("Durante décadas, uno de los", lambda a, b: deco(paper(a, b, 'DURANTE DÉCADAS', 'NPC INTERNATIONAL', [], flash=True), [('building', 960, 640, 280)])),
("Empezó en 1962 con un solo", lambda a, b: deco(datacard(a, b, '1962', '1', 'UN SOLO RESTAURANTE FRANQUICIADO', 'NPC INTERNATIONAL'), ['store_small', 'calendar'])),
("y con los años se convirtió en el franquiciatario", RM('oficinas_corporativas_medianas', 'Edificio de oficinas corporativo mediano en EE. UU. (toma desde abajo, sin logos).', 'corporate office building low angle USA', text='EL MÁS GRANDE', icon='building', st='FRANQUICIATARIO')),
("Llegó a operar 1.227", lambda a, b: usmap(a, b, dots=150, dots_col='#ff3448', hud=H(c=('1,227', 'PIZZA HUT OPERADOS POR NPC')))),
("alrededor de una quinta parte", lambda a, b: donut(a, b, 20, 'DE TODOS LOS DE EE. UU.', 'ALREDEDOR DE', icons=['roof'], big='1/5')),
("Además, operaba cientos de restaurantes", RM('hamburguesa_restaurante_generico', 'Hamburguesa con papas en una charola de restaurante de comida rápida (genérica, sin logo).', 'burger fries tray fast food generic', text="Y CIENTOS DE WENDY'S", icon='burger')),
("Un gigante dentro del gigante", lambda a, b: deco(title_card(a, b, 'UN GIGANTE DENTRO\nDEL GIGANTE', 'roof', flash=True), [('building', 230, 250, 190), ('roof', 1690, 840, 190)])),
("El 1 de julio de 2020", ST(lambda a, b: deco(paper(a, b, '1 DE JULIO DE 2020', 'NPC SE DECLARA EN', []), [('gavel', 960, 560, 230)]), 'BANCARROTA', 960, 830, .9, 110)),
("con alrededor de 903 millones", lambda a, b: deco(datacard(a, b, 'DEUDAS DE NPC', '$903 M', 'ALREDEDOR DE · DÓLARES', '2020'), ['bills', 'chart_down'])),
("Ojo, la deuda era del operador", lambda a, b: stage_cards(a, b, ('EL OPERADOR', 'DEUDA', 'NPC', 'r'), ('LA MARCA', 'SIN DEUDA', 'PIZZA HUT', 'g'), 'OJO', '', mascot=False)),
("Y las causas fueron varias", lambda a, b: deco(paper(a, b, 'LAS CAUSAS', '', []), [('bills', 330, 580, 200), ('people', 760, 580, 200), ('down_arrow', 1180, 580, 200), ('germ', 1600, 580, 200)], [('DEUDA ENORME', 330, 810), ('COSTOS LABORALES', 760, 810), ('MENOS CLIENTES', 1180, 810), ('LA PANDEMIA', 1600, 810)])),
("Pero dentro de esa mezcla", RM('pizzeria_interior_pocos_clientes', 'Interior de un restaurante de pizza con muy pocos clientes (sin logos).', 'empty pizza restaurant interior few customers', text='BAJO DESEMPEÑO', icon='chart_down')),
("En agosto de ese año", lambda a, b: deco(datacard(a, b, 'AGOSTO DE 2020 · HASTA', '300', 'RESTAURANTES A CERRAR', 'PIZZA HUT Y NPC'), ['roof', 'down_arrow'])),
("la gran mayoría eran locales con comedor", lambda a, b: deco(scene(a, b, 'roof_closed', [], hud=H(lo=('LOCALES CON COMEDOR', 'LA GRAN MAYORÍA'))), ['empty_chair'])),
("Y la prensa especializada reportó", RM('techo_rojo_abandonado', 'Edificio con el clásico techo rojo abandonado o convertido en otro negocio.', 'abandoned Pizza Hut building red roof', P + ' · ' + PROP, text='EL CLÁSICO TECHO ROJO', icon='roof')),
("Lo que pasó después lo dice todo", lambda a, b: mascot_scene(a, b, 'LO DICE TODO', 'LO QUE PASÓ DESPUÉS', 'smug')),
("Flynn Restaurant Group", lambda a, b: ticket(a, b, [('COMPRADOR: FLYNN', '2021'), ('PIZZA HUT', '937')], '~$522 M', 'PRECIO', 'LA COMPRA', stamp='937', icons=['roof'])),
("Y su director general lo explicó", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'sly', s=1.4)], [(bub(900, 300, 'EL SUEÑO DE CUALQUIER RESTAURANTERO', 34), .4)], hud=H(co='SIN RODEOS')), ['store'])),
("Y la única forma de lograrlo", lambda a, b: ECHO(lambda a_, b_: closeup(a_, b_, 'stage', 'smug', shirt=EJEC, hud=H(co='LA ÚNICA FORMA')), 'BANCARROTA', .4)(a, b)),
("y aquí aparece la contradicción", lambda a, b: deco(title_card(a, b, 'LA CONTRADICCIÓN\nMÁS REVELADORA', 'roof_night', flash=True), [('question', 230, 250, 190), ('roof', 1690, 840, 190)])),
("Apenas un año antes, en 2019", lambda a, b: film(a, b, '2019', 'REGRESA EL LOGO DEL TECHO ROJO', 'PLAY', 'NOSTALGIA')),
("apostando por la nostalgia", RM('caja_pizza_logo_retro', 'Caja de pizza con el logo retro del techo rojo (kit de prensa de Pizza Hut).', 'Pizza Hut retro logo box 2019', KIT, ext='jpg', text='NOSTALGIA', icon='pizza_box')),
("El techo volvía a las cajas", lambda a, b: deco(paper(a, b, 'EL TECHO VOLVÍA', '', []), [('pizza_box', 420, 600, 230), ('tv', 960, 600, 230), ('people', 1500, 600, 230)], [('A LAS CAJAS', 420, 840), ('A LOS ANUNCIOS', 960, 840), ('A LOS UNIFORMES', 1500, 840)])),
("Y al mismo tiempo, en la vida real", ST(lambda a, b: scene(a, b, 'roof_closed', [], hud=H(lo=('EN LA VIDA REAL', 'LOS TECHOS ROJOS CERRABAN POR CIENTOS'))), 'CERRADO', 1500, 330, .6, 90)),
("Era como pintar de nuevo la fachada", RM('pintando_fachada_rodillo', 'Persona pintando la fachada de una casa con rodillo (de espaldas).', 'painting house facade roller', text='PINTAR LA FACHADA', icon='house')),
("mientras por dentro se están vendiendo", RM('mudanza_muebles_saliendo', 'Muebles saliendo de una casa (mudanza), cajas y sillas en la banqueta.', 'moving furniture out of house', text='VENDIENDO LOS MUEBLES', icon='empty_chair')),
("Por fuera, la nostalgia", lambda a, b: stage_cards(a, b, ('POR FUERA', 'NOSTALGIA', 'EL LOGO', 'g'), ('POR DENTRO', 'CIERRES', 'LOS EDIFICIOS', 'r'), 'LA CONTRADICCIÓN', '', mascot=False)),
("Y no fue un caso aislado", lambda a, b: mascot_scene(a, b, 'NO FUE UN', 'CASO AISLADO', 'angry')),
("En 2024, otro franquiciatario", lambda a, b: deco(datacard(a, b, '2024 · OTRO FRANQUICIATARIO', '~140', 'PIZZA HUT · EN BANCARROTA', 'EE. UU.'), ['gavel', 'roof'])),
("En 2025, el operador de sus restaurantes en Reino Unido", lambda a, b: worldmap(a, b, hi=[('United Kingdom', '#7a1022')], pins=[('uk', 'REINO UNIDO', '#ffcb2e')], hud=H(co='2025'))),
("y 68 locales cerraron", RM('calle_reino_unido_locales', 'Calle comercial de Reino Unido con locales cerrados o con letreros de "to let".', 'UK high street closed shops to let', text='68 LOCALES CERRARON', icon='uk_flag')),
("Mientras tanto, en Estados Unidos", lambda a, b: deco(scene(a, b, 'roof_closed', [G(1300, 'angry', True, s=1.2)], hud=H(co='LAS VENTAS SEGUÍAN CAYENDO')), ['chart_down', 'us_flag'])),
("las ventas comparables de Pizza Hut bajaron", lambda a, b: bars(a, b, 'PIZZA HUT · VENTAS COMPARABLES EE. UU.', [('2024', 3, CORAL, '−3 %'), ('2025', 5, CORAL, '−5 %')], '', flash=True)),
("Y la cifra más incómoda", lambda a, b: closeup(a, b, 'office', 'focus', look=-.5, hud=H(co='LA CIFRA MÁS INCÓMODA'))),
("Taco Bell, de la misma empresa", lambda a, b: bars(a, b, '2025 · VENTAS COMPARABLES EE. UU.', [('TACO BELL', 7, VERDE, '+7 %'), ('PIZZA HUT', 5, CORAL, '−5 %')], 'LA MISMA EMPRESA DUEÑA')),
("Mismo dueño", lambda a, b: deco(paper(a, b, 'TODO IGUAL...', '', []), [('building', 420, 600, 220), ('up_arrow', 960, 600, 220), ('people', 1500, 600, 220)], [('MISMO DUEÑO', 420, 840), ('MISMA INFLACIÓN', 960, 840), ('MISMOS CLIENTES', 1500, 840)])),
("Una marca crecía con fuerza", lambda a, b: stage_cards(a, b, ('TACO BELL', 'CRECÍA', 'CON FUERZA', 'g'), ('PIZZA HUT', 'PERDÍA', 'TERRENO', 'r'), '¿POR QUÉ?', '', mascot=False)),
("Y qué tenía Taco Bell", lambda a, b: deco(title_card(a, b, '¿QUÉ TENÍA TACO BELL\nQUE PIZZA HUT NO?', 'street_plain', flash=True), [('taco', 230, 250, 190), ('roof', 1690, 840, 190)])),
("Restaurantes pequeños con ventanilla", RM('autoservicio_ventanilla_noche', 'Ventanilla de autoservicio (drive-thru) de noche con un auto pidiendo (sin logos).', 'drive thru window night car', text='VENTANILLA DE AUTOSERVICIO', icon='car')),
("Un menú lleno de productos baratos", RM('tacos_comida_rapida_baratos', 'Tacos o burritos de comida rápida en charola (genéricos).', 'fast food tacos burritos tray', text='PRODUCTOS BARATOS', icon='taco')),
("Clientes jóvenes que llegan en la noche", RM('jovenes_auto_noche_comida', 'Jóvenes en un auto de noche comiendo comida rápida (sin caras claras).', 'young people car night fast food', text='EN LA NOCHE, SIN BAJARSE', icon='car')),
("Es decir, todo lo contrario", ST(lambda a, b: scene(a, b, 'dining', [], hud=H(co='TODO LO CONTRARIO')), '✗', 1640, 320, .4, 120)),
("Bajo el mismo techo corporativo", lambda a, b: stage_cards(a, b, ('LA VIDA DE HOY', 'GANABA', 'TACO BELL', 'g'), ('LA VIDA DE ANTES', 'PERDÍA', 'PIZZA HUT', 'r'), 'BAJO EL MISMO TECHO', '', mascot=False)),
("Si esta historia te está gustando", RM('pizza_entrando_horno_pala', 'Pizza entrando a un horno con pala, llamas al fondo (genérica).', 'pizza into oven peel flames', text='ES GRATIS', icon='star', sub=.3)),
("y lo que viene es el momento exacto", lambda a, b: mascot_scene(a, b, 'EL MOMENTO EXACTO', 'EN QUE SU PROPIO DUEÑO SE RINDIÓ', 'shock')),
# ===================== LA VENTA (capítulo en título oscuro) =====================
("En noviembre de 2025", lambda a, b: deco(film(a, b, '2025', 'REVISIÓN DE OPCIONES ESTRATÉGICAS', 'REC', 'NOVIEMBRE', flash=True), [('magnifier', 1650, 300, 180)])),
("En el lenguaje de las grandes empresas", lambda a, b: strike_list(a, b, '"REVISIÓN DE OPCIONES"', ['REVISAR', 'MEJORAR'], 'ESTAMOS PENSANDO EN VENDER', 'EN EL LENGUAJE DE LAS EMPRESAS')),
("Y la propia compañía dejó ver por qué", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'neutral', s=1.4)], [(bub(900, 320, 'OTRO TIPO DE DUEÑO', 44), .4)]), ['key', 'roof'])),
("En febrero de 2026 llegó otra señal", lambda a, b: usmap(a, b, dots=110, dots_col='#ff3448', hud=H(c=('~250', 'PIZZA HUT A CERRAR · 1.ª MITAD DE 2026'), co='FEBRERO 2026'))),
("Y los documentos oficiales de franquicia", RM('documentos_hojas_close', 'Documentos impresos pasando página o pila de hojas, close (sin texto legible).', 'documents paperwork close up pages', text='DOCUMENTOS OFICIALES', icon='news')),
("En 2025 Pizza Hut cerró 261", lambda a, b: stage_cards(a, b, ('CERRÓ', '261', 'RESTAURANTES', 'r'), ('ABRIÓ', '55', 'RESTAURANTES', 'g'), 'EE. UU. · 2025', '', mascot=False)),
("Dos años antes había abierto", lambda a, b: bars(a, b, 'APERTURAS DE PIZZA HUT EN EE. UU.', [('2023', 155, TURQ, '155'), ('2024', 89, TURQ, '89'), ('2025', 55, CORAL, '55')], 'DOCUMENTOS DE FRANQUICIA')),
("Cada año menos", lambda a, b: deco(paper(a, b, 'CADA AÑO', 'MENOS APERTURAS · MÁS CIERRES', []), [('down_arrow', 640, 620, 240), ('up_arrow', 1280, 620, 240)], [('APERTURAS', 640, 860), ('CIERRES', 1280, 860, '#FF3448')])),
("Y en 2026, los cierres se aceleraron", lambda a, b: deco(title_card(a, b, '2026: LOS CIERRES\nSE ACELERAN', 'roof_closed', flash=True), [('chart_down', 230, 250, 190), ('roof', 1690, 840, 190)])),
("Hasta el 6 de marzo", lambda a, b: stage_cards(a, b, ('HASTA EL 6 DE MARZO', '127', 'CERRADOS', 'r'), ('5 MESES DESPUÉS', '+148', 'CERRADOS', 'r'), '2026', '', mascot=False)),
("10 trimestres seguidos de caída", lambda a, b: film(a, b, '10', 'TRIMESTRES SEGUIDOS DE CAÍDA', 'REC', '2 AÑOS Y MEDIO')),
("cada vez que la empresa presentaba", RM('pantalla_graficas_rojo', 'Pantalla con gráficas financieras en rojo (genérica, sin logos).', 'financial charts red screen stock', text='MENOS QUE EL AÑO ANTERIOR', icon='chart_down')),
("Y una pregunta flotaba", lambda a, b: closeup(a, b, 'office', 'focus', shirt=EJEC, neural=True, hud=H(co='¿QUIÉN COMPRA UNA MARCA ASÍ?'))),
("El 16 de junio de", lambda a, b: deco(film(a, b, '16 JUN', 'YAM BRANDS VENDERÍA PIZZA HUT', 'REC', '2026', flash=True), [('roof', 1650, 300, 180)])),
("Y la partió en dos", lambda a, b: worldmap(a, b, hi=[('China', '#7a1022'), ('United States of America', '#5a1a26')], pins=[('china', 'CHINA', '#ffcb2e'), ('usa', 'TODO LO DEMÁS', '#ff3448')], hud=H(co='LA PARTIÓ EN DOS'))),
("Todo lo demás, incluido Estados Unidos", lambda a, b: deco(datacard(a, b, 'TODO LO DEMÁS → LONG RANGE CAPITAL', '$1,500 M', 'ALREDEDOR DE · DÓLARES', 'FIRMA DE INVERSIÓN PRIVADA'), ['us_flag', 'building'])),
("total, unos 2.700", lambda a, b: ticket(a, b, [('CHINA', '$1,200 M'), ('TODO LO DEMÁS', '$1,500 M')], '$2,700 M', 'EN TOTAL', 'LA VENTA', stamp='VENDIDA', icons=['roof'])),
("Y después de impuestos y comisiones", lambda a, b: deco(datacard(a, b, 'DESPUÉS DE IMPUESTOS Y COMISIONES', '$2,300 M', 'LO QUE YAM ESPERABA QUEDARSE', 'ALREDEDOR DE'), ['bag', 'coin'])),
("Ojo, esa cifra no es una pérdida", lambda a, b: strike_list(a, b, 'ESA CIFRA...', ['UNA PÉRDIDA'], 'ES LO QUE PAGARON POR LA MARCA', 'OJO')),
("La cadena de pizzas que durante años", lambda a, b: stage_cards(a, b, ('PIZZA HUT', 'UNA FRACCIÓN', 'LO QUE PAGARON', 'r'), ('DÓMINOS', 'MUCHO MÁS', 'LO QUE VALE EN LA BOLSA', 'g'), 'LA MÁS GRANDE DEL PLANETA', 'DURANTE AÑOS', mascot=False)),
("en la bolsa", RM('bolsa_pantalla_cotizaciones', 'Pantalla de cotizaciones de bolsa en verde (genérica, sin logos).', 'stock market ticker screen green', text='EN LA BOLSA', icon='chart_up')),
("según la agencia Reuters", lambda a, b: donut(a, b, 12, 'DE LOS INGRESOS DE YAM · 2025', 'PIZZA HUT ERA ALREDEDOR DEL', 'FUENTE: REUTERS', icons=['news'])),
("Y una analista de la firma", lambda a, b: deco(paper(a, b, 'GLOBALDATA', '"EL ESLABÓN DÉBIL"', []), [('magnifier', 420, 640, 220), ('broken_heart', 1500, 640, 220)], [('DE LA EMPRESA', 960, 860, '#FF3448')])),
("Y entonces pasó algo que casi nadie", lambda a, b: mascot_scene(a, b, 'CASI NADIE', 'LO NOTÓ', 'sly')),
("En agosto, el director general de Pizza Hut", lambda a, b: deco(scene(a, b, 'office', [EX(900, 'neutral', s=1.45)], hud=H(lo=('AARON POWELL', 'DIRECTOR GENERAL DE PIZZA HUT'), co='AGOSTO')), ['roof'])),
("los nuevos dueños le ofrecieron quedarse", lambda a, b: scene(a, b, 'office', [EX(600, 'smile', s=1.35, extra=tie('#ffcb2e')), EX(1300, 'neutral', True, s=1.35)], [(bub(680, 320, '¿TE QUEDAS?', 48), .4)], hud=H(co='LE OFRECIERON QUEDARSE'))),
("Y él dijo que no", ST(lambda a, b: closeup(a, b, 'office', 'neutral', shirt=EJEC), 'NO', 1500, 420, .35, 130)),
("Imagínalo", RM('oficina_ejecutiva_vacia', 'Oficina ejecutiva vacía con escritorio y silla, luz de ventana.', 'empty executive office desk chair', text='PREFIERES IRTE', icon='empty_chair')),
("Él escribió que dejaba el negocio", lambda a, b: deco(paper(a, b, '"EN MEJOR ESTADO', 'DEL QUE LO ENCONTRÉ"', []), [('news', 960, 640, 260)])),
("Pero la decisión habla sola", lambda a, b: deco(title_card(a, b, 'LA DECISIÓN\nHABLA SOLA', 'street_plain'), [('empty_chair', 230, 250, 190), ('key', 1690, 840, 190)])),
("El 1 de septiembre se cerró la venta", ST(lambda a, b: film(a, b, '1 SEP', 'SE CERRÓ LA VENTA', 'REC', '2026', flash=True), 'VENDIDA', 1450, 820, .8, 86)),
("con un director general interino", lambda a, b: deco(scene(a, b, 'office', [EX(900, 'neutral', s=1.45)], hud=H(lo=('EDUARDO LUZ', 'DIRECTOR GENERAL INTERINO'))), ['key'])),
("cadena de restaurantes asiáticos", RM('restaurante_asiatico_interior', 'Interior de un restaurante asiático moderno (sin logos).', 'modern asian restaurant interior', text="ANTES: P.F. CHANG'S", icon='store')),
("Y sus nuevos dueños son una firma", lambda a, b: deco(paper(a, b, 'SEGÚN LA REVISTA SALON', 'LA FIRMA TAMBIÉN TIENE', []), [('dumbbell', 640, 600, 240), ('coffin', 1280, 600, 240)], [('GIMNASIOS', 640, 840), ('ATAÚDES Y URNAS', 1280, 840, '#FF3448')])),
("Longrange dice que invierte", RM('ejecutivo_planos_mesa', 'Manos de ejecutivo revisando documentos o gráficas en una mesa de juntas.', 'executive reviewing documents charts table hands', text='A LARGO PLAZO', icon='calendar')),
("El tiempo dirá si lo logra", RM('reloj_arena_cayendo', 'Reloj de arena con la arena cayendo, close.', 'hourglass sand falling close up', text='EL TIEMPO DIRÁ', icon='clock')),
("Pero piensa en el simbolismo", lambda a, b: mascot_scene(a, b, 'EL SIMBOLISMO', 'PIÉNSALO', 'smug')),
("que durante décadas fue el orgullo", lambda a, b: deco(datacard(a, b, 'DURANTE DÉCADAS', 'ORGULLO', 'DE LA EMPRESA DE RESTAURANTES MÁS GRANDE DEL MUNDO', '', bigcol=VERDE), ['crown', 'roof'])),
("el mismo portafolio que un fabricante", lambda a, b: paper(a, b, 'EL MISMO PORTAFOLIO', '', [(f'<g transform="translate(560,610)">{_icon_svg("roof")}</g>', .3, 'pop'),
    ('<text x="960" y="680" text-anchor="middle" font-family="YLT Display" font-size="200" fill="#C4142A">=</text>', .7, 'pop'), (f'<g transform="translate(1360,610)">{_icon_svg("coffin")}</g>', 1.0, 'stamp')])),
("Sin Pizza Hut, John Brands", lambda a, b: deco(datacard(a, b, 'YAM BRANDS SIN PIZZA HUT', '+44,000', 'RESTAURANTES · KFC · TACO BELL · HABIT BURGER', ''), ['nuggets', 'taco'])),
("Y su director general, Chris Turner", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'smile', s=1.4)], [(bub(900, 320, 'DE LOS MÁS ICÓNICOS DEL MUNDO', 36), .5)], hud=H(lo=('CHRIS TURNER', 'DIRECTOR GENERAL DE YAM BRANDS'))), ['roof'])),
# ===================== MÉXICO (capítulo en título + mapa) =====================
("Ahora, la pregunta que muchos se hicieron", lambda a, b: deco(mexmap(a, b, pins=[('cdmx', '¿Y AQUÍ?', '#ffcb2e')], hud=H(co='LA PREGUNTA EN MÉXICO'), flash=True), ['mx_flag'])),
("se va del país", lambda a, b: deco(title_card(a, b, '¿PIZZA HUT SE VA\nDE MÉXICO?', 'street', flash=True), [('mx_flag', 230, 250, 190), ('question', 1690, 840, 190)])),
("No. Y aquí la historia da un giro", ST(lambda a, b: mascot_scene(a, b, 'UN GIRO', 'QUE NADIE ESPERA', 'shock'), 'NO', 1560, 330, .1, 120)),
("En México, Pizza Hut la opera", lambda a, b: (lambda sh: (sh.layers.append(mg.Route([(1040, 420), (560, 560)], t_in=.5, dur=.9)), sh)[1])(deco(worldmap(a, b, pins=[('spain', 'ESPAÑA', '#ffcb2e'), ('mexico', 'MÉXICO', '#27D36A')], hud=H(lo=('FOOD DELIVERY BRANDS', 'GRUPO ESPAÑOL · TAMBIÉN MANEJA TELEPIZZA'))), ['es_flag']))),
("El primer Pizza Hut del país", lambda a, b: mexmap(a, b, pins=[('guadalajara', 'PLAZA DEL SOL · GUADALAJARA', '#ffcb2e')], hud=H(co='FINALES DE LOS 60'))),
("Hoy tiene más de 300", lambda a, b: stage_cards(a, b, ('LA MITAD', 'PROPIOS', '', 'g'), ('LA OTRA MITAD', 'FRANQUICIADOS', '', 'g'), 'MÁS DE 300 RESTAURANTES', 'MÉXICO · HOY', mascot=False)),
("Y según la revista Expansión", RM('familia_mexicana_pizza', 'Familia mexicana comiendo pizza en casa o en un restaurante.', 'familia mexicana comiendo pizza', P + ' · ' + PROP, text='DE SUS MERCADOS MÁS IMPORTANTES', icon='mx_flag', st='SEGÚN EXPANSIÓN')),
("se come muchísima pizza", RM('muchas_pizzas_mesa', 'Varias pizzas sobre una mesa de fiesta (vista desde arriba, genérico).', 'many pizzas table top view party', text='MUCHÍSIMA PIZZA', icon='slice')),
("Estados Unidos cerraba cientos", lambda a, b: stage_cards(a, b, ('EE. UU.', 'CERRABA', 'CIENTOS DE LOCALES', 'r'), ('MÉXICO', 'CRECÍA', 'AL MISMO TIEMPO', 'g'), 'MIENTRAS TANTO', '', mascot=False)),
("En 2025 abrió 10 restaurantes", lambda a, b: deco(datacard(a, b, 'MÉXICO · 2025', '10', 'RESTAURANTES NUEVOS', '', bigcol=VERDE), ['store', 'chart_up'])),
("Y para 2026 anunció entre", lambda a, b: deco(datacard(a, b, 'MÉXICO · 2026 · ANUNCIÓ', '15–20', 'RESTAURANTES MÁS', '', bigcol=VERDE), ['store', 'mx_flag'])),
("incluidos dos en el Aeropuerto", RM('aeropuerto_cdmx_terminal', 'Aeropuerto Internacional de la Ciudad de México: terminal o aviones en pista.', 'aeropuerto Ciudad de México terminal aviones', P + ' · ' + PROP, text='AEROPUERTO DE LA CDMX', icon='airport', st='PARA EL MUNDIAL')),
("en lo que hizo diferente", lambda a, b: deco(paper(a, b, 'FÍJATE', 'EN LO QUE HIZO DIFERENTE', [], flash=True), [('magnifier', 960, 640, 260)])),
("Pizza Hut mantiene un equilibrio", lambda a, b: stage_cards(a, b, ('COMER EN EL', 'RESTAURANTE', '', 'g'), ('PEDIR A', 'DOMICILIO', '', 'g'), 'EN EQUILIBRIO', 'MÉXICO', mascot=False)),
("En abril de 2026 estrenó director", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'smile', s=1.4)], [(bub(900, 320, 'TRANSFORMAR LA CADENA', 42), .5)], hud=H(lo=('JESÚS HERNÁNDEZ', 'DIRECTOR GENERAL · ABRIL 2026'))), ['mx_flag'])),
("promociones agresivas", RM('cartel_promocion_pizza_mx', 'Cartel o pantalla de promoción de pizza con precios en pesos en un local de México.', 'promoción pizza cartel pesos México', PROP + ' · ' + P, text='PROMOCIONES AGRESIVAS', icon='percent')),
("En Cuaresma, por ejemplo", lambda a, b: deco(datacard(a, b, 'CUARESMA · OPCIONES DESDE', '$149', 'PESOS', 'MÉXICO'), ['slice', 'calendar'])),
("mundial de la pizza dio 50", lambda a, b: ticket(a, b, [('DÍA MUNDIAL DE LA PIZZA', ''), ('COMPRA DESDE', '$249')], '−$50', 'DESCUENTO', 'PROMO', icons=['pizza'])),
("Pero no te confundas", lambda a, b: mascot_scene(a, b, 'NO TE CONFUNDAS', 'TAMPOCO ES LA REINA AQUÍ', 'sly')),
("Según la firma estatista", lambda a, b: bars(a, b, 'RELEVANCIA EN MÉXICO', [('DÓMINOS', 3, TURQ, '1.°'), ('LITTLE CAESARS', 2.3, TURQ, '2.°'), ('PIZZA HUT', 1.6, CORAL, '3.°')], 'FUENTE: STATISTA', flash=True)),
("Y en un mercado donde las pizzerías", RM('pizzeria_barrio_mexico', 'Pizzería de barrio independiente en México (fachada o mostrador).', 'pizzería de barrio México local', PROP + ' · ' + P, text='PIZZERÍAS LOCALES', icon='store_small')),
("Y hay un detalle que explica mucho", lambda a, b: closeup(a, b, 'counter', 'focus', look=.3, hud=H(co='UN DETALLE'))),
("el día a día lo maneja un operador", lambda a, b: deco(paper(a, b, 'UN OPERADOR QUE CONOCE', 'EL MERCADO', []), [('pin', 420, 600, 220), ('percent', 960, 600, 220), ('trophy', 1500, 600, 220)], [('DÓNDE ABRIR', 420, 840), ('QUÉ PROMOCIONES', 960, 840), ('CÓMO COMPETIR', 1500, 840)])),
("Es justo lo que Pizza Hut no", lambda a, b: deco(title_card(a, b, 'MOVERSE RÁPIDO', 'street_plain', flash=True), [('clock', 230, 250, 190), ('scooter', 1690, 840, 190)])),
("Es decir, aquí Pizza Hut está jugando", RM('futbol_cancha_barrio', 'Partido de futbol en una cancha de barrio (genérico, sin caras claras).', 'futbol cancha barrio partido', P + ' · ' + PROP, text='EL PARTIDO QUE NO SUPO JUGAR', icon='trophy')),
("Más pequeña, más ágil", lambda a, b: paper(a, b, 'AQUÍ ES', '', [(STAMP('✓', 420, 620, 120, '#27D36A'), .2, 'stamp'), (STAMP('✓', 960, 620, 120, '#27D36A'), .8, 'stamp'), (STAMP('✓', 1500, 620, 120, '#27D36A'), 1.5, 'stamp'),
    ('<text x="420" y="840" text-anchor="middle" font-family="YLT Display" font-size="74" fill="#141414">MÁS PEQUEÑA</text>', .25, 'pop'), ('<text x="960" y="840" text-anchor="middle" font-family="YLT Display" font-size="74" fill="#141414">MÁS ÁGIL</text>', .85, 'pop'), ('<text x="1500" y="840" text-anchor="middle" font-family="YLT Display" font-size="74" fill="#141414">CUIDA EL PRECIO</text>', 1.55, 'pop')])),
("Llegó tarde allá", lambda a, b: stage_cards(a, b, ('ALLÁ', 'TARDE', 'EE. UU.', 'r'), ('AQUÍ', 'A TIEMPO', 'MÉXICO', 'g'), '¿TODAVÍA?', '', mascot=False)),
("Y si nos ves desde otro país", lambda a, b: W(lambda a_, b_: worldmap(a_, b_, hi=[(c_, '#7a1022') for c_ in ('Mexico', 'Colombia', 'Argentina', 'Chile', 'Peru', 'Brazil', 'Venezuela', 'Ecuador', 'Guatemala', 'Bolivia')], pins=[('colombia', '', '#ffcb2e'), ('argentina', '', '#ffcb2e'), ('chile', '', '#ffcb2e')], hud=H(co='¿DESDE OTRO PAÍS?')), COM(.8))(a, b)),
("En tu ciudad todavía hay un Pizza Hut", lambda a, b: deco(scene(a, b, 'roof_night', [C(520, 'smile', s=1.2)], [(bub(600, 330, '¿TODAVÍA HAY UNO?', 44), .4)]), ['roof', 'question'])),
# ===================== CIERRE =====================
("qué le pasó realmente a Pizza Hut", lambda a, b: deco(title_card(a, b, '¿QUÉ LE PASÓ\nREALMENTE?', 'roof', flash=True), [('question', 230, 250, 190), ('roof', 1690, 840, 190)])),
("Su fórmula la hizo invencible", lambda a, b: deco(paper(a, b, 'SU FÓRMULA', 'LA HIZO INVENCIBLE', []), [('family', 420, 620, 220), ('roof', 960, 620, 220), ('store', 1500, 620, 220)], [('COMEDOR FAMILIAR', 420, 850), ('TECHO ROJO', 960, 850), ('FRANQUICIAS', 1500, 850)])),
("Pero construir miles de restaurantes", lambda a, b: stage_cards(a, b, ('CONSTRUIRLOS', 'FÁCIL', '', 'g'), ('TRANSFORMARLOS', 'DIFÍCIL', '', 'r'), 'MILES DE RESTAURANTES', '', mascot=False)),
("Mientras Pizza Hut cuidaba a sus comedores", RM('repartidor_moto_ciudad_dia', 'Repartidor en moto avanzando por la ciudad de día (sin logos).', 'delivery scooter city day', text='LE QUITÓ LA CORONA', icon='crown')),
("Sus operadores más grandes cayeron", ST(lambda a, b: deco(paper(a, b, 'SUS OPERADORES', 'MÁS GRANDES', []), [('building', 640, 600, 220), ('store', 1280, 600, 220)]), 'CAYERON', 960, 840, .6, 110)),
("Y la empresa que las sostuvo", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'sly', s=1.4)], [(bub(900, 320, 'QUE OTRO LA RESCATE', 44), .4)]), ['roof', 'key'])),
("Y hay algo más profundo", lambda a, b: mascot_scene(a, b, 'ALGO MÁS', 'PROFUNDO', 'neutral')),
("Si hoy le preguntas a cualquiera", RM('letrero_techo_rojo_noche', 'Letrero de Pizza Hut con el techo rojo iluminado de noche.', 'Pizza Hut sign night lit', P + ' · ' + PROP, text='TODOS LO RECONOCEN', icon='roof')),
("El problema es que ser reconocida", lambda a, b: stage_cards(a, b, ('RECONOCIDA', 'SÍ', '', 'g'), ('ELEGIDA', 'NO', '', 'r'), 'NO ES LO MISMO', '', mascot=False)),
("La gente sabía perfectamente", RM('gente_pasando_frente_restaurante', 'Gente caminando frente a un restaurante de techo rojo sin entrar.', 'people walking past restaurant', P + ' · ' + PROP, text='SABÍAN QUIÉN ERA', icon='people')),
("Simplemente, cada viernes en la noche", RM('familia_sala_caja_pizza', 'Familia en la sala con caja de pizza viendo la TV (viernes en la noche).', 'family living room pizza box tv night', text='ELIGIÓ A ALGUIEN MÁS', icon='pizza_box')),
("Para ser justos, Pizza Hut no está muerta", lambda a, b: deco(datacard(a, b, 'NO ESTÁ MUERTA · EN EL MUNDO', '+19,000', 'RESTAURANTES', 'PIZZA HUT HOY', bigcol=VERDE), ['roof', 'plane_world'])),
("Pero el karma no siempre llega", lambda a, b: deco(paper(a, b, 'EL KARMA NO SIEMPRE', 'LLEGA EN FORMA DE QUIEBRA', [], flash=True), ['gavel'])),
("A veces llega cuando tu propio dueño", lambda a, b: deco(title_card(a, b, 'A VECES LLEGA CUANDO\nTU DUEÑO YA NO TE QUIERE', 'roof_closed', flash=True), [('key', 230, 250, 190), ('broken_heart', 1690, 840, 190)])),
("Y hay un edificio que lo resume", lambda a, b: deco(scene(a, b, 'street_plain', [], hud=H(co='UN EDIFICIO')), [('store_small', 960, 560, 300)], [('LO RESUME TODO', 960, 860)])),
("aquel cuartito del ladrillo", RM('primer_pizza_hut_museo_wichita', 'El primer Pizza Hut (edificio de ladrillo) en el campus de Wichita State University (foto con licencia CC en Wikimedia).', 'First Pizza Hut museum Wichita State', WM, ext='jpg', text='EL PRIMER PIZZA HUT', icon='museum', lo=('WICHITA, KANSAS', 'HOY ES UN MUSEO'))),
("Lo trasladaron al campus", lambda a, b: usmap(a, b, pins=[('wichita', 'CAMPUS · WICHITA STATE', '#ffcb2e')], hud=H(co='HOY ES UN MUSEO'))),
("Ahí adentro ya no huele a pizza", RM('museo_interior_fotos_antiguas', 'Interior de un pequeño museo con fotos y letreros antiguos (genérico).', 'small museum interior old photos signs', text='YA NO HUELE A PIZZA', icon='museum')),
("Es el único Pizza Hut del mundo", lambda a, b: title_card(a, b, 'NADIE VA A PEDIR NADA.\nSOLO A VER LO QUE FUE.', 'roof_night')),
("Y en el próximo vídeo", RM('impresora_casera_imprimiendo', 'Impresora casera imprimiendo una hoja o cartucho de tinta en la mano (sin marcas).', 'home printer printing ink cartridge', text='PRÓXIMO VIDEO', icon='question')),
("impresora casi regalada", lambda a, b: stage_cards(a, b, ('LA IMPRESORA', 'REGALADA', 'CASI', 'g'), ('LA TINTA', 'ORO', 'COMO SI FUERA', 'r'), 'EL PRÓXIMO VIDEO', '', mascot=False)),
("Suscríbete para no perdértelo", lambda a, b: W(lambda a_, b_: mascot_scene(a_, b_, 'NO TE LO PIERDAS', '', 'smug'), SUB(.3))(a, b)),
("Dos hermanos empezaron con 600", lambda a, b: deco(paper(a, b, '1958', '$600 PRESTADOS Y UN TECHO ROJO', []), [('bills', 620, 620, 240), ('roof', 1300, 620, 260)])),
("Casi 70 años después", lambda a, b: deco(scene(a, b, 'roof', []), [], [('CASI 70 AÑOS DESPUÉS', 960, 300)])),
("Porque ninguna marca es demasiado", lambda a, b: deco(scene(a, b, 'roof_closed', []), [], [('NINGUNA MARCA ES DEMASIADO GRANDE…', 960, 290, '#FF3448')])),
("para que algún día le toque", ST(lambda a, b: mascot_scene(a, b, 'YA LES TOCÓ.', '', 'smug', flash=True), 'VENDIDA', 1450, 420, .9, 96)),
]

def _icon_svg(name, s=1.0):
    import iconos as _I
    return f'<g transform="translate(-130,-150) scale(.9)"><circle cx="150" cy="150" r="150" fill="#fff1e0" opacity=".0"/>{_I.I[name]}</g>'

REAL_EXTRA = [
("vendiendo menos en Estados Unidos", 30, RM('caja_registradora_pocos_clientes', 'Caja de cobro de un restaurante sin clientes, o pantalla de ventas (sin logos).', 'empty restaurant cash register no customers', text='VENDIENDO MENOS', icon='chart_down')),
("con la receta, el nombre y el sistema", 116, RM('manos_estirando_masa', 'Manos estirando masa de pizza en una cocina, close.', 'hands stretching pizza dough close up', text='LA RECETA', icon='pizza')),
("Desde mediados de los 80", 140, RM('salon_clases_ninos_archivo', 'Salón de clases antiguo con niños leyendo (archivo de dominio público o genérico).', 'classroom kids reading 1980s', text='DESDE LOS 80', icon='book')),
("más empleados, más gastos fijos", 180, RM('cocina_pizzeria_empleados', 'Empleados trabajando en la cocina de una pizzería (manos, sin caras ni logos).', 'pizzeria kitchen staff working hands', text='MÁS EMPLEADOS', icon='people')),
("y separó a las tres cadenas", 208, RM('edificio_corporativo_cristal', 'Edificio corporativo de oficinas con fachada de cristal (sin logos).', 'corporate headquarters glass building', text='UNA EMPRESA INDEPENDIENTE', icon='building')),
("pero que ponen su propio dinero", 224, RM('hornos_pizzeria_comercial', 'Hornos de una pizzería comercial funcionando (cinta o piedra).', 'commercial pizza oven conveyor', text='SU PROPIO DINERO', icon='bills')),
("no puede simplemente ordenar", 234, RM('fachadas_cadena_montaje', 'Varias fachadas de restaurantes de cadena en distintas calles (montaje rápido, sin logos dominantes).', 'chain restaurants exteriors montage', text='MILES DE RESTAURANTES', icon='store')),
("y despachar al repartidor", 254, RM('entrega_caja_mostrador', 'Pizza en caja entregándose al repartidor en un mostrador (manos).', 'pizza box handed to delivery driver counter', text='DESPACHAR', icon='pizza_box')),
("La masa, la salsa y el queso", 287, RM('salsa_queso_masa_close', 'Salsa de tomate untándose y queso cayendo sobre masa de pizza, close.', 'pizza sauce spreading cheese falling close up', text='NUEVA RECETA', icon='slice')),
("sus ventas comparables en Estados Unidos crecieron 14", 294, RM('repartidor_cajas_apiladas', 'Repartidor cargando varias cajas de pizza apiladas (sin logos).', 'delivery driver stack pizza boxes', ct=('+14.3 %', 'PRIMEROS 3 MESES DE 2010'), icon='chart_up')),
("un salón lleno de mesas y meseros", 337, RM('mesero_llevando_pizza', 'Mesero llevando una pizza a una mesa en un restaurante.', 'waiter serving pizza table restaurant', text='MESAS Y MESEROS', icon='people')),
("aunque parecieran competir entre ellas", 357, RM('calle_tiendas_juntas', 'Calle comercial de EE. UU. con varias tiendas de comida juntas.', 'strip mall restaurants next to each other', text='MUY CERCA', icon='pin')),
("se volvió de todos", 382, RM('repartidores_esperando_pedidos', 'Varios repartidores esperando pedidos afuera de restaurantes (sin logos).', 'delivery riders waiting outside restaurant', text='DE TODOS', icon='people')),
("sin la comodidad de antes en el comedor", 386, RM('pizzeria_comedor_vacio_noche', 'Restaurante de pizza con comedor vacío de noche, visto desde afuera por la ventana.', 'empty pizza restaurant night window', text='EN MEDIO', icon='empty_chair')),
("Terminó ese año con más de 16", 411, RM('letrero_alto_carretera', 'Letrero alto de Pizza Hut junto a una carretera.', 'Pizza Hut pole sign highway', P + ' · ' + PROP, ct=('16,700+', 'RESTAURANTES PIZZA HUT · 2017'), icon='roof')),
("Dóminos tenía alrededor de 14", 415, RM('fachada_dominos_dia', "Fachada de un restaurante Domino's de día (grabado por el editor o banco con licencia).", "Domino's pizza store exterior", P + ' · ' + PROP, ct=('~14,800', 'RESTAURANTES DÓMINOS'), icon='pizza_box')),
("para pagar publicidad", 433, RM('espectacular_avenida', 'Espectacular o valla publicitaria en una avenida (sin marca legible).', 'billboard avenue city', text='PUBLICIDAD', icon='tv')),
("son los dueños de los restaurantes", 447, RM('dueno_revisando_cuentas', 'Dueño de restaurante revisando cuentas preocupado (de espaldas o manos).', 'restaurant owner worried bills', text='LOS DUEÑOS', icon='store')),
("fue una empresa llamada NPC", 469, RM('pizzeria_fachada_anos_90', 'Fachada de una pizzería de techo rojo de los años 80–90 (archivo o banco).', '1990s Pizza Hut restaurant exterior archive', P + ' · ' + ARCH, text='NPC INTERNATIONAL', icon='building')),
("menos clientes y el golpe de la pandemia", 510, RM('restaurante_cerrado_pandemia', 'Restaurante cerrado en la pandemia: sillas sobre las mesas, letrero en la puerta.', 'restaurant closed pandemic chairs on tables', text='LA PANDEMIA', icon='germ')),
("En 2021, otro gran operador", 536, RM('oficinas_operador_restaurantes', 'Edificio de oficinas corporativo (genérico, sin logos).', 'corporate office building generic', text='OTRO GRAN OPERADOR', icon='building')),
("por unos 522 millones de dólares", 543, RM('firma_contrato_compra', 'Firma de contrato de compra entre empresarios (manos, pluma).', 'business contract signing hands pen', ct=('~$522 M', 'FLYNN · 937 PIZZA HUT'), icon='handshake')),
("Deshacerse de golpe de los peores locales", 550, RM('local_vacio_se_renta', 'Local comercial vacío con letrero de "se renta" / "for lease".', 'empty retail space for lease sign', text='LOS PEORES LOCALES', icon='store_small')),
("los edificios con techo rojo cerraban por cientos", 575, RM('techo_rojo_otro_negocio', 'Edificio de techo rojo convertido en otro negocio (tienda, iglesia, oficina).', 'former Pizza Hut building repurposed', P + ' · ' + PROP, text='CERRABAN POR CIENTOS', icon='roof')),
("se declaró en bancarrota", 590, RM('mazo_juez_documentos', 'Mazo de juez sobre documentos (genérico).', 'judge gavel documents', text='BANCARROTA', icon='gavel')),
("creció 7", 623, RM('autoservicio_fila_noche', 'Fila de autos en un autoservicio de comida rápida de noche.', 'drive thru line cars night', ct=('+7 %', 'TACO BELL · 2025'), icon='chart_up')),
("Mismos clientes cuidando su dinero", 630, RM('cartera_contando_billetes', 'Persona revisando su cartera o contando billetes (manos).', 'wallet counting cash hands', text='CUIDANDO SU DINERO', icon='coin')),
("Y la marca diseñada para la vida de antes", 656, RM('comedor_estilo_antiguo', 'Comedor de restaurante con estilo antiguo: lámparas colgantes y gabinetes.', 'retro restaurant booths hanging lamps', text='LA VIDA DE ANTES', icon='empty_chair')),
("Dijo que tal vez Pizza Hut necesitaba", 682, RM('sala_juntas_ejecutivos', 'Sala de juntas con ejecutivos de espaldas (sin logos).', 'boardroom executives meeting back', text='OTRO TIPO DE DUEÑO', icon='key')),
("en la primera mitad del año", 694, RM('pizzeria_cerrada_ventanas', 'Restaurante Pizza Hut cerrado: ventanas tapadas o letrero de cerrado.', 'closed Pizza Hut restaurant', P + ' · ' + PROP, ct=('~250', 'CIERRES ANUNCIADOS · 2026'), icon='roof')),
("y abrió apenas 55", 705, RM('obra_local_nuevo', 'Construcción de un local comercial nuevo (obreros, estructura).', 'new restaurant construction site', ct=('55', 'APERTURAS · 2025'), icon='store')),
("En los cinco meses siguientes", 726, RM('letrero_cerrado_permanente', 'Letrero de "cerrado permanentemente" pegado en una puerta.', 'permanently closed sign door', ct=('+148', 'CIERRES EN 5 MESES'), icon='down_arrow')),
("Jam Brands vendería Pizza Hut", 749, RM('pluma_firmando_documento', 'Pluma firmando un documento, close.', 'pen signing document close up', text='LA VENTA', icon='handshake')),
("La empresa que ya operaba la marca", 757, RM('shanghai_noche_letreros', 'Ciudad de China de noche (Shanghái) con letreros luminosos.', 'Shanghai night street neon', ct=('~$1,200 M', 'YUM CHINA'), icon='cn_flag')),
("Una firma de inversión privada por alrededor", 767, RM('rascacielos_distrito_financiero', 'Rascacielos de un distrito financiero (Nueva York), toma desde abajo.', 'financial district skyscrapers New York', ct=('~$1,500 M', 'LONG RANGE CAPITAL'), icon='building')),
("de los ingresos de Jam en 2025", 801, RM('reporte_financiero_impreso', 'Reporte financiero impreso con gráficas sobre un escritorio (sin logos).', 'annual report printed charts desk', ct=('~12 %', 'INGRESOS DE YAM · 2025'), icon='news')),
("Pizza Hut llevaba mucho tiempo siendo", 809, RM('cadena_eslabon_roto', 'Cadena de metal con un eslabón débil o roto, close.', 'broken chain link close up', text='EL ESLABÓN DÉBIL', icon='broken_heart')),
("anunció que se iba", 818, RM('ejecutivo_saliendo_caja', 'Ejecutivo saliendo de un edificio de oficinas con una caja de cartón (de espaldas).', 'executive leaving office with box', text='SE IBA', icon='empty_chair')),
("también tiene una cadena de gimnasios", 852, RM('gimnasio_pesas_maquinas', 'Gimnasio con pesas y máquinas (genérico).', 'gym weights machines', text='GIMNASIOS', icon='dumbbell')),
("y un fabricante de ataudes", 854, RM('taller_madera_pulida', 'Taller de carpintería con madera pulida (sin mostrar ataúdes de forma explícita).', 'woodworking workshop polished wood', text='ATAÚDES Y URNAS', icon='coffin')),
("restaurantes de KFC, Taco Bell", 878, RM('comida_rapida_variada_mesa', 'Pollo frito, tacos y hamburguesas en una mesa (genérico).', 'fried chicken tacos burgers table', ct=('+44,000', 'RESTAURANTES DE YAM'), icon='taco')),
("despidió a la marca llamándola", 886, RM('letrero_atardecer_techo', 'Letrero de Pizza Hut al atardecer.', 'Pizza Hut sign sunset', P + ' · ' + PROP, text='DE LOS MÁS ICÓNICOS', icon='roof')),
("el mismo que maneja telepizza", 903, RM('calle_comercial_madrid', 'Calle comercial de Madrid o de otra ciudad española.', 'Madrid shopping street', text='GRUPO ESPAÑOL', icon='es_flag')),
("en Guadalajara, a finales de los 60", 908, RM('guadalajara_centro', 'Centro de Guadalajara, Jalisco (catedral o avenida principal).', 'Guadalajara Jalisco centro catedral', P + ' · ' + PROP, text='GUADALAJARA', icon='mx_flag', lo=('PLAZA DEL SOL', 'FINALES DE LOS 60'))),
("la mitad propios y la mitad franquiciados", 914, RM('pizza_hut_mexico_fachada', 'Fachada de un Pizza Hut en México (grabado por el editor).', 'Pizza Hut México sucursal fachada', PROP + ' · ' + P, ct=('300+', 'RESTAURANTES EN MÉXICO'), icon='store')),
("con un plan para transformar la cadena", 954, RM('oficina_cdmx_equipo', 'Oficina moderna en Ciudad de México con equipo trabajando (sin caras claras).', 'oficina moderna Ciudad de México equipo', text='UN PLAN', icon='gear')),
("Va en tercer lugar en relevancia", 975, RM('pizzerias_varias_calle_mx', 'Calle en México con varias pizzerías de distintas marcas.', 'pizzerías calle México', PROP + ' · ' + P, text='TERCER LUGAR', icon='medal_last')),
("qué promociones lanzar", 992, RM('mostrador_pizzeria_mx_promos', 'Mostrador de una pizzería en México con promociones a la vista.', 'mostrador pizzería promociones México', PROP, text='CONOCE EL MERCADO', icon='percent')),
("un techo rojo visible desde la carretera", 1023, RM('techo_rojo_desde_auto', 'Restaurante de techo rojo visto desde un auto que pasa por la carretera.', 'Pizza Hut red roof from car highway', P + ' · ' + PROP, text='VISIBLE DESDE LA CARRETERA', icon='roof')),
("decidió que otro intentara el rescate", 1046, RM('salvavidas_agua', 'Salvavidas flotando en el agua (genérico).', 'life buoy floating water', text='EL RESCATE', icon='handshake')),
("Sigue teniendo más de 19", 1068, RM('pizza_hut_ciudad_extranjera', 'Pizza Hut en una ciudad de otro país (Asia, Medio Oriente o Europa).', 'Pizza Hut restaurant abroad city', P + ' · ' + PROP, ct=('19,000+', 'RESTAURANTES EN EL MUNDO'), icon='plane_world')),
("Y en mercados como México sigue creciendo", 1072, RM('familia_restaurante_pizza_mx', 'Familia en un restaurante de pizza en México.', 'familia restaurante pizza México', P + ' · ' + PROP, text='SIGUE CRECIENDO', icon='chart_up')),
("Pero la casa ya es de otro", 1125, RM('casa_letrero_vendida', 'Casa con letrero de "vendida" en el jardín.', 'house sold sign yard', text='YA ES DE OTRO', icon='key')),
("Veías el techo y sabías", 131, RM('techo_rojo_desde_lejos', 'Restaurante de techo rojo visto de lejos al otro lado de la calle.', 'Pizza Hut red roof across street', P + ' · ' + PROP, text='SABÍAS DÓNDE ESTABAS', icon='pin')),
("Es poder para negociar con proveedores", 431, RM('almacen_proveedor_cajas', 'Almacén con cajas de ingredientes o camión de proveedor descargando.', 'food supplier warehouse boxes truck', text='PROVEEDORES', icon='factory')),
("su viejo logo del techo rojo", 564, RM('logo_clasico_letrero_antiguo', 'Logo clásico del techo rojo en un letrero antiguo (kit de prensa o foto con licencia).', 'Pizza Hut classic logo old sign', KIT + ' · ' + P, ext='jpg', text='SU VIEJO LOGO', icon='roof')),
("entró en un proceso parecido a la quiebra", 599, RM('calle_comercial_londres', 'Calle comercial de Londres o de otra ciudad del Reino Unido (de día).', 'London high street shops', text='REINO UNIDO', icon='uk_flag')),
("En ese mismo 2025", 619, RM('restaurante_tacos_noche', 'Restaurante de tacos de comida rápida iluminado de noche (EE. UU.).', 'Taco Bell restaurant night exterior', P + ' · ' + PROP, text='EN ESE MISMO 2025', icon='taco')),
("anunció que iniciaba una revisión", 668, RM('comunicado_pantalla_laptop', 'Pantalla de laptop con un comunicado de prensa o correo corporativo (sin texto legible).', 'press release laptop screen corporate', text='REVISIÓN ESTRATÉGICA', icon='news')),
("Pizza Hut nunca dejó de ser conocida", 1051, RM('caja_pizza_logo_close', 'Caja de Pizza Hut con el logo del techo rojo, close.', 'Pizza Hut box logo close up', P + ' · ' + PROP, text='NUNCA DEJÓ DE SER CONOCIDA', icon='roof')),
("el techo sigue en el logo", 1123, RM('logo_techo_letrero_close', 'Letrero con el logo del techo rojo de Pizza Hut, close.', 'Pizza Hut logo sign close up', P + ' · ' + PROP, text='EL TECHO SIGUE EN EL LOGO', icon='roof')),
]

import json as _json
_W = _json.load(open('words.json'))
END = round(max(w[1] for g in _W for w in g['w']) + 2.4, 2)

def plan():
    out = []; last = 0
    for ph, fn in S:
        if isinstance(ph, (int, float)): t0 = float(ph)
        else: t0, _ = find(ph, max(0, last - 0.5))
        out.append((t0, ph, fn)); last = t0
    for ph, hint, fn in REAL_EXTRA:
        t0, _ = find(ph, max(0, hint - 20))
        out.append((t0, ph, fn))
    out.sort(key=lambda e: e[0])
    # quitar duplicados exactos de tiempo (si una toma extra cae en el mismo instante que otro plano, gana la extra)
    ded = []
    for e in out:
        if ded and abs(ded[-1][0] - e[0]) < .6: ded[-1] = e if hasattr(e[2], 'spec') else ded[-1]
        else: ded.append(e)
    return ded

# palabras del guion -> ícono (si se dice "hamburguesa", aparece la hamburguesa)
KW = [('pizza', 'pizza'), ('pizzas', 'pizza'), ('techo', 'roof'), ('reparto', 'scooter'), ('repartidor', 'scooter'), ('entrega', 'scooter'),
      ('refresco', 'soda'), ('refrescos', 'soda'), ('dolares', 'bills'), ('pesos', 'bills'), ('millones', 'bag'), ('precio', 'coin'), ('barato', 'coin'), ('baratos', 'coin'),
      ('clientes', 'people'), ('gente', 'people'), ('familia', 'family'), ('familiar', 'family'), ('ventas', 'chart_up'), ('cayendo', 'chart_down'), ('caida', 'chart_down'),
      ('bancarrota', 'gavel'), ('deuda', 'bills'), ('franquiciatarios', 'store'), ('franquicias', 'store'), ('restaurante', 'store'), ('restaurantes', 'store'),
      ('comedor', 'empty_chair'), ('comedores', 'empty_chair'), ('mexico', 'mx_flag'), ('unidos', 'us_flag'), ('china', 'cn_flag'), ('aplicacion', 'phone'),
      ('casa', 'house'), ('carretera', 'car'), ('corona', 'crown'), ('dueno', 'key'), ('duenos', 'key'), ('vender', 'bag'), ('vendio', 'bag'), ('cierres', 'down_arrow'),
      ('cerro', 'down_arrow'), ('aperturas', 'up_arrow'), ('mundo', 'plane_world'), ('ninos', 'certificate'), ('lectura', 'book'), ('ataudes', 'coffin'), ('gimnasios', 'dumbbell')]
ALIAS = {'stage_cards': 'cards', 'usmap': 'map', 'mexmap': 'map', 'worldmap': 'map', 'title_card': 'title', 'bars': 'chart', 'linechart': 'chart',
         'neon': 'chart', 'mascot_scene': 'mascot', 'ticket': 'board', 'cycle': None, 'donut': 'datacard'}
def _words(a, b):
    from anchors import W as AW
    return [t for (x, y, t) in AW if a <= x < b]

class Dummy:
    """Plano fuera de la ventana de render: no se construye (ahorra memoria), solo conserva tiempos y numeración."""
    def __init__(self, t0, t1, real=None, kind='dummy', name=''):
        self.t0, self.t1, self.real, self.kind, self.name = t0, t1, real, kind, name
        self.screen, self.layers, self.hud, self.flash = [], [], {}, False

def build(window=None):
    entries = plan(); shots = []; n = 0
    def inside(a_, b_): return window is None or (b_ > window[0] - .5 and a_ < window[1] + .5)
    global MATERIAL; MATERIAL = []
    for i, (t0, ph, fn) in enumerate(entries):
        t1 = entries[i + 1][0] if i + 1 < len(entries) else END
        if i == 0: t0 = 0.0
        t0, t1 = round(t0, 3), round(t1, 3)
        if hasattr(fn, 'spec'):
            sp = fn.spec
            # tomas reales largas: se parten en dos clips distintos (más dinamismo, nada quieto)
            parts = [(t0, t1)] if t1 - t0 <= 6.2 else [(t0, round((t0 + t1) / 2, 3)), (round((t0 + t1) / 2, 3), t1)]
            for k, (a_, b_) in enumerate(parts):
                n += 1; num = f'{n:03d}'
                key = sp['key'] + ('_b' if k else '')
                if not inside(a_, b_):
                    shots.append(Dummy(a_, b_, real=(num, f'{num}_{key}.{sp["ext"]}'), kind='real_slot', name=str(ph))); continue
                ov = dict(sp['ov'])
                if k:  # el segundo clip: solo una etiqueta corta, sin repetir el texto grande
                    main = ov.get('text') or (ov.get('ct') or ('',))[0]
                    ov = {kk: vv for kk, vv in ov.items() if kk in ('icon', 'co', 'sub', 'com')}
                    if main and 'st' not in ov: ov['st'] = main
                    if 'icon' in ov: ov['icon'] = ov['icon']
                if 'icon' not in ov:
                    ws = _words(a_, b_)
                    for kw, ic in KW:
                        if kw in ws: ov['icon'] = ic; break
                R.seed(int(a_ * 1000))
                sh = real_rich(a_, b_, num, f'{num}_{key}.{sp["ext"]}', sp['desc'] + (' (SEGUNDA TOMA: otro ángulo o detalle del mismo tema)' if k else ''), **ov)
                MATERIAL.append(dict(num=num, fname=f'{num}_{key}.{sp["ext"]}', t0=a_, dur=b_ - a_, phrase=ph, **{kk: vv for kk, vv in sp.items() if kk != 'ov'}, ov=ov))
                sh.name = str(ph); sh.anchor = ph; shots.append(sh)
            continue
        if not inside(t0, t1):
            shots.append(Dummy(t0, t1, name=str(ph))); continue
        R.seed(int(t0 * 1000)); import scenes as _sc; _sc._ci[0] = int(t0 * 7)
        sh = fn(t0, t1)
        sh.name = sh.name or str(ph); sh.anchor = ph
        # íconos automáticos por palabra clave (si el plano no tiene ya íconos)
        kind = getattr(sh, 'kind', 'scene'); k2 = ALIAS.get(kind, kind)
        have = sum(1 for L in sh.layers if type(L).__name__ == 'Layer' and getattr(L, 'anim', '') == 'popbob')
        if k2 and have == 0 and kind not in ('bars', 'linechart', 'title_card', 'cycle', 'closeup', 'paper', 'strike_list'):
            ws = _words(t0, t1); got = []
            for kw, ic in KW:
                if kw in ws and ic not in got: got.append(ic)
            if got: deco(sh, got[:2], kind=k2)
        shots.append(sh)
    apply_mg(shots)
    brand_pass(shots, _words)
    return shots

BUG = mg.brand_bug()
def apply_mg(shots):
    """Motion graphics: transiciones animadas en casi todos los cortes, números que cuentan, pulsos, palabras que vuelan."""
    k = 0
    TR = mg.TRANS3   # barrido de luz → zoom → rebanadas → látigo → humo → glitch (distinto a KFC y McD)
    for sh in shots:
        real = getattr(sh, 'real', None); kind = getattr(sh, 'kind', '')
        if not real:
            fn = TR[k % len(TR)]
            tr = Fn(lambda fr, lt, d, fn=fn: fn(fr, lt), world=False); tr.trans = fn.__name__; sh.screen.append(tr)
        h0 = sh.hud or {}
        if kind == 'closeup' and 'corner' in h0 and 'title' not in h0:
            w = h0['corner'][0]; sz = int(min(104, 720 / (max(1, len(w)) * .44)))
            sh.screen.append(mg.FlyWord(w, t_in=.3, y=330, side='left' if k % 2 == 0 else 'right', size=sz))
            del h0['corner']
        k += 1
        h = sh.hud or {}
        for key in ('counter', 'counter2'):
            if key in h and isinstance(h[key][0], str) and mg.NUM_RE.match(h[key][0]):
                big, cap, t_, *rest = h[key]
                h[key] = (lambda lt, big=big, t_=t_: mg.roll_text(big, min(1, max(0, (lt - t_) / .9))), cap, t_, *rest)
        if kind == 'datacard':
            sh.screen.insert(0, mg.Pulse(960, 470, r0=230, t_in=.4))
        if kind == 'title_card':
            sh.layers.insert(0, mg.Rays(960, 540, t_in=.05, amt=.2, r=1000))
        d = sh.t1 - sh.t0
        if not real and d > (4.0 if sh.t0 < 480 else 5.2):
            import math as _m
            n_ = int(_m.ceil(d / (3.0 if sh.t0 < 480 else 3.6))); bounds = [d / n_ * i for i in range(1, n_)]
            sh.screen.append(Fn(lambda fr, lt, dd, b=bounds: mg.punch_fx(fr, lt, b), world=False))
        if real: sh.screen.append(mg.LightStreak())
        sh.screen.append(BUG)

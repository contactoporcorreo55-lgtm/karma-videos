# Guion de planos — Ya Les Tocó · McDonald's (18-dic-2026). ~40 % material real del editor / ~60 % Claude.
# Reglas v2 (pedido del usuario + editor): escenas llenas (íconos/etiquetas/motion graphics en todo plano), sin recuadros
# para rellenar dentro de la animación, material real siempre a pantalla completa con sus textos en un solo overlay.
import fondos_es as _F
_F.STORE_SIGN = 'HAMBURGUESAS'; _F.PRODUCT = 'burger'
from scenes import *
from rich import deco, TAG, ticket, cycle, donut, real_rich
from iconos import ICO
from anchors import find
import mg

P = "Pexels/Pixabay (licencia libre)"; PROP = "Grabación propia del editor"; WM = "Wikimedia Commons (revisar licencia CC/dominio público)"
KIT = "Sala de prensa de McDonald's (fotos para prensa, con crédito)"; ARCH = "Archivo de dominio público (Wikimedia, Biblioteca del Congreso de EE. UU.)"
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

S = [
# ===================== GANCHO 0:00–0:45 · apertura: escena en plena acción (variación: KFC abrió con mapa) =====================
(0.0, lambda a, b: deco(scene(a, b, 'stage', [EX(960, 'neutral', s=1.45), G(420, 'neutral', s=1.05, col='#3a2a30'), G(1500, 'neutral', True, s=1.05, col='#3a2a30')], [(bub(1060, 330, 'NO ESPERO MÁS CLIENTES', 40), 1.2)], hud=H(lo=('23 DE SEPTIEMBRE DE 2026', 'FRENTE A SUS INVERSIONISTAS')), flash=True), ['chart_down'], kind='scene')),
("El director general de McDonald", lambda a, b: closeup(a, b, 'stage', 'focus', shirt=EJEC, neural=True, hud=H(co='EL DIRECTOR GENERAL'))),
("se para frente a sus inversionistas", RM('sala_inversionistas', 'Auditorio o sala de conferencias con público de traje viendo un escenario (sin logos). 3–4 s.', 'business conference audience; investors meeting auditorium', text='INVERSIONISTAS', icon='chart_down')),
("y dice algo que ninguna empresa", lambda a, b: mascot_scene(a, b, 'LO QUE NADIE ADMITE', 'NINGUNA EMPRESA QUIERE DECIRLO', 'shock')),
("que mientras la vida siga cara", lambda a, b: paper(a, b, 'MIENTRAS LA VIDA SIGA CARA', 'NO ESPERA MÁS CLIENTES', [(f'<g>{STAMP("ADMITIDO", 1400, 820, 90, "#C4142A", -10)}</g>', .9, 'stamp')], flash=False)),
("Ese mismo día, sus acciones caen", lambda a, b: linechart(a, b, "ACCIONES DE McDONALD'S", [.82, .74, .78, .3], ['', '', '', '23 SEP'], '', col=CORAL, marks=((3, 'NIVEL MÁS BAJO EN CASI 4 AÑOS'),))),
("La cadena de comida barata más famosa", RM('mcdonalds_fachada_eeuu', "Fachada de un McDonald's en Estados Unidos (de día, letrero visible), toma estable.", "McDonald's restaurant exterior USA", P + ' · ' + PROP, text='LA MÁS FAMOSA DEL MUNDO', icon='burger', co='COMIDA BARATA')),
("en público que la gente ya no va", lambda a, b: deco(scene(a, b, 'street', [WK(900, 1700, s=1.25, t1=b - a)], hud=H(co='EN PÚBLICO')), ['empty_chair', 'down_arrow'], [('LA GENTE YA NO VA', 420, 860)])),
("lo más increíble es que la culpa", lambda a, b: deco(paper(a, b, 'LA CULPA NO FUE DE...', '¿QUIÉN TUVO LA CULPA?', [(STAMP('✗', 560, 700, 150), .8, 'stamp'), (STAMP('✗', 1360, 700, 150), 1.2, 'stamp')], flash=True), [('people', 560, 640, 230), ('warning', 1360, 640, 230)], [('UN COMPETIDOR', 560, 900), ('UNA CRISIS', 1360, 900)])),
("fue de un ticket", lambda a, b: ticket(a, b, [('COMBO BIG MAC', '1'), ('BEBIDA', '1'), ('PAPAS', '1')], '$18.00', 'TOTAL', 'TICKET', stamp='$18', icons=['phone'])),
("Eso marcaba el ticket de un combo", RM('ticket_mano_close', 'Mano sosteniendo un ticket de comida rápida (sin logo legible), close, luz de mostrador.', 'receipt in hand close up fast food', text='$18', icon='ticket', st='UN COMBO')),
("en un McDonald's de Estados Unidos", lambda a, b: usmap(a, b, pins=[('connecticut', 'EE. UU.', '#ffcb2e')], dots=60, hud=H(c=('$18', 'UN COMBO DE BIG MAC')))),
("La foto se volvió viral", RM('celular_redes_viral', 'Mano haciendo scroll rápido en redes en un celular (pantalla genérica, sin marcas legibles).', 'scrolling social media phone fast', text='VIRAL', icon='phone', st='MILLONES LA VIERON')),
("y millones de personas se", lambda a, b: deco(scene(a, b, 'street_plain', [G(380, 'angry', s=1.15), C(760, 'angry', s=1.3), G(1180, 'neutral', True, s=1.2), G(1560, 'angry', True, s=1.1)], [(bub(820, 330, '¿EN SERIO?', 44), .6)]), ['people', 'question'], [('MILLONES', 1650, 860)])),
("En qué momento McDonald's se volvió un lujo", lambda a, b: deco(title_card(a, b, '¿EN QUÉ MOMENTO\nSE VOLVIÓ UN LUJO?', 'street', flash=True), [('crown', 230, 250, 190), ('burger', 1690, 840, 190)])),
("pero la gente ya había tomado su decisión", lambda a, b: closeup(a, b, 'street_plain', 'angry', hud=H(co='YA DECIDIÓ'))),
# ===================== PROMESA DEL VIDEO 0:45–1:20 =====================
("Hoy te voy a contar como", RM('familia_comida_rapida', 'Familia comiendo hamburguesas y papas en un restaurante de comida rápida (sin logos dominantes), ambiente alegre.', 'family eating burgers fast food restaurant', text='PARA CUALQUIER FAMILIA', icon='family')),
("terminó cobrando", lambda a, b: deco(mascot_scene(a, b, 'COBRANDO', 'COMO SI FUERA OTRA COSA', 'smug'), ['crown', 'bag'])),
("Te voy a enseñar por qué", lambda a, b: stage_cards(a, b, ('CLIENTES', '↓', 'VAN MENOS', 'r'), ('LA CORPORACIÓN', '$$$', 'MILES DE MILLONES', 'g'), '¿CÓMO ES POSIBLE?', 'MENOS CLIENTES, MÁS DINERO', mascot=False)),
("Y te voy a contar algo que muy poca gente", lambda a, b: deco(scene(a, b, 'office', [EX(700, 'sly'), C(1250, 'neutral', True, s=1.3)], [(bub(780, 330, '¿CUÁNTO COBRAMOS?', 40), .5)]), ['robot', 'chip'], [('POCA GENTE LO SABE', 1500, 230)])),
("precio de tu hamburguesa ya puede", RM('menu_digital_precios', 'Menú digital iluminado de comida rápida con precios (pantallas), sin logo legible.', 'digital menu board fast food prices', text='¿UNA COMPUTADORA?', icon='chip')),
("qué está pasando con McDonald's aquí", lambda a, b: deco(mexmap(a, b, pins=[('cdmx', '¿Y AQUÍ?', '#ffcb2e')], hud=H(co='AL FINAL DEL VIDEO')), ['mx_flag'])),
("hay un dato que", lambda a, b: mascot_scene(a, b, 'UN DATO', 'QUE TE VA A SORPRENDER', 'shock')),
("Pero primero, una pregunta", lambda a, b: deco(closeup(a, b, 'counter', 'focus', look=.5, hud=H(co='UNA PREGUNTA')), ['question'])),
("Cómo sube tanto el precio", RM('hamburguesa_close_giro', 'Hamburguesa clásica girando o close en cámara lenta (genérica, sin marca).', 'burger close up rotating slow motion', text='CASI NO HA CAMBIADO', icon='burger', ct=('70', 'AÑOS'))),
("La respuesta empieza en un menú", RM('menu_restaurante_close', 'Menú de comida rápida con precios, cámara recorriéndolo de lado (sin logo legible).', 'fast food menu board pan', text='EL MENÚ', icon='magnifier')),
# ===================== LOS PRECIOS 1:25–2:35 =====================
("Según la propia McDonald's, entre", lambda a, b: deco(datacard(a, b, 'EE. UU. · 2019 → 2024', '+40 %', 'PRECIO PROMEDIO DE TODO SU MENÚ', "FUENTE: McDONALD'S", flash=True), ['ticket', 'up_arrow'])),
("Mac pasó de", lambda a, b: stage_cards(a, b, ('2019', '$4.39', 'BIG MAC', 'g'), ('2024', '$5.29', 'BIG MAC', 'r'), 'EL BIG MAC', 'EE. UU. · DÓLARES', mascot=False)),
("Las papas medianas", RM('papas_fritas_close', 'Papas fritas cayendo o en su caja, close con vapor (genérico).', 'french fries close up slow motion', ct=('$3.29', 'PAPAS MEDIANAS · ANTES $2.29'), icon='fries')),
("Y el combo del Big Mac", lambda a, b: ticket(a, b, [('COMBO BIG MAC 2019', '$7.29'), ('COMBO BIG MAC 2024', '$9.29')], '+$2.00', 'DIFERENCIA', 'COMBO', icons=['burger', 'fries'])),
("Para ponerlo en contexto", lambda a, b: bars(a, b, 'CUÁNTO SUBIÓ · 2019 → 2024', [('INFLACIÓN GENERAL', 21, TURQ, '~21 %'), ('COMER FUERA', 27, TURQ, '~27 %'), ("MENÚ McDONALD'S", 40, CORAL, '40 %')], "FUENTE: GOBIERNO DE EE. UU. · McDONALD'S", flash=True)),
("Comer fuera de casa se", RM('restaurante_gente_comiendo', 'Restaurante casual con gente comiendo (EE. UU.), toma amplia.', 'people eating restaurant casual dining', ct=('~27 %', 'COMER FUERA DE CASA'), icon='calendar')),
("Pero el menú de McDonald's subió todavía", lambda a, b: deco(mascot_scene(a, b, 'TODAVÍA MÁS', 'EL MENÚ SUBIÓ MÁS QUE TODO', 'angry'), ['up_arrow', 'ticket'])),
("La empresa se defendió", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'neutral', s=1.4)], [(bub(900, 320, 'SUELDOS · COMIDA · EMPAQUES', 38), .4)], hud=H(lo=('LA EMPRESA SE DEFENDIÓ', 'SUS COSTOS TAMBIÉN SUBIERON'))), ['bills'])),
("Y en parte es cierto", RM('cocina_industrial_carne', 'Cocina de restaurante: carne en la plancha, aceite, empleados (sin caras de frente).', 'restaurant kitchen grill burgers cooking', text='EN PARTE ES CIERTO', icon='gear', st='PANDEMIA')),
("del papel, de los salarios", lambda a, b: deco(paper(a, b, 'LA PANDEMIA DISPARÓ', 'LOS COSTOS', []), [('burger', 420, 560, 210), ('fries', 800, 560, 210), ('ticket', 1180, 560, 210), ('bills', 1560, 560, 210)], [('CARNE', 420, 800), ('ACEITE', 800, 800), ('PAPEL', 1180, 800), ('SALARIOS', 1560, 800)])),
("Pero cada empresa tenía dos caminos", lambda a, b: stage_cards(a, b, ('CAMINO 1', 'ABSORBER', 'UNA PARTE DEL GOLPE', 'g'), ('CAMINO 2', 'PASARLO', 'COMPLETO AL CLIENTE', 'r'), 'DOS CAMINOS', 'CADA EMPRESA TENÍA QUE ELEGIR', mascot=False)),
("Y para millones de personas frente a la caja", RM('pago_caja_tarjeta', 'Persona pagando en caja o terminal de un restaurante de comida rápida (manos, sin caras).', 'paying card terminal fast food counter', text='ELIGIÓ EL SEGUNDO', icon='register')),
("la pandemia fue la excusa", lambda a, b: film(a, b, 'LA EXCUSA', 'EL RESTO FUE DECISIÓN', 'REC', 'LA PANDEMIA')),
("Si alguna vez sentiste", RM('ticket_largo_mano', 'Mano sosteniendo un ticket largo frente a la cámara, gesto de sorpresa (sin caras).', 'long receipt shock hand', text='¿TE COBRARON DE MÁS?', icon='ticket', sub=1.4)),
# ===================== EL DUEÑO (anuncio) 2:42–2:58 =====================
("Ahora, para entender por qué McDonald's podía", lambda a, b: deco(scene(a, b, 'office', [EX(900, 'sly', s=1.4)], [(bub(980, 330, '¿SUBIMOS OTRA VEZ?', 40), .5)]), ['bag', 'up_arrow'], [('SIN MIEDO', 1600, 860)])),
("quién es el verdadero dueño", lambda a, b: deco(title_card(a, b, '¿QUIÉN ES EL\nVERDADERO DUEÑO?', 'street'), [('key', 230, 250, 190), ('store', 1690, 840, 190)])),
("Y casi seguro no es", lambda a, b: mascot_scene(a, b, 'NO ES McDONALD\'S', 'CASI SEGURO', 'smug')),
("Pero antes, vamos al momento", RM('diner_anos_50_archivo', 'Foto antigua de un restaurante o autoservicio de hamburguesas de los años 40–50 (archivo de dominio público).', '1950s drive-in restaurant photo public domain', ARCH, ext='jpg', text='DONDE TODO EMPEZÓ', icon='calendar')),
# ===================== LA PROMESA 2:58–4:40 =====================
("San Bernardino, California", lambda a, b: film(a, b, '1948', 'SAN BERNARDINO, CALIFORNIA', 'PLAY', 'LA PROMESA', flash=True)),
("Dos hermanos, Richard y", lambda a, b: deco(scene(a, b, 'street', [BRO(760, 'smile', s=1.35), BRO(1060, 'smile', True, s=1.35)], hud=H(lo=('RICHARD Y MAURICE McDONALD', 'DOS HERMANOS'))), ['store', 'burger'])),
("tienen un restaurante que funciona bien", RM('restaurante_vintage_archivo', 'Foto de archivo de un restaurante de hamburguesas de los 40–50 con autos de la época (dominio público).', '1940s hamburger stand photo; vintage drive-in public domain', ARCH, ext='jpg', text='FUNCIONA BIEN', icon='star')),
("deciden cerrarlo unos meses", lambda a, b: scene(a, b, 'street', [BRO(700, 'neutral', s=1.3), BRO(1000, 'sly', True, s=1.3)], [(STAMP('CERRADO', 1480, 520, 100), .4, 'stamp')], hud=H(co='UNOS MESES'))),
("Quitan a los meseros", lambda a, b: deco(paper(a, b, 'LO PRIMERO', 'QUITAN...', [(STAMP('✗', 640, 640, 170), .7, 'stamp'), (STAMP('✗', 1280, 640, 170), 1.3, 'stamp')]), [('people', 640, 600, 240), ('empty_chair', 1280, 600, 220)], [('LOS MESEROS', 640, 880), ('LOS PLATOS DE CERÁMICA', 1280, 880)])),
("dejan un menú mínimo", lambda a, b: deco(paper(a, b, 'UN MENÚ MÍNIMO', 'SOLO 4 COSAS', []), [('burger', 380, 590, 220), ('fries', 780, 590, 220), ('soda', 1160, 590, 220), ('soda', 1540, 590, 220)], [('HAMBURGUESAS', 380, 830), ('PAPAS', 780, 830), ('MALTEADAS', 1160, 830), ('REFRESCOS', 1540, 830)])),
("Y convierten la cocina en una línea", lambda a, b: deco(scene(a, b, 'kitchen', [BRO(420, 'focus', s=1.15), G(760, 'focus', s=1.15, col='#f4f0e8', extra=HAT), G(1100, 'focus', s=1.15, col='#f4f0e8', extra=HAT), G(1440, 'focus', s=1.15, col='#f4f0e8', extra=HAT)], hud=H(lo=('UNA LÍNEA DE PRODUCCIÓN', 'CADA PERSONA, UNA SOLA TAREA'))), ['gear', 'clock'])),
("como una fábrica de autos", RM('linea_ensamblaje_archivo', 'Línea de ensamblaje de autos antigua (archivo de dominio público) u operarios en cadena.', 'vintage car assembly line 1940s public domain', ARCH, text='COMO UNA FÁBRICA', icon='factory')),
("a toda velocidad", RM('cocina_rapida_hamburguesas', 'Manos armando hamburguesas a gran velocidad en una cocina (timelapse o cámara rápida).', 'fast burger assembly kitchen speed', text='A TODA VELOCIDAD', icon='clock')),
("una hamburguesa por 15 centavos", lambda a, b: deco(datacard(a, b, 'EL RESULTADO · 1948', '15¢', 'UNA HAMBURGUESA · CENTAVOS DE DÓLAR', 'SAN BERNARDINO, CALIFORNIA', bigcol=VERDE, flash=True), ['coin', 'burger'])),
("Eso no era solo", lambda a, b: deco(paper(a, b, 'NO ERA SOLO UN PRECIO', 'ERA SU IDENTIDAD', []), ['coin', 'heart' if False else 'star', 'family'])),
("McDonald's nació para que una familia", RM('familia_vintage_comiendo', 'Familia de los años 50–60 comiendo fuera (foto de archivo de dominio público) o familia actual en mesa sencilla.', '1950s family eating out photo public domain', ARCH + ' · ' + P, text='SIN PENSARLO DOS VECES', icon='family')),
("En 1954 llega un vendedor", lambda a, b: deco(scene(a, b, 'street', [WK(250, 900, s=1.3, shirt=EJEC, t1=b - a), BRO(1300, 'smile', True, s=1.25), BRO(1520, 'smile', True, s=1.25)], hud=H(lo=('RAY KROC', 'VENDEDOR DE MÁQUINAS PARA MALTEADAS'), co='1954')), ['soda'])),
("Lo que ve en San Bernardino", lambda a, b: closeup(a, b, 'street', 'focus', shirt=EJEC, neural=True, hud=H(co='LO DEJA IMPACTADO'))),
("No ve hamburguesas", lambda a, b: deco(paper(a, b, 'NO VE HAMBURGUESAS', 'VE UN SISTEMA', [(STAMP('✗', 520, 640, 150), .6, 'stamp')]), [('burger', 520, 620, 230), ('gear', 1380, 620, 260)])),
("que se puede copiar en cualquier ciudad", lambda a, b: worldmap(a, b, hi=[(c_, '#7a1022') for c_ in ('United States of America', 'Canada', 'Mexico', 'Brazil', 'United Kingdom', 'France', 'Germany', 'Japan', 'China', 'Australia', 'Russia', 'India', 'Spain', 'Argentina')], pins=[('usa', 'EL SISTEMA', '#ffcb2e')], hud=H(co='CUALQUIER CIUDAD DEL MUNDO'))),
("los hermanos de dejarlo vender", lambda a, b: deco(scene(a, b, 'office', [EX(640, 'sly', s=1.3), BRO(1150, 'neutral', True, s=1.25), BRO(1400, 'neutral', True, s=1.25)], [(bub(700, 330, 'FRANQUICIAS', 46), .4)]), ['store', 'key'])),
("y en 1961 les compra", lambda a, b: deco(datacard(a, b, '1961', '$2.7 M', 'LES COMPRA EL NEGOCIO COMPLETO', 'DÓLARES · RAY KROC'), ['bag', 'handshake' if False else 'key'])),
("McDonald's crece como ninguna otra", RM('ciudad_letreros_comida_rapida', 'Avenida o carretera con muchos letreros de comida rápida (EE. UU.), autos pasando, toma aérea si se puede.', 'fast food signs highway aerial USA', text='COMO NINGUNA OTRA MARCA', icon='plane_world')),
("Y durante décadas cumple tres promesas", lambda a, b: deco(paper(a, b, 'DURANTE DÉCADAS', 'TRES PROMESAS', []), [('burger', 420, 600, 220), ('clock', 960, 600, 220), ('coin', 1500, 600, 220)], [('SABES QUÉ VAS A COMER', 420, 840), ('TE LO DAN EN MINUTOS', 960, 840), ('LO PUEDES PAGAR', 1500, 840)])),
("cuando alguien dice que McDonald's está caro", RM('cliente_mira_ticket', 'Cliente mirando su ticket con cara de molestia (puede ser de espaldas/medio cuerpo, sin marca).', 'customer looking at receipt upset', PROP + ' · ' + P, text='¿CARO?', icon='ticket')),
("Un restaurante elegante puede", lambda a, b: stage_cards(a, b, ('RESTAURANTE ELEGANTE', 'CARO', 'SE VALE', 'g'), ("McDONALD'S", 'CARO', 'NO TIENE SENTIDO', 'r'), 'EL GOLPE ES MÁS FUERTE', '', mascot=False)),
("Si McDonald's deja de ser barato", lambda a, b: deco(title_card(a, b, 'DEJA DE TENER\nSENTIDO', 'street_plain'), [('broken_heart', 230, 250, 190), ('coin', 1690, 840, 190)])),
# ===================== EL DUEÑO 4:28–6:20 =====================
("la pregunta del millón", lambda a, b: deco(mascot_scene(a, b, 'LA PREGUNTA', 'DEL MILLÓN', 'shock'), ['bag', 'question'])),
("Quién es el dueño de tu McDonald's", lambda a, b: deco(paper(a, b, '¿QUIÉN ES', 'EL DUEÑO?', [], flash=True), [('key', 400, 620, 260), ('store', 1520, 620, 260)])),
("alrededor del 95%", lambda a, b: donut(a, b, 95, 'LOS OPERAN FRANQUICIATARIOS', 'RESTAURANTES EN EE. UU. · ALREDEDOR DEL', icons=['store', 'people'])),
("empresarios independientes", RM('gerente_restaurante', 'Dueño o gerente de un restaurante de comida rápida revisando su local (sin uniforme de marca visible).', 'restaurant owner manager checking store', text='EMPRESARIOS INDEPENDIENTES', icon='store', st='PAGAN POR LA MARCA')),
("La corporación casi no cocina", lambda a, b: deco(scene(a, b, 'office', [EX(960, 'sly', s=1.4)]), [], [('CASI NO COCINA', 380, 300), ('CASI NO CONTRATA', 1540, 300), ('CASI NO LIMPIA', 1540, 820)])),
("Entonces, de qué vive", lambda a, b: deco(mascot_scene(a, b, '¿DE QUÉ VIVE?', 'SI CASI NO COCINA', 'sly'), ['bag'])),
("la empresa es dueña del terreno", lambda a, b: deco(scene(a, b, 'street', [EX(500, 'sly', s=1.3), G(1400, 'neutral', True, s=1.2)], hud=H(lo=('DUEÑA DEL TERRENO', 'O DEL LOCAL'))), ['house', 'key'])),
("También le paga la renta", RM('manos_contando_dinero', 'Manos contando billetes sobre un mostrador (sin caras).', 'hands counting money cash counter', text='TAMBIÉN LA RENTA', icon='house')),
("Uno de los primeros genios financieros", lambda a, b: deco(scene(a, b, 'office', [EX(800, 'sly', s=1.4, extra=tie('#ff3448') + glasses())], hud=H(lo=('HARRY SONNEBORN', 'GENIO FINANCIERO DE LA COMPAÑÍA'))), ['chart_up', 'building'])),
("no está en el negocio", lambda a, b: deco(paper(a, b, 'LA IDEA FAMOSA', 'BIENES RAÍCES', [(STAMP('✗', 520, 640, 150), .4, 'stamp')], flash=True), [('burger', 520, 620, 230), ('house', 1400, 620, 260)], [('NO HAMBURGUESAS', 520, 860), ('TERRENOS Y LOCALES', 1400, 860)])),
("Y aquí está el detalle", lambda a, b: film(a, b, 'EL DETALLE', 'QUE LO CAMBIA TODO', 'REC', 'RENTA + REGALÍAS')),
("se calcula sobre las ventas", lambda a, b: stage_cards(a, b, ('NO SOBRE', 'GANANCIAS', 'LO QUE QUEDA', 'g'), ('SOBRE', 'VENTAS', 'TODO LO QUE ENTRA', 'r'), 'RENTA Y REGALÍAS', 'ASÍ SE CALCULAN', mascot=False)),
("sobre las ventas. No", lambda a, b: closeup(a, b, 'office', 'focus', look=-.4, hud=H(co='SOBRE LAS VENTAS'))),
("sencillo, con números inventados", lambda a, b: deco(paper(a, b, 'UN EJEMPLO SENCILLO', 'NÚMEROS INVENTADOS', []), ['store', 'bills'])),
("Un restaurante vende un millón", lambda a, b: deco(datacard(a, b, 'EJEMPLO', '$1,000,000', 'VENTAS DE UN RESTAURANTE AL AÑO', 'NÚMEROS INVENTADOS PARA EXPLICAR'), ['store'])),
("y un porcentaje de esas ventas", lambda a, b: (lambda sh: (sh.layers.append(mg.Route([(420, 620), (960, 420), (1500, 620)], t_in=.6, dur=1.0)), sh)[1])(deco(scene(a, b, 'street_plain', [], hud=H(co='DIRECTO A LA CORPORACIÓN')), [('store', 420, 640, 260), ('building', 1500, 600, 280), ('bills', 960, 380, 160)], [('UN PORCENTAJE', 960, 860)]))),
("Ahora ese restaurante sube sus precios", lambda a, b: deco(datacard(a, b, 'EJEMPLO · SUBE PRECIOS', '$1,200,000', 'VENTAS CON PRECIOS MÁS ALTOS', 'NÚMEROS INVENTADOS PARA EXPLICAR', bigcol=VERDE), ['up_arrow'])),
("sueldos, carne, aceite, luz", lambda a, b: deco(paper(a, b, 'PERO SUS COSTOS', 'SUBEN TODAVÍA MÁS', []), [('bills', 400, 600, 200), ('burger', 800, 600, 200), ('fries', 1180, 600, 200), ('warning', 1560, 600, 200)], [('SUELDOS', 400, 830), ('CARNE', 800, 830), ('ACEITE', 1180, 830), ('LUZ', 1560, 830)])),
("El dueño del local termina ganando menos", lambda a, b: deco(scene(a, b, 'counter', [G(900, 'angry', s=1.35, col='#6a4048')], hud=H(lo=('EL DUEÑO DEL LOCAL', 'GANA MENOS QUE ANTES'))), ['down_arrow', 'bills'])),
("y McDonald's cobra su porcentaje", lambda a, b: stage_cards(a, b, ('EL DUEÑO DEL LOCAL', '↓', 'GANA MENOS', 'r'), ("McDONALD'S", '↑', 'GANA MÁS', 'g'), 'SIN MOVER UN DEDO', 'COBRA SOBRE $1,200,000', mascot=False)),
("Por eso, en 2025, de cada 100", lambda a, b: deco(datacard(a, b, "McDONALD'S · 2025", 'CASI 1/2', 'DE CADA $100 DE INGRESOS FUE GANANCIA DE OPERACIÓN', "FUENTE: McDONALD'S", bigcol=VERDE, flash=True), ['bag', 'chart_up'])),
("Un restaurante común se daría", RM('restaurante_familiar_cocina', 'Restaurante familiar pequeño: cocina sencilla o dueño atendiendo (sin marcas).', 'small family restaurant kitchen owner', text='UNA PEQUEÑA FRACCIÓN', icon='store')),
("Es una máquina perfecta", lambda a, b: deco(paper(a, b, 'MIENTRAS LAS VENTAS SUBAN', 'UNA MÁQUINA PERFECTA', []), [('gear', 520, 620, 260), ('gear', 820, 700, 180), ('bag', 1400, 620, 240)])),
("aunque llegue la misma gente", RM('cambio_precio_menu', 'Precio cambiando en un menú o etiqueta de precio (close), o persona cambiando un precio.', 'price tag change close up menu price', text='SUBIR LOS PRECIOS', icon='up_arrow')),
("Pero esa máquina tenía un punto débil", lambda a, b: film(a, b, '1', 'PUNTO DÉBIL', 'REC', 'UNO SOLO')),
("Necesita que el cliente siga entrando", RM('gente_entrando_restaurante', 'Gente entrando por la puerta de un restaurante de comida rápida (EE. UU.), toma desde adentro o afuera.', 'people entering fast food restaurant door', text='QUE SIGAN ENTRANDO', icon='people')),
("alguien siga formado en la caja", lambda a, b: deco(scene(a, b, 'counter', [G(560, 'neutral', s=1.2), G(820, 'neutral', s=1.2), C(1080, 'smile', s=1.3), G(1340, 'neutral', s=1.15)]), ['line_queue', 'register'])),
("Si la fila se vacía", lambda a, b: deco(scene(a, b, 'counter', [], [(STAMP('VACÍA', 960, 560, 130), .5, 'stamp')], hud=H(co='NO HAY PRECIO QUE ALCANCE')), ['empty_chair'])),
# ===================== EL TICKET 6:22–7:10 =====================
("Y entonces llegó el ticket", lambda a, b: deco(title_card(a, b, 'Y ENTONCES\nLLEGÓ EL TICKET', 'counter', flash=True), [('ticket', 230, 250, 190), ('phone', 1690, 840, 190)])),
("Fue en 2023. Alguien publicó", RM('foto_ticket_celular', 'Persona tomando foto a un ticket con el celular (manos), mesa de comida rápida.', 'taking photo of receipt with phone', text='LA FOTO', icon='phone', co='2023')),
("de Connecticut junto a una autopista", lambda a, b: usmap(a, b, hi=[('Connecticut', '#7a1022')], pins=[('connecticut', 'CONNECTICUT', '#ffcb2e')], hud=H(c=('$18', 'COMBO DE BIG MAC · JUNTO A UNA AUTOPISTA')))),
("McDonald's aclaró que era una excepción", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'neutral', s=1.4)], [(bub(900, 320, 'ES UNA EXCEPCIÓN', 46), .4)]), ['warning'])),
("Técnicamente tenía razón", lambda a, b: closeup(a, b, 'counter', 'sly', hud=H(co='YA ERA TARDE'))),
("Las redes se llenaron", lambda a, b: deco(board(a, b, 'grid', 'LAS REDES', 'SE LLENARON DE TICKETS', []), [('ticket', x, y, 150) for x, y in ((300, 420), (620, 640), (960, 460), (1300, 660), (1620, 430), (460, 860), (1140, 880), (1700, 820))])),
("comparando lo que pagaba hace unos años", RM('dos_tickets_comparacion', 'Dos tickets lado a lado sobre una mesa, dedo señalando el total (sin logos).', 'two receipts comparison table', PROP, text='ANTES VS AHORA', icon='magnifier')),
("El problema nunca fue un solo ticket", lambda a, b: mascot_scene(a, b, 'NO FUE UN TICKET', 'EL PROBLEMA', 'angry')),
("El problema es que la gente lo creyó", lambda a, b: closeup(a, b, 'street', 'focus', hud=H(co='LO CREYÓ'))),
("porque en su propio McDonald's", RM('kiosco_pedido_pantalla', 'Persona ordenando en kiosco de pantalla táctil de comida rápida (manos, pantalla genérica).', 'self order kiosk fast food touch screen', text='PAGANDO DEMASIADO', icon='coin')),
# ===================== COMENTARIOS (7:01 · 37 %) =====================
("Y ahora quiero", W(lambda a, b: stage_cards(a, b, ('SÍ', '✓', 'TODAVÍA VALE', 'g'), ('NO', '✗', 'YA NO VALE', 'r'), '¿VALE LO QUE CUESTA?', 'TU OPINIÓN', mascot=False), COM(1.0))),
("Escríbelo en los comentarios", RM('manos_escribiendo_celular', 'Manos escribiendo un comentario en el celular (pantalla genérica).', 'hands typing phone comment', text='SÍ O NO', icon='phone', com=.3)),
# ===================== DEJÓ DE IR 7:12–8:00 =====================
("Lo que se rompió fue la confianza", lambda a, b: deco(title_card(a, b, 'LO QUE SE ROMPIÓ\nFUE LA CONFIANZA', 'street_plain'), [('broken_heart', 230, 250, 190)])),
("no organizó un boycott", lambda a, b: deco(paper(a, b, 'LA GENTE NO HIZO', 'NI BOICOT, NI MARCHAS', [(STAMP('✗', 560, 650, 150), .5, 'stamp'), (STAMP('✗', 1360, 650, 150), .9, 'stamp')]), [('warning', 560, 620, 220), ('people', 1360, 620, 230)])),
("Hizo algo mucho más simple", lambda a, b: closeup(a, b, 'street_plain', 'sly', look=.3, hud=H(co='MÁS PELIGROSO'))),
("Dejó de ir", lambda a, b: deco(scene(a, b, 'street', [WK(1000, 1850, s=1.3, t1=b - a)], [(STAMP('DEJÓ DE IR', 640, 650, 110), .3, 'stamp')], flash=True), ['down_arrow'])),
("A lo largo de 2024", lambda a, b: linechart(a, b, 'CLIENTES DE BAJOS INGRESOS · 2024', [.85, .7, .58, .4], ['', '', '', '2024'], "FUENTE: McDONALD'S", col=CORAL, marks=((3, 'CADA VEZ MENOS'),))),
("justo el público para el que", RM('trabajadores_comiendo', 'Trabajadores comiendo comida rápida en su descanso (obra, oficina), sin marcas.', 'workers lunch break fast food', text='SU PÚBLICO', icon='people')),
("Y en junio de ese año", lambda a, b: film(a, b, 'JUNIO 2024', 'LA PRIMERA RENDICIÓN', 'REC', 'EE. UU.')),
("La misma empresa que había subido", lambda a, b: stage_cards(a, b, ('ANTES', '+40 %', 'SUBIÓ EL MENÚ', 'r'), ('JUNIO 2024', '$5', 'UN COMBO NUEVO', 'g'), 'LA RENDICIÓN', 'EE. UU.', mascot=False)),
("Piénsalo, después de años", lambda a, b: mascot_scene(a, b, 'PIÉNSALO', 'DESPUÉS DE DEFENDER CADA CENTAVO', 'smug')),
("tuvo que salir a ofrecer comida barata", RM('combo_economico_letrero', 'Letrero o cartel de combo económico en un restaurante de comida rápida (sin logo legible).', 'value meal sign fast food deal', text='COMIDA BARATA', icon='coin', st='¡REGRESA!')),
# ===================== E. COLI 8:00–8:40 =====================
("Pero antes de que el plan funcionara", lambda a, b: closeup(a, b, 'office', 'neutral', shirt=EJEC, hud=H(ti='NADIE LO ESPERABA.'))),
("En octubre de 2024, las autoridades", RM('laboratorio_microscopio', 'Laboratorio de salud: microscopio, muestras, guantes (genérico).', 'laboratory microscope samples health', text='BROTE DE E. COLI', icon='germ', co='OCTUBRE 2024')),
("relacionado con el cuarto de libra", lambda a, b: deco(paper(a, b, 'RELACIONADO CON', 'EL CUARTO DE LIBRA', [], flash=True), [('burger', 640, 620, 260), ('germ', 1280, 620, 240)])),
("104 personas enfermaron", lambda a, b: usmap(a, b, dots=104, dots_col='#27D36A', hud=H(c=('104', 'PERSONAS ENFERMARON'), co='EN 14 ESTADOS'))),
("34 terminaron en el hospital", lambda a, b: deco(stage_cards(a, b, ('EN EL HOSPITAL', '34', 'PERSONAS', 'r'), ('MURIÓ', '1', 'PERSONA', 'r'), 'EL BROTE', 'OCTUBRE 2024', mascot=False), ['hospital'])),
("La causa más probable fue la cebolla", lambda a, b: (lambda sh: (sh.layers.append(mg.HandCircle(960, 520, 230, 200, t_in=.9)), sh)[1])(deco(scene(a, b, 'kitchen', [], hud=H(lo=('CEBOLLA EN RODAJAS', 'DE UN PROVEEDOR'))), [('onion', 960, 520, 330)], [('LA CAUSA MÁS PROBABLE', 1500, 260)]))),
("retiró el cuarto de libra de una de cada cinco", RM('restaurante_cerrado_noche', "Fachada de McDonald's o restaurante de comida rápida de noche, poca gente.", "McDonald's at night exterior", P + ' · ' + PROP, ct=('1 DE 5', 'SUCURSALES SIN CUARTO DE LIBRA'), icon='burger')),
("Cambió de proveedor", lambda a, b: deco(paper(a, b, 'DICIEMBRE 2024', 'INVESTIGACIÓN CERRADA', [(STAMP('CERRADO', 1350, 780, 100), .6, 'stamp')]), ['news', 'magnifier'])),
("la otra cara de la fábrica", lambda a, b: film(a, b, '1948', 'LA OTRA CARA DE LA FÁBRICA', 'PLAY', 'EL MISMO SISTEMA')),
("El mismo sistema que hace que una hamburguesa", RM('produccion_hamburguesas_serie', 'Producción en serie: muchas hamburguesas iguales en línea o bandejas (genérico).', 'burgers production line identical', text='IDÉNTICA EN TODO EL PAÍS', icon='gear')),
("ingrediente contaminado llegue", lambda a, b: usmap(a, b, dots=70, dots_col='#27D36A', hud=H(co='14 ESTADOS AL MISMO TIEMPO'))),
# ===================== 2025: LA CUENTA 8:37–10:05 =====================
("Y en 2025 llegó la cuenta", lambda a, b: deco(title_card(a, b, 'Y EN 2025\nLLEGÓ LA CUENTA', 'office', flash=True), [('ticket', 230, 250, 190), ('chart_down', 1690, 840, 190)])),
("primeros tres meses del año", lambda a, b: deco(datacard(a, b, 'ENE–MAR 2025 · EE. UU.', '−3.6 %', 'VENTAS COMPARABLES', 'SU PEOR CAÍDA DESDE LA PANDEMIA'), ['chart_down'])),
("Y el director general Chris", RM('retrato_ceo_mcdonalds', "Foto oficial del director general de McDonald's (Chris Kempczinski) de la sala de prensa.", "Chris Kempczinski McDonald's CEO official photo", KIT, ext='jpg', lo=('CHRIS KEMPCZINSKI', 'DIRECTOR GENERAL'), icon='warning')),
("las visitas de los clientes de bajos ingresos", lambda a, b: linechart(a, b, 'VISITAS · CLIENTES DE BAJOS INGRESOS', [.8, .62, .5, .3], ['', '', '', '2025'], 'TODA LA INDUSTRIA DE COMIDA RÁPIDA', col=CORAL, marks=((3, 'CASI DOBLE DÍGITO'),))),
("Y la clase media también", lambda a, b: deco(scene(a, b, 'street', [WK(900, 1800, s=1.2, t1=b - a), WK(700, 1600, s=1.1, shirt='#6a4048', t1=b - a)], hud=H(co='TAMBIÉN SE ALEJA')), [], [('LA CLASE MEDIA', 400, 300)])),
("escúchalo otra vez", lambda a, b: closeup(a, b, 'street_plain', 'focus', look=-.3, hud=H(co='ESCÚCHALO OTRA VEZ'))),
("La comida rápida, que nació", lambda a, b: stage_cards(a, b, ('NACIÓ PARA', 'TODOS', 'LA GENTE COMÚN', 'g'), ('AHORA DEPENDE DE LOS QUE', 'MÁS GANAN', 'LOS DE MAYOR INGRESO', 'r'), 'LA COMIDA RÁPIDA', '', mascot=False)),
("Y luego llegó la calificación", RM('calificacion_estrellas_celular', 'Persona calificando con estrellas en el celular (pantalla genérica de encuesta).', 'rating stars phone app review', text='LA CALIFICACIÓN', icon='star_empty')),
("En el índice americano de satisfacción", lambda a, b: deco(bars(a, b, 'SATISFACCIÓN DEL CLIENTE · 2025', [('PROMEDIO DE LA INDUSTRIA', 79, TURQ, '79'), ("McDONALD'S", 70, CORAL, '70 · ÚLTIMO')], 'FUENTE: ÍNDICE AMERICANO DE SATISFACCIÓN DEL CLIENTE', flash=True), [('medal_last', 1720, 160, 150)])),
("La gente perdona que algo sea barato", lambda a, b: stage_cards(a, b, ('BARATO', '✓', 'Y REGULAR', 'g'), ('CARO', '✓', 'Y EXCELENTE', 'g'), 'LA GENTE PERDONA', 'ESTA COMBINACIÓN ES LETAL', mascot=False)),
("Lo que no perdona es pagar", lambda a, b: deco(mascot_scene(a, b, 'CARO + REGULAR', 'LO QUE NO PERDONA', 'angry'), ['star_empty', 'bag'])),
("Así que McDonald's dio marcha atrás", RM('menu_ofertas_letrero', 'Menú de ofertas iluminado (comida rápida), cámara acercándose.', 'fast food value menu board', text='MARCHA ATRÁS', icon='down_arrow')),
("Trajo de", lambda a, b: ticket(a, b, [('ROLLITOS DE POLLO', '$2.99')], '$2.99', 'OFERTA', 'REGRESAN', stamp='¡VOLVIÓ!', icons=['nuggets'])),
("Bajó el precio de varios combos", lambda a, b: deco(scene(a, b, 'counter', [C(800, 'smile', s=1.3), G(1150, 'smile', True, s=1.2)], hud=H(lo=('MONOPOLY REGRESA', 'DESPUÉS DE CASI 10 AÑOS'))), ['down_arrow', 'star'], [('COMBOS MÁS BARATOS', 1550, 260)])),
("En los últimos 3 meses", lambda a, b: deco(datacard(a, b, 'OCT–DIC 2025 · EE. UU.', '+6.8 %', 'VENTAS COMPARABLES', 'SU MEJOR TRIMESTRE EN 2 AÑOS', bigcol=VERDE), ['chart_up'])),
("Cuando McDonald's volvió a sentirse", RM('restaurante_lleno_gente', 'Restaurante de comida rápida lleno de gente, fila en el mostrador (EE. UU.).', 'busy fast food restaurant crowd line', text='LA GENTE REGRESÓ', icon='people')),
("Parecía un final feliz", lambda a, b: deco(title_card(a, b, '¿UN FINAL FELIZ?', 'street'), [('star', 230, 250, 190)])),
("pero el karma todavía no había", lambda a, b: mascot_scene(a, b, 'EL KARMA', 'TODAVÍA NO TERMINABA', 'smug')),
("Si esta historia te está abriendo", RM('ojos_pantalla_noticias', 'Persona leyendo en su celular de noche, luz de pantalla en la cara (sin rostro reconocible) o noticias de negocios genéricas.', 'person reading phone at night screen light', text='APENAS VAMOS A LA MITAD', icon='magnifier', sub=1.2)),
# ===================== 2026 10:10–12:30 =====================
("Porque lo que pasó en 2026", lambda a, b: film(a, b, '2026', 'LO MÁS REVELADOR', 'REC', 'EE. UU.', flash=True)),
("A mediados de 2026", lambda a, b: deco(datacard(a, b, 'MEDIADOS DE 2026 · EE. UU.', '+0.8 %', 'VENTAS COMPARABLES', "APENAS · FUENTE: McDONALD'S", bigcol=LIMA), ['chart_up'])),
("y ese crecimiento no vino", lambda a, b: stage_cards(a, b, ('LAS VISITAS', '↓', 'BAJARON', 'r'), ('EL TICKET', '↑', 'CADA UNO PAGÓ MÁS', 'g'), '¿DE DÓNDE VINO?', 'NO VINO DE MÁS GENTE', mascot=False)),
("Según estimaciones de la firma", lambda a, b: linechart(a, b, 'TRÁFICO VS. AÑO ANTERIOR · 2026', [.5, .38, .42, .33, .36], ['MARZO', '', '', '', ''], 'FUENTE: PLACER.AI (ESTIMACIONES)', col=CORAL, marks=((0, 'POR DEBAJO CADA MES'),))),
("La empresa lanzó un nuevo menú", RM('menu_barato_tres_dolares', 'Productos baratos de comida rápida en bandeja: hamburguesa pequeña, papas chicas (genérico).', 'cheap fast food items tray', ct=('<$3', 'NUEVO MENÚ'), icon='coin')),
("No funcionó", lambda a, b: deco(paper(a, b, 'NO FUNCIONÓ', 'CERCA DE 1/3 NO SE SUMÓ', [(STAMP('✗', 1500, 760, 140), .7, 'stamp')]), [('store', 480, 620, 200), ('store', 760, 620, 200), ('store', 1040, 620, 200)], [('FRANQUICIATARIOS', 760, 860)])),
("En agosto, McDonald's cambió al presidente", lambda a, b: scene(a, b, 'office', [WK(900, 1800, s=1.3, shirt=EJEC, t1=b - a), EX(500, 'smile', s=1.3)], hud=H(lo=('SALE JOE ERLINGER · ENTRA SKYE ANDERSON', 'PRESIDENTE EN EE. UU.'), co='AGOSTO 2026'))),
("y así llegamos al 23", lambda a, b: deco(title_card(a, b, '23 DE SEPTIEMBRE', 'stage', flash=True), [('calendar', 230, 250, 190)])),
("McDonald's presentó su nueva estrategia", RM('presentacion_escenario', 'Presentación corporativa en un escenario con pantalla grande (sin logos), público.', 'corporate presentation stage screen audience', text='ESTRATEGIA "NEXT"', icon='chart_up')),
("Un paquete de alrededor de", lambda a, b: deco(datacard(a, b, 'ESTRATEGIA NEXT', '$8,500 M', 'DÓLARES PARA FRANQUICIATARIOS HASTA 2036', 'RENTAS CON DESCUENTO + MODERNIZAR RESTAURANTES'), ['bag', 'store'])),
("Suena generoso", lambda a, b: closeup(a, b, 'stage', 'neutral', shirt=EJEC, hud=H(co='VISITAS ESTANCADAS'))),
("la empresa se puso una meta", lambda a, b: stage_cards(a, b, ('CLIENTES', '=', 'ESTANCADOS', 'r'), ('MARGEN', '+50 %', 'META PARA 2030', 'g'), 'LA META', 'MÁS DE LA MITAD DE SUS INGRESOS', mascot=False)),
("Menos clientes en el horizonte", lambda a, b: deco(mascot_scene(a, b, 'MÁS MARGEN', 'MENOS CLIENTES', 'sly'), ['bag', 'line_queue'])),
("Sus acciones llegaron a caer", lambda a, b: linechart(a, b, 'ACCIONES · 23 DE SEPTIEMBRE', [.7, .66, .7, .3], ['', '', '', 'ESE DÍA'], '', col=CORAL, marks=((3, '−6.5 %'),))),
("En lo que iba del año", lambda a, b: deco(datacard(a, b, 'EN LO QUE IBA DE 2026', '−22 %', 'VALOR DE SUS ACCIONES', 'ALREDEDOR DE · EN LO QUE IBA DEL AÑO'), ['chart_down'])),
("Y el 4 de noviembre", lambda a, b: film(a, b, '4 NOV', 'LA CONFIRMACIÓN', 'REC', '2026')),
("Entre julio y septiembre, las ventas", lambda a, b: deco(datacard(a, b, 'JUL–SEP 2026 · EE. UU.', '−0.2 %', 'VENTAS COMPARABLES', 'SU PRIMERA CAÍDA DESDE PRINCIPIOS DE 2025'), ['chart_down'])),
("Según la agencia Associated", RM('gasolinera_precios', 'Gasolinera con precios altos en el letrero o bomba cargando (EE. UU.).', 'gas station prices sign USA', text='GASOLINA CARA', icon='down_arrow', co='FUENTE: ASSOCIATED PRESS')),
("En detalle que lo dice todo", lambda a, b: usmap(a, b, dots=140, dots_col='#ffcb2e', hud=H(c=('~4,000', 'FRANQUICIATARIOS'), co='NO QUISIERON ESPERAR'))),
("lanzaron sus propios paquetes", RM('cartel_promocion_local', 'Cartel o pizarrón de promoción local en la ventana de un restaurante (sin logo legible).', 'restaurant window promotion sign deal', text='POR SU CUENTA', icon='store', st='PAQUETES PROPIOS')),
("Y la respuesta de la empresa fue volver", lambda a, b: mascot_scene(a, b, 'EL MISMO TRUCO', 'OTRA VEZ', 'smug')),
("probar en 1.900 restaurantes", lambda a, b: ticket(a, b, [('SÁNDWICH DE POLLO', '1'), ('PAPAS CHICAS', '1')], '$3.50', 'PRECIO FIJO', 'PRUEBA', icons=['sandwich'], stamp='1,900')),
("En noviembre lanzó en todo el país", RM('combo_hamburguesa_bandeja', 'Combo de hamburguesa grande con papas y refresco en bandeja (genérico).', 'burger combo meal tray', ct=('$8', 'COMBO CUARTO DE LIBRA'), icon='burger', st='NOVIEMBRE')),
("y prometió nuevos paquetes", lambda a, b: deco(paper(a, b, 'PROMETIÓ', 'MÁS OFERTAS EN 2027', []), [('calendar', 600, 620, 240), ('coin', 1320, 620, 230)])),
("Fíjate en el círculo", lambda a, b: cycle(a, b, ['SUBIR PRECIOS', 'PERDER CLIENTES', 'BAJAR PRECIOS', 'RECUPERARLOS', 'VOLVER A SUBIR', 'PERDERLOS'], 'EL CÍRCULO', flash=True)),
("Cada vuelta un poco más", lambda a, b: deco(scene(a, b, 'street_plain', [WK(1000, 1800, s=1.25, t1=b - a)], hud=H(co='CADA VUELTA')), ['broken_heart'], [('MENOS CONFIANZA', 420, 300)])),
("Incluso su meta de crecimiento", lambda a, b: stage_cards(a, b, ('LA META', '50,000', 'RESTAURANTES · 2027', 'g'), ('EN 2026', '2028', 'LA RECORRIÓ', 'r'), 'SU META SE MOVIÓ', 'EN EL MUNDO', mascot=False)),
("Ojo, esto no es un derrumbe", lambda a, b: mascot_scene(a, b, 'NO ES UN DERRUMBE', 'OJO', 'neutral')),
("Ese mismo trimestre, McDonald's ganó", lambda a, b: deco(datacard(a, b, 'JUL–SEP 2026', '$2,500 M', 'DÓLARES DE GANANCIA', 'ESE MISMO TRIMESTRE', bigcol=VERDE), ['bag', 'coin'])),
("Pero en su propio país", RM('restaurante_comedor_vacio', 'Comedor de comida rápida casi vacío, pocas personas (EE. UU.).', 'empty fast food dining room', text='LA IMAGEN ES CLARA', icon='us_flag')),
("El ticket se hace más largo", lambda a, b: stage_cards(a, b, ('EL TICKET', '↑', 'MÁS LARGO', 'r'), ('LA FILA', '↓', 'MÁS CORTA', 'r'), 'EN SU PROPIO PAÍS', '', mascot=False)),
("es como una fiesta", lambda a, b: deco(scene(a, b, 'home', [EX(700, 'sly', s=1.35), G(1200, 'neutral', True, s=1.2), G(1420, 'angry', True, s=1.1)], [(bub(780, 330, '$$$', 54), .6)]), [], [('MENOS INVITADOS', 1500, 260)])),
("Desde afuera, la caja registradora", RM('caja_registradora_dinero', 'Caja registradora abierta con billetes, o cajero cobrando (sin caras).', 'cash register drawer money', text='SE VE LLENA', icon='register')),
("Por dentro, el salón se está vaciando", RM('sillas_vacias_restaurante', 'Restaurante vacío, sillas vacías, luz de tarde.', 'empty restaurant chairs', text='SE ESTÁ VACIANDO', icon='empty_chair')),
# ===================== LA COMPUTADORA 13:35–15:30 =====================
("Pero falta la parte más incómoda", lambda a, b: deco(title_card(a, b, 'LA PARTE MÁS INCÓMODA:\nLA COMPUTADORA', 'office', flash=True), [('chip', 230, 250, 190), ('robot', 1690, 840, 190)])),
("El 29 de septiembre, la agencia", lambda a, b: deco(paper(a, b, '29 DE SEPTIEMBRE · REUTERS', 'LA INVESTIGACIÓN', []), [('news', 600, 620, 260), ('magnifier', 1320, 620, 250)])),
("McDonald's usa una herramienta de inteligencia", RM('datos_pantalla_ia', 'Pantalla con datos, gráficas y código (abstracto, sin marcas), o servidores con luces.', 'artificial intelligence data screen abstract', text='INTELIGENCIA ARTIFICIAL', icon='chip', co='DESDE AL MENOS 2019')),
("que le recomienda a cada restaurante", lambda a, b: deco(scene(a, b, 'office', [G(1300, 'neutral', True, s=1.3)], [(bub(600, 330, '¿CUÁNTO COBRAR?', 46), .4)]), [('robot', 560, 620, 280)], [('LOCAL POR LOCAL', 1500, 260)])),
("Reuters encontró dos", lambda a, b: usmap(a, b, hi=[('California', '#7a1022')], pins=[('fresno', 'FRESNO, CALIFORNIA', '#ffcb2e')], hud=H(co='A UNOS 3 KM DE DISTANCIA'), cam_=(1.0, 1.4, (.5, .5), (.3, .5)))),
("En uno, el Big Mac costaba", lambda a, b: stage_cards(a, b, ('LOCAL 1', '$5.69', 'BIG MAC', 'g'), ('LOCAL 2', '$6.89', 'BIG MAC', 'r'), 'LA MISMA HAMBURGUESA', 'FRESNO · OPERADOS POR LA EMPRESA', mascot=False)),
("21% más", RM('hamburguesa_close_2', 'Hamburguesa clásica en close, fondo oscuro (genérica).', 'burger close up dark background', ct=('+21 %', 'LA MISMA HAMBURGUESA'), icon='burger')),
("Reuters aclaró que no pudo confirmar", lambda a, b: deco(paper(a, b, 'REUTERS ACLARÓ', 'NO PUDO CONFIRMARLO', []), ['magnifier', 'question'])),
("McDonald's insiste en que es solo", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'neutral', s=1.4)], [(bub(900, 320, 'ES SOLO UNA RECOMENDACIÓN', 38), .4)]), ['robot'])),
("Pero desde enero de 2026", lambda a, b: deco(paper(a, b, 'DESDE ENERO DE 2026, SUS REGLAS PIDEN', 'COLABORAR', []), [('chip', 560, 640, 220), ('people', 1360, 640, 230)], [('HERRAMIENTAS + ASESORES DE PRECIOS', 960, 880)])),
("Cinco dueños de restaurantes", lambda a, b: deco(scene(a, b, 'counter', [G(400, 'neutral', s=1.1), G(680, 'angry', s=1.1), G(960, 'neutral', s=1.15), G(1240, 'angry', True, s=1.1), G(1520, 'neutral', True, s=1.1)], hud=H(c=('5', 'DUEÑOS SE SINTIERON PRESIONADOS', .25, 430))), ['robot'])),
("La empresa calificó la investigación", lambda a, b: deco(scene(a, b, 'office', [EX(820, 'angry', s=1.4)], [(bub(900, 320, '¡ESPECULATIVA!', 50), .4)]), ['news'])),
("ya enfrenta una demanda colectiva", lambda a, b: deco(scene(a, b, 'court', [EX(430, 'neutral', s=1.3), G(1490, 'angry', True, s=1.2)], [(STAMP('DEMANDA COLECTIVA', 960, 560, 90), .3, 'stamp')]), [('gavel', 1650, 820, 200)])),
("Y hay un detalle", lambda a, b: usmap(a, b, hi=[('Connecticut', '#7a1022')], pins=[('connecticut', 'CONNECTICUT', '#ffcb2e')], hud=H(co='UN FRANQUICIATARIO CON DEMANDA'), cam_=(1.0, 1.4, (.5, .5), (.8, .35)))),
("que la herramienta le recomendó", lambda a, b: ticket(a, b, [('COMBO BIG MAC', '?'), ('RECOMENDADO POR', 'IA')], '~$18', 'TOTAL', 'RECOMENDACIÓN', stamp='SIN VERIFICAR', icons=['robot'])),
("Reuters no pudo verificarlo", lambda a, b: deco(paper(a, b, 'NO VERIFICADO', "McDONALD'S LO DISPUTA", []), ['magnifier', 'gavel'])),
("y no hay ninguna prueba", lambda a, b: closeup(a, b, 'counter', 'neutral', look=.4, hud=H(co='SIN RELACIÓN PROBADA'))),
("Pero piensa en lo que significa", lambda a, b: film(a, b, '70 AÑOS', 'SABÍAS LO QUE IBAS A PAGAR', 'PLAY', 'LA PROMESA')),
("Hoy, el precio de tu hamburguesa", lambda a, b: deco(scene(a, b, 'street', [C(960, 'neutral', s=1.3)], hud=H(co='DEPENDE DE DÓNDE LA PIDES')), [('pin', 380, 560, 180), ('pin', 1540, 560, 180)], [('$5.69', 380, 330), ('$6.89', 1540, 330)])),
("y de lo que una computadora", RM('esquina_noche_comida_rapida', 'Esquina de una ciudad de noche con un restaurante de comida rápida iluminado.', 'street corner night fast food restaurant lights', text='EN ESA ESQUINA', icon='chip')),
# ===================== MÉXICO 15:15–17:30 =====================
("eso es en Estados Unidos, y aquí", lambda a, b: deco(mexmap(a, b, pins=[('cdmx', '¿Y AQUÍ?', '#ffcb2e')], flash=True), ['mx_flag'])),
("En casi toda Latinoamérica", lambda a, b: worldmap(a, b, hi=[(c_, '#7a1022') for c_ in ('Mexico', 'Brazil', 'Argentina', 'Colombia', 'Chile', 'Peru', 'Venezuela', 'Ecuador', 'Uruguay', 'Costa Rica', 'Panama', 'Puerto Rico')], pins=[('brasil', 'ARCOS DORADOS', '#ffcb2e'), ('cdmx', 'MÉXICO', '#ff3448')], hud=H(co='EL FRANQUICIATARIO MÁS GRANDE DEL MUNDO'))),
("con más de 2.500", lambda a, b: deco(datacard(a, b, 'ARCOS DORADOS', '+2,500', 'RESTAURANTES EN 21 PAÍSES Y TERRITORIOS', 'FRANQUICIATARIO INDEPENDIENTE'), ['store', 'plane_world'])),
("Y a la empresa le va bien", lambda a, b: deco(datacard(a, b, 'JUL–SEP 2026 · ARCOS DORADOS', '+15.5 %', 'VENTAS COMPARABLES', 'TICKET MÁS ALTO Y MÁS VISITAS', bigcol=VERDE), ['chart_up'])),
("Pero México es otra historia", lambda a, b: deco(title_card(a, b, 'PERO MÉXICO ES\nOTRA HISTORIA', 'street', flash=True), [('mx_flag', 230, 250, 190)])),
("Aquí hay alrededor de 380", lambda a, b: mexmap(a, b, pins=[('cdmx', 'CDMX', '#ffcb2e'), ('nuevo_leon', 'MONTERREY', '#ff3448')], hud=H(c=('~380', "McDONALD'S EN MÉXICO")))),
("y la empresa usa inteligencia artificial y datos", RM('cdmx_avenida_aerea', 'Avenida de la Ciudad de México (Reforma o similar), toma aérea o timelapse.', 'Mexico City avenue aerial timelapse', P + ' · ' + PROP, text='DÓNDE ABRIR', icon='chip', co='DATOS DE CONSUMO')),
("las cosas se complicaron", lambda a, b: deco(datacard(a, b, '2º TRIMESTRE 2026', '−2.2 %', 'VENTAS COMPARABLES · DIVISIÓN CON MÉXICO', 'FUENTE: ARCOS DORADOS'), ['chart_down', 'mx_flag'])),
("Según su director general, el ingreso", RM('familia_mexicana_mercado', 'Familia mexicana haciendo compras en un mercado o súper, revisando precios.', 'familia mexicana mercado compras precios', P + ' · ' + PROP, text='BAJO PRESIÓN', icon='family', st='FAMILIAS MEXICANAS')),
("Y fíjate en lo que está haciendo aquí", lambda a, b: ticket(a, b, [('BIG MAC', '1'), ('PAPAS MEDIANAS', '1'), ('SOLO EN LA APP', '')], '$69 MXN', 'MAYO', 'PROMOCIÓN', icons=['phone'])),
("A finales de noviembre", RM('hamburguesa_queso_close', 'Hamburguesa con queso sencilla en close (genérica).', 'cheeseburger close up', ct=('$29', 'HAMBURGUESA CON QUESO · PESOS'), icon='burger', co='NOVIEMBRE')),
("Al mismo tiempo, lanzó paquetes", lambda a, b: deco(paper(a, b, 'PAQUETE DE COLECCIÓN', 'MENÚ NAVIDEÑO', []), [('burger', 420, 620, 200), ('fries', 780, 620, 200), ('soda', 1140, 620, 200), ('sock', 1500, 620, 220)], [('~$249 MXN', 960, 880)])),
("Y el menú de Checo", lambda a, b: deco(paper(a, b, 'PAQUETE DE COLECCIÓN', 'MENÚ CHECO PÉREZ', []), [('f1car', 960, 600, 360)], [('$449 MXN', 960, 880), ('AUTO DE F1 DE COLECCIÓN', 1480, 560)])),
("en México ya tienes dos", lambda a, b: stage_cards(a, b, ('EL BARATO', 'APP', 'Y PROMOCIONES', 'g'), ('EL CARO', 'MOSTRADOR', 'Y COLECCIÓN', 'r'), "DOS McDONALD'S", 'EN MÉXICO', mascot=False)),
("dos terceras partes", lambda a, b: donut(a, b, 67, big='2/3', label='DE SUS VENTAS EN LA REGIÓN SON DIGITALES', kicker='ARCOS DORADOS · ALREDEDOR DE', icons=['phone'])),
("Y hay un dato que lo hace", lambda a, b: mascot_scene(a, b, 'MÁS INCÓMODO', 'UN DATO', 'shock')),
("Según el índice Big Mac", lambda a, b: deco(paper(a, b, 'THE ECONOMIST · JULIO 2026', 'ÍNDICE BIG MAC', []), [('burger', 600, 620, 260), ('news', 1320, 620, 240)])),
("ya costaba, convertido a dólares", lambda a, b: deco(stage_cards(a, b, ('MÉXICO', '≈', 'BIG MAC EN DÓLARES', 'r'), ('EE. UU.', '≈', 'BIG MAC EN DÓLARES', 'g'), 'PRÁCTICAMENTE LO MISMO', 'JULIO 2026', mascot=False), [('mx_flag', 380, 900, 140), ('us_flag', 1540, 900, 140)])),
("que son una fracción", RM('trabajador_mexico_salario', 'Trabajador mexicano en su jornada (obra, mercado, transporte) o manos con pocos billetes en pesos.', 'trabajador mexicano salario; pesos mexicanos billetes mano', P + ' · ' + PROP, text='UNA FRACCIÓN', icon='bills', st='SUELDOS')),
("No estamos diciendo que aquí", lambda a, b: closeup(a, b, 'street_plain', 'focus', look=.3, hud=H(co='LA LECCIÓN'))),
("El karma no llega con una quiebra", lambda a, b: title_card(a, b, 'EL KARMA NO LLEGA\nCON UNA QUIEBRA', 'street_plain')),
("Llega el día en que la gente decide", RM('cliente_se_va_menu', 'Persona mirando un menú de comida rápida y dándose la vuelta para irse.', 'customer walks away from menu', PROP + ' · ' + P, text='YA NO VALE LO QUE CUESTA', icon='broken_heart')),
("Y esa decisión no la toman", lambda a, b: deco(scene(a, b, 'counter', [C(900, 'focus', s=1.4)], hud=H(lo=('FRENTE A LA CAJA', 'CUANDO VES EL TOTAL'))), ['register'], [('LA TOMAS TÚ', 1550, 260)])),
# ===================== CIERRE 17:30–18:42 =====================
("Entonces, a McDonald's", lambda a, b: mascot_scene(a, b, '¿SU KARMA?', 'ENTONCES...', 'smug')),
("Si hablamos de dinero", lambda a, b: deco(scene(a, b, 'office', [EX(900, 'smile', s=1.4)], hud=H(co='NO EXACTAMENTE')), ['bag', 'coin'], [('DINERO', 400, 300)])),
("sigue siendo una", RM('letrero_arcos_dorados', "Letrero alto de McDonald's junto a una carretera, cielo azul.", "McDonald's sign highway sky", P + ' · ' + PROP, text='DE LAS MÁS VALIOSAS', icon='crown')),
("Su modelo está diseñado", lambda a, b: (lambda sh: (sh.layers.append(mg.Route([(420, 620), (960, 420), (1500, 620)], t_in=.4, dur=.9)), sh)[1])(deco(scene(a, b, 'street_plain', [], hud=H(co='PASE LO QUE PASE')), [('store', 420, 640, 240), ('building', 1500, 600, 260)], [('COBRA PRIMERO', 960, 860)]))),
("Pero el karma no siempre llega", lambda a, b: deco(paper(a, b, 'NO SIEMPRE ES BANCARROTA', 'LENTO. SILENCIOSO.', []), ['clock'])),
("Llega cuando la marca que te alimentó", RM('nino_comiendo_papas', 'Niño comiendo papas fritas (sin marca visible), toma cálida.', 'kid eating french fries', text='PENSARLO DOS VECES', icon='fries')),
("Llega cuando quedas en último lugar", lambda a, b: deco(film(a, b, 'ÚLTIMO', 'EN SATISFACCIÓN', 'REC', '2025'), [('medal_last', 1650, 300, 180)])),
("Llega cuando tu propio director", lambda a, b: closeup(a, b, 'stage', 'neutral', shirt=EJEC, hud=H(co='NO ESPERA MÁS CLIENTES'))),
("Y tus acciones caen", lambda a, b: linechart(a, b, 'EL MISMO DÍA DE SU GRAN PLAN', [.72, .7, .74, .3], ['', '', '', '23 SEP'], '', col=CORAL, marks=((3, 'CAEN'),))),
("Y llega cuando 4.000", lambda a, b: usmap(a, b, dots=140, dots_col='#ffcb2e', hud=H(c=('4,000', 'FRANQUICIATARIOS BAJAN PRECIOS'), co='POR SU CUENTA'))),
("porque ya no pueden esperarte", RM('dueno_local_vacio', 'Dueño de un restaurante pequeño solo en su local vacío, pensativo (de espaldas o perfil).', 'restaurant owner alone empty restaurant', text='YA NO PUEDEN ESPERAR', icon='clock')),
("McDonald's nació con tres promesas", lambda a, b: deco(paper(a, b, 'NACIÓ CON', 'TRES PROMESAS', []), [('burger', 420, 600, 210), ('clock', 960, 600, 210), ('coin', 1500, 600, 210)], [('SABES QUÉ VAS A COMER', 420, 830), ('TE LO DAN RÁPIDO', 960, 830), ('LO PUEDES PAGAR', 1500, 830)])),
("Hoy sigue siendo rápido", lambda a, b: deco(paper(a, b, 'HOY', 'SIGUE SIENDO...', [(STAMP('✓', 560, 650, 150, '#27D36A'), .4, 'stamp'), (STAMP('✓', 1360, 650, 150, '#27D36A'), .9, 'stamp')]), [], [('RÁPIDO', 560, 860, '#27D36A'), ('IGUAL EN TODOS LADOS', 1360, 860, '#27D36A')])),
("Lo que cambió fue la última", lambda a, b: deco(title_card(a, b, 'LO QUE CAMBIÓ\nFUE LA ÚLTIMA', 'street_plain', flash=True), [('coin', 230, 250, 190), ('broken_heart', 1690, 840, 190)])),
("en el próximo vídeo", RM('pizza_familia_mesa', 'Familia compartiendo una pizza en la mesa (sin marca), ambiente cálido.', 'family sharing pizza dinner table', text='PRÓXIMO VIDEO', st='LA PIZZERÍA')),
("La del techo rojo", lambda a, b: deco(paper(a, b, 'LA DEL TECHO ROJO', 'SU DUEÑO LA ACABA DE VENDER', []), [('house', 960, 600, 300)])),
("Suscríbete para no perdértelo", RM('pizza_close_queso', 'Rebanada de pizza con queso estirándose, cámara lenta (genérica).', 'pizza cheese pull slow motion', text='NO TE LO PIERDAS', sub=.4)),
("Los hermanos McDonald's vendían", lambda a, b: deco(film(a, b, '15¢', 'PARA QUE NADIE LO PENSARA DOS VECES', 'PLAY', '1948'), [('burger', 1650, 300, 180)])),
("70 años después", lambda a, b: title_card(a, b, '70 AÑOS DESPUÉS,\nTODOS LO ESTÁN PENSANDO', 'street')),
("Porque ninguna marca es demasiado", lambda a, b: title_card(a, b, 'NINGUNA MARCA ES\nDEMASIADO GRANDE…', 'street_plain')),
("para que algún día le toque", lambda a, b: title_card(a, b, 'YA LES TOCÓ.', 'street_rent', flash=True)),
]

# ---- material real extra (meta: ~40 % del video). Se ancla a mitad de frase para partir planos animados largos ----


# ---- material real extra (meta del usuario: 40 % real). Ancla a mitad de frase + tiempo aproximado (orig) para buscar ----
REAL_EXTRA = [
("el precio promedio de todo su menú", 80, RM('menu_precios_paneo', 'Menú de comida rápida con precios, paneo lento de izquierda a derecha (sin logo legible).', 'fast food menu prices pan', ct=('+40 %', 'MENÚ EN EE. UU. · 2019 → 2024'), icon='ticket')),
("la inflación general fue de alrededor", 105, RM('supermercado_precios', 'Etiquetas de precios en un supermercado de EE. UU., mano tomando un producto.', 'supermarket price tags USA', text='INFLACIÓN', ct=('~21 %', 'INFLACIÓN GENERAL'))),
("les compra el negocio completo", 230, RM('documentos_firma_vintage', 'Firma de documentos con pluma antigua o papeles de contrato (estilo antiguo, sin logos).', 'vintage contract signing pen', text='$2.7 MILLONES', icon='key')),
("Te lo dan en minutos", 245, RM('bandeja_servida_rapido', 'Empleado entregando una bandeja de comida rápida en el mostrador (manos).', 'fast food tray served counter', text='EN MINUTOS', icon='clock')),
("lo resumió en una idea", 295, RM('terrenos_aereo_ciudad', 'Toma aérea de terrenos o locales comerciales en una ciudad de EE. UU.', 'aerial commercial real estate lots', text='BIENES RAÍCES', icon='house')),
("la renta y las regalías", 310, RM('contrato_firma_moderna', 'Persona firmando un contrato sobre un escritorio (manos).', 'signing contract desk hands', text='RENTA + REGALÍAS', icon='house')),
("casi la mitad fue ganancia", 345, RM('dinero_billetes_contando', 'Máquina contadora de billetes o fajos de dólares (sin caras).', 'money counter machine dollars', text='CASI LA MITAD', icon='bag')),
("los clientes de bajos ingresos venían cada", 435, RM('monedas_mano_contando', 'Mano contando monedas o pocos billetes sobre una mesa.', 'counting coins hand table', text='CADA VEZ MENOS', icon='coin')),
("cebolla en rodajas de un proveedor", 480, RM('cebolla_rodajas_close', 'Cebolla cortándose en rodajas, close en cámara lenta.', 'slicing onion close up slow motion', text='CEBOLLA EN RODAJAS', icon='onion')),
("Cambió de proveedor", 485, RM('camion_reparto_verduras', 'Camión de reparto o cajas de verduras en un almacén.', 'produce delivery truck warehouse', text='NUEVO PROVEEDOR', icon='factory')),
("su peor caída desde la pandemia", 515, RM('autoservicio_vacio', 'Carril de autoservicio (drive-thru) vacío, sin autos.', 'empty drive thru lane', text='SU PEOR CAÍDA', icon='chart_down')),
("último lugar entre las grandes cadenas", 548, RM('cliente_molesto_comida', 'Cliente molesto con su comida en un restaurante (gesto, sin marcas).', 'unhappy customer restaurant food', ct=('70 / 100', 'ÚLTIMO LUGAR · 2025'), icon='star_empty')),
("su mejor trimestre en 2 años", 590, RM('autoservicio_lleno_autos', 'Fila de autos en un autoservicio de comida rápida (EE. UU.).', 'drive thru line cars busy', text='SU MEJOR TRIMESTRE', icon='chart_up')),
("Vino de que cada persona que todavía", 615, RM('total_ticket_pantalla', 'Pantalla de cobro con el total, o ticket con total alto (close).', 'checkout screen total price close', text='UN TICKET MÁS ALTO', icon='ticket')),
("el tráfico en los McDonald's de Estados Unidos estuvo", 630, RM('estacionamiento_vacio', 'Estacionamiento de restaurante de comida rápida con pocos autos.', 'empty parking lot fast food', text='MENOS TRÁFICO', icon='down_arrow')),
("en parte porque cerca de un tercio", 645, RM('dueno_brazos_cruzados', 'Dueño de restaurante con los brazos cruzados (de cuello para abajo o de espaldas).', 'restaurant owner arms crossed', text='NO SE SUMARON', icon='store')),
("con descuentos en rentas", 668, RM('remodelacion_restaurante', 'Remodelación de un local comercial: obreros, andamios (sin logos).', 'restaurant renovation construction', text='MODERNIZAR RESTAURANTES', icon='gear')),
("espera que las visitas en la industria", 675, RM('mostrador_pocos_clientes', 'Mostrador de comida rápida con muy pocos clientes.', 'fast food counter few customers', text='VISITAS ESTANCADAS', icon='line_queue')),
("Fue su primera caída desde principios", 710, RM('pantalla_bolsa_rojo', 'Pantalla de bolsa de valores con números en rojo (genérica, sin logos).', 'stock market screen red numbers', text='PRIMERA CAÍDA', icon='chart_down')),
("ya no quisieron esperar a la empresa", 728, RM('cartel_oferta_hecho_mano', 'Cartel de oferta hecho a mano en la ventana de un restaurante.', 'handwritten deal sign window restaurant', text='~4,000 DUEÑOS', icon='store')),
("Por ejemplo, un sandwich de pollo", 745, RM('sandwich_pollo_papas', 'Sándwich de pollo con papas chicas (genérico), close.', 'chicken sandwich fries close', ct=('$3.50', 'SÁNDWICH + PAPAS CHICAS'), icon='sandwich')),
("McDonald's prometió llegar a 50.000", 778, RM('ciudades_mundo_timelapse', 'Timelapse de una gran ciudad (cualquier país) con mucho movimiento.', 'big city timelapse night', ct=('50,000', 'RESTAURANTES · META'), icon='plane_world')),
("sobre algo que casi nadie conocía", 818, RM('periodista_escribiendo', 'Persona escribiendo en laptop en una redacción (manos), o rotativa de periódico.', 'journalist typing laptop newsroom', text='CASI NADIE LO SABÍA', icon='news')),
("a unos tres kilómetros", 835, RM('fresno_calle', 'Calle de Fresno, California, o avenida suburbana de California con comercios.', 'Fresno California street', text='A UNOS 3 KM', icon='pin')),
("sus ventas comparables crecieron 15.5", 930, RM('ciudad_latam_calle', 'Calle comercial de una ciudad de Latinoamérica (São Paulo, Buenos Aires, Bogotá) con gente.', 'Sao Paulo street people; Buenos Aires street', ct=('+15.5 %', 'ARCOS DORADOS · VENTAS'), icon='chart_up')),
("y la propia Arcos Dorados lo atribuyó", 960, RM('mexico_calle_comercio', 'Calle comercial en México con gente caminando, puestos y tiendas.', 'calle comercial México gente', P + ' · ' + PROP, text='CONSUMO MÁS DÉBIL', icon='down_arrow')),
("pero solo en su aplicación", 975, RM('app_comida_celular', 'Celular con una app genérica de pedidos de comida (sin marcas legibles).', 'food ordering app phone', text='SOLO EN LA APP', icon='phone')),
("unos calcetines", 985, RM('calcetines_navidenos', 'Calcetines navideños sobre una mesa o colgando (genéricos, sin personajes).', 'christmas socks', text='CALCETINES', icon='sock')),
("con un auto de fórmula 1", 995, RM('auto_carreras_juguete', 'Auto de carreras de juguete (genérico, sin marcas) girando o en close.', 'toy race car close up', text='AUTO DE COLECCIÓN', icon='f1car')),
("El barato, que vive en la aplicación", 1002, RM('pedido_app_mano', 'Mano pidiendo comida desde el celular (pantalla genérica).', 'ordering food phone hand', text='EL BARATO', icon='phone')),
("Y el caro, que vive en el mostrador", 1006, RM('mostrador_menu_colgante', 'Mostrador de comida rápida con menús arriba, cliente pidiendo.', 'fast food counter ordering menu board', text='EL CARO', icon='register')),
("prácticamente lo mismo que en Estados Unidos", 1025, RM('casa_cambio_pesos_dolares', 'Pizarra de casa de cambio pesos/dólares o billetes de pesos y dólares juntos.', 'casa de cambio pesos dolares', text='PRÁCTICAMENTE LO MISMO', icon='bills')),
("La tomas tú, frente a la caja", 1045, RM('cliente_pagando_caja', 'Cliente pagando en la caja con tarjeta o efectivo (manos).', 'customer paying cashier hands', text='CUANDO VES EL TOTAL', icon='register')),
("apenas habían crecido", 615, RM('cajero_cobrando', 'Cajero cobrando en un restaurante de comida rápida (manos, pantalla de cobro).', 'cashier fast food checkout', ct=('+0.8 %', 'VENTAS · MEDIADOS DE 2026'), icon='chart_up')),
("En el segundo trimestre de 2026", 955, RM('familia_mexico_comida_rapida', 'Familia mexicana en un restaurante de comida rápida en México.', 'familia mexicana comida rápida restaurante', P + ' · ' + PROP, ct=('−2.2 %', 'DIVISIÓN QUE INCLUYE A MÉXICO'), icon='mx_flag')),
("ofreció un Big", 970, RM('combo_hamburguesa_papas_mx', 'Hamburguesa con papas medianas en charola (genérico), close.', 'burger and fries tray close', ct=('$69', 'BIG MAC + PAPAS · PESOS'), icon='phone')),
("Una persona murió", 485, RM('pasillo_hospital', 'Pasillo de hospital, luz fría, sin personas reconocibles.', 'hospital corridor empty', text='UNA PERSONA MURIÓ', icon='hospital')),
("y mucho más peligroso", 430, RM('persona_pasa_de_largo', 'Persona caminando frente a un restaurante de comida rápida sin entrar.', 'person walks past fast food restaurant', text='MÁS PELIGROSO', icon='warning')),
("Salió Joe Erlinger", 650, RM('edificio_corporativo', 'Edificio corporativo de oficinas (Chicago o genérico), toma desde abajo.', 'corporate office building Chicago', text='CAMBIO DE PRESIDENTE', icon='building')),
("la promesa fue que sabías exactamente", 900, RM('menu_vintage_archivo', 'Menú antiguo de hamburguesas de los años 50 (foto de archivo de dominio público).', 'vintage 1950s hamburger menu public domain', ARCH, ext='jpg', text='SABÍAS LO QUE IBAS A PAGAR', icon='lock_price')),
("A veces llega lento", 1062, RM('calle_atardecer_lento', 'Calle tranquila al atardecer en cámara lenta (genérica).', 'quiet street sunset slow motion', text='LENTO. SILENCIOSO.', icon='clock')),
("llamado Ray Kroc", 222, RM('maquina_malteadas_vintage', 'Máquina antigua para malteadas o malteada en vaso de metal (estilo años 50).', 'vintage milkshake mixer machine', text='MÁQUINAS PARA MALTEADAS', icon='soda')),
("se sintieron presionados", 865, RM('dueno_estresado_papeles', 'Dueño de negocio estresado revisando papeles (manos en la cabeza, sin cara clara).', 'stressed business owner paperwork', text='PRESIONADOS', icon='robot')),
("el franquiciatario independiente más grande", 920, RM('ciudad_latam_aerea', 'Toma aérea de una gran ciudad de Latinoamérica (Bogotá, Buenos Aires, São Paulo).', 'Latin America city aerial', text='ARCOS DORADOS', icon='plane_world')),
("lanzó en Estados Unidos un combo de 5", 450, RM('combo_cinco_dolares', 'Combo económico (hamburguesa, papas chicas, nuggets, bebida) en bandeja (genérico).', 'value combo meal tray', ct=('$5', 'COMBO · JUNIO 2024'), icon='coin')),
("podía subir precios así sin miedo", 160, RM('etiqueta_precio_sube', 'Etiqueta o letrero de precio cambiándose por uno más alto (close).', 'price sign change higher close up', text='SIN MIEDO', icon='up_arrow')),
("Era la identidad entera", 212, RM('puesto_hamburguesas_vintage', 'Puesto de hamburguesas antiguo con precios de centavos (archivo de dominio público).', 'vintage hamburger stand cents prices public domain', ARCH, ext='jpg', text='SU IDENTIDAD', icon='coin')),
("Más margen para la corporación", 693, RM('bolsa_valores_edificio', 'Fachada de la bolsa de valores de Nueva York o pantalla de cotizaciones (genérica).', 'stock exchange building New York', text='MÁS MARGEN', icon='bag')),
("pero el anfitrión le cobra", 805, RM('fiesta_vacia_globos', 'Salón de fiesta casi vacío con globos y mesas sin gente.', 'empty party room balloons', text='MENOS INVITADOS', icon='people')),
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
KW = [('hamburguesa', 'burger'), ('big', 'burger'), ('mac', 'burger'), ('papas', 'fries'), ('refresco', 'soda'), ('malteada', 'soda'),
      ('ticket', 'ticket'), ('dolares', 'bills'), ('pesos', 'bills'), ('precio', 'coin'), ('precios', 'coin'), ('barato', 'coin'), ('caro', 'bag'),
      ('clientes', 'people'), ('gente', 'people'), ('familia', 'family'), ('ventas', 'chart_up'), ('cayeron', 'chart_down'), ('acciones', 'chart_down'),
      ('renta', 'house'), ('terreno', 'house'), ('franquiciatarios', 'store'), ('restaurante', 'store'), ('restaurantes', 'store'),
      ('computadora', 'chip'), ('inteligencia', 'robot'), ('herramienta', 'robot'), ('bacteria', 'germ'), ('cebolla', 'onion'),
      ('hospital', 'hospital'), ('satisfaccion', 'star_empty'), ('mexico', 'mx_flag'), ('unidos', 'us_flag'), ('caja', 'register'),
      ('fila', 'line_queue'), ('demanda', 'gavel'), ('reuters', 'news'), ('fabrica', 'factory'), ('sistema', 'gear'), ('mundo', 'plane_world'),
      ('aplicacion', 'phone'), ('foto', 'phone'), ('redes', 'phone'), ('confianza', 'broken_heart'), ('meta', 'calendar'), ('pandemia', 'warning'),
      ('rapido', 'clock'), ('minutos', 'clock'), ('pollo', 'nuggets'), ('sandwich', 'sandwich'), ('gasolina', 'down_arrow'), ('inflacion', 'up_arrow')]
ALIAS = {'stage_cards': 'cards', 'usmap': 'map', 'mexmap': 'map', 'worldmap': 'map', 'title_card': 'title', 'bars': 'chart', 'linechart': 'chart',
         'neon': 'chart', 'mascot_scene': 'mascot', 'ticket': 'board', 'cycle': None, 'donut': 'datacard'}
def _words(a, b):
    from anchors import W as AW
    return [t for (x, y, t) in AW if a <= x < b]

def build():
    entries = plan(); shots = []; n = 0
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
                ov = dict(sp['ov'])
                if k:  # el segundo clip: solo una etiqueta corta, sin repetir el texto grande
                    ov = {kk: vv for kk, vv in ov.items() if kk in ('icon', 'co', 'sub', 'com')}
                    if 'icon' in ov: ov['icon'] = ov['icon']
                if 'icon' not in ov:
                    ws = _words(a_, b_)
                    for kw, ic in KW:
                        if kw in ws: ov['icon'] = ic; break
                sh = real_rich(a_, b_, num, f'{num}_{key}.{sp["ext"]}', sp['desc'] + (' (SEGUNDA TOMA: otro ángulo o detalle del mismo tema)' if k else ''), **ov)
                MATERIAL.append(dict(num=num, fname=f'{num}_{key}.{sp["ext"]}', t0=a_, dur=b_ - a_, phrase=ph, **{kk: vv for kk, vv in sp.items() if kk != 'ov'}, ov=ov))
                sh.name = str(ph); sh.anchor = ph; shots.append(sh)
            continue
        sh = fn(t0, t1)
        sh.name = sh.name or str(ph); sh.anchor = ph
        # íconos automáticos por palabra clave (si el plano no tiene ya íconos)
        kind = getattr(sh, 'kind', 'scene'); k2 = ALIAS.get(kind, kind)
        have = sum(1 for L in sh.layers if type(L).__name__ == 'Layer' and getattr(L, 'anim', '') == 'popbob')
        if k2 and have == 0 and kind not in ('bars', 'linechart', 'title_card', 'cycle', 'closeup'):
            ws = _words(t0, t1); got = []
            for kw, ic in KW:
                if kw in ws and ic not in got: got.append(ic)
            if got: deco(sh, got[:2], kind=k2)
        shots.append(sh)
    apply_mg(shots)
    return shots

def apply_mg(shots):
    """Motion graphics: transiciones animadas en casi todos los cortes, números que cuentan, pulsos, palabras que vuelan."""
    k = 0
    TR = [mg.tr_zoom, mg.tr_glitch, mg.tr_whip, mg.tr_fog, mg.tr_zoom, mg.tr_whip, mg.tr_glitch, mg.tr_fog]   # orden distinto a KFC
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

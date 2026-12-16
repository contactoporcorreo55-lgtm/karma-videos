# Guion de planos — Ya Les Tocó · KFC (16-dic-2026). ~35 % material real del editor / ~65 % Claude (2D, gráficas, fondos, mapas).
# Primeros 8 minutos con la mayor densidad visual (cambio cada 2–3 s).
from scenes import *
from anchors import find

P = "Pexels/Pixabay (licencia libre)"; PROP = "Grabación propia del editor"; WM = "Wikimedia Commons (revisar licencia CC)"
KIT = "Sala de prensa de KFC / Yum! Brands (fotos para prensa, con crédito)"; KITC = "Sala de prensa de la marca (fotos para prensa, con crédito)"
IMP, DES, OPC = 'IMPRESCINDIBLE', 'DESEABLE', 'OPCIONAL'

def RM(key, ext, desc, search, src, prio, *ov):
    def f(a, b, num):
        return real_slot(a, b, num, f'{num}_{key}.{ext}', desc, list(ov))
    f.spec = dict(key=key, ext=ext, desc=desc, search=search, src=src, prio=prio)
    return f
CUTS = {}
def CUT(key, desc, search, src):
    CUTS.setdefault(key, dict(desc=desc, search=search, src=src)); return f'RECORTE_{key}.png'

COL = '<path d="M-20,-236 a25,25 0 0 1 44,-6" stroke="#ffffff" stroke-width="6" fill="none"/><path d="M14,-206 q7,16 14,0z" fill="#ffffff"/><path d="M10,-228 h9 M21,-228 h8" stroke="#ffffff" stroke-width="2.5"/><path d="M2,-188 l6,0 l-1,22 l-4,0z" fill="#141414"/>'
def C(x=900, face='smile', arm='down', extra='', s=1.5, shirt=GREEN, flip=False, y=900, **k):
    return Stander(x, y, s, shirt, face=face, arm=arm, extra=extra, flip=flip, **k)
def COLONEL(x=900, face='smile', s=1.5, flip=False, y=900, arm='down', **k):
    return Stander(x, y, s, '#f4f0e8', face=face, arm=arm, extra=COL, flip=flip, **k)
def EX(x, face='sly', flip=False, s=1.3, y=900, **k):
    return Stander(x, y, s, EJEC, face=face, arm='down', extra=tie('#ff3448'), flip=flip, **k)
def G(x, face='neutral', flip=False, s=1.2, y=900, col=None, **k):
    return Stander(x, y, s, col or R.choice(GREYS + ['#5a3a40', '#6a4048']), face=face, flip=flip, **k)
def WK(x0, x1, s=1.3, shirt=GREEN, y=900, **k): return Walker(x0, x1, y, s, shirt, **k)
def H(**k):
    d = {}
    if 'c' in k: d['counter'] = k['c'] + (0.25,) if len(k['c']) == 2 else k['c']
    if 'lo' in k: d['lower'] = k['lo'] + (0.3,)
    if 'co' in k: d['corner'] = (k['co'], 0.2)
    if 'ti' in k: d['title'] = (k['ti'], 0.05)
    return d
def withscreen(fn, *ls):
    if hasattr(fn, 'spec'):
        def g(a, b, num):
            sh = fn(a, b, num); sh.screen += list(ls); return sh
        g.spec = fn.spec; return g
    def g(a, b):
        sh = fn(a, b); sh.screen += list(ls); return sh
    return g
SUB = lambda t: btn_layer('sub', t); COM = lambda t: btn_layer('com', t)
T = ov_text; ST = ov_sticker; IC = ov_icon; LO = ov_lower
def CT(big, cap, t=.2, cy=None): return ov_hud(counter=(big, cap, t, cy))
def CO(txt, t=.2): return ov_hud(corner=(txt, t))
def BT(x, y, txt, size=200, col='#141414'): return bigtxt(x, y, txt, size, col, 'YLT Display')
def HAND(x, y, txt, size=60, col='#C4142A', rot=-4): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Caveat Brush" font-size="{size}" fill="{col}" transform="rotate({rot} {x} {y})">{txt}</text>'
ARROW_R = '<path d="M820,560 Q960,480 1100,560" stroke="#C4142A" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M1068,530 l36,32 l-46,12" stroke="#C4142A" stroke-width="12" fill="none" stroke-linecap="round"/>'

ICONS.update({
    'bucket': '<path d="M60 70 H220 L200 250 H80 Z"/><path d="M60 70 Q140 40 220 70"/><path d="M100 70 L110 250 M140 70 V250 M180 70 L170 250"/>',
    'phone': '<rect x="90" y="30" width="110" height="220" rx="18"/><path d="M125 220 h40"/>',
    'clock': '<circle cx="140" cy="140" r="110"/><path d="M140 70 V140 L190 170"/>',
    'car': '<path d="M30 190 L50 120 Q60 100 90 100 H190 Q220 100 235 125 L255 190 Z"/><circle cx="85" cy="200" r="26"/><circle cx="205" cy="200" r="26"/>',
    'store': '<path d="M40 110 L60 50 H220 L240 110 Z"/><path d="M55 110 V250 H225 V110 M110 250 V170 H170 V250"/>',
    'soda': '<path d="M90 60 H190 L175 250 H105 Z"/><path d="M80 60 H200 M150 60 L175 15"/>',
    'chick': '<path d="M70 200 Q60 120 120 100 Q130 50 180 60 Q215 70 210 110 L240 120 L210 135 Q215 200 150 215 Q100 222 70 200Z"/><circle cx="185" cy="92" r="6"/>',
})

# recortes reutilizables (PNG sin fondo)
LOGO_KFC = CUT('logo_kfc', 'Logo actual de KFC, PNG sin fondo.', 'KFC logo png', WM + ' · ' + KIT)
CUBETA = CUT('cubeta_kfc', 'Cubeta roja y blanca de KFC (foto de producto), sin fondo.', 'KFC bucket png; cubeta KFC', KIT + ' · ' + PROP + ' (foto en casa, recortar fondo)')
SANDERS = CUT('coronel_sanders_foto', 'Foto antigua del Coronel Sanders (traje blanco), sin fondo. Solo fotos con licencia libre.', 'Colonel Sanders photo; Harland Sanders 1970s', WM + ' (hay fotos de dominio público y CC)')
SANDERS_CAFE = CUT('sanders_cafe_corbin', 'Foto del Sanders Café en Corbin, Kentucky (el restaurante original), sin fondo o recortada.', 'Harland Sanders Cafe Corbin Kentucky', WM)
LOGO_CFA = CUT('logo_chickfila', 'Logo de Chick-fil-A, PNG sin fondo.', 'Chick-fil-A logo png', WM)
LOGO_POP = CUT('logo_popeyes', 'Logo de Popeyes, PNG sin fondo.', 'Popeyes logo png', WM)
LOGO_RC = CUT('logo_raising_canes', "Logo de Raising Cane's, PNG sin fondo.", "Raising Cane's logo png", WM)
LOGO_WS = CUT('logo_wingstop', 'Logo de Wingstop, PNG sin fondo.', 'Wingstop logo png', WM)
SANDWICH = CUT('sandwich_pollo', 'Sándwich de pollo frito con pepinillos (genérico, sin marca), sin fondo.', 'fried chicken sandwich png', P)
TIRAS = CUT('tiras_pollo', 'Tiras de pollo empanizadas con salsa, sin fondo.', 'chicken tenders png', P)
ALITAS = CUT('alitas', 'Alitas de pollo con salsa, sin fondo.', 'chicken wings png', P)
PEPSI = CUT('vaso_pepsi', 'Vaso o lata de Pepsi, sin fondo.', 'Pepsi cup png', WM + ' · ' + PROP)
COCA = CUT('vaso_coca', 'Vaso o lata de Coca-Cola, sin fondo.', 'Coca-Cola cup png', WM + ' · ' + PROP)
LOGO_ALSEA = CUT('logo_alsea', 'Logo de Alsea, PNG sin fondo.', 'Alsea logo png', WM + ' · sala de prensa de Alsea')
LOGO_YUM = CUT('logo_yum', 'Logo de Yum! Brands, PNG sin fondo.', 'Yum Brands logo png', WM)
KCOFFEE = CUT('k_coffee', 'Vaso de K Coffee de KFC China (foto de producto), sin fondo.', 'KFC K Coffee China', KITC + ' · ' + WM)
SAUCE = CUT('salsa_canes', "Vasito de salsa tipo Cane's (genérico), sin fondo.", 'dipping sauce cup png', P)

S = [
# ======================= GANCHO 0:00–0:55 (máxima densidad) =======================
(0.0, lambda a, b: usmap(a, b, hi=[('Texas', '#7a1022')], pins=[('texas', 'TEXAS', '#ffcb2e')], hud=H(lo=('TEXAS, EE. UU.', '16 DE NOVIEMBRE DE 2026'), co='LA BANCARROTA'), cam_=(1.0, 1.35, (.5, .5), (.45, .62)), flash=True)),
("Una empresa que opera", RM('kfc_exterior_eeuu_noche', 'mp4', 'Fachada de un KFC en Estados Unidos de noche, letrero encendido. Toma estable o acercándose, 5 s.', 'KFC restaurant exterior night USA', P + ' · ' + PROP, IMP, T('84', 520, 300), T('RESTAURANTES KFC', 700, 90))),
("se declara en bancarrota", lambda a, b: scene(a, b, 'court', [EX(430, 'angry', s=1.35), G(1490, 'neutral', True, s=1.2)], [(BT(960, 600, 'BANCARROTA', 150, '#ff3448'), .25, 'stamp')], hud=H(co='NOVIEMBRE 2026'))),
("Debe casi", lambda a, b: datacard(a, b, 'LA DEUDA', '$73 MDD', 'DÓLARES · CASI', 'FUENTE: DOCUMENTOS DEL TRIBUNAL, 2026', flash=False)),
("Dejó de pagarle", RM('kfc_cerrado_letrero', 'mp4', 'Un KFC cerrado: cortina abajo, letrero apagado o aviso de cierre en la puerta. Sin nombre de franquicia legible.', 'closed KFC restaurant; closed fast food restaurant sign', P + ' · ' + PROP, IMP, ST('CERRANDO', 1450, 250, t_in=.4), IC('x', 420, 300, t_in=.8))),
("Esa misma semana", lambda a, b: chinamap(a, b, dots=60, hud=H(c=('+5', 'KFC NUEVOS POR DÍA'), co='ESA MISMA SEMANA'))),
("Es la marca de pollo", RM('pollo_frito_cubeta_close', 'mp4', 'Close de pollo frito saliendo de la cubeta roja y blanca (cámara lenta, vapor).', 'fried chicken bucket close up slow motion', P + ' · ' + PROP, IMP, T('LA MÁS FAMOSA', 860, 120), CO('DEL PLANETA'))),
("La cubeta roja", lambda a, b: board(a, b, 'papel', 'LA CUBETA', 'ROJA Y BLANCA', [(660, 320, 600, 520, CUBETA, .3)], [(HAND(1480, 520, '¡la reconoces!', 70), .9, 'pop')])),
(26.3, lambda a, b: scene(a, b, 'street', [WK(300, 820, s=1.25, t1=b - a)], hud=H(lo=('ESTADOS UNIDOS', 'DONDE NACIÓ'), co='YA NO LO QUIEREN'))),
("conquistó el mundo entero", lambda a, b: worldmap(a, b, hi=[('China', '#7a1022'), ('United Kingdom', '#7a1022'), ('Mexico', '#7a1022'), ('Japan', '#7a1022'), ('Australia', '#7a1022'), ('South Africa', '#7a1022'), ('Brazil', '#7a1022'), ('India', '#7a1022'), ('Indonesia', '#7a1022'), ('Malaysia', '#7a1022'), ('Thailand', '#7a1022'), ('France', '#7a1022'), ('Germany', '#7a1022'), ('Spain', '#7a1022'), ('Canada', '#7a1022'), ('Russia', '#7a1022'), ('Philippines', '#7a1022'), ('Saudi Arabia', '#7a1022')], pins=[('usa', 'SU CASA', '#ff3448')])),
("perdió el lugar más importante", lambda a, b: closeup(a, b, 'street_plain', 'focus', neural=True, hud=H(co='PERDIÓ SU CASA'))),
("Te voy a mostrar", lambda a, b: board(a, b, 'mapa', '4 RIVALES', 'PIEZA POR PIEZA', [(170, 360, 340, 300, LOGO_CFA, .2), (590, 360, 340, 300, LOGO_POP, .45), (1010, 360, 340, 300, LOGO_RC, .7), (1430, 360, 340, 300, LOGO_WS, .95)])),
("Y por qué el primero en advertir", lambda a, b: scene(a, b, 'highway', [COLONEL(900, 'angry', s=1.6, arm='ear')], [(bubble(1000, 360, '¡CUIDADO!', size=50), .5)], hud=H(lo=('EL CORONEL', 'EL PRIMERO EN ADVERTIR')))),
("Y quédate hasta el final", lambda a, b: mexmap(a, b, pins=[('cdmx', '¿QUÉ VIENE?', '#ffcb2e')], hud=H(co='QUÉDATE HASTA EL FINAL'))),
("Algo que, según la prensa", RM('kfc_mexico_sucursal', 'mp4', 'Un KFC en México (fachada o mostrador), de día, con gente. Grabación propia ideal.', 'KFC México sucursal; KFC CDMX', PROP + ' · ' + P, IMP, LO('MÉXICO', 'KFC Y POPEYES'), ST('¿PREOCUPADOS?', 1450, 260, t_in=.8))),
("Pero primero, una pregunta", lambda a, b: mascot_scene(a, b, '¿CÓMO?', 'UNA PREGUNTA', 'shock')),
("¿Cómo una cadena con más de", lambda a, b: stage_cards(a, b, ('KFC', '+3,500', 'RESTAURANTES EN EE. UU.', 'r'), ('LA OTRA', '&lt;1,000', 'RESTAURANTES', 'g'), 'VENDE MENOS', 'QUE UNA CON MENOS DE MIL', mascot='angry')),
("Porque eso fue exactamente", RM('fila_restaurante_pollo', 'mp4', 'Fila larga de autos o de gente en un restaurante de pollo (sin marca dominante), toma amplia.', 'drive thru line cars; long line fast food restaurant', P, IMP, T('ASÍ PASÓ', 540, 220))),
# ======================= EL RANKING 1:07–1:55 =======================
("En 2025, cuatro cadenas", lambda a, b: bars(a, b, 'VENTAS EN EE. UU. · 2025', [('CHICK-FIL-A', 23.9, TURQ, '$23.9 MMD'), ('POPEYES', 5.9, TURQ, '2°'), ("RAISING CANE'S", 5.4, TURQ, '$5.4 MMD'), ('WINGSTOP', 5.3, TURQ, '$5.3 MMD'), ('KFC', 4.6, CORAL, '5° LUGAR')], 'FUENTE: QSR MAGAZINE, RANKING QSR 50 · 2026', flash=True)),
("La marca que convirtió", lambda a, b: film(a, b, '5°', 'LUGAR EN SU PROPIO PAÍS', 'REC', 'KFC · EE. UU.')),
("Y lo más extraño", lambda a, b: closeup(a, b, 'counter', 'neutral', look=.6, hud=H(co='LO MÁS EXTRAÑO'))),
("Según la firma de investigación", lambda a, b: datacard(a, b, 'TECHNOMIC · 2025', '+5.3 %', 'VENTAS DE LAS CADENAS DE POLLO EN EE. UU.', 'FUENTE: TECHNOMIC', bigcol=VERDE)),
("El pollo estaba más de moda", RM('freidora_pollo', 'mp4', 'Pollo friéndose en freidora industrial, burbujas, cámara lenta.', 'fried chicken frying slow motion', P, IMP, T('DE MODA', 540, 260))),
("Pero las ventas de KFC", lambda a, b: stage_cards(a, b, ('CADENAS DE POLLO', '+5.3 %', 'EE. UU. · 2025', 'g'), ('KFC', '−4.6 %', 'EE. UU. · 2025', 'r'), 'EL POLLO CRECE', 'KFC CAE · FUENTE: TECHNOMIC', mascot=False)),
("y no era la primera vez", lambda a, b: datacard(a, b, 'KFC EN EE. UU.', '−4.6 %', 'VENTAS 2025 · UN AÑO ANTES: −5 %', 'FUENTE: TECHNOMIC')),
("Es decir, KFC no perdió", lambda a, b: mascot_scene(a, b, 'NO FUE EL POLLO', 'SE VENDÍA MÁS QUE NUNCA', 'smug')),
("Y cómo llegó una marca", RM('cubeta_mesa_familiar', 'mp4', 'Cubeta de pollo en una mesa familiar, manos tomando piezas (sin caras).', 'family dinner fried chicken bucket table', P + ' · ' + PROP, IMP, CO('¿CÓMO LLEGÓ AQUÍ?'))),
# ======================= EL CORONEL 1:57–3:53 =======================
("Todo empieza con un hombre", lambda a, b: title_card(a, b, 'EL HOMBRE\nDE TRAJE BLANCO', 'highway', flash=True)),
("irónicamente", lambda a, b: board(a, b, 'filme', 'EL CORONEL', 'HARLAND SANDERS', [(700, 300, 520, 600, SANDERS, .2)], [(HAND(1440, 520, 'terminaría odiando', 54, '#ff3448'), .9, 'pop'), (HAND(1440, 590, 'su propia empresa', 54, '#ff3448'), 1.1, 'pop')])),
(123.2, lambda a, b: scene(a, b, 'highway', [COLONEL(760, 'smile', s=1.45, arm='hold')], hud=H(lo=('CORBIN, KENTUCKY', 'LA GRAN DEPRESIÓN'), co='AÑOS 30'))),
("en una gasolinera", lambda a, b: board(a, b, 'papel', 'SANDERS CAFÉ', 'CORBIN · KENTUCKY', [(560, 330, 800, 520, SANDERS_CAFE, .2)], [(HAND(1560, 900, 'una gasolinera', 64), .8, 'pop')])),
(134.5, lambda a, b: neon(a, b, 'chick', 'No inventó', 'el pollo frito.', col2=LIMA)),
("En el sur de Estados Unidos", RM('pollo_casero_sartén', 'mp4', 'Pollo frito casero en sartén de hierro, cocina rústica.', 'southern fried chicken cast iron skillet', P, DES, LO('EL SUR DE EE. UU.', 'SE COCINABA EN CASA'))),
("Lo que él hizo fue", lambda a, b: scene(a, b, 'kitchen', [COLONEL(760, 'sly', s=1.45)], [(bubble(900, 330, 'RÁPIDO · IGUAL · PARA TODOS', size=40), .4)])),
("Tenía dos armas", lambda a, b: paper(a, b, 'TENÍA', 'DOS ARMAS', [(BT(560, 780, '1', 260, '#C4142A'), .4), (BT(1360, 780, '2', 260, '#C4142A'), .8)])),
("La primera, su receta", lambda a, b: film(a, b, '11', 'HIERBAS Y ESPECIAS', 'RECETA', 'SECRETO COMERCIAL')),
("secretos comerciales más famosos", RM('especias_receta', 'mp4', 'Especias y hierbas en frascos o cayendo sobre harina (sin marca).', 'spices herbs flour seasoning slow motion', P, IMP, T('SECRETO', 540, 250), ST('¡NADIE LA SABE!', 1460, 250, t_in=.6))),
("La segunda, una olla de presión", lambda a, b: board(a, b, 'grid', 'OLLA DE PRESIÓN', 'ADAPTADA PARA FREÍR', [], [('<g transform="translate(960,640)"><rect x="-200" y="-120" width="400" height="240" rx="40" fill="#5a5a62"/><rect x="-220" y="-150" width="440" height="50" rx="20" fill="#3a3a42"/><rect x="-40" y="-200" width="80" height="60" rx="10" fill="#c4142a"/><path d="M200,-90 h120" stroke="#3a3a42" stroke-width="26" stroke-linecap="round"/><g filter="url(#blur6)" opacity=".6"><ellipse cx="0" cy="-260" rx="90" ry="40" fill="#fff0e6"/></g></g>', .2, 'pop')], [('MÁS RÁPIDO', 1500, 300, .8)])),
("que cocinaba el pollo", RM('olla_presion_vapor', 'mp4', 'Olla de presión con vapor saliendo, cocina.', 'pressure cooker steam', P, DES, LO('MÁS RÁPIDO QUE UNA SARTÉN', 'SIN PERDER EL SABOR'))),
("Pero su verdadera genialidad", lambda a, b: mascot_scene(a, b, 'LA VERDADERA', 'GENIALIDAD', 'smug')),
("En los años 50", lambda a, b: usmap(a, b, pins=[('corbin', 'CORBIN', '#ffcb2e')], dots=40, dots_col='#ffcb2e', hud=H(c=('60+', 'AÑOS DE EDAD'), co='AÑOS 50'))),
("empezó a recorrer el país", lambda a, b: scene(a, b, 'highway', [WK(200, 900, s=1.3, shirt='#f4f0e8', extra=COL, t1=b - a)], [(car(1350, 880, 1.2, '#f4f0e8'), 0, 'fade')], hud=H(lo=('EN SU AUTO', 'OFRECIENDO SU RECETA')))),
("Ellos vendían su pollo", lambda a, b: scene(a, b, 'counter', [COLONEL(620, 'smile', s=1.35), G(1000, 'smile', True, s=1.3, col='#6a4048'), G(1250, 'smile', True, s=1.3, col='#5a3a40')], [(bubble(1050, 360, '¡TRATO!', size=48), .5)], hud=H(lo=('$ POR CADA PIEZA', 'SU NOMBRE + SU RECETA')))),
("Así nació una de las primeras", lambda a, b: usmap(a, b, dots=180, dots_col='#ff3448', hud=H(co='FRANQUICIAS'), flash=False)),
("Y con ese crecimiento", RM('cubeta_carton_vintage', 'jpg', 'Foto antigua de la cubeta de cartón de KFC (años 60–70), o cubeta actual en mesa.', 'vintage KFC bucket 1960s', WM + ' · ' + KIT, IMP, T('LA CUBETA', 520, 260), CO('PARA LLEVAR Y COMPARTIR'))),
("Durante décadas, esa cubeta", lambda a, b: scene(a, b, 'home', [C(700, 'smile', s=1.3), G(1220, 'smile', True, s=1.2, col='#6a4048'), G(1400, 'smile', True, s=.95, col='#5a3a40')], [(thought(800, 280, '¿QUÉ VAMOS A CENAR HOY?', 40), .4)])),
("A mediados de los años 60", lambda a, b: film(a, b, 'AÑOS 60', 'SANDERS VENDE LA EMPRESA', 'PLAY', 'A MEDIADOS DE LOS 60', flash=True)),
("Su cara se quedó", lambda a, b: board(a, b, 'mapa', 'SU CARA', 'SE QUEDÓ EN EL LOGO', [(660, 300, 600, 520, LOGO_KFC, .2)], [], [('PARA SIEMPRE', 1500, 820, .8)])),
("Pero él no se quedó callado", lambda a, b: closeup(a, b, 'highway', 'focus', shirt='#f4f0e8', hud=H(co='NO SE QUEDÓ CALLADO'))),
("Según entrevistas de aquella", lambda a, b: scene(a, b, 'office', [COLONEL(620, 'angry', s=1.35, arm='ear'), EX(1150, 'neutral', True), EX(1350, 'neutral', True, s=1.2)], hud=H(lo=('EL CRÍTICO MÁS DURO', 'DE SU PROPIA MARCA')))),
("Se quejaba de que los nuevos", lambda a, b: stage_cards(a, b, ('ANTES', 'SABOR', 'LA RECETA ORIGINAL', 'g'), ('DESPUÉS', 'AHORRO', 'RECETA CAMBIADA', 'r'), 'CAMBIARON SU RECETA', 'PARA AHORRAR DINERO', mascot=False)),
("Y en una frase que se volvió", lambda a, b: board(a, b, 'papel', '"SABE A ENGRUDO"', 'LA SALSA GRAVY, SEGÚN EL CORONEL', [(250, 360, 520, 440, SANDERS, .2)], [(HAND(1350, 560, 'de pegar papel tapiz', 76), .7, 'pop'), (ARROW_R.replace('820,560', '820,620').replace('1100,560', '1100,620'), 1.0, 'fade')])),
("Piénsalo", lambda a, b: mascot_scene(a, b, 'PIÉNSALO', '', 'smug')),
("El hombre cuya cara", lambda a, b: stage_cards(a, b, ('EL COSTO', '↑', 'LO QUE CUIDARON', 'g'), ('EL SABOR', '↓', 'LO QUE PERDIERON', 'r'), 'EL PRIMERO EN AVISAR', 'EL HOMBRE DE LA CUBETA', mascot=False)),
("Nadie lo escuchó", lambda a, b: closeup(a, b, 'office', 'neutral', shirt='#f4f0e8', look=-.5, hud=H(ti='NADIE LO ESCUCHÓ.'))),
("Y esa advertencia", RM('kfc_letrero_coronel', 'mp4', 'Letrero de KFC con la cara del Coronel, toma desde abajo, cielo nublado o de noche.', 'KFC sign Colonel Sanders face', P + ' · ' + PROP, IMP, T('LA CUENTA', 540, 230))),
("Si alguna vez sentiste", withscreen(lambda a, b: closeup(a, b, 'counter', 'smile'), SUB(1.5))),
("Y ahora vamos a ver quién", lambda a, b: board(a, b, 'grid', '¿QUIÉN LE QUITÓ', 'EL POLLO A KFC?', [(760, 420, 400, 340, CUBETA, .3)], [], [('???', 1450, 300, .7)])),
# ======================= QUÉ CAMBIÓ 4:05–4:47 =======================
("Primero entiende qué cambió", lambda a, b: title_card(a, b, 'QUÉ CAMBIÓ', 'home', flash=True)),
("La cena familiar alrededor", RM('familia_cena_mesa', 'mp4', 'Familia cenando junta en la mesa (caras no identificables o de espaldas).', 'family dinner table overhead', P, IMP, CO('NO DESAPARECIÓ'))),
("Cada vez más gente comía sola", lambda a, b: scene(a, b, 'drive', [C(760, 'neutral', 'hold', s=1.2)], [(car(1050, 900, 1.1, '#3a2328'), 0, 'fade')], hud=H(co='SOLOS · EN EL AUTO'))),
("Pedía por la ventanilla", RM('autoservicio_ventanilla', 'mp4', 'Ventanilla de autoservicio entregando una bolsa de comida a un auto (sin marca legible).', 'drive thru window food handoff', P, IMP, IC('arrow', 1600, 800, t_in=.3))),
("o desde una aplicación", RM('app_pedido_celular', 'mp4', 'Mano con celular pidiendo comida en una app de entrega (pantalla genérica).', 'food delivery app phone order', P, IMP, ST('PEDIDO LISTO', 1450, 260, t_in=.5))),
("Quería algo que se pudiera comer", lambda a, b: neon(a, b, 'phone', 'Con una mano.', 'Y rápido.', col2=LIMA)),
("Y en ese mundo, la cubeta", lambda a, b: board(a, b, 'papel', 'LA CUBETA', 'EMPEZÓ A QUEDARSE GRANDE', [(700, 330, 520, 480, CUBETA, .2)], [(HAND(1460, 860, '¡demasiado grande!', 64), .8, 'pop')])),
("Además, hay un problema de cocina", lambda a, b: scene(a, b, 'kitchen', [C(720, 'angry', s=1.4)], hud=H(co='UN PROBLEMA DE COCINA'))),
("Freír piezas con hueso", lambda a, b: stage_cards(a, b, ('TIRA DE PECHUGA', 'RÁPIDO', 'SIN HUESO', 'g'), ('PIEZA CON HUESO', 'LENTO', 'MUCHO MÁS TIEMPO', 'r'), 'CADA MINUTO CUENTA', 'EN LA COCINA', mascot=False)),
("Y en un negocio donde los carros", RM('fila_autos_autoservicio', 'mp4', 'Fila de autos esperando en el autoservicio, toma amplia o aérea.', 'drive thru car line aerial', P, IMP, CT('⏱', 'CADA MINUTO CUENTA'))),
("Porque el mercado del pollo", lambda a, b: board(a, b, 'mapa', 'NO DESAPARECIÓ', 'EL MERCADO DEL POLLO', [], [('<g transform="translate(960,640)">' + ''.join(f'<path d="M0,0 L{300*math.cos(math.radians(a_))},{300*math.sin(math.radians(a_))} A300,300 0 0 1 {300*math.cos(math.radians(a_+88))},{300*math.sin(math.radians(a_+88))}Z" fill="{c}" transform="translate({30*math.cos(math.radians(a_+44))},{30*math.sin(math.radians(a_+44))})"/>' for a_, c in ((0, '#ff3448'), (90, '#1CB5A6'), (180, '#ffcb2e'), (270, '#c4142a'))) + '</g>', .3, 'pop')])),
("Y cada pedazo tuvo", lambda a, b: mascot_scene(a, b, 'SE PARTIÓ', 'EN PEDAZOS', 'shock')),
# ======================= PEDAZO 1: CHICK-FIL-A 4:47–6:07 =======================
("El primer pedazo se lo llevó", lambda a, b: paper(a, b, 'PEDAZO 1:', 'EL SÁNDWICH', [(BT(960, 700, 'CHICK-FIL-A', 120, '#1CB5A6'), .9)])),
("Nació en el sur de", RM('chickfila_exterior', 'mp4', 'Fachada de un Chick-fil-A (exterior, de día).', 'Chick-fil-A restaurant exterior', P + ' · ' + WM + ' · ' + PROP, IMP, LO('CHICK-FIL-A', 'EL SUR DE EE. UU.'))),
("Un sandwich de pechuga frita", lambda a, b: board(a, b, 'grid', 'UN SOLO PRODUCTO', 'PECHUGA · 2 PEPINILLOS · PAN SUAVE', [(660, 320, 600, 500, SANDWICH, .2)], [], [('2 PEPINILLOS', 1480, 300, .9)])),
("Sin cubetas, sin decenas", lambda a, b: board(a, b, 'papel', 'SIN CUBETAS', 'SIN DECENAS DE PIEZAS', [(300, 380, 420, 380, CUBETA, .1)], [('<g transform="translate(510,570)"><path d="M-220,-220 L220,220 M220,-220 L-220,220" stroke="#C4142A" stroke-width="26" stroke-linecap="round"/></g>', .5, 'stamp'), (BT(1340, 660, 'SIEMPRE', 150, '#141414'), .8, 'up'), (BT(1340, 820, 'IGUAL', 150, '#C4142A'), 1.1, 'up')])),
("Alrededor de ese sandwich", RM('chickfila_autoservicio_fila', 'mp4', 'Carriles de autoservicio de Chick-fil-A con empleados tomando pedidos en la fila (si se puede grabar), o fila de autos larga.', 'Chick-fil-A drive thru line employees', PROP + ' · ' + P, IMP, LO('EMPLEADOS QUE SALUDAN', 'FILAS QUE AVANZAN RÁPIDO'))),
("y una regla que parece ir", lambda a, b: mascot_scene(a, b, 'UNA REGLA', 'CONTRA TODA LÓGICA', 'shock')),
("Todos sus restaurantes cierran", lambda a, b: film(a, b, 'DOMINGO', 'TODOS CERRADOS', 'CERRADO', 'CADA SEMANA', flash=True)),
("Un día entero sin vender", RM('restaurante_cerrado_domingo', 'mp4', 'Estacionamiento vacío de un restaurante cerrado / puerta con letrero de cerrado.', 'closed restaurant empty parking lot sunday', P, DES, T('0 VENTAS', 540, 230), CO('UN DÍA ENTERO'))),
("Y aún así, según el ranking", lambda a, b: datacard(a, b, 'QSR · VENTAS EN EE. UU. 2025', '$23.9 MMD', 'CHICK-FIL-A · DÓLARES', 'FUENTE: QSR MAGAZINE, QSR 50', bigcol=TURQ)),
("Más de cinco veces", lambda a, b: bars(a, b, 'VENTAS EN EE. UU. · 2025', [('CHICK-FIL-A', 23.9, TURQ, '$23.9 MMD'), ('KFC', 4.6, CORAL, '5 VECES MENOS')], 'FUENTE: QSR MAGAZINE')),
("Pero el dato que más duele", lambda a, b: closeup(a, b, 'office', 'focus', neural=True, hud=H(co='EL DATO QUE MÁS DUELE'))),
("Según esa misma publicación", lambda a, b: stage_cards(a, b, ('CHICK-FIL-A', '$7.7 M', 'POR RESTAURANTE · AÑO', 'g'), ('KFC', '$1.3 M', 'POR RESTAURANTE · AÑO', 'r'), 'POR RESTAURANTE', 'FUENTE: QSR MAGAZINE', mascot=False)),
("Cada Chick -fil -A vende casi seis", lambda a, b: mascot_scene(a, b, 'SEIS VECES MÁS', 'ABRIENDO SEIS DÍAS', 'shock')),
("Ojo, hablamos de ventas", lambda a, b: neon(a, b, 'tag', 'Ventas,', 'no ganancias.', col2=LIMA)),
("Pero esa diferencia muestra", RM('mostrador_fila_gente', 'mp4', 'Gente formada frente a un mostrador de comida rápida, cámara lenta.', 'fast food counter line people', P, IMP, T('¿CUÁNTOS ELIGEN?', 540, 140))),
("Y cuántas veces regresan", lambda a, b: scene(a, b, 'counter', [WK(300, 820, s=1.3, t1=b - a), G(1300, 'smile', True, s=1.2)], hud=H(co='¿Y CUÁNTAS VECES REGRESAN?'))),
# ======================= PEDAZO 2: POPEYES 6:07–7:07 =======================
("El segundo pedazo se lo llevó", lambda a, b: board(a, b, 'filme', 'PEDAZO 2:', 'LA CONVERSACIÓN', [(760, 360, 400, 340, LOGO_POP, .5)], [], [('PURO RUIDO', 1460, 820, .9)])),
("El 12 de agosto", lambda a, b: film(a, b, '12/08/2019', 'EL PRIMER SÁNDWICH DE POPEYES', 'PLAY', 'EE. UU.')),
("En redes sociales estalló", lambda a, b: scene(a, b, 'stage', [C(600, 'angry', s=1.4), C(1320, 'angry', s=1.4, flip=True, shirt='#1CB5A6')], [(bubble(260, 330, '¡EL MÍO ES MEJOR!', size=40), .3), (bubble(1060, 400, '¡NO, EL MÍO!', size=40, tail='right'), .8)], hud=H(co='LA GUERRA DEL SÁNDWICH'))),
("Millones de personas comparaban", RM('sandwich_pollo_comparacion', 'mp4', 'Dos sándwiches de pollo frito lado a lado en una mesa (sin empaques de marca), o persona probando uno.', 'fried chicken sandwich comparison', PROP + ' · ' + P, IMP, T('VS', 540, 300), ST('¿CUÁL GANA?', 1450, 260, t_in=.6))),
("Las propias marcas se respondían", lambda a, b: scene(a, b, 'office', [EX(620, 'sly', s=1.35), EX(1300, 'angry', True, s=1.35)], [(bubble(260, 330, '@', size=60), .3), (bubble(1180, 360, '@', size=60, tail='right'), .7)], hud=H(co='EN PÚBLICO'))),
("Las filas crecieron tanto", RM('fila_larga_gente_calle', 'mp4', 'Fila muy larga de gente afuera de un restaurante, toma amplia.', 'long line outside restaurant', P, IMP, T('AGOTADO', 540, 240), CO('EN SOLO 2 SEMANAS'))),
("La empresa vendió en 14 días", lambda a, b: datacard(a, b, 'POPEYES · 2019', '14 DÍAS', 'LO QUE ESPERABA VENDER HASTA FIN DE SEPTIEMBRE', 'FUENTE: PRENSA DE NEGOCIOS, 2019', bigcol=LIMA)),
("Una firma de mercadotecnia", lambda a, b: stage_cards(a, b, ('PUBLICIDAD', 'GRATIS', 'TODA ESA ATENCIÓN', 'g'), ('EQUIVALÍA A', '$65 M', 'DÓLARES', 'r'), 'PUBLICIDAD GRATIS', 'SEGÚN UNA FIRMA DE MERCADOTECNIA', mascot=False)),
("Y en los últimos tres meses", lambda a, b: datacard(a, b, 'POPEYES · ÚLTIMO TRIMESTRE 2019', '+34 %', 'VENTAS COMPARABLES EN EE. UU.', 'FUENTE: RESTAURANT BRANDS INTERNATIONAL', bigcol=VERDE)),
("Hoy, Popeyes es la segunda", lambda a, b: bars(a, b, 'CADENAS DE POLLO EN EE. UU.', [('1. CHICK-FIL-A', 10, TURQ, '1°'), ('2. POPEYES', 7, TURQ, '2°'), ('KFC', 4, CORAL, 'DETRÁS')], 'POR VENTAS · FUENTE: QSR MAGAZINE')),
("Y aquí está el detalle", lambda a, b: closeup(a, b, 'stage', 'focus', neural=True, hud=H(co='EL DETALLE QUE MÁS DICE'))),
("En la conversación más grande", lambda a, b: scene(a, b, 'stage', [C(500, 'angry', s=1.2), C(800, 'angry', s=1.2, flip=True, shirt='#1CB5A6'), COLONEL(1500, 'neutral', s=1.2, dim=.35)], hud=H(co='NI SIQUIERA FUE INVITADA'))),
("La pelea fue entre otros dos", lambda a, b: mascot_scene(a, b, 'ENTRE OTROS DOS', '', 'smug')),
# ======================= PEDAZOS 3 Y 4 7:07–8:37 =======================
("El tercer y el cuarto pedazo", lambda a, b: paper(a, b, 'PEDAZOS 3 Y 4:', 'AL REVÉS', [(BT(560, 760, 'TIRAS', 130, '#1CB5A6'), .6), (BT(1360, 760, 'ALITAS', 130, '#C4142A'), 1.0)])),
("vende prácticamente una sola cosa", RM('raising_canes_exterior', 'mp4', "Fachada de un Raising Cane's (exterior).", "Raising Cane's restaurant exterior", P + ' · ' + WM + ' · ' + PROP, IMP, LO("RAISING CANE'S", 'UNA SOLA COSA'))),
("Tiras de pechuga empanizadas", lambda a, b: board(a, b, 'grid', 'EL COMBO', 'TIRAS · PAPAS · PAN · ENSALADA · SALSA', [(420, 330, 560, 460, TIRAS, .2), (1100, 430, 380, 340, SAUCE, .6)], [], [('SU SELLO', 1500, 300, 1.0)])),
("Si entras a un Racing", RM('tiras_pollo_close', 'mp4', 'Close de tiras de pollo empanizadas con salsa, mano mojando una tira.', 'chicken tenders dipping sauce close up', P, IMP, CO('YA SABES QUÉ PEDIR'))),
("Y casi todos sus restaurantes", lambda a, b: scene(a, b, 'office', [EX(960, 'smile', s=1.5)], hud=H(lo=("RAISING CANE'S", 'LA EMPRESA OPERA SUS RESTAURANTES')))),
("Según QSR, de 913", lambda a, b: stage_cards(a, b, ('EN EE. UU.', '913', 'RESTAURANTES', 'g'), ('FRANQUICIAS', '22', 'SOLO 22 DE 913', 'r'), 'SOLO 22 FRANQUICIAS', 'FUENTE: QSR MAGAZINE', mascot=False)),
("Con esa red vendió", lambda a, b: datacard(a, b, "RAISING CANE'S · 2025", '$5.4 MMD', 'VENTAS · Y CRECIÓ +10 %', 'FUENTE: QSR MAGAZINE', bigcol=TURQ)),
("Wings Top hizo lo contrario", lambda a, b: board(a, b, 'mapa', 'LO CONTRARIO', 'WINGSTOP', [(760, 340, 400, 340, LOGO_WS, .3)], [])),
("Se especializó en alitas", RM('alitas_salsa_close', 'mp4', 'Alitas de pollo bañadas en salsa, varias salsas alrededor.', 'chicken wings sauce close up', P, IMP, LO('ALITAS', 'MUCHAS SALSAS · PARA LLEVAR'))),
("Y casi el 98 %", lambda a, b: film(a, b, '98 %', 'SON FRANQUICIAS', 'WINGSTOP', '')),
("Aun así, vendió más de", lambda a, b: stage_cards(a, b, ('VENTAS 2025', '$5.3 MMD', 'DÓLARES', 'g'), ('NUEVOS', '+382', 'RESTAURANTES EN UN AÑO', 'g'), 'Y AUN ASÍ', 'FUENTE: QSR MAGAZINE', mascot=False)),
("¿Ves lo que tienen en común?", lambda a, b: mascot_scene(a, b, '¿VES?', 'LO QUE TIENEN EN COMÚN', 'smug')),
("Es que cada una se adueñó", lambda a, b: board(a, b, 'papel', 'CADA UNA SE ADUEÑÓ', 'DE UN TIPO DE POLLO', [(140, 360, 380, 330, SANDWICH, .2), (560, 360, 380, 330, LOGO_POP, .6), (980, 360, 380, 330, TIRAS, 1.0), (1400, 360, 380, 330, ALITAS, 1.4)], [(HAND(330, 780, 'el sándwich', 50), .4, 'pop'), (HAND(750, 780, 'la conversación', 50), .8, 'pop'), (HAND(1170, 780, 'las tiras', 50), 1.2, 'pop'), (HAND(1590, 780, 'las alitas', 50), 1.6, 'pop')])),
("Imagina las dos en la misma", lambda a, b: scene(a, b, 'drive', [G(600, 'smile', s=1.2), G(1500, 'smile', True, s=1.2)], hud=H(lo=('LA MISMA AVENIDA', 'DOS NEGOCIOS')))),
("Del otro, un Wings Top", RM('repartidor_moto_pedido', 'mp4', 'Repartidor recogiendo una bolsa de comida en un restaurante / moto de reparto saliendo.', 'food delivery courier pickup restaurant', P, IMP, IC('arrow', 1600, 800, t_in=.3), CO('PEDIDOS A LAS APPS'))),
("Dos negocios completamente distintos", lambda a, b: stage_cards(a, b, ("RAISING CANE'S", 'LA EMPRESA', 'CONTROLA TODO', 'g'), ('WINGSTOP', 'FRANQUICIAS', 'EMPRESARIOS LOCALES', 'g'), 'DOS NEGOCIOS DISTINTOS', '', mascot=False)),
("Y los dos venden más", lambda a, b: scene(a, b, 'street', [C(800, 'neutral', s=1.3)], hud=H(co='MÁS QUE EL KFC DE LA ESQUINA'))),
("¿Y KFC?", lambda a, b: board(a, b, 'filme', '¿Y KFC?', '', [(760, 330, 400, 360, LOGO_KFC, .2)], [])),
("KFC se quedó en medio", lambda a, b: mascot_scene(a, b, 'EN MEDIO', 'UN POCO DE TODO · EL MEJOR EN NADA', 'shock')),
# ======================= PREGUNTA PARA COMENTARIOS (47 %) =======================
("Y ahora quiero saber de ti", withscreen(lambda a, b: closeup(a, b, 'counter', 'smile'), COM(.3))),
("Cuando se te antoja pollo", lambda a, b: board(a, b, 'grid', '¿QUÉ ELIGES?', 'ESCRÍBELO EN LOS COMENTARIOS', [(260, 360, 400, 340, LOGO_KFC, .2), (760, 360, 400, 340, LOGO_POP, .5)], [('<g transform="translate(1460,530)"><rect x="-200" y="-170" width="400" height="340" rx="10" fill="#14070a" stroke="#ffcb2e" stroke-width="4" stroke-dasharray="18 12"/><text x="0" y="-10" text-anchor="middle" font-family="YLT Display" font-size="64" fill="#ffcb2e">EL POLLO</text><text x="0" y="60" text-anchor="middle" font-family="YLT Display" font-size="64" fill="#ffcb2e">DE TU COLONIA</text></g>', .8, 'pop')])),
("Escríbelo en los comentarios", withscreen(RM('pollo_asado_esquina', 'mp4', 'Pollería de esquina en México (pollos asados girando, rosticería).', 'pollos asados rosticería México', PROP + ' · ' + P, IMP, ST('¿KFC, POPEYES O EL DE LA ESQUINA?', 960, 220, t_in=.3, rot=-3, size=52)), COM(.6))),
# ======================= LA ESTRUCTURA 8:57–10:32 =======================
("La pregunta incómoda es esta", lambda a, b: title_card(a, b, 'LA PREGUNTA\nINCÓMODA', 'office', flash=True)),
("¿Si KFC conocía a todos", lambda a, b: closeup(a, b, 'office', 'focus', neural=True, hud=H(co='¿POR QUÉ NO PUDO RESPONDER?'))),
("La respuesta está en cómo", lambda a, b: mascot_scene(a, b, 'CÓMO ESTÁ', 'CONSTRUIDA', 'smug')),
("Al cierre de 2025", lambda a, b: usmap(a, b, dots=240, hud=H(c=('3,523', 'RESTAURANTES KFC EN EE. UU.'), co='CIERRE DE 2025'))),
("Solo 90 eran de la empresa", lambda a, b: stage_cards(a, b, ('DE LA EMPRESA', '90', 'RESTAURANTES', 'g'), ('DUEÑOS INDEPENDIENTES', '97 %', 'PAGAN REGALÍAS', 'r'), 'SOLO 90 ERAN DE KFC', 'FUENTE: YUM! BRANDS, REPORTE ANUAL', mascot=False)),
("Recuerda a Racing Canes", lambda a, b: scene(a, b, 'kitchen', [EX(800, 'smile', s=1.4)], [(bubble(900, 330, 'CAMBIEN TODAS LAS FREIDORAS', size=36), .4)], hud=H(lo=("RAISING CANE'S", 'UNA ORDEN · TODA LA RED')))),
("KFC, en cambio, necesita", lambda a, b: scene(a, b, 'office', [EX(400, 'neutral', s=1.3)] + [G(x, 'angry', True, s=1.0) for x in (900, 1050, 1200, 1350, 1500, 1650)], [(bubble(480, 330, '¿INVIERTEN?', size=40), .3), (bubble(1250, 420, '¿CON QUÉ DINERO?', size=36, tail='right'), 1.0)], hud=H(co='MILES DE DUEÑOS DISTINTOS'))),
("Y cuando las ventas bajan", lambda a, b: neon(a, b, 'down', 'Ese dinero', 'es el que no hay.', col2=CORAL)),
("A principios de 2019", lambda a, b: linechart(a, b, 'RESTAURANTES KFC EN EE. UU.', [.95, .4], ['2019', '2025'], 'FUENTE: YUM! BRANDS', col=CORAL, marks=((0, '4,074'), (1, '3,523')))),
("más de 500 restaurantes menos", lambda a, b: film(a, b, '−500', 'MÁS DE 500 RESTAURANTES MENOS', 'KFC · EE. UU.', '2019 → 2025', flash=True)),
("Y según la prensa especializada", lambda a, b: usmap(a, b, dots=207, dots_col='#ffcb2e', hud=H(c=('207', 'CIERRES MÁS'), co='ENE 2025 → MAR 2026'))),
("Para que veas el contraste", lambda a, b: bars(a, b, 'RESTAURANTES NUEVOS EN 2025', [('WINGSTOP', 382, TURQ, '+382'), ('CHICK-FIL-A', 178, TURQ, '+178'), ("RAISING CANE'S", 92, TURQ, '+92'), ('KFC', 1, CORAL, '−146')], 'FUENTE: QSR MAGAZINE')),
("KFC fue la única de las 5", lambda a, b: mascot_scene(a, b, 'LA ÚNICA', 'QUE TERMINÓ CON MENOS', 'shock')),
("146 menos", lambda a, b: film(a, b, '−146', 'RESTAURANTES', '', 'KFC · 2025', flash=True)),
("Cada uno de esos cierres", lambda a, b: scene(a, b, 'street_rent', [WK(200, 700, s=1.2, t1=b - a)], hud=H(co='UNA ESQUINA'))),
("O peor, un restaurante", RM('local_se_renta', 'mp4', 'Local comercial vacío con letrero de "se renta" / "for lease" (en EE. UU. o México).', 'for lease sign empty restaurant; local se renta', P + ' · ' + PROP, IMP, T('SE RENTA', 540, 230))),
# ======================= AQUÍ EMPIEZA EL KARMA 10:32–11:52 =======================
("Y aquí es donde empieza el karma", lambda a, b: title_card(a, b, 'AQUÍ EMPIEZA\nEL KARMA', 'street_rent', flash=True)),
("¿Te acuerdas de la empresa", lambda a, b: usmap(a, b, hi=[('Texas', '#7a1022')], pins=[('texas', 'TEXAS', '#ffcb2e')], hud=H(co='¿TE ACUERDAS?'))),
("Se llama Tasty Chicken", lambda a, b: stage_cards(a, b, ('KFC', '75', 'RESTAURANTES', 'r'), ('KFC + TACO BELL', '9', 'EN 10 ESTADOS', 'r'), 'TASTY CHICKEN', 'EL FRANQUICIATARIO EN BANCARROTA', mascot=False)),
("Y sus documentos ante el tribunal", RM('documentos_tribunal', 'mp4', 'Documentos legales sobre un escritorio, mazo de juez, firma (genérico).', 'legal documents court gavel', P, IMP, LO('EL TRIBUNAL', 'LOS NÚMEROS'))),
("Sus ventas cayeron 11", lambda a, b: linechart(a, b, 'VENTAS DE TASTY CHICKEN', [.9, .6, .45, .3], ['2023', '2024', '2025', '2026'], 'FUENTE: DOCUMENTOS DEL TRIBUNAL', col=CORAL, marks=((1, '−11.4 %'), (2, '↓'), (3, '↓')))),
("Su margen, lo que le queda", lambda a, b: stage_cards(a, b, ('ANTES', '~12 %', 'DE MARGEN', 'g'), ('AHORA', '4 %', 'DE MARGEN', 'r'), 'LO QUE LE QUEDA', 'A CADA RESTAURANTE', mascot=False)),
("Y hacia finales de 2025", lambda a, b: scene(a, b, 'office', [EX(700, 'angry', s=1.35), EX(1250, 'sly', True, s=1.35)], [(bubble(780, 340, 'NO HAY PARA REGALÍAS', size=38), .4)], hud=H(co='DEJÓ DE PAGAR'))),
("Y según la marca, le debe", lambda a, b: datacard(a, b, 'LE DEBE A KFC', '$15.7 M', 'REGALÍAS · PUBLICIDAD · CUOTAS', 'FUENTE: KFC, SEGÚN EL TRIBUNAL')),
("empleados quedaron en el aire", lambda a, b: scene(a, b, 'street', [G(x, 'neutral', x > 960, s=1.05) for x in (300, 470, 640, 1280, 1450, 1620)], hud=H(c=('1,646', 'EMPLEADOS EN EL AIRE'), co='UN JUEZ DECIDE'))),
("Y fíjate en la ironía", lambda a, b: mascot_scene(a, b, 'LA IRONÍA', '', 'smug')),
("La empresa que nació porque", lambda a, b: board(a, b, 'papel', 'EL CÍRCULO', 'SE CERRÓ', [(250, 360, 480, 420, SANDERS, .2)], [(HAND(1300, 520, 'convenció a miles', 64), .6, 'pop'), (HAND(1300, 640, 'de vender su pollo…', 64), 1.0, 'pop'), (HAND(1300, 800, 'hoy ya no pueden pagarle', 70, '#ff3448'), 1.6, 'pop')])),
("Y no es un caso aislado", lambda a, b: closeup(a, b, 'street_rent', 'focus', neural=True, hud=H(co='NO ES UN CASO AISLADO'))),
("A principios de noviembre", lambda a, b: prmap(a, b, hud=H(co='NOVIEMBRE 2026'))),
("Una isla entera de un día", RM('puerto_rico_calle', 'mp4', 'Calle de San Juan, Puerto Rico (genérica, de día) o costa de la isla.', 'San Juan Puerto Rico street', P, IMP, LO('PUERTO RICO', 'SIN CUBETA ROJA'))),
("Si te está gustando esta historia", withscreen(lambda a, b: closeup(a, b, 'counter', 'smile'), SUB(.4))),
# ======================= LA DEFENSA 12:05–14:01 =======================
("Porque ahora vamos a ver cómo", lambda a, b: title_card(a, b, 'CÓMO INTENTÓ\nDEFENDERSE', 'office', flash=True)),
("En 2025 nombró un nuevo", lambda a, b: scene(a, b, 'office', [EX(960, 'smile', s=1.55)], hud=H(lo=('SCOTT MEZVINSKY', 'NUEVO DIRECTOR GENERAL · VENÍA DE TACO BELL')))),
("Ese mismo año tomó una decisión", lambda a, b: usmap(a, b, hi=[('Kentucky', '#3a0f18'), ('Texas', '#7a1022')], pins=[('louisville', 'LOUISVILLE', '#e3c6bf'), ('plano', 'PLANO, TEXAS', '#ffcb2e')], hud=H(co='LA MUDANZA'))),
("La empresa que lleva Kentucky", lambda a, b: board(a, b, 'papel', 'KENTUCKY', 'YA NO SE DIRIGE DESDE KENTUCKY', [(700, 340, 520, 460, LOGO_KFC, .2)], [(HAND(1480, 600, 'la K de KFC', 64), .7, 'pop'), (HAND(1480, 680, '= Kentucky', 64), 1.0, 'pop')])),
("Probó un restaurante aparte", lambda a, b: scene(a, b, 'street_plain', [WK(200, 700, s=1.2, t1=b - a)], [(sign(820, 320, 360, 84, 'SAUCY', '#1CB5A6', 54), .2, 'pop')], hud=H(lo=('SAUCY', 'TIRAS CON MUCHAS SALSAS')))),
("Es decir, una copia", lambda a, b: stage_cards(a, b, ("RAISING CANE'S", 'TIRAS', 'EL ORIGINAL', 'g'), ('KFC · SAUCY', 'TIRAS', 'LA COPIA', 'r'), 'UNA COPIA', 'DE SUS RIVALES', mascot=False)),
("Lo presentó como su gran apuesta", RM('jovenes_comiendo', 'mp4', 'Grupo de jóvenes comiendo comida rápida (tiras/alitas), sin marcas.', 'young people eating fast food', P, DES, CO('LOS CLIENTES JÓVENES'))),
("Pero, por ahora, son apenas", lambda a, b: mascot_scene(a, b, 'POR AHORA', 'UNOS CUANTOS RESTAURANTES DE PRUEBA', 'smug')),
("Lanzó combos baratos", lambda a, b: board(a, b, 'grid', 'COMBOS BARATOS', 'Y RENOVACIÓN MUNDIAL', [(660, 340, 600, 480, CUBETA, .2)], [], [('$', 1500, 300, .5), ('NUEVA IMAGEN', 1450, 820, .9)])),
("Y en octubre de 2026", lambda a, b: film(a, b, '40 AÑOS', 'CON PEPSI', 'OCT 2026', 'EL ANUNCIO', flash=True)),
("KFC va a cambiar a Coca", lambda a, b: board(a, b, 'mapa', 'PEPSI → COCA-COLA', 'EN EE. UU. · DESDE ENERO DE 2027', [(300, 340, 420, 460, PEPSI, .2), (1200, 340, 420, 460, COCA, .8)], [('<path d="M780,570 H1140" stroke="#ffcb2e" stroke-width="16" stroke-linecap="round"/><path d="M1100,530 l44,40 l-44,40" stroke="#ffcb2e" stroke-width="16" fill="none" stroke-linecap="round"/>', .6, 'wipe')])),
("Ese cambio no es menor", RM('refresco_servido_vaso', 'mp4', 'Refresco de cola sirviéndose en un vaso con hielo (sin marca visible).', 'soda pouring glass ice slow motion', P, IMP, CO('NO ES MENOR'))),
("Durante décadas, KFC fue parte", lambda a, b: scene(a, b, 'office', [EX(600, 'smile', s=1.3), EX(900, 'smile', s=1.3), EX(1300, 'smile', True, s=1.3)], hud=H(lo=('LA MISMA FAMILIA', 'KFC Y PEPSI · DURANTE DÉCADAS')))),
("Cambiar de refresco es como", lambda a, b: neon(a, b, 'soda', 'Ya no somos', 'los de antes.', col2=LIMA)),
("Nuevo jefe, nueva sede", lambda a, b: board(a, b, 'papel', 'TODO NUEVO', '', [], [(HAND(500, 450, 'nuevo jefe ✓', 70), .2, 'pop'), (HAND(1400, 450, 'nueva sede ✓', 70), .7, 'pop'), (HAND(500, 750, 'nuevo restaurante ✓', 70), 1.2, 'pop'), (HAND(1400, 750, 'nuevo refresco ✓', 70), 1.7, 'pop')])),
("¿Y los resultados?", lambda a, b: mascot_scene(a, b, '¿Y LOS', 'RESULTADOS?', 'smug')),
("Entre julio y septiembre", lambda a, b: datacard(a, b, 'KFC EE. UU. · JUL–SEP 2026', '−6 %', 'VENTAS TOTALES', 'FUENTE: YUM! BRANDS, REPORTE TRIMESTRAL')),
("Y desde hace un tiempo", lambda a, b: board(a, b, 'mapa', 'YA NI LO PUBLICA', 'VENTAS COMPARABLES DE KFC EN EE. UU.', [(760, 360, 400, 340, LOGO_YUM, .2)], [('<g transform="translate(960,800)"><rect x="-300" y="-50" width="600" height="100" fill="#141414"/><text x="0" y="22" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="40" fill="#e3c6bf">█████ ██ ████</text></g>', .8, 'wipe')])),
("Pero hay un dato que complica", lambda a, b: closeup(a, b, 'office', 'focus', neural=True, hud=H(co='UN DATO QUE COMPLICA'))),
("En 2026, el índice de satisfacción", lambda a, b: datacard(a, b, 'ACSI 2026 · SATISFACCIÓN', '80', 'PUNTOS · 3 MÁS QUE EL AÑO ANTERIOR', 'FUENTE: ACSI (ÍNDICE AMERICANO DE SATISFACCIÓN)', bigcol=VERDE)),
("En la categoría de pollo", lambda a, b: stage_cards(a, b, ('CHICK-FIL-A', '1°', 'LA ÚNICA POR ENCIMA', 'g'), ('KFC', '80', 'PUNTOS · CATEGORÍA POLLO', 'r'), 'SOLO UNA POR ENCIMA', 'FUENTE: ACSI 2026', mascot=False)),
("¿Cómo puede una marca mejorar", lambda a, b: mascot_scene(a, b, '¿MEJORA', 'Y PIERDE VENTAS?', 'shock')),
("Porque esa encuesta mide", lambda a, b: scene(a, b, 'counter', [C(760, 'smile', s=1.3)] + [WK(1900, 1300, s=1.0, shirt=c_, t1=b - a, flip=True) for c_ in ('#5a3a40',)], hud=H(co='MIDE A LOS QUE ENTRAN'))),
("No mide cuántos pasan de largo", RM('gente_pasa_de_largo', 'mp4', 'Gente caminando por la banqueta pasando frente a un restaurante sin entrar (cámara fija).', 'people walking past restaurant sidewalk', P, IMP, T('PASAN DE LARGO', 540, 160))),
("Y el problema de KFC ya no es", lambda a, b: neon(a, b, 'store', 'El problema:', 'los que no entran.', col2=CORAL)),
# ======================= CHINA 14:01–15:32 =======================
("Mientras tanto, del otro lado", lambda a, b: worldmap(a, b, hi=[('China', '#7a1022')], pins=[('china', 'CHINA', '#ffcb2e')], flash=True)),
("En China, KFC no está tratando", RM('kfc_china_calle', 'mp4', 'KFC en una calle de China (Shanghái/Beijing), con mucha gente.', 'KFC China street Shanghai', P + ' · ' + WM, IMP, LO('CHINA', 'UNA DE LAS MÁS GRANDES'))),
("Ojo, ahí no la ópera", lambda a, b: stage_cards(a, b, ('EE. UU. Y EL MUNDO', 'YUM!', 'BRANDS', 'r'), ('CHINA', 'YUM', 'CHINA · INDEPENDIENTE', 'g'), 'OJO', 'DOS EMPRESAS DISTINTAS', mascot=False)),
("Al 30 de septiembre de 2026", lambda a, b: chinamap(a, b, dots=220, hud=H(c=('14,307', 'RESTAURANTES KFC EN CHINA'), co='SEPTIEMBRE 2026'))),
("Un año antes eran", lambda a, b: bars(a, b, 'KFC EN CHINA', [('SEP 2025', 12640, CORAL, '12,640'), ('SEP 2026', 14307, TURQ, '14,307')], 'FUENTE: YUM CHINA, REPORTE TRIMESTRAL')),
("Solo en esos tres meses", lambda a, b: film(a, b, '+518', 'EN TRES MESES · MÁS DE 5 POR DÍA', 'CHINA', 'JUL–SEP 2026')),
("Y aquí viene el contraste", lambda a, b: title_card(a, b, 'EL CONTRASTE', 'china', flash=True)),
("En Estados Unidos, el 97 %", lambda a, b: stage_cards(a, b, ('EE. UU.', '97 %', 'FRANQUICIAS', 'r'), ('CHINA', 'AL REVÉS', 'LOS OPERA LA EMPRESA', 'g'), 'CASI AL REVÉS', 'JUSTO COMO RAISING CANE\'S', mascot=False)),
("Además, KFC en China se adaptó", RM('comida_rapida_china_menu', 'mp4', 'Menú o mostrador de comida rápida en China con productos locales.', 'KFC China menu local food', P + ' · ' + KITC, DES, CO('AL GUSTO LOCAL'))),
("Vende productos pensados", lambda a, b: board(a, b, 'grid', 'K COFFEE', 'SU PROPIA LÍNEA DE CAFÉ', [(700, 330, 520, 480, KCOFFEE, .2)], [], [('CAFÉ', 1480, 300, .6)])),
("Las entregas a domicilio", RM('repartidor_china', 'mp4', 'Repartidor en scooter en una ciudad china.', 'food delivery scooter China city', P, IMP, T('+50 %', 540, 250), CO('VENTAS A DOMICILIO'))),
("Pero tampoco es perfecto", lambda a, b: mascot_scene(a, b, 'TAMPOCO', 'ES PERFECTO', 'smug')),
("En ese mismo trimestre", lambda a, b: datacard(a, b, 'KFC CHINA · JUL–SEP 2026', '−5 %', 'TICKET PROMEDIO · CADA RESTAURANTE VENDIÓ MENOS', 'FUENTE: YUM CHINA')),
("KFC crece en China sobre todo", lambda a, b: scene(a, b, 'china', [WK(200, 900, s=1.2, t1=b - a)], hud=H(co='CRECE ABRIENDO TIENDAS'))),
("Y el peso de Estados Unidos", lambda a, b: worldmap(a, b, hi=[('United States of America', '#7a1022')], hud=H(c=('9 DE 10', 'KFC ESTÁN FUERA DE EE. UU.'), co='EL IMPERIO'))),
("Su país de origen representa", lambda a, b: bars(a, b, 'VENTAS MUNDIALES DE KFC', [('CHINA', 20, TURQ, 'MÁS DEL 12 %'), ('EUROPA', 16, TURQ, 'MÁS DEL 12 %'), ('EE. UU.', 12, CORAL, '12 %')], 'FUENTE: YUM! BRANDS')),
# ======================= MÉXICO 15:32–16:52 =======================
("Y ahora, lo que te prometí", lambda a, b: title_card(a, b, 'LO QUE VIENE\nA MÉXICO', 'street', flash=True)),
("En México, KFC es parte", RM('kfc_mexico_familia', 'mp4', 'Familia o amigos con cubeta de KFC en México (reunión, partido en la tele).', 'KFC México reunión familia cubeta', PROP + ' · ' + P, IMP, LO('MÉXICO', 'PARTE DE LA VIDA DIARIA'))),
("Las cubetas para la reunión", lambda a, b: scene(a, b, 'home', [C(640, 'smile', s=1.3), G(1180, 'smile', True, s=1.25, col='#6a4048'), G(1380, 'smile', True, s=1.25, col='#5a3a40')], [(bubble(1100, 330, '¡GOOOL!', size=48), .6)], hud=H(co='EL PARTIDO'))),
("En sus promociones de este año", RM('cubeta_12_piezas', 'mp4', 'Paquete de 12 piezas con puré, ensalada y bísquets sobre una mesa (grabación propia).', 'KFC paquete 12 piezas México', PROP, IMP, T('$399', 520, 300), T('PESOS · 12 PIEZAS', 690, 70), ST('PURÉ · ENSALADA · BÍSQUETS', 1350, 230, t_in=.6, size=44))),
("Aquí la cubeta todavía", lambda a, b: neon(a, b, 'bucket', 'Aquí todavía', 'es celebración.', col2=LIMA)),
("Pero en diciembre de 2025", lambda a, b: board(a, b, 'mapa', 'ALSEA', 'STARBUCKS · DOMINO\'S · Y AHORA…', [(300, 360, 460, 380, LOGO_ALSEA, .2), (1160, 360, 460, 380, LOGO_RC, .9)], [('<path d="M800,550 H1120" stroke="#ffcb2e" stroke-width="14" stroke-linecap="round"/><path d="M1084,514 l40,36 l-40,36" stroke="#ffcb2e" stroke-width="14" fill="none" stroke-linecap="round"/>', .6, 'wipe')], [('DIC 2025', 960, 860, .4)])),
("Sí, la misma cadena de tiras", lambda a, b: mascot_scene(a, b, 'LA MISMA', 'QUE LE GANA EN EE. UU.', 'shock')),
("Según Alze, su primer restaurante", lambda a, b: mexmap(a, b, pins=[('nuevo_leon', 'NUEVO LEÓN · 2027', '#ffcb2e')], hud=H(co='PRIMER TRIMESTRE 2027'))),
("La prensa de negocios lo resumió", lambda a, b: board(a, b, 'papel', '"¿TIEMBLAN KFC', 'Y POPEYES?"', [(250, 420, 420, 360, LOGO_KFC, .4), (1250, 420, 420, 360, LOGO_POP, .7)], [(HAND(960, 900, 'la prensa de negocios', 60), .9, 'pop')])),
("Según Alze, el pollo es el segmento", lambda a, b: datacard(a, b, 'MÉXICO · COMIDA RÁPIDA', '$3,500 M', 'DÓLARES · EL SEGMENTO MÁS GRANDE: EL POLLO', 'FUENTE: ALSEA', bigcol=LIMA)),
("Es decir, la misma historia", lambda a, b: closeup(a, b, 'street', 'focus', neural=True, hud=H(co='LA MISMA HISTORIA, AQUÍ'))),
("Un rival especializado", lambda a, b: stage_cards(a, b, ('EL RIVAL', '1 COSA', 'BIEN HECHA', 'g'), ('KFC', '¿AÚN', 'LA MEJOR OPCIÓN?', 'r'), 'EN MÉXICO', 'LO QUE VIENE', mascot=False)),
("Y si nos ves desde Puerto Rico", lambda a, b: prmap(a, b, hud=H(co='YA VIVISTE EL FINAL'))),
# ======================= CIERRE 16:52–18:36 =======================
("Entonces, ¿qué le pasó realmente", lambda a, b: mascot_scene(a, b, '¿QUÉ LE PASÓ', 'REALMENTE A KFC?', 'smug')),
("Fue grande gracias a una fórmula", RM('pollo_frito_plato_cinematico', 'mp4', 'Pollo frito en plato, toma cinematográfica con luz cálida.', 'fried chicken cinematic', P, IMP, CO('UNA FÓRMULA PERFECTA'))),
("Pero mientras crecía, dejó", lambda a, b: scene(a, b, 'highway', [COLONEL(900, 'angry', s=1.5)], hud=H(co='LO QUE EL CORONEL DEFENDÍA'))),
("Su fundador se quejó", lambda a, b: board(a, b, 'filme', 'NADIE', 'LO ESCUCHÓ', [(700, 320, 520, 560, SANDERS, .2)], [])),
("Y mientras tanto, otros se dedicaron", lambda a, b: neon(a, b, 'up', 'Una sola cosa,', 'muy bien hecha.', col2=TURQ)),
("Chick -fil -A se quedó con", lambda a, b: board(a, b, 'grid', 'CADA UNO, SU PEDAZO', '', [(140, 340, 380, 330, LOGO_CFA, .1), (560, 340, 380, 330, LOGO_POP, .6), (980, 340, 380, 330, LOGO_RC, 1.1), (1400, 340, 380, 330, LOGO_WS, 1.6)], [])),
("Y KFC quedó en medio", lambda a, b: scene(a, b, 'street_rent', [C(800, 'neutral', s=1.3)], hud=H(co='EN MEDIO'))),
("Con dueños que ya no pueden", lambda a, b: board(a, b, 'papel', 'Y KFC…', '', [], [(HAND(560, 450, 'red enorme, lenta ✗', 64), .2, 'pop'), (HAND(1360, 450, 'dueños sin dinero ✗', 64), .6, 'pop'), (HAND(560, 750, 'nuevo jefe ✗', 64), 1.0, 'pop'), (HAND(1360, 750, 'nuevo refresco ✗', 64), 1.4, 'pop')])),
("Para ser justos, KFC no está", lambda a, b: worldmap(a, b, hi=[('China', '#7a1022'), ('United Kingdom', '#7a1022'), ('Mexico', '#7a1022'), ('Japan', '#7a1022'), ('Australia', '#7a1022'), ('South Africa', '#7a1022'), ('India', '#7a1022'), ('Indonesia', '#7a1022'), ('Malaysia', '#7a1022'), ('Thailand', '#7a1022')], hud=H(c=('+30,000', 'RESTAURANTES EN EL MUNDO'), co='PARA SER JUSTOS'))),
("Y sus clientes la califican", lambda a, b: datacard(a, b, 'SUS CLIENTES', '80', 'LA CALIFICAN MEJOR QUE ANTES', 'FUENTE: ACSI 2026', bigcol=VERDE)),
("Pero eso es justo lo que hace", lambda a, b: closeup(a, b, 'street_rent', 'neutral', look=.5, hud=H(co='LO MÁS DOLOROSO'))),
("No perdió el mundo", lambda a, b: title_card(a, b, 'NO PERDIÓ\nEL MUNDO.', 'china')),
("Perdió su casa", lambda a, b: title_card(a, b, 'PERDIÓ\nSU CASA.', 'street_rent', flash=True)),
("Durante décadas, una cubeta roja", RM('cubeta_mesa_final', 'mp4', 'La cubeta en la mesa familiar otra vez, luz cálida, cámara que se aleja despacio.', 'fried chicken bucket family table warm light', P + ' · ' + PROP, IMP, CO('¿QUÉ VAMOS A CENAR HOY?'))),
("Esa cubeta sigue existiendo", lambda a, b: worldmap(a, b, pins=[('shanghai', 'SHANGHÁI', '#ffcb2e'), ('london', 'LONDRES', '#ffcb2e'), ('cdmx', 'CIUDAD DE MÉXICO', '#ffcb2e')])),
("Pero en el país donde nació", RM('calle_eeuu_restaurantes', 'mp4', 'Avenida en EE. UU. con muchos restaurantes de comida rápida, letreros encendidos al atardecer.', 'American fast food strip road signs sunset', P, IMP, LO('ESTADOS UNIDOS', 'MUCHAS OTRAS RESPUESTAS'))),
("Y para cada una de ellas", lambda a, b: board(a, b, 'mapa', 'ALGUIEN', 'LO HACE MEJOR', [(140, 360, 380, 330, SANDWICH, .1), (560, 360, 380, 330, LOGO_POP, .4), (980, 360, 380, 330, TIRAS, .7), (1400, 360, 380, 330, ALITAS, 1.0)], [])),
# ======================= PRÓXIMO VIDEO =======================
("Y en el próximo video", lambda a, b: mascot_scene(a, b, 'EN EL PRÓXIMO VIDEO', 'LA CADENA DE HAMBURGUESAS MÁS FAMOSA', 'smug')),
("La que te cobró 18 dólares", lambda a, b: film(a, b, '$18', 'POR UN COMBO', 'PRÓXIMO VIDEO', '¿ADIVINAS CUÁL?', flash=True)),
("Suscríbete para no perdértelo", withscreen(lambda a, b: closeup(a, b, 'counter', 'smile'), SUB(.1))),
("Yarlan Sanders conquistó", lambda a, b: board(a, b, 'filme', '11 HIERBAS', 'Y ESPECIAS', [(700, 320, 520, 560, SANDERS, .2)], [])),
("La receta secreta nunca", lambda a, b: neon(a, b, 'heart', 'La receta secreta:', 'no dejar de cuidarlo.', col2=LIMA)),
("porque ninguna marca", lambda a, b: title_card(a, b, 'NINGUNA MARCA ES\nDEMASIADO GRANDE…', 'street_plain')),
("para que algún día le toque", lambda a, b: title_card(a, b, 'YA LES TOCÓ.', 'street_rent', flash=True)),
]

# ---- más material real (meta del usuario: ~35 % del video) ----
REAL = {
"Según la firma de investigación": RM('gente_comiendo_pollo_restaurante', 'mp4', 'Gente comiendo pollo frito en un restaurante lleno (EE. UU.), ambiente animado.', 'people eating fried chicken restaurant busy', P, IMP, CT('+5.3 %', 'VENTAS DE POLLO EN EE. UU. · 2025', .3), CO('FUENTE: TECHNOMIC')),
"en una gasolinera": RM('sanders_cafe_foto', 'jpg', 'Foto del Sanders Café / Harland Sanders Café and Museum en Corbin, Kentucky (exterior).', 'Harland Sanders Cafe and Museum Corbin', WM, IMP, LO('CORBIN, KENTUCKY', 'UNA GASOLINERA JUNTO A LA CARRETERA'), ST('AQUÍ EMPEZÓ', 1450, 250, t_in=.6)),
"empezó a recorrer el país": RM('carretera_auto_antiguo', 'mp4', 'Auto antiguo (años 50) en una carretera rural de EE. UU., o carretera vacía al atardecer.', 'vintage car driving country road 1950s; empty american highway sunset', P, DES, LO('RECORRIENDO EL PAÍS', 'OFRECIENDO SU RECETA'), CO('AÑOS 50')),
"Durante décadas, esa cubeta": RM('familia_cubeta_vintage', 'jpg', 'Foto antigua (años 60–80) de una familia con la cubeta de pollo, o anuncio impreso de la época (no comercial de TV).', 'vintage family fried chicken bucket photo 1970s', WM + ' · archivo de dominio público', DES, T('¿QUÉ VAMOS A CENAR HOY?', 900, 90)),
"Si alguna vez sentiste": RM('cubeta_kfc_mesa_close', 'mp4', 'Cubeta de KFC en una mesa, cámara girando lento alrededor.', 'KFC bucket table rotating', PROP + ' · ' + P, IMP, SUB(1.5)),
"Y aún así, según el ranking": RM('chickfila_restaurante_interior', 'mp4', 'Chick-fil-A por dentro o su autoservicio lleno (2 clips de 5 s si se puede).', 'Chick-fil-A restaurant busy', PROP + ' · ' + P, IMP, CT('$23.9 MMD', 'CHICK-FIL-A · VENTAS EN EE. UU. 2025', .4), CO('FUENTE: QSR MAGAZINE')),
"Una firma de mercadotecnia": RM('redes_sociales_celular', 'mp4', 'Mano haciendo scroll en redes sociales en un celular (pantalla genérica, sin marcas reales legibles).', 'scrolling social media phone close up', P, IMP, T('$65 M', 520, 260), T('EN PUBLICIDAD GRATIS', 690, 70)),
"Hoy, Popeyes es la segunda": RM('popeyes_exterior', 'mp4', 'Fachada de un Popeyes (EE. UU. o México).', 'Popeyes restaurant exterior', P + ' · ' + PROP, IMP, CT('2°', 'CADENA DE POLLO EN EE. UU.', .3), ST('DELANTE DE KFC', 1450, 260, t_in=.8)),
"Con esa red vendió": RM('raising_canes_fila_autos', 'mp4', "Autoservicio de Raising Cane's con fila de autos.", "Raising Cane's drive thru line", P + ' · ' + PROP, IMP, CT('$5.4 MMD', "RAISING CANE'S · 2025 · +10 %", .3)),
"Aun así, vendió más de": RM('wingstop_exterior', 'mp4', 'Fachada de un Wingstop (EE. UU. o México).', 'Wingstop restaurant exterior', P + ' · ' + PROP, IMP, CT('+382', 'RESTAURANTES NUEVOS EN UN AÑO', .3), LO('WINGSTOP', '$5.3 MMD EN 2025')),
"Imagina las dos en la misma": RM('avenida_comida_rapida', 'mp4', 'Avenida con varios restaurantes de comida rápida y letreros (EE. UU.), autos pasando.', 'fast food restaurants avenue signs cars', P, IMP, LO('LA MISMA AVENIDA', 'DOS NEGOCIOS DISTINTOS')),
"Y cuando las ventas bajan": RM('caja_registradora_vacia', 'mp4', 'Caja registradora o terminal de pago sin clientes, restaurante vacío.', 'empty restaurant cash register no customers', P, DES, T('SIN DINERO', 540, 230)),
"Y según la prensa especializada": RM('kfc_cerrado_2', 'mp4', 'Otro KFC cerrado o abandonado (letrero quitado, ventanas tapadas).', 'abandoned KFC building; closed KFC', P + ' · ' + WM, IMP, CT('207', 'CIERRES MÁS · ENE 2025 → MAR 2026', .3)),
"empleados quedaron en el aire": RM('restaurante_vacio_sillas', 'mp4', 'Restaurante vacío con sillas sobre las mesas, luces bajas.', 'empty restaurant chairs on tables closed', P, IMP, CT('1,646', 'EMPLEADOS EN EL AIRE', .3), CO('UN JUEZ DECIDE')),
"Y hacia finales de 2025": RM('facturas_impagas', 'mp4', 'Pila de facturas/sobres sobre un escritorio, mano que los empuja a un lado.', 'unpaid bills pile desk', P, DES, ST('SIN PAGAR', 1450, 260, t_in=.4), CO('REGALÍAS')),
"En 2025 nombró un nuevo": RM('retrato_mezvinsky', 'jpg', 'Foto oficial de Scott Mezvinsky (director de KFC) de la sala de prensa de Yum!/KFC.', 'Scott Mezvinsky KFC CEO', KIT, IMP, LO('SCOTT MEZVINSKY', 'NUEVO DIRECTOR GENERAL · VENÍA DE TACO BELL')),
"Probó un restaurante aparte": RM('saucy_restaurante', 'jpg', 'Foto del restaurante Saucy de KFC (sala de prensa de KFC).', 'Saucy by KFC restaurant', KIT, IMP, LO('SAUCY', 'TIRAS CON MUCHAS SALSAS')),
"Lanzó combos baratos": RM('menu_kfc_combos', 'mp4', 'Menú iluminado de KFC con combos y precios (grabación propia en una sucursal).', 'KFC menu board combos', PROP, IMP, ST('COMBOS BARATOS', 1450, 260, t_in=.3), CO('RENOVACIÓN MUNDIAL')),
"Y desde hace un tiempo": RM('yum_brands_oficinas', 'jpg', 'Edificio corporativo de Yum! Brands (Louisville) o de KFC (Plano), foto de Wikimedia.', 'Yum Brands headquarters Louisville', WM, DES, LO('YUM! BRANDS', 'YA NI PUBLICA ESE DATO')),
"Y el problema de KFC ya no es": RM('kfc_comedor_vacio', 'mp4', 'Comedor de un KFC casi vacío (grabación propia o banco).', 'empty fast food dining room', PROP + ' · ' + P, IMP, T('LOS QUE YA NO ENTRAN', 540, 120)),
"Ojo, ahí no la ópera": RM('kfc_china_interior', 'mp4', 'KFC en China por dentro (mostrador, pantallas de pedido).', 'KFC China restaurant interior', P + ' · ' + WM, IMP, LO('YUM CHINA', 'EMPRESA INDEPENDIENTE · COTIZA APARTE')),
"Solo en esos tres meses": RM('china_ciudad_noche', 'mp4', 'Ciudad china de noche con mucho movimiento (Shanghái).', 'Shanghai street night timelapse', P, IMP, CT('+518', 'KFC NUEVOS EN TRES MESES', .3), CO('MÁS DE 5 POR DÍA')),
"Sí, la misma cadena de tiras": RM('caja_tiras_pollo', 'mp4', 'Caja de tiras de pollo con papas y salsa (genérica).', 'chicken tenders box fries sauce', P, IMP, T('LA MISMA', 540, 220)),
"La prensa de negocios lo resumió": RM('lectura_noticias_celular', 'mp4', 'Persona leyendo noticias de negocios en el celular o tablet (pantalla genérica, sin logos de medios).', 'reading business news phone', P, IMP, T('¿TIEMBLAN KFC Y POPEYES?', 540, 100)),
"Según Alze, su primer restaurante": RM('monterrey_ciudad', 'mp4', 'Monterrey, Nuevo León: vista de la ciudad con el Cerro de la Silla.', 'Monterrey Nuevo León ciudad drone', P + ' · ' + PROP, IMP, LO('NUEVO LEÓN', 'PRIMER TRIMESTRE DE 2027')),
"Es decir, la misma historia": RM('calle_mexico_comida_rapida', 'mp4', 'Calle o plaza comercial en México con restaurantes de comida rápida.', 'plaza comercial México comida rápida', PROP + ' · ' + P, IMP, CO('LA MISMA HISTORIA, AQUÍ')),
"Y si nos ves desde Puerto Rico": RM('puerto_rico_bandera', 'mp4', 'Bandera de Puerto Rico ondeando o costa de San Juan.', 'Puerto Rico flag waving', P, IMP, CO('YA VIVISTE EL FINAL')),
"Para ser justos, KFC no está": RM('kfc_internacional_calle', 'mp4', 'KFC en otra ciudad del mundo (Londres, Tokio, Shanghái), calle con gente.', 'KFC London street; KFC Tokyo', P + ' · ' + WM, IMP, CT('+30,000', 'RESTAURANTES EN EL MUNDO', .3), CO('PARA SER JUSTOS')),
"Yarlan Sanders conquistó": RM('estatua_coronel', 'jpg', 'Estatua o foto antigua del Coronel Sanders (Wikimedia, licencia libre).', 'Colonel Sanders statue; Harland Sanders photo', WM, IMP, T('11 HIERBAS Y ESPECIAS', 900, 100)),
}
S = [(ph, REAL.get(ph, fn)) for ph, fn in S]

END = 1116.3
def plan():
    out = []; last = 0
    for ph, fn in S:
        if isinstance(ph, (int, float)): t0 = float(ph)
        else: t0, _ = find(ph, max(0, last - 0.5))
        out.append((t0, ph, fn)); last = t0
    out.sort(key=lambda e: e[0])
    return out
def build():
    entries = plan(); shots = []; n = 0
    global MATERIAL; MATERIAL = []
    for i, (t0, ph, fn) in enumerate(entries):
        t1 = entries[i + 1][0] if i + 1 < len(entries) else END
        if i == 0: t0 = 0.0
        t0, t1 = round(t0, 3), round(t1, 3)
        if hasattr(fn, 'spec'):
            n += 1; num = f'{n:02d}'
            sh = fn(t0, t1, num); sp = fn.spec
            MATERIAL.append(dict(num=num, fname=f'{num}_{sp["key"]}.{sp["ext"]}', t0=t0, dur=t1 - t0, phrase=ph, **sp))
        else:
            sh = fn(t0, t1)
        sh.name = sh.name or str(ph); sh.anchor = ph
        shots.append(sh)
    apply_mg(shots)
    return shots

def apply_mg(shots):
    """Motion graphics: transiciones animadas, números que cuentan y pulsos (sin subtítulos: el usuario no los quiere)."""
    import json as _j, mg
    k = 0
    for sh in shots:
        real = getattr(sh, 'real', None); kind = getattr(sh, 'kind', '')
        # transiciones en casi todos los cortes (rotan para no repetir patrón)
        if not real:
            fn = mg.TRANS2[k % len(mg.TRANS2)]
            tr = Fn(lambda fr, lt, d, fn=fn: fn(fr, lt), world=False); tr.trans = fn.__name__; sh.screen.append(tr)
        # primer plano de la mascota/personaje: palabra que entra volando (en lugar del texto chico de esquina)
        h0 = sh.hud or {}
        if kind == 'closeup' and 'corner' in h0 and 'title' not in h0:
            w = h0['corner'][0]; sz = int(min(104, 720 / (max(1, len(w)) * .44)))
            sh.screen.append(mg.FlyWord(w, t_in=.3, y=330, side='left' if k % 2 == 0 else 'right', size=sz))
            del h0['corner']
        k += 1
        # contadores del HUD que cuentan desde 0
        h = sh.hud or {}
        for key in ('counter', 'counter2'):
            if key in h and isinstance(h[key][0], str) and mg.NUM_RE.match(h[key][0]):
                big, cap, t_, *rest = h[key]
                h[key] = (lambda lt, big=big, t_=t_: mg.roll_text(big, min(1, max(0, (lt - t_) / .9))), cap, t_, *rest)
        if kind == 'datacard':
            sh.screen.insert(0, mg.Pulse(960, 470, r0=230, t_in=.4))

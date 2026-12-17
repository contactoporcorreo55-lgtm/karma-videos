# Plan de planos — Ils l'ont cherché · Dacia (18-dic-2026) — versión 2 del formato
# Reglas nuevas del usuario: 60 % Claude / 40 % editor; ningún plano vacío (varias capas por plano); marca permanente;
# motion graphics en todo el video y aún más en los primeros segundos; tomas del editor SIEMPRE a pantalla completa
# (sin recuadros dentro de fondos que se mueven); una sola pista de overlays.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import anchors
from anchors import find, END
sys.path.insert(0, os.path.join(HERE, '..', '..', 'motor', 'produccion'))
from fr_helpers import *
from kit_fr import BrandFrame, Stinger, CHAPTERS

PX = 'Pexels / Pixabay / Mixkit (licencia libre, sin logos de TV)'
GR = 'Grabar uno mismo'
PR = 'Sala de prensa Dacia / Renault Group media (fotos y videos oficiales de prensa, no anuncios)'
WK = 'Wikimedia Commons (licencia CC / dominio público)'
def R(num, fname, desc, buscar, ref, ov, encima, extra='', prio='imprescindible'):
    return RM(num, fname, desc, buscar, ref, prio, ov=ov, encima=encima, extra=extra)
def CH(t0_cap): return t0_cap  # marcador de capítulo (ver CHAP_AT)
def EUM(**k): return lambda a, b: eumap(a, b, **k)
def BIGC(car_kind, col, tag, price, sub, title='', flip=False):
    """auto ilustrado bajo reflector + etiqueta de precio que cae + título cinético"""
    return hero(car(960, 700, 1.7, car_kind, col, flip=flip), title, sub, LIMON,
                extra=[lambda: Stamp(price, 1500, 330, LIMON, .9, -8, 100), lambda: Shake(.95, .2, 8), lambda: TagIn(tag, .15, col if col != '#dce6ff' else AZUL)])
def VS(l, r, title, lcol=AZUL, rcol=FRAMB):
    """comparación lado a lado con dos autos y sus fichas"""
    def f(t0, t1):
        lays = [Hero(car(520, 640, 1.05, l[0], lcol), .2), Hero(car(1400, 640, 1.05, r[0], rcol, flip=True), .5)]
        sh = Shot(t0, t1, bgplate('grid'), [Rays(960, 560, AZUL, 0, alpha=.12, world=True)] + lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), name='vs'); sh.kind = 'board'; sh.nosplit = True
        sh.screen += [KText(title, 130, 96, '#ffffff', .05, .1, glow=5),
                      KText(l[1], 820, 64, '#8fb0ff', .5, .06, x=520), KText(l[2], 900, 80, LIMON, .7, .06, x=520),
                      KText(r[1], 820, 64, '#ff8fb6', .9, .06, x=1400), KText(r[2], 900, 80, LIMON, 1.1, .06, x=1400),
                      KText('VS', 560, 150, '#ffffff', .3, .1, style='pop'), Burst(960, 560, FRAMB, .35, 180)]
        return sh
    return f
def montage(title, items, bg='noir'):
    """varias tarjetas que entran en secuencia (personas/perfiles/íconos) sobre fondo de marca"""
    def f(t0, t1):
        n = len(items); dur = t1 - t0; step = min(.9, max(.35, (dur - .8) / n)); scr = [KText(title, 150, 100, '#ffffff', .05, .1, glow=5)]
        lays = []
        for i, (svg, lab) in enumerate(items):
            x = 960 + (i - (n - 1) / 2) * min(560, 1640 / n); ti = .35 + i * step
            lays.append(Hero(svg(x) if callable(svg) else svg, ti)); scr += [KText(lab, 860, 40, LIMON, ti + .1, .04, font='sgb', x=x, shadow=6), Burst(x, 560, AZUL, ti, 120)]
        sh = Shot(t0, t1, plate_tex(bg) if bg in ('noir', 'papel', 'grille', 'mapa') else bgplate(bg), [Rays(960, 600, AZUL, 0, alpha=.14, world=True)] + lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), name='montage'); sh.kind = 'board'; sh.nosplit = True
        sh.screen += scr
        return sh
    return f
def person_svg(x, shirt, s=1.0, extra=''):
    return person(x, 760, 1.5 * s, shirt, face='neutral', arm='down')

# capítulos: (ancla del primer plano del capítulo, índice en CHAPTERS)
CHAP_AT = [("Vendredi neuf octobre", 0), ("Erreur numéro un", 1), ("Erreur numéro deux", 2), ("Erreur numéro trois", 3), ("C'est là que le karma commence", 4), ("Il faut être juste avec Dacia", 5)]

SHOTS = [
# ===================== GANCHO TRÁILER (0:00–0:45): cortes de 1–2 s, cifras, sellos, real/2D alternados
("Vendredi neuf octobre deux mille vingt-six", add(sc('usine'), lambda: Countdown(3, .22), lambda: KText('VENDREDI 9 OCTOBRE 2026', 960, 120, '#ffffff', .7, .09, hl=(3,), glow=5, underline=True), lambda: TagIn('MIOVENI · ROUMANIE', .8, FRAMB))),
("Mioveni, en Roumanie", EUM(hl=[('642', '#ff3d7f', .1)], pins=[('mioveni', 'MIOVENI', '#ff3d7f', .3)], label='ROUMANIE')),
("Dans l'usine historique de Dacia", R('01', '01_usine_mioveni_chaine.mp4', 'Línea de montaje de autos (Dacia/Renault si hay material de prensa; si no, fábrica de autos genérica): robots, carrocerías avanzando. Toma lenta.', 'usine Dacia Mioveni chaîne montage, car factory assembly line robots', PR + ' / ' + PX,
    lambda: [T('L\'USINE HISTORIQUE', 540, 150), ST('DEPUIS 1968', 1460, 250, bg=LIMON), LW('MIOVENI · ROUMANIE', 'L\'USINE DE DACIA')], 'Título cinético «L\'USINE HISTORIQUE», sticker «DEPUIS 1968», rótulo inferior MIOVENI.', 'Zoom lento hacia adentro; sonido ambiente de fábrica bajo.')),
("les chaînes s'arrêtent", add(sc('usine_stop'), lambda: Stamp('À L\'ARRÊT', 1450, 820, FRAMB, .3, -8, 100), lambda: Shake(.35, .25, 12), lambda: LightLeak(0, .8, FRAMB, .4))),
("Pas à cause d'une panne", R('02', '02_ouvrier_attente_usine.mp4', 'Obrero de fábrica parado, brazos cruzados o mirando una línea detenida (de espaldas o sin rostro reconocible).', 'ouvrier usine attente ligne arrêtée, factory worker waiting idle', PX,
    lambda: [T('PAS UNE PANNE', 400, 170), T('PAS UNE GRÈVE', 640, 170, t_in=.9), IC('x', 1650, 260, .4)], '«PAS UNE PANNE» y «PAS UNE GRÈVE» que entran uno tras otro + ícono ✕.')),
("Pas à cause d'une grève", add(sc('usine_stop'), lambda: Stamp('PAS UNE GRÈVE', 960, 420, FRAMB, .1, -6, 130), lambda: Shake(.15, .2, 10), lambda: Hero('<g transform="translate(1480,700)"><circle r="90" fill="#0c1440" stroke="#ff3d7f" stroke-width="10"/><path d="M-40,-40 L40,40 M40,-40 L-40,40" stroke="#ff3d7f" stroke-width="16" stroke-linecap="round"/></g>', .3))),
("Elles s'arrêtent parce qu'il n'y a pas assez de commandes", bignum('COMMANDES', 'PAS ASSEZ POUR FAIRE TOURNER L\'USINE', col=FRAMB, leak=FRAMB, extra=[lambda: DrawLine([(560, 640), (1360, 640)], FRAMB, .5, .4, 10, arrow=True)])),
("Trois semaines plus tard, en France", lambda a, b: frmap(a, b, label='FRANCE', flash=True, hud={'corner': ('OCTOBRE 2026', 0)})),
('le verdict tombe', R('41', '41_voitures_neuves_parking.mp4', 'Parking de autos nuevos esperando entrega (stock), plano aéreo o travelling.', 'parking voitures neuves stock, new cars lot aerial', PX, lambda: [T('LE VERDICT', 540, 220), ST('OCTOBRE 2026', 1460, 250, bg=LIMON)], '«LE VERDICT» + sticker OCTOBRE 2026.', '')),
("Le marché automobile progresse de sept pour cent", bignum('+7 %', 'LE MARCHÉ AUTOMOBILE FRANÇAIS · OCTOBRE 2026', col=VERDE, extra=[lambda: TagIn('LE MARCHÉ', .1, VERDE)])),
("Et Dacia, elle, s'effondre de presque vingt-quatre pour cent", bignum('−23,8 %', 'DACIA EN FRANCE · OCTOBRE 2026 · SELON ECONOMIE MATIN', col=FRAMB, scrib=True, extra=[lambda: Shake(1.0, .3, 14), lambda: TagIn('DACIA', .1, FRAMB)])),
("La marque qui vendait la voiture neuve la moins chère d'Europe", R('03', '03_dacia_sandero_exterieur.mp4', 'Dacia Sandero (o Logan) estacionada o circulando en una calle francesa, de día. Puede ser foto de prensa oficial con zoom lento.', 'Dacia Sandero rue France, Dacia Logan photo presse', PR + ' / ' + GR,
    lambda: [T('LA MOINS CHÈRE D\'EUROPE', 540, 140), ST('NEUVE', 1460, 250, bg=VERDE, col='#04050d'), Arc(1460, 250, 120, VERDE, .3, .8)], 'Título «LA MOINS CHÈRE D\'EUROPE», sticker «NEUVE» con arco que gira.')),
("n'arrive plus à vendre ses voitures", add(sc('concession_vide'), lambda: KText('PLUS PERSONNE N\'ACHÈTE', 300, 120, '#ffffff', .1, .1, hl=(1,), box=True), lambda: Particles(16, 'dot', HIELO))),
("Et ses clients partent chez des constructeurs dont personne ne connaissait le nom", R('04', '04_concession_marques_chinoises.mp4', 'Concesionario o exposición de marcas chinas (BYD, MG, Omoda, Leapmotor) en Europa: fachada, logo en el edificio o autos en exhibición.', 'concession BYD France, MG Motor showroom Europe, Omoda concession', PX + ' / ' + GR,
    lambda: [T('DES NOMS INCONNUS', 540, 150), ST('IL Y A 5 ANS', 1460, 250, bg=FRAMB, col='#ffffff'), ST('BYD · MG · OMODA', 480, 860, bg=LIMON, rot=4)], '«DES NOMS INCONNUS», stickers «IL Y A 5 ANS» y «BYD · MG · OMODA».', 'Si consigues 3 fachadas distintas, móntalas en cortes de 1 s.')),
("Aujourd'hui, on vous raconte comment", mascot_stage('TROP CHÈRE', 'LA MARQUE QUI HUMILIAIT LES AUTRES', 'smug', screen=[lambda: Burst(960, 205, FRAMB, .3, 260)])),
("Et pourquoi le karma la rattrape enfin", bignum('KARMA', 'ET POURQUOI IL LA RATTRAPE ENFIN', col='#ffffff', leak=FRAMB)),
("Restez jusqu'à la fin", add(wb('noir'), lambda: KText('UN SEUL CHIFFRE', 330, 150, '#ffffff', .1, .1, hl=(2,), box=True), lambda: Counter('?? ??? €', 960, 600, 240, LIMON, .6, .5), lambda: Arc(960, 600, 330, LIMON, .5, 1.0), lambda: TagIn('À LA FIN DE LA VIDÉO', .2, LIMON))),
("Le prix moyen d'une Dacia aujourd'hui", BIGC('hatch', AZUL, 'PRIX MOYEN · 2026', '?', 'ET VOUS COMPRENDREZ TOUT', 'LE PRIX MOYEN D\'UNE DACIA')),
("Mais pour mesurer la chute", ttl('CE QUE DACIA VOUS AVAIT PROMIS', 'concession')),
# ===================== HISTORIA
("Mille neuf cent quatre-vingt-dix-sept. Moscou", add(sc('concession_vide'), lambda: Hero(car(560, 760, .9, 'sedan', VERDE, tag='LADA'), .2), lambda: Hero(car(1360, 760, .9, 'sedan', FRAMB, flip=True, tag='RENAULT'), .5), lambda: KText('MOSCOU · 1997', 260, 140, '#ffffff', .1, .1, hl=(1,), box=True), lambda: TagIn('ARCHIVES', .1, LIMON))),
("Le patron de Renault, Louis Schweitzer, visite des concessions", R('05', '05_louis_schweitzer_archive.jpg', 'Foto de archivo de Louis Schweitzer (presidente de Renault 1992-2005), de prensa o Wikimedia, con zoom lento.', 'Louis Schweitzer Renault PDG photo', WK + ' / ' + PR,
    lambda: [LW('LOUIS SCHWEITZER', 'PATRON DE RENAULT · 1997'), ST('MOSCOU', 1460, 250, bg=LIMON)], 'Rótulo inferior con nombre y cargo + sticker MOSCOU.')),
("Il remarque une chose qui l'obsède", R('42', '42_moscou_annees_90_lada.jpg', 'Foto de archivo de calles de Moscú en los 90 con autos Lada (Wikimedia).', 'Moscou années 90 Lada rue photo archive', WK, lambda: [T('UNE CHOSE L\'OBSÈDE', 540, 160), ST('LADA', 1460, 250, bg=LIMON)], "«UNE CHOSE L'OBSÈDE» + sticker LADA.", 'Filtro de archivo (grano, color lavado).')),
("Les vieilles Lada à environ six mille euros", VS(('sedan', 'LADA', '≈ 6 000 €'), ('sedan', 'RENAULT', '12 000 €'), 'MOSCOU · 1997', lcol=VERDE, rcol=FRAMB)),
("Les Renault à douze mille euros, elles, restent dans les vitrines", R('90', '90_showroom_voitures_neuves.mp4', 'Exposición de autos nuevos brillantes en un showroom vacío, sin clientes (stock).', 'showroom voitures neuves vide, empty car showroom', PX, lambda: [Stamp('INVENDUES', 1450, 340, FRAMB, .5, -8, 90), TagIn('RENAULT · 12 000 €', .1, FRAMB)], 'Sello INVENDUES + etiqueta RENAULT · 12 000 €.', 'Travelling lento entre los autos.')),
("Schweitzer en tire une conclusion simple", nn('scale', '« Une bonne voiture', 'à 6 000 € »', col2=LIMON)),
('Il racontera plus tard', R('76', '76_voiture_ancienne_garage.mp4', 'Auto viejo y sencillo de los 90 en un garaje o calle de Europa del Este (stock).', "vieille voiture années 90 Europe de l'Est rue", PX + ' / ' + WK, lambda: [T('« INACCEPTABLE »', 540, 200, LIMON, glow=8), LW('LOUIS SCHWEITZER', 'SELON SES PROPRES MOTS')], 'Cita «INACCEPTABLE» + rótulo.', '')),
("Deux ans plus tard, en mille neuf cent quatre-vingt-dix-neuf, Renault rachète", add(EUM(hl=[('642', '#4f7dff', .2)], pins=[('bucarest', 'DACIA · 1999', '#4f7dff', .4)], routes=[('paris', 'bucarest', '#ffe14d', .6)], label='RENAULT RACHÈTE DACIA'), lambda: Stamp('RACHETÉ', 1400, 860, LIMON, 1.3, -6, 80))),
("Et lui confie une mission qui paraît folle", seqgrid('LA MISSION', [(lambda x: car(x, 540, .85, 'sedan', AZUL), 'NEUVE'), (lambda x: '<g transform="translate(XX,470)" fill="none" stroke="#ffe14d" stroke-width="14"><path d="M-60,0 L-20,40 L60,-50"/></g>'.replace('XX', str(x)), 'FIABLE'), (lambda x: moneybag(x, 470, .9), '5 000 €')])),
("En juin deux mille quatre, la Logan est présentée à la presse", R('06', '06_logan_2004_presentation.jpg', 'Foto de prensa de la Dacia Logan original (2004), de preferencia la presentación o el modelo de esa época.', 'Dacia Logan 2004 présentation presse, Dacia Logan first generation', PR + ' / ' + WK,
    lambda: [LW('DACIA LOGAN', 'JUIN 2004 · TECHNOCENTRE RENAULT'), ST('« LA VOITURE À 5 000 € »', 1300, 250, bg=LIMON)], 'Rótulo «DACIA LOGAN · JUIN 2004» + sticker «LA VOITURE À 5 000 €».', 'Ken Burns de izquierda a derecha.')),
("Tout le monde l'appelle déjà la voiture à cinq mille euros", BIGC('sedan', AZUL, 'DACIA LOGAN', '5 000 €', 'TOUT LE MONDE L\'APPELLE DÉJÀ COMME ÇA', '« LA VOITURE À 5 000 € »')),
("Elle est pensée pour la Roumanie, la Russie, le Maroc", montage('PENSÉE POUR…', [(lambda x: car(x, 640, 1.0, 'sedan', AZUL, tag='ROUMANIE'), ''), (lambda x: car(x, 640, 1.0, 'sedan', VIOLETA, tag='RUSSIE'), ''), (lambda x: car(x, 640, 1.0, 'sedan', CIAN, tag='MAROC'), '')], bg='noir')),
("Et déjà, un premier détail aurait dû alerter", BIGC('sedan', AZUL, 'LOGAN · ROUMANIE', '6 280 €', 'SELON MOTOR1 · PAS 5 000 €', 'LE PREMIER DÉTAIL')),
('En Roumanie, la Logan démarre', R('43', '43_logan_roumanie_rue.jpg', 'Dacia Logan de primera generación en una calle de Rumania o Marruecos (taxi o particular), foto o video.', 'Dacia Logan Roumanie rue, Dacia Logan taxi Maroc', WK + ' / ' + PX, lambda: [T('6 280 € EN ROUMANIE', 540, 140, LIMON, glow=6), ST('SELON MOTOR1', 1460, 250, bg=AZUL, col='#ffffff')], '«6 280 € EN ROUMANIE» + sticker de fuente.', '')),
("Ce n'est pas grave", bignum('260 000', 'LOGAN VENDUES ENTRE 2004 ET 2006', col=VERDE, extra=[lambda: TagIn('DEUX FOIS MOINS CHÈRE', .1, VERDE)])),
('Et entre septembre deux mille quatre et mai deux mille six', R('44', '44_logan_flotte_taxis.mp4', 'Varias Logan juntas (flota de taxis, estacionamiento, calle) — material de archivo o stock.', 'Dacia Logan taxis flotte, Dacia Logan parking', PX + ' / ' + WK, lambda: [T('260 000 VENDUES', 540, 200, VERDE, glow=8), ST('2004 → 2006', 1460, 250, bg=VERDE, col='#04050d')], '«260 000 VENDUES» + sticker 2004 → 2006.', '')),
("Puis, en juin deux mille cinq, elle arrive en France", add(lambda a, b: frmap(a, b, label='', pins=[('paris', 'JUIN 2005', '#ffe14d', .3)]), lambda: Hero(car(560, 760, .8, 'sedan', AZUL), .5), lambda: Stamp('7 500 €', 620, 470, LIMON, .9, -6, 90))),
("Une berline neuve, garantie, pour le prix d'une citadine d'occasion", R('07', '07_logan_route_france.mp4', 'Dacia Logan (cualquier generación) circulando en carretera francesa; si no hay, foto de prensa con zoom.', 'Dacia Logan route, Dacia Logan photo presse', PR + ' / ' + PX,
    lambda: [T('NEUVE = PRIX D\'OCCASION', 540, 130), ST('GARANTIE', 1460, 250, bg=VERDE, col='#04050d')], '«NEUVE = PRIX D\'OCCASION» + sticker «GARANTIE».')),
("Les journalistes ricanent", stamp_paper('« UNE VOITURE SANS CHARME »', car(760, 640, 1.2, 'sedan', '#8fb0ff'), 'PERSONNE N\'Y CROIT', 'Plastique dur, voiture roumaine…')),
('avec un tableau de bord en plastique dur', R('45', '45_tableau_bord_plastique.mp4', 'Primer plano de un tablero simple de plástico duro de auto económico (Logan antiguo si es posible).', 'tableau de bord Dacia Logan plastique, cheap car dashboard close up', GR + ' / ' + PX, lambda: [T('PLASTIQUE DUR', 540, 220), IC('x', 1640, 260, .4)], '«PLASTIQUE DUR» + ícono ✕.', '')),
("Et pourtant, la France craque", montage('LA FRANCE CRAQUE', [(lambda x: car(x, 640, .8, 'hatch', AZUL), 'LE JEUNE'), (lambda x: car(x, 640, .8, 'sedan', VERDE), 'LE RETRAITÉ'), (lambda x: car(x, 640, .8, 'suv', VIOLETA), 'LA FAMILLE'), (lambda x: car(x, 640, .8, 'sedan', '#dce6ff'), 'LE VTC')], bg='noir')),
('Le retraité qui refuse', R('85', '85_retraite_concession.mp4', 'Hombre o pareja jubilada mirando un auto en un concesionario (stock, de lado o de espaldas).', 'retraité achète voiture concession, senior couple car dealership', PX, lambda: [T('LE RETRAITÉ', 540, 200), ST('PAS DE BARATIN', 1440, 250, bg=LIMON)], '«LE RETRAITÉ» + sticker PAS DE BARATIN.', '')),
("La famille qui a besoin d'un grand coffre", R('66', '66_famille_coffre_voiture.mp4', 'Familia cargando la cajuela de un auto (vacaciones, compras), stock.', 'famille charge coffre voiture vacances', PX, lambda: [T('UN GRAND COFFRE', 400, 150), T('PAS UN LOGO', 640, 150, LIMON, t_in=.8, glow=6)], '«UN GRAND COFFRE» + «PAS UN LOGO».', '')),
("Le chauffeur VTC. L'artisan", R('46', '46_chauffeur_vtc_artisan.mp4', 'Chofer VTC al volante (de espaldas) y/o furgoneta de artesano; dos cortes de 2 s.', 'chauffeur VTC voiture, artisan camionnette travail', PX, lambda: [ST('LE VTC', 480, 260, bg=AZUL, col='#ffffff', t_in=.1), ST('L\'ARTISAN', 1440, 260, bg=AZUL, col='#ffffff', t_in=.9)], "Stickers LE VTC y L'ARTISAN.", '')),
("En deux mille huit arrive la Sandero", R('08', '08_sandero_premiere_generation.jpg', 'Foto de prensa de la primera Dacia Sandero (2008).', 'Dacia Sandero 2008 première génération photo presse', PR + ' / ' + WK,
    lambda: [LW('DACIA SANDERO', '2008'), ST('NOUVELLE', 1460, 250, bg=LIMON)], 'Rótulo «DACIA SANDERO · 2008».')),
("Et cette année, Dacia a livré la millionième Sandero", bignum('1 000 000', 'DE SANDERO LIVRÉES EN FRANCE · SELON L\'ARGUS', col=LIMON, extra=[lambda: Particles(30, 'dot', LIMON, .3, speed=-90)])),
("Et regardez qui achète", bignum('3 / 4', 'DES CLIENTS DACIA SONT DES PARTICULIERS · AUTO INFOS', col=AZUL)),
("Des gens qui paient avec leur propre argent", R('09', '09_famille_achat_voiture.mp4', 'Familia o pareja mirando un auto en un concesionario o firmando papeles (stock).', 'famille achète voiture concession, couple car dealership', PX,
    lambda: [T('LEUR PROPRE ARGENT', 540, 150), ST('+20 ANS', 1460, 250, bg=AZUL, col='#ffffff')], '«LEUR PROPRE ARGENT» + sticker «+20 ANS» (más edad que los conductores de autos de empresa).')),
("Et ils ont en moyenne une vingtaine d'années de plus", bignum('+20 ANS', 'DE PLUS QUE LES CONDUCTEURS DE VOITURES DE SOCIÉTÉ', col=AZUL)),
("Ce sont des clients qui comptent", montage('DES CLIENTS QUI…', [(lambda x: moneybag(x, 520, 1.0), 'COMPTENT'), (lambda x: '<g transform="translate(XX,520)"><path d="M0,60 L-80,-20 Q-110,-70 -60,-90 Q-20,-100 0,-60 Q20,-100 60,-90 Q110,-70 80,-20Z" fill="#ff3d7f"/></g>'.replace('XX', str(x)), 'FIDÈLES'), (lambda x: '<g transform="translate(XX,520)"><circle r="90" fill="none" stroke="#ffe14d" stroke-width="14"/><path d="M0,-50 V10 L40,40" stroke="#ffe14d" stroke-width="14" fill="none"/></g>'.replace('XX', str(x)), 'N\'OUBLIENT PAS')])),
("Le message de Dacia était limpide", stamp_paper('LA PROMESSE DACIA', '<g transform="translate(760,620)"><rect x="-300" y="-200" width="600" height="400" fill="#fbfaf5" stroke="#0c1440" stroke-width="6"/>' + LG(0, -80, 'PAS DE FRIME', 90, '#0c1440') + LG(0, 30, 'PAS DE LOGO', 90, '#0c1440') + LG(0, 140, "L'ESSENTIEL", 90, FRAMB) + '</g>', 'MEILLEUR PRIX')),
('On ne vous fait pas payer le logo', R('47', '47_calandre_logo_dacia_ancien.mp4', 'Primer plano del logo ANTIGUO de Dacia (escudo azul) en la parrilla de una Logan/Sandero de 2008-2020.', 'ancien logo Dacia calandre gros plan', GR + ' / ' + PX, lambda: [T('PAS LE LOGO', 540, 220), ST('L\'ESSENTIEL', 1460, 250, bg=VERDE, col='#04050d', t_in=.8)], "«PAS LE LOGO» + sticker L'ESSENTIEL.", '')),
("Si vous trouvez, vous aussi, que les voitures neuves sont devenues inabordables", mascot_stage('ABONNEZ-VOUS', 'UNE MARQUE PASSE À LA CAISSE CHAQUE SEMAINE', 'smug', screen=[lambda: btn('sub', .5), lambda: Rays(960, 560, FRAMB, 0, alpha=.15)])),
("Et retenez bien la promesse de Dacia", add(seqgrid('ELLE VA LA TRAHIR', [(lambda x: '<g transform="translate(XX,470)">'.replace('XX', str(x)) + LG(0, 60, '1', 220, FRAMB) + '</g>', 'ERREUR 1'), (lambda x: '<g transform="translate(XX,470)">'.replace('XX', str(x)) + LG(0, 60, '2', 220, FRAMB) + '</g>', 'ERREUR 2'), (lambda x: '<g transform="translate(XX,470)">'.replace('XX', str(x)) + LG(0, 60, '3', 220, FRAMB) + '</g>', 'ERREUR 3')]))),
# ===================== ERREUR 1 — cuadrícula synthwave
("Erreur numéro un : oublier pourquoi on l'achetait", add(lambda a, b: Shot(a, b, bgplate('grid'), [Rays(960, 540, FRAMB, 0, alpha=.18, world=True)], cam=(1.0, 1.08, (.5, .5), (.5, .5)), flash=True, name='ch1'), lambda: Wipe(), lambda: KText('ERREUR Nº 1', 400, 200, '#ffffff', .2, .1, hl=(1,), glow=6, style='pop'), lambda: KText('OUBLIER POURQUOI ON L\'ACHETAIT', 640, 80, LIMON, .8, .07), lambda: Burst(960, 400, FRAMB, .3, 360), lambda: Shake(.3, .2, 10))),
("Fin deux mille vingt, la troisième génération de Sandero arrive", R('10', '10_sandero_3_presse.mp4', 'Sandero de tercera generación (2020-2022) — video o fotos de prensa oficiales (no anuncio).', 'Dacia Sandero 2021 troisième génération presse', PR,
    lambda: [LW('SANDERO III', 'FIN 2020'), ST('3ᵉ GÉNÉRATION', 1460, 250, bg=AZUL, col='#ffffff')], 'Rótulo «SANDERO III · FIN 2020».')),
("Au printemps suivant, son prix d'entrée en France", BIGC('hatch', AZUL, 'SANDERO · 2021', '8 890 €', 'PRIX D\'ENTRÉE EN FRANCE · SELON CARADISIAC', 'MOINS DE 9 000 €')),
('Moins de neuf mille euros pour une voiture neuve', R('48', '48_sandero_2021_presse.mp4', 'Sandero 2021 en video/fotos de prensa (exterior en movimiento).', 'Dacia Sandero 2021 presse vidéo', PR, lambda: [T('IMBATTABLE', 540, 240, VERDE, glow=8), ST('MOINS DE 9 000 €', 1440, 250, bg=VERDE, col='#04050d')], '«IMBATTABLE» + sticker.', '')),
("Mais à Paris, au siège de Renault, une autre idée s'impose", R('11', '11_siege_renault_boulogne.jpg', 'Exterior de la sede de Renault (Boulogne-Billancourt) — foto de prensa o Wikimedia, con zoom lento.', 'siège Renault Boulogne-Billancourt photo', WK + ' / ' + PR,
    lambda: [LW('SIÈGE DE RENAULT', 'BOULOGNE-BILLANCOURT'), T('LA MONTÉE EN GAMME', 540, 150, LIMON, t_in=.8, glow=6)], 'Rótulo del siège + título «LA MONTÉE EN GAMME» que entra después.')),
("Voulue par le directeur général de l'époque, Luca de Méo", R('12', '12_luca_de_meo_photo.jpg', 'Foto oficial de prensa de Luca de Meo (ex director general de Renault).', 'Luca de Meo Renault photo officielle', PR + ' / ' + WK,
    lambda: [LW('LUCA DE MEO', 'DIRECTEUR GÉNÉRAL DE RENAULT · SELON AUTO INFOS')], 'Rótulo con nombre, cargo y fuente.')),
("Plus d'écrans. Plus d'équipements", seqgrid('LA MONTÉE EN GAMME', [(lambda x: '<g transform="translate(XX,470)"><rect x="-90" y="-60" width="180" height="120" rx="12" fill="#0c1440" stroke="#3de0ff" stroke-width="8"/></g>'.replace('XX', str(x)), 'ÉCRANS'), (lambda x: car(x, 540, .8, 'suv', VIOLETA), 'SUV'), (lambda x: '<g transform="translate(XX,470)">'.replace('XX', str(x)) + LG(0, 40, 'LOGO', 110, LIMON) + '</g>', 'NOUVEAU LOGO'), (lambda x: '<g transform="translate(XX,470)"><path d="M0,-80 L22,-25 L80,-25 L33,10 L50,70 L0,35 L-50,70 L-33,10 L-80,-25 L-22,-25Z" fill="#ffe14d"/></g>'.replace('XX', str(x)), 'CHIC')])),
("Dacia ne veut plus seulement être la voiture pas chère", R('13', '13_nouveau_logo_dacia.mp4', 'Nuevo logo de Dacia (2021) en un concesionario o en la parrilla de un auto, plano cerrado.', 'nouveau logo Dacia 2021 calandre, Dacia new logo dealership', PR + ' / ' + GR,
    lambda: [T('ELLE VEUT ÊTRE DÉSIRABLE', 540, 130), ST('NOUVEAU LOGO', 1460, 250, bg=LIMON)], '«ELLE VEUT ÊTRE DÉSIRABLE» + sticker «NOUVEAU LOGO».')),
("Et la facture suit", add(VS(('hatch', '2021', '8 890 €'), ('hatch', 'DÉBUT 2026', '13 290 €'), 'LA FACTURE SUIT'), lambda: DrawLine([(700, 900), (1220, 900)], FRAMB, 1.3, .4, 8, arrow=True))),
("Puis le petit moteur d'entrée de gamme disparaît", bignum('+700 €', 'DE PLUS QUAND LE PETIT MOTEUR DISPARAÎT · ACTU AUTOMOBILE', col=FRAMB)),
("Plus de cinq mille euros de hausse en cinq ans", add(bignum('+5 000 €', 'EN CINQ ANS · SUR LA VOITURE DONT LE SEUL ARGUMENT ÉTAIT LE PRIX', col=FRAMB, scrib=True), lambda: Shake(1.1, .3, 12))),
("Et ce n'est pas qu'une impression", R('14', '14_sandero_concession_prix.mp4', 'Sandero actual en un concesionario con su etiqueta/pantalla de precio visible (grabar uno mismo si es posible).', 'Dacia Sandero 2026 concession prix, étiquette prix voiture', GR + ' / ' + PX,
    lambda: [T('PAS QU\'UNE IMPRESSION', 540, 140), ST('AAA DATA', 1460, 250, bg=AZUL, col='#ffffff')], '«PAS QU\'UNE IMPRESSION» + sticker de fuente «AAA DATA».')),
("le prix moyen payé pour une Sandero a augmenté de cinquante pour cent", lambda a, b: bars(a, b, 'HAUSSE DU PRIX MOYEN PAYÉ · 2010 → 2026', [('SANDERO', 50, '#4f7dff', '+50 %'), ('JOGGER', 35, '#7b5cff', '+35 %'), ('DUSTER', 77, '#ff3d7f', '+77 %')], source='Source : AAA Data / Journal de l\'Automobile')),
('Et pour le Duster, de soixante-dix-sept', R('82', '82_duster_2024_presse.mp4', 'Nuevo Dacia Duster (2024) — video/fotos de prensa.', 'nouveau Dacia Duster 2024 presse', PR, lambda: [T('+77 %', 540, 300, FRAMB, glow=10), ST('DUSTER', 1460, 250, bg=VIOLETA, col='#ffffff')], '«+77 %» + sticker DUSTER.', '')),
("Le Duster. Le SUV qui était né pour coûter le prix d'une citadine", add(BIGC('suv', FRAMB, 'DUSTER', '+77 %', 'NÉ POUR COÛTER LE PRIX D\'UNE CITADINE', 'LE DUSTER'), lambda: Scribble(1500, 330, 200, 110, FRAMB, 1.4, .5))),
("Le nouveau Duster hybride démarre à vingt-six mille neuf cents euros", VS(('suv', 'DUSTER HYBRIDE', '26 900 €'), ('suv', 'BIGSTER', '29 990 €'), 'LES NOUVEAUX PRIX', lcol=VIOLETA, rcol=FRAMB)),
("Près de trente mille euros. Pour une Dacia", R('15', '15_bigster_presse.mp4', 'Dacia Bigster (2025-2026) — video o fotos de prensa oficiales, plano general del SUV.', 'Dacia Bigster 2026 presse, Dacia Bigster photo', PR,
    lambda: [T('≈ 30 000 €', 540, 300, FRAMB, glow=10), T('POUR UNE DACIA', 780, 100, '#ffffff', t_in=.6)], 'Cifra «≈ 30 000 €» grande + «POUR UNE DACIA».')),
("Alors oui, Dacia a une défense", R('16', '16_camera_capteur_voiture.mp4', 'Detalle de cámara de estacionamiento, sensor o pantalla de ayuda a la conducción en un auto (plano cerrado).', 'caméra de recul capteur aide à la conduite, car parking sensor camera close up', PX,
    lambda: [T('LES NORMES EUROPÉENNES', 540, 130), ST('CAMÉRAS', 480, 260, bg=AZUL, col='#ffffff', t_in=.5), ST('CAPTEURS', 1460, 260, bg=AZUL, col='#ffffff', t_in=.9), ST('AIDES', 960, 860, bg=AZUL, col='#ffffff', t_in=1.3)], '«LES NORMES EUROPÉENNES» + stickers CAMÉRAS / CAPTEURS / AIDES.')),
("Chaque gadget obligatoire ajoute du coût", add(cards(('CHAQUE GADGET', '+ €', 'OBLIGATOIRE', 'y'), ('TOUTES LES MARQUES', '↑', 'ONT AUGMENTÉ', 'b'), title='UNE DÉFENSE EN PARTIE VRAIE', mascot='neutral'))),
("Mais il y a un problème", stamp_paper('UN SEUL MOT', '<g transform="translate(760,600)">' + LG(0, 60, 'PRIX', 300, '#0c1440') + '</g>', 'SON IDENTITÉ')),
("Et quand votre seul argument est le prix", add(cu('focus', neural=True, bg='concession'), lambda: KText('VOUS RETIREZ LA SEULE RAISON', 160, 90, '#ffffff', .2, .07, hl=(3,), box=True))),
('Parce que vous retirez au client la seule raison', R('49', '49_client_quitte_concession.mp4', 'Persona saliendo de un concesionario sin comprar, de espaldas.', 'client quitte concession automobile, man leaving car dealership', PX, lambda: [T('LA SEULE RAISON', 540, 200), IC('x', 1640, 260, .5)], '«LA SEULE RAISON» + ícono ✕.', '')),
("Et Dacia va découvrir que quelqu'un d'autre attendait", add(sc('concession_vide'), lambda: LightLeak(0, .9, FRAMB, .4), lambda: KText('QUELQU\'UN ATTENDAIT', 300, 120, '#ffffff', .2, .1, hl=(1,)))),
# ===================== ERREUR 2 — negro texturizado con cifra
("Erreur numéro deux : croire que personne ne pourrait faire moins cher", add(lambda a, b: Shot(a, b, plate_tex('noir'), [], cam=(1.0, 1.08, (.5, .5), (.5, .5)), flash=True, name='ch2'), lambda: Wipe((FRAMB, AZUL)), lambda: KText('ERREUR Nº 2', 400, 220, '#ffffff', .2, .1, hl=(1,), glow=8, style='pop'), lambda: KText('CROIRE QUE PERSONNE NE FERAIT MOINS CHER', 640, 70, LIMON, .8, .06), lambda: Rays(960, 400, FRAMB, .2, alpha=.25), lambda: Shake(.3, .2, 10))),
("Souvenez-vous de deux mille dix. Dacia lance le Duster", R('17', '17_duster_2010_archive.jpg', 'Foto de prensa del primer Dacia Duster (2010).', 'Dacia Duster 2010 première génération photo presse', PR + ' / ' + WK,
    lambda: [LW('DACIA DUSTER', '2010 · 4X4 EN OPTION'), ST('UN VRAI SUV', 1460, 250, bg=LIMON)], 'Rótulo «DACIA DUSTER · 2010» + sticker «UN VRAI SUV».')),
("Et en France, son prix d'appel est d'environ onze mille neuf cents euros", BIGC('suv', VERDE, 'DUSTER · 2010', '≈ 11 900 €', 'LE PRIX D\'UNE PETITE CITADINE', 'LE PRIX D\'APPEL')),
("Les marques établies vendaient leurs SUV deux fois plus cher", VS(('suv', 'DUSTER', '≈ 11 900 €'), ('suv', 'LES AUTRES SUV', 'x2'), 'DEUX FOIS PLUS CHER', lcol=VERDE, rcol=FRAMB)),
('Dacia venait de leur faire exactement ce que les Chinois', R('75', '75_duster_tout_terrain.mp4', 'Dacia Duster en camino de tierra / campo (prensa o stock).', 'Dacia Duster tout terrain chemin', PR + ' / ' + PX, lambda: [T('CE QUE LES CHINOIS', 400, 140), T('VONT LUI FAIRE', 640, 160, FRAMB, t_in=.8, glow=6)], '«CE QUE LES CHINOIS / VONT LUI FAIRE».', '')),
("Pendant quinze ans, Dacia n'a eu presque aucun rival", add(mascot_stage('15 ANS SEULE', 'AUCUN RIVAL SUR LES PETITS PRIX', 'smug'), lambda: Rays(960, 560, LIMON, 0, alpha=.2), lambda: Stamp('AUCUN RIVAL', 1480, 760, LIMON, .6, -8, 70), lambda: Counter('15 ans', 440, 760, 110, LIMON, .3, .8))),
("Les constructeurs européens n'arrivaient pas à descendre aussi bas", R('50', '50_autoroute_europe_voitures.mp4', 'Tráfico en autopista europea (autos variados), plano aéreo.', 'autoroute Europe trafic vue aérienne', PX, lambda: [T('PERSONNE AUSSI BAS', 540, 180), ST('DACIA SEULE', 1460, 250, bg=LIMON, t_in=.8)], '«PERSONNE AUSSI BAS» + sticker DACIA SEULE.', '')),
("Et puis les Chinois sont arrivés", add(lambda a, b: worldmap(a, b, hl=[('156', '#ff3d7f', .2, 'CHINE', 'germany', (900, 200)), ('250', '#4f7dff', .6, '', '')], flash=True), lambda: Countdown(3, .2), lambda: KText('LES CHINOIS ARRIVENT', 980, 110, '#ffffff', .8, .1, hl=(1,), box=True), lambda: Shake(.75, .25, 12))),
("D'abord MG, une ancienne marque britannique", R('18', '18_mg_concession.mp4', 'Auto MG (MG4, ZS o HS) en un concesionario o en la calle en Europa.', 'MG Motor concession Europe, MG4 MG ZS rue', PX + ' / ' + GR,
    lambda: [LW('MG', 'ANCIENNE MARQUE BRITANNIQUE · GROUPE SAIC'), ST('179 000 EN EUROPE', 1420, 250, bg=FRAMB, col='#ffffff', t_in=.8)], 'Rótulo «MG · GROUPE SAIC» + sticker «179 000 EN EUROPE».')),
("Au premier semestre deux mille vingt-six, MG livre", bignum('179 000', 'VOITURES MG LIVRÉES EN EUROPE · 1ᵉʳ SEMESTRE 2026', col=FRAMB)),
("Puis BYD. Puis Omoda, du groupe Chery. Puis Leapmotor", montage('ET PUIS…', [(lambda x: car(x, 640, 1.0, 'suv', FRAMB, tag='BYD'), ''), (lambda x: car(x, 640, 1.0, 'suv', VIOLETA, tag='OMODA'), ''), (lambda x: car(x, 640, 1.0, 'hatch', CIAN, ev=True, tag='LEAPMOTOR'), '')], bg='noir')),
("Des noms que personne ne savait prononcer", R('19', '19_byd_leapmotor_rue.mp4', 'Autos BYD / Leapmotor / Omoda circulando en una ciudad europea o en exhibición (2-3 cortes).', 'BYD Atto Seal rue Europe, Leapmotor T03 Europe, Omoda 5 Europe', PX + ' / ' + GR,
    lambda: [T('FAIRE À DACIA', 400, 150), T('CE QUE DACIA FAISAIT AUX AUTRES', 640, 90, LIMON, t_in=.8)], '«FAIRE À DACIA» + «CE QUE DACIA FAISAIT AUX AUTRES».', 'Cortes rápidos de 1 s entre marcas.')),
("Regardez les prix relevés par Auto Infos", lambda a, b: bars(a, b, 'PRIX DES SUV HYBRIDES · SELON AUTO INFOS', [('DUSTER', 26.9, '#4f7dff', '26 900 €'), ('MG EHS', 28.49, '#7b5cff', '28 490 €'), ('OMODA 5', 28.99, '#ff3d7f', '28 990 €'), ('SEALION 5', 30.99, '#ffe14d', '30 990 €')], source='Source : Auto Infos')),
('Un Omoda cinq hybride démarre', R('51', '51_omoda5_presse.mp4', 'Omoda 5 (SUV chino) — fotos/video de prensa o en la calle.', 'Omoda 5 hybride Europe presse', PR + ' / ' + PX, lambda: [LW('OMODA 5 HYBRIDE', '28 990 € · 224 CH'), Counter('224 ch', 1460, 260, 120, LIMON, .3, .8)], 'Rótulo «OMODA 5 · 28 990 € · 224 CH» + cifra que corre.', '')),
("Avec deux cent vingt-quatre chevaux", lambda a, b: bars(a, b, 'PUISSANCE · EN CHEVAUX', [('DUSTER', 155, '#4f7dff', '155 ch'), ('MG EHS', 224, '#7b5cff', '224 ch'), ('OMODA 5', 224, '#ff3d7f', '224 ch'), ('SEALION 5', 212, '#ffe14d', '212 ch')], source='Source : Auto Infos')),
('Un BYD Sealion cinq hybride rechargeable', R('52', '52_byd_sealion5.mp4', 'BYD Sealion 5 (o Seal U) — fotos/video de prensa o en un concesionario.', 'BYD Sealion 5 DM-i Europe, BYD Seal U presse', PR + ' / ' + PX, lambda: [LW('BYD SEALION 5', '30 990 € · 212 CH'), Counter('212 ch', 1460, 260, 120, LIMON, .3, .8)], 'Rótulo «BYD SEALION 5 · 30 990 € · 212 CH» + cifra.', '')),
("Pour environ deux mille euros de plus que le Duster", bignum('+70 ch', 'POUR ≈ 2 000 € DE PLUS · ET PLUS D\'ÉQUIPEMENTS', col=LIMON, scrib=True)),
("plus d'équipements, et souvent une meilleure finition", R('70', '70_interieur_suv_chinois.mp4', 'Interior de un SUV chino moderno: pantallas grandes, acabados (prensa o concesionario).', 'intérieur BYD Omoda MG écran, chinese SUV interior screens', PR + ' / ' + GR, lambda: [T('PLUS D\'ÉQUIPEMENTS', 400, 130), T('MEILLEURE FINITION', 640, 130, LIMON, t_in=.8)], "«PLUS D'ÉQUIPEMENTS» + «MEILLEURE FINITION».", '')),
("La patronne de Dacia, Katrin Adt, ne le cache même plus", R('20', '20_katrin_adt_photo.jpg', 'Foto oficial de prensa de Katrin Adt (directora general de Dacia).', 'Katrin Adt Dacia CEO photo officielle', PR,
    lambda: [LW('KATRIN ADT', 'PATRONNE DE DACIA'), T('« TRÈS FORTE »', 540, 170, FRAMB, t_in=.8, glow=6)], 'Rótulo con nombre/cargo + cita «TRÈS FORTE».')),
("Et selon le site Motors Actu, l'écart de prix", bignum('5 %', 'D\'ÉCART DE PRIX SEULEMENT ENTRE DACIA ET LES CHINOISES · MOTORS ACTU', col=FRAMB, scrib=True)),
('Cinq pour cent', add(wb('noir'), lambda: Counter('5 %', 960, 540, 380, FRAMB, .1, .5, glow=12), lambda: Shake(.6, .3, 14), lambda: TagIn('SEULEMENT', .1, FRAMB))),
("La marque qui écrasait tout le monde sur le prix ne fait plus la différence", add(cu('focus', neural=True, bg='concession'), lambda: KText('PLUS DE DIFFÉRENCE', 170, 110, '#ffffff', .2, .08, hl=(2,), box=True))),
("Et la concurrence ne vient pas que de Chine", R('21', '21_peugeot_208_concession.mp4', 'Peugeot 208 en un concesionario con cartel de promoción/remise (grabar uno mismo si es posible).', 'Peugeot 208 concession promotion remise, Peugeot 208 rue', GR + ' / ' + PX,
    lambda: [T('STELLANTIS CASSE LES PRIX', 540, 120), ST('REMISES', 1460, 250, bg=FRAMB, col='#ffffff'), ST('PEUGEOT · CITROËN · OPEL', 640, 860, bg=LIMON, rot=4)], '«STELLANTIS CASSE LES PRIX» + stickers REMISES y PEUGEOT · CITROËN · OPEL.')),
('Peugeot, Citroën, Opel cassent', seqgrid('ILS CASSENT LEURS PRIX', [(lambda x: price_tag(x, 470, '−%', FRAMB), 'PEUGEOT'), (lambda x: price_tag(x, 470, '−%', FRAMB), 'CITROËN'), (lambda x: price_tag(x, 470, '−%', FRAMB), 'OPEL')])),
("Résultat : en octobre deux mille vingt-six, la Peugeot deux cent huit", add(BIGC('hatch', '#dce6ff', 'PEUGEOT 208', 'Nº 1', 'LA PLUS VENDUE AUX PARTICULIERS · OCTOBRE 2026', 'LA PLUS VENDUE'), lambda: Rays(960, 600, LIMON, 0, alpha=.25))),
("Le client qui hésitait entre une Sandero neuve", VS(('hatch', 'SANDERO NEUVE', 'PRIX FIXE'), ('hatch', '208 EN PROMO', 'REMISE'), 'LE CLIENT HÉSITE')),
("Et le pire, c'est que les Chinois n'ont pas seulement des prix", add(sc('concession'), lambda: KText('ILS ONT CE QUE DACIA N\'A PAS', 280, 100, '#ffffff', .2, .08, hl=(5,), box=True), lambda: Hero(plug(1600, 300, 1.0), .6))),
# ===================== ERREUR 3 — papel crema con sello
("Erreur numéro trois : rater le virage électrique", add(stamp_paper('ERREUR Nº 3', plug(760, 620, 2.0), 'RATÉ', 'Le virage électrique'), lambda: Wipe((AZUL, VERDE)))),
("Deux mille vingt-six est une année étrange en France", R('94', '94_panneau_prix_carburant.mp4', 'Panel de precios de una gasolinera francesa (gazole / SP95-E10), de día o de noche.', 'panneau prix carburant station France 2026', GR + ' / ' + PX, lambda: [Counter('2,1 €', 1500, 320, 160, FRAMB, .3, .9, frm=1.6), TagIn('2026 · LE CARBURANT S\'ENVOLE', .1, FRAMB)], 'Precio que sube (contador) + etiqueta.')),
("Faire le plein devient un choc", R('22', '22_pompe_essence_prix.mp4', 'Mano cargando gasolina en una estación francesa; panel de precios visible (gazole / SP95).', 'pompe essence prix France 2026, plein carburant station', GR + ' / ' + PX,
    lambda: [T('UN CHOC À LA POMPE', 540, 150, FRAMB, glow=6), ST('PRIX ↑', 1460, 250, bg=FRAMB, col='#ffffff')], '«UN CHOC À LA POMPE» + sticker «PRIX ↑».')),
("Et les Français basculent vers l'électrique", R('23', '23_recharge_voiture_electrique.mp4', 'Auto eléctrico enchufado en un cargador público en Francia (plano cerrado del conector y general).', 'recharge voiture électrique borne France, EV charging station Europe', PX + ' / ' + GR,
    lambda: [T('VERS L\'ÉLECTRIQUE', 540, 160, VERDE, glow=6), IC('check', 1640, 260, .5)], '«VERS L\'ÉLECTRIQUE» + ícono.')),
("En octobre deux mille vingt-six, selon le Journal de l'Automobile", bignum('41,5 %', 'D\'ÉLECTRIQUES DANS LES IMMATRICULATIONS · OCTOBRE 2026', plug(1620, 830, .9), VERDE)),
("En novembre, selon Planète Renault, elles deviennent même majoritaires", add(cards(('ÉLECTRIQUES', 'Nº 1', 'NOVEMBRE 2026', 'g'), ('ESSENCE PURE', '▼', 'PRESQUE ANECDOTIQUE', 'r'), title='MAJORITAIRES', mascot='shock'))),
('Les moteurs essence purs deviennent presque anecdotiques', R('80', '80_moteur_essence_capot.mp4', 'Motor de gasolina bajo el cofre abierto, plano cerrado (stock).', 'moteur essence capot ouvert', PX, lambda: [T('PRESQUE ANECDOTIQUE', 540, 140), IC('x', 1640, 260, .5)], '«PRESQUE ANECDOTIQUE» + ícono ✕.', '')),
("Et Dacia, dans tout ça", add(mascot_stage('ET DACIA ?', 'PRESQUE INCROYABLE', 'neutral', svg=[(qmark(1300, 420, 1.2), .4, 'pop')]))),
("Remontez en novembre deux mille vingt et un", BIGC('mini', VERDE, 'DACIA SPRING · 2021', '≈ 12 000 €', 'APRÈS BONUS ÉCOLOGIQUE', 'LA SPRING')),
('La Dacia Spring, une petite électrique', R('86', '86_dacia_spring_2021.jpg', 'Dacia Spring 2021 (foto de prensa del lanzamiento) con zoom lento.', 'Dacia Spring 2021 lancement presse photo', PR, lambda: [LW('DACIA SPRING', 'NOVEMBRE 2021'), T('≈ 12 000 €', 540, 260, VERDE, glow=8)], 'Rótulo DACIA SPRING + cifra ≈ 12 000 €.', '')),
("devient la voiture électrique la plus vendue en France", add(lambda a, b: bars(a, b, 'ÉLECTRIQUES · NOVEMBRE 2021', [('SPRING', 2895, '#26d07c', '2 895'), ('ZOÉ', 2000, '#4f7dff', 'DEVANT'), ('MODEL 3', 1800, '#7b5cff', 'DEVANT')], source='Immatriculations en France · novembre 2021'), lambda: TagIn('Nº 1 EN FRANCE', .1, VERDE))),
('Devant la Tesla Model trois', R('79', '79_spring_ville_2021.mp4', 'Dacia Spring en la ciudad (prensa 2021 o grabado).', 'Dacia Spring ville 2021', PR + ' / ' + GR, lambda: [T('DEVANT ZOÉ', 400, 140), T('DEVANT MODEL 3', 640, 140, VERDE, t_in=.8, glow=6)], '«DEVANT ZOÉ / DEVANT MODEL 3».', '')),
("Dacia avait trouvé avant tout le monde", R('24', '24_dacia_spring_presse.mp4', 'Dacia Spring (eléctrico pequeño) — video/fotos de prensa o grabado en la calle.', 'Dacia Spring électrique presse, Dacia Spring rue', PR + ' / ' + GR,
    lambda: [T('AVANT TOUT LE MONDE', 540, 150, VERDE, glow=6), ST('L\'ÉLECTRIQUE PAS CHÈRE', 1380, 250, bg=VERDE, col='#04050d')], '«AVANT TOUT LE MONDE» + sticker «L\'ÉLECTRIQUE PAS CHÈRE».')),
("Et puis elle n'en a presque rien fait", stamp_paper('PRESQUE RIEN FAIT', car(760, 650, 1.3, 'mini', VERDE, ev=True), 'CONÇUE POUR LA CHINE', 'Adaptée puis rebadgée pour l\'Europe')),
('Son unique électrique, la Spring', R('72', '72_spring_detail.mp4', 'Detalle de una Dacia Spring: carga, interior simple (prensa o grabado).', 'Dacia Spring recharge intérieur', PR + ' / ' + GR, lambda: [T('CONÇUE POUR LA CHINE', 540, 140), ST('REBADGÉE', 1460, 250, bg=FRAMB, col='#ffffff', t_in=.8)], '«CONÇUE POUR LA CHINE» + sticker REBADGÉE.', '')),
("Sa nouvelle génération, fabriquée en Europe", R('95', '95_usine_europe_moderne.mp4', 'Fábrica de autos moderna en Europa (robots, línea), stock o prensa Renault.', 'usine voitures électriques Europe robots', PR + ' / ' + PX, lambda: [KText('EN FIN D\'ANNÉE…', 300, 130, '#ffffff', .2, .1, hl=(2,), box=True), ST('NOUVELLE SPRING', 1460, 860, bg=VERDE, col='#04050d')], '«EN FIN D\'ANNÉE…» + sticker NOUVELLE SPRING.')),
("Et pendant ce temps, même sa propre famille lui prend ses clients", R('25', '25_renault_twingo_electrique.mp4', 'Nueva Renault Twingo eléctrica (2026) — material de prensa oficial (no anuncio) o grabado en concesionario.', 'Renault Twingo électrique 2026 presse', PR + ' / ' + GR,
    lambda: [LW('RENAULT TWINGO ÉLECTRIQUE', 'Nº 1 DES ÉLECTRIQUES · OCTOBRE 2026'), ST('LA MAISON MÈRE', 1460, 250, bg=FRAMB, col='#ffffff')], 'Rótulo «TWINGO ÉLECTRIQUE · Nº 1» + sticker «LA MAISON MÈRE».')),
('Une petite citadine pas chère', BIGC('mini', AZUL, 'TWINGO ÉLECTRIQUE', 'Nº 1', 'FABRIQUÉE PAR LA MAISON MÈRE DE DACIA', 'LA PLUS VENDUE')),
("Le client qui voulait une électrique abordable", VS(('mini', 'DACIA SPRING', 'EN RETARD'), ('mini', 'TWINGO ÉLECTRIQUE', 'Nº 1'), 'MÊME LA FAMILLE', lcol=VERDE, rcol=AZUL)),
("La marque qui a toujours su anticiper", add(cu('focus', neural=True, bg='usine'), lambda: KText('EN RETARD', 180, 150, FRAMB, .3, .1, glow=6, style='pop'), lambda: Arc(960, 600, 360, FRAMB, .2, 1.0))),
# ===================== KARMA — película + cuenta atrás
("C'est là que le karma commence", add(bignum('KARMA', 'C\'EST LÀ QUE TOUT COMMENCE', col='#ffffff', leak=FRAMB), lambda: Countdown(3, .3))),
("Janvier et février deux mille vingt-six", bignum('−35 %', 'DACIA EN FRANCE · JANVIER-FÉVRIER 2026 · SELON L\'ARGUS', col=FRAMB, scrib=True)),
("À peine quatorze mille sept cent cinquante-quatre voitures", lambda a, b: linechart(a, b, 'DACIA EN FRANCE · 2026', [.7, .45, .4], ['2025', 'JANV-FÉV', 'T1 2026'], source='Source : L\'argus · marché : −2,1 %', marks=[(1, '−35 %'), (2, '−17,8 %')])),
('Sur le premier trimestre, la baisse est de dix-sept virgule huit', R('53', '53_parking_concession_stock.mp4', 'Estacionamiento de concesionario con muchos autos sin vender (stock).', 'stock voitures invendues parking concession', PX, lambda: [T('−17,8 %', 540, 300, FRAMB, glow=10), ST('1ᵉʳ TRIMESTRE', 1460, 250, bg=FRAMB, col='#ffffff')], '«−17,8 %» + sticker 1ᵉʳ TRIMESTRE.', '')),
('Dans un marché qui, lui, ne recule que', add(cards(('DACIA', '−17,8 %', '1ᵉʳ TRIMESTRE', 'r'), ('LE MARCHÉ', '−2,1 %', '1ᵉʳ TRIMESTRE', 'b'), title='8 FOIS PIRE', mascot='shock'))),
("La direction trouve des explications", R('26', '26_olivier_mornet_photo.jpg', 'Foto oficial de prensa de Olivier Mornet (director de Dacia France).', 'Olivier Mornet Dacia France photo', PR,
    lambda: [LW('OLIVIER MORNET', 'PATRON DE DACIA FRANCE · À CARADISIAC')], 'Rótulo con nombre, cargo y fuente.')),
("qu'une tempête dans le détroit de Gibraltar", add(sc('port'), lambda: TagIn('DÉTROIT DE GIBRALTAR', .1, AZUL), lambda: KText('UNE TEMPÊTE', 230, 120, '#ffffff', .3, .1, hl=(1,), box=True), lambda: Counter('10 J', 1560, 420, 110, LIMON, .8, .7))),
("Il y a aussi le passage aux nouvelles normes antipollution", stamp_paper('« CONJONCTUREL »', '<g transform="translate(760,620)"><rect x="-260" y="-200" width="520" height="400" fill="#fbfaf5" stroke="#0c1440" stroke-width="6"/>' + LG(0, -60, 'TEMPÊTE', 90, '#0c1440') + LG(0, 60, 'NORMES', 90, '#0c1440') + '</g>', 'RIEN DE GRAVE ?')),
("Mais au printemps, la tempête est passée", R('91', '91_concession_vide_vendeur.mp4', 'Concesionario vacío, vendedor solo esperando detrás del escritorio (stock, sin rostro claro).', 'concession vide vendeur seul, empty car dealership salesman', PX, lambda: [KText('LES VENTES NE REVIENNENT PAS', 280, 100, '#ffffff', .4, .08, hl=(3,), box=True), ST('PRINTEMPS 2026', 1460, 860, bg=LIMON)], '«LES VENTES NE REVIENNENT PAS» + sticker PRINTEMPS 2026.')),
("Parce qu'une tempête peut retarder un bateau", R('27', '27_cargo_voitures_port.mp4', 'Barco portacoches (car carrier) en un puerto o en el mar (stock).', 'navire porte-voitures port, car carrier ship port', PX,
    lambda: [T('ELLE RETARDE UN BATEAU', 400, 130), T('PAS UN CLIENT', 640, 160, FRAMB, t_in=.9, glow=6)], '«ELLE RETARDE UN BATEAU» + «PAS UN CLIENT».')),
("Et pendant que Dacia attendait ses bateaux", R('28', '28_client_essai_voiture.mp4', 'Cliente probando un auto eléctrico en otro concesionario o mirando autos en una exposición (sin rostro en primer plano).', 'essai voiture électrique concession client, test drive EV', PX,
    lambda: [T('ILS ONT COMPARÉ', 540, 160), ST('ILS SONT PARTIS', 1440, 260, bg=FRAMB, col='#ffffff', t_in=.8)], '«ILS ONT COMPARÉ» + sticker «ILS SONT PARTIS».')),
('Ils avaient comparé les prix', add(sc('concession'), lambda: KText('ILS AVAIENT COMPARÉ', 260, 120, '#ffffff', .1, .1, hl=(2,), box=True), lambda: Hero(price_tag(560, 600, '?? €', LIMON), .3), lambda: Hero(price_tag(1360, 600, '?? €', FRAMB), .6))),
("Et beaucoup d'entre eux ne sont jamais revenus", R('92', '92_porte_concession_fermee.mp4', 'Puerta de vidrio de un concesionario cerrándose / persona saliendo y alejándose (stock).', 'porte concession client part, person leaving showroom door', PX, lambda: [Stamp('JAMAIS REVENUS', 1300, 380, FRAMB, .3, -8, 90), Shake(.35, .2, 8)], 'Sello JAMAIS REVENUS con sacudida.')),
("Si cette histoire vous parle, abonnez-vous", R('29', '29_route_france_broll.mp4', 'B-roll de autopista o calle francesa con mucho tráfico (autos variados), de día.', 'autoroute France trafic voitures, circulation ville France', PX + ' / ' + GR,
    lambda: [btn('sub', .3), T('C\'EST GRATUIT', 300, 120, '#ffffff', .2), ST('JUSQU\'AUX USINES', 1500, 640, bg=FRAMB, col='#ffffff', t_in=1.5)], 'Botón S\'ABONNER + «C\'EST GRATUIT» + sticker «JUSQU\'AUX USINES».')),
("Elle va jusqu'aux usines", add(sc('usine'), lambda: KText('JUSQU\'AUX USINES', 280, 130, '#ffffff', .1, .1, hl=(2,), box=True), lambda: KText('ET AUX EMPLOIS', 820, 100, FRAMB, .8, .1, glow=4))),
("Le directeur des ventes de Dacia, Frank Marotte", R('30', '30_frank_marotte_photo.jpg', 'Foto de prensa de Frank Marotte (director de ventas de Dacia) — si no existe, foto de una oficina comercial de autos.', 'Frank Marotte Dacia directeur commercial', PR,
    lambda: [LW('FRANK MAROTTE', 'DIRECTEUR DES VENTES · À AUTO INFOS'), T('« PAS RATTRAPÉ »', 540, 160, FRAMB, t_in=.6, glow=6)], 'Rótulo con nombre + cita «PAS RATTRAPÉ».')),
("Le deuxième trimestre est négatif au niveau des commandes", add(cards(('T2 · COMMANDES', '−7 / −8 %', 'SELON FRANK MAROTTE', 'r'), ('1ᵉʳ SEMESTRE', '−10 %', 'IMMATRICULATIONS FRANCE', 'r'), title='NÉGATIF', mascot='sad'))),
('Sur le premier semestre, les immatriculations françaises', R('68', '68_plaques_immatriculation.mp4', 'Primer plano de placas francesas nuevas / auto nuevo saliendo del concesionario (stock).', 'plaque immatriculation voiture neuve France', PX + ' / ' + GR, lambda: [T('−10 %', 540, 300, FRAMB, glow=10), ST('1ᵉʳ SEMESTRE · FRANCE', 1400, 250, bg=FRAMB, col='#ffffff')], 'Cifra −10 % + sticker.', '')),
("En Europe, même scénario", bignum('327 077', 'DACIA EN EUROPE · 1ᵉʳ SEMESTRE 2026 · −8,1 %', col=FRAMB)),
('Huit virgule un pour cent de moins', R('54', '54_port_voitures_export.mp4', 'Puerto con autos nuevos alineados para exportación (stock).', 'port voitures neuves export alignées', PX, lambda: [T('−8,1 %', 540, 300, FRAMB, glow=10), LW('EUROPE', '1ᵉʳ SEMESTRE 2026 · JOURNAL DE L\'AUTOMOBILE')], '«−8,1 %» + rótulo de fuente.', '')),
("Pendant ce temps, les ventes de voitures électriques sur le continent bondissent", add(bignum('+35 %', 'VENTES D\'ÉLECTRIQUES EN EUROPE · MÊME PÉRIODE', plug(1620, 830, .9), VERDE))),
("Et l'été n'arrange rien", add(cards(('AOÛT · MARCHÉ', '+3 %', 'FRANCE', 'g'), ('AOÛT · DACIA', '≈ −23 %', 'FRANCE', 'r'), title='L\'ÉTÉ', mascot='sad'), lambda: TagIn('SEPTEMBRE : −14,4 %', 1.5, FRAMB))),
('En septembre, moins quatorze virgule quatre', R('55', '55_autoroute_ete_vacances.mp4', 'Autopista francesa en verano / regreso de vacaciones (stock).', 'autoroute vacances été France bouchons', PX, lambda: [T('−14,4 %', 540, 300, FRAMB, glow=10), ST('SEPTEMBRE', 1460, 250, bg=FRAMB, col='#ffffff')], '«−14,4 %» + sticker SEPTEMBRE.', '')),
("Et en septembre, en Europe, un cap symbolique est franchi", add(EUM(label='SEPTEMBRE 2026', flash=True, hl=[('250', '#4f7dff', .3), ('276', '#4f7dff', .5), ('724', '#4f7dff', .7), ('380', '#4f7dff', .9)]), lambda: Countdown(3, .2), lambda: KText('UN CAP SYMBOLIQUE', 420, 130, '#ffffff', .9, .1, hl=(2,), box=True))),
("BYD immatricule quarante-neuf mille neuf cent cinquante-trois voitures", lambda a, b: bars(a, b, 'EUROPE · SEPTEMBRE 2026', [('BYD', 49953, '#ff3d7f', '49 953'), ('DACIA', 45408, '#4f7dff', '45 408')], source='Pour la première fois sur un mois')),
("Pour la première fois sur un mois", add(bignum('BYD > DACIA', 'LE GÉANT CHINOIS DÉPASSE LE ROI EUROPÉEN DU PETIT PRIX', col=FRAMB), lambda: Shake(1.0, .3, 12))),
("Sur neuf mois, selon l'association des constructeurs européens", add(cards(('PART DE MARCHÉ', '4,5 → 3,8 %', 'DACIA EN EUROPE', 'r'), ('BYD', 'x2', 'PLUS QUE DOUBLÉE', 'y'), title='SUR NEUF MOIS', mascot='sad'))),
('Et sa part de marché en Europe tombe', R('56', '56_byd_showroom_europe.mp4', 'Showroom de BYD en Europa (interior, autos en exhibición).', 'BYD showroom Europe intérieur', PX + ' / ' + GR, lambda: [T('BYD FAIT PLUS QUE DOUBLER', 540, 110), ST('4,5 → 3,8 %', 1440, 250, bg=FRAMB, col='#ffffff')], '«BYD FAIT PLUS QUE DOUBLER» + sticker.', '')),
("Et c'est là que l'histoire quitte les concessions françaises", ttl('JUSQU\'À L\'USINE', 'usine')),
("Revenons à Mioveni, là où tout a commencé", R('31', '31_mioveni_ville.mp4', 'Vista de la ciudad de Mioveni o de la planta de Dacia desde afuera (aérea o calle) — prensa o stock.', 'Mioveni Roumanie ville usine Dacia vue aérienne', PR + ' / ' + WK + ' / ' + PX,
    lambda: [LW('MIOVENI', 'LÀ OÙ TOUT A COMMENCÉ · 1968'), ST('ROUMANIE', 1460, 250, bg=LIMON)], 'Rótulo «MIOVENI · 1968» + sticker ROUMANIE.')),
("C'est dans cette ville que les premières voitures", R('77', '77_dacia_1300_rue.jpg', 'Dacia 1300 antigua circulando o estacionada (Wikimedia), con zoom lento.', 'Dacia 1300 rue photo', WK, lambda: [T('1968', 540, 300, LIMON, glow=10), ST('SOUS LICENCE RENAULT', 1400, 250, bg=AZUL, col='#ffffff')], '«1968» + sticker SOUS LICENCE RENAULT.', 'Filtro de archivo.')),
("C'est là qu'est née la Dacia treize cents", R('32', '32_dacia_1300_archive.jpg', 'Foto de archivo de la Dacia 1300 (años 70-80), Wikimedia.', 'Dacia 1300 photo archive', WK,
    lambda: [LW('DACIA 1300', 'LA VOITURE DE TOUTE UNE GÉNÉRATION'), ST('ARCHIVES', 1460, 250, bg=AZUL, col='#ffffff')], 'Rótulo «DACIA 1300» + sticker ARCHIVES.', 'Filtro sepia suave + grano para que se note que es archivo.')),
("Selon le syndicat de l'usine, elle fait vivre environ dix mille personnes", bignum('10 000', 'EMPLOIS DIRECTS À L\'USINE · SELON LE SYNDICAT', col=LIMON, extra=[lambda: Particles(24, 'dot', LIMON, .3)])),
("et des dizaines de milliers d'autres chez les sous-traitants", R('74', '74_sous_traitants_pieces.mp4', 'Fábrica de autopartes / piezas en cajas, stock.', 'sous-traitant pièces automobiles usine, car parts factory', PX, lambda: [T('+ DES DIZAINES DE MILLIERS', 540, 110), ST('SOUS-TRAITANTS', 1440, 250, bg=LIMON)], '«+ DES DIZAINES DE MILLIERS» + sticker SOUS-TRAITANTS.', '')),
("Et plus de quatre-vingt-dix pour cent de ce qui en sort part à l'export", add(EUM(hl=[('642', '#4f7dff', .1)], pins=[('mioveni', '90 % EXPORT', '#ffe14d', .2)], routes=[('mioveni', 'paris', '#ffe14d', .4), ('mioveni', 'berlin', '#ffe14d', .7), ('mioveni', 'londres', '#ffe14d', 1.0)]))),
("Autrement dit, quand les Français et les Allemands n'achètent plus de Duster", R('57', '57_duster_route.mp4', 'Dacia Duster circulando en carretera (prensa o stock).', 'Dacia Duster route, Dacia Duster 2024 presse', PR + ' / ' + PX, lambda: [T('TOUTE UNE RÉGION LE SENT', 540, 110), ST('DUSTER', 1460, 250, bg=VIOLETA, col='#ffffff')], '«TOUTE UNE RÉGION LE SENT» + sticker DUSTER.', '')),
("En mars deux mille vingt-six, ce même syndicat publie un communiqué alarmant", stamp_paper('COMMUNIQUÉ DU SYNDICAT', '<g transform="translate(760,620) rotate(-2)"><rect x="-320" y="-230" width="640" height="460" fill="#fbfaf5" stroke="#0c1440" stroke-width="5"/>' + LG(0, -120, 'MARS 2026', 80, '#0c1440') + ''.join(f'<rect x="-270" y="{-60 + r * 34}" width="{540 if r != 3 else 380}" height="14" fill="{"#ffe14d" if r == 3 else "#c9cfe0"}"/>' for r in range(7)) + '</g>', '−1 200 EMPLOIS')),
('Après vingt-deux ans de croissance', R('58', '58_ouvriers_sortie_usine.mp4', 'Obreros saliendo de una fábrica al terminar el turno (de espaldas, lejos), stock.', 'ouvriers sortie usine fin de poste, factory workers leaving', PX, lambda: [T('−1 200 SALARIÉS', 540, 220, FRAMB, glow=8), ST('APRÈS 22 ANS DE CROISSANCE', 1380, 250, bg=LIMON)], '«−1 200 SALARIÉS» + sticker.', '')),
("À l'automne, les chiffres confirment", bignum('−14,9 %', 'PRODUCTION DE L\'USINE · 9 PREMIERS MOIS · 182 558 VÉHICULES', col=FRAMB, scrib=True)),
('Moins quatorze virgule neuf pour cent', R('64', '64_usine_robots_ralenti.mp4', 'Robots de soldadura de autos trabajando lento / línea con huecos (stock).', 'robots soudure voiture usine, car factory robots welding', PX, lambda: [T('−14,9 %', 540, 300, FRAMB, glow=10), LW('182 558 VÉHICULES', '9 PREMIERS MOIS · JOURNAL DE L\'AUTOMOBILE')], 'Cifra −14,9 % + rótulo con fuente.', '')),
("La cadence passe d'un pic d'environ mille trois cents voitures par jour", R('93', '93_chaine_montage_cadence.mp4', 'Línea de montaje de autos avanzando, carrocerías en fila (prensa Dacia/Renault o stock).', 'chaîne de montage voitures cadence, car assembly line moving', PR + ' / ' + PX, lambda: [Counter('1 060 / jour', 960, 260, 130, FRAMB, .3, 1.0, frm=1300), TagIn('LA CADENCE', .1, FRAMB)], 'Contador que baja de 1 300 a 1 060 por día + etiqueta LA CADENCE.')),
("Et en octobre, les chaînes s'arrêtent deux jours", R('33', '33_usine_vide_nuit.mp4', 'Nave de fábrica de autos vacía / luces apagándose / línea quieta (stock).', 'usine automobile vide arrêt, empty car factory', PX,
    lambda: [T('9 ET 12 OCTOBRE', 400, 140), T('À L\'ARRÊT', 640, 200, FRAMB, t_in=.7, glow=8)], '«9 ET 12 OCTOBRE» + «À L\'ARRÊT».')),
("Les deux SUV les plus chers de la marque", VS(('suv', 'DUSTER', 'PLUS DE COMMANDES'), ('suv', 'BIGSTER', 'PLUS DE COMMANDES'), 'LES PLUS CHERS', lcol=VIOLETA, rcol=FRAMB)),
("Pendant ce temps, Renault réclame à l'usine une réduction", bignum('−30 %', 'JUSQU\'À 20-30 % DE COÛTS EN MOINS · EXIGÉ PAR RENAULT', col=FRAMB)),
("Le projet d'agrandir l'usine à quatre cent mille voitures par an est abandonné", stamp_paper('400 000 VOITURES / AN', '<g transform="translate(760,620)">' + LG(0, 60, 'PROJET', 220, '#0c1440') + '</g>', 'ABANDONNÉ')),
("Et le futur break familial de Dacia ne sera pas fabriqué en Roumanie", EUM(hl=[('642', '#4f7dff', .1), ('792', '#ff3d7f', .6)], pins=[('bursa', 'TURQUIE', '#ff3d7f', .8)], routes=[('mioveni', 'bursa', '#ff3d7f', 1.0)], label='LE BREAK PART EN TURQUIE')),
("Regardez l'ironie", add(VS(('sedan', 'HIER', 'TROP CHER AILLEURS'), ('sedan', 'AUJOURD\'HUI', 'LA ROUMANIE TROP CHÈRE'), 'L\'IRONIE', lcol=VERDE, rcol=FRAMB))),
("Aujourd'hui, c'est la Roumanie qu'on accuse", R('71', '71_ouvriers_usine_roumanie.mp4', 'Obreros en una planta automotriz (de espaldas), ambiente de Europa del Este, stock.', 'ouvriers usine automobile Roumanie, factory workers assembly', PX, lambda: [T('TROP CHÈRE ?', 540, 240, FRAMB, glow=8), ST('LA ROUMANIE', 1460, 250, bg=LIMON)], '«TROP CHÈRE ?» + sticker LA ROUMANIE.', '')),
("Et en France, l'automne confirme la tendance", R('34', '34_concession_clients_france.mp4', 'Clientes particulares en un concesionario francés multimarca (de espaldas/lejos).', 'clients concession automobile France, showroom voitures clients', GR + ' / ' + PX,
    lambda: [T('LES PARTICULIERS REVIENNENT', 540, 110), ST('+7 % MARCHÉ', 1440, 250, bg=VERDE, col='#04050d')], '«LES PARTICULIERS REVIENNENT» + sticker «+7 % MARCHÉ».')),
("Plus d'une immatriculation sur deux est faite par un particulier", bignum('1 SUR 2', 'IMMATRICULATIONS FAITES PAR DES PARTICULIERS · EXACTEMENT LE CLIENT DE DACIA', col=AZUL)),
("Pourtant, Dacia n'immatricule que huit mille trois cent trente-huit voitures", bignum('8 338', 'DACIA EN FRANCE · OCTOBRE 2026 · −23,8 %', col=FRAMB, scrib=True)),
('À elle seule, sa chute efface la progression de Renault', R('59', '59_renault_concession.mp4', 'Concesionario Renault (fachada) en Francia.', 'concession Renault France façade', GR + ' / ' + PX, lambda: [T('ELLE EFFACE RENAULT', 540, 180), ST('À ELLE SEULE', 1460, 250, bg=FRAMB, col='#ffffff')], '«ELLE EFFACE RENAULT» + sticker.', '')),
("Ce mois-là, les marques chinoises représentent dix virgule sept pour cent", add(cards(('CHINOISES', '16 025', '10,7 % DU MARCHÉ', 'r'), ('DACIA', '8 338', 'MOITIÉ MOINS', 'b'), title='OCTOBRE 2026', mascot='shock'))),
('Plus de deux fois les ventes de Dacia', R('69', '69_mg4_rue_france.mp4', 'MG4 u otro auto chino circulando en una ciudad francesa (stock o grabado).', 'MG4 électrique rue France, voiture chinoise ville', PX + ' / ' + GR, lambda: [T('2X DACIA', 540, 280, FRAMB, glow=10), ST('EN UN SEUL MOIS', 1440, 250, bg=LIMON)], '«2X DACIA» + sticker.', '')),
("Et en novembre, le symbole devient presque cruel", add(BIGC('suv', '#dce6ff', 'SUV ÉLECTRIQUE AMÉRICAIN', '8 692', 'LA PLUS IMMATRICULÉE EN FRANCE · NOVEMBRE', 'NOVEMBRE'))),
('avec huit mille six cent quatre-vingt-douze exemplaires', R('60', '60_suv_electrique_americain.mp4', 'SUV eléctrico estadounidense (Tesla Model Y) en una calle europea, sin anuncio.', 'Tesla Model Y rue France', PX + ' / ' + GR, lambda: [T('8 692', 540, 300, LIMON, glow=10), ST('Nº 1 EN NOVEMBRE', 1440, 250, bg=LIMON)], 'Cifra 8 692 + sticker Nº 1.', '')),
("La Sandero, elle, recule de sept et demi pour cent", bignum('−7,5 %', 'LA SANDERO · NOVEMBRE 2026', col=FRAMB)),
("Et à la dixième place du classement apparaît une petite électrique chinoise", BIGC('mini', FRAMB, 'BYD ATTO 2', '10ᵉ', 'DANS LE TOP 10 FRANÇAIS · NOVEMBRE', 'BYD ATTO 2')),
('la BYD Atto deux', R('87', '87_byd_atto2.mp4', 'BYD Atto 2 (pequeño SUV eléctrico) — prensa o en la calle/concesionario.', 'BYD Atto 2 Europe presse', PR + ' / ' + GR, lambda: [LW('BYD ATTO 2', '10ᵉ EN FRANCE · NOVEMBRE 2026'), ST('35 → 1 809', 1440, 250, bg=FRAMB, col='#ffffff')], 'Rótulo BYD ATTO 2 + sticker 35 → 1 809.', '')),
("Trente-cinq. Puis mille huit cent neuf. En un an", add(wb('noir'), lambda: Counter('1 809', 960, 470, 300, FRAMB, .3, 1.6, frm=35, glow=10), lambda: KText('BYD ATTO 2 · EN UN AN', 700, 60, '#f4f1ff', .4, .06, font='sgb'), lambda: TagIn('35 → 1 809', .1, FRAMB), lambda: Shake(1.9, .3, 12))),
("Et la maison mère commence à en payer le prix", bignum('−6 %', 'GROUPE RENAULT · 3ᵉ TRIMESTRE 2026 · 497 799 VÉHICULES', col=FRAMB)),
('Au troisième trimestre deux mille vingt-six', R('84', '84_logo_renault_batiment.mp4', 'Logo Renault en un edificio o concesionario, de noche (stock/grabado).', 'logo Renault bâtiment nuit', GR + ' / ' + PX, lambda: [T('497 799', 540, 280, '#ffffff', glow=8), LW('GROUPE RENAULT', '3ᵉ TRIMESTRE 2026 · −6 %')], 'Cifra + rótulo.', '')),
("Six pour cent de moins qu'un an plus tôt", R('61', '61_usine_renault_france.mp4', 'Fábrica Renault en Francia o línea de producción Renault (prensa).', 'usine Renault France chaîne presse', PR, lambda: [T('GROUPE RENAULT −6 %', 540, 160, FRAMB, glow=6)], '«GROUPE RENAULT −6 %».', '')),
("Renault maintient ses objectifs financiers", R('35', '35_renault_siege_ou_usine.mp4', 'Logo/edificio de Renault o línea de producción Renault (material de prensa).', 'Renault Group usine siège presse', PR,
    lambda: [T('ELLE TIRE LE GROUPE VERS LE BAS', 540, 100), ST('DACIA', 1460, 250, bg=FRAMB, col='#ffffff')], '«ELLE TIRE LE GROUPE VERS LE BAS» + sticker DACIA.')),
('Mais pour la première fois depuis longtemps', bignum('VERS LE BAS', 'DACIA PORTAIT LES VOLUMES DU GROUPE · ELLE LES TIRE MAINTENANT', col=FRAMB, scrib=True)),
("Et le nouveau SUV censé tout relancer, le Striker", add(BIGC('suv', VIOLETA, 'DACIA STRIKER', '?', 'UNE MONTÉE EN GAMME QUI MONTRE SES LIMITES · AUTO INFOS', 'LE STRIKER'))),
('Auto Infos titre sur une montée', R('88', '88_dacia_striker_presse.mp4', 'Dacia Striker (2026) — material de prensa oficial (no anuncio).', 'Dacia Striker 2026 presse', PR, lambda: [T('« MONTRE SES LIMITES »', 540, 150, FRAMB, glow=6), ST('AUTO INFOS', 1460, 250, bg=AZUL, col='#ffffff')], 'Cita «MONTRE SES LIMITES» + sticker de fuente.', '')),
("Selon le magazine, la part de marché de Dacia est retombée", add(cards(('FRANCE', '9 → 8 %', 'PART DE MARCHÉ', 'r'), ('EUROPE', '3,7 %', 'PART DE MARCHÉ', 'r'), title='4 FACTEURS', mascot='sad'))),
('Quatre facteurs sont en cause', R('67', '67_concession_dacia_facade.mp4', 'Fachada de un concesionario Dacia en Francia (grabar uno mismo si es posible).', 'concession Dacia façade France', GR + ' / ' + PX, lambda: [T('4 FACTEURS', 540, 260, FRAMB, glow=8), ST('SELON AUTO INFOS', 1440, 250, bg=AZUL, col='#ffffff')], '«4 FACTEURS» + sticker de fuente.', '')),
("Et parmi eux, toujours les mêmes", seqgrid('TOUJOURS LES MÊMES', [(lambda x: car(x, 540, .85, 'suv', FRAMB), 'LES CHINOIS'), (lambda x: price_tag(x, 470, '−%', FRAMB), 'LES REMISES'), (lambda x: plug(x, 470, .8), 'L\'ÉLECTRIQUE')])),
# ===================== VERDICT / BALANCE
("Il faut être juste avec Dacia", add(mascot_stage('SOYONS JUSTES', 'DACIA N\'EST PAS EN TRAIN DE MOURIR', 'neutral', flash=True), lambda: LightLeak(0, .9, VERDE, .4))),
("En deux mille vingt-cinq, elle a réalisé la meilleure année de son histoire", R('36', '36_sandero_europe_rue.mp4', 'Varias Sandero en calles europeas (montaje de 3-4 tomas).', 'Dacia Sandero rue Europe, Dacia Sandero 2025', PX + ' / ' + GR + ' / ' + PR,
    lambda: [T('LA MEILLEURE ANNÉE', 540, 150, VERDE, glow=6), ST('2025', 1460, 250, bg=VERDE, col='#04050d')], '«LA MEILLEURE ANNÉE» + sticker 2025.')),
("La Sandero a été, pour la deuxième année consécutive", bignum('289 295', 'SANDERO · Nº 1 EN EUROPE · TOUTES MARQUES · 2025', col=VERDE)),
("Ses voitures gardent une très bonne valeur de revente", add(cards(('VALEUR DE REVENTE', '✓', 'TRÈS BONNE', 'g'), ('REMISES', 'MOINS DE 3 %', 'QUAND D\'AUTRES BRADENT', 'g'), title='SES POINTS FORTS', mascot='smug'))),
("Et elle prépare sa riposte", seqgrid('LA RIPOSTE', [(lambda x: car(x, 540, .85, 'hatch', VERDE), 'HYBRIDE'), (lambda x: car(x, 540, .8, 'mini', VERDE, ev=True), 'SPRING'), (lambda x: car(x, 540, .85, 'suv', VERDE), 'STRIKER')], col=VERDE)),
("Et une partie des hausses de prix est réelle et imposée", nn('scale', 'Une partie des hausses', 'est imposée', col2=HIELO)),
('Personne ne fabrique en deux mille vingt-six', R('73', '73_chaine_montage_moderne.mp4', 'Línea de montaje moderna con electrónica/sensores (stock).', 'chaîne de montage voiture moderne électronique', PX, lambda: [T('PAS AU PRIX DE 2005', 540, 150), ST('2026', 1460, 250, bg=AZUL, col='#ffffff')], '«PAS AU PRIX DE 2005» + sticker 2026.', '')),
("Mais le karma ne s'intéresse pas aux excuses", ttl('LE KARMA S\'INTÉRESSE AUX PROMESSES', 'concession_vide')),
("Car ce que Dacia a perdu, ce n'est pas seulement des ventes", R('37', '37_telephone_comparateur.mp4', 'Mano usando un comparador de autos en el celular (scroll de precios), plano cerrado.', 'comparateur voiture smartphone prix, phone car comparison app', GR + ' / ' + PX,
    lambda: [T('UN RÉFLEXE', 540, 220), ST('IL COMPARE', 1460, 250, bg=FRAMB, col='#ffffff', t_in=.8)], '«UN RÉFLEXE» + sticker «IL COMPARE».')),
("Pendant vingt ans, quand un Français avait un petit budget", add(sc('concession'), lambda: KText('IL ALLAIT CHEZ DACIA', 280, 110, '#ffffff', .2, .1, hl=(3,), box=True), lambda: TagIn('PENDANT 20 ANS', .1, AZUL))),
('Il allait chez Dacia', R('81', '81_client_dacia_cles.mp4', 'Persona recibiendo llaves de un auto en un concesionario (stock).', 'remise des clés voiture concession', PX, lambda: [T('IL ALLAIT CHEZ DACIA', 540, 140), ST('SANS RÉFLÉCHIR', 1440, 250, bg=AZUL, col='#ffffff')], '«IL ALLAIT CHEZ DACIA» + sticker.', '')),
("Aujourd'hui, il compare", R('62', '62_vitrines_concessions_comparer.mp4', 'Persona caminando entre varios concesionarios en una zona comercial, mirando (de espaldas).', 'zone commerciale concessions automobiles, homme regarde voitures', PX + ' / ' + GR, lambda: [T('AUJOURD\'HUI, IL COMPARE', 540, 140), ST('TÉLÉPHONE', 1460, 250, bg=AZUL, col='#ffffff', t_in=.8)], "«AUJOURD'HUI, IL COMPARE» + sticker.", '')),
("Il découvre qu'à quelques centaines d'euros près", montage('À QUELQUES CENTAINES D\'EUROS', [(lambda x: car(x, 640, 1.0, 'mini', FRAMB, ev=True), 'CHINOISE'), (lambda x: car(x, 640, 1.0, 'hatch', '#dce6ff'), 'PEUGEOT'), (lambda x: car(x, 640, 1.0, 'mini', AZUL, ev=True), 'RENAULT')])),
("Et une marque qui perd ce réflexe ne le retrouve presque jamais", stamp_paper('LE RÉFLEXE', '<g transform="translate(760,620)">' + LG(0, 60, 'DACIA ?', 220, '#0c1440') + '</g>', 'PERDU')),
("Dacia vous avait promis l'essentiel au meilleur prix", VS(('hatch', 'PROMIS', 'L\'ESSENTIEL'), ('suv', 'VENDU', 'SUV À 30 000 €'), 'LA PROMESSE', lcol=VERDE, rcol=FRAMB)),
("Elle vous avait promis de ne jamais faire payer le logo", stamp_paper('« PAS DE LOGO À PAYER »', '<g transform="translate(760,620)">' + LG(0, 60, 'LOGO · FINITIONS · CIBLE', 110, '#0c1440') + '</g>', 'TOUT CHANGÉ')),
("Et pendant qu'elle regardait vers le haut, quelqu'un est arrivé par le bas", add(sc('concession'), lambda: DrawLine([(960, 900), (960, 600)], FRAMB, .2, .5, 12, arrow=True), lambda: KText('PAR LE BAS', 250, 160, FRAMB, .5, .1, glow=6, style='pop'))),
("La question maintenant, c'est de savoir si les clients reviendront", add(cu('focus', neural=True, bg='concession_vide'), lambda: KText('REVIENDRONT-ILS ?', 170, 130, '#ffffff', .2, .1, hl=(1,), box=True))),
("La Sandero hybride est affichée à partir de dix-neuf mille neuf cent quatre-vingt-dix euros", BIGC('hatch', VERDE, 'SANDERO HYBRIDE', '19 990 €', 'FINITION EXPRESSION · PRESQUE 20 000 €', 'LA SANDERO HYBRIDE')),
('Presque vingt mille euros pour une petite citadine', R('78', '78_sandero_ville_2026.mp4', 'Sandero actual en ciudad (prensa o grabado).', 'Dacia Sandero 2026 ville', PR + ' / ' + GR, lambda: [T('≈ 20 000 €', 540, 300, FRAMB, glow=10), ST('PETITE CITADINE', 1440, 250, bg=LIMON)], '«≈ 20 000 €» + sticker PETITE CITADINE.', '')),
("Est-ce que la famille qui achetait une Logan", VS(('sedan', 'LOGAN 2005', '7 500 €'), ('hatch', 'SANDERO 2026', '19 990 €'), 'LA MÊME FAMILLE ?', lcol=VERDE, rcol=FRAMB)),
("Ou est-ce qu'elle ira voir, juste à côté, ce que propose BYD", R('38', '38_byd_concession_vitrine.mp4', 'Concesionario BYD en Francia/Europa visto desde la calle, de preferencia de noche con el logo encendido.', 'concession BYD France vitrine nuit', GR + ' / ' + PX,
    lambda: [T('JUSTE À CÔTÉ', 540, 180), ST('BYD', 1460, 250, bg=FRAMB, col='#ffffff')], '«JUSTE À CÔTÉ» + sticker BYD.')),
# ===================== CIERRE
("Et maintenant, c'est à vous", mascot_stage('À VOUS', 'QUELLE DACIA · QUELLE ANNÉE · QUEL PRIX ?', 'smug', screen=[lambda: btn('com', .5), lambda: Rays(960, 560, LIMON, 0, alpha=.18)])),
("Et si vous deviez changer de voiture demain", add(VS(('hatch', 'UNE DACIA', '?'), ('suv', 'UNE CHINOISE', '?'), 'DEMAIN, VOUS PRENEZ QUOI ?', lcol=AZUL, rcol=FRAMB), lambda: Burst(960, 560, LIMON, .4, 200))),
('Dites-le en commentaire', R('65', '65_main_telephone_commentaire.mp4', 'Mano escribiendo en el celular (comentando), plano cerrado, sin pantalla legible.', 'main écrit commentaire smartphone, typing phone close up', GR + ' / ' + PX, lambda: [btn('com', .2), T('DITES-LE EN COMMENTAIRE', 300, 110), ST('ON LIT TOUT', 1460, 860, bg=LIMON, t_in=.8)], 'Botón COMMENTER + título + sticker ON LIT TOUT.', '')),
("Et si vous voulez savoir sur qui tombe le karma la prochaine fois", mascot_stage('ABONNEZ-VOUS', 'LA PROCHAINE MARQUE…', 'smug', screen=[lambda: btn('sub', .3), lambda: Rays(960, 560, FRAMB, 0, alpha=.18)])),
("La prochaine fois, on parle d'un paquet de chips", add(wb('noir'), lambda: Hero('<g transform="translate(960,600)"><path d="M-170,-230 Q0,-270 170,-230 L190,230 Q0,270 -190,230Z" fill="#ff3d7f" stroke="#05060f" stroke-width="8"/>' + LG(0, 40, '???', 170, '#ffffff') + '</g>', .2), lambda: KText('UN PAQUET DE CHIPS', 150, 110, '#ffffff', .3, .1, hl=(3,), box=True), lambda: Stamp('RETIRÉ DES RAYONS', 1450, 820, LIMON, 1.2, -8, 70), lambda: Shake(1.25, .2, 8))),
('Celui que les ados adorent', R('83', '83_rayon_chips_supermarche.mp4', 'Pasillo de papas fritas en un supermercado francés, SIN mostrar marcas legibles (desenfocado).', 'rayon chips supermarché France', GR + ' / ' + PX, lambda: [T('RETIRÉ DES RAYONS', 540, 150, LIMON, glow=6), ST('LA SEMAINE PROCHAINE', 1400, 250, bg=FRAMB, col='#ffffff')], '«RETIRÉ DES RAYONS» + sticker.', 'Desenfoca los logos: la marca no se revela.')),
("Il y a presque trente ans, à Moscou", lambda a, b: film(a, b, 'MOSCOU', sub='1997 · LE BON MARCHÉ PARTAIT TOUT SEUL', tl='ARCHIVES')),
('pendant que les voitures bon marché partaient', R('89', '89_lada_archive_moscou.jpg', 'Lada clásicos en una calle de Moscú en los 90 (Wikimedia, archivo).', 'Lada Moscou années 1990 photo', WK, lambda: [T('PARTAIENT TOUTES SEULES', 540, 140), ST('1997', 1460, 250, bg=LIMON)], '«PARTAIENT TOUTES SEULES» + sticker 1997.', 'Filtro de archivo, zoom lento.')),
('Il en a tiré une marque', R('63', '63_dacia_archive_logan.jpg', 'Foto de archivo de la primera Logan o del lanzamiento de Dacia en Francia (2005).', 'Dacia Logan 2005 lancement France photo', PR + ' / ' + WK, lambda: [T('IL EN A TIRÉ UNE MARQUE', 540, 120), ST('2005', 1460, 250, bg=LIMON)], '«IL EN A TIRÉ UNE MARQUE» + sticker 2005.', 'Filtro de archivo.')),
("Aujourd'hui, la scène se répète", R('39', '39_concession_chinoise_clients.mp4', 'Clientes saliendo de un concesionario de marca china con las llaves, o autos chinos saliendo del lote (stock).', 'concession voiture chinoise clients, BYD showroom customers', PX + ' / ' + GR,
    lambda: [T('MAIS CE NE SONT PLUS DES DACIA', 540, 100), ST('LA SCÈNE SE RÉPÈTE', 1420, 250, bg=LIMON)], '«MAIS CE NE SONT PLUS DES DACIA» + sticker.')),
("Et le chiffre promis au début", add(wb('noir'), lambda: KText('LE CHIFFRE PROMIS', 150, 110, '#ffffff', .1, .1, hl=(2,), box=True), lambda: Counter('11 563 €', 520, 540, 170, VERDE, .5, .8), lambda: KText('2010', 680, 60, '#8fb0ff', .5, .1, x=520), lambda: DrawLine([(800, 540), (1100, 540)], '#ffffff', 1.4, .4, 10, arrow=True), lambda: Counter('22 063 €', 1420, 540, 200, FRAMB, 1.8, 1.2, frm=11563, glow=10), lambda: KText('2026', 700, 60, '#ff8fb6', 1.8, .1, x=1420), lambda: Arc(1420, 540, 300, FRAMB, 3.0, 1.0), lambda: TagIn('SELON AAA DATA', .1, LIMON))),
("Presque le double", add(bignum('x2', 'LE PRIX MOYEN D\'UNE DACIA · 2010 → 2026', col=FRAMB, scrib=True), lambda: Shake(.9, .3, 12))),
("Dacia avait promis une voiture neuve pour le prix d'une occasion", R('40', '40_sandero_route_finale.mp4', 'Dacia alejándose por una carretera al atardecer, toma final (stock o grabado).', 'Dacia route coucher de soleil, voiture s\'éloigne route', GR + ' / ' + PX,
    lambda: [T('LE PRIX D\'UNE CHINOISE', 540, 150), ST('AUJOURD\'HUI', 1460, 250, bg=FRAMB, col='#ffffff')], '«LE PRIX D\'UNE CHINOISE» + sticker «AUJOURD\'HUI».')),
("Parce qu'aucune marque n'est trop grande", add(ttl('ILS L\'ONT CHERCHÉ', 'concession_vide', flash=False), lambda: Rays(960, 540, FRAMB, .3, alpha=.22), lambda: Particles(30, 'dot', LIMON, .2, speed=-70), lambda: btn('sub', 2.5), lambda: TagIn('LA SEMAINE PROCHAINE : UN PAQUET DE CHIPS', 3.0, FRAMB))),
]

CTA_AT = ["Si vous trouvez, vous aussi", "Si cette histoire vous parle", "Et si vous voulez savoir sur qui tombe"]
def build():
    anchors._last[0] = 0
    starts = [find(a)[0] for a, _ in SHOTS]
    chap_idx = {}
    anchors._last[0] = 0
    for a, c in CHAP_AT: chap_idx[find(a)[0]] = c
    anchors._last[0] = 0
    END_T = END + 3.5
    BrandFrame.TOTAL = END_T; BrandFrame.CHAP_T = sorted(t for t, c in chap_idx.items() if c > 0)
    out = []; cur = 0
    for i, (a, f) in enumerate(SHOTS):
        t0 = 0.0 if i == 0 else max(0.0, starts[i] - 0.08)
        t1 = (starts[i + 1] - 0.08) if i + 1 < len(SHOTS) else END_T
        new_chap = False
        for st, c in chap_idx.items():
            if abs(starts[i] - st) < .05: cur = c; new_chap = c > 0
        sh = f(t0, t1); sh.anchor = a
        real = bool(getattr(sh, 'real', None))
        if not real:
            if i % 2 == 0: sh.screen.append(Particles(18, 'dot', HIELO if i % 4 else LIMON, .0, seed=i, speed=40))
            else: sh.screen.append(Sweep(.2, .8, strength=.2))
            if getattr(sh, 'flash', False): sh.screen.append(Wipe())
        else:
            sh.screen.insert(0, Particles(14, 'dot', HIELO if i % 2 else LIMON, .0, seed=i, speed=35, area=(0, 120, 1920, 1000)))
        if new_chap: sh.screen.append(Stinger(CHAPTERS[cur])); sh.stinger = True
        elif any(a.startswith(c) for c in CTA_AT): sh.screen.append(Stinger('ABONNEZ-VOUS')); sh.stinger = True
        sh.screen.append(BrandFrame(cur, t0=t0, real=real))   # marca permanente: también va en la pista de overlays encima de las tomas
        out.append(sh)
    return out

if __name__ == '__main__':
    sh = build()
    tot = sh[-1].t1; real = sum(s.t1 - s.t0 for s in sh if getattr(s, 'real', None))
    print(len(sh), 'planos ·', round(tot, 1), 's · real', round(real, 1), f'({real / tot * 100:.0f} %)')
    r8 = sum(min(s.t1, 480) - s.t0 for s in sh if getattr(s, 'real', None) and s.t0 < 480)
    print('primeros 480 s: real', f'{r8 / 480 * 100:.0f} %', '· planos', sum(1 for s in sh if s.t0 < 480))
    print('largos', [(round(s.t1 - s.t0, 1), s.anchor[:40]) for s in sh if s.t1 - s.t0 > 9])

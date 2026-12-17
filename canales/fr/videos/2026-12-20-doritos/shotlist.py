# Plan de planos — Ils l'ont cherché · Doritos (20-dic-2026) — formato v4 ("dopamínico", aprendido de la referencia de Prime):
# algo nuevo entra cada ~1 s, etiquetas de tema en las esquinas en cada plano, destellos diagonales entre planos,
# íconos que saltan con sonido, cita que se escribe sola, titulares con círculo rojo. 60 % Claude / 40 % editor.
# Tomas del editor SIEMPRE a pantalla completa con paquete encima (rótulo, título, sticker, ícono, bandera, esquinas).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import anchors
from anchors import find, END
sys.path.insert(0, os.path.join(HERE, '..', '..', 'motor', 'produccion'))
from fr_helpers import *
from kit_fr import BrandFrame, Stinger, CHAPTERS, eumap
from kit_v4 import (Pop, Flag, Chip, Slash, Flash, QuoteCard, Headline, Circle, ICON, FLAG, chip_bag, tortilla, triangle_chip,
                    poubelle, etiquette_orange, affichette, bottle)
from engine import text_tile as _tt
from scenes import MAPS

PX = 'Pexels / Pixabay / Mixkit (licencia libre, sin logos de TV)'
GR = 'Grabar uno mismo'
PR = 'Sala de prensa PepsiCo / Frito-Lay (fotos oficiales de prensa, no anuncios)'
WK = 'Wikimedia Commons (licencia CC / dominio público)'
ORANGE = '#ff8a1f'

# ---------------------------------------------------------------- tomas del editor con paquete v4 (todo entra por pasos)
def R(num, fname, desc, buscar, ref, title, st=None, ic=None, flag=None, lw=None, more=(), extra='', tcol='#ffffff'):
    """title: título cinético al centro · st: (texto, color) sticker abajo a la derecha · ic: ícono a la izquierda ·
    flag: bandera a la derecha · lw: (título, subtítulo) rótulo abajo a la izquierda · more: capas extra."""
    def ov():
        Lz = []
        if lw: Lz.append(LW(*lw))
        if title: Lz.append(T(title, 540, 150 if len(title) <= 16 else (120 if len(title) <= 24 else 96), tcol, .35, glow=6 if tcol != '#ffffff' else 0))
        if st:
            _sz = 54 if len(st[0]) <= 16 else 44; _w = _tt(st[0], 'pm', _sz).shape[1] + 60; _x = min(1480, 1850 - _w * .62)
            Lz.append(ST(st[0], _x, 860, size=_sz, bg=st[1] if len(st) > 1 else LIMON, col='#ffffff' if (len(st) > 1 and st[1] in (FRAMB, AZUL, VIOLETA)) else '#04050d', t_in=1.25, rot=-5))
        if ic: Lz.append(Pop(ic, 250, 560, 2.0, .9))
        if flag: Lz.append(Flag(flag, 1680, 560, 2.5, .9))
        Lz += [f() for f in more]
        return Lz
    bits = []
    if lw: bits.append(f'rótulo «{lw[0]} · {lw[1]}» abajo a la izquierda')
    if title: bits.append(f'título cinético «{title}» al centro')
    if st: bits.append(f'sticker «{st[0]}» abajo a la derecha')
    if ic: bits.append(f'ícono que salta a la izquierda ({ic})')
    if flag: bits.append(f'bandera ({flag.upper()}) a la derecha')
    return RM(num, fname, desc, buscar, ref, 'imprescindible', ov=ov, encima='; '.join(bits) + '; esquinas de marca y partículas.', extra=extra)

def BAG(title, sub, col=FRAMB, grams='', extra=(), label='CHIPS'):
    return hero(chip_bag(960, 640, 1.6, col, label, grams), title, sub, LIMON, extra=list(extra))
def SHRINK(a_g, b_g, title, sub, price='', kind='bag'):
    """Dos paquetes: el de antes y el más chico, con contador de gramos."""
    def f(t0, t1):
        if kind == 'bottle': lays = [Hero(bottle(600, 600, 1.4, '#ffe14d', a_g), .2), Hero(bottle(1320, 640, 1.2, FRAMB, b_g), .9)]
        else: lays = [Hero(chip_bag(600, 600, 1.35, '#ffb02e', 'AVANT', a_g), .2), Hero(chip_bag(1320, 620, 1.22, FRAMB, 'APRÈS', b_g, small=1.0), .9)]
        sh = Shot(t0, t1, bgplate('grid'), [Rays(960, 600, AZUL, 0, alpha=.12, world=True)] + lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), name='shrink')
        sh.kind = 'board'; sh.nosplit = True
        sh.screen += [KText(title, 120, 96, '#ffffff', .05, .08, glow=5), KText(sub, 930, 46, LIMON, 1.6, .05, font='sgb', shadow=6),
                      DrawLine([(820, 600), (1100, 600)], '#ffffff', 1.2, .4, 10, arrow=True), Burst(1320, 620, FRAMB, 1.0, 180)]
        if price: sh.screen.append(Stamp(price, 960, 330, FRAMB, 1.8, -7, 80))
        return sh
    return f
def VS2(l, r, title, lcol=AZUL, rcol=FRAMB):
    """Dos fichas grandes con la mascota en medio (formato comparación)."""
    return cards(l, r, title=title, mascot='smug')
def QUOTE(text, author, bg='noir', extra=()):
    def f(t0, t1):
        sh = Shot(t0, t1, plate_tex(bg) if bg in ('noir', 'papel', 'grille', 'mapa') else bgplate(bg), [Rays(960, 540, FRAMB, 0, alpha=.10, world=True)], cam=(1.0, 1.04, (.5, .5), (.5, .5)), name='quote')
        sh.kind = 'board'; sh.nosplit = True
        sh.screen += [QuoteCard(text, author, .25)] + [g() for g in extra]
        return sh
    return f
def NEWS(kicker, title, sub='', bg='papel', extra=()):
    def f(t0, t1):
        sh = Shot(t0, t1, plate_tex(bg), [], cam=(1.0, 1.06, (.5, .5), (.5, .5)), name='news'); sh.kind = 'board'; sh.nosplit = True
        sh.screen += Headline(kicker, title, .2, True, 960, 520)
        if sub: sh.screen.append(KText(sub, 880, 44, '#0c1440' if bg == 'papel' else LIMON, 1.6, .05, font='sgb'))
        sh.screen += [g() for g in extra]
        return sh
    return f
def SCN(bg, title='', sub='', svg=(), extra=(), tcol='#ffffff'):
    """Fondo ilustrado + objetos que saltan uno por uno + título."""
    def f(t0, t1):
        lays = [Hero(s, .25 + i * .7) for i, s in enumerate(svg)]
        sh = Shot(t0, t1, bgplate(bg), lays, cam=(1.0, 1.07, (.5, .5), (.5, .5)), name='scn'); sh.kind = 'board'
        if title: sh.screen.append(KText(title, 170 if bg not in ('rayon', 'rayon_vide') else 200, 104, tcol, .1, .08, hl=(len(title.split()) - 1,), box=True))
        if sub: sh.screen.append(KText(sub, 960, 44, LIMON, .8, .05, font='sgb', shadow=8))
        sh.screen += [g() for g in extra]
        return sh
    return f
def S(anchor, f, l=None, r=None): return (anchor, f, l, r)

CHAP_AT = [("Jeudi huit octobre deux mille vingt-six", 0), ("Erreur numéro un", 1), ("Erreur numéro deux", 2), ("Erreur numéro trois", 3), ("C'est là que le karma commence", 4), ("Il faut être juste avec PepsiCo", 5)]
CTA_AT = ["Si vous avez déjà regardé le prix", "Si cette histoire vous ouvre les yeux", "Et si vous voulez savoir qui sera le prochain"]

SHOTS = [
# ===================== GANCHO (0:00–1:10): titular del día de resultados, paquete que se encoge, cifras, tarjeta de promesa
S("Jeudi huit octobre deux mille vingt-six", add(SCN('bourse', '', '', []), lambda: Countdown(3, .2), lambda: KText('JEUDI 8 OCTOBRE 2026', 960, 120, '#ffffff', 1.4, .09, hl=(3,), glow=5, underline=True)), 'Résultats', 'PepsiCo'),
S("PepsiCo, le géant américain qui fabrique les Doritos", R('01', '01_pepsico_siege_purchase.jpg', 'Sede de PepsiCo (Purchase, Nueva York) — foto de prensa o Wikimedia, con zoom lento.', 'PepsiCo headquarters Purchase New York photo', WK + ' / ' + PR, 'LE GÉANT AMÉRICAIN', st=('DORITOS · LAY\'S · PEPSI',), ic='factory', flag='us', lw=('PEPSICO', 'PURCHASE · NEW YORK')), 'Géant', 'États-Unis'),
S("présente ses résultats", R('02', '02_bourse_ecran_chiffres.mp4', 'Pantallas de bolsa con cifras / gráficos financieros en movimiento (stock, sin logos de cadenas de TV).', 'stock market screen numbers, bourse écran chiffres', PX, 'LES RÉSULTATS', st=('8 OCTOBRE 2026', AZUL), ic='up'), 'Bourse', 'Résultats'),
S("Et au milieu des chiffres, une annonce passe presque inaperçue", add(SCN('bourse', 'PRESQUE INAPERÇUE'), lambda: Pop('eye', 1640, 300, .9, 1.1), lambda: Circle(960, 520, 520, 220, FRAMB, 1.6, .5)), 'Annonce'),
S("Le prix des Doritos va remonter", add(BAG('LE PRIX VA REMONTER', 'ANNONCE DU 8 OCTOBRE 2026', FRAMB, extra=[lambda: Pop('up', 1600, 360, .7, 1.4), lambda: Flash(.0), lambda: Shake(.75, .25, 12)]), lambda: Stamp('↑ PRIX', 520, 360, FRAMB, 1.0, -8, 90)), 'Prix', 'Hausse'),
S("Huit mois plus tôt", add(wb('noir'), lambda: Counter('8', 960, 450, 300, '#ffffff', .2, .7, glow=8), lambda: KText('MOIS PLUS TÔT', 720, 80, LIMON, .8, .08), lambda: Pop('clock', 1500, 520, 1.0, 1.0)), 'Février 2026'),
S("Elle avait baissé ses prix de près de quinze pour cent", bignum('−15 %', 'BAISSE DES PRIX · FÉVRIER 2026 · DORITOS, LAY\'S, CHEETOS…', col=VERDE, extra=[lambda: Pop('down', 1580, 820, .9, 1.0, col2=VERDE), lambda: Flash(.0)]), 'Prix', 'Baisse'),
S("Pour une raison qu'elle avait elle-même avouée", R('03', '03_caisse_supermarche_ticket.mp4', 'Cajera / cliente pagando en una caja de supermercado, ticket saliendo (stock, sin caras claras).', 'caisse supermarché ticket, supermarket checkout receipt', PX, 'AVOUÉ', st=('« À BOUT »', FRAMB), ic='warn'), 'Aveu'),
S("ses clients ne pouvaient plus suivre", add(mascot_stage('ILS N\'EN PEUVENT PLUS', 'L\'AVEU DE PEPSICO', 'shock'), lambda: Pop('money', 560, 700, .8, 1.0), lambda: Pop('x', 1360, 700, 1.4, .9)), 'Clients'),
S("Baisser les prix parce que plus personne n'achète", add(SHRINK('PRIX ↓', 'VENTES ?', 'BAISSER LES PRIX…', 'PARCE QUE PLUS PERSONNE N\'ACHÈTE')), 'Le cercle'),
S("Puis les remonter alors que les ventes ne repartent toujours pas", add(lambda a, b: linechart(a, b, 'PRIX DES DORITOS · 2022 → 2026', [.35, .85, .95, .55, .7], ['2022', '2023', '2025', 'FÉV. 2026', 'OCT. 2026'], source='Hausses, baisse de février, nouvelle hausse en octobre', marks=[(3, '−15 %'), (4, '↑')]), lambda: Pop('q', 1700, 300, 2.0, .9)), 'Le cercle', 'Volumes'),
S("Aujourd'hui, on vous raconte comment le chips né de tortillas", add(SCN('parc', 'NÉ À LA POUBELLE', '', [poubelle(960, 760, 1.3), tortilla(960, 620, 1.0, True)]), lambda: Pop('chip', 1500, 520, 1.6, 1.0)), 'Histoire'),
S("est devenu un produit qu'on hésite à mettre dans son caddie", R('04', '04_main_hesite_rayon_chips.mp4', 'Mano que toma un paquete de chips en el súper y lo vuelve a dejar en el estante (grabar uno mismo, marcas desenfocadas).', 'main repose paquet chips rayon, hand puts back chips shelf', GR + ' / ' + PX, 'ON HÉSITE', st=('DANS LE CADDIE',), ic='cart', lw=('RAYON CHIPS', 'FRANCE · 2026')), 'Caddie'),
S("Et pourquoi le karma le rattrape enfin", bignum('KARMA', 'ET POURQUOI IL RATTRAPE ENFIN LES DORITOS', col='#ffffff', leak=FRAMB), 'Karma'),
S("Restez jusqu'à la fin", QUOTE('La phrase exacte qu\'un porte-parole a trouvée pour expliquer pourquoi il y avait moins de chips dans votre paquet…', 'À la fin de la vidéo', extra=[lambda: Pop('q', 1720, 300, 2.5, 1.0)]), 'À la fin'),
S("Vous allez l'adorer", add(mascot_stage('VOUS ALLEZ ADORER', 'PROMIS', 'smug'), lambda: Pop('heart', 600, 640, .5, 1.0), lambda: Pop('bubble', 1320, 600, 1.0, .9)), 'Promis'),
S("Mais d'abord, il faut remonter à l'endroit le plus improbable", ttl('UN ENDROIT IMPROBABLE', 'parc'), 'Histoire'),
S("Un parc d'attractions", add(SCN('parc', 'UN PARC D\'ATTRACTIONS'), lambda: Stamp('?!', 1500, 700, LIMON, .6, -6, 140)), 'Histoire', '1955'),
# ===================== HISTORIA
S("Mille neuf cent cinquante-cinq, en Californie", lambda a, b: usmap(a, b, states=[('California', '#ff3d7f', .2)], pins=[('anaheim', 'ANAHEIM · 1955', .6)], label='CALIFORNIE · 1955'), 'Histoire', '1955'),
S("Disneyland vient d'ouvrir", R('05', '05_disneyland_1955_archive.jpg', 'Foto de ARCHIVO de Disneyland en 1955 (dominio público / Wikimedia) — entrada o calle principal. Sin personajes.', 'Disneyland 1955 opening photo archive public domain', WK, '1955', st=('PARC D\'ATTRACTIONS',), ic='pin', flag='us', lw=('ANAHEIM', 'CALIFORNIE · 1955'), extra='Filtro de archivo (grano, color lavado).'), 'Histoire', 'Archive'),
S("Dans le quartier du Far West, une entreprise de snacks, Frito", add(SCN('parc', 'FRITO', 'UNE ENTREPRISE DE SNACKS', [chip_bag(960, 640, 1.2, '#ffb02e', 'FRITO')]), lambda: Pop('store', 1500, 520, 1.2, 1.0)), 'Histoire', 'Frito'),
S("La Casa de Fritos", R('06', '06_restaurant_mexicain_vintage.jpg', 'Restaurante mexicano estilo años 50 / foto de archivo de la Casa de Fritos si existe en Wikimedia; si no, restaurante mexicano vintage genérico.', 'Casa de Fritos Disneyland 1955 photo, vintage mexican restaurant', WK + ' / ' + PX, 'LA CASA DE FRITOS', st=('RESTAURANT MEXICAIN',), ic='store', lw=('DISNEYLAND', 'FRONTIERLAND · 1955')), 'Restaurant'),
S("Au menu : tamales, enchiladas, riz, haricots", seqgrid('AU MENU', [(lambda x: '<g transform="translate(XX,470)"><ellipse rx="90" ry="40" fill="#f0d28a" stroke="#05060f" stroke-width="5"/></g>'.replace('XX', str(x)), 'TAMALES'), (lambda x: '<g transform="translate(XX,470)"><rect x="-90" y="-35" width="180" height="70" rx="30" fill="#ff8a1f" stroke="#05060f" stroke-width="5"/></g>'.replace('XX', str(x)), 'ENCHILADAS'), (lambda x: '<g transform="translate(XX,470)"><ellipse rx="85" ry="45" fill="#f4f1ff" stroke="#05060f" stroke-width="5"/></g>'.replace('XX', str(x)), 'RIZ'), (lambda x: '<g transform="translate(XX,470)"><ellipse rx="85" ry="45" fill="#8a3b1f" stroke="#05060f" stroke-width="5"/></g>'.replace('XX', str(x)), 'HARICOTS')]), 'Menu'),
S("Et des tortillas. Beaucoup de tortillas", add(SCN('cantina', 'BEAUCOUP DE TORTILLAS', '', [tortilla(960, 800, 1.3), tortilla(960, 740, 1.3), tortilla(960, 680, 1.3), tortilla(960, 620, 1.3), tortilla(960, 560, 1.3)]), lambda: Pop('excl', 1600, 520, 3.0, .8)), 'Tortillas'),
S("Le problème, c'est qu'à la fin de la journée", R('07', '07_tortillas_pile.mp4', 'Pila de tortillas de maíz en una cocina (primer plano, stock).', 'pile tortillas maïs cuisine, corn tortillas stack close up', PX, 'FIN DE JOURNÉE', st=('INVENDUES',), ic='clock'), 'Tortillas'),
S("deviennent dures. Et elles finissent à la poubelle", add(SCN('cantina', 'À LA POUBELLE', '', [poubelle(960, 780, 1.6), tortilla(900, 560, .8, True), tortilla(1040, 480, .7, True)]), lambda: Stamp('GÂCHIS', 1450, 360, FRAMB, 1.6, -8, 90)), 'Déchet'),
S("Un jour, un commercial du fournisseur de tortillas voit ce gâchis", add(SCN('cantina', 'UN COMMERCIAL', 'DU FOURNISSEUR DE TORTILLAS', [poubelle(960, 780, 1.3), tortilla(960, 600, .9, True)]), lambda: Pop('eye', 1500, 520, .9, 1.0), lambda: Pop('bubble', 420, 520, 1.6, .9)), 'Idée'),
S("Pourquoi ne pas les couper en triangles", seqgrid('L\'IDÉE', [(lambda x: f'<g transform="translate({x},470)"><ellipse rx="100" ry="30" fill="#f0d28a" stroke="#05060f" stroke-width="5"/></g>', 'COUPER'), (lambda x: f'<g transform="translate({x},470)"><path d="M-80,60 L0,-60 L80,60Z" fill="#f0d28a" stroke="#05060f" stroke-width="5"/></g>', 'EN TRIANGLES'), (lambda x: ICON('fire', x, 470, .9), 'FRIRE'), (lambda x: triangle_chip(x, 470, 1.3), 'ASSAISONNER')], col=LIMON), 'Idée', 'Recette'),
S('les frire et les assaisonner', R('49', '49_friteuse_chips.mp4', 'Chips/triángulos de tortilla friéndose en aceite (primer plano, stock).', 'friture chips tortilla huile, frying tortilla chips oil', PX, 'FRIRE · ASSAISONNER', st=('LA RECETTE',), ic='fire'), 'Recette', 'Triangles'),
S("Les clients adorent", add(SCN('cantina', 'LES CLIENTS ADORENT', '', [triangle_chip(760, 560, 1.4, -15), triangle_chip(960, 520, 1.6, 10), triangle_chip(1160, 580, 1.4, 30)]), lambda: Pop('heart', 1600, 380, 1.4, 1.0), lambda: Burst(960, 540, LIMON, 1.0, 260)), 'Succès'),
S("Ces petits triangles croustillants finissent même par remplacer", R('08', '08_chips_tortilla_assiette.mp4', 'Chips de tortilla triangulares en un plato o canasta (primer plano, stock, sin marca).', 'tortilla chips plate close up, chips tortilla assiette', PX + ' / ' + GR, 'TRIANGLES CROUSTILLANTS', st=('OFFERTS AVEC LE REPAS',), ic='chip'), 'Succès'),
S("En mille neuf cent soixante-quatre, un cadre marketing de Frito-Lay, Arch West", add(mascot_stage('ARCH WEST', 'CADRE MARKETING · FRITO-LAY · 1964', 'smug'), lambda: Pop('chip', 600, 660, .8, 1.0), lambda: Flag('us', 1320, 640, 1.4, .9)), 'Arch West', '1964'),
S("Il goûte. Il comprend tout de suite", add(mascot_stage('IL COMPREND', 'TOUT DE SUITE', 'shock'), lambda: Pop('chip', 600, 640, .3, 1.0), lambda: Pop('up', 1320, 640, 1.0, 1.0), lambda: Flash(.9)), 'Déclic'),
S("Deux ans plus tard, en mille neuf cent soixante-six", add(lambda a, b: usmap(a, b, states=[(s, '#ff3d7f', .15 + i * .025) for i, s in enumerate(sorted(MAPS['us']))], label='1966 · TOUS LES ÉTATS-UNIS'), lambda: Counter('1966', 1650, 880, 90, LIMON, .2, .8, frm=1964)), 'Doritos', '1966'),
S('les Doritos sont vendus dans tous les États-Unis', R('50', '50_epicerie_americaine_annees60.jpg', 'Foto de archivo de un supermercado estadounidense de los años 60 (Wikimedia / dominio público).', '1960s american grocery store photo archive', WK, 'TOUS LES ÉTATS-UNIS', st=('1966',), ic='cart', flag='us', extra='Filtro de archivo.'), 'Doritos', '1966'),
S("Le premier chips de tortilla disponible dans tout le pays", BAG('LE PREMIER', 'CHIPS DE TORTILLA DANS TOUT LE PAYS', '#ffb02e', extra=[lambda: Stamp('Nº 1', 1500, 330, LIMON, .9, -8, 100)]), 'Doritos', 'Premier'),
S("Précision importante : il existe une autre version de l'histoire", add(stamp_paper('UNE AUTRE VERSION', ICON('doc', 760, 620, 2.0), '?', 'Selon Associated Press'), lambda: Pop('q', 1500, 400, 1.0, 1.0)), 'Histoire', 'Autre version'),
S("Selon l'agence Associated Press, Arch West aurait découvert", lambda a, b: usmap(a, b, states=[('California', '#7b5cff', .2)], pins=[('sandiego', 'SAN DIEGO ?', .6)], label='DISNEYLAND OU SAN DIEGO ?'), 'Histoire', 'Selon AP'),
S("Même Frito-Lay n'a jamais vraiment tranché", add(nn('scale', 'Frito-Lay n\'a', 'jamais tranché', col2=LIMON)), 'Mystère'),
S("Arch West a tellement aimé son invention", R('09', '09_cimetiere_tombe_fleurs.mp4', 'Cementerio tranquilo / tumba con flores, de día (stock, sin nombres legibles).', 'cimetière tombe fleurs, cemetery grave flowers', PX, 'À SA MORT', st=('2011 · 97 ANS',), lw=('ARCH WEST', '1922 – 2011')), 'Arch West', 'Hommage'),
S("sa famille a jeté des Doritos dans sa tombe", add(SCN('parc', 'DES DORITOS DANS SA TOMBE', '', [triangle_chip(800, 600, 1.2, -20), triangle_chip(960, 650, 1.3, 15), triangle_chip(1120, 590, 1.2, 40)]), lambda: Pop('heart', 1600, 400, 1.2, 1.0)), 'Hommage', 'Selon la presse'),
S("Sa fille avait prévenu la presse : il va adorer", QUOTE('Il va adorer.', 'Sa fille, à la presse (2011)', extra=[lambda: Pop('heart', 1500, 760, 1.4, .9)]), 'Hommage'),
S("Le nom vient de l'espagnol. Doradito", add(wb('noir'), lambda: KText('DORADITO', 400, 220, LIMON, .2, .1, glow=10, style='pop'), lambda: KText('« LES PETITES CHOSES DORÉES »', 650, 60, '#ffffff', 1.0, .06, font='sgb'), lambda: Flag('mx', 1650, 300, 1.4, .9), lambda: Particles(30, 'dot', LIMON, .2, speed=-60)), 'Le nom', 'Espagnol'),
S('Les petites choses dorées', R('51', '51_chips_dorees_gros_plan.mp4', 'Primer plano de chips dorados cayendo o girando con buena luz (stock o grabado, sin marca).', 'golden tortilla chips falling slow motion', PX + ' / ' + GR, 'DORÉES', st=('PETITES CHOSES',), ic='chip'), 'Le nom', 'Doré'),
S("Et en mille neuf cent soixante-douze arrive la saveur qui va tout changer", add(BAG('1972', 'LA SAVEUR QUI VA TOUT CHANGER', ORANGE, extra=[lambda: Stamp('FROMAGE NACHO', 1450, 330, LIMON, 1.0, -8, 70)])), 'Saveur', '1972'),
S("Cette poudre orange qui reste sur les doigts", R('10', '10_doigts_poudre_orange.mp4', 'Primer plano de dedos con polvo naranja de chips de queso (grabar uno mismo, sin marca visible).', 'doigts poudre orange chips fromage, cheesy fingers orange dust close up', GR + ' / ' + PX, 'LA POUDRE ORANGE', st=('SUR LES DOIGTS', ORANGE), ic='chip'), 'Saveur', 'Nº 1 des ventes'),
S("Encore aujourd'hui, c'est la saveur la plus vendue de la marque", bignum('Nº 1', 'FROMAGE NACHO · ENCORE AUJOURD\'HUI LA SAVEUR LA PLUS VENDUE', col=ORANGE, extra=[lambda: Pop('fire', 1600, 820, .9, .9)]), 'Saveur'),
S("Retenez bien ce point de départ", add(stamp_paper('LE POINT DE DÉPART', poubelle(760, 660, 1.2), 'UN DÉCHET', 'Un produit qui ne valait plus rien')), 'À retenir'),
S("C'était le snack populaire par excellence", seqgrid('LE SNACK POPULAIRE', [(lambda x: ICON('euro', x, 470, 1.0), 'PAS CHER'), (lambda x: ICON('heart', x, 470, 1.0), 'FUN'), (lambda x: triangle_chip(x, 470, 1.5), 'À PARTAGER')], col=VERDE), 'Populaire'),
S("Si vous avez déjà regardé le prix d'un paquet de chips", add(mascot_stage('ABONNEZ-VOUS', 'UNE MARQUE GÉANTE PASSE À LA CAISSE CHAQUE SEMAINE', 'smug', screen=[lambda: btn('sub', .6), lambda: Rays(960, 560, FRAMB, 0, alpha=.15)]), lambda: Pop('chips', 560, 680, 1.2, .8)), 'Abonnez-vous'),
# ===================== FRANCIA
S("Et en France, ce triangle orange a trouvé sa place", lambda a, b: frmap(a, b, label='EN FRANCE', flash=True, pins=[('paris', 'PARIS', '#ff8a1f', .5), ('lyon', 'LYON', '#ff8a1f', .8), ('marseille', 'MARSEILLE', '#ff8a1f', 1.1), ('lille', 'LILLE', '#ff8a1f', 1.4)]), 'France'),
S('La soirée devant un match', R('83', '83_amis_match_tele_chips.mp4', 'Amigos viendo un partido en la tele con snacks (de espaldas, pantalla desenfocada, sin logos de TV).', 'amis regardent match télé chips, friends watching game snacks', PX, 'LA SOIRÉE MATCH', st=('LE TRIANGLE ORANGE',), ic='heart', flag='fr'), 'France', 'Apéro'),
S("L'apéro entre potes", R('11', '11_apero_amis_chips.mp4', 'Amigos en un apéro en casa con bols de chips y bebidas (stock, de espaldas o desenfocados, sin marcas).', 'apéro amis chips, friends party snacks table', PX, 'L\'APÉRO ENTRE POTES', st=('SAMEDI SOIR',), ic='heart', flag='fr'), 'France', 'Apéro'),
S('Le paquet géant ouvert au milieu de la table', R('84', '84_table_anniversaire_snacks.mp4', 'Mesa de cumpleaños con bols de chips y snacks (stock, sin caras).', 'table anniversaire chips snacks, birthday party table snacks', PX, 'LE PAQUET GÉANT', st=('ANNIVERSAIRE',), ic='fire'), 'France', 'Fête'),
S("Le guacamole maison qu'on prépare juste pour avoir une excuse", R('12', '12_guacamole_chips_tortilla.mp4', 'Bol de guacamole con chips de tortilla mojándose (primer plano, stock o grabado).', 'guacamole chips tortilla dip close up', PX + ' / ' + GR, 'LE GUACAMOLE MAISON', st=('UNE EXCUSE', VERDE), ic='chip'), 'France', 'Apéro'),
S("PepsiCo France vend chez nous les Lay's, les Bénénuts, et bien sûr les Doritos", seqgrid('PEPSICO FRANCE', [(lambda x: chip_bag(x, 480, .8, '#ffe14d', 'LAY\'S'), ''), (lambda x: chip_bag(x, 480, .8, '#4f7dff', 'BÉNÉNUTS'), ''), (lambda x: chip_bag(x, 480, .8, ORANGE, 'DORITOS'), '')]), 'PepsiCo France'),
S('et bien sûr les Doritos', R('87', '87_rayon_chips_pepsico_france.mp4', 'Estante francés con paquetes de chips de varias marcas del grupo (grabar uno mismo).', "rayon chips Lay's Doritos France supermarché", GR, 'ET BIEN SÛR', st=('LES DORITOS', FRAMB), ic='chips', flag='fr'), 'PepsiCo France', None),
S("Et selon le magazine LSA, le marché français des chips se rapproche du milliard", bignum('≈ 1 MD €', 'LE MARCHÉ FRANÇAIS DES CHIPS · SELON LSA', col=LIMON, extra=[lambda: Pop('money', 1600, 820, 1.0, 1.0), lambda: Particles(30, 'dot', LIMON, .3, speed=-80)]), 'Marché', 'Selon LSA'),
S("PepsiCo a même fait des Doritos sa grande arme pour séduire les plus jeunes", R('13', '13_jeunes_smartphones_snack.mp4', 'Grupo de jóvenes (de espaldas o desenfocados) con celulares y snacks (stock).', 'jeunes smartphones snack, gen z friends phones', PX, 'SÉDUIRE LES JEUNES', st=('GÉNÉRATION Z', VIOLETA), ic='phone'), 'Génération Z'),
S("Selon LSA, son ambition affichée était d'en faire la marque préférée", add(cards(('AMBITION', 'Nº 1', 'MARQUE PRÉFÉRÉE', 'y'), ('CIBLE', 'GÉNÉRATION Z', 'SELON LSA', 'b'), title='L\'AMBITION', mascot='smug')), 'Génération Z', 'Selon LSA'),
S("En deux mille vingt-cinq, il ouvre une expérience Doritos à Disneyland Paris", R('14', '14_parc_attractions_france_nuit.mp4', 'Parque de atracciones de noche (luces, atracciones) — stock genérico, SIN castillo ni personajes de Disney.', 'parc d\'attractions nuit lumières, amusement park night lights', PX, 'DISNEYLAND PARIS', st=('2025',), ic='pin', flag='fr', lw=('EXPÉRIENCE DORITOS', 'MARNE-LA-VALLÉE · 2025')), 'Disneyland Paris', '2025'),
S("En deux mille vingt-six, il lance un menu Doritos avec KFC dans vingt-sept pays", add((lambda a, b: eumap(a, b, hl=[(i, '#ff8a1f', .1 + k * .04) for k, i in enumerate(['250', '276', '724', '380', '826', '056', '528', '756', '040', '616', '203', '348', '620', '372', '208', '752', '578', '246'])], label='27 PAYS D\'EUROPE')), lambda: Counter('27', 1640, 840, 140, LIMON, .2, 1.0, glow=8)), 'Europe', '2026'),
S("dans vingt-sept pays d'Europe", R('52', '52_comptoir_fast_food_europe.mp4', 'Mostrador de un restaurante de comida rápida en Europa (stock, logos desenfocados).', 'fast food counter Europe, comptoir restauration rapide', PX, 'UN MENU DORITOS', st=('27 PAYS',), ic='store'), 'Europe', '2026'),
S("Le petit chips de Disneyland est devenu une marque mondiale", add(lambda a, b: worldmap(a, b, hl=[('840', '#ff8a1f', .2, '', ''), ('250', '#ff8a1f', .4, '', ''), ('484', '#ff8a1f', .6, '', ''), ('076', '#ff8a1f', .8, '', ''), ('156', '#ff8a1f', 1.0, '', ''), ('036', '#ff8a1f', 1.2, '', '')], label='UNE MARQUE MONDIALE')), 'Monde'),
S("Et c'est justement au sommet que PepsiCo va commettre trois erreurs", add(seqgrid('AU SOMMET…', [(lambda x: f'<g transform="translate({x},470)">' + LG(0, 70, '1', 230, FRAMB) + '</g>', 'ERREUR'), (lambda x: f'<g transform="translate({x},470)">' + LG(0, 70, '2', 230, FRAMB) + '</g>', 'ERREUR'), (lambda x: f'<g transform="translate({x},470)">' + LG(0, 70, '3', 230, FRAMB) + '</g>', 'ERREUR')], col=FRAMB)), '3 erreurs'),
# ===================== ERREUR 1 — papel crema
S("Erreur numéro un : faire payer tant que ça passe", add(stamp_paper('ERREUR Nº 1', ICON('euro', 760, 620, 2.2), 'TANT QUE ÇA PASSE', 'Faire payer'), lambda: Wipe((AZUL, FRAMB))), 'Erreur 1', 'Prix'),
S("Deux mille vingt-deux. L'inflation explose", bignum('2022', 'L\'INFLATION EXPLOSE', col=FRAMB, frm=2000, extra=[lambda: Pop('up', 1600, 820, .8, 1.0, col2=FRAMB), lambda: Shake(.6, .2, 10)]), 'Inflation', '2022'),
S("Le maïs, l'huile, l'énergie, les emballages, le transport", seqgrid('TOUT AUGMENTE', [(lambda x: f'<g transform="translate({x},470)"><ellipse rx="40" ry="90" fill="#ffe14d" stroke="#05060f" stroke-width="5"/></g>', 'MAÏS'), (lambda x: f'<g transform="translate({x},470)"><path d="M-30,-80 H30 V-50 L50,-20 V90 H-50 V-20 L-30,-50Z" fill="#e0c050" stroke="#05060f" stroke-width="5"/></g>', 'HUILE'), (lambda x: ICON('fire', x, 470, .9), 'ÉNERGIE'), (lambda x: f'<g transform="translate({x},470)"><rect x="-90" y="-50" width="120" height="80" fill="#4f7dff" stroke="#05060f" stroke-width="5"/><rect x="30" y="-20" width="60" height="50" fill="#7b5cff" stroke="#05060f" stroke-width="5"/><circle cx="-50" cy="45" r="18" fill="#05060f"/><circle cx="55" cy="45" r="18" fill="#05060f"/></g>', 'TRANSPORT')], col=FRAMB), 'Inflation', 'Coûts'),
S("Tout augmente. Personne ne le nie", R('15', '15_champ_mais_recolte.mp4', 'Campo de maíz / cosecha de maíz con maquinaria (stock).', 'champ maïs récolte, corn field harvest', PX, 'TOUT AUGMENTE', st=('PERSONNE NE LE NIE',), ic='up'), 'Inflation'),
S("Mais regardez comment PepsiCo réagit", add(cu('focus', neural=True, bg='bourse'), lambda: KText('REGARDEZ BIEN', 180, 120, '#ffffff', .1, .1, hl=(1,), box=True), lambda: Pop('eye', 1640, 560, .8, 1.0)), 'PepsiCo'),
S("D'après l'agence Associated Press, en deux mille vingt-deux et deux mille vingt-trois", add(lambda a, b: bars(a, b, 'HAUSSES DE PRIX PEPSICO · PAR TRIMESTRE', [(f'T{q}', 10.5 + (k % 3) * 1.2, '#ff3d7f', '+10 %') for k, q in enumerate(['1·22', '2·22', '3·22', '4·22', '1·23', '2·23', '3·23', '4·23'])], source='Plus de +10 % huit trimestres d\'affilée · selon Associated Press')), 'Prix', 'Selon AP'),
S("Deux ans de hausses à deux chiffres", add(bignum('8', 'TRIMESTRES D\'AFFILÉE À PLUS DE +10 %', col=FRAMB, scrib=True, extra=[lambda: Shake(.8, .25, 12)])), 'Prix', '2022-2023'),
S('Sans interruption', R('53', '53_etiquettes_prix_changees.mp4', 'Empleado cambiando etiquetas de precio en un estante (stock).', 'changer étiquettes prix rayon, relabeling prices shelf', PX, 'SANS INTERRUPTION', st=('2 ANS',), ic='up'), 'Prix', '2022-2023'),
S("Et le plus incroyable, c'est que ça marche", add(mascot_stage('ÇA MARCHE', 'AU DÉBUT', 'smug'), lambda: Pop('check', 560, 660, .6, 1.0), lambda: Pop('money', 1360, 660, 1.2, .9)), 'Au début'),
S("Les clients râlent, mais ils continuent d'acheter", R('16', '16_clients_caisse_file.mp4', 'Fila de clientes en las cajas de un supermercado (stock, de espaldas).', 'file caisses supermarché clients, supermarket checkout queue', PX, 'ILS RÂLENT…', st=('MAIS ILS ACHÈTENT',), ic='cart'), 'Clients'),
S("Alors en deux mille vingt-trois, selon Reuteurs, PepsiCo relève trois fois", add(seqgrid('PRÉVISIONS RELEVÉES · 2023', [(lambda x: ICON('up', x, 470, 1.0), '1'), (lambda x: ICON('up', x, 470, 1.0), '2'), (lambda x: ICON('up', x, 470, 1.0), '3')], col=VERDE), lambda: KText('SELON REUTERS', 900, 40, LIMON, 2.4, .05, font='sgb')), 'Bénéfices', 'Selon Reuters'),
S("Et annonce de nouvelles hausses de prix pour l'année suivante", add(stamp_paper('NOUVELLES HAUSSES', ICON('up', 760, 620, 2.2, col2=FRAMB), '« MODESTES »', 'Pour l\'année suivante')), 'Prix', '2024'),
S('Qualifiées de modestes', R('54', '54_reunion_resultats_bureau.mp4', 'Reunión de presentación de resultados en una oficina, gráficos en pantalla (stock, sin caras).', 'business meeting results presentation charts', PX, '« MODESTES »', st=('NOUVELLES HAUSSES',), ic='money'), 'Bénéfices', 'Prévisions'),
S("Mais augmenter le prix affiché, ça se voit", R('17', '17_etiquette_prix_rayon.mp4', 'Primer plano de etiquetas de precio en el estante de un súper (grabar uno mismo).', 'étiquette prix rayon supermarché gros plan, shelf price tag close up', GR + ' / ' + PX, 'ÇA SE VOIT', st=('ÇA FAIT RÂLER', FRAMB), ic='eye'), 'Prix affiché'),
S("Ça finit dans les journaux", NEWS('LA PRESSE', 'LES PRIX DES SNACKS\nFLAMBENT', 'Les hausses font les gros titres'), 'Presse'),
S("Alors PepsiCo avait un autre outil", add(wb('noir'), lambda: KText('UN AUTRE OUTIL', 330, 150, '#ffffff', .1, .1, hl=(2,), box=True), lambda: Pop('scissors', 960, 640, .7, 1.6), lambda: KText('PLUS DISCRET', 900, 70, LIMON, 1.2, .08)), 'Discret'),
# ===================== ERREUR 2 — cuadrícula
S("Erreur numéro deux : en mettre moins dans le paquet", add(lambda a, b: Shot(a, b, bgplate('grid'), [Rays(960, 540, FRAMB, 0, alpha=.18, world=True), Hero(chip_bag(960, 640, 1.2, ORANGE, 'CHIPS'), .5)], cam=(1.0, 1.08, (.5, .5), (.5, .5)), flash=True, name='ch2'), lambda: KText('ERREUR Nº 2', 200, 190, '#ffffff', .2, .1, hl=(1,), glow=6, style='pop'), lambda: KText('EN METTRE MOINS DANS LE PAQUET', 920, 64, LIMON, .8, .06), lambda: Shake(.3, .2, 10)), 'Erreur 2', 'Paquet'),
S("Aux États-Unis, en deux mille vingt et un, le grand sachet de Doritos", SHRINK('276 g', '262 g', 'ÉTATS-UNIS · 2021', 'LE GRAND SACHET RÉTRÉCIT', 'MÊME PRIX'), 'États-Unis', '2021'),
S("Le prix ne bouge pas", add(wb('noir'), lambda: KText('MÊME PRIX', 380, 200, '#ffffff', .1, .1, glow=6, style='pop'), lambda: Pop('euro', 960, 720, .6, 1.0), lambda: Pop('check', 1300, 720, 1.1, .8)), 'Prix', 'Inchangé'),
S("Résultat : environ cinq chips de moins par paquet", add(wb('noir'), lambda: Counter('−5', 960, 430, 300, FRAMB, .1, .8, frm=0, glow=10), lambda: KText('CHIPS PAR PAQUET', 720, 70, '#ffffff', .9, .06), *[lambda k=k: Hero(triangle_chip(560 + k * 200, 880, 1.0, k * 20), 1.0 + k * .2) for k in range(5)], lambda: Shake(.9, .2, 10)), 'Paquet', '−5 chips'),
S("Et maintenant, la phrase que je vous avais promise", add(lambda a, b: Shot(a, b, plate_tex('noir'), [], cam=(1, 1, (.5, .5), (.5, .5)), name='countdown'), lambda: Countdown(3, .3), lambda: KText('LA PHRASE PROMISE', 500, 130, LIMON, 1.0, .1, glow=8, style='pop'), lambda: Rays(960, 540, LIMON, 1.0, alpha=.2), lambda: Pop('bubble', 960, 760, 1.4, 1.0)), 'Promis'),
S("Interrogé par le site américain Quartz, un porte-parole de Frito-Lay", R('18', '18_bureau_porte_parole_micro.mp4', 'Escritorio / sala de prensa con micrófono vacío (stock, sin personas reconocibles).', 'press room microphone empty, salle de presse micro', PX, 'UN PORTE-PAROLE', st=('À QUARTZ', AZUL), ic='mic', flag='us', lw=('FRITO-LAY', 'PORTE-PAROLE · 2021')), 'Quartz', 'Frito-Lay'),
S("Puis il a expliqué qu'ils avaient retiré juste un petit peu du sachet", QUOTE('On a retiré juste un petit peu du sachet, pour pouvoir vous garder le même prix… et que vous puissiez continuer à profiter de vos chips.', 'Porte-parole de Frito-Lay, à Quartz (paraphrase)', extra=[lambda: Pop('scissors', 1700, 860, 4.0, .8)]), 'La phrase'),
S("Vous avez bien entendu", add(mascot_stage('VOUS AVEZ BIEN ENTENDU', 'ILS NE VOUS ONT PAS PRIS DES CHIPS…', 'shock'), lambda: Pop('q', 600, 640, .6, .8), lambda: Pop('excl', 1320, 640, 1.2, .7)), 'Réaction'),
S("Ils vous ont rendu service", add(bignum('MERCI ?', 'ILS VOUS ONT « RENDU SERVICE »', col=LIMON, scrib=True), lambda: Pop('heart', 1600, 820, 1.0, .9)), 'Ironie'),
S("Ça porte un nom. La shrinkflation", add(wb('noir'), lambda: KText('SHRINKFLATION', 360, 190, FRAMB, .2, .1, glow=10, style='pop'), lambda: KText('EN FRANÇAIS :', 620, 50, '#ffffff', 1.4, .06, font='sgb'), lambda: KText('RÉDUFLATION', 760, 140, LIMON, 1.9, .1, glow=8), lambda: Flash(1.9)), 'Réduflation'),
S("Le paquet a l'air identique", SHRINK('150 g', '135 g', 'LE PAQUET A L\'AIR IDENTIQUE', 'MAIS CHAQUE GRAMME COÛTE PLUS CHER', 'PRIX AU KG ↑'), 'Réduflation', 'Prix au kilo'),
S('Mais vous payez plus cher chaque gramme', R('55', '55_balance_cuisine_chips.mp4', 'Báscula de cocina pesando chips o un paquete (grabar uno mismo).', 'balance cuisine pèse chips, kitchen scale weighing snack', GR, 'CHAQUE GRAMME', st=('PLUS CHER', FRAMB), ic='scale_kg'), 'Réduflation', 'Prix au kilo'),
S("Et la France n'y échappe pas", lambda a, b: frmap(a, b, label='ET EN FRANCE ?', flash=True), 'France'),
S("Lundi onze septembre deux mille vingt-trois, Carrefour fait quelque chose d'inédit", R('19', '19_supermarche_france_facade.mp4', 'Fachada de un hipermercado en Francia (grabar uno mismo o stock, logo puede verse de lejos).', 'hypermarché façade France, supermarché entrée', GR + ' / ' + PX, 'INÉDIT', st=('11 SEPTEMBRE 2023',), ic='store', flag='fr', lw=('CARREFOUR', 'FRANCE · 2023')), 'Carrefour', '2023'),
S("Dans plus de cinq mille magasins, il colle une étiquette orange", add(SCN('grid', '', '', [etiquette_orange(960, 600, 1.3)]), lambda: Counter('5 000', 1580, 260, 110, ORANGE, .2, .8), lambda: KText('MAGASINS', 350, 40, '#ffffff', .9, .05, x=1580, font='sgb'), lambda: Counter('26', 340, 260, 110, ORANGE, 1.0, .6), lambda: KText('PRODUITS', 350, 40, '#ffffff', 1.6, .05, x=340, font='sgb')), 'Étiquette orange', 'Carrefour'),
S("Le message est clair", R('20', '20_etiquette_rayon_gros_plan.mp4', 'Primer plano de una etiqueta / cartel en el estante del súper (grabar uno mismo).', 'étiquette rayon supermarché gros plan', GR, 'LE MESSAGE EST CLAIR', st=('POIDS ↓ · PRIX ↑', ORANGE), ic='warn'), 'Étiquette orange'),
S("Parmi les produits épinglés, un thé glacé Lipton", add(SHRINK('1,5 L', '1,25 L', 'THÉ GLACÉ · PEPSICO', 'PRIX AU LITRE : +40 % · SELON LSA', '+40 %', kind='bottle')), 'Thé glacé', 'Selon LSA'),
S("La bouteille passe d'un litre et demi", R('56', '56_bouteilles_the_glace_rayon.mp4', 'Botellas de té helado en el estante del súper (marcas desenfocadas).', 'bouteilles thé glacé rayon, iced tea bottles shelf', GR + ' / ' + PX, '1,5 L → 1,25 L', st=('+40 % AU LITRE', FRAMB), ic='down'), 'Thé glacé', 'Selon LSA'),
S("Et au même moment, selon un relevé de BFM TV repris par le site RetailDetail", add(VS2(('DORITOS', '−10 G', 'PRIX AU KG +19 %', 'r'), ('LAY\'S', '150 → 135 G', 'PRIX AU KG +32 %', 'r'), 'EN FRANCE · 2023'), lambda: KText('SELON BFM TV / RETAILDETAIL', 1000, 32, LIMON, 1.6, .04, font='sgb')), 'Chez nous', 'Selon RetailDetail'),
S('un paquet de Doritos vendu chez nous a perdu dix grammes', R('57', '57_paquets_chips_rayon_france.mp4', 'Paquetes de chips de tortilla en un estante francés (grabar uno mismo).', 'paquets chips tortilla rayon France', GR, '−10 GRAMMES', st=('PRIX AU KG +19 %', FRAMB), ic='scale_kg', flag='fr'), 'Chez nous', '2023'),
S("Un paquet de Lay's, du même groupe", add(bignum('+32 %', 'PRIX AU KILO D\'UN PAQUET DE CHIPS DU MÊME GROUPE · 150 → 135 G', col=FRAMB, scrib=True)), 'Prix au kilo'),
S("Le phénomène devient tellement visible que le gouvernement s'en mêle", R('21', '21_ministere_economie_bercy.jpg', 'Edificio del Ministerio de Economía (Bercy, París) — foto Wikimedia con zoom lento.', 'ministère Économie Bercy bâtiment photo', WK, 'LE GOUVERNEMENT S\'EN MÊLE', st=('1ᵉʳ JUILLET 2024',), ic='scale', flag='fr', lw=('MINISTÈRE DE L\'ÉCONOMIE', 'ARRÊTÉ · 2024')), 'Gouvernement', '2024'),
S("les supermarchés de plus de quatre cents mètres carrés doivent signaler", add(stamp_paper('L\'ARRÊTÉ', ICON('doc', 760, 620, 2.2), 'OBLIGATOIRE', '+400 m² · affichette pendant 2 mois')), 'Loi', 'Réduflation'),
S('Pendant deux mois, une affichette doit être placée', R('58', '58_affichette_rayon_produit.mp4', 'Cartel/aviso pegado junto a un producto en el estante (grabar uno mismo).', 'affichette rayon supermarché, shelf notice sign', GR, 'UNE AFFICHETTE', st=('PENDANT 2 MOIS',), ic='warn'), 'Loi', 'Affichette'),
S("Autrement dit, la réduflation est devenue un tel problème", add(bignum('UNE LOI', 'POUR VOUS PRÉVENIR QUE VOUS PAYEZ PLUS POUR MOINS', col=LIMON, extra=[lambda: Pop('warn', 1600, 820, .8, .9)])), 'Loi'),
S("En deux mille vingt-cinq, l'association Foodwatch dénonce même une nouvelle astuce", add(lambda a, b: eumap(a, b, hl=[('528', '#ff8a1f', .2)], pins=[('amsterdam', 'PAYS-BAS', '#ff8a1f', .5)], label='FOODWATCH · 2025')), 'Pays-Bas', 'Foodwatch'),
S("Des chips vendus dans une boîte en carton refermable", R('22', '22_boite_carton_chips.mp4', 'Chips servidos desde una caja/tubo de cartón (stock o grabado; sin marca).', 'chips boîte carton, snack cardboard box', PX + ' / ' + GR, 'UNE BOÎTE EN CARTON', st=('PLUS MODERNE ?',)), 'Nouvelle astuce'),
S("Mais selon Foodwatch, sur certaines références, le prix au kilo grimpe", bignum('+70 %', 'PRIX AU KILO · SELON FOODWATCH', col=FRAMB, scrib=True, extra=[lambda: Shake(.7, .2, 10)]), 'Foodwatch', 'Prix au kilo'),
S("Et pour les gammes Doritos, la boîte coûte parfois même plus cher", add(VS2(('SACHET', 'PLUS DE CHIPS', 'MOINS CHER', 'g'), ('BOÎTE', 'MOINS DE CHIPS', 'PLUS CHER', 'r'), 'SELON FOODWATCH')), 'Foodwatch'),
S("La directrice de l'association parle d'une véritable tromperie", QUOTE('Une véritable tromperie.', 'Directrice de Foodwatch (Pays-Bas)', extra=[lambda: Stamp('TROMPERIE', 1450, 860, FRAMB, 1.6, -8, 70)]), 'Foodwatch'),
S("Et cette fois, quelqu'un en France va décider de dire stop", add(wb('noir'), lambda: KText('STOP', 400, 300, FRAMB, .3, .1, glow=12, style='pop'), lambda: Pop('x', 960, 820, 1.0, 1.0), lambda: Flash(.3), lambda: Shake(.35, .25, 14)), 'Stop'),
# ===================== ERREUR 3 — negro
S("Erreur numéro trois : croire que personne n'oserait dire non", add(lambda a, b: Shot(a, b, plate_tex('noir'), [Rays(960, 400, FRAMB, .2, alpha=.25)], cam=(1.0, 1.08, (.5, .5), (.5, .5)), flash=True, name='ch3'), lambda: KText('ERREUR Nº 3', 380, 220, '#ffffff', .2, .1, hl=(1,), glow=8, style='pop'), lambda: KText('CROIRE QUE PERSONNE N\'OSERAIT DIRE NON', 640, 64, LIMON, .8, .06), lambda: Shake(.3, .2, 10)), 'Erreur 3', 'Supermarchés'),
S("Mars deux mille vingt-trois. Système U retire déjà des produits PepsiCo", R('23', '23_rayon_vide_supermarche.mp4', 'Estante de supermercado vacío / con huecos (stock).', 'rayon vide supermarché, empty supermarket shelf', PX, 'RETIRÉS DES RAYONS', st=('MARS 2023',), ic='store', flag='fr', lw=('SYSTÈME U', 'SELON PLEINCHAMP')), 'Système U', '2023'),
S("Mais c'est l'hiver suivant que l'affaire devient spectaculaire", ttl('SPECTACULAIRE', 'rayon_vide'), 'Janvier 2024'),
S("Jeudi quatre janvier deux mille vingt-quatre", add(lambda a, b: eumap(a, b, hl=[('250', '#ff3d7f', .2), ('056', '#ff3d7f', .6), ('380', '#ff3d7f', 1.0), ('724', '#ff3d7f', 1.4)], pins=[('paris', 'FRANCE', '#ff3d7f', .4), ('bruxelles', 'BELGIQUE', '#ff3d7f', .8), ('rome', 'ITALIE', '#ff3d7f', 1.2), ('madrid', 'ESPAGNE', '#ff3d7f', 1.6)], label='4 JANVIER 2024')), 'Carrefour', '4 pays'),
S('Dans les Carrefour de France', R('59', '59_allee_hypermarche_large.mp4', 'Pasillo amplio de hipermercado francés (stock o grabado).', 'allée hypermarché France, hypermarket aisle wide', GR + ' / ' + PX, '4 PAYS', st=('FRANCE · BELGIQUE · ITALIE · ESPAGNE',), ic='store', flag='fr'), 'Carrefour', 'Janvier 2024'),
S("les clients découvrent des rayons à moitié vides", SCN('rayon_vide', 'À MOITIÉ VIDES', extra=[lambda: Pop('eye', 1700, 400, 1.0, .9)]), 'Rayons vides'),
S("Plus de Pepsi. Plus de Lipton Ice Tea", seqgrid('PLUS DE…', [(lambda x: f'<g transform="translate({x},470)"><path d="M-30,-90 H30 V-60 L45,-40 V90 H-45 V-40 L-30,-60Z" fill="#4f7dff" stroke="#05060f" stroke-width="5"/></g>', 'SODA'), (lambda x: f'<g transform="translate({x},470)"><path d="M-30,-90 H30 V-60 L45,-40 V90 H-45 V-40 L-30,-60Z" fill="#ffe14d" stroke="#05060f" stroke-width="5"/></g>', 'THÉ GLACÉ'), (lambda x: chip_bag(x, 480, .8, '#ffe14d', 'LAY\'S'), 'CHIPS'), (lambda x: chip_bag(x, 480, .8, ORANGE, 'DORITOS'), 'TORTILLA')], col=FRAMB), 'Rayons vides', 'PepsiCo'),
S("À la place, une petite affichette", add(SCN('rayon_trou', '', '', []), lambda: Hero(affichette(960, 540, 1.3), .3), lambda: Circle(960, 600, 420, 120, FRAMB, 1.6, .5)), 'L\'affichette'),
S('Nous ne vendons plus cette marque', R('60', '60_affiche_papier_rayon_vide.mp4', 'Primer plano de un aviso de papel en un estante vacío (grabar uno mismo, texto puede ser genérico).', 'affiche papier rayon vide, paper sign empty shelf', GR, '« PLUS CETTE MARQUE »', st=('HAUSSES INACCEPTABLES', FRAMB), ic='x'), "L'affichette", 'Carrefour'),
S("C'est le journaliste spécialiste de la consommation Olivier Dauvers", R('24', '24_journaliste_ordinateur.mp4', 'Persona escribiendo en laptop / publicando en blog (stock, sin rostro).', 'journaliste ordinateur écrit, blogger typing laptop', PX, 'IL RÉVÈLE L\'AFFAIRE', st=('EN QUELQUES HEURES',), ic='megaphone', lw=('OLIVIER DAUVERS', 'JOURNALISTE CONSO')), 'Révélation'),
S("Et en quelques heures, elle fait le tour des médias", add(NEWS('FRANCE · 4 JANVIER 2024', 'UN SUPERMARCHÉ BOYCOTTE\nUN GÉANT DES CHIPS', 'L\'affaire fait le tour des médias', bg='noir')), 'Médias'),
S("Imaginez la scène", add(SCN('rayon_trou', 'IMAGINEZ LA SCÈNE'), lambda: Pop('q', 960, 560, .8, 1.4), lambda: Pop('cart', 1600, 720, 1.4, .9)), 'Imaginez'),
S("Vous venez chercher vos chips pour l'apéro du samedi", R('90', '90_cliente_rayon_vide_cherche.mp4', 'Persona buscando un producto en un estante con huecos (grabar uno mismo, de espaldas).', 'cherche produit rayon vide, shopper empty shelf searching', GR + ' / ' + PX, "L'APÉRO DU SAMEDI", st=('PLUS DE CHIPS ?',), ic='q'), 'Imaginez', None),
S("Et le supermarché vous explique, noir sur blanc", add(SCN('rayon_trou', 'NOIR SUR BLANC', '', []), lambda: Hero(affichette(960, 600, 1.1), .3), lambda: Stamp('TROP CHÈRE', 1500, 330, FRAMB, 1.4, -8, 80)), 'L\'affichette'),
S("Selon Reuteurs, les clients applaudissent largement la décision", R('25', '25_clientes_supermarche_contents.mp4', 'Clientes en un supermercado (de espaldas), ambiente normal (stock).', 'clients supermarché France, shoppers supermarket', PX, 'ILS APPLAUDISSENT', st=('SELON REUTERS', AZUL), ic='check'), 'Clients', 'Selon Reuters'),
S("PepsiCo, de son côté, répond qu'il discute depuis de nombreux mois", QUOTE('Nous discutons depuis de nombreux mois avec Carrefour… et nous continuerons à négocier de bonne foi.', 'PepsiCo (paraphrase)', extra=[]), 'PepsiCo répond'),
S("Il faut attendre fin mars pour que les produits reviennent", add(cards(('JANVIER', 'RETIRÉS', 'RAYONS VIDES', 'r'), ('FIN MARS', 'RETOUR', 'ACCORD TROUVÉ · AFP', 'g'), title='3 MOIS', mascot='neutral')), 'Accord', 'Selon l\'AFP'),
S('Un accord a été trouvé', R('61', '61_poignee_de_main_bureau.mp4', 'Apretón de manos en una oficina (stock, sin caras).', 'poignée de main accord bureau, business handshake', PX, 'UN ACCORD', st=('FIN MARS · AFP',), ic='check'), 'Accord', "Selon l'AFP"),
S("Mais le mal est fait", bignum('LE MAL', 'EST FAIT', col=FRAMB, leak=FRAMB), 'Image'),
S("Pour la première fois, des millions de Français ont vu un distributeur accuser", R('26', '26_foule_courses_france.mp4', 'Muchas personas haciendo compras en un supermercado francés (stock, desenfocado).', 'foule courses supermarché France', PX, 'DES MILLIONS DE FRANÇAIS', st=('UNE PREMIÈRE',), ic='eye', flag='fr'), 'Image'),
S("Et la marque en question, c'était celle de leurs chips préférés", BAG('LEURS CHIPS PRÉFÉRÉS', 'CELLE DES APÉROS ET DES SOIRÉES MATCH', ORANGE, extra=[lambda: Pop('heart', 1600, 360, .9, .9)]), 'Doritos'),
S("Pour être honnête, Carrefour n'est pas un saint", add(nn('scale', 'Chacun défend', 'sa marge', col2=LIMON)), 'Honnêteté'),
S('Ces bras de fer font partie des négociations', R('62', '62_table_negociation.mp4', 'Mesa de negociación con documentos, manos y laptops (stock, sin caras).', 'table négociation documents, negotiation table', PX, 'BRAS DE FER', st=('CHAQUE ANNÉE',), ic='scale'), 'Négociations', None),
S("Mais cette affichette, elle, a laissé une trace", add(stamp_paper('UNE TRACE', ICON('eye', 760, 620, 2.2), 'MÉFIANCE', 'Les clients regardent les prix')), 'Méfiance'),
S('Elle a appris aux clients à regarder le prix', R('88', '88_client_lit_etiquette_prix.mp4', 'Cliente acercándose a leer una etiqueta de precio en el estante (stock, de espaldas).', 'client lit étiquette prix rayon, shopper reading price label', PX + ' / ' + GR, 'MÉFIANCE', st=('ILS REGARDENT LES PRIX',), ic='eye'), 'Méfiance', None),
S("est-ce que la marque vaut vraiment la différence", add(VS2(('MARQUE', 'DORITOS', 'LE LOGO', 'r'), ('DISTRIBUTEUR', 'TORTILLA', 'BEAUCOUP MOINS CHER', 'g'), 'ÇA VAUT LA DIFFÉRENCE ?')), 'La question'),
S("Parce qu'à côté des Doritos, dans le même rayon", R('27', '27_chips_marque_distributeur.mp4', 'Estante con chips de tortilla de marca blanca/distribuidor junto a otras marcas (grabar uno mismo).', 'chips tortilla marque distributeur rayon, private label tortilla chips shelf', GR, 'MÊME FORME', st=('MÊME GOÛT, OU PRESQUE',), ic='chip', lw=('MARQUE DE DISTRIBUTEUR', 'MÊME RAYON')), 'Marque distributeur'),
S("Souvent pour beaucoup moins cher", add(VS2(('DORITOS', '€€€', 'LE LOGO', 'r'), ('MDD', '€', 'LE MÊME TRIANGLE', 'g'), 'BEAUCOUP MOINS CHER')), 'Prix'),
S('Pendant des années, le logo suffisait', R('63', '63_logos_flous_rayon.mp4', 'Estante con muchos paquetes de colores desenfocados (marcas ilegibles), travelling lateral.', 'rayon paquets colorés flou, blurred colorful packages shelf', GR + ' / ' + PX, 'LE LOGO SUFFISAIT', st=('PENDANT DES ANNÉES',), ic='eye'), 'Le logo', None),
S("Mais quand le logo devient synonyme de hausse de prix inacceptable", add(bignum('L\'ÉCART', 'DEVIENT DIFFICILE À DÉFENDRE', col=FRAMB, scrib=True)), 'Le logo'),
S("Et ce qui s'est passé ensuite, de l'autre côté de l'Atlantique", lambda a, b: worldmap(a, b, hl=[('250', '#4f7dff', .1, '', ''), ('840', '#ff3d7f', .6, '', '')], label='DE L\'AUTRE CÔTÉ DE L\'ATLANTIQUE'), 'États-Unis'),
# ===================== KARMA — película / cifras
S("C'est là que le karma commence", add(bignum('KARMA', 'C\'EST LÀ QUE TOUT COMMENCE', col='#ffffff', leak=FRAMB), lambda: Countdown(3, .3)), 'Karma'),
S("Fin deux mille vingt-cinq. Aux États-Unis, son premier marché", R('28', '28_supermarche_usa_rayon_snacks.mp4', 'Pasillo de snacks de un supermercado en EE. UU. (stock).', 'US supermarket snack aisle, chips aisle grocery store USA', PX, 'FIN 2025', st=('1ᵉʳ MARCHÉ',), ic='cart', flag='us'), 'États-Unis', 'Fin 2025'),
S("Au dernier trimestre, selon Associated Press, les volumes de snacks", add(lambda a, b: bars(a, b, 'VOLUMES · 4ᵉ TRIMESTRE 2025 · SELON AP', [('SNACKS', 1, '#ff3d7f', '−1 %'), ('BOISSONS', 4, '#ff3d7f', '−4 %')], source='Amérique du Nord')), 'Volumes', 'Selon AP'),
S('Les boissons, de quatre pour cent', R('64', '64_rayon_sodas_usa.mp4', 'Estante de refrescos en un supermercado de EE. UU. (marcas desenfocadas).', 'soda aisle supermarket USA', PX, 'BOISSONS −4 %', st=('VOLUMES',), ic='down', flag='us'), 'Volumes', 'Selon AP'),
S("Et pourtant, sur ce même trimestre, PepsiCo augmente encore ses prix", bignum('+4,5 %', 'PRIX DANS LE MONDE · MÊME TRIMESTRE', col=FRAMB, extra=[lambda: Pop('up', 1600, 820, .8, 1.0, col2=FRAMB)]), 'Prix', 'Encore'),
S("Sur toute l'année, les ventes en dollars progressent", add(cards(('VENTES EN $', '↑', 'SUR L\'ANNÉE', 'g'), ('VOLUMES', '↓', 'AMÉRIQUE DU NORD', 'r'), title='TRADUCTION', mascot='neutral')), 'Ventes', 'Volumes'),
S('Mais en Amérique du Nord, dans toutes les grandes catégories', R('65', '65_camions_autoroute_usa.mp4', 'Camiones de reparto en una autopista de EE. UU. (stock).', 'trucks highway USA, delivery trucks interstate', PX, 'TOUTES LES CATÉGORIES', st=('VOLUMES EN BAISSE', FRAMB), ic='down', flag='us'), 'Amérique du Nord', None),
S("Traduction : PepsiCo gagne plus d'argent", add(wb('noir'), lambda: KText('PLUS D\'ARGENT', 330, 140, VERDE, .1, .1, glow=8), lambda: Pop('money', 960, 560, .5, 1.1), lambda: KText('MOINS DE CHIPS', 800, 140, FRAMB, 1.4, .1, glow=8), lambda: Flash(1.4)), 'Traduction'),
S('Le même schéma que chez toutes les marques', R('85', '85_clients_rayon_hesitent.mp4', 'Clientes mirando estantes sin tomar nada (stock, de espaldas).', 'shoppers looking shelves not buying', PX, 'LE MÊME SCHÉMA', st=('LES CLIENTS NE SUIVENT PLUS', FRAMB), ic='down'), 'Schéma', None),
S("Et le plus inquiétant pour PepsiCo, c'est que ces clients-là ne sont pas partis pour rien", R('29', '29_client_compare_paquets.mp4', 'Persona comparando dos paquetes de snacks en el súper (manos, primer plano).', 'compare deux paquets chips rayon, comparing snack bags shelf', GR + ' / ' + PX, 'ILS ONT TROUVÉ AUTRE CHOSE', st=('MOINS CHER',)), 'Clients partis'),
S("Un paquet moins cher. Une autre marque. Ou rien du tout", seqgrid('AUTRE CHOSE', [(lambda x: chip_bag(x, 480, .8, VERDE, '€'), 'MOINS CHER'), (lambda x: chip_bag(x, 480, .8, VIOLETA, '?'), 'AUTRE MARQUE'), (lambda x: ICON('x', x, 470, 1.0), 'RIEN DU TOUT')], col=FRAMB), 'Clients partis'),
S("Et chaque soirée sans Doritos est une habitude de perdue", add(SCN('apero', 'UNE HABITUDE PERDUE', '', []), lambda: Pop('x', 960, 800, .8, 1.0)), 'Habitude'),
S("Et pendant ce temps, d'autres menaces s'accumulent", seqgrid('D\'AUTRES MENACES', [(lambda x: chip_bag(x, 480, .8, VERDE, 'MDD'), 'MARQUES DISTRIB.'), (lambda x: f'<g transform="translate({x},470)"><rect x="-26" y="-90" width="52" height="150" rx="10" fill="#dfe6ff" stroke="#05060f" stroke-width="5"/><rect x="-26" y="-90" width="52" height="50" fill="#4f7dff"/><path d="M0,60 V95" stroke="#05060f" stroke-width="8"/></g>', 'ANTI-OBÉSITÉ'), (lambda x: f'<g transform="translate({x},470)"><path d="M0,-80 Q60,-60 50,20 Q30,80 0,85 Q-30,80 -50,20 Q-60,-60 0,-80Z" fill="#26d07c" stroke="#05060f" stroke-width="5"/></g>', 'MANGER SAIN')], col=FRAMB), 'Menaces'),
S("Les nouveaux médicaments contre l'obésité", R('30', '30_stylo_injection_medicament.mp4', 'Stylo/pluma de inyección médica genérica sobre una mesa (stock, sin marca).', 'stylo injection médicament, injection pen medicine close up', PX, 'COUPE-FAIM', st=('MOINS DE SNACKS',), ic='down'), 'Médicaments'),
S("Et aux États-Unis, un mouvement soutenu par le gouvernement", add(lambda a, b: usmap(a, b, states=[(s, '#26d07c', .1 + i * .025) for i, s in enumerate(sorted(MAPS['us']))], label='MANGER PLUS SAIN')), 'États-Unis', 'Santé'),
S("Pour une marque dont l'emblème est une poudre orange", add(BAG('LA POUDRE ORANGE', 'PAS UNE BONNE NOUVELLE', ORANGE, extra=[lambda: Stamp('ARTIFICIEL ?', 1450, 330, FRAMB, 1.2, -8, 70)])), 'Poudre orange'),
S("Et puis il y a Wall Street", R('31', '31_wall_street_rue_new_york.mp4', 'Calle de Wall Street / Nueva York, distrito financiero (stock).', 'Wall Street New York street, financial district', PX, 'WALL STREET', st=('NEW YORK',), ic='up', flag='us'), 'Wall Street'),
S("En septembre deux mille vingt-cinq, le fonds activiste Elliott", bignum('4 MD $', 'LE FONDS ACTIVISTE ELLIOTT ENTRE AU CAPITAL · SEPT. 2025', col=LIMON, extra=[lambda: Pop('money', 1600, 820, .9, 1.0)]), 'Elliott', 'Sept. 2025'),
S("Elliott, c'est un fonds connu pour secouer les directions", add(mascot_stage('ELLIOTT', 'IL SECOUE LES DIRECTIONS', 'angry'), lambda: Shake(.6, .4, 14), lambda: Pop('megaphone', 1320, 640, .8, .9)), 'Elliott'),
S("Et son message est clair", add(stamp_paper('LE MESSAGE', ICON('down', 760, 620, 2.2), 'IL FAUT AGIR', 'Activité nord-américaine en ralentissement')), 'Elliott'),
S("L'activité nord-américaine ralentit", R('66', '66_tour_bureaux_usa.mp4', 'Torre de oficinas corporativa en EE. UU., toma desde abajo (stock).', 'corporate office tower USA low angle', PX, 'ÇA RALENTIT', st=('IL FAUT AGIR', FRAMB), ic='down'), 'Elliott', None),
S("En décembre, PepsiCo cède", add(seqgrid('PEPSICO CÈDE', [(lambda x: f'<g transform="translate({x},470)">' + LG(0, 60, '−20 %', 150, FRAMB) + '</g>', 'RÉFÉRENCES'), (lambda x: ICON('factory', x, 470, 1.0), 'USINES FERMÉES'), (lambda x: ICON('x', x, 470, 1.0), 'EMPLOIS')], col=FRAMB)), 'PepsiCo cède', 'Décembre 2025'),
S('Il promet de supprimer environ vingt pour cent de ses références', R('67', '67_rayon_snacks_variete.mp4', 'Estante con gran variedad de snacks (marcas desenfocadas), travelling.', 'snack aisle variety shelves', GR + ' / ' + PX, '−20 % DE RÉFÉRENCES', st=('ÉTATS-UNIS',), ic='scissors', flag='us'), 'PepsiCo cède', None),
S("Il ferme des usines de snacks", R('32', '32_usine_snacks_ligne.mp4', 'Línea de producción de snacks/chips en fábrica (stock).', 'usine chips ligne production, snack factory production line', PX, 'DES USINES FERMÉES', st=('DES EMPLOIS SUPPRIMÉS', FRAMB), ic='factory'), 'Usines'),
S('Il supprime des emplois', R('68', '68_ouvriers_sortie_usine.mp4', 'Obreros saliendo de una fábrica (de espaldas, lejos), stock.', 'ouvriers sortie usine, factory workers leaving', PX, 'DES EMPLOIS', st=('SUPPRIMÉS', FRAMB), ic='x'), 'Emplois', None),
S("Si cette histoire vous ouvre les yeux sur ce qu'il y a dans votre caddie", R('33', '33_caddie_supermarche_allee.mp4', 'Carrito de súper avanzando por un pasillo (stock, sin caras).', 'caddie supermarché allée, shopping cart aisle', PX, '', more=(lambda: btn('sub', .3), lambda: T('C\'EST GRATUIT', 300, 110, '#ffffff', .2), lambda: ST('L\'AVEU ARRIVE', 1500, 640, bg=FRAMB, col='#ffffff', t_in=1.6))), 'Abonnez-vous'),
S("Mardi trois février deux mille vingt-six", add(SCN('stade', 'MARDI 3 FÉVRIER 2026'), lambda: Pop('clock', 1650, 500, 1.0, .9)), 'Super Bowl', 'Février 2026'),
S("La plus grande soirée chips de l'année aux États-Unis", R('34', '34_stade_football_americain_nuit.mp4', 'Estadio de fútbol americano de noche con reflectores (stock, sin logos de liga).', 'american football stadium night lights', PX, 'LA PLUS GRANDE SOIRÉE CHIPS', st=('DE L\'ANNÉE',), ic='fire', flag='us'), 'Super Bowl'),
S("Celui où les grandes marques dépensent des millions pour une seule publicité", bignum('MILLIONS $', 'POUR UNE SEULE PUBLICITÉ', col=LIMON, extra=[lambda: Pop('money', 1600, 820, .9, 1.0)]), 'Super Bowl', 'Publicité'),
S("PepsiCo annonce qu'il baisse les prix des Lay's", add(seqgrid('PRIX EN BAISSE', [(lambda x: chip_bag(x, 480, .8, '#ffe14d', 'LAY\'S'), ''), (lambda x: chip_bag(x, 480, .8, ORANGE, 'DORITOS'), ''), (lambda x: chip_bag(x, 480, .8, '#ff8a1f', 'CHEETOS'), ''), (lambda x: chip_bag(x, 480, .8, '#26d07c', 'TOSTITOS'), '')], col=VERDE), lambda: Stamp('JUSQU\'À −15 %', 960, 860, VERDE, 2.6, -5, 80)), 'Baisse', '−15 %'),
S("Jusqu'à près de quinze pour cent", R('69', '69_etiquette_promo_rayon.mp4', 'Etiqueta de promoción / precio rebajado en un estante (grabar uno mismo).', 'étiquette promotion prix barré rayon, sale price tag', GR, '−15 %', st=("JUSQU'À", VERDE), ic='down', flag='us'), 'Baisse', 'Février 2026'),
S("Et pour la première fois, l'entreprise ne parle plus de matières premières", add(wb('noir'), lambda: Strike(560, 420, 1360, 420, 1.0), lambda: KText('MATIÈRES PREMIÈRES', 380, 90, '#8f96b8', .1, .08), lambda: KText('SES CLIENTS', 640, 160, LIMON, 1.3, .1, glow=8, style='pop')), 'L\'aveu'),
S("Selon Reuteurs, la directrice de PepsiCo Foods aux États-Unis, Rachel Ferdinando", R('35', '35_bureau_direction_entreprise.mp4', 'Oficina corporativa / sala de reuniones moderna (stock, sin personas reconocibles).', 'corporate office meeting room, bureau direction', PX, 'L\'AVEU', st=('SELON REUTERS', AZUL), ic='mic', flag='us', lw=('RACHEL FERDINANDO', 'PEPSICO FOODS · ÉTATS-UNIS')), 'L\'aveu', 'Selon Reuters'),
S("Et ils lui ont dit qu'ils étaient à bout", QUOTE('Ils nous ont dit qu\'ils étaient à bout.', 'Rachel Ferdinando, PepsiCo Foods (selon Reuters)', extra=[lambda: Stamp('À BOUT', 1450, 860, FRAMB, 1.8, -8, 80)]), 'L\'aveu'),
S("Pour les ménages modestes et la classe moyenne", add(bignum('FRICTION', 'LE PRIX, PREMIÈRE SOURCE DE FRICTION POUR LES MÉNAGES MODESTES', col=FRAMB, scrib=True)), 'L\'aveu'),
S("En clair, ses propres clients trouvaient ses chips trop chers", add(mascot_stage('TROP CHERS', 'SES PROPRES CLIENTS', 'shock'), lambda: Pop('chips', 600, 640, .5, .9), lambda: Pop('euro', 1320, 640, 1.0, .9), lambda: Flash(.0)), 'L\'aveu'),
S("Relisez bien", add(cycle([('HAUSSES', FRAMB), ('PAQUETS ALLÉGÉS', ORANGE), ('À BOUT', VIOLETA)], center='RELISEZ')), 'L\'aveu'),
S('Après deux ans de hausses à deux chiffres', R('70', '70_ticket_caisse_long.mp4', 'Ticket de caja largo saliendo / en la mano (grabar uno mismo).', 'long ticket de caisse, long receipt hand', GR + ' / ' + PX, 'DEUX ANS DE HAUSSES', st=('+ PAQUETS ALLÉGÉS', FRAMB), ic='up'), "L'aveu", None),
S("Le patron, Ramon Laguarta, appelle ça un investissement chirurgical", R('36', '36_conference_scene_vide.mp4', 'Escenario de conferencia / atril vacío con luces (stock).', 'conference stage podium empty lights', PX, '« CHIRURGICAL »', st=('LE PATRON',), ic='scissors', lw=('RAMON LAGUARTA', 'PDG DE PEPSICO')), 'Le patron'),
S("Le directeur financier, lui, parle de passer à l'offensive", add(bignum('OFFENSIVE', 'LE DIRECTEUR FINANCIER', col=LIMON, extra=[lambda: Pop('up', 1600, 820, .9, 1.0)])), 'Offensive'),
S("L'entreprise annonce aussi qu'elle va relooker ses grandes marques", add(seqgrid('LE RELOOKING', [(lambda x: chip_bag(x, 480, .8, '#26d07c', 'NEW'), 'LOOK'), (lambda x: ICON('check', x, 470, 1.0), 'SIMPLES'), (lambda x: f'<g transform="translate({x},470)">' + LG(0, 60, '70 %', 140, LIMON) + '</g>', 'PORTIONS')], col=VERDE)), 'Relooking'),
S('et que plus de soixante-dix pour cent de ses produits', R('89', '89_petites_portions_snacks.mp4', 'Pequeños paquetes individuales de snacks (stock, sin marca).', 'petits sachets individuels snacks, mini snack packs', PX, 'PETITES PORTIONS', st=('70 %',), ic='chips', flag='us'), 'Relooking', None),
S("À Wall Street, l'action gagne près de cinq pour cent dans la journée", add(lambda a, b: linechart(a, b, 'L\'ACTION PEPSICO · 3 FÉVRIER 2026', [.4, .42, .41, .6, .8], ['9 H', '11 H', '13 H', '15 H', 'CLÔTURE'], source='≈ +5 % dans la journée', marks=[(4, '+5 %')], col=VERDE)), 'Bourse', '+5 %'),
S('Les investisseurs sont ravis', R('71', '71_ecran_bourse_vert.mp4', 'Pantalla de bolsa con cifras en verde subiendo (stock, sin logos de TV).', 'stock market green numbers rising screen', PX, 'ILS SONT RAVIS', st=('+5 %', VERDE), ic='up', flag='us'), 'Bourse', None),
S("Et au début, ça marche", add(cards(('VOLUMES', '=', 'STABILISÉS', 'b'), ('PARTS DE MARCHÉ', '↑', 'GAGNÉES', 'g'), title='AU DÉBUT', mascot='smug')), 'Au début'),
S("Mais il y a deux problèmes", add(wb('noir'), lambda: KText('2 PROBLÈMES', 380, 220, FRAMB, .2, .1, glow=10, style='pop'), lambda: Pop('warn', 700, 760, .9, 1.0), lambda: Pop('warn', 1220, 760, 1.3, 1.0), lambda: Shake(.35, .2, 10)), 'Problèmes'),
S("Le premier, c'est que PepsiCo ne fixe pas lui-même le prix en rayon", R('37', '37_employe_etiquette_prix.mp4', 'Empleado de súper colocando etiquetas de precio en el estante (stock).', 'employé supermarché pose étiquettes prix, store employee price labels', PX, 'LE SUPERMARCHÉ DÉCIDE', st=('PROBLÈME Nº 1',), ic='store'), 'Problème 1'),
S("Une baisse annoncée en fanfare par le fabricant", add(VS2(('ANNONCÉ', '−15 %', 'PAR LE FABRICANT', 'g'), ('EN RAYON', '?', 'PAS TOUJOURS ENTIER', 'r'), 'EN FANFARE…')), 'Problème 1'),
S("Et un client échaudé par des années de hausses ne revient pas", add(mascot_stage('PAS POUR UN COMMUNIQUÉ', 'UN CLIENT ÉCHAUDÉ NE REVIENT PAS', 'sad'), lambda: Pop('doc', 600, 640, .8, .9), lambda: Pop('x', 1320, 640, 1.5, .9)), 'Problème 1'),
S("Le deuxième problème, c'est que quand on baisse ses prix", add(lambda a, b: bars(a, b, 'MARGE BRUTE DE PEPSICO · 2026 · SELON TIKR', [('T4 2025', 55, '#4f7dff', 'AVANT'), ('T1 2026', 53, '#ff8a1f', '↓'), ('T2 2026', 51, '#ff3d7f', '↓↓')], source='Selon TIKR · tendance')), 'Problème 2', 'Marges'),
S('on gagne moins sur chaque paquet', R('72', '72_ligne_emballage_chips.mp4', 'Línea de empaquetado de chips/snacks en fábrica (stock).', 'chips packaging line factory', PX, 'MOINS PAR PAQUET', st=('MARGES', FRAMB), ic='down'), 'Problème 2', None),
S("Pendant ce temps, le prix du carburant, de l'aluminium", seqgrid('LES COÛTS GRIMPENT', [(lambda x: ICON('fire', x, 470, .9), 'CARBURANT'), (lambda x: f'<g transform="translate({x},470)"><rect x="-45" y="-80" width="90" height="160" rx="18" fill="#c9cfe0" stroke="#05060f" stroke-width="5"/></g>', 'ALUMINIUM'), (lambda x: f'<g transform="translate({x},470)"><ellipse rx="40" ry="90" fill="#ffe14d" stroke="#05060f" stroke-width="5"/></g>', 'AGRICULTURE')], col=FRAMB), 'Coûts'),
S("Alors le vingt-quatre septembre, un porte-parole de PepsiCo confirme à Reuteurs", R('38', '38_telephone_annonce_bureau.mp4', 'Teléfono / correo en una oficina, primer plano de alguien escribiendo un comunicado (stock).', 'communiqué de presse bureau, press release office typing', PX, '24 SEPTEMBRE', st=('À REUTERS', AZUL), ic='megaphone'), 'Remontée', '24 sept.'),
S("Pas beaucoup, promet-il", QUOTE('Pas beaucoup. Quelques pour cent. En ligne avec l\'inflation.', 'Porte-parole de PepsiCo, à Reuters (paraphrase)'), 'Remontée'),
S("Et le huit octobre, la boucle est bouclée", add(bignum('8 OCTOBRE', 'LA BOUCLE EST BOUCLÉE', col=LIMON, leak=LIMON), lambda: Pop('up', 1600, 820, 1.0, 1.0, col2=FRAMB)), 'Remontée', '8 oct.'),
S("PepsiCo confirme de nouvelles hausses de prix sur les Doritos", seqgrid('NOUVELLES HAUSSES', [(lambda x: chip_bag(x, 480, .8, ORANGE, 'DORITOS'), ''), (lambda x: chip_bag(x, 480, .8, '#4f7dff', 'RUFFLES'), ''), (lambda x: chip_bag(x, 480, .8, '#26d07c', 'SUNCHIPS'), ''), (lambda x: f'<g transform="translate({x},470)"><path d="M-30,-90 H30 V-60 L45,-40 V90 H-45 V-40 L-30,-60Z" fill="#7b5cff" stroke="#05060f" stroke-width="5"/></g>', 'SODAS')], col=FRAMB), 'Hausses', 'Octobre 2026'),
S("Selon Associated Press, ces prix resteront inférieurs", add(cards(('DÉBUT 2026', 'PLUS HAUT', 'AVANT LA BAISSE', 'r'), ('OCTOBRE 2026', 'EN HAUSSE', 'MAIS PLUS BAS', 'y'), title='SELON AP', mascot='neutral')), 'Selon AP'),
S("Et restez bien, parce que le chiffre qui suit résume toute l'histoire", add(lambda a, b: Shot(a, b, plate_tex('noir'), [], cam=(1, 1, (.5, .5), (.5, .5)), name='countdown'), lambda: Countdown(3, .35), lambda: KText('LE CHIFFRE', 500, 140, LIMON, 1.1, .1, glow=8, style='pop'), lambda: Rays(960, 540, LIMON, 1.1, alpha=.2), lambda: Pop('q', 960, 780, 1.5, 1.0)), 'Le chiffre'),
S("Les volumes. En Amérique du Nord", add(wb('noir'), lambda: Counter('0 %', 960, 450, 320, '#ffffff', .2, 1.0, frm=0, glow=10), lambda: KText('DE CROISSANCE EN VOLUME', 760, 60, LIMON, 1.2, .06), lambda: DrawLine([(460, 900), (1460, 900)], '#ffffff', 1.6, .6, 8)), 'Volumes', 'T3 2026'),
S("Huit mois de prix cassés pour obtenir zéro croissance en volume", add(VS2(('8 MOIS', '−15 %', 'PRIX CASSÉS', 'g'), ('RÉSULTAT', '0 %', 'CROISSANCE EN VOLUME', 'r'), 'TOUT ÇA POUR ÇA'), lambda: Shake(1.4, .3, 12)), 'Volumes'),
S("Ce trimestre-là, PepsiCo a reçu cent soixante-dix-huit millions de dollars", bignum('178 M $', 'REMBOURSEMENTS DE DROITS DE DOUANE', col=LIMON, extra=[lambda: Pop('money', 1600, 820, .8, 1.0)]), 'Douanes', 'Cour suprême'),
S("après que la Cour suprême américaine a annulé une partie des taxes", R('39', '39_cour_supreme_usa_facade.jpg', 'Fachada de la Corte Suprema de EE. UU. (Wikimedia, dominio público), zoom lento.', 'US Supreme Court building photo public domain', WK, 'LA COUR SUPRÊME', st=('TAXES ANNULÉES',), ic='scale', flag='us'), 'Cour suprême'),
S("Mais l'entreprise prévient", add(stamp_paper('NE REVIENDRA PAS', ICON('money', 760, 620, 2.0), 'PRÉVISIONS ↓', 'Le même jour, les prévisions sont revues à la baisse')), 'Prévisions'),
S('Le même jour, PepsiCo revoit à la baisse', R('73', '73_ecran_bourse_rouge.mp4', 'Pantalla de bolsa con cifras en rojo bajando (stock).', 'stock market red numbers falling screen', PX, 'PRÉVISIONS EN BAISSE', st=('LE MÊME JOUR',), ic='down'), 'Prévisions', None),
S("Regardez le cercle", cycle([('AUGMENTER', FRAMB), ('RÉDUIRE', ORANGE), ('PERDRE', VIOLETA), ('BAISSER', VERDE), ('MARGES ↓', CIAN), ('REMONTER', FRAMB)], center='LE CERCLE'), 'Le cercle'),
S("Un an plus tard, PepsiCo est revenu presque à son point de départ", add(bignum('RETOUR', 'AU POINT DE DÉPART · AVEC DES CLIENTS ENCORE PLUS MÉFIANTS', col=FRAMB, leak=FRAMB)), 'Le cercle'),
S("Et selon le magazine ESM, un analyste de BNP Paribas", R('40', '40_analyste_ecrans_bourse.mp4', 'Analista frente a varias pantallas con gráficos (stock, de espaldas).', 'analyste financier écrans graphiques, trader screens', PX, 'TOUT EST SUR LA TABLE', st=('SELON ESM',), ic='down', lw=('BNP PARIBAS', 'ANALYSTE · SELON ESM')), 'Analystes'),
S("Et puis il y a une affaire qui pourrait coûter encore plus cher", ttl('UNE AFFAIRE', 'court'), 'Justice'),
S("En décembre deux mille vingt-cinq, des consommateurs américains déposent une action collective", R('41', '41_tribunal_salle_vide.mp4', 'Sala de tribunal vacía (stock).', 'tribunal salle vide, empty courtroom', PX, 'ACTION COLLECTIVE', st=('DÉCEMBRE 2025',), ic='scale', flag='us'), 'Justice', 'États-Unis'),
S("Ils les accusent d'avoir organisé pendant une dizaine d'années", add(stamp_paper('L\'ACCUSATION', ICON('doc', 760, 620, 2.2), 'ACCUSATION', 'Pas un jugement'), lambda: Pop('scale', 1500, 380, 1.4, .9)), 'Justice', 'Accusation'),
S('Cette plainte reprend des accusations', R('74', '74_documents_juridiques_marteau.mp4', 'Documentos legales y mazo de juez sobre una mesa (stock).', 'documents juridiques marteau juge, legal documents gavel', PX, 'UNE ANCIENNE PROCÉDURE', st=('ABANDONNÉE EN MAI 2025',), ic='doc', flag='us'), 'Justice', None),
S("PepsiCo dénonce des allégations inexactes et non fondées", QUOTE('Des allégations inexactes et non fondées.', 'PepsiCo', extra=[lambda: Stamp('À UN TRIBUNAL DE TRANCHER', 960, 900, LIMON, 2.4, -3, 50)]), 'Justice', 'PepsiCo répond'),
S("Mais pensez à ce que cette histoire raconte", add(VS2(('NÉE POUR', 'POPULAIRE', 'LE SNACK DE TOUT LE MONDE', 'g'), ('ACCUSÉE DE', 'TROP CHER', 'AU TRIBUNAL ET EN RAYON', 'r'), 'CE QUE ÇA RACONTE')), 'Karma'),
# ===================== VERDICT / BALANCE
S("Il faut être juste avec PepsiCo", add(mascot_stage('SOYONS JUSTES', 'LE GROUPE NE S\'EFFONDRE PAS', 'neutral', flash=True), lambda: LightLeak(0, .9, VERDE, .4)), 'Soyons justes'),
S("Au troisième trimestre deux mille vingt-six, son chiffre d'affaires progresse", add(cards(('CHIFFRE D\'AFFAIRES', '+5,6 %', '> 25 MD $', 'g'), ('BÉNÉFICE NET', '+17 %', 'T3 2026', 'g'), title='T3 2026', mascot='smug')), 'Soyons justes', 'T3 2026'),
S('Son bénéfice net grimpe de dix-sept pour cent', R('75', '75_pepsico_bureaux_exterieur.jpg', 'Edificio corporativo de PepsiCo (foto de prensa o Wikimedia).', 'PepsiCo office building photo', WK + ' / ' + PR, 'BÉNÉFICE +17 %', st=('T3 2026', VERDE), ic='up'), 'Soyons justes', None),
S("Dans le monde, ses volumes de snacks progressent de quatre pour cent", add(lambda a, b: worldmap(a, b, hl=[('356', '#26d07c', .2, '', ''), ('156', '#26d07c', .4, '', ''), ('360', '#26d07c', .6, '', ''), ('076', '#26d07c', .8, '', '')], label='+4 % DE VOLUMES DANS LE MONDE')), 'Monde', 'Asie'),
S('Et la hausse des coûts est réelle', R('86', '86_usine_snacks_cuves.mp4', 'Interior de fábrica de alimentos: cubas, cintas, operarios (stock).', 'food factory production interior', PX, 'DES COÛTS RÉELS', st=('POUR TOUT LE MONDE',), ic='up'), 'Coûts', None),
S("Et les Doritos restent l'une des marques de snacks les plus puissantes", BAG('TOUJOURS PUISSANTE', 'L\'UNE DES PLUS GRANDES MARQUES DE SNACKS', ORANGE, extra=[lambda: Pop('fire', 1600, 360, .8, .9)]), 'Doritos'),
S("Mais le karma ne s'intéresse pas au chiffre d'affaires", ttl('LE KARMA S\'INTÉRESSE À LA CONFIANCE', 'rayon_vide'), 'Confiance'),
S("Il arrive quand une marque doit baisser ses prix", seqgrid('QUAND LE KARMA ARRIVE', [(lambda x: ICON('down', x, 470, 1.0, col2=VERDE), 'PRIX ↓'), (lambda x: ICON('store', x, 470, 1.0), 'AFFICHETTE'), (lambda x: ICON('scissors', x, 470, 1.0), 'MOINS'), (lambda x: f'<g transform="translate({x},470)">' + LG(0, 60, '0 %', 150, FRAMB) + '</g>', 'À PLAT')], col=FRAMB), 'Confiance'),
S('Quand un supermarché français affiche dans ses rayons', R('76', '76_rayon_vide_france.mp4', 'Estante vacío en un súper francés (grabar uno mismo o stock).', 'rayon vide supermarché France', GR + ' / ' + PX, 'TROP CHERS POUR ÊTRE VENDUS', st=('EN FRANCE',), ic='store', flag='fr'), 'Confiance', None),
S('Et quand, même avec des prix cassés', R('77', '77_allee_supermarche_deserte.mp4', 'Pasillo de supermercado casi vacío de clientes (stock).', 'empty supermarket aisle no customers', PX, 'LES VOLUMES REFUSENT', st=('DE REPARTIR', FRAMB), ic='down'), 'Volumes', None),
S("Et pendant ce temps, PepsiCo continue d'inventer de nouvelles façons", R('42', '42_snack_proteine_sport.mp4', 'Snack "proteico" / barritas y chips en un contexto fitness (stock, sin marcas).', 'protein snack fitness, chips protéinées sport', PX, 'DES DORITOS PROTÉINÉS', st=('HEALTHY ?', VERDE), ic='check', flag='us', lw=('FÉVRIER 2026', 'ÉTATS-UNIS')), 'Healthy ?'),
S("Un chips né d'un déchet de cuisine qui se rêve aujourd'hui en produit healthy", add(VS2(('1955', 'DÉCHET', 'TORTILLAS À LA POUBELLE', 'r'), ('2026', 'HEALTHY', 'PROTÉINES ET FIBRES', 'g'), 'LE MARKETING A FAIT DU CHEMIN')), 'Marketing'),
S("Et la France dans tout ça", add(lambda a, b: frmap(a, b, label='ET LA FRANCE ?', pins=[('paris', '1994 · ARRIVÉE', '#ff8a1f', .6)], flash=True), lambda: Counter('1994', 1640, 860, 100, LIMON, .3, .9, frm=1955)), 'France', '1994'),
S("Plus de trente ans plus tard, la marque est partout", R('43', '43_rayon_chips_france_2026.mp4', 'Pasillo de chips en un súper francés, mucha variedad (grabar uno mismo).', 'rayon chips supermarché France 2026', GR, 'PARTOUT', st=('+30 ANS',), ic='chip', flag='fr'), 'France'),
S("En juin, il annonce le chef Gordon Ramsay comme partenaire mondial", R('44', '44_chef_cuisine_assiette_garnie.mp4', 'Chef en cocina emplatando un plato garnizado (stock, sin cara reconocible).', 'chef cuisine dressage assiette, chef plating food', PX, 'UN CHEF STAR', st=('DORITOS LOADED', ORANGE), ic='fire', lw=('JUIN 2026', 'PARTENAIRE MONDIAL')), 'Montée en gamme', 'Juin 2026'),
S("Et il promet de les déployer dans de nouvelles villes", lambda a, b: frmap(a, b, label='BIENTÔT ?', pins=[('paris', 'PARIS ?', '#ff8a1f', .4), ('lyon', 'LYON ?', '#ff8a1f', .8), ('marseille', 'MARSEILLE ?', '#ff8a1f', 1.2)]), 'France', 'Loaded'),
S("Mais pendant que la marque monte en gamme, le rayon, lui, se crispe", SCN('rayon', 'LE RAYON SE CRISPE', extra=[lambda: Pop('warn', 1700, 420, 1.0, .9)]), 'Négociations'),
S("Chaque hiver, industriels et supermarchés français renégocient leurs prix", add(cards(('DÉBUT', '1ᵉʳ DÉC.', 'NÉGOCIATIONS', 'b'), ('FIN', '1ᵉʳ MARS', 'ACCORDS SIGNÉS', 'y'), title='CHAQUE HIVER', mascot='neutral')), 'Négociations', 'France'),
S("Pour deux mille vingt-six, selon l'observatoire officiel des négociations commerciales", add(VS2(('DEMANDÉ', '+3,5 %', 'PAR LES INDUSTRIELS', 'r'), ('OBTENU', '+0,05 %', 'PRIX D\'ACHAT', 'g'), 'NÉGOCIATIONS 2026')), 'Négociations', 'Observatoire'),
S("Au final, les prix d'achat n'ont augmenté que", R('78', '78_negociation_signature.mp4', 'Firma de un contrato en una mesa (manos, stock).', 'signature contrat, contract signing hands', PX, '+0,05 %', st=('QUASI-STABILITÉ', VERDE), ic='check', flag='fr'), 'Négociations', '2026'),
S("Et le patron de Coopérative U, Dominique Schelcher", R('45', '45_magasin_france_rayon_prix.mp4', 'Supermercado francés, pasillo con etiquetas de precio (grabar uno mismo).', 'supermarché France étiquettes prix rayon', GR + ' / ' + PX, 'DES BAISSES DE PRIX', st=('PARMI LES EXEMPLES : LES CHIPS',), ic='down', flag='fr', lw=('DOMINIQUE SCHELCHER', 'COOPÉRATIVE U')), 'Coopérative U'),
S("Autrement dit, en France, les supermarchés ne veulent plus entendre parler de hausses", add(wb('noir'), lambda: KText('PLUS DE HAUSSES', 380, 170, FRAMB, .2, .1, glow=10, style='pop'), lambda: Pop('x', 960, 760, .9, 1.0)), 'Supermarchés'),
S("Selon LSA, deux mille vingt-six est aussi une année de tensions", R('46', '46_pommes_de_terre_recolte.mp4', 'Cosecha de papas en un campo francés (stock).', 'récolte pommes de terre champ France', PX, 'POMMES DE TERRE', st=('TENSIONS 2026', FRAMB), ic='warn', lw=('FILIÈRE', 'SELON LSA')), 'Pommes de terre', 'Selon LSA'),
S("Et les nouvelles négociations commencent maintenant", add(bignum('DÉCEMBRE', 'LES NOUVELLES NÉGOCIATIONS COMMENCENT MAINTENANT', col=LIMON, extra=[lambda: Pop('clock', 1600, 820, .8, 1.0)])), 'Négociations', '2027'),
S("Si PepsiCo remonte ses prix aux États-Unis", add(VS2(('ÉTATS-UNIS', '↑', 'LES PRIX REMONTENT', 'r'), ('FRANCE · 2027', '?', 'QUE DEMANDERA-T-IL ?', 'y'), 'ET CHEZ NOUS ?')), 'France', '2027'),
S("Et cette fois, qui osera dire non", add(mascot_stage('QUI OSERA DIRE NON ?', '', 'smug'), lambda: Pop('q', 600, 640, .5, 1.0), lambda: Pop('store', 1320, 640, 1.0, .9)), 'Supermarchés'),
# ===================== CIERRE
S("Et maintenant, c'est à vous", add(mascot_stage('À VOUS', 'COMBIEN PAYEZ-VOUS VOTRE PAQUET ?', 'smug', screen=[lambda: btn('com', .5), lambda: Rays(960, 560, LIMON, 0, alpha=.18)]), lambda: Pop('chips', 560, 660, 1.0, .8)), 'Commentaires'),
S("Et est-ce que vous avez déjà eu l'impression", R('82', '82_main_ouvre_paquet_chips.mp4', 'Mano abriendo un paquete de chips y mirando adentro (aire, pocos chips) — grabar uno mismo, sin marca visible.', 'ouvrir paquet chips moitié vide, opening chips bag half empty', GR, 'MOINS DANS LE SACHET ?', st=('DITES-LE',), ic='q'), 'Commentaires', None),
S("Dites-le en commentaire, avec le nom de votre supermarché", R('47', '47_main_telephone_commentaire.mp4', 'Mano escribiendo en el celular (comentando), plano cerrado, pantalla ilegible.', 'main écrit commentaire smartphone, typing phone close up', GR + ' / ' + PX, '', more=(lambda: btn('com', .2), lambda: T('DITES-LE EN COMMENTAIRE', 300, 100, '#ffffff', .2), lambda: ST('ON LIT TOUT', 1480, 860, bg=LIMON, t_in=1.0))), 'Commentaires'),
S("Et si vous voulez savoir qui sera le prochain à passer à la caisse", mascot_stage('ABONNEZ-VOUS', 'LA PROCHAINE MARQUE…', 'smug', screen=[lambda: btn('sub', .3), lambda: Rays(960, 560, FRAMB, 0, alpha=.18)]), 'Abonnez-vous'),
S("La prochaine fois, on parle d'une marque que presque tous les hommes", add(wb('noir'), lambda: Hero('<g transform="translate(960,600)"><rect x="-60" y="-260" width="120" height="420" rx="40" fill="#4f7dff" stroke="#05060f" stroke-width="8"/><rect x="-140" y="-300" width="280" height="70" rx="16" fill="#dfe6ff" stroke="#05060f" stroke-width="8"/>' + LG(0, 60, '?', 160, '#ffffff') + '</g>', .2), lambda: KText('DANS LA SALLE DE BAINS', 150, 100, '#ffffff', .3, .08, hl=(3,), box=True), lambda: Stamp('LA SEMAINE PROCHAINE', 1450, 820, LIMON, 1.2, -8, 60)), 'Prochaine vidéo'),
S('Celle qui vous a vendu des lames de plus en plus chères', R('79', '79_lames_rasoir_gros_plan.mp4', 'Primer plano de cuchillas/maquinilla de afeitar genérica (SIN marca visible).', 'lames rasoir gros plan, razor blades close up', PX, 'DES LAMES', st=('LA SEMAINE PROCHAINE', FRAMB), ic='q'), 'Prochaine vidéo', None),
S("En mille neuf cent cinquante-cinq, à Disneyland, des tortillas finissaient à la poubelle", add(lambda a, b: film(a, b, '1955', sub='DES TORTILLAS À LA POUBELLE', tl='ARCHIVES')), 'Retour au début'),
S("Quelqu'un a eu l'idée d'en faire des petites choses dorées", R('80', '80_tortillas_coupees_triangles.mp4', 'Manos cortando tortillas en triángulos sobre una tabla (grabar uno mismo o stock).', 'couper tortillas triangles, cutting tortillas triangles', GR + ' / ' + PX, 'DES PETITES CHOSES DORÉES', st=('POUR TOUT LE MONDE',), ic='chip'), 'Retour au début', None),
S("Soixante-dix ans plus tard, la scène s'est inversée", add(VS2(('1955', 'GRATUIT', 'ON LES JETAIT', 'g'), ('2026', 'TROP CHER', 'ON LES LAISSE EN RAYON', 'r'), '70 ANS PLUS TARD')), 'Retour au début'),
S("Aujourd'hui, à Disneyland Paris, on peut manger des Doritos Loaded", R('48', '48_plat_nachos_garni.mp4', 'Plato de nachos/chips con salsas y queso fundido (primer plano, stock o grabado).', 'nachos garnis fromage fondu, loaded nachos close up', PX + ' / ' + GR, 'DORITOS LOADED', st=('PRODUIT PREMIUM', ORANGE), ic='fire', lw=('DISNEYLAND PARIS', '2026')), 'Premium'),
S("Les tortillas qu'on jetait à la poubelle sont devenues", R('81', '81_restaurant_parc_theme.mp4', 'Restaurante temático / mesa con plato premium (stock, sin personajes ni logos de parques).', 'theme restaurant premium dish', PX, 'UN PRODUIT PREMIUM', st=('VENDU DANS UN PARC',), ic='money'), 'Premium', None),
S("La boucle est bouclée", add(cycle([('POUBELLE', VERDE), ('POPULAIRE', AZUL), ('TROP CHER', FRAMB), ('PREMIUM', LIMON)], center='LA BOUCLE')), 'La boucle'),
S("Doritos avait promis des petites choses dorées pour presque rien", add(BAG('LE DORÉ', 'AUJOURD\'HUI, C\'EST SURTOUT LE PRIX', '#ffe14d', extra=[lambda: Stamp('PRIX', 1450, 330, FRAMB, 1.4, -8, 100), lambda: Particles(40, 'dot', LIMON, .2, speed=-80)])), 'Le doré'),
S("Parce qu'aucune marque n'est trop grande", add(ttl('ILS L\'ONT CHERCHÉ', 'rayon_vide', flash=False), lambda: Rays(960, 540, FRAMB, .3, alpha=.22), lambda: Particles(30, 'dot', LIMON, .2, speed=-70), lambda: btn('sub', 2.5), lambda: Chip('La semaine prochaine : la salle de bains', 'l', 3.0, FRAMB)), 'Fin'),
]

def build():
    anchors._last[0] = 0
    starts = [find(a)[0] for a, *_ in SHOTS]
    chap_idx = {}
    anchors._last[0] = 0
    for a, c in CHAP_AT: chap_idx[find(a)[0]] = c
    anchors._last[0] = 0
    END_T = END + 3.5
    BrandFrame.TOTAL = END_T; BrandFrame.CHAP_T = sorted(t for t, c in chap_idx.items() if c > 0)
    out = []; cur = 0
    for i, (a, f, cl, cr) in enumerate(SHOTS):
        t0 = 0.0 if i == 0 else max(0.0, starts[i] - 0.08)
        t1 = (starts[i + 1] - 0.08) if i + 1 < len(SHOTS) else END_T
        new_chap = False
        for st, c in chap_idx.items():
            if abs(starts[i] - st) < .05: cur = c; new_chap = c > 0
        sh = f(t0, t1); sh.anchor = a
        real = bool(getattr(sh, 'real', None))
        cta = any(a.startswith(c) for c in CTA_AT)
        # ritmo v4: partículas/barrido en todos los planos + destello diagonal en 2 de cada 3 cortes
        if not real:
            if i % 2 == 0: sh.screen.insert(0, Particles(18, 'dot', CIAN if i % 4 else LIMON, .0, seed=i, speed=40))
            else: sh.screen.append(Sweep(.25, .8, strength=.2))
            if getattr(sh, 'flash', False): sh.screen.append(Wipe())
        else:
            sh.screen.insert(0, Particles(14, 'dot', CIAN if i % 2 else LIMON, .0, seed=i, speed=35, area=(0, 120, 1920, 1000)))
        if i > 0 and not new_chap and not cta and i % 3 != 0 and not getattr(sh, 'flash', False):
            sh.screen.append(Slash(0.0, AZUL if i % 2 else VIOLETA, FRAMB if i % 2 else LIMON)); sh.slash = True
        # etiquetas de tema (izquierda bajo la barra de capítulos, derecha bajo el logo)
        if cl: sh.screen.append(Chip(cl, 'l', .15, AZUL if not real else FRAMB))
        if cr: sh.screen.append(Chip(cr, 'r', .55, LIMON, outline=True))
        if new_chap: sh.screen.append(Stinger(CHAPTERS[cur])); sh.stinger = True
        elif cta: sh.screen.append(Stinger('ABONNEZ-VOUS')); sh.stinger = True
        sh.screen.append(BrandFrame(cur, t0=t0, real=real))
        out.append(sh)
    return out

if __name__ == '__main__':
    sh = build()
    tot = sh[-1].t1; real = sum(s.t1 - s.t0 for s in sh if getattr(s, 'real', None))
    print(len(sh), 'planos ·', round(tot, 1), 's · real', round(real, 1), f'({real / tot * 100:.0f} %)')
    r8 = sum(min(s.t1, 480) - s.t0 for s in sh if getattr(s, 'real', None) and s.t0 < 480)
    print('primeros 480 s: real', f'{r8 / 480 * 100:.0f} %', '· planos', sum(1 for s in sh if s.t0 < 480))
    print('largos', [(round(s.t1 - s.t0, 1), s.anchor[:40]) for s in sh if s.t1 - s.t0 > 9])

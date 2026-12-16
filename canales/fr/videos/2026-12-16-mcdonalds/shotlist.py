# Plan de planos — Ils l'ont cherché · McDonald's (16-dic-2026)
# Cada entrada: (frase ancla del guion donde empieza el plano, fábrica(t0, t1)).
# Regla del usuario: ~35 % material real del editor (RM) y ~65 % Claude, con algo en pantalla todo el tiempo;
# los primeros 8 minutos son los más cargados (planos más cortos y más variedad).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import anchors
from anchors import find, END
sys.path.insert(0, os.path.join(HERE, '..', '..', 'motor', 'produccion'))
from scenes import *
import mg
from mg import KText, Counter, Burst, Wipe, Sweep, DrawLine, Arc, Particles, Strike, TagIn, Rays, Stamp, Shake, Scribble, Countdown, LightLeak, Hero

# ---------- objetos ilustrados para los planos "héroe"
def moneybag(x, y, s=1, sym='€'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-110 Q0,-90 30,-110 L18,-80 Q70,-40 70,20 Q70,80 0,80 Q-70,80 -70,20 Q-70,-40 -18,-80Z" fill="#d9a63a" stroke="#8a6410" stroke-width="5"/>'
            f'<path d="M-24,-82 Q0,-70 24,-82" stroke="#8a6410" stroke-width="7" fill="none"/>' + f'<text y="45" text-anchor="middle" font-family="League Gothic" font-size="92" fill="#6a4a08">{sym}</text></g>')
def fries(x, y, s=1):
    o = f'<g transform="translate({x},{y}) scale({s})">'
    o += ''.join(f'<rect x="{-60 + i * 16}" y="{-120 - (i % 3) * 18}" width="13" height="110" rx="4" fill="#ffd24d" stroke="#d9a200" stroke-width="2"/>' for i in range(8))
    o += '<path d="M-75,-40 L75,-40 L58,90 L-58,90Z" fill="#ff3d7f"/><path d="M-75,-40 L75,-40 L70,-10 L-70,-10Z" fill="#e02a6a"/></g>'
    return o
def building_icon(x, y, s=1, col='#0c1440'):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><path d="M-110,90 H110 M-90,90 V-20 M-45,90 V-20 M0,90 V-20 M45,90 V-20 M90,90 V-20 M-110,-20 H110 L0,-100Z"/></g>'
def scale_icon(x, y, s=1, col='#0c1440'):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><path d="M0,-100 V90 M-70,90 H70 M-110,-60 H110"/><path d="M-110,-60 L-150,20 H-70Z M110,-60 L70,20 H150Z"/></g>'

def hero(obj, title='', sub='', col=LIMON, ttl_col='#ffffff', extra=()):
    # objeto ilustrado bajo un reflector, con rayos que giran, brillo y título con glow (estilo del gancho de referencia)
    def f(t0, t1):
        sh = Shot(t0, t1, bgplate('stage'), [Rays(960, 600, col, .1, world=True), Hero(obj, .15)], cam=(1.0, 1.06, (.5, .52), (.5, .5)), name='hero'); sh.kind = 'stage_cards'; sh.nosplit = t1 - t0 < 6
        if title: sh.screen.append(KText(title, 150, 120, ttl_col, .1, .09, glow=8, hl=(len(title.split(' ')) - 1,), hlcol=col))
        if sub: sh.screen.append(KText(sub, 960, 54, '#f4f1ff', .7, .05, font='sgb', shadow=6))
        for e in extra: sh.screen.append(e() if callable(e) and not hasattr(e, 'draw') else e)
        return sh
    return f
def bignum(num, sub, icon='', col=LIMON, frm=0.0, scrib=False, leak=None, extra=()):
    # cifra gigante con glow sobre negro texturizado, subrayado que crece, ícono con rayos abajo a la derecha
    def f(t0, t1):
        sh = Shot(t0, t1, plate_tex('noir'), [], cam=(1.0, 1.07, (.5, .5), (.5, .5)), name='bignum'); sh.kind = 'datacard'
        lays = []
        if icon: lays += [Rays(1620, 830, col, .5, n=14, r0=40, r1=300, alpha=.35, world=True), Hero(icon, .55)]
        sh.layers += lays
        big = 300 if len(num) <= 7 else 220
        sh.screen += [LightLeak(0, 1.0, leak or col, .45), Counter(num, 960, 470, big, col, .15, .9, frm=frm, glow=12),
                      DrawLine([(660, 640), (1260, 640)], col, 1.0, .4, 8), KText(sub, 710, 44, '#f4f1ff', 1.1, .05, font='sgb', shadow=6)]
        if scrib: sh.screen.append(Scribble(960, 470, 430, 190, FRAMB, 1.4, .55))
        for e in extra: sh.screen.append(e() if callable(e) and not hasattr(e, 'draw') else e)
        return sh
    return f
def stamp_paper(title, icon_svg, stamp, sub='', col=FRAMB):
    # papel crema + ícono + sello de goma que cae con sacudida
    def f(t0, t1):
        sh = Shot(t0, t1, plate_tex('papel'), [Hero(icon_svg, .3)], cam=(1.0, 1.06, (.5, .5), (.5, .5)), name='stamp'); sh.kind = 'paper'
        sh.screen += [KText(title, 190, 130, '#0c1440', .05, .08, shadow=0, hl=(len(title.split(' ')) - 1,), hlcol=FRAMB)]
        if sub: sh.screen.append(KText(sub, 330, 60, '#ff3d7f', .4, .05, font='serif', shadow=0))
        sh.screen += [Stamp(stamp, 1240, 760, col, .9), Shake(.95, .25, 12)]
        return sh
    return f
def seqgrid(title, items, col=AZUL):
    # cuadrícula synthwave + íconos que aparecen en secuencia con ráfaga ("PRIMERO… LUEGO… LUEGO…")
    def f(t0, t1):
        n = len(items); dur = t1 - t0; step = min(1.2, max(.5, (dur - 1) / n))
        lays = []
        scr = [KText(title, 120, 96, '#ffffff', .05, .12, glow=6)]
        for i, (svg, lab) in enumerate(items):
            x = 960 + (i - (n - 1) / 2) * (1500 / max(n, 1)); ti = .4 + i * step
            lays.append(Hero(svg(x) if callable(svg) else svg.replace('XX', str(x)), ti))
            scr += [Burst(x, 470, LIMON, ti + .05, 150), KText(lab, 640, 50, LIMON, ti + .15, .04, font='sgb', x=x, shadow=6)]
        sh = Shot(t0, t1, bgplate('grid'), [Rays(960, 470, col, 0, alpha=.15, world=True)] + lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), name='seq'); sh.kind = 'board'; sh.cuts = []; sh.nosplit = True
        sh.screen += scr
        return sh
    return f

REAL = {}   # num -> dict para la lista de material
def RM(num, fname, desc, buscar, ref, prio='imprescindible', ov=lambda: []):
    REAL[num] = dict(num=num, fname=fname, desc=desc, buscar=buscar, ref=ref, prio=prio)
    def f(t0, t1):
        sh = real_slot(t0, t1, num, fname, desc, overlay=ov()); sh.kind = 'real_slot'; return sh
    return f

# ---------- piezas reutilizables
def T(txt, y=540, size=200, col='#ffffff', t_in=.1, anim='stamp', glow=0):
    # texto cinético palabra por palabra (motion graphics) sobre las tomas del editor
    import re as _r; txt = _r.sub(r'(\d) (\d)', '\\1\u00a0\\2', txt)
    n = len(txt.split(' '))
    return KText(txt, y, size, col, t_in, .08, glow=glow, shadow=14, hl=((n - 1,) if (n > 1 and col == '#ffffff') else ()), style='pop' if n == 1 else 'up')
def add(f, *layers):
    # agrega capas de motion graphics (en pantalla) a una fábrica de plano
    def g(t0, t1):
        sh = f(t0, t1)
        for l in layers: sh.screen.append(l() if callable(l) and not hasattr(l, 'draw') else l)
        return sh
    return g
def ST(txt, x, y, bg=LIMON, col='#04050d', t_in=.5, rot=-6, size=54): return ov_sticker(txt, x, y, bg=bg, col=col, t_in=t_in, rot=rot, size=size)
def IC(kind, x, y, t_in=.4, size=190): return ov_icon(kind, x, y, t_in, size)
def LW(t, s): return ov_lower(t, s)
def btn(kind, t_in=.3): return btn_layer(kind, t_in)
def svgtxt(x, y, txt, size=60, col='#f4f1ff', font='Sora', weight=800, anchor='middle', ls=0):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{col}" letter-spacing="{ls}">{txt}</text>'
def LG(x, y, txt, size=200, col='#f4f1ff'): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="League Gothic" font-size="{size}" fill="{col}">{txt}</text>'
def chip(x, y, txt, col='#4f7dff', size=44):
    w = len(txt) * size * .62 + 60
    return f'<g><rect x="{x-w/2}" y="{y-size*1.1}" width="{w}" height="{size*1.6}" rx="{size*.4}" fill="#070a1c" stroke="{col}" stroke-width="4" filter="url(#glow2)"/>' + svgtxt(x, y + size * .1, txt, size, '#f4f1ff') + '</g>'
def wb(bg, title='', kicker='', texts=(), stickers=(), slots=(), flash=False):
    return lambda t0, t1: board(t0, t1, bg=bg, title=title, kicker=kicker, texts=texts, stickers=stickers, slots=slots, flash=flash)
def sc(bg, actors=(), svg=(), hud=None, flash=False, blur=0):
    return lambda t0, t1: scene(t0, t1, bg, actors=actors, svg=svg, hud=hud, flash=flash, blur=blur)
def cu(expr='focus', neural=False, hud=None, svg=(), bg='resto', shirt=BLEU):
    return lambda t0, t1: closeup(t0, t1, bg=bg, expr=expr, shirt=shirt, neural=neural, hud=hud, svg=svg)
def cards(l, r, title='', kicker='', mascot=None, flash=False, extra=()):
    def f(t0, t1):
        sh = stage_cards(t0, t1, l, r, title=title, kicker=kicker, mascot=mascot, flash=flash)
        for e in extra: sh.screen.append(e)
        return sh
    return f
def mascot_stage(title='', kicker='', expr='smug', svg=(), screen=(), flash=False):
    def f(t0, t1):
        lays = [Fn(mascot_fn(expr))]
        mgl = []
        if title: mgl.append(KText(title, 205, 170, '#ffffff', .05, .1, glow=6, style='pop', hl=((len(title.split(' ')) - 1,) if len(title.split(' ')) > 1 else ())))
        if kicker: lays.append(L(svgtxt(960, 330, kicker, 30, '#8fb0ff', ls=8), .5, 'fade'))
        for s, ti, an in svg: lays.append(L(s, ti, an))
        sh = Shot(t0, t1, bgplate('stage'), lays, cam=(1.0, 1.07, (.5, .5), (.5, .47)), flash=flash, name='stage'); sh.kind = 'stage_cards'; sh.nosplit = True
        sh.screen += mgl + [Sweep(.25, .8)]
        for e in screen: sh.screen.append(e() if callable(e) else e)
        return sh
    return f
def dc(kicker, big, label, source, col=FRAMB, flash=False): return lambda t0, t1: datacard(t0, t1, kicker, big, label, source, bigcol=col, flash=flash)
def nn(icon, l1, l2, col2=FRAMB): return lambda t0, t1: neon(t0, t1, icon, l1, l2, col2=col2)
def ttl(txt, bg='street', flash=True): return lambda t0, t1: title_card(t0, t1, txt, bg=bg, flash=flash)
def cycle(labels, center='LE CERCLE'):
    def f(t0, t1):
        n = len(labels); lays = []
        lays.append(L('<circle cx="960" cy="560" r="330" fill="none" stroke="#4f7dff" stroke-width="6" stroke-dasharray="14 18" filter="url(#glow2)"/>', 0, 'fade'))
        lays.append(L(LG(960, 600, center, 120, '#ffffff'), .1, 'stamp'))
        dur = t1 - t0
        for i, (txt, col) in enumerate(labels):
            a = -math.pi / 2 + 2 * math.pi * i / n; x = 960 + 330 * math.cos(a); y = 560 + 330 * math.sin(a)
            lays.append(L(chip(x, y + 12, txt, col, 38), .3 + i * min(.9, dur / (n + 1)), 'pop'))
        sh = Shot(t0, t1, plate_tex('noir'), lays, cam=(1.0, 1.06, (.5, .5), (.5, .5)), name='cycle'); sh.kind = 'board'; sh.cuts = []
        return sh
    return f
def walk(bg, x0, x1, y=900, s=1.3, shirt=BLEU, face='neutral', extra='', hud=None, svg=(), others=()):
    return sc(bg, actors=[Walker(x0, x1, y, s, shirt, 0, None, face=face, extra=extra)] + list(others), svg=svg, hud=hud)
def stand(bg, x=960, s=1.4, shirt=BLEU, face='neutral', arm='down', extra='', hud=None, svg=(), others=(), flip=False):
    return sc(bg, actors=[Stander(x, 960 if s >= 1.4 else 900, s, shirt, face=face, arm=arm, extra=extra, flip=flip)] + list(others), svg=svg, hud=hud)

US14 = ['Colorado', 'Montana', 'Nebraska', 'Utah', 'Wyoming', 'Idaho', 'Iowa', 'Kansas', 'Missouri', 'Oregon', 'Washington', 'Wisconsin', 'Michigan', 'New Mexico']

SHOTS = [
# ================= GANCHO (0:00–~1:30) — apertura: mapa del mundo que se enciende
("Quatre novembre deux mille vingt-six", add(lambda a, b: worldmap(a, b, hl=[('840', '#4f7dff', .4, 'ÉTATS-UNIS · Nº 1', 'usa', (-160, -170)), ('250', '#ff3d7f', 1.2, 'FRANCE · Nº 2', 'france', (40, -170))], label='', flash=True), lambda: KText('4 NOVEMBRE 2026', 960, 150, '#ffffff', .1, .12, hl=(2,), underline=True, glow=4), lambda: TagIn('RÉSULTATS McDONALD\'S'), lambda: Burst(*MAPS['world_pts']['france'], FRAMB, 1.2, 140), lambda: Burst(*MAPS['world_pts']['usa'], AZUL, .4, 140), lambda: Particles(30, 'dot', HIELO))),
("Dans la liste des pays qui reculent", RM('01', '01_mcdo_facade_nuit.mp4', 'Fachada de un McDonald\'s en Francia de noche, letrero encendido, gente pasando. Toma lenta o paneo.', 'McDonald\'s façade nuit France, restaurant McDo enseigne lumineuse', 'Grabar uno mismo / Pexels-Pixabay (licencia libre) / kit de prensa McDonald\'s France', ov=lambda: [T('▼ RECUL', 520, 230, FRAMB, glow=8), ST('2ᵉ FOIS D\'AFFILÉE', 1480, 260, bg=FRAMB, col='#ffffff')])),
("La France. Son deuxième marché", add(lambda a, b: frmap(a, b, pins=[('paris', 'PARIS', '#ff3d7f', .3)], zoom=(1.0, 1.15)), lambda: KText('SON 2ᵉ MARCHÉ AU MONDE', 170, 120, '#ffffff', .15, .1, hl=(1,), box=True), lambda: Burst(*MAPS['fr_cities']['paris'], FRAMB, .4, 120))),
("Le pire, c'est que six mois plus tôt", add(walk('street_price', 260, 760), lambda: TagIn('SIX MOIS PLUS TÔT · MAI 2026', .1, FRAMB), lambda: Particles(16, '€', LIMON, .3, speed=90, size=44), lambda: KText('IL BAISSE SES PRIX', 230, 110, '#ffffff', .6, .1, hl=(3,), box=True))),
("Un menu à cinq euros", RM('02', '02_affiche_menu_5euros.mp4', 'Afiche o pantalla del menú a 5 € en un McDo francés (promoción de mayo 2026). Plano cerrado del precio.', 'McDo menu 5 euros affiche, McDonald\'s France petit prix 2026', 'Grabar en restaurante / fotos del kit de prensa McDonald\'s France (mayo 2026)', ov=lambda: [Counter('5 €', 960, 540, 380, LIMON, .1, .8, frm=9, glow=10), Burst(960, 540, LIMON, .9, 300), ST('MAI 2026', 1500, 230)])),
("Des Best Of à sept euros cinquante", add(cards(('AVANT', '9 €', 'BEST OF', 'r'), ('5 MAI 2026', '7,50 €', 'BEST OF', 'g'), title='LA BAISSE', kicker='McDONALD\'S FRANCE'), lambda: Strike(250, 500, 530, 440, .9), lambda: DrawLine([(640, 470), (1260, 470)], VERDE, 1.3, .4, 8, arrow=True))),
("Moins cher. Et pourtant", add(lambda a, b: Shot(a, b, plate_tex('grille'), [], cam=(1.0, 1.08, (.5, .5), (.5, .5)), name='mg'), lambda: Wipe(), lambda: KText('MOINS CHER.', 400, 210, '#ffffff', .15, .12, style='pop'), lambda: KText('ET POURTANT…', 660, 210, '#ffffff', .8, .14, hl=(1,), box=True, style='up'), lambda: Burst(960, 400, AZUL, .4, 420), lambda: Particles(26, 'dot', FRAMB, .5, speed=-80))),
("plus personne ne revient", RM('03', '03_salle_vide.mp4', 'Sala de un McDo casi vacía: mesas libres, pocas personas. Toma fija o travelling lento.', 'restaurant fast-food vide, salle McDonald\'s déserte', 'Grabar uno mismo (sin rostros reconocibles) / Pexels-Pixabay', ov=lambda: [T('PERSONNE NE REVIENT', 540, 150)])),
("Aujourd'hui, on vous raconte comment", mascot_stage('LE ROI DU BURGER', 'PAS CHER… JUSQU\'ICI', 'smug', svg=[(crown().replace('<path', '<path transform="translate(960,1440) scale(4.2)"'), .6, 'pop')], screen=[lambda: Burst(960, 330, LIMON, .7, 200)])),
("a fait payer ses clients jusqu'à les perdre", add(sc('resto', actors=[Walker(900, 1900, 920, 1.25, GREYS[0], face='neutral'), Walker(700, 1950, 940, 1.3, GREYS[1], face='neutral')], svg=[(chip(960, 300, 'CLIENTS PERDUS', FRAMB, 46), .3, 'pop')]), lambda: Counter('−1 −2 −3', 960, 450, 1, FRAMB) if False else Sweep(.2, .7), lambda: DrawLine([(700, 640), (1750, 640)], FRAMB, .2, 1.2, 8, arrow=True))),
('Et pourquoi le karma le rattrape enfin', bignum('KARMA', 'ET POURQUOI IL LE RATTRAPE ENFIN', col='#ffffff', leak=FRAMB)),
("Restez jusqu'à la fin", add(sc('server', svg=[(screen_box(660, 260, 600, 340, CIAN), 1.4, 'fade'), (LG(960, 470, 'PRIX = ?', 160, '#7defff'), 1.6, 'stamp')]), lambda: Countdown(3, .42), lambda: TagIn('RESTEZ JUSQU\'À LA FIN', 1.4, CIAN), lambda: Arc(960, 430, 300, CIAN, 1.5, 1.2))),
("le prix de votre Big Mac n'est peut-être même plus décidé par un humain", RM('04', '04_borne_commande_ecran.mp4', 'Primer plano de una borne/pantalla táctil de pedido en un McDo, dedo navegando el menú y precios.', 'borne de commande McDonald\'s, écran tactile commande fast-food', 'Grabar uno mismo en restaurante', ov=lambda: [T('DÉCIDÉ PAR UN ORDINATEUR ?', 540, 130, '#ffffff'), IC('q', 1700, 250, .6)])),
("Mais d'abord, une question simple", add(cu('focus', neural=True, svg=[(qmark(1350, 360, 1.2), .5, 'pop')]), lambda: Arc(960, 600, 360, AZUL, .2, 1.0), lambda: TagIn('UNE QUESTION SIMPLE', .1))),
("Comment une marque qui a vu grandir toute la France", RM('05', '05_famille_mcdo_souvenir.mp4', 'Familia o niños comiendo en un fast-food, ambiente cálido (sin logos de otras marcas). Puede ser foto antigua con movimiento.', 'famille fast-food enfants repas, anniversaire restaurant enfants', 'Pexels-Pixabay (licencia libre) / archivo familiar propio', 'deseable', ov=lambda: [LW('TOUTE UNE GÉNÉRATION', 'DEPUIS 1972')])),
("devenir celle où l'on réfléchit à deux fois avant d'entrer", stand('street', 760, 1.35, face='neutral', svg=[(thought(820, 420, 'J\'ENTRE ?'), .4, 'pop')])),
("Commençons par ce qu'elle vous avait promis", ttl('CE QU\'ELLE VOUS AVAIT PROMIS', 'stand')),
# ================= HISTORIA (1948 → hoy)
("Mille neuf cent quarante-huit, en Californie", lambda a, b: film(a, b, '1948', sub='SAN BERNARDINO · CALIFORNIE', tl='ARCHIVES', flash=True)),
("Deux frères, Richard et Maurice McDonald", RM('06', '06_freres_mcdonald_archive.jpg', 'Foto de archivo de Richard y Maurice McDonald o del primer restaurante de San Bernardino (1948). Con zoom lento.', 'Richard Maurice McDonald frères photo archive, premier McDonald\'s San Bernardino 1948', 'Wikimedia Commons (dominio público) / sección historia de corporate.mcdonalds.com', ov=lambda: [LW('RICHARD & MAURICE McDONALD', 'SAN BERNARDINO · 1948')])),
("Plus de serveurs. Plus d'assiettes", wb('noir', title='LA RECETTE', texts=[(chip(560, 520, 'SERVEURS ✕', FRAMB), .2, 'pop'), (chip(1360, 520, 'ASSIETTES ✕', FRAMB), .7, 'pop'), (chip(960, 720, 'CARTE MINUSCULE', AZUL), 1.3, 'pop')])),
('Une carte minuscule', RM('60', '60_menu_1948_archive.jpg', "Foto de archivo del menú o del mostrador del primer McDonald's (años 40-50).", "premier menu McDonald's 1948 archive, McDonald's speedee service 1950s", 'Wikimedia Commons (dominio público / CC)', 'deseable', ov=lambda: [T('UNE CARTE MINUSCULE', 540, 150, '#ffffff')])),
("Et une cuisine organisée comme une chaîne d'usine", sc('kitchen', actors=[Stander(x, 930, 1.15, '#dce6ff', face='neutral', arm=('hold' if i % 2 else 'down'), flip=False) for i, x in enumerate((420, 720, 1020, 1320, 1620))])),
("Le résultat, c'est un hamburger à quinze cents", hero(burger(960, 600, 2.6), 'UN HAMBURGER À 15 CENTS', 'SERVI EN QUELQUES SECONDES', LIMON, extra=[lambda: Counter('15 ¢', 1560, 330, 200, LIMON, .6, .9, glow=10)])),
('Servi en quelques secondes', RM('79', '79_plateau_servi_comptoir.mp4', 'Bandeja servida y empujada sobre el mostrador hacia el cliente (manos), rápido.', 'plateau servi comptoir fast-food rapide', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('EN QUELQUES SECONDES', 540, 140, LIMON, glow=6)])),
("Retenez bien cette promesse", mascot_stage('LA PROMESSE', '', 'neutral', svg=[(chip(420, 520, 'ON SAIT CE QU\'ON MANGE', AZUL, 34), .8, 'pop')])),
("On est servi tout de suite", mascot_stage('LA PROMESSE', '', 'smug', svg=[(chip(420, 520, 'ON SAIT CE QU\'ON MANGE', AZUL, 34), 0, 'fade'), (chip(1500, 520, 'SERVI TOUT DE SUITE', AZUL, 34), .1, 'pop')])),
("Et on peut se le payer sans compter", mascot_stage('LA PROMESSE', '', 'smug', svg=[(chip(420, 520, 'ON SAIT CE QU\'ON MANGE', AZUL, 34), 0, 'fade'), (chip(1500, 520, 'SERVI TOUT DE SUITE', AZUL, 34), 0, 'fade'), (chip(960, 880, 'SANS COMPTER', LIMON, 46), .1, 'pop')])),
("En mille neuf cent soixante et un", RM('07', '07_ray_kroc_archive.jpg', 'Foto de archivo de Ray Kroc (años 50-60) o de una máquina de milk-shakes Multimixer.', 'Ray Kroc photo archive 1961, Multimixer milkshake machine', 'Wikimedia Commons / Library of Congress / sección historia de corporate.mcdonalds.com', ov=lambda: [LW('RAY KROC', 'VENDEUR DE MACHINES À MILK-SHAKES')])),
("rachète l'affaire pour deux millions sept cent mille dollars", bignum('2,7 M$', '1961 · RAY KROC RACHÈTE L\'AFFAIRE', moneybag(1620, 830, 1.3, '$'), LIMON)),
("Il ne voit pas des burgers", add(lambda a, b: worldmap(a, b, hl=[(k, '#4f7dff', .2 + i * .12, '', '') for i, k in enumerate(['840', '124', '250', '276', '826', '392', '036', '076', '484', '724', '380', '156', '643', '710', '356'])], label=''), lambda: KText('UN SYSTÈME À COPIER', 980, 110, '#ffffff', .3, .1, hl=(3,), box=True))),
("En mille neuf cent soixante-douze, ce système arrive en France", lambda a, b: frmap(a, b, pins=[('creteil', 'CRÉTEIL · 1972', '#ffe14d', .4)], zoom=(1.0, 1.2), focus=(.5, .3))),
('Et vous connaissez la suite', RM('61', '61_creteil_ville.mp4', "Vista de Créteil (lago, edificios 'choux' o calle), de stock o grabada.", 'Créteil ville vue, Créteil lac', 'Pexels / Pixabay (licencia libre, sin logos de TV) / Grabar uno mismo', 'deseable', ov=lambda: [LW('CRÉTEIL', 'LE PREMIER McDO DE FRANCE · 1972')])),
("Le premier anniversaire avec la couronne en carton", sc('table', actors=[Stander(760, 900, 1.0, BLEU, face='smile', extra=crown()), Stander(1160, 900, 1.25, GREYS[2], face='smile', flip=True)], hud={'corner': ('LES ANNÉES McDO', 0)})),
("Le Happy Meal après l'école", RM('08', '08_happy_meal_boite.mp4', 'Caja de Happy Meal sobre una mesa (comprada y grabada por el editor), giro lento o mano que la abre.', 'Happy Meal boîte, menu enfant McDonald\'s', 'Grabar uno mismo', 'deseable', ov=lambda: [ST('APRÈS L\'ÉCOLE', 1450, 250, bg=AZUL, col='#ffffff')])),
("Le McDo du samedi soir", walk('street', 1500, 700, s=1.2, others=[Walker(1650, 860, 905, 1.15, GREYS[1], face='smile')], hud={'lower': ('SAMEDI SOIR', 'LA SORTIE DU LYCÉE', 0)})),
('celui de la sortie du lycée', RM('62', '62_lyceens_sortie.mp4', 'Adolescentes saliendo de un liceo o caminando en grupo (de espaldas, stock).', 'lycéens sortie lycée groupe de dos', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'deseable', ov=lambda: [ST('LA SORTIE DU LYCÉE', 1440, 260, bg=AZUL, col='#ffffff')])),
('celui de la route des vacances', RM('80', '80_route_vacances_voiture.mp4', 'Auto en autopista francesa en verano (stock o grabado como pasajero).', 'route des vacances autoroute été voiture', 'Pexels / Pixabay (licencia libre, sin logos de TV) / Grabar uno mismo', 'deseable', ov=lambda: [ST('LA ROUTE DES VACANCES', 1440, 260, bg=LIMON)])),
("Pendant des décennies, c'était l'endroit", RM('09', '09_famille_repas_fastfood.mp4', 'Familia comiendo en bandejas en un fast-food, risas, manos tomando papas. Sin rostros en primer plano si es grabado propio.', 'famille repas fast-food plateau, famille McDo', 'Pexels-Pixabay / grabar uno mismo con permiso', ov=lambda: [T('SANS REGARDER LE TICKET', 540, 140)])),
("Aujourd'hui, McDonald's France, c'est mille six cent vingt-neuf restaurants", add(lambda a, b: frmap(a, b, pins=[(k, '', '#ffe14d', .2 + i * .1) for i, k in enumerate(['paris', 'lille', 'strasbourg', 'lyon', 'marseille', 'toulouse', 'bordeaux', 'nantes', 'dijon'])], label='', hud={'corner': ('SOURCE : FRANCE SNACKING', 0)}), lambda: Counter('1 629', 420, 400, 230, LIMON, .2, 1.4, glow=8), lambda: KText('RESTAURANTS', 560, 70, '#ffffff', .6, .1, x=420))),
("et six milliards cent cinquante millions d'euros", dc('McDONALD\'S FRANCE · 2025', '6,15 Md€', 'CHIFFRE D\'AFFAIRES', 'Source : classement France Snacking', LIMON)),
("Personne ne vend plus de burgers que lui", RM('10', '10_mcdo_drive_jour.mp4', 'Drive de un McDo en Francia con fila de autos, de día.', 'McDonald\'s drive France voitures file, McDo drive', 'Grabar uno mismo / Pexels-Pixabay', ov=lambda: [ST('Nº 1 EN FRANCE', 1450, 260, bg=LIMON)])),
("Et c'est justement au sommet que McDo va commettre trois erreurs", mascot_stage('3 ERREURS', 'AU SOMMET', 'shock', flash=True, screen=[lambda: Wipe(), lambda: Burst(960, 205, FRAMB, .3, 300)])),
("Trois décisions qui", add(sc('resto_empty', svg=[(chip(960, 620, 'LES SALLES SE VIDENT', FRAMB, 44), .9, 'pop')]), lambda: KText('1 2 3', 400, 230, '#ffffff', .1, .25, style='pop', hl=(2,)), lambda: Burst(1180, 400, FRAMB, .7, 200))),
# ================= ERREUR 1 — papel crema
('Erreur numéro un : faire grimper le ticket', add(lambda a, b: paper(a, b, 'ERREUR NUMÉRO UN', 'faire grimper le ticket', items=[(ticket(960, 500, [('BIG MAC', '↑'), ('FRITES', '↑'), ('BOISSON', '↑')], '???', 1.0), .9)]), lambda: Stamp('ERREUR Nº 1', 1350, 820, FRAMB, 1.2, -6, 90), lambda: Shake(1.25, .25, 10))),
('Après la pandémie, tout augmente', seqgrid('APRÈS LA PANDÉMIE, TOUT AUGMENTE', [(lambda x: burger(x, 470, 1.2), 'VIANDE ↑'), (lambda x: fries(x, 500, 1.1), 'HUILE ↑'), (lambda x: '<g transform="translate(XX,470)" fill="none" stroke="#ffe14d" stroke-width="14" stroke-linejoin="round"><path d="M10,-110 L-50,10 H0 L-20,110 L60,-20 H10Z"/></g>'.replace('XX', str(x)), 'ÉNERGIE ↑'), (lambda x: moneybag(x, 470, 1.0), 'SALAIRES ↑')])),
("La viande, l'huile, l'énergie, les salaires", RM('33', '33_cuisine_friteuse_grill.mp4', 'Cocina de fast-food: freidora, plancha, carne en el grill. Planos cerrados (stock o grabado con permiso).', 'cuisine fast-food friteuse grill viande', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [ST('VIANDE ↑', 480, 260, bg=FRAMB, col='#ffffff', t_in=.2), ST('HUILE ↑', 1450, 260, bg=FRAMB, col='#ffffff', t_in=.7), ST('ÉNERGIE ↑', 520, 820, bg=FRAMB, col='#ffffff', t_in=1.2), ST('SALAIRES ↑', 1420, 820, bg=FRAMB, col='#ffffff', t_in=1.7)])),
("Mais chaque entreprise a alors deux options", cards(('OPTION 1', 'ABSORBER', 'UNE PARTIE DU CHOC', 'b'), ('OPTION 2', 'FAIRE PAYER', 'TOUT AU CLIENT', 'r'), title='DEUX OPTIONS', mascot='neutral')),
('Regardez ce que McDo a choisi aux États-Unis', RM('48', '48_mcdonalds_usa_exterieur.mp4', "Exterior de un McDonald's en EE. UU. (stock): letrero alto, estacionamiento.", "McDonald's USA restaurant exterior", 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('ÉTATS-UNIS', 540, 230), ST('1ᵉʳ MARCHÉ', 1450, 260, bg=LIMON)])),
('entre deux mille dix-neuf et deux mille vingt-quatre', bignum('+40 %', 'PRIX MOYEN DU MENU AUX ÉTATS-UNIS · 2019 → 2024', col=FRAMB, scrib=True)),
("Le Big Mac passe de quatre dollars trente-neuf", lambda a, b: bars(a, b, 'LE BIG MAC AUX ÉTATS-UNIS', [('2019', 4.39, '#4f7dff', '4,39 $'), ('2024', 5.29, '#ff3d7f', '5,29 $')], source='Source : McDonald\'s')),
("Et en France ? Ici, il n'existe même pas de prix unique", RM('11', '11_menu_board_prix.mp4', 'Pantallas del menú con precios dentro de un McDo francés (detrás del mostrador). Paneo lento sobre los precios.', 'menu board McDonald\'s France prix écran, tableau des prix McDo', 'Grabar uno mismo', ov=lambda: [T('PRIX UNIQUE ?', 540, 200), IC('x', 1640, 260, .6)])),
("Chaque restaurant fixe ses tarifs", stand('resto', 960, 1.4, shirt=VIOLETA, face='sly', extra=suit(), hud={'lower': ('LE FRANCHISÉ', 'IL FIXE SES PRIX', 0)})),
("un même Big Mac coûte quatre euros quarante-cinq à Vincennes", lambda a, b: frmap(a, b, pins=[('vincennes', 'VINCENNES · 4,45 €', '#26d07c', .3), ('dijon', 'DIJON · 6,90 €', '#ff3d7f', 1.6)], hud={'corner': ('RELEVÉ PRESSE · DÉBUT 2023', 0)})),
("Et six euros quatre-vingt-dix à Dijon", cu('focus', neural=True, hud={'counter': ('6,90 €', 'LE MÊME BIG MAC À DIJON', 0.05, 150)})),
('Même pain, même sauce, même boîte', hero(burger(960, 620, 2.8), 'LE MÊME BIG MAC', 'MÊME PAIN · MÊME SAUCE · MÊME BOÎTE', AZUL)),
("Presque deux euros cinquante d'écart", bignum('2,50 €', 'D\'ÉCART POUR LE MÊME BIG MAC · VINCENNES ↔ DIJON', col=FRAMB, scrib=True)),
("Retenez bien ces deux villes", cards(('VINCENNES', '4,45 €', 'BIG MAC', 'g'), ('DIJON', '6,90 €', 'BIG MAC', 'r'), title='RETENEZ CES DEUX VILLES', mascot='smug')),
("Et puis il y a le menu", RM('12', '12_plateau_menu.mp4', 'Bandeja con un menú completo (burger, papas, bebida) sobre una mesa; cámara que se acerca.', 'plateau menu McDonald\'s, menu Big Mac frites boisson', 'Grabar uno mismo', ov=lambda: [T('LE MENU', 540, 260)])),
("Une famille de quatre", sc('table', actors=[Stander(560, 900, 1.2, BLEU, face='neutral'), Stander(800, 900, 1.0, GREYS[0], face='smile'), Stander(1120, 900, 1.0, GREYS[2], face='smile', flip=True), Stander(1360, 900, 1.2, GREYS[1], face='neutral', flip=True)], hud={'counter': ('> 40 €', 'UNE FAMILLE DE QUATRE', .6, 150)})),
("Pour un repas sur un plateau", RM('13', '13_serviettes_plateau.mp4', 'Detalle: servilletas de papel, bandeja de plástico, ticket arrugado. Planos cerrados.', 'serviettes papier plateau fast-food, ticket de caisse restaurant', 'Grabar uno mismo', 'deseable', ov=lambda: [ST('SERVIETTES EN PAPIER', 1400, 280, bg=LIMON)])),
("Ce n'est plus la petite sortie du samedi", stamp_paper('LA PETITE SORTIE DU SAMEDI', ticket(760, 330, [('4 GRANDS MENUS', '…'), ('SUPPLÉMENTS', '…')], '+40 €', 1.5, -4), 'PRIX D\'UN VRAI RESTO')),
("Si vous avez déjà eu l'impression de payer votre Big Mac plus cher", mascot_stage('ABONNEZ-VOUS', 'UNE MARQUE GÉANTE PASSE À LA CAISSE', 'smug', screen=[lambda: btn('sub', .6)])),
("Mais pourquoi un restaurant augmenterait-il ses prix", cu('focus', neural=True, bg='resto', svg=[(thought(1240, 300, 'POURQUOI ?'), .4, 'pop')])),
("il faut savoir à qui appartient vraiment votre McDo", stand('street', 600, 1.3, face='neutral', svg=[(qmark(1050, 380, 1.3), .4, 'pop')])),
('Et la réponse risque de vous surprendre', RM('63', '63_facade_restaurant_batiment.mp4', 'Edificio de un McDo visto entero desde la acera de enfrente (el inmueble, no la gente).', "bâtiment restaurant McDonald's façade entière", 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('À QUI APPARTIENT VOTRE McDO ?', 540, 110, '#ffffff')])),
("En France, environ quatre-vingt-six pour cent des McDo", wb('papel', title='FRANCHISE', kicker='SELON TOUTE LA FRANCHISE', slots=[(180, 330, 620, 440, '14_recorte_restaurant_mcdo.png', .2)], texts=[(LG(1350, 700, '86 %', 330, FRAMB), .5, 'stamp')])),
("Autrement dit, votre McDo n'est presque jamais tenu par McDonald's", stand('resto', 960, 1.45, shirt=VIOLETA, face='smile', extra=suit(), hud={'lower': ('UN FRANCHISÉ', 'PATRON INDÉPENDANT', 0)})),
('Un patron indépendant, qui embauche', RM('49', '49_equipe_fastfood.mp4', 'Equipo trabajando en un fast-food (cocina/servicio), sin rostros en primer plano.', 'équipe restaurant fast-food employés cuisine', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [ST('IL EMBAUCHE', 480, 260, t_in=.2), ST('LA VIANDE', 1440, 260, t_in=.8), ST('L\'ÉLECTRICITÉ', 960, 860, t_in=1.4)])),
("Mais très souvent, les murs appartiennent à McDonald's", RM('75', '75_murs_restaurant.mp4', 'Fachada de un McDo francés (otro restaurante), cámara que sube por la pared del edificio.', "McDonald's façade bâtiment murs", 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('LES MURS', 540, 250), ST('= McDONALD\'S', 1440, 260, bg=LIMON)])),
("Le franchisé lui verse donc un loyer", sc('room', actors=[Stander(700, 930, 1.3, VIOLETA, face='neutral', arm='hold', extra=suit()), Stander(1220, 930, 1.3, FRAMB, face='sly', flip=True, extra=suit())], svg=[(coin(960, 640, 1.0), .3, 'up'), (coin(1010, 600, 1.0), .7, 'up'), (chip(960, 300, 'LOYER + REDEVANCES', FRAMB, 40), 1.0, 'pop')])),
("Dans les années cinquante", lambda a, b: film(a, b, 'ANNÉES 50', sub='HARRY SONNEBORN · FINANCIER', tl='ARCHIVES')),
("McDonald's n'est pas dans le business du hamburger", stamp_paper('PAS LE BUSINESS DU HAMBURGER', building_icon(760, 600, 2.2), 'IMMOBILIER', 'Harry Sonneborn, années cinquante')),
('Et voilà le détail qui change tout', bignum('20 %', 'LOYER + REDEVANCES · DU CHIFFRE D\'AFFAIRES DU RESTO · SOURCE : TOUTE LA FRANCHISE', moneybag(1620, 830, 1.3), LIMON, scrib=True)),
('Un euro sur cinq que vous laissez en caisse', add(wb('noir', title='1 EURO SUR 5', texts=[(coin(560 + i * 200, 620, 1.6, '€'), .2 + i * .2, 'pop') for i in range(4)] + [(f'<g filter="url(#glow)">{coin(1360, 620, 1.6, "€")}</g><circle cx="1360" cy="620" r="78" fill="none" stroke="#ff3d7f" stroke-width="10"/>', 1.2, 'stamp'), (chip(1360, 820, 'POUR L\'ENSEIGNE', FRAMB, 36), 1.5, 'pop')]), lambda: Scribble(1360, 620, 130, 130, FRAMB, 1.3, .5))),
("Et ces sommes sont calculées sur les ventes", cards(('CALCULÉ SUR', 'VENTES', '✓ CE QUI ENTRE EN CAISSE', 'g'), ('PAS SUR', 'BÉNÉFICES', '✕ CE QUI RESTE', 'r'), title='SUR LES VENTES', mascot='smug')),
("Prenons un exemple simple", lambda a, b: bars(a, b, 'EXEMPLE · CHIFFRES INVENTÉS', [('AVANT', 1.0, '#4f7dff', '1 M€'), ('APRÈS HAUSSE', 1.2, '#7b5cff', '1,2 M€')], source='Ventes annuelles d\'un restaurant fictif')),
("Mais ses coûts grimpent encore plus vite", stand('room', 960, 1.45, shirt=VIOLETA, face='angry', extra=suit() + sweat(30, -250), hud={'counter': ('MOINS', 'POUR LE PATRON DU RESTO', .3, 150)})),
("Et McDonald's ? Il touche son pourcentage", sc('chicago', actors=[Stander(960, 960, 1.45, FRAMB, face='sly', extra=suit())], svg=[(coin(700, 400, 1.0), .2, 'up'), (coin(1220, 380, 1.0), .5, 'up'), (coin(820, 280, .9), .8, 'up')], hud={'counter': ('PLUS', 'POUR LE SIÈGE', .9, 150)})),
("Tant que les ventes montent, la machine est parfaite", nn('up', 'Une machine', 'parfaite', col2=LIMON)),
("monter les prix", RM('15', '15_paiement_caisse.mp4', 'Mano pagando con tarjeta en la terminal o en la borne de un fast-food; pantalla con total.', 'paiement carte borne restaurant, payer caisse fast-food', 'Grabar uno mismo', ov=lambda: [T('MONTER LES PRIX', 540, 170, FRAMB, glow=6)])),
("Mais cette machine a un point faible", mascot_stage('UN POINT FAIBLE', 'UN SEUL', 'neutral')),
("Il faut que les clients continuent de passer la porte", RM('16', '16_porte_entree_mcdo.mp4', 'Puerta de entrada de un McDo: gente entrando y saliendo (de espaldas o lejos).', 'entrée restaurant McDonald\'s porte clients', 'Grabar uno mismo / Pexels-Pixabay', ov=lambda: [ST('LA PORTE', 1450, 260, bg=AZUL, col='#ffffff')])),
('Pendant que le siège encaissait', RM('71', '71_caisse_billets.mp4', 'Caja registradora o billetes/monedas contándose (stock).', 'caisse enregistreuse billets argent', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('LE SIÈGE ENCAISSE', 540, 160, LIMON, glow=6)])),
('ses clients commençaient à faire leurs comptes', RM('81', '81_calculatrice_ticket.mp4', 'Manos con calculadora del celular sumando un ticket de fast-food.', 'calculatrice ticket mains faire ses comptes', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('ILS FONT LEURS COMPTES', 540, 140)])),
# ================= ERREUR 2 — título sobre la autopista de noche
("Erreur numéro deux : croire que les clients ne partiraient jamais", ttl('ERREUR NUMÉRO DEUX', 'highway')),
("En juillet deux mille vingt-trois, aux États-Unis, un voyageur", lambda a, b: usmap(a, b, states=[('Connecticut', '#ff3d7f', .3)], pins=[('connecticut', 'CONNECTICUT', .6)], label='JUILLET 2023')),
("Un menu Big Mac à dix-sept dollars cinquante-neuf", sc('highway', actors=[Stander(620, 960, 1.4, BLEU, face='angry', arm='hold', extra=phone())], hud={'counter': ('17,59 $', 'UN MENU BIG MAC · AIRE D\'AUTOROUTE', .3, 150)})),
("La photo fait le tour d'internet", wb('grille', title='LA PHOTO FAIT LE TOUR', texts=[(f'<g transform="translate({x},{y}) rotate({r})"><rect x="-150" y="-200" width="300" height="400" rx="26" fill="#070a1c" stroke="#8fb0ff" stroke-width="5"/><rect x="-120" y="-160" width="240" height="180" rx="10" fill="#14204a"/>' + svgtxt(0, -50, '17,59 $', 50, FRAMB) + svgtxt(0, 80, '♥ ' + n, 36, '#ff8fb6') + '</g>', t, 'pop') for x, y, r, n, t in ((460, 600, -6, '12 k', .2), (960, 620, 3, '48 k', .6), (1460, 600, -3, '91 k', 1.0))])),
("McDonald's répond que c'est une exception", nn('tag', '« Une exception »', '— McDonald\'s', col2=HIELO)),
('Partout, les gens publient leurs propres tickets', RM('50', '50_photo_ticket_telephone.mp4', 'Manos fotografiando un ticket de fast-food con el celular.', 'photographier ticket smartphone', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('AVANT / APRÈS', 540, 210), ST('#TICKET', 1450, 260, bg=AZUL, col='#ffffff')])),
("Le problème n'a jamais été ce ticket-là", cu('focus', neural=True, bg='highway')),
("Parce que dans son propre McDo, chacun avait la même impression", RM('17', '17_client_regarde_ticket.mp4', 'Persona (de espaldas o solo manos) mirando un ticket de McDo largo; gesto de sorpresa.', 'client regarde ticket de caisse, ticket McDonald\'s prix', 'Grabar uno mismo (actor propio)', ov=lambda: [T('LA MÊME IMPRESSION', 540, 150)])),
("Et pendant ce temps, en France, McDo n'est plus seul", RM('18', '18_burger_king_facade_france.mp4', 'Fachada de un Burger King en Francia (de día o noche).', 'Burger King France façade restaurant', 'Grabar uno mismo / Pexels-Pixabay', ov=lambda: [ST('LE RETOUR · 2013', 1450, 260, bg=LIMON)])),
("gare Saint-Lazare", lambda a, b: frmap(a, b, pins=[('paris', 'GARE SAINT-LAZARE · 2013', '#ffe14d', .3)], zoom=(1.0, 1.25), focus=(.5, .3))),
('Douze ans plus tard, il a passé les six cents restaurants', add(cards(('BURGER KING · FIN 2025', '617', 'RESTAURANTS EN FRANCE', 'y'), ('VENTES', '≈ 2 Md€', 'EN FRANCE', 'y'), title='LE CHALLENGER', mascot='shock'), lambda: LightLeak(0, .9, LIMON, .4))),
("Et environ deux milliards d'euros de ventes", RM('88', '88_burger_king_interieur.mp4', 'Interior o bandeja de un Burger King en Francia (grabado por el editor).', 'Burger King France intérieur plateau', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('≈ 2 Md€', 540, 300, LIMON, glow=8), ST('BURGER KING · 2025', 1440, 260, bg=LIMON)])),
("Et faites un calcul simple", wb('grille', title='PAR RESTAURANT', texts=[(svgtxt(960, 470, 'BURGER KING : 2 Md€ ÷ 617 ≈ 3,2 M€', 64, LIMON), .3, 'up'), (svgtxt(960, 680, 'McDO : 6,15 Md€ ÷ 1 629 ≈ 3,8 M€', 64, '#8fb0ff'), 1.4, 'up')])),
('Pour McDo, six milliards cent cinquante millions', RM('76', '76_comptoir_mcdo_clients.mp4', 'Mostrador de un McDo con empleados sirviendo y clientes (de lejos).', "comptoir McDonald's service clients", 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('McDO : ≈ 3,8 M€', 540, 160, '#8fb0ff', glow=6), ST('PAR RESTAURANT', 1440, 260, bg=LIMON)])),
("McDo reste devant", lambda a, b: bars(a, b, 'CHIFFRE D\'AFFAIRES PAR RESTAURANT', [('BURGER KING', 3.24, '#ffe14d', '3,2 M€'), ('McDO', 3.78, '#4f7dff', '3,8 M€')], source='Calcul à partir des chiffres France Snacking 2025')),
("Quick, qu'on croyait mort", RM('19', '19_quick_facade.mp4', 'Fachada de un Quick en Francia.', 'Quick restaurant façade France', 'Grabar uno mismo / Pexels-Pixabay', ov=lambda: [ST('ON LE CROYAIT MORT', 1450, 260, bg=FRAMB, col='#ffffff')])),
('En novembre deux mille vingt-six, il annonce', bignum('200', 'RESTAURANTS QUICK EN FRANCE · NOVEMBRE 2026', col=LIMON)),
("Et puis il y a les nouvelles chaînes de poulet frit", RM('20', '20_montage_concurrents.mp4', 'Montaje rápido (4-6 tomas de 1 s): vitrinas de pollo frito, tacos, kebab, carteles de "menu 5 €" en la calle. Sin nombres de marca grandes en primer plano.', 'tacos kebab poulet frit vitrine rue France, menu 5 euros affiche', 'Grabar uno mismo en la calle', ov=lambda: [T('LA CONCURRENCE', 540, 190)])),
('Pendant des années, McDo était le choix par défaut', RM('51', '51_autoroute_aire_france.mp4', 'Autopista francesa / panel de área de servicio con restaurantes (stock o grabado como pasajero).', 'autoroute France aire de service panneau', 'Pexels / Pixabay (licencia libre, sin logos de TV) / Grabar uno mismo', 'imprescindible', ov=lambda: [T('LE CHOIX PAR DÉFAUT', 540, 150)])),
("Aujourd'hui, sur la route des vacances, le grand M jaune", walk('rond', 300, 900, s=1.25)),
("Et c'est là que les hausses de prix deviennent dangereuses", stand('rond', 960, 1.35, face='neutral', svg=[(thought(1020, 300, 'LEQUEL ?'), .5, 'pop')])),
("Quand il y a trois enseignes sur le même rond-point", sc('rond', svg=[(chip(960, 1000, 'IL COMPARE', FRAMB, 44), .3, 'pop')])),
("Et un ou deux euros d'écart", cu('focus', neural=True, bg='rond', hud={'counter': ('1 À 2 €', 'ET IL CHANGE DE TROTTOIR', .1, 150)})),
('Mais le coup le plus dur pour McDo', add(wb('noir', texts=[(LG(960, 520, 'DE L\'INTÉRIEUR', 230, '#ffffff'), .2, 'stamp'), ('<path d="M760,620 L880,700 L820,760 L960,840 L1000,920" stroke="#ff3d7f" stroke-width="8" fill="none" filter="url(#glow)"/>', 1.0, 'wipe')]), lambda: Shake(1.0, .3, 14))),
# ================= ERREUR 3 — película vieja
('Erreur numéro trois : laisser filer la confiance', add(lambda a, b: film(a, b, 'ERREUR 3', sub='LAISSER FILER LA CONFIANCE', tl='CHAPITRE', flash=True), lambda: LightLeak(.1, 1.0, FRAMB, .5))),
("Parce qu'un client qui paie cher accepte beaucoup de choses", RM('52', '52_manger_burger_mains.mp4', 'Manos tomando un burger y llevándolo a la boca (sin rostro).', 'manger burger mains gros plan', 'Grabar uno mismo', 'imprescindible', ov=lambda: [ST('IL ACCEPTE BEAUCOUP', 1440, 260, bg=AZUL, col='#ffffff')])),
("Sauf une : avoir peur de ce qu'il y a dans son assiette", cu('focus', bg='table', svg=[(sweat(1210, 380), .3, 'pop')])),
("Automne deux mille vingt-quatre, aux États-Unis", sc('lab', hud={'corner': ('AUTOMNE 2024 · ÉTATS-UNIS', 0)})),
('Des oignons contaminés par la bactérie E. coli', RM('34', '34_oignons_coupes.mp4', 'Cebollas cortadas en una tabla o cocina industrial. Planos cerrados.', 'oignons émincés cuisine gros plan', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('E. COLI', 540, 240, VERDE, glow=8), ST('OIGNONS CONTAMINÉS', 1440, 260, bg=FRAMB, col='#ffffff')])),
("l'équivalent américain de notre Royal Cheese", RM('21', '21_royal_cheese_gros_plan.mp4', 'Royal Cheese (comprado y grabado por el editor) en primer plano, cámara girando.', 'Royal Cheese McDonald\'s burger gros plan', 'Grabar uno mismo', ov=lambda: [LW('ROYAL CHEESE', 'QUARTER POUNDER AUX ÉTATS-UNIS')])),
("Selon les autorités sanitaires, cent quatre personnes", lambda a, b: usmap(a, b, states=[(s, '#ff3d7f', .2 + i * .07) for i, s in enumerate(US14)], label='104 MALADES · 14 ÉTATS', hud={'corner': ('SOURCE : AUTORITÉS SANITAIRES (CDC)', 0)})),
("Trente-quatre sont hospitalisées", cards(('HOSPITALISÉES', '34', 'PERSONNES', 'r'), ('DÉCÈS', '1', 'PERSONNE', 'r'), title='E. COLI', mascot='sad')),
("Les oignons venaient d'un fournisseur", RM('82', '82_champ_oignons.mp4', 'Campo o cajas de cebollas en una granja/almacén (stock).', 'champ oignons récolte caisses', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [ST('UN FOURNISSEUR', 1440, 260, bg=AZUL, col='#ffffff')])),
("Mais c'est le nom McDonald's qui fait la une", stamp_paper('LE NOM QUI FAIT LA UNE', '<g transform="translate(760,620) rotate(-2)"><rect x="-380" y="-250" width="760" height="500" fill="#fbfaf5" stroke="#c9cfe0" stroke-width="4"/><rect x="-340" y="-210" width="680" height="12" fill="#0c1440"/>' + LG(0, -90, 'E. COLI : McDONALD\'S', 104, '#0c1440') + ''.join(f'<rect x="{-340 + c * 236}" y="{-20 + r * 32}" width="210" height="12" fill="#c9cfe0"/>' for c in range(3) for r in range(7)) + '</g>', 'À LA UNE')),
("Et regardez l'ironie", wb('noir', title='L\'IRONIE', texts=[(chip(560, 560, 'LE MÊME BURGER PARTOUT', AZUL, 38), .2, 'pop'), ('<path d="M900,560 H1060" stroke="#ff3d7f" stroke-width="10"/><path d="M1040,530 L1080,560 L1040,590" fill="#ff3d7f"/>', .8, 'wipe'), (chip(1400, 560, 'LE MÊME OIGNON', FRAMB, 38), 1.2, 'pop')])),
('est aussi celui qui a envoyé le même ingrédient contaminé', RM('36', '36_camion_livraison_alimentaire.mp4', 'Camión de reparto de alimentos en autopista o almacén frigorífico (stock).', 'camion livraison alimentaire autoroute, entrepôt frigorifique', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('14 ÉTATS À LA FOIS', 540, 150)])),
("McDonald's met plus de cent millions de dollars", bignum('100 M$', 'POUR AIDER SES RESTAURANTS ET FAIRE REVENIR LES CLIENTS', moneybag(1620, 830, 1.3, '$'), LIMON)),
("Cent millions. Juste pour racheter de la confiance", nn('heart', 'Racheter', 'de la confiance')),
# ================= KARMA — escenario con reflectores
("C'est là que le karma commence", add(bignum('KARMA', 'C\'EST LÀ QUE TOUT COMMENCE', col='#ffffff', leak=FRAMB), lambda: Countdown(3, .3))),
("Premier trimestre deux mille vingt-cinq", lambda a, b: linechart(a, b, 'VENTES COMPARABLES · ÉTATS-UNIS', [.7, .66, .3], ['2023', '2024', 'T1 2025'], source='Source : McDonald\'s', marks=[(2, '−3,6 %')])),
('Sa pire baisse depuis la pandémie', RM('35', '35_ecran_bourse_baisse.mp4', 'Pantalla de bolsa / gráficas en rojo (stock genérico, sin canales de TV).', 'écran bourse baisse graphique rouge', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('−3,6 %', 540, 300, FRAMB, glow=10), LW('PIRE BAISSE', 'DEPUIS LA PANDÉMIE')])),
("Et le patron mondial, Chris Kemptchinski", RM('22', '22_chris_kempczinski_photo.jpg', 'Foto oficial de Chris Kempczinski (CEO) del kit de prensa corporativo, como recorte o con zoom lento.', 'Chris Kempczinski CEO McDonald\'s photo officielle', 'corporate.mcdonalds.com (sala de prensa / liderazgo)', ov=lambda: [LW('CHRIS KEMPCZINSKI', 'PATRON MONDIAL DE McDONALD\'S')])),
("lâche une phrase qui fait l'effet d'une bombe", RM('64', '64_salle_conference_investisseurs.mp4', 'Sala de conferencias con público / pantalla grande (stock genérico).', 'conférence investisseurs salle écran, réunion actionnaires', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('DEVANT LES INVESTISSEURS', 540, 120, '#ffffff')])),
("Dans tout le secteur, les visites des clients aux revenus modestes", dc('FAST-FOOD · ÉTATS-UNIS', '≈ −10 %', 'VISITES DES CLIENTS AUX REVENUS MODESTES', 'Source : McDonald\'s, résultats T1 2025')),
("Relisez bien. Les gens pour qui McDo a été inventé", sc('street', actors=[Walker(900, 1950, 920, 1.2, BLEU, face='neutral'), Walker(760, 1900, 940, 1.15, GREYS[0], face='neutral'), Walker(600, 1850, 960, 1.2, GREYS[2], face='neutral')], svg=[(chip(960, 300, 'ILS PARTENT LES PREMIERS', FRAMB, 42), .4, 'pop')])),
('Puis vient le verdict des clients eux-mêmes', RM('72', '72_sondage_smartphone.mp4', 'Persona respondiendo una encuesta en el celular (manos), stock.', 'répondre sondage smartphone mains', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('16 000+ CLIENTS', 540, 220, '#ffffff'), ST('ACSI · JUIN 2025', 1440, 260, bg=AZUL, col='#ffffff')])),
("McDonald's finit dernier des grandes chaînes", add(lambda a, b: bars(a, b, 'SATISFACTION CLIENT · SUR 100', [('McDONALD\'S', 70, '#ff3d7f', '70'), ('MOYENNE', 79, '#4f7dff', '79'), ('Nº 1 (POULET)', 83, '#26d07c', '83')], source='Source : ACSI, juin 2025'), lambda: Scribble(560, 560, 200, 260, FRAMB, 2.4, .6))),
('Et en tête, pour la onzième année de suite', RM('65', '65_poulet_frit_gros_plan.mp4', 'Pollo frito / tenders en primer plano (sin logo).', 'poulet frit gros plan, tenders poulet', 'Pexels / Pixabay (licencia libre, sin logos de TV) / Grabar uno mismo', 'imprescindible', ov=lambda: [T('83 / 100', 540, 300, VERDE, glow=10), ST('Nº 1 · 11 ANS DE SUITE', 1440, 260, bg=VERDE, col='#04050d')])),
('Le plus grand vendeur de burgers de la planète', add(mascot_stage('DERNIER', 'POUR SES PROPRES CLIENTS', 'sad'), lambda: Rays(960, 560, FRAMB, .2, alpha=.2))),
("Les gens pardonnent ce qui est bon marché et moyen", lambda a, b: (lambda sh: (sh.screen.append(btn('com', 2.5)), sh)[1])(board(a, b, bg='noir', title='CE QU\'ON PARDONNE', texts=[(chip(960, 440, 'PAS CHER + MOYEN  ✓', VERDE, 46), .2, 'pop'), (chip(960, 620, 'CHER + EXCELLENT  ✓', VERDE, 46), 2.4, 'pop'), (chip(960, 800, 'CHER + MOYEN  ✕', FRAMB, 52), 4.6, 'stamp')]))),
("Alors McDonald's fait marche arrière", RM('23', '23_promo_affiches.mp4', 'Afiches/pantallas de promociones en un McDo (menús baratos, ofertas). Planos cortos.', 'McDonald\'s promotion affiche menu pas cher', 'Grabar uno mismo', ov=lambda: [T('MARCHE ARRIÈRE', 540, 190)])),
("Et pendant quelques mois, ça marche", nn('up', 'Ça marche…', 'quelques mois', col2=VERDE)),
('Fin deux mille vingt-cinq, les ventes américaines repartent', RM('66', '66_drive_usa_plein.mp4', 'Drive-thru de EE. UU. con fila larga de autos (stock), contrario al 40.', 'drive-thru line cars USA busy', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('▲ ÇA REPART', 540, 250, VERDE, glow=8)])),
("On croit à une happy end", ttl('LE KARMA\nN\'AVAIT PAS FINI', 'stage')),
("Et c'est exactement là que la France entre dans l'histoire", RM('90', '90_toits_paris.mp4', 'Techos de París / vista de una ciudad francesa con bandera (stock).', 'toits de Paris vue drapeau français', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('LA FRANCE', 540, 300, '#ffffff')])),
("Au printemps deux mille vingt-six, les Français font leurs comptes", RM('24', '24_station_essence_prix.mp4', 'Panel de precios de una gasolinera francesa (gazole, SP95) y/o mano contando monedas.', 'prix essence station France panneau, carburant prix 2026', 'Grabar uno mismo', ov=lambda: [ST('PRINTEMPS 2026', 1450, 260, bg=LIMON)])),
("McDonald's France commande un sondage à l'Ifop", bignum('61 %', 'DES FRANÇAIS ONT VU BAISSER LEUR POUVOIR D\'ACHAT · IFOP', col=FRAMB)),
('Et parmi eux, quatre-vingt-un pour cent', bignum('81 %', 'ONT DÉJÀ RENONCÉ À DES LOISIRS EN FAMILLE · IFOP', col=FRAMB, scrib=True)),
("Un repas au McDo, c'est exactement ça", RM('53', '53_frites_gros_plan.mp4', 'Papas fritas en su caja, plano cerrado, cámara lenta si es posible.', "frites McDonald's gros plan", 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('UN PETIT PLAISIR', 540, 170), ST('LE 1ᵉʳ QU\'ON SUPPRIME', 1440, 820, bg=FRAMB, col='#ffffff', t_in=1.2)])),
("Le patron de McDonald's France, Jo Semmpels", wb('papel', title='JO SEMPELS', kicker='PATRON DE McDONALD\'S FRANCE · À L\'AFP', slots=[(200, 320, 520, 560, '25_recorte_jo_sempels.png', .2)], texts=[('<g><rect x="820" y="360" width="900" height="420" rx="20" fill="#0c1440"/>' + svgtxt(1270, 470, '« UNE PRESSION GLOBALE', 50, '#f4f1ff') + svgtxt(1270, 550, 'SUR LE POUVOIR D\'ACHAT »', 50, '#f4f1ff') + svgtxt(1270, 690, 'UN GESTE « PROACTIF »', 40, LIMON) + '</g>', .5, 'up')])),
('Depuis plusieurs semaines, et même plusieurs mois', RM('37', '37_porte_monnaie_courses.mp4', 'Persona (manos) mirando precios en un supermercado francés o contando monedas en la cartera.', "pouvoir d'achat courses supermarché prix, porte-monnaie pièces", 'Pexels / Pixabay (licencia libre, sin logos de TV) / Grabar uno mismo', 'imprescindible', ov=lambda: [T('PRESSION SUR LE POUVOIR D\'ACHAT', 540, 110, '#ffffff'), LW('JO SEMPELS', 'À L\'AFP')])),
("Traduction : la menace sur les ventes", mascot_stage('TRADUCTION', 'LA MENACE ÉTAIT DÉJÀ RÉELLE', 'smug')),
("Alors le mardi cinq mai deux mille vingt-six, McDonald's France dégaine", RM('26', '26_affiches_baisse_prix.mp4', 'Afiches de la bajada de precios (menú 5 €, Best Of 7,50 €) en la vitrina o en las pantallas de un McDo francés.', 'McDo baisse des prix affiche 7,50 euros Best Of, menu 5 euros', 'Grabar uno mismo / kit de prensa McDonald\'s France', ov=lambda: [ST('MARDI 5 MAI 2026', 1450, 260, bg=FRAMB, col='#ffffff')])),
("Des Best Of McChicken, Double Cheese ou Filet-O-Fish", cards(('AVANT', '9 €', 'BEST OF', 'r'), ('MAINTENANT', '7,50 €', 'McCHICKEN · DOUBLE CHEESE · FILET-O-FISH', 'g'), title='−1,50 €', mascot='smug')),
("Et une promesse : ces prix tiendront jusqu'à la fin de l'année", RM('91', '91_calendrier_pages.mp4', 'Calendario de pared o de escritorio pasando las hojas hasta diciembre.', 'calendrier pages qui tournent décembre', 'Grabar uno mismo / Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('JUSQU\'À FIN 2026', 540, 220, LIMON, glow=6)])),
("Qui paie la baisse", stand('resto', 960, 1.45, shirt=VIOLETA, face='angry', extra=suit() + sweat(30, -250), hud={'lower': ('LES RESTAURANTS', 'SUR LEURS PROPRES MARGES', .3)})),
('Et faites le calcul. Un menu qui passe de neuf euros', bignum('1,50 €', 'DE MOINS À CHAQUE MENU VENDU · 9 € → 7,50 €', col=FRAMB, frm=0)),
("Pour garder le même chiffre d'affaires", wb('noir', title='+1 MENU SUR 5', texts=[(tray_food(420 + i * 270, 640, 1.2), .2 + i * .2, 'pop') for i in range(5)] + [(f'<g filter="url(#glow)">{tray_food(1770, 640, 1.2)}</g>', 1.4, 'stamp'), (chip(1770, 800, 'EN PLUS', FRAMB, 36), 1.6, 'pop')])),
('Il faut que les clients reviennent', RM('38', '38_clients_bornes.mp4', 'Clientes frente a las bornes de pedido (de espaldas), pocos.', "clients bornes de commande McDonald's", 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('ET VITE', 540, 260, LIMON, glow=6)])),
("Si cette histoire vous ouvre les yeux, abonnez-vous", RM('27', '27_mcdo_nuit_broll.mp4', 'B-roll nocturno: letrero de McDo encendido, autos pasando, ambiente urbano francés.', 'McDonald\'s nuit enseigne ville France b-roll', 'Grabar uno mismo / Pexels-Pixabay', ov=lambda: [btn('sub', .4), T('C\'EST GRATUIT', 300, 120, '#ffffff', .2)])),
("Quatre août deux mille vingt-six", lambda a, b: worldmap(a, b, hl=[('276', '#26d07c', .3, 'ALLEMAGNE ▲', 'germany', (60, -190)), ('036', '#26d07c', .7, 'AUSTRALIE ▲', 'australia', (-200, -170)), ('826', '#26d07c', 1.1, 'ROYAUME-UNI ▲', 'uk', (-380, -150)), ('250', '#ff3d7f', 2.0, 'FRANCE ▼', 'france', (40, 60))], label='4 AOÛT 2026 · L\'INTERNATIONAL', flash=True)),
('Un pays recule. La France', RM('39', '39_mcdo_france_facade_jour.mp4', 'Otro McDo francés distinto del 01 (de día, calle con gente).', "McDonald's France restaurant rue journée", 'Pexels / Pixabay (licencia libre, sin logos de TV) / Grabar uno mismo', 'imprescindible', ov=lambda: [T('▼ LA FRANCE', 540, 230, FRAMB, glow=8)])),
('Trois mois après la baisse des prix', RM('89', '89_affiche_750_vitrine.mp4', 'Afiche del Best Of a 7,50 € en una vitrina, con gente pasando de largo.', 'affiche Best Of 7,50 euros vitrine McDo', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('3 MOIS APRÈS', 540, 230, FRAMB, glow=6)])),
("Et le quatre novembre, rebelote", cards(('4 AOÛT 2026', '▼', 'LA FRANCE RECULE', 'r'), ('4 NOVEMBRE 2026', '▼', 'ENCORE', 'r'), title='REBELOTE', mascot='sad')),
('Prenez une seconde pour mesurer', RM('83', '83_rue_paris_nuit_mcdo.mp4', 'Calle de París de noche con un McDo a lo lejos, gente pasando sin entrar.', 'rue Paris nuit restaurant enseigne', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('UNE SECONDE', 540, 200)])),
("C'était l'offensive tarifaire la plus agressive", RM('28', '28_pantallas_menu_promo.mp4', 'Pantallas del menú con los precios bajados; plano detalle sobre 7,50 €.', 'écran menu McDonald\'s prix 7,50 euros', 'Grabar uno mismo', ov=lambda: [T('L\'OFFENSIVE', 540, 230, LIMON, glow=6)])),
("Et les clients ne sont pas revenus assez nombreux", sc('resto_empty', actors=[Stander(960, 930, 1.3, VIOLETA, face='angry', extra=suit())], svg=[(chip(960, 330, 'PAS ASSEZ DE CLIENTS', FRAMB, 42), .4, 'pop')])),
("Parce qu'une confiance perdue ne se rachète pas", ttl('UNE CONFIANCE PERDUE\nNE SE RACHÈTE PAS', 'resto_empty')),
("Et ce n'est pas qu'une histoire française", dc('ÉTATS-UNIS · ÉTÉ 2026', '−2,6 %', 'FRÉQUENTATION DE LA RESTAURATION RAPIDE', 'Source : Revenue Management Solutions')),
("d'après le cabinet Revenue Management Solutions", RM('40', '40_drive_usa_stock.mp4', 'Drive-thru de fast-food en EE. UU. (stock), pocos autos.', 'drive-thru fast food USA stock video', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('MOINS DE CLIENTS', 540, 170, FRAMB, glow=6), ST('ÉTÉ 2026 · ÉTATS-UNIS', 1440, 240, bg=LIMON)])),
("Partout, le même schéma", cards(('CLIENTS', '▼', 'MOINS NOMBREUX', 'r'), ('TICKET', '▲', 'PLUS CHER', 'y'), title='LE MÊME SCHÉMA', mascot='neutral')),
("Et la France n'est pas un cas isolé", dc('RESTAURATION RAPIDE · FRANCE 2025', '+25 Md€', 'DE CHIFFRE D\'AFFAIRES', 'Source : étude relayée par LSA', AZUL)),
('a bien dépassé les vingt-cinq milliards', RM('41', '41_rue_fastfoods_france.mp4', 'Calle francesa con varios fast-food uno junto al otro (letreros de lejos).', 'rue fast-food France enseignes, restauration rapide rue', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('PLUS CHER, PAS PLUS DE MONDE', 540, 110, '#ffffff'), LW('RESTAURATION RAPIDE', 'FRANCE · 2025')])),
("Mais la fréquentation, elle, a reculé de deux pour cent", cards(('FRÉQUENTATION', '−2 %', 'EN 2025', 'r'), ('MOTEUR DE CROISSANCE', 'PRIX', 'LA HAUSSE DES PRIX', 'y'), title='LE TICKET S\'ALLONGE', mascot='smug')),
("La file d'attente raccourcit", RM('29', '29_file_attente_courte.mp4', 'Fila corta frente al mostrador o las bornes de un McDo (1-2 personas, de espaldas).', 'file d\'attente McDonald\'s caisse borne', 'Grabar uno mismo', ov=lambda: [T('LA FILE RACCOURCIT', 540, 160)])),
("Pendant ce temps, aux États-Unis, la direction tente de reprendre la main", sc('chicago', actors=[Walker(960, 1950, 960, 1.35, FRAMB, face='angry', extra=suit())], hud={'lower': ('AOÛT 2026', 'LE PATRON DES ÉTATS-UNIS REMPLACÉ', .3)})),
("En août deux mille vingt-six, McDonald's remplace", RM('42', '42_siege_mcdonalds_chicago.jpg', "Foto exterior de la sede de McDonald's en Chicago (West Loop), con zoom lento.", "McDonald's headquarters Chicago West Loop", 'Wikimedia Commons (CC) / sala de prensa corporativa', 'imprescindible', ov=lambda: [LW('SIÈGE · CHICAGO', 'AOÛT 2026 : LE PATRON AMÉRICAIN REMPLACÉ')])),
("Son nouveau menu à moins de trois dollars", dc('ÉTATS-UNIS · 2026', 'MOINS DE 3 $', 'LE MENU QUI A FAIT MOINS BIEN QUE PRÉVU', 'Source : McDonald\'s')),
("à peine six restaurants américains sur dix", wb('grille', title='6 RESTOS SUR 10', texts=[(f'<g transform="translate({330 + i * 140},620)"><rect x="-50" y="-70" width="100" height="120" rx="10" fill="{"#4f7dff" if i < 6 else "#1d2660"}"/><path d="M-60,-70 L0,-110 L60,-70Z" fill="{"#8fb0ff" if i < 6 else "#2a3370"}"/></g>', .2 + i * .12, 'pop') for i in range(10)])),
("Les franchisés, étranglés par leurs coûts", sc('room', actors=[Stander(700, 930, 1.3, VIOLETA, face='angry', extra=suit() + sweat(30, -250)), Stander(1220, 930, 1.3, VIOLETA, face='angry', flip=True, extra=suit())], svg=[(chip(960, 300, 'ILS NE SUIVENT PLUS', FRAMB, 42), .3, 'pop')])),
("Le vingt-trois septembre, McDonald's réunit ses investisseurs", RM('84', '84_chicago_skyline.mp4', 'Skyline de Chicago (stock, día o noche).', 'Chicago skyline aerial', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [LW('CHICAGO', '23 SEPTEMBRE · LE GRAND PLAN')])),
('Environ huit milliards et demi de dollars', bignum('8,5 Md$', 'POUR SES FRANCHISÉS JUSQU\'EN 2036 · 23 SEPTEMBRE', moneybag(1620, 830, 1.3, '$'), LIMON)),
('Loyers allégés, restaurants rénovés', RM('54', '54_restaurant_renove_drive.mp4', 'Fast-food moderno/renovado o drive con pantallas digitales.', 'restaurant fast-food moderne rénové drive écrans', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [ST('LOYERS ALLÉGÉS', 480, 260, t_in=.2), ST('RÉNOVATIONS', 1440, 260, t_in=.6), ST('NOUVELLES CUISINES', 520, 840, t_in=1.0), ST('IA AU DRIVE', 1420, 840, t_in=1.4)])),
("Ça ressemble à une main tendue", mascot_stage('UN AVEU', 'LES RESTAURANTS N\'EN PEUVENT PLUS', 'smug')),
('Si le siège doit payer pour soulager ses restaurants', RM('77', '77_employe_fastfood_fatigue.mp4', 'Empleado/encargado de fast-food limpiando o cerrando el local de noche (stock, sin rostro).', 'employé fast-food fermeture nuit, restaurant fermeture', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('ILS N\'EN PEUVENT PLUS', 540, 150)])),
("Mais le même jour, Chris Kemptchinski prévient", nn('people', 'Le nombre de clients', 'va stagner', col2=FRAMB)),
("L'action perd jusqu'à six et demi pour cent", add(lambda a, b: linechart(a, b, 'ACTION McDONALD\'S · 23 SEPTEMBRE', [.75, .7, .6, .35], ['OUVERTURE', '', '', 'PLUS BAS'], source='Plus bas niveau depuis 2022', marks=[(3, '−6,5 %')]), lambda: Scribble(1640, 650, 150, 110, FRAMB, 1.6, .5))),
('et tombe à son plus bas niveau depuis deux mille vingt-deux', RM('68', '68_ecran_bourse_rouge_2.mp4', 'Otra pantalla de bolsa con cifras en rojo (distinta de la 35).', 'stock market screen red numbers', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('−6,5 %', 540, 300, FRAMB, glow=10), LW('ACTION McDONALD\'S', 'PLUS BAS DEPUIS 2022')])),
# ================= EL ALGORITMO (promesa del gancho)
("Et maintenant, la partie que je vous ai promise au début", sc('server', svg=[(LG(960, 300, 'L\'ORDINATEUR', 180, '#7defff'), .2, 'stamp')], flash=True)),
("une agence de presse enquêtait", wb('papel', title='L\'ENQUÊTE', texts=[(f'<g transform="translate(960,620)"><circle r="150" fill="none" stroke="#0c1440" stroke-width="22"/><path d="M105,105 L240,240" stroke="#0c1440" stroke-width="30" stroke-linecap="round"/>' + LG(0, 40, '$ ?', 130, FRAMB) + '</g>', .2, 'pop')])),
("Et ce qu'elle a trouvé change la façon de regarder un menu", RM('69', '69_ecran_menu_gros_plan.mp4', 'Pantalla del menú de un McDo, plano muy cerrado sobre un precio.', "écran menu prix gros plan McDonald's", 'Grabar uno mismo', 'imprescindible', ov=lambda: [IC('q', 1640, 260, .3), T('REGARDEZ LE PRIX', 540, 150)])),
("Le vingt-neuf septembre deux mille vingt-six, l'agence Reuteurs", dc('REUTERS · 29 SEPTEMBRE 2026', 'DEPUIS 2019', 'UN LOGICIEL RECOMMANDE LES PRIX', 'Source : enquête Reuters', CIAN)),
("Depuis au moins deux mille dix-neuf, McDonald's utilise un logiciel", RM('43', '43_ecran_donnees.mp4', 'Pantalla de computadora con datos/tablas desplazándose (stock genérico).', 'écran ordinateur données algorithme', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('UN LOGICIEL DE PRIX', 540, 170, CIAN, glow=8)])),
("Aujourd'hui, il fonctionne avec de l'intelligence artificielle", nn('cpu', 'Intelligence', 'artificielle', col2=CIAN)),
("Et parmi les données qu'il utilise", RM('92', '92_quartier_aerien.mp4', 'Vista aérea de barrios residenciales en EE. UU. (stock).', 'aerial neighborhood USA suburbs', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('CE QUE LE QUARTIER', 540, 110, '#ffffff'), T('EST PRÊT À PAYER', 760, 110, FRAMB, t_in=.6)])),
('Reuteurs trouve deux McDo à Fresno', RM('55', '55_fresno_californie.mp4', 'Vista de Fresno, California (calles o aérea), stock.', 'Fresno California city aerial', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [LW('FRESNO', 'CALIFORNIE · DEUX McDO À 3 KM')])),
('Dans le premier, le Big Mac coûte', add(cards(('FRESNO · RESTO 1', '5,69 $', 'BIG MAC', 'b'), ('RESTO 2 · À 3 KM', '6,89 $', 'BIG MAC', 'r'), title='LE MÊME BURGER', mascot='shock'), lambda: Scribble(1540, 470, 280, 210, FRAMB, 1.6, .5))),
("Vingt et un pour cent de plus", cu('focus', neural=True, bg='server', hud={'counter': ('+21 %', 'POUR LE MÊME BURGER', .05, 150)})),
("Précision importante", nn('scale', 'Lien avec le logiciel :', 'non établi', col2=HIELO)),
("Officiellement, ces recommandations sont facultatives", sc('room', actors=[Stander(x, 930, 1.05, VIOLETA, face='neutral', extra=suit(), flip=x > 960) for x in (420, 690, 960, 1230, 1500)], svg=[(chip(960, 300, '5 FRANCHISÉS · POUSSÉS À SUIVRE', FRAMB, 40), .4, 'pop')])),
("Et depuis janvier deux mille vingt-six, les règles de l'enseigne", wb('papel', title='LES RÈGLES · JANVIER 2026', texts=[('<g transform="translate(960,640) rotate(2)"><rect x="-420" y="-240" width="840" height="480" fill="#fbfaf5"/>' + ''.join(f'<rect x="-360" y="{-180 + r * 44}" width="{720 if r != 4 else 520}" height="16" fill="{"#ffe14d" if r == 4 else "#c9cfe0"}"/>' for r in range(9)) + svgtxt(-100, 22, 'COLLABORER AVEC SES OUTILS DE PRIX', 30, '#0c1440') + '</g>', .2, 'pop')])),
("McDonald's qualifie l'enquête de spéculative", mascot_stage('« SPÉCULATIVE »', 'SELON McDONALD\'S', 'neutral')),
('Quelques jours plus tard, le deux octobre', RM('56', '56_tribunal_usa_exterieur.mp4', 'Fachada de un tribunal estadounidense (stock).', 'courthouse exterior USA', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('ACTION COLLECTIVE', 540, 170), ST('ILLINOIS · 2 OCTOBRE', 1440, 260, bg=LIMON)])),
("C'est une accusation, pas un jugement", stamp_paper('UNE ACCUSATION, PAS UN JUGEMENT', scale_icon(760, 640, 1.8), 'AU TRIBUNAL', 'Action collective, Illinois, 2 octobre')),
("Mais pensez à ce que ça signifie", lambda a, b: film(a, b, '70 ANS', sub='SAVOIR CE QU\'ON VA PAYER', tl='LA PROMESSE')),
("Aujourd'hui, aux États-Unis, le prix de votre burger peut dépendre", RM('30', '30_borne_prix_ecran.mp4', 'Pantalla de una borne de pedido mostrando precios; dedo que duda. (Puede ser la misma sesión de grabación que el 04, otro encuadre.)', 'borne commande prix écran McDonald\'s', 'Grabar uno mismo', ov=lambda: [T('SELON L\'ENDROIT', 540, 170)])),
("Et de ce qu'un ordinateur pense que vous êtes prêt à lâcher", sc('server', svg=[(screen_box(660, 260, 600, 340, FRAMB), 0, 'fade'), (LG(960, 470, 'VOUS = ? $', 160, '#ff8fb6'), .3, 'stamp')])),
("Vous vous souvenez de Vincennes et Dijon", lambda a, b: frmap(a, b, pins=[('vincennes', 'VINCENNES · 4,45 €', '#26d07c', .2), ('dijon', 'DIJON · 6,90 €', '#ff3d7f', .5)])),
('En France, ces différences viennent des franchisés', RM('85', '85_montage_mcdo_quartiers.mp4', 'Montaje rápido de 3-4 fachadas de McDo distintos (barrios diferentes).', "McDonald's quartiers différents façades", 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('CHAQUE FRANCHISÉ, SON PRIX', 540, 110)])),
("Rien ne prouve qu'un tel logiciel les décide chez nous", nn('scale', 'Rien ne prouve', 'un logiciel chez nous', col2=HIELO)),
("Mais l'idée est la même", wb('papel', texts=[(burger(700, 600, 2.4), .1, 'pop'), (LG(1350, 520, 'LE PRIX', 160, '#0c1440'), .4, 'up'), (LG(1350, 690, 'DU QUARTIER', 160, FRAMB), .8, 'stamp')])),
('Le quatre novembre, les chiffres confirment tout', bignum('0,2 %', 'DE BAISSE · VENTES COMPARABLES AUX ÉTATS-UNIS · 4 NOVEMBRE', col=FRAMB)),
('Moins de clients, compensés en partie', RM('44', '44_salle_peu_clients.mp4', 'Sala de fast-food con pocos clientes, toma distinta de la 03.', 'restaurant peu de clients salle calme', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('MOINS DE CLIENTS', 540, 150), ST('TICKETS PLUS CHERS', 1440, 260, bg=LIMON)])),
('Et un détail en dit long', bignum('4 000', 'FRANCHISÉS QUI ONT LANCÉ LEURS PROPRES PETITS PRIX', col=LIMON, scrib=True)),
('Ils ont lancé leurs propres menus à petit prix', RM('45', '45_menu_petit_prix_usa.mp4', "Cartel de 'value menu' en un fast-food de EE. UU. (stock).", 'value menu sign fast food USA', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('LEURS PROPRES PETITS PRIX', 540, 120)])),
("La réponse du groupe ? Encore la même recette", cards(('TEST', '3,50 $', 'MENUS À PETIT PRIX', 'y'), ('DANS', '≈ 1 900', 'RESTAURANTS', 'y'), title='LA MÊME RECETTE', mascot='smug')),
('Un nouveau programme national promis', RM('78', '78_menu_board_usa.mp4', 'Panel de menú de un fast-food en EE. UU. (stock).', "McDonald's menu board USA", 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [ST('DÉBUT 2027', 1440, 260, bg=LIMON), T('ENCORE DES PETITS PRIX', 540, 130)])),
("Et son grand objectif de cinquante mille restaurants", wb('noir', title='50 000 RESTAURANTS', texts=[(LG(700, 650, '2027', 260, '#8fb0ff'), .2, 'pop'), ('<path d="M560,560 L840,740" stroke="#ff3d7f" stroke-width="16"/>', .8, 'wipe'), ('<path d="M960,620 H1100" stroke="#ffffff" stroke-width="10"/><path d="M1080,590 L1120,620 L1080,650" fill="#ffffff"/>', 1.0, 'wipe'), (LG(1300, 650, '2028', 260, FRAMB), 1.3, 'stamp')])),
("La raison officielle ? Un consommateur sous pression", cu('focus', bg='home', svg=[(sweat(1210, 380), .2, 'pop')], hud={'corner': ('« UN CONSOMMATEUR SOUS PRESSION »', 0)})),
('Regardez le cercle', add(cycle([('AUGMENTER', FRAMB), ('PERDRE', FRAMB), ('BAISSER', VERDE), ('RÉCUPÉRER', VERDE), ('REMONTER', FRAMB), ('REPERDRE', FRAMB)]), lambda: LightLeak(0, .9, AZUL, .4))),
("Il faut être juste avec McDonald's", add(mascot_stage('SOYONS JUSTES', 'McDONALD\'S NE S\'EFFONDRE PAS', 'neutral', flash=True), lambda: LightLeak(0, .9, VERDE, .4))),
('Ce même quatre novembre, ses ventes comparables dans le monde', bignum('+1,5 %', 'VENTES COMPARABLES DANS LE MONDE · 4 NOVEMBRE', col=VERDE)),
("Son bénéfice par action dépasse les prévisions", lambda a, b: linechart(a, b, 'ACTION McDONALD\'S · 4 NOVEMBRE', [.3, .35, .5, .7], ['OUVERTURE', '', '', 'CLÔTURE'], col=VERDE, source='Le bénéfice par action dépasse les prévisions', marks=[(3, '+6 %')])),
("Les investisseurs, eux, n'ont pas quitté la table", RM('70', '70_wall_street_exterieur.mp4', 'Exterior de Wall Street / bolsa de Nueva York (stock).', 'Wall Street New York Stock Exchange exterior', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('+6 %', 540, 300, VERDE, glow=10), ST('LES INVESTISSEURS RESTENT', 1440, 260, bg=VERDE, col='#04050d')])),
("Son modèle est conçu pour que le siège encaisse d'abord", sc('chicago', actors=[Stander(960, 960, 1.45, FRAMB, face='sly', extra=suit())], hud={'lower': ('LE MODÈLE', 'LE SIÈGE ENCAISSE D\'ABORD', .2)})),
("En France, il prévoit d'investir environ cent millions d'euros", RM('57', '57_chantier_restaurant.mp4', 'Obra / renovación de un local o restaurante nuevo en Francia.', 'chantier rénovation restaurant France', 'Pexels / Pixabay (licencia libre, sin logos de TV) / Grabar uno mismo', 'imprescindible', ov=lambda: [T('≈ 100 M€', 540, 300, VERDE, glow=10), LW('FRANCE · 2026', 'OUVRIR ET RÉNOVER')])),
("Et il reste de très loin le numéro un", lambda a, b: bars(a, b, 'CHIFFRE D\'AFFAIRES EN FRANCE · 2025', [('McDONALD\'S', 6.15, '#4f7dff', '6,15 Md€'), ('BURGER KING', 2.0, '#ffe14d', '≈ 2 Md€')], source='Sources : France Snacking, Burger King France')),
("Mais le karma n'arrive pas toujours sous forme de faillite", ttl('PARFOIS,\nIL ARRIVE EN SILENCE', 'resto_empty')),
("Il arrive quand la marque qui vous a nourri enfant", RM('31', '31_enfant_happy_meal_archive.mp4', 'Recuerdo de infancia: niño con caja de Happy Meal o fiesta de cumpleaños en un fast-food (foto antigua con movimiento o banco con licencia).', 'enfant Happy Meal souvenir, anniversaire enfant fast-food', 'Pexels-Pixabay / archivo familiar propio', 'deseable', ov=lambda: [T('ON HÉSITE À PAYER', 540, 150)])),
("Quand elle finit dernière en satisfaction", lambda a, b: film(a, b, '70 / 100', sub='DERNIÈRE EN SATISFACTION', tl='ACSI 2025')),
("Quand son propre patron annonce", mascot_stage('« PAS PLUS DE CLIENTS »', 'LE JOUR DU GRAND PLAN', 'sad')),
('Quand quatre mille de ses franchisés', bignum('4 000', 'FRANCHISÉS QUI BAISSENT LEURS PRIX SANS L\'ATTENDRE', col=LIMON)),
("Et quand, dans son deuxième pays au monde", lambda a, b: frmap(a, b, label='2ᵉ PAYS · ▼', hud={'corner': ('MÊME APRÈS LA BAISSE DES PRIX', 0)})),
("La vraie question pour les années qui viennent", nn('eye', 'Il survivra.', 'Mais pour qui ?', col2=LIMON)),
('Pour les familles du samedi', RM('58', '58_famille_compte_monnaie.mp4', 'Manos contando monedas/billetes antes de pagar (sin rostros).', 'compter argent pièces budget famille', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [T('CHAQUE EURO', 540, 220)])),
('Pour les ados, qui ont maintenant trois enseignes', RM('59', '59_ados_rue_fastfood.mp4', 'Adolescentes de espaldas caminando hacia locales de comida en la calle (stock).', 'adolescents rue fast-food de dos', 'Pexels / Pixabay (licencia libre, sin logos de TV)', 'imprescindible', ov=lambda: [ST('3 ENSEIGNES DE POULET', 1440, 260, bg=FRAMB, col='#ffffff')])),
('Ou pour ceux qui acceptent encore de payer', RM('86', '86_paiement_drive_carte.mp4', 'Mano pagando con tarjeta en la ventanilla de un drive.', 'paiement carte drive fast-food', 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('N\'IMPORTE QUEL PRIX', 540, 150)])),
("Et il y a une date à surveiller", wb('grille', title='UNE DATE À SURVEILLER', texts=[('<g transform="translate(960,640)"><rect x="-230" y="-200" width="460" height="400" rx="26" fill="#070a1c" stroke="#ffe14d" stroke-width="6"/><rect x="-230" y="-200" width="460" height="90" rx="26" fill="#ffe14d"/>' + svgtxt(0, -138, 'JANVIER', 52, '#04050d') + LG(0, 110, '2027 ?', 200, '#ffffff') + '</g>', .2, 'pop')])),
('Que se passera-t-il en janvier', RM('46', '46_mcdo_vitrine_affiche.mp4', 'Vitrina de McDo con afiches de precios (otra toma de la sesión de la 26).', "vitrine McDonald's affiche prix", 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('JANVIER 2027 ?', 540, 260, LIMON, glow=8)])),
("Si les prix remontent, McDo fera un tour de plus dans le cercle", cycle([('AUGMENTER', FRAMB), ('PERDRE', FRAMB), ('BAISSER', VERDE), ('RÉCUPÉRER', VERDE), ('REMONTER', FRAMB), ('REPERDRE', FRAMB)], 'UN TOUR DE PLUS')),
("Et les clients, eux, savent déjà où se trouve la sortie", walk('street', 900, 1950, s=1.3, svg=[('<g transform="translate(1500,300)"><rect x="-160" y="-60" width="320" height="110" rx="12" fill="#0a3a22" stroke="#26d07c" stroke-width="5" filter="url(#glow)"/>' + svgtxt(0, 18, 'SORTIE →', 56, '#7dffb8') + '</g>', .3, 'pop')])),
# ================= CIERRE (comentar → suscribirse con adelanto → imagen del inicio → frase)
("Et maintenant, c'est à vous", add(mascot_stage('À VOUS', 'VOTRE DERNIER MENU · VOTRE VILLE', 'smug', screen=[lambda: btn('com', .5)]), lambda: Rays(960, 560, LIMON, 0, alpha=.18))),
('Dites-le en commentaire', RM('47', '47_ticket_main.mp4', 'Mano sosteniendo un ticket de McDo frente a la cámara, sobre una bandeja.', "ticket McDonald's main", 'Grabar uno mismo', 'imprescindible', ov=lambda: [btn('com', .3), T('VOTRE PRIX · VOTRE VILLE', 300, 110, '#ffffff', .2)])),
('Et si vous voulez savoir quelle marque le karma rattrape la prochaine fois', add(mascot_stage('ABONNEZ-VOUS', 'LA PROCHAINE MARQUE…', 'smug', screen=[lambda: btn('sub', .3)]), lambda: Rays(960, 560, FRAMB, 0, alpha=.18))),
("La prochaine fois, on parlera de la voiture", sc('road', svg=[('<g transform="translate(960,860)"><path d="M-260,0 L-200,-90 Q-180,-120 -140,-120 H140 Q180,-120 200,-90 L260,0 V60 H-260Z" fill="#0a0c1c" stroke="#8fb0ff" stroke-width="5" filter="url(#glow)"/><circle cx="-160" cy="60" r="42" fill="#05060f" stroke="#8fb0ff" stroke-width="5"/><circle cx="160" cy="60" r="42" fill="#05060f" stroke="#8fb0ff" stroke-width="5"/></g>', .2, 'up'), (chip(960, 340, '« PAS CHER »', LIMON, 54), .8, 'stamp'), (qmark(1450, 520, 1.3), 1.2, 'pop')])),
("En mille neuf cent quarante-huit, deux frères vendaient un hamburger", lambda a, b: film(a, b, '15 ¢', sub='1948 · POUR NE PAS Y RÉFLÉCHIR', tl='ARCHIVES')),
("Près de quatre-vingts ans plus tard, tout le monde y réfléchit", RM('32', '32_doigt_borne_hesite.mp4', 'Dedo suspendido sobre el botón de pagar de una borne de pedido, sin decidirse. Plano detalle, lento.', 'doigt borne de commande hésite, écran tactile commande', 'Grabar uno mismo (misma sesión que 04 y 30)', ov=lambda: [T('TOUT LE MONDE Y RÉFLÉCHIT', 540, 120)])),
("McDonald's avait promis qu'on pourrait se le payer sans compter", stand('street', 760, 1.35, face='neutral', svg=[(thought(820, 420, 'ÇA VAUT LE COUP ?'), .4, 'pop')])),
("Aujourd'hui, les Français comptent. Et ils s'en vont", RM('87', '87_client_sort_mcdo_dos.mp4', 'Persona saliendo de un McDo y alejándose de espaldas, sin bolsa. Toma final.', "sortir restaurant de dos s'éloigner", 'Grabar uno mismo', 'imprescindible', ov=lambda: [T('ET ILS S\'EN VONT', 540, 150)])),
("Parce qu'aucune marque n'est trop grande", ttl('ILS L\'ONT CHERCHÉ', 'street', flash=False)),
]

def build():
    anchors._last[0] = 0
    starts = []
    for a, _ in SHOTS:
        starts.append(find(a)[0])
    out = []
    for i, (a, f) in enumerate(SHOTS):
        t0 = 0.0 if i == 0 else max(0.0, starts[i] - 0.08)
        t1 = (starts[i + 1] - 0.08) if i + 1 < len(SHOTS) else END + 3.5
        sh = f(t0, t1); sh.anchor = a
        if not getattr(sh, 'real', None):
            if t0 < 480:
                if i % 2 == 0: sh.screen.append(Particles(18, 'dot', HIELO if i % 4 else LIMON, .0, seed=i, speed=40))
                if i % 3 == 0: sh.screen.append(Sweep(.15, .8, strength=.22))
            else:
                if i % 4 == 0: sh.screen.append(Particles(14, 'dot', HIELO, .0, seed=i, speed=35))
                if i % 3 == 1: sh.screen.append(Sweep(.2, .8, strength=.2))
                if getattr(sh, 'flash', False): sh.screen.append(Wipe())
        out.append(sh)
    return out

if __name__ == '__main__':
    sh = build()
    tot = sh[-1].t1; real = sum(s.t1 - s.t0 for s in sh if getattr(s, 'real', None))
    print(len(sh), 'planos ·', round(tot, 1), 's · real', round(real, 1), f'({real / tot * 100:.0f} %)')
    for lim in (480,):
        r8 = sum(min(s.t1, lim) - s.t0 for s in sh if getattr(s, 'real', None) and s.t0 < lim)
        print(f'primeros {lim}s: real {r8/lim*100:.0f} %, planos', sum(1 for s in sh if s.t0 < lim))
    long_ = [(round(s.t1 - s.t0, 1), s.anchor[:50]) for s in sh if s.t1 - s.t0 > 9]
    print('largos', long_)

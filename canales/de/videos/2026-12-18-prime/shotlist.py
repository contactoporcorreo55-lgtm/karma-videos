# Guion de planos — Selbst Schuld · Logan Pauls PRIME (18-dic-2026) · narración corregida 19:20
# Reparto objetivo: 60 % Claude / 40 % material real del editor. Escenas densas: cada plano lleva objeto + título + dato + ícono/sticker.
# NOTA: la narración original tenía 86 s de ruido (558.5–644.6). Se cortaron y quedó un hueco de 7 s (558.5–565.5) para
# la frase que falta: «Fehler Nummer drei: Hype statt Produkt. Erinnerst du dich an die Schlangen vor den Supermärkten?»
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'motor'))
from scenes_de import *
from scenes_extra import *

END = 1160.38
STOCK = 'Bancos con licencia: Pexels / Pixabay / Storyblocks / Envato'
PRESS = 'Prensa oficial de PRIME (drinkprime.com / prensa) – solo fotos de producto'
WIKI = 'Wikimedia Commons (foto CC con atribución)'
NOCLIP = 'NO usar clips de sus videos, streams, entrevistas ni noticieros: solo foto CC'

def _wrap_title(fn):
    def w(*a, **k):
        sh = fn(*a, **k)
        sh.title_txt = ' '.join(str(x) for x in list(a[2:]) + list(k.values()) if isinstance(x, (str, tuple, list)))
        return sh
    return w
for _n in ('paper', 'stage', 'black', 'grid', 'figs', 'iso', 'bars2', 'line', 'quote', 'headline', 'chapter', 'welt', 'closeup', 'tob_scene'):
    globals()[_n] = _wrap_title(globals()[_n])
def PHONE(x, y): return f'<g transform="translate({x},{y})" fill="none" stroke="#F3D9A4" stroke-width="10"><rect x="-60" y="-110" width="120" height="220" rx="20"/><path d="M-20,-88 H20"/><circle cx="0" cy="84" r="9"/></g>'
def SHOE(x, y): return f'<g transform="translate({x},{y})" fill="none" stroke="#F3D9A4" stroke-width="10" stroke-linejoin="round"><path d="M-120,40 L-110,-50 Q-60,-40 -40,-70 L10,-20 Q60,0 110,10 Q130,20 125,45 Z"/><path d="M-120,40 H125 V60 H-120 Z"/><path d="M-30,-40 L-10,-50 M-15,-25 L5,-35"/></g>'
def PAD(x, y): return f'<g transform="translate({x},{y})" fill="none" stroke="#F3D9A4" stroke-width="10" stroke-linejoin="round"><path d="M-110,-40 Q-120,-60 -90,-60 H90 Q120,-60 110,-40 L125,50 Q130,90 95,80 L60,40 H-60 L-95,80 Q-130,90 -125,50 Z"/><path d="M-70,-20 V20 M-90,0 H-50"/><circle cx="55" cy="-10" r="8"/><circle cx="80" cy="12" r="8"/></g>'
def _d(lay, d):
    lay.desc = d; return lay
import scenes_de as _sd, scenes_extra as _se
def ov_lower(t, sub, t_in=.2): return _d(_sd.ov_lower(t, sub, t_in), f'RÓTULO inferior «{t} / {sub}»')
def ov_icon(k, x, y, t_in=.4, size=200): return _d(_sd.ov_icon(k, x, y, t_in, size), f'ícono {k}')
def btn(k, t_in, y=880): return _d(_sd.btn(k, t_in, y), 'botón ABONNIEREN' if k == 'sub' else 'botón KOMMENTIEREN')
def ov_svg(svg, t_in=.3, anim='pop', dur=.35): return _d(_se.ov_svg(svg, t_in, anim, dur), 'bandera/etiqueta')
def _nc(sh):
    sh.nochips = True; return sh
def R_(fname, desc, search, ref, ov=(), ed='', prio='imprescindible'):
    def f(a, b):
        sh = real(a, b, 0, '00_' + fname, desc, search, ref, prio, ov=list(ov)); sh.real['ed'] = ed; return sh
    return f
def lb(x, y, txt, size=44, col='#FFF4E6', t=.5, anim='pop'):
    dark = col.lower() in ('#1d1712', '#7a6a55', '#7a2a1e', '#5a4a3a')
    st = '' if dark else ' stroke="#0E0B09" stroke-width="8" paint-order="stroke"'
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="{size}" fill="{col}"{st}>{txt}</text>', t, anim)
def it(svg, t=.2, anim='pop'): return (svg, t, anim)
def icn(kind, x, y, s=1.0, t=.4, col='#F3D9A4'): return (icon_line(kind, x, y, s, col), t, 'pop')
def stk(txt, x, y, t=.8, bg='#D9A657', rot=-6, size=58): return _d(sticker_layer(txt, x, y, t, bg=bg, rot=rot, size=size), f'sticker «{txt}»')
def big(txt, y=540, size=200, t=.1, col='#FFFFFF', anim='stamp'): return _d(ov_text(txt, y, size, col, t, anim), f'TÍTULO «{txt}»')
def bottles(x0, y, s=.8, n=4, t0=.1, dt=.15, flavs=('blau', 'rot', 'gelb', 'lila', 'gruen', 'orange')):
    return [it(bottle(x0 + i * 230 * s, y, s, flavs[i % len(flavs)]), t0 + i * dt) for i in range(n)]
def P(title, items, bg='stage', sub='', scr=(), flash=False):
    return lambda a, b: X(tob_scene(a, b, title, items, bg=bg, sub=sub, flash=flash), *scr)
def note(a, b): return a

# Recorridos de cámara variados se aplican en el motor. Aquí: (inicio, fábrica)
SH = [
# =================================== GANCHO (0:00–1:25) · cortes cada 1,5–3 s ===================================
(0.0, lambda a, b: X(figs(a, b, [(760, 900, 1.25, ORANGE, {'face': 'smile'}), (1080, 900, 1.15, '#2a7bff', {'face': 'smile', 'flip': True})], title='', bg='city',
                    extra=[it(crowd(300, 1650, 1000, 11, 3), .05, 'fade')]), big('HERBST 2023', 260, 150, .2, '#F3D9A4'), stk('irgendwo in Deutschland', 1450, 840, .6))),
(2.0, R_('schulhof_herbst.mp4', 'Patio de escuela en otoño (hojas, mochilas), plano general con movimiento. Sin caras de niños identificables en primer plano.', 'Schulhof Herbst Kinder Rucksack, Schulhof Pause Drohne', STOCK,
        ov=[ov_lower('EIN SCHULHOF', 'IRGENDWO IN DEUTSCHLAND', .2)],
        ed='2 tomas de 1,2 s (patio general → mochilas). Zoom lento hacia dentro. Sonido: ambiente de patio escolar (risas lejanas) bajo la voz.')),
(4.5, R_('junge_flasche_rucksack.mp4', 'Primer plano: una mano saca una botella deportiva de colores de una mochila (botella genérica o PRIME si hay foto de prensa).', 'Kind zieht Flasche aus Rucksack, Hand Trinkflasche Rucksack Nahaufnahme', STOCK + ' / grabación propia',
        ov=[stk('Was ist das?!', 1450, 260, .4), ov_icon('arrow', 1180, 600, 1.0, 220)], ed='Cámara lenta al 70 % en el momento en que sale la botella. Destello blanco de 2 cuadros al salir. Sonido: "whoosh" + "pop".')),
(7.0, lambda a, b: X(figs(a, b, [(960, 900, 1.3, ORANGE, {'face': 'smile'}), (560, 920, 1.1, '#3a2f4a', {'face': 'smile'}), (1360, 920, 1.1, '#4a2f38', {'face': 'smile', 'flip': True})], bg='city',
                    extra=[it(bottle(1045, 650, .3, 'blau'), .2), it(icon_line('eye', 560, 330, .5), .5), it(icon_line('eye', 1360, 330, .5), .6)]), stk('alle wollen sie', 1500, 860, .5))),
(10.5, lambda a, b: X(grid(a, b, items=[it(PHONE(420, 540), .05), lb(420, 760, 'HANDY', 60, '#F3D9A4', .1), it(f'<path d="M300,440 L540,680 M540,440 L300,680" stroke="#CE3859" stroke-width="16"/>', .5, 'stamp'),
                                       it(SHOE(960, 560), .9), lb(960, 760, 'SNEAKER', 60, '#F3D9A4', .95), it(f'<path d="M840,440 L1080,680 M1080,440 L840,680" stroke="#CE3859" stroke-width="16"/>', 1.4, 'stamp'),
                                       it(PAD(1500, 560), 1.8), lb(1500, 760, 'GAME', 60, '#F3D9A4', 1.85), it(f'<path d="M1380,440 L1620,680 M1620,440 L1380,680" stroke="#CE3859" stroke-width="16"/>', 2.3, 'stamp')], title='KEIN …'))),
(13.9, P('ES IST EIN GETRÄNK.', bottles(560, 700, .9, 4), bg='grid', flash=True)),
(15.1, lambda a, b: X(black(a, b, 'PRIME', 'DAS GETRÄNK DER INFLUENCER', size=420, flash=True, items=[it(bottle(330, 640, .7, 'blau'), .1), it(bottle(1590, 640, .7, 'rot'), .2)]))),
(16.0, lambda a, b: X(stage(a, b, 'ZWEI DER GRÖSSTEN INFLUENCER', 'DER WELT', left=('USA', 'YOUTUBER 1', 'Logan Paul', '#2a7bff', .2), right=('UK', 'YOUTUBER 2', 'KSI', '#CE3859', .5), expr='smug'),
                    ov_svg(us_flag(360, 260, .7), .3), ov_svg(uk_flag(1560, 260, .7), .6))),
(19.4, R_('eltern_kasse_getraenk.mp4', 'Padre o madre pagando en caja de supermercado alemán con un niño al lado (de espaldas). Se ve una botella de colores en la banda.', 'Eltern bezahlen Kasse Kind, Vater Kind Supermarkt Kasse Getränk', STOCK,
        ov=[big('DU HAST BEZAHLT.', 240, 130, 2.6, '#F3D9A4'), stk('Kinder & Enkel', 1450, 820, .6), ov_icon('arrow', 700, 700, 3.2, 200)], ed='2 tomas (pago con tarjeta + niño con la botella). Agrega un ícono de "€" pequeño que sube junto al texto. Sonido: caja registradora en 2,6 s.')),
(25.0, lambda a, b: X(welt(a, b, hi=('GBR',), pins=('London',), title='GROSSBRITANNIEN', sub='EIN PAAR MONATE VORHER', zoom=(1.9, 2.2, (.49, .28), (.49, .3)),
                          extra=[it(tag(1450, 520, 'BIS ZU 20 £', '#CE3859', 60), 2.8, 'stamp'), it(bottle(560, 620, .5, 'rot'), 1.0)]), ov_svg(uk_flag(1650, 230, .6), .4))),
(31.6, R_('schlange_supermarkt_morgens.mp4', 'Fila de personas esperando delante de un supermercado cerrado, de madrugada (gente con chamarras).', 'Schlange vor Supermarkt morgens, Menschen warten vor Geschäft Öffnung', STOCK,
        ov=[big('SCHLANGEN', 260, 170, .2), stk('noch vor der Öffnung!', 1400, 820, 2.4), ov_icon('warn', 300, 820, 1.0, 180)], ed='3 tomas cortas: fila larga → reloj o puerta cerrada → gente esperando. Paneo lateral a lo largo de la fila. Sonido: murmullo de gente + tic-tac.')),
(35.9, lambda a, b: X(black(a, b, '', 'UMSATZ WELTWEIT • 2023', count=lambda lt: fmt(round(min(1.2, 1.2 * min(1, lt / 1.6)), 1)).replace('.', ',') + ' MRD. $',
                          items=[it(money_bag(1560, 880, .9, '$'), .8), it(bottle(330, 780, .55, 'gelb'), .3)]), stk('in nur einem Jahr', 1500, 250, 2.0))),
(42.3, lambda a, b: X(line(a, b, 'UND HEUTE?', [.2, .55, .98, .62, .24], ['2022', '2023', 'PEAK', '2024', '2025'], source='Schätzungen laut Medienberichten', col='#CE3859', marks=[(4, '-76 %', 1.4)]),
                     big('-76 %', 860, 150, 2.6, '#CE3859'))),
(47.3, R_('supermarkt_regal_reduziert.mp4', 'Estante de supermercado con etiquetas de descuento amarillas/rojas y botellas de bebida acumuladas (no hace falta que sea PRIME).', 'Supermarkt Regal reduziert Getränke Angebot, Preisschild reduziert Rabatt', STOCK,
        ov=[big('31 PENCE', 300, 190, .4, '#F3D9A4'), ov_lower('GROSSBRITANNIEN', 'FLASCHEN IM REGAL', .2), ov_icon('down', 1600, 700, 1.4, 220)], ed='Zoom fuerte hacia una etiqueta de precio rebajado. Agrega un tachón rojo animado sobre el precio viejo. Sonido: "record scratch".')),
(51.4, lambda a, b: X(paper(a, b, 'DIE EIGENE ABFÜLLFIRMA KLAGT', kicker='USA', items=[it(doc(960, 640, 1.0, 'KLAGE', '68 MIO. $'), .1, 'up'), icn('law', 1500, 640, .9, .5, '#1d1712'), icn('factory', 420, 640, .9, .8, '#1d1712')],
                           stamp=('68 MIO. $', 1350, 840, 1.6), flash=False))),
(55.7, lambda a, b: X(closeup(a, b, 'focus', neural=True, hud={'corner': ('EIN GRÜNDER ÜBER SICH SELBST', .1)}), stk('„massiv, massiv, massiv“', 1450, 860, 1.0, '#CE3859'))),
(60.5, lambda a, b: X(stage(a, b, 'GEBAUT FÜR DIE KAMERA', 'NICHT FÜR DEN DURST', expr='smug', extra=[it(live_screen(420, 560, .55), .2), it(bottle(1520, 640, .6, 'lila'), .5)]), stk('Hype > Durst', 1480, 860, 1.4))),
(68.7, lambda a, b: X(black(a, b, 'KARMA', 'PRIME • JETZT', size=420, flash=True))),
(71.9, lambda a, b: countdown(a, b, 3)),
(73.9, lambda a, b: X(quote(a, b, 'Der eine Satz, mit dem der Gründer erklärt, warum seine Marke heute gehasst wird …', 'Am Ende des Videos', ''), ov_icon('q', 1700, 300, .8, 220))),
(80.5, lambda a, b: X(closeup(a, b, 'smug', hud={'corner': ('ER HAT ES NICHT VERSTANDEN', .1)}))),
# =================================== CONTEXTO (1:25–2:53) ===================================
(84.7, R_('youtube_studio_kamera.mp4', 'Set de creador de contenido: cámara, ring light, micrófono, pantalla con YouTube Studio (genérico, sin canal real).', 'YouTuber Studio Ringlicht Kamera, Content Creator Setup', STOCK,
        ov=[big('WER SIND DIE BEIDEN?', 250, 140, .2), ov_icon('q', 1650, 760, .8, 220)], ed='2 tomas: luz que se enciende + cámara grabando (punto rojo REC). Agrega un marco de "REC ●" parpadeando arriba a la izquierda.')),
(90.3, R_('logan_paul_foto.jpg', 'Foto CC de Logan Paul (retrato en evento público). Movimiento lento de zoom.', 'Logan Paul Wikimedia Commons', WIKI + '. ' + NOCLIP,
        ov=[ov_lower('LOGAN PAUL', 'YOUTUBER • USA', .2), ov_svg(us_flag(1650, 250, .7), .4)], ed='Zoom lento 100→112 %. Agrega contorno/recorte con brillo dorado si puedes recortar a la persona.')),
(92.5, R_('ksi_foto.jpg', 'Foto CC de KSI (retrato en evento público). Movimiento lento de zoom.', 'KSI Olajide Olatunji Wikimedia Commons', WIKI + '. ' + NOCLIP,
        ov=[ov_lower('KSI', 'YOUTUBER • GROSSBRITANNIEN', .2), ov_svg(uk_flag(1650, 250, .7), .4)], ed='Zoom lento 112→100 % (inverso al anterior, para que se sienta "frente a frente").')),
(94.9, lambda a, b: X(black(a, b, '', 'ABONNENTEN ZUSAMMEN', count=lambda lt: str(int(min(60, 60 * min(1, lt / 1.4)))) + ' MIO.+', items=[it(icon_line('eye', 330, 760, .8), .3), it(icon_line('bubble', 1590, 760, .8), .6)]))),
(97.4, lambda a, b: X(stage(a, b, 'SIE WAREN FEINDE', expr='focus', mascot=False, extra=[it(gloves(880, 560, 1.4), .05, 'stamp')]), ov_icon('bang', 1500, 300, .6, 200))),
(99.8, R_('boxring_arena.mp4', 'Ring de box vacío o pelea de box genérica en arena con luces (NO las peleas de Logan Paul/KSI).', 'Boxring Arena Licht, Boxkampf Arena Publikum', STOCK,
        ov=[big('2018', 300, 180, .2, '#F3D9A4'), big('2019', 300, 180, 1.6, '#CE3859'), stk('zweimal im Ring', 1450, 840, .8)], ed='4 tomas de 1 s al ritmo de golpes (guantes, cuerdas, público, luces). Sonido: golpe grave en cada corte + campana de box al inicio.')),
(104.4, lambda a, b: X(black(a, b, '', 'ZUSCHAUER • PAY-PER-VIEW', count=lambda lt: 'MILLIONEN', items=[it(crowd(200, 1720, 1040, 14, 7), .1, 'up')]))),
(107.3, lambda a, b: X(grid(a, b, items=[it(icon_line('bubble', 560, 520, 1.1, '#CE3859'), .1), it(icon_line('bubble', 1360, 600, 1.1, '#2a7bff'), .5), lb(560, 520, '#!@?', 60, '#FFF4E6', .3), lb(1360, 600, '#!@?', 60, '#FFF4E6', .7)], title='MONATELANG BELEIDIGUNGEN'), stk('im Netz', 1500, 860, 1.2))),
(110.6, lambda a, b: X(paper(a, b, 'EINE LANGE LISTE VON SKANDALEN', kicker='LOGAN PAUL', items=[it(doc(700, 660, .8, 'SKANDAL', ''), .1, 'up'), it(doc(1220, 640, .8, 'SKANDAL', ''), .5, 'up')], flash=False))),
(114.3, lambda a, b: _nc(X(headline(a, b, ['ENDE 2017: EIN VIDEO AUS JAPAN', 'SORGT FÜR WELTWEITE EMPÖRUNG'], outlet='SKANDAL • DEZEMBER 2017'), stk('kein Bildmaterial – aus Respekt', 1400, 880, 1.6, '#cbb9a6')))),
(122.4, R_('empoerung_handy_kommentare.mp4', 'Personas leyendo el celular con gesto de indignación; pantalla desenfocada (sin texto legible de redes).', 'Person empört Handy, Menschen lesen Nachrichten Handy schockiert', STOCK,
        ov=[big('EMPÖRUNG', 270, 190, .2, '#CE3859'), ov_icon('warn', 1650, 760, .6, 200), stk('weltweit', 300, 820, 1.0)], ed='3 tomas rápidas de 0,7 s (caras de sorpresa / pulgares en pantalla). Sonido: notificaciones de celular en cadena.')),
(124.6, lambda a, b: X(line(a, b, 'ER KAM ZURÜCK – GRÖSSER ALS VORHER', [.6, .25, .45, .9], ['VORHER', 'SKANDAL', 'PAUSE', 'DANACH'], col='#54D999', marks=[(3, 'GRÖSSER', 1.4)]))),
(129.2, lambda a, b: X(black(a, b, 'AUFMERKSAMKEIT = GELD', 'EGAL, WOHER SIE KOMMT', size=200, items=[it(icon_line('eye', 600, 800, .8), .5), it(money_bag(1320, 860, .7, '$'), .9)], flash=True))),
(134.9, R_('livestream_setup_januar.mp4', 'Pantalla de computadora o celular mostrando una transmisión en vivo genérica (chat corriendo, botón LIVE), sin canal real.', 'Livestream Bildschirm Chat, Live Stream Computer Bildschirm', STOCK,
        ov=[ov_lower('JANUAR 2022', 'GEMEINSAMER LIVESTREAM', .2), ov_svg(f'<g><rect x="80" y="80" width="170" height="64" rx="10" fill="#CE3859"/><text x="165" y="126" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#fff">LIVE</text></g>', .4)],
        ed='Zoom lento a la pantalla. Haz parpadear la etiqueta LIVE (ya viene en el overlay). Sonido: "ding" de inicio de stream.')),
(140.9, lambda a, b: X(stage(a, b, 'AUS ERZFEINDEN WERDEN …', '… GESCHÄFTSPARTNER', left=('2019', 'FEINDE', 'im Boxring', '#CE3859', .2), right=('2022', 'PARTNER', 'beim Geschäft', '#1F9E6E', 1.4), expr='smug'), ov_icon('arrow', 960, 360, 1.0, 200))),
(143.9, lambda a, b: X(black(a, b, 'PRIME HYDRATION', 'DAS PRODUKT', size=230, flash=True, items=bottles(500, 780, .55, 4, .4)))),
(147.5, lambda a, b: X(grid(a, b, items=[it(bottle(330, 620, .8, 'blau'), .1), it(pill(960, 420, 'OHNE KOFFEIN', '#54D999', 44), .4), it(pill(960, 560, 'KOKOSWASSER', '#D9A657', 44), .9), it(pill(960, 700, 'VITAMINE', '#D9A657', 44), 1.4),
                                       icn('ice', 1560, 560, 1.0, 1.8)], title='EIN SPORTGETRÄNK'), stk('klingt gesund …', 1500, 880, 2.6))),
(151.5, R_('bunte_flaschen_produkt.jpg', 'Fotos de producto de las botellas PRIME de colores (kit de prensa o foto propia en tienda) – varias, en fila.', 'Prime Hydration Flaschen Sorten, Prime Drink bottles lineup', PRESS + ' / grabación propia',
        ov=[big('BUNTE FLASCHEN', 230, 140, .2), stk('Logo wie aus einem Videospiel', 1380, 860, 1.4, '#C05F9A')], ed='Paneo lateral sobre la fila de botellas. Agrega destellos (sparkles) sobre las tapas. Sonido: "shine" brillante.')),
(155.7, lambda a, b: X(closeup(a, b, 'focus', neural=True, hud={'corner': ('MERK DIR DIESES BILD', .1)}))),
(157.3, lambda a, b: X(figs(a, b, [(700, 900, 1.25, '#2a7bff', {'face': 'smile'}), (1220, 900, 1.25, '#CE3859', {'face': 'smile', 'flip': True})], title='VERSÖHNT – UM ZU VERKAUFEN', bg='stage',
                          extra=[it(bottle(960, 640, .6, 'gelb'), .6), it(money_bag(960, 360, .5, '$'), 1.4)]), stk('Deal!', 1560, 560, 2.0))),
(161.6, lambda a, b: X(paper(a, b, 'MARKETING > INHALT', kicker='GROSSE VERSPRECHEN', items=[it(bottle(560, 700, .7, 'blau'), .1), icn('search', 1240, 640, 1.0, .8, '#1d1712'), lb(1240, 860, 'WAS STECKT DRIN?', 46, '#1d1712', 1.2)], flash=False))),
(169.4, lambda a, b: X(black(a, b, '3 FEHLER', 'DREI TRICKS • DREI RECHNUNGEN', size=380, flash=True, items=[it(doc(330, 800, .45, 'RECHNUNG'), .7), it(doc(1590, 800, .45, 'RECHNUNG'), 1.0)]))),
# =================================== FEHLER 1 · KNAPPHEIT (2:53–6:14) ===================================
(173.2, lambda a, b: chapter(a, b, 'EINS', 'KNAPPHEIT ALS GESCHÄFTSMODELL', bg='grid')),
(177.0, R_('fans_kinder_handy_videos.mp4', 'Adolescentes (de espaldas o manos) viendo videos en el celular, emocionados.', 'Jugendliche schauen Videos Handy, Teenager Smartphone Videos', STOCK,
        ov=[big('FÜR DIE FANS', 260, 160, .3), stk('nicht für Sportler', 1450, 840, 1.6, '#CE3859'), ov_icon('x', 1650, 300, 2.0, 160)], ed='2 tomas. Agrega un "tachón" sobre un ícono de pesa/gimnasio en la esquina cuando dice "nicht für Sportler". Sonido: "swipe".')),
(181.5, lambda a, b: X(iso(a, b, 'DIE FANS', [('KINDER', 45, '#C05F9A'), ('JUGENDLICHE', 40, '#7A4FAE'), ('ERWACHSENE', 15, '#3a2f4a')], card=('ZIELGRUPPE', 'JUNG', 'Kinder & Jugendliche'), unit=' %'), stk('Schätzung zur Illustration', 330, 960, .4, '#cbb9a6', size=40))),
(184.6, R_('limitierte_sneaker_drop.mp4', 'Tienda de sneakers o caja de tenis edición limitada (sin logo visible), fila de compradores.', 'Sneaker Drop limitiert Schlange, Sneaker Laden limitierte Edition', STOCK,
        ov=[big('WIE LIMITIERTE SNEAKER', 250, 130, .2), ov_lower('DAS PRINZIP', 'KNAPPHEIT VERKAUFT', 1.0)], ed='2 tomas: caja que se abre + fila. Agrega un sello "LIMITED" animado (rojo) sobre la caja. Sonido: sello/stamp.')),
(187.9, lambda a, b: X(grid(a, b, items=[it(bottle(700, 640, .7, 'orange'), .1), it(bottle(1220, 640, .7, 'lila'), .3), it(tag(960, 360, 'NEUE SORTE', '#D9A657', 52), .6, 'stamp'), it(tag(960, 880, 'NUR KLEINE MENGEN', '#CE3859', 44), 1.2, 'stamp')], title=''))),
(190.4, lambda a, b: X(stage(a, b, 'NUR HIER. NUR JETZT.', left=('NUR', 'ONLINE', 'manche Sorten', '#2a7bff', .2), right=('NUR', 'IN LÄDEN', 'bestimmte Filialen', '#E0622A', 1.6), expr='smug'), ov_icon('lock', 960, 360, 1.0, 160) if False else None)),
(194.4, R_('influencer_haelt_flasche_kamera.mp4', 'Persona (creador) sosteniendo una botella hacia la cámara, estilo vlog (actor de banco de imágenes, no influencer real).', 'Influencer hält Getränk in Kamera, Vlogger Produkt Kamera zeigen', STOCK,
        ov=[big('IN JEDEM VIDEO', 260, 150, .2), stk('#ad?', 1450, 800, 2.0, '#C05F9A'), ov_icon('eye', 360, 800, 1.2, 180)], ed='3 tomas de distintos "creadores". Agrega un marco de video vertical (estilo historia) sobre una de ellas. Sonido: notificación.')),
(200.4, lambda a, b: X(figs(a, b, [(560, 900, 1.2, ORANGE, {'face': 'smile'}), (960, 900, 1.2, ORANGE, {'face': 'smile'}), (1500, 920, 1.1, '#3a2f4a', {'face': 'neutral', 'flip': True})], title='WER PRIME HAT, GEHÖRT DAZU', bg='city',
                          extra=[it(bottle(560, 600, .3, 'blau'), .3), it(bottle(960, 600, .3, 'rot'), .4)]), stk('FOMO', 1500, 520, 1.4, '#CE3859', size=80))),
(204.9, R_('ausverkauft_schild_regal.mp4', 'Estante vacío en tienda / cartel "ausverkauft" o "sold out" (genérico).', 'leeres Regal ausverkauft, Ausverkauft Schild Laden', STOCK,
        ov=[big('AUSVERKAUFT!', 520, 220, 2.6, '#CE3859'), ov_lower('NACH DEM 1. LIVESTREAM', 'MELDUNG DER GRÜNDER', .3)], ed='Zoom de impacto (punch-in) justo cuando aparece AUSVERKAUFT (2,6 s). Sonido: sello + golpe grave.')),
(208.8, lambda a, b: X(paper(a, b, 'STIMMTE DAS?', kicker='NIEMAND KONNTE ES PRÜFEN', items=[icn('search', 700, 640, 1.2, .1, '#1d1712'), icn('question', 1240, 640, 1.2, .6, '#1d1712')], stamp=('UNGEPRÜFT', 1000, 860, 1.2), flash=False))),
(211.1, lambda a, b: X(stage(a, b, 'GENAU DIE BOTSCHAFT FÜR DIE FANS', expr='smug', extra=[it(icon_line('bubble', 330, 560, 1.0), .3), it(icon_line('bubble', 1590, 560, 1.0), .6)]))),
(214.4, R_('sondersorten_flaschen_regal.jpg', 'Botellas PRIME de sabores especiales en estante (foto propia o de prensa), distintos colores.', 'Prime Hydration Sondersorte, Prime limited edition flavor bottle', PRESS + ' / grabación propia',
        ov=[big('SONDERSORTEN', 250, 160, .2, '#F3D9A4'), stk('benannt nach KSI selbst', 1420, 840, 2.0), ov_icon('bang', 1650, 300, 4.0, 180)], ed='Paneo lento + destellos sobre cada botella. Si es foto: Ken Burns lento. Sonido: "level up" de videojuego en 2 s.')),
(222.5, lambda a, b: X(grid(a, b, items=[it(pill(420, 560, '1  ANKÜNDIGEN', '#D9A657', 46), .1), it(pill(960, 560, '2  VERKNAPPEN', '#E0622A', 46), .9), it(pill(1500, 560, '3  „AUSVERKAUFT“', '#CE3859', 46), 1.8)], title='DAS SPIEL – JEDES MAL'), stk('und wieder von vorn', 1500, 860, 3.2))),
(227.6, lambda a, b: X(black(a, b, 'ES FUNKTIONIERT.', '', size=260, flash=True))),
(228.8, R_('discounter_uk_lieferung.mp4', 'Camión de reparto o palets entrando a un supermercado de descuento (genérico, Reino Unido si es posible).', 'Lieferung Supermarkt Paletten, LKW Anlieferung Discounter', STOCK,
        ov=[ov_lower('JANUAR 2023', 'DISCOUNTER-KETTE • GROSSBRITANNIEN', .2), ov_svg(uk_flag(1650, 250, .6), .4)], ed='2 tomas: camión + palets. Agrega un icono de reloj animado (empezando a correr). Sonido: camión frenando.')),
(235.5, R_('menschen_rennen_ins_geschaeft.mp4', 'Gente entrando con prisa a una tienda al abrir (estilo Black Friday, genérico).', 'Menschen stürmen Geschäft Öffnung, Black Friday Ansturm', STOCK,
        ov=[big('IN MINUTEN WEG', 280, 170, 2.4, '#CE3859'), ov_icon('warn', 300, 820, .4, 180)], ed='Acelerar al 150 %. 3 tomas muy cortas. Sonido: estampida/whoosh + tic-tac acelerado.')),
(240.2, lambda a, b: X(stage(a, b, 'EINE FLASCHE IM KIOSK', left=('NORMAL', '~2 £', 'im Supermarkt', '#1F9E6E', .2), right=('KIOSK', '15–20 £', 'angeblich', '#CE3859', 1.6), expr='focus'), stk('angeblich!', 1560, 820, 2.6))),
(246.2, lambda a, b: X(figs(a, b, [(520, 900, 1.15, ORANGE, {'face': 'smile'}), (960, 900, 1.2, '#2a7bff', {'face': 'smile', 'flip': True}), (1400, 900, 1.15, '#3a2f4a', {'face': 'smile'})], title='SCHWARZMARKT AUF DEM SCHULHOF', bg='city',
                          extra=[it(bottle(740, 620, .35, 'gelb'), .5), it(coin_stack(1180, 700, 4, .8), 1.0), it(tag(960, 300, '+ AUFSCHLAG', '#CE3859', 48), 1.6, 'stamp')]), stk('Kinder verkaufen an Kinder', 1450, 900, 2.4))),
(254.1, lambda a, b: X(black(a, b, 'DIE ZAHLEN EXPLODIEREN', '', size=200, flash=True, items=[icn('up', 960, 800, 1.6, .4, '#54D999')]))),
(255.9, lambda a, b: X(bars2(a, b, 'UMSATZ', [('1. JAHR', 250, '#7A4FAE'), ('2023', 1200, '#54D999')], source='laut Medienberichten', unit=' MIO. $'), stk('fast 5×', 1500, 300, 2.6, '#54D999'))),
(265.4, R_('us_supermarkt_getraenkeregal.mp4', 'Pasillo de bebidas deportivas en un supermercado grande de EE. UU. (genérico, sin enfocar marcas).', 'US Supermarkt Getränkeregal Sportgetränke, American supermarket drinks aisle', STOCK,
        ov=[ov_lower('WALMART • USA', 'GRÖSSTE SUPERMARKTKETTE', .2), big('ÜBERHOLT DEN MARKTFÜHRER', 300, 110, 4.0, '#F3D9A4'), ov_svg(us_flag(1650, 250, .6), .4)], ed='Dolly lento a lo largo del pasillo. A los 4 s, flecha verde que sube (overlay). Sonido: whoosh largo.')),
(270.0, lambda a, b: X(bars2(a, b, 'SPORTGETRÄNKE BEI WALMART', [('MARKTFÜHRER', 100, '#3a2f4a'), ('PRIME', 104, '#54D999')], source='zeitweise, laut Medienberichten', unit=''), stk('zeitweise vorn!', 1500, 300, 2.2))),
(275.5, lambda a, b: X(black(a, b, 'SPORTVERTRÄGE', '', size=260, flash=True, items=[icn('flag', 400, 820, .9, .3), icn('flag', 1520, 820, .9, .5)]))),
(277.4, R_('fussballstadion_flutlicht.mp4', 'Estadio de fútbol de noche con reflectores y afición (genérico, sin logos de clubes).', 'Fußballstadion Flutlicht Fans, Stadion Nacht Drohne', STOCK,
        ov=[ov_lower('PARTNER', 'ARSENAL • BARCELONA • UFC', .2), stk('Erling Haaland', 1420, 300, 3.0), big('FC BAYERN • BVB', 520, 120, 9.0, '#F3D9A4')], ed='Montaje de 4–5 tomas de 2–3 s (estadio, balón, afición, octágono/arena, estadio alemán). Sonido: rugido de estadio.')),
(286.0, lambda a, b: X(welt(a, b, hi=('DEU', 'GBR', 'ESP', 'NOR', 'USA'), pins=('München',), title='AUCH IN DEUTSCHLAND', zoom=(2.3, 2.5, (.53, .29), (.53, .3))), ov_svg(flag_h(1650, 250, .6, DE_FLAG), .4))),
(292.2, lambda a, b: X(closeup(a, b, 'smug', hud={'corner': ('LOGAN PAUL DENKT WEITER', .1)}))),
(294.4, lambda a, b: X(stage(a, b, 'DER PLAN', 'EIN KONZERN KAUFT PRIME', mascot=False, extra=[it(factory(560, 760, 1.2, sign='GETRÄNKERIESE'), .1, 'up'), it(bottle(1360, 700, .8, 'blau'), .6), icn('up', 960, 520, .8, 1.2)]), ov_icon('arrow', 960, 640, 1.6, 200))),
(301.6, lambda a, b: X(black(a, b, 'MILLIARDÄR', 'SEIN ERKLÄRTES ZIEL', size=300, flash=True, items=[it(money_bag(330, 860, .8, '$'), .3), it(money_bag(1590, 860, .8, '$'), .5)]))),
(304.4, lambda a, b: X(closeup(a, b, 'focus', neural=True, hud={'corner': ('MERK DIR DIESEN TRAUM', .1)}))),
(309.5, lambda a, b: X(welt(a, b, hi=('DEU',), pins=('Berlin',), title='SEPTEMBER 2023', sub='DER HYPE ERREICHT DEUTSCHLAND', zoom=(2.6, 2.9, (.53, .27), (.53, .28))), ov_svg(flag_h(1650, 250, .6, DE_FLAG), .4))),
(313.8, R_('kaufland_filiale.mp4', 'Exterior de una tienda Kaufland en Alemania (fachada con letrero), de día.', 'Kaufland Filiale außen, Kaufland Markt Eingang', STOCK + ' / grabación propia / ' + WIKI,
        ov=[ov_lower('KAUFLAND', 'SEPTEMBER 2023', .2), stk('ab ins Regal', 1450, 840, 1.0)], ed='Zoom lento al letrero. Sonido: puertas automáticas.')),
(316.5, R_('aldi_sued_filiale.mp4', 'Exterior de una tienda Aldi Süd (letrero), de día.', 'Aldi Süd Filiale außen, Aldi Süd Markt', STOCK + ' / grabación propia / ' + WIKI,
        ov=[ov_lower('ALDI SÜD', 'ENDE DEZEMBER 2023', .2)], ed='Paneo lateral. Sonido: whoosh corto.')),
(318.6, lambda a, b: X(stage(a, b, 'IN ÖSTERREICH', left=('1 FLASCHE', '3,49 €', 'im Supermarkt', '#CE3859', .3)), ov_svg(flag_h(1650, 250, .6, AT_FLAG), .4), ov_svg(bottle(1500, 640, .75, 'gelb'), .6))),
(323.5, lambda a, b: X(grid(a, b, items=[it(bottle(330, 640, .85, 'blau'), .05), it(pill(960, 380, 'WASSER', '#2a7bff', 52), .3), it(pill(960, 520, 'KOKOSWASSER', '#D9A657', 44), 1.2), it(pill(960, 660, 'SÜSSSTOFF', '#E0622A', 44), 2.4), it(pill(960, 800, 'AROMA', '#C05F9A', 44), 3.4)],
                                      title='DAS STECKT DRIN'), stk('für 3,49 €?', 1560, 860, 4.2, '#CE3859'))),
(329.2, lambda a, b: X(closeup(a, b, 'neutral', hud={'corner': ('DAS PRINZIP DAHINTER', .1)}))),
(332.4, lambda a, b: X(paper(a, b, 'KNAPPHEIT', kicker='EINES DER ÄLTESTEN WERKZEUGE IM MARKETING', items=[icn('lock', 960, 680, 1.4, .3, '#1d1712')], stamp=('KLASSIKER', 1350, 860, 1.6), flash=False))),
(335.9, R_('mode_limitierte_kollektion.mp4', 'Tienda de moda con colección limitada / perchas con etiqueta "limited".', 'Mode limitierte Kollektion Laden, Kleiderstange Boutique', STOCK,
        ov=[big('LIMITIERT', 260, 170, .2), stk('Mode', 1450, 840, .6)], ed='1 toma con paneo. Sonido: whoosh.')),
(339.0, R_('sneaker_verlosung.mp4', 'Persona abriendo caja de tenis nuevos / app de sorteo en el celular (genérico).', 'Sneaker Verlosung App, Sneaker Karton öffnen', STOCK,
        ov=[big('VERLOSUNG', 260, 170, .2, '#F3D9A4'), stk('Sneaker', 1450, 840, .6)], ed='1 toma. Agrega confeti dorado al abrir. Sonido: "ding" de premio.')),
(341.4, lambda a, b: X(grid(a, b, items=[it(live_screen(960, 560, .9, 'WARTESCHLANGE'), .1), lb(960, 900, 'DU BIST NR. 48.211', 56, '#F3D9A4', .8)], title='KONZERTTICKETS'), stk('virtuelle Schlange', 1500, 250, 1.4))),
(344.7, lambda a, b: X(stage(a, b, 'FUNKTIONIERT – SOLANGE …', '… DAS PRODUKT BESONDERS IST', expr='focus', extra=[it(icon_line('search', 330, 560, .9), .4)]))),
(348.6, lambda a, b: X(stage(a, b, 'DER UNTERSCHIED', left=('SELTENER SCHUH', 'BLEIBT', 'auch nach dem Hype', '#1F9E6E', .3), right=('GETRÄNK', 'WEG', 'wird getrunken', '#CE3859', 4.0), expr='smug'))),
(354.8, lambda a, b: X(paper(a, b, 'DANACH BLEIBT NUR EINE FRAGE', items=[lb(960, 560, 'HAT ES GESCHMECKT?', 76, '#1d1712', 2.6), lb(960, 700, 'WÜRDE ICH ES WIEDER KAUFEN?', 64, '#7a2a1e', 3.6)], flash=False))),
(360.3, lambda a, b: X(black(a, b, 'DER HAKEN', '', size=330, flash=True, items=[icn('question', 960, 860, .9, .4)]))),
(362.4, lambda a, b: X(line(a, b, 'KNAPPHEIT VS. ÜBERALL ERHÄLTLICH', [.95, .8, .5, .2], ['KNAPP', '', '', 'ÜBERALL'], col='#E0622A', marks=[(3, 'PROBLEM', 1.8)]))),
(368.0, lambda a, b: X(closeup(a, b, 'focus', hud={'corner': ('UND GENAU DAS PASSIERT', .1)}))),
(369.6, lambda a, b: X(stage(a, b, 'ABER VORHER …', '… EIN NOCH GEFÄHRLICHERER FEHLER', expr='focus', extra=[it(can(1500, 640, .8, '#e3264f', 'ENERGY'), 1.6)]), ov_icon('warn', 330, 560, 1.0, 220))),
# =================================== FEHLER 2 · KOFFEIN FÜR KINDER (6:14–9:18) ===================================
(373.9, lambda a, b: chapter(a, b, 'ZWEI', 'KOFFEIN FÜR KINDER', bg='black')),
(377.6, lambda a, b: X(stage(a, b, '2023: PRODUKT NR. 2', expr='smug', extra=[it(bottle(560, 640, .7, 'blau'), .1), it(can(1360, 640, .9, '#e3264f', 'ENERGY'), 1.2, 'stamp')]))),
(381.2, R_('energy_dose_nahaufnahme.mp4', 'Primer plano de una lata de bebida energética (genérica o PRIME ENERGY de prensa) girando / con condensación.', 'Energy Drink Dose Nahaufnahme, Dose Kondenswasser Zeitlupe', STOCK + ' / ' + PRESS,
        ov=[big('PRIME ENERGY', 250, 160, .1, '#F3D9A4'), ov_lower('DOSE • 355 ML', 'MIT KOFFEIN', .8)], ed='Cámara lenta de la lata (gotas). 2 tomas. Sonido: "pssst" de lata al abrirse en 1 s.')),
(384.4, lambda a, b: X(black(a, b, '', '355 ML • EINE DOSE', count=lambda lt: str(int(min(200, 200 * min(1, lt / 1.5)))) + ' MG KOFFEIN', items=[it(can(330, 760, .7, '#e3264f', 'ENERGY', 200), .2), icn('warn', 1590, 780, .8, 1.6, '#E0622A')]))),
(391.6, lambda a, b: X(bars2(a, b, 'ZUM VERGLEICH', [('COLA', 35, '#7A4FAE'), ('KLEINE DOSE RED BULL', 80, '#7A4FAE'), ('TASSE KAFFEE', 90, '#7A4FAE'), ('PRIME ENERGY', 200, '#CE3859')], source='Koffein in mg', unit=' MG'), stk('mehr als 2 Tassen!', 1500, 300, 9.5, '#CE3859'))),
(401.0, lambda a, b: X(grid(a, b, items=[it(can(420, 640, .9, '#e3264f', 'ENERGY', 200), .1), lb(800, 640, '=', 140, '#FFF4E6', .5), it(cup(1150, 640, 1.2, 90), .8), it(cup(1500, 640, 1.2, 90), 1.2), lb(1700, 520, '+', 90, '#F3D9A4', 1.6)], title='EINE DOSE ≈ 2+ TASSEN KAFFEE'))),
(407.3, lambda a, b: X(stage(a, b, 'FÜR ERWACHSENE', left=('EINZELDOSIS', '200 MG', 'gilt als unbedenklich', '#1F9E6E', .3)), ov_icon('check', 1500, 560, 1.4, 260))),
(412.9, lambda a, b: X(figs(a, b, [(560, 900, 1.0, ORANGE, {'face': 'smile'}), (960, 900, 1.05, '#C05F9A', {'face': 'smile'}), (1360, 900, 1.0, '#2a7bff', {'face': 'smile', 'flip': True})], title='ABER DAS PUBLIKUM?', sub='NICHT IN ERSTER LINIE ERWACHSENE', bg='stage'), ov_icon('q', 1650, 360, .8, 200))),
(417.4, R_('kind_wiegt_sich_waage.mp4', 'Báscula de baño con pies de niño (sin cara) / alimentos y bebidas sobre mesa de cocina familiar.', 'Kind Waage Füße, Kinder Ernährung Küche', STOCK,
        ov=[ov_lower('EFSA', 'EUROPÄISCHE BEHÖRDE FÜR LEBENSMITTELSICHERHEIT', .2), big('3 MG PRO KG', 300, 150, 1.8, '#F3D9A4')], ed='1–2 tomas. Agrega un ícono de escudo/UE junto al letrero. Sonido: "pop".')),
(425.8, lambda a, b: X(black(a, b, '', 'KIND MIT 45 KG • HÖCHSTENS PRO TAG', count=lambda lt: str(int(min(135, 135 * min(1, lt / 1.4)))) + ' MG', items=[it(f'<g transform="translate(330,780)"><rect x="-120" y="-40" width="240" height="80" rx="16" fill="#17181B" stroke="#D9A657" stroke-width="5"/><text x="0" y="16" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#FFF4E6">45 KG × 3</text></g>', .3)]))),
(431.6, lambda a, b: X(iso(a, b, 'EINE DOSE LIEGT DARÜBER', [('GRENZE KIND', 135, '#1F9E6E'), ('1 DOSE', 200, '#CE3859')], card=('ÜBER DER GRENZE', '+65 MG', 'mit nur einer Dose'), unit=' MG'))),
(434.3, lambda a, b: X(closeup(a, b, 'focus', neural=True, hud={'corner': ('DAS EIGENTLICHE PROBLEM', .1)}))),
(436.7, lambda a, b: X(grid(a, b, items=[it(bottle(560, 640, .9, 'rot'), .1), lb(560, 960, 'OHNE KOFFEIN', 42, '#54D999', .3), it(can(1360, 640, 1.0, '#e3264f', 'PRIME'), .6), lb(1360, 960, '200 MG KOFFEIN', 42, '#CE3859', .8), lb(960, 640, '=?', 120, '#F3D9A4', 1.6)], title='ZUM VERWECHSELN ÄHNLICH'))),
(441.0, lambda a, b: X(stage(a, b, 'GLEICH, GLEICH, GLEICH', mascot=False, extra=[it(pill(420, 560, 'NAME', '#D9A657', 54), .1), it(pill(960, 560, 'LOGO', '#D9A657', 54), .9), it(pill(1500, 560, 'FARBEN', '#D9A657', 54), 1.8)]))),
(444.3, R_('eltern_greifen_regal.mp4', 'Madre/padre tomando una bebida de un estante mientras el niño señala (de espaldas).', 'Mutter greift Getränk Regal Kind zeigt, Eltern Einkauf Getränke Kind', STOCK,
        ov=[big('FALSCHE VARIANTE?', 260, 140, 2.4, '#CE3859'), ov_icon('warn', 1650, 780, 3.0, 200), btn('com', 3.4), stk('Ist dir das passiert?', 1500, 560, 3.8)], ed='Cámara lenta cuando la mano toma la lata. Agrega un círculo rojo dibujado sobre la lata. Sonido: "error buzz".')),
(450.5, lambda a, b: X(welt(a, b, hi=('USA', 'AUS', 'SVN', 'AUT'), pins=('Washington', 'Sydney', 'Wien'), title='DIE REAKTIONEN', sub='WELTWEIT', zoom=(1.0, 1.06, (.5, .5), (.5, .5))))),
(452.4, R_('us_kapitol_washington.mp4', 'Capitolio de EE. UU. en Washington (toma aérea o fija).', 'US Kapitol Washington Drohne, Capitol building', STOCK,
        ov=[ov_lower('USA • SENAT', 'MEHRHEITSFÜHRER FORDERT UNTERSUCHUNG', .2), stk('Lebensmittelbehörde soll prüfen', 1400, 840, 3.0), ov_svg(us_flag(1650, 250, .6), .4)], ed='2 tomas (Capitolio + fachada FDA genérica). NADA de clips de la conferencia de prensa. Sonido: golpe grave.')),
(460.2, lambda a, b: X(welt(a, b, hi=('AUS',), pins=('Sydney',), title='AUSTRALIEN', sub='ZAHLREICHE SCHULEN VERBIETEN DIE MARKE', zoom=(2.4, 2.6, (.88, .76), (.88, .75)), extra=[it(tag(1500, 560, 'SCHULVERBOT', '#CE3859', 50), 1.4, 'stamp')]))),
(463.5, lambda a, b: X(paper(a, b, 'SLOWENIEN', kicker='WEGEN DES HOHEN KOFFEINGEHALTS', items=[it(can(700, 660, .9, '#e3264f', 'ENERGY'), .1), it(flag_h(1240, 560, 1.2, SI_FLAG), .4)], stamp=('VERBOTEN', 1250, 800, 1.6), flash=False))),
(468.1, lambda a, b: X(headline(a, b, ['VKI WARNT VOR', 'PRIME ENERGY'], outlet='VEREIN FÜR KONSUMENTENINFORMATION • ÖSTERREICH 2024'), ov_svg(flag_h(1650, 250, .6, AT_FLAG), .4))),
(475.2, lambda a, b: X(stage(a, b, 'IN ÖSTERREICH', 'OFFIZIELL GAR NICHT IM HANDEL', expr='focus', extra=[it(can(1500, 640, .7, '#e3264f', 'ENERGY'), .2), icn('lock', 1500, 360, .6, .8)]))),
(478.6, lambda a, b: X(closeup(a, b, 'focus', hud={'corner': ('NICHT NUR PRIME', .1)}))),
(480.6, R_('energydrink_regal_deutschland.mp4', 'Estante de bebidas energéticas en un supermercado alemán (muchas latas de colores, sin enfocar una marca).', 'Energy Drinks Regal Supermarkt Deutschland, Energydrink Dosen Regal', STOCK,
        ov=[ov_lower('DIESELBE WARNUNG', 'EIN ZWEITER DRINK', .2), stk('kennst du ihn?', 1450, 820, 4.0)], ed='Dolly lento por el estante. Sonido: whoosh.')),
(488.6, lambda a, b: X(stage(a, b, 'DER DRINK EINES DEUTSCHEN STREAMERS', left=('STREAMER', 'MONTANA BLACK', 'Energy-Drink', '#7A4FAE', .2), right=('KOFFEIN', '160 MG', 'pro Dose', '#CE3859', 4.4), expr='focus'), ov_svg(flag_h(1650, 250, .6, DE_FLAG), .4))),
(495.9, lambda a, b: X(iso(a, b, 'AUCH DARÜBER', [('GRENZE KIND 45 KG', 135, '#1F9E6E'), ('STREAMER-DRINK', 160, '#E0622A'), ('PRIME ENERGY', 200, '#CE3859')], card=('BEIDE', 'ZU VIEL', 'für ein Kind'), unit=' MG'))),
(501.7, lambda a, b: X(black(a, b, 'UND IN DEUTSCHLAND?', '', size=220, flash=True, items=[it(flag_h(960, 820, 1.3, DE_FLAG), .3)]))),
(502.8, R_('kiosk_kinder_kaufen_dosen.mp4', 'Kiosco o tienda con refrigerador de bebidas energéticas; manos jóvenes tomando una lata (sin caras).', 'Kiosk Kühlschrank Energy Drink, Jugendliche kaufen Energy Drink', STOCK,
        ov=[big('KEINE ALTERSGRENZE', 270, 140, .3, '#CE3859'), ov_icon('no', 1650, 780, 1.6, 200)], ed='2 tomas. Agrega un sello "0+" o "ohne Altersgrenze". Sonido: puerta de refrigerador + golpe.')),
(508.4, lambda a, b: X(welt(a, b, hi=('POL',), pins=('Warschau',), title='POLEN', sub='VERKAUF AN MINDERJÄHRIGE VERBOTEN', zoom=(2.8, 3.0, (.56, .27), (.56, .28)), extra=[it(tag(1460, 620, 'AUCH IN SCHULEN & AUTOMATEN', '#CE3859', 34), 2.2, 'stamp')]), ov_svg(flag_h(1650, 250, .6, PL_FLAG), .4))),
(513.8, lambda a, b: X(quote(a, b, 'Wachmacher dürfen in Deutschland weiter uneingeschränkt an Kinder verkauft werden.', 'Kritik der Verbraucherorganisation', 'Foodwatch'))),
(521.3, R_('energy_dose_rueckseite_hinweis.jpg', 'Primer plano del texto de advertencia en una lata alemana: "Erhöhter Koffeingehalt. Für Kinder … nicht empfohlen".', 'Energy Drink Dose Hinweis erhöhter Koffeingehalt Nahaufnahme', 'grabación propia (cualquier lata del súper)',
        ov=[big('„NICHT EMPFOHLEN“', 280, 150, 1.8, '#F3D9A4'), big('≠ VERBOTEN', 780, 170, 5.2, '#CE3859')], ed='Macro con enfoque que pasa del logo al texto de advertencia. Subrayado animado bajo "nicht empfohlen". Sonido: marcador + golpe.')),
(528.6, lambda a, b: X(stage(a, b, 'DIE SCHLECHTE PRESSE FÄRBT AB', 'AUF DAS GANZE SORTIMENT', expr='focus', extra=[it(can(400, 640, .6, '#e3264f', 'ENERGY'), .1), it(bottle(1300, 640, .55, 'blau'), .6), it(bottle(1520, 640, .55, 'rot'), .7), icn('down', 1410, 420, .8, 1.2, '#CE3859')]))),
(535.0, lambda a, b: X(headline(a, b, ['NEGATIVSCHLAGZEILEN SCHADEN', 'AUCH DEN FLASCHEN OHNE KOFFEIN'], outlet='BRANCHENEXPERTEN • GROSSBRITANNIEN'))),
(543.0, lambda a, b: X(figs(a, b, [(760, 900, 1.25, '#3a2f4a', {'face': 'neutral'}), (1160, 900, 1.25, '#4a2f38', {'face': 'neutral', 'flip': True})], title='ELTERN SEHEN DAS LOGO …', sub='… UND DENKEN AN KOFFEIN', bg='city',
                          extra=[it(bottle(960, 540, .45, 'blau'), .3), icn('warn', 960, 300, .7, 1.2, '#E0622A')]))),
(546.4, lambda a, b: X(stage(a, b, 'GEFÄLLT DIR DAS?', 'JEDE WOCHE EINE MARKE', expr='smug'), btn('sub', .4), stk('Selbst Schuld abonnieren', 1450, 420, 1.4))),
(554.5, lambda a, b: X(closeup(a, b, 'smug', hud={'corner': ('DARÜBER REDEN SIE NICHT GERN', .1)}))),
# =================================== FEHLER 3 · HYPE STATT PRODUKT (9:18–12:32) ===================================
(558.5, lambda a, b: chapter(a, b, 'DREI', 'HYPE STATT PRODUKT', bg='paper')),
(565.7, R_('schlange_vor_laden_wiederholung.mp4', 'Fila delante de una tienda (otra toma distinta a la del gancho), gente aburrida mirando el celular.', 'Warteschlange vor Laden Menschen Handy, lange Schlange Geschäft', STOCK,
        ov=[big('NICHT WEGEN DES GESCHMACKS', 270, 110, .2), stk('sondern weil es knapp war', 1400, 840, 4.2)], ed='Avance rápido (timelapse) de la fila. Sonido: tic-tac.')),
(572.8, lambda a, b: X(black(a, b, 'DER DENKFEHLER', '', size=300, flash=True, items=[icn('question', 960, 830, .9, .3)]))),
(575.0, R_('person_probiert_getraenk.mp4', 'Persona joven prueba una bebida de una botella y pone cara de "meh" (actor de stock).', 'Person probiert Getränk enttäuscht, Mann trinkt Flasche Gesichtsausdruck', STOCK,
        ov=[stk('und …?', 1450, 300, .8), ov_icon('q', 1650, 760, 1.6, 200)], ed='2 tomas: trago + cara de decepción. Congela 4 cuadros en la cara. Sonido: "sad trombone" corto.')),
(577.5, lambda a, b: X(grid(a, b, items=[it(bottle(960, 620, 1.1, 'blau'), .05), icn('search', 1400, 520, 1.0, .6)], title='WAS IST EIGENTLICH DRIN?'))),
(580.5, lambda a, b: X(stage(a, b, 'HAUPTSÄCHLICH …', mascot=False, extra=[it(bottle(560, 640, .9, 'blau'), .1), lb(1300, 600, 'WASSER', 160, '#8fd3ff', .3, 'stamp')]))),
(581.7, lambda a, b: X(paper(a, b, 'DIE ZUTATEN', kicker='LAUT ETIKETT', items=[it(pill(560, 460, 'KOKOSWASSER', '#7a6a55', 40), .2), it(pill(1360, 460, 'VITAMINE', '#7a6a55', 40), 1.2), it(pill(560, 640, 'MINERALSTOFFE', '#7a6a55', 40), 2.2),
                                                                              it(pill(1360, 640, 'AROMA', '#7a6a55', 40), 3.4), it(pill(560, 820, 'FARBE', '#7a6a55', 40), 4.6), it(pill(1360, 820, 'SÜSSSTOFF', '#7a6a55', 40), 5.6)], flash=False))),
(589.0, lambda a, b: X(stage(a, b, 'NICHT SCHLECHT …', '… ABER NICHTS BESONDERES', left=('ZUCKER', '0', 'kein Zucker', '#1F9E6E', .2), right=('KALORIEN', 'KAUM', '', '#1F9E6E', .6), expr='neutral'))),
(593.9, R_('supermarkt_wasser_eigenmarke.mp4', 'Estante de agua saborizada / bebidas isotónicas de marca propia baratas en súper alemán, con precios bajos.', 'Supermarkt Eigenmarke Iso Getränk Regal, Wasser mit Geschmack Regal Preis', STOCK + ' / grabación propia',
        ov=[big('BRUCHTEIL DES PREISES', 270, 130, 1.0, '#54D999'), stk('fast gleich', 1450, 840, 2.4)], ed='Paneo + zoom a una etiqueta de precio baja (ej. 0,49 €). Sonido: caja registradora.')),
(599.2, lambda a, b: X(black(a, b, 'ENTTÄUSCHT.', '', size=320, flash=True))),
(600.9, R_('streamer_setup_test.mp4', 'Setup de streamer con micrófono y cámara, persona (actor) probando algo frente a cámara. Sin streamers reales.', 'Streamer Setup Mikrofon Kamera, Gamer Stream Setup RGB', STOCK,
        ov=[ov_lower('BEKANNTE STREAMER', 'TESTEN VOR DER KAMERA', .2), big('ZU SÜSS. ZU KÜNSTLICH.', 520, 120, 5.2, '#CE3859')], ed='2 tomas. Agrega emojis de "pulgar abajo" que suben. Sonido: buzzer de error en 5,2 s.')),
(607.7, lambda a, b: X(stage(a, b, 'AUCH EIN STARKOCH LACHT', left=('STARKOCH', 'G. RAMSAY', 'macht sich lustig', '#E0622A', .3)), ov_svg(uk_flag(1650, 250, .6), .4), ov_svg(f'<g transform="translate(1450,640)"><circle r="120" fill="#ffc21a"/><path d="M-50,-20 h30 M20,-20 h30 M-60,30 Q0,90 60,30" stroke="#1d1712" stroke-width="14" fill="none"/></g>', 1.4))),
(612.6, lambda a, b: X(stage(a, b, 'WICHTIGER ALS JEDE WERBUNG', 'DAS URTEIL DER LIEBLINGS-STREAMER', left=('WERBUNG', 'NIEDRIG', '', '#3a2f4a', .3), right=('STREAMER', 'HOCH', 'Vertrauen', '#1F9E6E', 1.4), expr='smug'))),
(617.9, lambda a, b: X(black(a, b, 'DIE ANWÄLTE', 'UND DANN …', size=300, flash=True, items=[icn('law', 960, 830, .9, .3)]))),
(619.9, R_('gericht_akten_anwalt.mp4', 'Despacho de abogado: carpetas, mazo de juez, documentos legales (genérico).', 'Anwalt Akten Gericht, Richterhammer Dokumente', STOCK,
        ov=[ov_lower('AUGUST 2023 • USA', 'SAMMELKLAGE EINER KUNDIN', .2), ov_svg(us_flag(1650, 250, .6), .4)], ed='2 tomas (mazo + firma). Sonido: golpe de mazo al inicio.')),
(625.6, lambda a, b: X(quote(a, b, 'Prime werbe mit gesunden, sauberen Zutaten.', 'Vorwurf der Sammelklage', 'Klageschrift, USA 2023'))),
(629.3, R_('labor_test_reagenzglas.mp4', 'Laboratorio: tubos de ensayo, pipeta, líquido morado/rojo (genérico).', 'Labor Test Reagenzglas, Laboranalyse Flüssigkeit', STOCK,
        ov=[big('PFAS?', 280, 200, 1.6, '#CE3859'), ov_lower('UNABHÄNGIGER LABORTEST', 'TRAUBENSORTE', .2)], ed='2 tomas macro. Agrega una "molécula" animada (círculos y líneas) a un lado. Sonido: burbujeo.')),
(635.0, lambda a, b: X(paper(a, b, 'EWIGKEITSCHEMIKALIEN', kicker='PFAS', items=[icn('wall', 960, 640, 1.2, .3, '#1d1712'), lb(960, 860, 'bauen sich kaum ab – in Natur und Körper', 44, '#5a4a3a', 1.0)], flash=False))),
(641.2, lambda a, b: X(black(a, b, 'EIN VORWURF.', 'KEIN URTEIL.', size=280))),
(643.5, lambda a, b: X(headline(a, b, ['PRIME', '+ EWIGKEITSCHEMIKALIE'], outlet='DIE SCHLAGZEILEN'), stk('der Name klebt', 1450, 880, 2.0, '#CE3859'))),
(648.8, lambda a, b: X(closeup(a, b, 'focus', hud={'corner': ('UND ES GEHT WEITER', .1)}))),
(650.2, R_('abfuellanlage_flaschen.mp4', 'Línea de embotellado industrial: botellas en banda transportadora (genérico).', 'Abfüllanlage Flaschen Fließband, Getränkeabfüllung Fabrik', STOCK,
        ov=[ov_lower('AUGUST 2024', 'ABFÜLLER REFRESCO KLAGT', .2), big('68 MIO. $', 300, 190, 3.4, '#F3D9A4')], ed='2–3 tomas de la línea. Sonido: maquinaria + golpe grave en 3,4 s.')),
(658.9, lambda a, b: X(paper(a, b, 'DER VORWURF', kicker='REFRESCO GEGEN PRIME', items=[it(factory(600, 760, 1.0, sign='LINIE NUR FÜR PRIME'), .3, 'up'), icn('up', 1300, 560, .9, 1.4, '#1d1712')], flash=False))),
(664.3, lambda a, b: X(black(a, b, '', 'KISTEN • VERTRAGLICH ZUGESAGT', count=lambda lt: fmt(round(min(18.5, 18.5 * min(1, lt / 1.4)), 1)).replace('.', ',') + ' MIO.', items=[it(f'<g>' + ''.join(f'<rect x="{180 + i * 110}" y="{820 - (i % 3) * 40}" width="96" height="80" fill="#5b3a22" stroke="#D9A657" stroke-width="3"/>' for i in range(14)) + '</g>', .3, 'up')]))),
(670.4, lambda a, b: X(line(a, b, 'DANN BRACHEN DIE VERKÄUFE EIN', [.9, .8, .45, .25], ['VERTRAG', '', '', 'ABNAHME?'], col='#CE3859', marks=[(3, 'GEBROCHEN', 1.6)]))),
(675.5, lambda a, b: X(quote(a, b, 'Die einst heißen Verkäufe hätten sich deutlich abgekühlt – wegen nachlassender Begeisterung in den sozialen Medien.', 'Aus der Klage von Refresco', 'Klage, August 2024', col='#CE3859'))),
(686.0, R_('fussball_stadion_ball.mp4', 'Balón de fútbol en el césped / estadio (genérico, sin logos).', 'Fußball Rasen Ball Nahaufnahme, Stadion Fußball', STOCK,
        ov=[big('LEGT SICH MIT … AN', 270, 130, .2), stk('dem größten Fußballer seiner Generation', 1250, 860, 1.6)], ed='1–2 tomas en cámara lenta. Sonido: silbato.')),
(691.4, R_('messi_foto.jpg', 'Foto CC de Lionel Messi (evento público o partido, sin logos de patrocinador dominantes).', 'Lionel Messi Wikimedia Commons', WIKI + '. ' + NOCLIP,
        ov=[ov_lower('LIONEL MESSI', '2024: EIGENES SPORTGETRÄNK', .2), big('2024', 280, 160, .6, '#F3D9A4')], ed='Zoom lento. Agrega un recuadro dorado de "Nuevo rival". Sonido: whoosh.')),
(696.6, lambda a, b: X(grid(a, b, items=[it(live_screen(700, 560, .7, 'POST'), .1), lb(700, 810, '„KOMMT MIR BEKANNT VOR …“', 34, '#FFF4E6', .5), it(gloves(1380, 600, 1.0), 2.4, 'stamp'), lb(1380, 820, 'KAMPF? NUR EIN WITZ.', 40, '#F3D9A4', 6.6)], title='KSI & LOGAN PAUL'))),
(706.9, lambda a, b: X(stage(a, b, 'KLAGE GEGEN KLAGE', left=('MESSIS FIRMA', 'KLAGT', 'wettbewerbswidrig', '#2a7bff', .3), right=('PRIME', 'KLAGT ZURÜCK', 'Markenrecht', '#CE3859', 2.4), expr='smug'), ov_svg(f'<g transform="translate(960,330)"><path d="M-60,0 H60" stroke="#F3D9A4" stroke-width="10"/><path d="M40,-20 L60,0 L40,20 M-40,-20 L-60,0 L-40,20" stroke="#F3D9A4" stroke-width="10" fill="none"/></g>', 1.4))),
(713.7, lambda a, b: X(black(a, b, 'JUNI 2026', 'BEIDE VERFAHREN FALLEN GELASSEN', size=300), stk('2 Jahre Rechtsstreit', 1450, 880, 3.0, '#CE3859'))),
(718.1, lambda a, b: X(line(a, b, 'ZWEI JAHRE RECHTSSTREIT …', [.8, .65, .45, .3], ['2024', '', '', '2026'], col='#CE3859', marks=[(3, 'VERKÄUFE ↓', 1.4)]))),
(722.4, R_('gericht_saal_leer.mp4', 'Sala de tribunal vacía (genérica) con luz dramática.', 'Gerichtssaal leer, Courtroom empty', STOCK,
        ov=[big('NIE MEHR ALS EIN HYPE?', 280, 120, 2.4, '#F3D9A4'), stk('sagt der eigene Partner', 1400, 860, 3.6)], ed='Dolly hacia el estrado. Sonido: eco + golpe grave.')),
(730.5, lambda a, b: X(closeup(a, b, 'focus', neural=True, hud={'corner': ('EIN DETAIL, DAS VIELE NICHT WISSEN', .1)}))),
(733.9, lambda a, b: X(iso(a, b, 'WEM GEHÖRT PRIME?', [('CONGO BRANDS', 70, '#7A4FAE'), ('LOGAN & KSI', 30, '#E0622A')], card=('MEHRHEIT', 'KENTUCKY', 'Congo Brands'), unit=' %'), stk('Anteile zur Illustration', 330, 960, .4, '#cbb9a6', size=40))),
(742.4, lambda a, b: X(welt(a, b, hi=('USA',), pins=('Louisville',), title='CONGO BRANDS', sub='PRODUKTION & VERTRIEB • KENTUCKY', zoom=(2.6, 2.8, (.24, .33), (.24, .34))))),
(744.5, lambda a, b: X(stage(a, b, 'DIE BEIDEN YOUTUBER', 'MINDERHEITSEIGENTÜMER', mascot=False, extra=[it(live_screen(960, 560, .8, 'GESICHT'), .2)]), stk('das Gesicht – nicht die Firma', 1450, 860, 2.4))),
# =================================== KARMA (12:31–17:22) ===================================
(750.9, lambda a, b: X(black(a, b, 'HIER BEGINNT', 'DAS KARMA', size=300, flash=True))),
(752.7, lambda a, b: X(grid(a, b, items=bottles(250, 700, .7, 7, .1, .25), title='BIS DIE FLASCHEN ÜBERALL STEHEN'))),
(758.7, R_('palette_getraenke_lager.mp4', 'Almacén con palets llenos de bebidas / estantes de supermercado completamente llenos.', 'Lager Paletten Getränke, volles Regal Getränke Supermarkt', STOCK,
        ov=[ov_lower('SUPERMÄRKTE BESTELLEN', 'RIESIGE MENGEN', .2), big('DER ANSTURM BLEIBT AUS', 300, 110, 4.4, '#CE3859')], ed='2 tomas. Acelera el paneo. Sonido: eco vacío (sin gente).')),
(764.8, lambda a, b: X(stage(a, b, 'GESTERN … HEUTE …', left=('GESTERN', 'STATUS', 'Symbol', '#D9A657', .3), right=('HEUTE', 'NIEMAND', 'will es mehr', '#CE3859', 2.8), expr='neutral'))),
(772.6, lambda a, b: X(welt(a, b, hi=('GBR',), pins=('London',), title='GROSSBRITANNIEN', sub='DER ABSTURZ KOMMT AM SCHNELLSTEN', zoom=(2.0, 2.3, (.49, .28), (.49, .29)), extra=[icn('down', 1400, 620, 1.0, 1.4, '#CE3859')]), ov_svg(uk_flag(1650, 250, .6), .4))),
(778.4, R_('uk_supermarkt_regal_preisschild.mp4', 'Supermercado británico grande: pasillo con etiquetas de precio "reduced" (genérico).', 'UK Supermarkt reduziert, Tesco reduced sticker shelf', STOCK + ' / ' + WIKI,
        ov=[ov_lower('MÄRZ 2024', 'FOTOS AUS DER GRÖSSTEN BRITISCHEN KETTE', .2), big('31 PENCE', 520, 220, 6.9, '#F3D9A4')], ed='Zoom a etiqueta "reduced" justo en 6,9 s (cuando aparece 31 PENCE). Sonido: "record scratch".')),
(789.6, lambda a, b: X(stage(a, b, 'EIN JAHR VORHER', left=('2023', '15 £', 'Kiosk-Preis', '#D9A657', .2), right=('2024', '31 P', 'Supermarkt', '#CE3859', 1.2), expr='smug'), big('≈ 50×', 300, 140, 3.0, '#CE3859'))),
(795.5, lambda a, b: X(bars2(a, b, 'UK-VERKÄUFE • 1. QUARTAL', [('2023', 100, '#7A4FAE'), ('2024', 50, '#CE3859')], source='Vergleich zum Vorjahr', unit=' %'), stk('halbiert', 1500, 300, 2.6, '#CE3859'))),
(801.9, lambda a, b: X(paper(a, b, 'DIE BILANZ', kicker='PRIME UK • GESCHÄFTSJAHR 2024', items=[it(doc(960, 660, 1.0, 'BILANZ', 'Companies House'), .1, 'up')], flash=False))),
(810.2, lambda a, b: X(bars2(a, b, 'UMSATZ PRIME UK', [('2023', 112.2, '#7A4FAE'), ('2024', 32.8, '#CE3859')], source='öffentliche Bilanz', unit=' MIO. £'), big('-70 %', 880, 160, 5.6, '#CE3859'))),
(818.9, lambda a, b: X(bars2(a, b, 'NETTOGEWINN PRIME UK', [('2023', 3.7, '#7A4FAE'), ('2024', 0.31, '#CE3859')], source='öffentliche Bilanz', unit=' MIO. £'), big('-90 %', 880, 160, 5.0, '#CE3859'))),
(826.5, lambda a, b: X(quote(a, b, 'Die Phase des Hyperwachstums ist vorbei.', 'Prime UK – Jahresbericht', 'Companies House'), stk('strategische Überprüfung', 1450, 900, 3.4))),
(834.0, lambda a, b: X(welt(a, b, hi=('USA',), title='AUCH IN DEN USA', sub='1. HALBJAHR 2024', zoom=(1.9, 2.1, (.25, .35), (.25, .36)), extra=[it(tag(560, 640, '-40 %', '#CE3859', 90), 2.0, 'stamp')]), ov_svg(us_flag(1650, 250, .6), .4))),
(842.6, lambda a, b: X(line(a, b, 'WELTWEITER UMSATZ', [.2, .98, .55, .25], ['2022', '2023', '2024', '2025'], source='Schätzungen laut Medienberichten', col='#CE3859', marks=[(1, '1,2 MRD. $', .8), (3, '~300 MIO. $', 3.4)]))),
(849.6, lambda a, b: X(black(a, b, '-76 %', 'VOM HÖHEPUNKT', size=420, flash=True))),
(855.2, lambda a, b: X(iso(a, b, 'DREI VIERTEL VERSCHWUNDEN', [('PEAK', 100, '#7A4FAE'), ('2025', 24, '#CE3859')], card=('IN NUR', '2 JAHREN', 'drei Viertel weg'), unit=' %'))),
(859.1, lambda a, b: X(closeup(a, b, 'focus', hud={'corner': ('DIE ANTWORT DER MARKE?', .1)}))),
(860.7, R_('neue_flasche_ice_blau.jpg', 'Foto de producto PRIME ICE HYDRATION (botellas azul hielo) de prensa o tomada en Aldi Süd.', 'Prime Ice Hydration Flasche, Prime Ice Aldi Süd', PRESS + ' / grabación propia',
        ov=[big('NEUE PRODUKTE', 250, 150, .2, '#8fd3ff'), ov_lower('ANFANG 2025', 'PRIME ICE HYDRATION', 1.2), stk('auch bei Aldi Süd', 1450, 300, 8.6)], ed='Ken Burns lento + partículas de hielo/escarcha. Sonido: "frost" cristalino.')),
(872.3, lambda a, b: X(grid(a, b, items=[it(bottle(700, 640, .9, 'eis', ice=True), .1), icn('question', 1300, 560, 1.0, .8)], title='LÖST EINE NEUE SORTE DAS PROBLEM?'), stk('blau & kalt reicht nicht', 1450, 900, 5.6, '#CE3859'))),
(881.9, lambda a, b: X(black(a, b, 'DIE GERICHTE', 'LASSEN NICHT LOCKER', size=300, flash=True, items=[icn('law', 960, 840, .8, .3)]))),
(883.5, lambda a, b: X(welt(a, b, hi=('USA',), pins=('Louisville',), title='JULI 2026 • KENTUCKY', sub='BUNDESRICHTER: AUCH PRIVATE GERÄTE DURCHSUCHEN', zoom=(2.6, 2.8, (.24, .33), (.24, .34)), extra=[icn('search', 1500, 620, .9, 3.0)]))),
(886.8, R_('smartphone_nachrichten_nahaufnahme.mp4', 'Primer plano de un smartphone con mensajes de chat borrosos (sin texto legible).', 'Smartphone Nachrichten Nahaufnahme, Handy Chat verschwommen', STOCK,
        ov=[big('BIS IN DIE HANDYS', 280, 150, 3.2, '#F3D9A4'), stk('heißt nicht: schuldig', 1400, 860, 7.0, '#cbb9a6')], ed='2 tomas. Agrega una lupa animada que recorre la pantalla del celular. Sonido: clics/scroll.')),
(905.7, R_('podcast_studio_mikrofon.mp4', 'Estudio de podcast: micrófonos, luz ON AIR, auriculares (genérico, sin podcast real).', 'Podcast Studio Mikrofon On Air, Podcast Aufnahme Studio', STOCK,
        ov=[ov_lower('SEPTEMBER 2026', 'GROSSER US-PODCAST', .2), big('ER GIBT EINEN FEHLER ZU', 300, 110, 4.4, '#F3D9A4')], ed='2 tomas (luz ON AIR + micrófono). Sonido: "ding" de grabación.')),
(912.9, lambda a, b: X(line(a, b, 'AM HÖHEPUNKT VERKAUFEN?', [.3, .98, .55, .25], ['', 'PEAK', '', 'HEUTE'], col='#D9A657', marks=[(1, 'HIER!', 1.0)]), stk('hätte er verkaufen sollen', 1450, 900, 2.0))),
(918.1, lambda a, b: X(black(a, b, '', 'DEAL-BEWERTUNG DAMALS', count=lambda lt: str(int(min(500, 500 * min(1, lt / 1.4)))) + ' MIO. $', items=[it(money_bag(330, 860, .8, '$'), .3), it(money_bag(1590, 860, .8, '$'), .5)]))),
(923.6, lambda a, b: X(black(a, b, 'NICHT GETAN.', '', size=330, flash=True))),
(925.2, lambda a, b: X(stage(a, b, '„MASSIV, MASSIV, MASSIV“', left=('KOSTEN', '100 MIO. $+', 'laut ihm selbst', '#CE3859', 2.4)), ov_icon('bang', 1500, 560, 1.0, 240))),
(932.3, lambda a, b: X(closeup(a, b, 'focus', neural=True, hud={'corner': ('DAS SAGT EIGENTLICH ALLES', .1)}))),
(934.0, lambda a, b: X(paper(a, b, 'SEIN GRÖSSTER FEHLER?', items=[lb(960, 460, 'KOFFEIN FÜR KINDER', 54, '#7a6a55', .3), lb(960, 560, 'DER GESCHMACK', 54, '#7a6a55', 1.0), lb(960, 660, 'DIE KLAGEN', 54, '#7a6a55', 1.6),
                                                                    it('<path d="M600,440 H1320 M680,540 H1240 M740,640 H1180" stroke="#CE3859" stroke-width="10"/>', 2.6, 'wipe'), lb(960, 820, 'NICHT RECHTZEITIG KASSE GEMACHT', 58, '#1d1712', 6.6)], flash=False))),
(944.1, lambda a, b: X(black(a, b, 'DER SATZ', 'DEN ICH DIR VERSPROCHEN HABE', size=330, flash=True))),
(947.5, R_('podcast_studio_zwei.mp4', 'Otra toma de estudio de podcast (micrófono en primer plano, luces cálidas).', 'Podcast Mikrofon Nahaufnahme warm, Studio Mikrofon', STOCK,
        ov=[ov_lower('IM SELBEN GESPRÄCH', 'WARUM PRIME ES SO SCHWER HAT', .2)], ed='1 toma lenta. Sonido: ambiente de estudio.')),
(952.0, lambda a, b: X(quote(a, b, 'Es sei in den sozialen Medien einfach cool geworden, Prime zu hassen.', 'Logan Paul, Podcast, September 2026', '', col='#CE3859'))),
(956.2, lambda a, b: X(stage(a, b, 'DAS OPFER EINER LAUNE?', 'IM INTERNET', expr='neutral', extra=[it(icon_line('bubble', 330, 560, .9), .3), it(icon_line('bubble', 1590, 560, .9), .5)]), ov_icon('q', 960, 360, 1.4, 200))),
(964.2, lambda a, b: X(black(a, b, 'SO FUNKTIONIERT', 'KARMA NICHT', size=230, flash=True))),
(966.1, lambda a, b: X(grid(a, b, items=[it(pill(960, 380, 'STATUSSYMBOL VERKAUFT', '#D9A657', 44), .3), lb(960, 520, '↓', 90, '#F3D9A4', 1.6), it(pill(960, 660, 'NUR EIN SÜSSES GETRÄNK', '#CE3859', 44), 2.6)], title='WARUM SICH DIE LEUTE ABWENDEN'))),
(977.5, lambda a, b: X(figs(a, b, [(760, 900, 1.25, '#3a2f4a', {'face': 'neutral'}), (1160, 900, 1.25, '#4a2f38', {'face': 'neutral', 'flip': True})], title='ELTERN IN SORGE', bg='stage',
                          extra=[it(can(960, 560, .45, '#e3264f', 'ENERGY', 200), .4), icn('warn', 960, 300, .6, 1.0, '#E0622A')]))),
(982.7, lambda a, b: X(paper(a, b, 'DIE KNAPPHEIT', items=[lb(760, 600, 'ECHT', 90, '#7a6a55', .3), it('<path d="M640,560 L880,640" stroke="#CE3859" stroke-width="12"/>', 1.4, 'wipe')], stamp=('GEPLANT', 1260, 640, 2.6), flash=False))),
(987.3, lambda a, b: X(black(a, b, 'VOM INTERNET GEBAUT.', 'VOM INTERNET GENOMMEN.', size=180, flash=True, items=[icn('up', 560, 820, .8, .3, '#54D999'), icn('down', 1360, 820, .8, 2.6, '#CE3859')]))),
(995.4, lambda a, b: X(closeup(a, b, 'neutral', hud={'corner': ('NICHT VERGESSEN', .1)}))),
(997.4, R_('kinder_schulhof_taschengeld.mp4', 'Manos de niño contando monedas / alcancía, y niños en patio escolar de espaldas.', 'Kind zählt Taschengeld Münzen, Kinder Schulhof von hinten', STOCK,
        ov=[big('BEZAHLT VON KINDERN', 280, 130, .3, '#F3D9A4'), stk('Taschengeld', 1450, 840, 5.4), ov_icon('warn', 330, 820, 9.0, 180)], ed='3 tomas lentas (monedas → alcancía → patio). Música más baja aquí. Sonido: monedas.')),
(1012.3, lambda a, b: X(grid(a, b, items=[it(can(500, 640, .9, '#e3264f', 'ENERGY', 200), .1), lb(860, 640, '=', 120, '#FFF4E6', .5), it(cup(1200, 640, 1.1), .8), it(cup(1520, 640, 1.1), 1.0)], title='WUSSTEN DIE ELTERN DAS?'))),
(1018.9, lambda a, b: X(paper(a, b, 'VERANTWORTUNG', kicker='WER AUF DEM VERTRAUEN VON KINDERN BAUT', items=[icn('scale', 960, 560, 1.1, .3, '#1d1712')], stamp=('IGNORIERT', 960, 800, 4.8), flash=False))),
(1026.9, lambda a, b: X(closeup(a, b, 'focus', neural=True, hud={'corner': ('ERINNERST DU DICH AN DEN TRAUM?', .1)}))),
(1029.9, lambda a, b: X(stage(a, b, 'DER TRAUM', left=('KONZERN', 'KAUFT', '', '#D9A657', .2), right=('LOGAN PAUL', 'MILLIARDÄR', '', '#D9A657', .8), expr='smug'))),
(1034.1, lambda a, b: X(black(a, b, 'GEPLATZT.', 'KEIN GETRÄNKERIESE HAT ZUGESCHLAGEN', size=330, flash=True))),
(1037.4, lambda a, b: X(stage(a, b, 'STATTDESSEN: EIN PODCAST', 'UND DIE RECHNUNG DES VERPASSTEN', mascot=False, extra=[it(live_screen(700, 560, .7, 'PODCAST'), .2), it(money_bag(1400, 720, .8, '$'), 1.4), icn('down', 1400, 420, .7, 2.6, '#CE3859')]))),
(1042.6, lambda a, b: X(black(a, b, 'FAIRERWEISE', '', size=300))),
(1044.3, R_('prime_flaschen_regal_heute.mp4', 'Botellas PRIME en estante actual (foto o video propio en súper/estación de servicio).', 'Prime Hydration Regal 2026, Prime Flaschen Supermarkt', 'grabación propia / ' + PRESS,
        ov=[big('PRIME GIBT ES NOCH', 260, 140, .2), stk('neue Sorten', 1450, 560, 1.4), stk('Sportpartner', 400, 840, 4.0, '#54D999')], ed='Paneo por el estante + 1 toma de una botella nueva. Sonido: whoosh suave.')),
(1050.3, lambda a, b: X(stage(a, b, 'DAS ZIEL LAUT LOGAN PAUL', left=('GESCHÄFT', 'STABIL', 'stabilisieren', '#1F9E6E', .3), right=('KUNDEN', 'VERTRAUEN', 'zurückgewinnen', '#1F9E6E', 2.4), expr='neutral'))),
(1057.2, R_('getraenkefabrik_mitarbeiter.mp4', 'Trabajadores en planta de bebidas o almacén (cascos, chalecos), trabajando.', 'Mitarbeiter Getränkefabrik, Lagerarbeiter Logistik Getränke', STOCK,
        ov=[ov_lower('AUCH DAS GEHÖRT DAZU', 'MENSCHEN IN PRODUKTION & VERTRIEB', .3)], ed='2 tomas humanas, sin dramatizar. Sonido: ambiente de fábrica suave.')),
(1061.6, lambda a, b: X(closeup(a, b, 'focus', neural=True, hud={'corner': ('DIE FRAGE FÜR DIE NÄCHSTEN JAHRE', .1)}))),
(1064.7, lambda a, b: X(paper(a, b, 'KANN PRIME EIN NORMALES GETRÄNK WERDEN?', items=[lb(960, 560, 'gekauft, weil es schmeckt?', 60, '#5a4a3a', .6), lb(960, 720, 'Und die nächste Influencer-Marke?', 54, '#7a2a1e', 7.0)], flash=False))),
(1078.1, R_('influencer_drinks_regal_deutschland.mp4', 'Estante alemán con bebidas energéticas y limonadas de influencers (varias marcas, sin enfocar una).', 'Influencer Energy Drink Regal Deutschland, Limonade Regal Supermarkt', STOCK + ' / grabación propia',
        ov=[ov_lower('DIE LISTE IST LANG', 'AUCH IN DEUTSCHLAND', .2), big('VERBRAUCHERSCHÜTZER WARNEN', 300, 100, 5.8, '#CE3859')], ed='Paneo lento. Agrega un triángulo de advertencia que late. Sonido: alerta suave.')),
(1087.0, lambda a, b: X(stage(a, b, 'JETZT DU', 'HAST DU PRIME PROBIERT?', expr='smug', extra=[it(bottle(330, 640, .6, 'rot'), .2), it(coin_stack(1590, 760, 5, 1.0), .6)]), btn('com', .6), stk('Wie viel hast du bezahlt?', 1450, 420, 1.4))),
(1091.0, R_('handy_kommentar_schreiben.mp4', 'Primer plano de manos escribiendo un comentario en el celular.', 'Handy tippen Kommentar Nahaufnahme, Smartphone schreiben Hände', STOCK,
        ov=[btn('com', .3), stk('Würdest du es heute kaufen?', 1420, 260, 1.0)], ed='1 toma. Sonido: teclas de celular.')),
(1102.5, lambda a, b: X(stage(a, b, 'NÄCHSTES VIDEO', 'EINE SPORTMARKE, DIE JEDES KIND KENNT', mascot=False, extra=[it(f'<g transform="translate(960,640) scale(2.4) translate(-960,-560)">' + SHOE(960, 560) + '</g>', .3), icn('question', 1500, 420, .9, 1.2)]),
                           btn('sub', .4))),
(1118.3, R_('schulhof_leer_herbst.mp4', 'Patio escolar en otoño, más vacío y tranquilo que al inicio (mismo tipo de toma, contraste).', 'Schulhof leer Herbst, Schulhof ruhig Laub', STOCK,
        ov=[ov_lower('AM ENDE', 'WIEDER EIN SCHULHOF', .2), stk('niemand dreht sich um', 1420, 840, 5.0)], ed='Mismo encuadre que la primera toma del video (para cerrar el círculo), pero más vacío. Cámara lenta. Sonido: viento y hojas.')),
(1127.4, lambda a, b: X(paper(a, b, 'KEINE TROPHÄE MEHR', items=[it(bottle(700, 700, .8, 'blau'), .1), it(tag(1240, 620, 'SONDERANGEBOT', '#CE3859', 48), 1.6, 'stamp')], flash=False))),
(1133.6, lambda a, b: X(paper(a, b, 'DAS GRÖSSTE GETRÄNK DER WELT', kicker='PRIME HAT EINMAL VERSPROCHEN', items=[it(bottle(960, 720, .9, 'gelb'), .1)], stamp=('VERDUNSTET.', 1330, 860, 6.2), flash=False))),
(1143.0, lambda a, b: X(black(a, b, 'SELBST SCHULD', 'KEIN UNTERNEHMEN FÄLLT ZUFÄLLIG', size=300, flash=True))),
]

# ---- Huecos adicionales para llegar a 60/40 (mitad final de planos largos) ----
SH += [
(64.5, R_('kinder_selfie_flasche.mp4', 'Adolescentes (de espaldas o sin cara clara) grabándose con el celular y una botella de colores.', 'Teenager Selfie Video Handy Getränk, Jugendliche filmen sich Smartphone', STOCK,
        ov=[big('FÜR DIE KAMERA', 260, 150, .2, '#F3D9A4'), stk('nicht für den Durst', 1420, 840, 1.2), ov_icon('eye', 300, 820, .6, 180)], ed='2 tomas vertical/horizontal. Agrega marco de cámara de celular (REC ●) y corazones que suben. Sonido: obturador + "pop".')),
(165.0, R_('werbeplakat_stadt.mp4', 'Cartel publicitario gigante / pantalla LED de publicidad en una ciudad (contenido genérico o desenfocado).', 'Werbeplakat Stadt LED Bildschirm, Billboard Werbung Innenstadt', STOCK,
        ov=[big('MARKETING', 260, 170, .2), stk('mehr Show als Inhalt', 1420, 840, 1.4), ov_icon('bang', 1650, 300, 2.4, 160)], ed='Tilt-up hacia el cartel. Agrega un sticker "BIG PROMISES" o flechas apuntando al cartel. Sonido: whoosh + brillo.')),
(249.0, R_('schulhof_tausch_haende.mp4', 'Manos intercambiando dinero/billete por una botella (sin caras), en exterior tipo patio.', 'Hände Geld Tausch Flasche, Geld übergeben Hände Nahaufnahme', STOCK,
        ov=[big('SCHWARZMARKT', 270, 170, .2, '#CE3859'), stk('mit Aufschlag', 1420, 840, 1.4), ov_icon('warn', 300, 820, 2.2, 170)], ed='Cámara lenta en el intercambio. Agrega símbolo "£ +" que sube. Sonido: monedas + golpe grave.')),
(297.5, R_('konzern_zentrale_glas.mp4', 'Rascacielos corporativo de cristal (sede genérica, sin logo), toma desde abajo.', 'Konzernzentrale Glasfassade, Bürogebäude Wolkenkratzer von unten', STOCK,
        ov=[ov_lower('DER PLAN', 'EIN GETRÄNKERIESE KAUFT PRIME', .2), big('$$$', 300, 170, 1.6, '#54D999')], ed='Tilt-up lento. Agrega símbolos de dólar que caen suavemente. Sonido: caja registradora.')),
(326.5, R_('wasser_einschenken.mp4', 'Agua vertiéndose en un vaso / botella de agua simple, fondo limpio.', 'Wasser einschenken Glas Zeitlupe, Wasser Flasche Nahaufnahme', STOCK,
        ov=[big('HAUPTSÄCHLICH WASSER', 270, 120, .2, '#8fd3ff'), stk('für 3,49 €', 1420, 840, 1.0, '#CE3859')], ed='Cámara lenta. Agrega una etiqueta de precio que cae. Sonido: agua + "ding".')),
(404.0, R_('kaffee_tassen_eingiessen.mp4', 'Dos tazas de café llenándose (barra de café), vapor.', 'Kaffee eingießen zwei Tassen, Filterkaffee Tasse Dampf', STOCK,
        ov=[big('2+ TASSEN', 270, 170, .2, '#F3D9A4'), stk('in einer Dose', 1420, 840, 1.0, '#CE3859')], ed='Split-screen lado a lado: taza 1 / taza 2 al ritmo. Sonido: café vertiéndose.')),
(471.5, R_('wien_strasse_supermarkt.mp4', 'Calle de Viena o supermercado austriaco (Billa/Spar exterior genérico).', 'Wien Straße Supermarkt, Österreich Supermarkt außen', STOCK,
        ov=[ov_lower('ÖSTERREICH', 'VERBRAUCHERSCHÜTZER WARNEN', .2), ov_svg(flag_h(1650, 250, .6, AT_FLAG), .4)], ed='1 toma con paneo. Agrega triángulo de advertencia pulsando. Sonido: alerta suave.')),
(492.0, R_('gaming_setup_rgb.mp4', 'Setup de gamer con luces RGB, teclado y latas de energética sobre el escritorio (sin marcas visibles).', 'Gaming Setup RGB Energy Drink Dose, Gamer Schreibtisch Dose', STOCK,
        ov=[big('160 MG', 280, 200, .4, '#CE3859'), stk('pro Dose', 1420, 840, 1.0)], ed='Dolly lento por el escritorio. Agrega brillo neón en la lata. Sonido: clics de teclado + golpe.')),
(538.5, R_('eltern_lesen_etikett.mp4', 'Madre/padre leyendo la etiqueta de una botella en el súper, gesto de duda.', 'Mutter liest Etikett Supermarkt, Eltern lesen Zutaten Flasche', STOCK,
        ov=[big('VERTRAUEN WEG', 270, 160, 1.0, '#CE3859'), stk('auch ohne Koffein', 1420, 840, 2.0)], ed='Zoom lento a la cara de duda (o a la etiqueta). Sonido: "hmm" ambiental / golpe suave.')),
(550.5, R_('daumen_handy_tippen.mp4', 'Pulgar tocando la pantalla de un celular (interfaz desenfocada).', 'Daumen tippt Handy Bildschirm, Smartphone Hand Nahaufnahme', STOCK,
        ov=[btn('sub', .2), stk('jede Woche eine Marke', 1420, 300, .8)], ed='1 toma. El botón ya viene en el overlay. Sonido: clic + "ding".')),
(585.0, R_('etikett_zutatenliste.jpg', 'Macro de la lista de ingredientes de una botella deportiva (cualquier bebida isotónica).', 'Zutatenliste Etikett Nahaufnahme, Inhaltsstoffe Flasche', 'grabación propia',
        ov=[big('ZUTATEN', 260, 160, .2), ov_icon('search', 1650, 760, .8, 200)], ed='Paneo macro por el texto. Agrega una lupa que recorre. Sonido: "scan".')),
(614.6, R_('teenager_schauen_stream.mp4', 'Adolescentes en el sofá mirando una pantalla/tablet y riéndose (sin contenido legible).', 'Teenager schauen Video Tablet Sofa lachen, Jugendliche Stream schauen', STOCK,
        ov=[big('VERTRAUEN', 260, 160, .2, '#54D999'), stk('mehr als Werbung', 1420, 840, 1.0)], ed='2 tomas. Emojis de risa que suben. Sonido: risas suaves.')),
(681.0, R_('handy_feed_scrollen.mp4', 'Dedo haciendo scroll en un feed de redes en el celular (contenido desenfocado).', 'Handy scrollen Feed Nahaufnahme, Social Media scrollen Daumen', STOCK,
        ov=[big('BEGEISTERUNG ↓', 270, 150, .3, '#CE3859'), stk('soziale Medien', 1420, 840, 1.0)], ed='Scroll acelerado que se frena. Agrega flecha roja hacia abajo. Sonido: scroll + golpe grave.')),
(701.5, R_('boxhandschuhe_haengen.mp4', 'Guantes de box colgando en un gimnasio (genérico).', 'Boxhandschuhe hängen Gym, Boxhandschuhe Nahaufnahme', STOCK,
        ov=[big('NUR EIN WITZ?', 270, 160, .3, '#F3D9A4'), stk('Kampf gegen Messi', 1420, 840, 1.4)], ed='1–2 tomas. Golpe de cámara (shake) en el corte. Sonido: campana de box + risa corta.')),
(738.1, R_('louisville_kentucky_skyline.mp4', 'Skyline de Louisville, Kentucky (aérea o desde el río).', 'Louisville Kentucky Skyline Drohne, Louisville city', STOCK,
        ov=[ov_lower('KENTUCKY • USA', 'CONGO BRANDS', .2), ov_svg(us_flag(1650, 250, .6), .4), stk('die eigentlichen Besitzer', 1420, 840, 2.0)], ed='Toma aérea lenta. Sonido: viento/ciudad.')),
(755.5, R_('getraenke_regale_ueberall.mp4', 'Varios estantes y refrigeradores de tiendas distintas llenos de bebidas (montaje).', 'Getränkeregal voll Supermarkt, Kühlregal Getränke Tankstelle', STOCK,
        ov=[big('ÜBERALL', 270, 180, .2, '#F3D9A4')], ed='Montaje de 3 tomas de 1 s (súper, gasolinera, kiosco). Sonido: 3 golpes rítmicos.')),
(768.5, R_('kunden_gehen_vorbei.mp4', 'Clientes pasando de largo frente a un estante de bebidas sin tomar nada.', 'Kunden gehen am Regal vorbei, Supermarkt Kunden Gang', STOCK,
        ov=[big('NIEMAND GREIFT ZU', 270, 140, .3, '#CE3859'), stk('nur noch bunt', 1420, 840, 1.6)], ed='Timelapse de gente pasando. Agrega flecha que se desvanece. Sonido: viento/eco.')),
(805.5, R_('dokumente_bilanz_buero.mp4', 'Documentos financieros, calculadora, gráficos impresos sobre un escritorio.', 'Bilanz Dokumente Schreibtisch, Finanzbericht Papier Taschenrechner', STOCK,
        ov=[ov_lower('PRIME UK', 'JAHRESABSCHLUSS 2024', .2), stk('öffentlich einsehbar', 1420, 840, 1.6)], ed='Paneo lento sobre los documentos. Agrega subrayado rojo animado. Sonido: papel + golpe.')),
(830.0, R_('leerer_besprechungsraum.mp4', 'Sala de juntas vacía con luz fría (genérica).', 'leerer Besprechungsraum, Konferenzraum leer', STOCK,
        ov=[big('ÜBERPRÜFUNG', 270, 160, .3), stk('strategisch …', 1420, 840, 1.4)], ed='Dolly lento hacia la mesa. Sonido: zumbido de oficina.')),
(837.5, R_('us_supermarkt_kunden.mp4', 'Supermercado de EE. UU. con carritos y clientes (genérico).', 'American supermarket shoppers cart, US grocery store aisle', STOCK,
        ov=[big('-40 %', 280, 200, 1.0, '#CE3859'), ov_svg(us_flag(1650, 250, .6), .3)], ed='2 tomas. Flecha roja que cae. Sonido: golpe grave.')),
(876.5, R_('kunde_nimmt_anderes_getraenk.mp4', 'Persona frente a un refrigerador que toma otra bebida (agua, genérica) y se va.', 'Kunde wählt Getränk Kühlschrank, Mann nimmt Wasser aus Kühlregal', STOCK,
        ov=[big('EINMAL ENTTÄUSCHT', 270, 140, .3, '#CE3859'), stk('greift nicht wieder zu', 1420, 840, 2.0)], ed='Cámara lenta en la decisión. Sonido: puerta de refrigerador + golpe suave.')),
(959.0, R_('handy_hasskommentare.mp4', 'Persona leyendo el celular de noche, cara iluminada por la pantalla (sin texto legible).', 'Person liest Handy nachts, Gesicht Handy Licht', STOCK,
        ov=[big('„COOL, PRIME ZU HASSEN“', 270, 100, .3, '#F3D9A4'), ov_icon('q', 1650, 760, 1.6, 200)], ed='Zoom lento a la cara. Notificaciones que aparecen. Sonido: vibraciones.')),
(971.5, R_('eltern_dose_etikett_sorge.mp4', 'Padre o madre sosteniendo una lata de colores y leyendo, preocupado; niño al fondo (de espaldas).', 'Vater liest Dose Etikett besorgt, Eltern Energy Drink Kind', STOCK,
        ov=[big('ENTTÄUSCHT', 270, 170, .3, '#CE3859'), stk('nicht „uncool“', 1420, 840, 2.4)], ed='2 tomas. Círculo rojo dibujado sobre la lata. Sonido: golpe grave.')),
(1015.5, R_('dosen_und_kaffee.mp4', 'Lata de colores junto a dos tazas de café sobre una mesa de cocina.', 'Energy Drink Dose Kaffeetasse Tisch, Dose und Kaffee', 'grabación propia / ' + STOCK,
        ov=[big('= 2+ TASSEN', 270, 160, .3, '#F3D9A4')], ed='Toma fija con zoom lento. Sonido: golpe suave.')),
(1053.5, R_('buero_team_meeting.mp4', 'Equipo en reunión de oficina (de espaldas/desenfocados), ambiente serio.', 'Team Meeting Büro, Besprechung Mitarbeiter Whiteboard', STOCK,
        ov=[big('VERTRAUEN ZURÜCK?', 270, 140, .3, '#54D999')], ed='1 toma. Sonido: ambiente de oficina.')),
(1071.0, R_('kunde_waehlt_wasser.mp4', 'Cliente en pasillo de bebidas que duda entre botellas y elige una normal.', 'Kunde wählt Getränk Regal, Frau Supermarkt Getränk wählen', STOCK,
        ov=[big('WEIL ES SCHMECKT?', 270, 150, .3, '#F3D9A4'), stk('nicht wegen des Hypes', 1420, 840, 2.4)], ed='2 tomas. Signo de interrogación animado. Sonido: "hmm"/golpe suave.')),
(1110.5, R_('laufschuhe_tartanbahn.mp4', 'Tenis de correr en pista de atletismo / persona atándose las agujetas. SIN logos visibles de marcas.', 'Laufschuhe Tartanbahn, Schuhe binden Sport Nahaufnahme', STOCK,
        ov=[big('NÄCHSTES VIDEO', 260, 140, .2, '#F3D9A4'), stk('jedes Kind kennt sie', 1420, 840, 1.6), ov_icon('q', 1650, 300, 2.6, 160)], ed='IMPORTANTE: logo tapado/desenfocado. 2–3 tomas rápidas. Sonido: pisadas + whoosh.')),
(1130.0, R_('sonderangebot_korb.mp4', 'Canasta o cajón de ofertas con botellas rebajadas (etiquetas amarillas).', 'Sonderangebot Korb Getränke, Wühlkorb reduziert', STOCK,
        ov=[stk('SONDERANGEBOT', 1420, 300, .4, '#CE3859')], ed='Zoom lento hacia la canasta. Sonido: viento.')),
]

SH += [
(131.8, R_('geld_zaehlen_haende.mp4', 'Manos contando billetes (dólares) sobre una mesa.', 'Geld zählen Hände Dollar, Banknoten zählen Nahaufnahme', STOCK,
        ov=[big('AUFMERKSAMKEIT = GELD', 270, 110, .1, '#54D999')], ed='Toma rápida, cámara lenta al final. Sonido: billetes + caja registradora.')),
(1039.5, R_('podcast_mikrofon_dunkel.mp4', 'Micrófono de podcast en penumbra, luz roja ON AIR.', 'Podcast Mikrofon dunkel On Air, Mikrofon Studio Nahaufnahme', STOCK,
        ov=[big('VERPASST', 270, 170, .3, '#CE3859'), stk('100 Mio. $+', 1420, 840, 1.0)], ed='1 toma lenta. Sonido: golpe grave.')),
(591.5, R_('isogetraenk_billig_regal.mp4', 'Bebidas isotónicas baratas de marca propia en estante con precio bajo.', 'Iso Getränk Eigenmarke Regal Preis, günstiges Sportgetränk Supermarkt', STOCK + ' / grabación propia',
        ov=[stk('nichts Besonderes', 1420, 300, .3)], ed='1 toma. Sonido: whoosh corto.')),
]

KARMA_T = (68.7, 750.9, 964.2)
SECTIONS = [(0.0, 173.2, 'INTRO'), (173.2, 373.9, 'FEHLER 1'), (373.9, 558.5, 'FEHLER 2'), (558.5, 750.9, 'FEHLER 3'), (750.9, 1042.6, 'KARMA'), (1042.6, END, 'FAZIT')]
def build(mg_on=True):
    SH.sort(key=lambda e: e[0])
    shots = []
    for i, (t0, fn) in enumerate(SH):
        t1 = SH[i + 1][0] if i + 1 < len(SH) else END
        shots.append(fn(t0, t1))
    if mg_on:
        import mg, json
        mg.CHIPS[0] = True
        W = json.load(open('/home/claude/de/prime/words_fix.json'))
        mg.apply(shots, W, hook_end=END + 1)
        mg.enrich_real(shots, W)
        mg.brand(shots, SECTIONS, end_hide=1143.0)
    return shots

if __name__ == '__main__':
    sh = build(mg_on=False)
    real_t = sum(s.t1 - s.t0 for s in sh if getattr(s, 'real', None))
    print(len(sh), 'planos ·', sum(1 for s in sh if getattr(s, 'real', None)), 'huecos ·', round(real_t), 's reales =', round(100 * real_t / END, 1), '%')
    first = [s for s in sh if s.t0 < 480]; print('primeros 8 min:', len(first), 'planos; media', round(480 / len(first), 2), 's')

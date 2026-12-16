# Guion de planos — Selbst Schuld · Toblerone (16-dic-2026) · narración 19:22
# Cada entrada: (inicio en segundos, fábrica). El fin es el inicio de la siguiente.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'motor'))
from scenes_de import *

END = 1162.2
def R_(num, fname, desc, search, ref, prio='imprescindible', ov=()):
    return lambda a, b: real(a, b, num, fname, desc, search, ref, prio, ov=list(ov))

STOCK = 'Bancos con licencia: Pexels / Pixabay / Storyblocks / Envato'
MDLZ = 'Kit de prensa: Mondelēz newsroom (mondelezinternational.com/news) y toblerone.com'
WIKI = 'Wikimedia Commons (verificar licencia CC/dominio público)'

def gaps_bar(x=560, y=640, s=1.1, t=.2): return (tob(x, y, s, gaps=True), t, 'pop')
def full_bar(x=560, y=640, s=1.1, t=.2, **k): return (tob(x, y, s, **k), t, 'pop')
def lbl(x, y, txt, size=44, col='#FFF4E6', t=.5):
    dark = col.lower() in ('#1d1712', '#7a6a55', '#7a2a1e', '#5a4a3a')
    st = '' if dark else ' stroke="#0E0B09" stroke-width="8" paint-order="stroke"'
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="{size}" fill="{col}"{st}>{txt}</text>', t, 'pop')
def chain(names, y=560, t0=.3, dt=.6):
    out = []; n = len(names); w = 1600 / n
    for i, nm in enumerate(names):
        x = 160 + i * w
        col = '#CE3859' if i == n - 1 else '#D9A657'
        out.append((f'<g><rect x="{x}" y="{y-70}" width="{w-80}" height="140" rx="18" fill="#120e16" stroke="{col}" stroke-width="5" filter="url(#glow2)"/>'
                    f'<text x="{x+(w-80)/2}" y="{y+16}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="{40 if len(nm)<12 else 32}" fill="#FFF4E6">{nm}</text>'
                    + (f'<path d="M{x+w-74},{y} h60" stroke="#D9A657" stroke-width="6"/><path d="M{x+w-24},{y-14} l12,14 l-12,14" stroke="#D9A657" stroke-width="6" fill="none"/>' if i < n - 1 else '') + '</g>', t0 + i * dt, 'pop'))
    return out
def rack(x, y):
    return ''.join(f'<path d="M{x+i*70},{y} v-110 a30,30 0 0 1 60,0 v110" stroke="#c9c2d6" stroke-width="12" fill="none"/>' for i in range(4))
def shelf(x, y):
    return f'<g><rect x="{x}" y="{y-200}" width="260" height="200" fill="none" stroke="#c9a36a" stroke-width="10"/><path d="M{x},{y-100} h260" stroke="#c9a36a" stroke-width="10"/>' + ''.join(f'<rect x="{x+14+i*34}" y="{y-190}" width="24" height="80" fill="{c}"/>' for i, c in enumerate(['#CE3859', '#D9A657', '#7A4FAE', '#1F9E6E', '#E0622A', '#C05F9A', '#D9A657'])) + '</g>'
def spikes(x, y):
    return f'<g><rect x="{x}" y="{y}" width="360" height="24" fill="#555"/>' + ''.join(f'<path d="M{x+10+i*36},{y} l16,-46 l16,46z" fill="#c9c2d6"/>' for i in range(10)) + '</g>'
def icepop(x, y, s=1, op=1):
    return f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><path d="M-40,-120 L40,-120 L0,0Z" fill="#8a4a22"/><path d="M-40,-120 L40,-120 L30,-100 L-30,-100Z" fill="#E8B83A"/><rect x="-5" y="0" width="10" height="60" fill="#e8d2a6"/></g>'
def car(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})" filter="url(#glow2)"><path d="M-260,40 Q-250,-20 -160,-40 Q-80,-110 40,-110 Q150,-100 230,-30 Q270,-20 270,40 Z" fill="#1a1420" stroke="#D9A657" stroke-width="6"/>'
            f'<circle cx="-150" cy="46" r="46" fill="#0E0B09" stroke="#D9A657" stroke-width="6"/><circle cx="160" cy="46" r="46" fill="#0E0B09" stroke="#D9A657" stroke-width="6"/></g>')

SH = [
# ===================== GANCHO (0:00–1:06) =====================
(0.0, R_(1, '01_toblerone_in_der_hand.mp4', 'Primer plano: una mano toma una Toblerone de un estante y gira la caja para mirar el frente.', 'Toblerone Hand Nahaufnahme, Schokolade Packung drehen', MDLZ + ' / ' + STOCK,
        ov=[ov_sticker('Schau genau hin …', 1480, 860, .8)])),
(3.7, lambda a, b: tob_scene(a, b, 'ETWAS FEHLT', [full_bar(400, 640, 1.4, mount=None)], bg='grid', flash=True)),
(4.9, lambda a, b: black(a, b, '50 JAHRE', 'DAS MATTERHORN AUF DER PACKUNG', items=[(mountain(1560, 900, .9), .4, 'pop')])),
(10.0, lambda a, b: tob_scene(a, b, 'HEUTE: WEG', [full_bar(400, 640, 1.4, mount='fake'), lbl(1500, 520, '?', 140, '#CE3859', .4)], bg='stage')),
(11.5, lambda a, b: paper(a, b, 'GESETZLICH VERBOTEN', items=[(icon_line('law', 960, 600, 1.6, '#1d1712'), .3, 'pop')], stamp=('VERBOTEN', 1300, 760, 1.4), flash=False)),
(16.8, lambda a, b: closeup(a, b, 'focus', hud={'corner': ('UND DAS IST NICHT DAS SCHLIMMSTE', .1)})),
(19.0, lambda a, b: mapa(a, b, hi=('DE',), pins=('Berlin',), title='GÜNSTIGE SCHOKOLADE', sub='AUS DEUTSCHLAND …')),
(24.0, lambda a, b: mapa(a, b, hi=('DE', 'AT', 'BE'), arrows=[('Berlin', 'Wien', '#CE3859'), ('Berlin', 'Brüssel', '#CE3859')], title='… DARF NICHT RAUS', sub='EU-KOMMISSION: HANDEL BLOCKIERT', zoom=(1.15, 1.3, (.45, .45), (.47, .45)))),
(28.6, lambda a, b: black(a, b, '', 'DIE STRAFE • EU-KOMMISSION', count=lambda lt: fmt(min(337.5, 337.5 * min(1, lt / 1.6))) + ' MIO. €', items=[(money_bag(1560, 880, .9, '€'), .8, 'pop')], flash=True)),
(33.5, lambda a, b: iso(a, b, 'IM SELBEN JAHR (2024)', [('STRAFE', .3375, '#CE3859'), ('AKTIONÄRE', 4.7, '#7A4FAE')], card=('AN DIE AKTIONÄRE', '4,7 MRD. $', 'Dividenden + Rückkäufe'), unit=' MRD.')),
(41.0, R_(2, '02_supermarkt_kasse_schokolade.mp4', 'Caja de supermercado alemán: alguien paga chocolate, se ve el ticket o la pantalla con el precio.', 'Supermarkt Kasse bezahlen Schokolade, Kassenbon', STOCK,
        ov=[ov_text('WENIGER DRIN. MEHR BEZAHLT.', 540, 150)])),
(44.1, R_(47, '47_toblerone_dreiecke_makro.mp4', 'Macro de los triángulos de Toblerone (barra entera girando o luz pasando).', 'Toblerone Makro Dreiecke, Schokolade Nahaufnahme langsam', STOCK + ' / grabación propia',
        ov=[ov_text('EINE SCHWEIZER LEGENDE', 480, 150), ov_text('STÜCK FÜR STÜCK VERKAUFT', 640, 80, t_in=1.4, anim='up', fnt='ib', shadow=8)])),
(48.9, lambda a, b: grid(a, b, items=[gaps_bar(130, 560, .6, .1), (mountain(960, 760, .7), .9, 'pop'), (money_bag(1600, 700, .9, '€'), 1.8, 'pop'),
                                      lbl(390, 820, 'ZACKEN', 60, '#F3D9A4', .3), lbl(960, 860, 'BERG', 60, '#F3D9A4', 1.0), lbl(1600, 860, 'PREIS', 60, '#F3D9A4', 1.9)], title='ERST … DANN … DANN …')),
(52.5, lambda a, b: black(a, b, 'KARMA', 'TOBLERONE • JETZT', size=420, flash=True)),
(55.7, lambda a, b: countdown(a, b, 3)),
(57.3, lambda a, b: tob_scene(a, b, 'DAS EINE DETAIL', [full_bar(400, 640, 1.4, mount='fake', cross=True), (icon_line('search', 1500, 470, 1.4), .6, 'pop'), lbl(960, 900, 'AM ENDE DES VIDEOS', 54, '#F3D9A4', 1.2)], bg='stage')),
# ===================== CONTEXTO (1:06–2:46) =====================
(66.0, R_(3, '03_bern_altstadt_aare.mp4', 'Plano general de Bern: casco antiguo y río Aare (dron o panorámica).', 'Bern Altstadt Aare Drohne, Bern Panorama', STOCK,
        ov=[ov_lower('BERN', 'SCHWEIZ • HAUPTSTADT', .3)])),
(71.1, lambda a, b: black(a, b, '1908', 'BERN', size=420, flash=True)),
(72.8, lambda a, b: figs(a, b, [(760, 900, 1.2, ORANGE, {'face': 'smile'}), (1160, 900, 1.2, '#D9A657', {'face': 'smile', 'flip': True})], title='TOBLER & BAUMANN', sub='MILCHSCHOKOLADE • HONIG • MANDELNOUGAT',
                                extra=[lbl(560, 600, 'Honig', 46, '#F3D9A4', .8), lbl(1360, 600, 'Nougat', 46, '#F3D9A4', 1.2)])),
(78.8, lambda a, b: grid(a, b, items=[full_bar(300, 620, 1.45, mount=None, label=False)], title='LAUTER KLEINE DREIECKE', sticker=('wie eine Bergkette', 1450, 860, .9))),
(84.1, R_(4, '04_matterhorn.mp4', 'Matterhorn: toma aérea o timelapse de la montaña con nieve.', 'Matterhorn Drohne Zermatt, Matterhorn Zeitraffer', STOCK,
        ov=[ov_lower('MATTERHORN', 'ZERMATT • 4.478 M', .3)])),
(88.9, lambda a, b: paper(a, b, 'AB 1970 AUF DER PACKUNG', items=[full_bar(310, 680, 1.45, mount='matterhorn')], flash=False)),
(92.9, R_(5, '05_packung_baer_im_berg.jpg', 'Foto de la caja vieja de Toblerone con el Matterhorn, acercando al oso escondido en la montaña (con movimiento lento, nunca quieta).', 'Toblerone Bär im Matterhorn Logo, Toblerone alte Verpackung', MDLZ + ' / ' + WIKI,
        ov=[ov_icon('circle', 1120, 520, .8, 260), ov_sticker('ein Bär!', 1480, 300, 1.2)])),
(98.7, lambda a, b: paper(a, b, 'DAS WAPPENTIER VON BERN', items=[(mountain(960, 900, 1.3, bear=True), .2, 'pop')], flash=False)),
(103.2, lambda a, b: mapa(a, b, hi=tuple(k for k in EU if not k.startswith('_') and k not in ('CI', 'GH')), title='ÜBER 100 LÄNDER', sub='TOBLERONE WELTWEIT')),
(106.2, R_(6, '06_duty_free_flughafen.mp4', 'Tienda duty free de aeropuerto: estantes de chocolate, viajeros con maletas pasando.', 'Duty Free Shop Flughafen Schokolade, Reisende Flughafen', STOCK,
        ov=[ov_lower('DUTY FREE', 'DAS LETZTE STÜCK SCHWEIZ', .3)])),
(113.5, R_(7, '07_schweizer_fahne_bern.mp4', 'Bandera suiza ondeando con Bern de fondo (o una calle de Bern con banderas).', 'Schweizer Fahne weht, Schweizer Flagge Bern', STOCK,
        ov=[ov_text('ECHT SCHWEIZ.', 480, 210), ov_text('JEDES EINZELNE DREIECK', 650, 80, t_in=1.4, anim='up', fnt='ib', shadow=8)])),
(120.8, lambda a, b: closeup(a, b, 'focus', neural=True, hud={'corner': ('MERK DIR DIESES VERSPRECHEN', .1)})),
(122.7, R_(8, '08_chicago_skyline.mp4', 'Skyline de Chicago (sede del consorcio).', 'Chicago Skyline Drohne, Chicago Wolkenkratzer', STOCK,
        ov=[ov_text('EIN AMERIKANISCHER KONZERN', 540, 140)])),
(127.6, lambda a, b: black(a, b, '3 FEHLER', 'DREI ENTSCHEIDUNGEN • DREI RECHNUNGEN', size=380, flash=True)),
(132.3, R_(61, '61_packung_rueckseite_mondelez.mp4', 'Mano gira una caja de Toblerone y se ve de cerca el texto del fabricante (Mondelēz) en la parte trasera.', 'Toblerone Rückseite Hersteller Mondelez, Toblerone Verpackung Rückseite Nahaufnahme', 'grabación propia / ' + STOCK,
        ov=[ov_text('WEM GEHÖRT TOBLERONE?', 300, 150), ov_icon('q', 1600, 620, 1.2, 240)])),
(138.4, lambda a, b: stage(a, b, 'ÜBER MEHRERE STATIONEN …', mascot=False, extra=chain(['TOBLER', 'JACOBS SUCHARD', 'KRAFT', 'MONDELĒZ']))),
(143.6, lambda a, b: stage(a, b, 'SEIT 2012', 'ABGESPALTEN AUS KRAFT', expr='smug', right=('KONZERN', 'MONDELĒZ', 'Sitz: Chicago', '#CE3859', .5))),
(149.5, lambda a, b: black(a, b, 'M-O-N-D-E-L-E-Z', 'SO SCHREIBT MAN ES', size=230)),
(155.0, lambda a, b: black(a, b, 'CHICAGO', 'SITZ VON MONDELĒZ • USA', size=320)),
(156.5, R_(9, '09_regal_mondelez_marken.mp4', 'Estante de supermercado alemán con productos de las marcas del grupo (Milka, Oreo, Daim, Mikado, Philadelphia).', 'Supermarkt Regal Milka Oreo Daim Mikado, Süßwarenregal', STOCK + ' / grabación propia',
        ov=[ov_text('MILKA • OREO • DAIM', 440, 130), ov_text('MIKADO • PHILADELPHIA', 600, 130, t_in=1.2), ov_sticker('alles Mondelēz', 1480, 860, 2.4)])),
# ===================== FEHLER 1 (2:46–4:55) =====================
(166.4, lambda a, b: chapter(a, b, 'EINS', 'DIE LÜCKEN', bg='paper')),
(168.3, lambda a, b: mapa(a, b, hi=('GB',), pins=('London',), title='HERBST 2016', sub='GROSSBRITANNIEN', zoom=(1.25, 1.4, (.35, .4), (.36, .4)))),
(171.5, R_(10, '10_toblerone_oeffnen.mp4', 'Persona abre una Toblerone y saca un triángulo (mejor si se ven los huecos de la versión 2016).', 'Toblerone öffnen Nahaufnahme, Schokolade auspacken', STOCK + ' / grabación propia',
        ov=[ov_icon('q', 1500, 420, .8, 260)])),
(175.2, lambda a, b: grid(a, b, items=[gaps_bar(330, 640, 1.4, .1)], title='RIESIGE LÜCKEN', sticker=('Wo ist der Rest?', 1500, 880, 1.0))),
(178.4, R_(11, '11_packung_gleich_lang.mp4', 'Dos cajas de Toblerone lado a lado del mismo largo (antes/después), o una caja medida con regla.', 'Toblerone Packung Vergleich, Schokolade Packung messen Lineal', STOCK + ' / grabación propia',
        ov=[ov_text('GLEICH LANG', 420, 160), ov_text('GLEICHER PREIS', 640, 160, t_in=2.4), ov_icon('x', 1650, 820, 4.3, 200)])),
(184.8, lambda a, b: iso(a, b, 'DER GROSSE RIEGEL', [('VORHER', 400, PURPLE), ('NACHHER', 360, '#CE3859')], card=('WENIGER', '-40 g', 'gleicher Preis'), unit=' g')),
(189.1, lambda a, b: iso(a, b, 'DER KLASSISCHE RIEGEL', [('VORHER', 170, PURPLE), ('NACHHER', 150, '#CE3859')], card=('WENIGER', '-20 g', 'gleicher Preis'), unit=' g')),
(192.7, lambda a, b: black(a, b, '-10 %', 'SCHOKOLADE • FÜR DASSELBE GELD', size=420, flash=True)),
(196.5, R_(12, '12_zutaten_kakao_zucker.mp4', 'Ingredientes: cacao en polvo, azúcar, leche, almendras sobre una mesa.', 'Zutaten Schokolade Kakao Zucker Milch, Kakaopulver Nahaufnahme', STOCK,
        ov=[ov_lower('DIE BEGRÜNDUNG', 'HÖHERE KOSTEN FÜR VIELE ZUTATEN', .2)])),
(204.7, lambda a, b: quote(a, b, 'Damit Toblerone bezahlbar bleibt und seine Dreiecksform behält …', 'Stellungnahme des Konzerns, 2016', 'Fortune / Yorkshire Post 2016')),
(211.1, lambda a, b: paper(a, b, 'SEINE FORM BEHÄLT?', kicker='LIES DIESEN SATZ NOCH EINMAL', items=[full_bar(310, 680, 1.45, gaps=True, mount='matterhorn')], stamp=('ZERSTÖRT', 1350, 820, 2.0), flash=False)),
(217.8, R_(13, '13_handy_social_media_lachen.mp4', 'Persona en Reino Unido mirando el celular y riéndose (redes sociales). Sin capturas de medios reales.', 'Person lacht Handy, Social Media scrollen Großbritannien', STOCK,
        ov=[ov_text('SPOTT IM NETZ', 540, 170)])),
(220.6, lambda a, b: grid(a, b, items=[(rack(220, 760), .2, 'pop'), lbl(330, 840, 'Fahrradständer', 44, '#F3D9A4', .3)], title='VERGLICHEN MIT …')),
(224.3, lambda a, b: grid(a, b, items=[(shelf(400, 760), .1, 'pop'), lbl(530, 840, 'Bücherregal', 44, '#F3D9A4', .2), (spikes(1180, 700), .9, 'pop'), lbl(1360, 840, 'Nagelsperre', 44, '#F3D9A4', 1.0)], title='… UND MIT …')),
(227.7, lambda a, b: mapa(a, b, hi=('GB',), pins=('Glasgow',), title='SCHOTTLAND', sub='EIN ABGEORDNETER WILL DIE POLITIK EINSCHALTEN', zoom=(1.3, 1.45, (.3, .3), (.3, .32)))),
(232.2, lambda a, b: headline(a, b, ['DIE BREXIT-', 'TOBLERONE'], outlet='DER SPITZNAME • 2016')),
(240.8, R_(14, '14_london_strasse_union_jack.mp4', 'Calle de Londres con banderas británicas (sin carteles de noticieros).', 'London Straße Union Jack, Großbritannien Flagge Straße', STOCK,
        ov=[ov_text('„NICHTS MIT DEM BREXIT ZU TUN“', 480, 120), ov_sticker('glaubt kaum jemand', 1450, 820, 3.4)])),
(246.3, lambda a, b: black(a, b, 'SHRINKFLATION', 'WENIGER INHALT • GLEICHER PREIS', size=300, flash=True)),
(250.2, R_(15, '15_poundland_filiale.mp4', 'Fachada o interior de una tienda Poundland en Reino Unido.', 'Poundland Filiale, Discounter Großbritannien Laden', STOCK + ' / ' + WIKI,
        ov=[ov_lower('POUNDLAND', 'BRITISCHE BILLIGKETTE • 2017', .3)])),
(255.6, lambda a, b: grid(a, b, items=[(tob(300, 600, 1.0, n=9, mount=None, label=False), .1, 'pop'), lbl(960, 860, 'ZWEI GIPFEL PRO STÜCK', 56, '#F3D9A4', .8)], title='„TWIN PEAKS“')),
(260.0, lambda a, b: stage(a, b, 'SCHWERER ALS DAS ORIGINAL', left=('TWIN PEAKS', 'MEHR', 'Ramschladen', '#1F9E6E', .3), right=('TOBLERONE', 'WENIGER', 'geschrumpft', '#CE3859', .7), expr='smug')),
(263.2, R_(62, '62_kunden_lachen_regal.mp4', 'Clientes en un pasillo de supermercado sonriendo o comparando dos chocolates en la mano.', 'Kunden vergleichen Schokolade Supermarkt, Frau hält zwei Schokoladen lachend', STOCK,
        ov=[ov_text('NICHT FÜR DUMM VERKAUFEN', 300, 140), ov_sticker('Kunden merken alles', 1420, 860, 1.6)])),
(268.0, R_(16, '16_toblerone_200g_riegel.mp4', 'Toblerone de 200 g, la forma clásica sin huecos, girando o en primer plano.', 'Toblerone 200g Riegel, Toblerone Nahaufnahme', MDLZ + ' / ' + STOCK,
        ov=[ov_lower('2018', 'DIE ALTE FORM KOMMT ZURÜCK • 200 G', .3), ov_icon('check', 1600, 400, 1.6, 220)])),
(277.9, lambda a, b: stage(a, b, 'DAS MUSTER', mascot=False, extra=chain(['1 STILL KÜRZEN', '2 VERBESSERUNG?', '3 ZURÜCKRUDERN'], dt=1.6))),
(290.2, lambda a, b: closeup(a, b, 'smug', hud={'corner': ('NUR EIN VORGESCHMACK', .1)})),
(292.5, R_(48, '48_packung_matterhorn_nah.jpg', 'Caja de Toblerone con el Matterhorn (versión antigua), primer plano del monte, con zoom lento.', 'Toblerone alte Packung Matterhorn Nahaufnahme', MDLZ + ' / ' + WIKI,
        ov=[ov_text('DAS HERZ DER MARKE', 540, 170)])),
# ===================== FEHLER 2 (4:55–8:15) =====================
(295.5, lambda a, b: chapter(a, b, 'ZWEI', 'DER BERG WIRD VERKAUFT', bg='grid')),
(298.6, lambda a, b: black(a, b, 'JUNI 2022', '', size=360)),
(301.3, lambda a, b: mapa(a, b, hi=('CH', 'SK'), route=('Bern', 'Bratislava'), pins=('Bern', 'Bratislava'), title='PRODUKTION WANDERT AB', sub='VON BERN NACH BRATISLAVA', zoom=(1.6, 1.75, (.52, .5), (.53, .5)))),
(310.1, R_(17, '17_bratislava_stadt.mp4', 'Bratislava: castillo y río Danubio, o zona industrial (sin logos de fábrica si no hay permiso).', 'Bratislava Drohne Donau Burg, Bratislava Industriegebiet', STOCK,
        ov=[ov_lower('BRATISLAVA', 'SLOWAKEI • GROSSES MONDELĒZ-WERK', .3), ov_text('LÖHNE: DEUTLICH NIEDRIGER', 540, 120, t_in=3.8)])),
(318.5, lambda a, b: quote(a, b, 'Die Fabrik in Bern stößt an ihre Grenzen.', 'Offizielle Begründung, Juni 2022', 'Mondelēz / SRF 2022')),
(325.9, lambda a, b: grid(a, b, items=[(tob(330, 640, .55, n=7, mount=None), .2, 'pop'), (tob(1080, 640, .75, n=7, mount=None), .7, 'pop'), lbl(530, 820, '35 g', 70, '#F3D9A4', .4), lbl(1340, 820, '50 g', 70, '#F3D9A4', .9)], title='DIE KLEINEN FORMATE')),
(330.5, R_(18, '18_quengelkasse_flughafen.mp4', 'Expositor de chocolates pequeños junto a la caja del súper o en tienda de aeropuerto; una mano toma uno.', 'Quengelkasse Schokoriegel, Kasse Süßigkeiten greifen', STOCK,
        ov=[ov_sticker('genau diese', 1450, 840, 2.0)])),
(336.1, R_(19, '19_schokoladen_produktion.mp4', 'Línea de producción de chocolate: barras saliendo del molde (fábrica genérica o material de prensa).', 'Schokoladenfabrik Produktion Fließband, Schokoriegel Produktion', MDLZ + ' / ' + STOCK,
        ov=[ov_lower('BERN', 'INVESTITION LAUT KONZERN', .2), ov_text('+90 MIO. RIEGEL / JAHR', 540, 140, t_in=4.6)])),
(346.4, lambda a, b: stage(a, b, 'BERN IST NICHT ZU KLEIN', left=('ZU KLEIN?', 'NEIN', 'mehr Produktion möglich', '#1F9E6E', .3), right=('ZU TEUER?', 'JA', 'für die kleinen Riegel', '#CE3859', 2.8))),
(351.9, lambda a, b: closeup(a, b, 'focus', neural=True, hud={'corner': ('ALLES RISKIERT', .1)})),
(357.2, lambda a, b: paper(a, b, 'DAS SWISSNESS-GESETZ', kicker='SEIT 2017', items=[(icon_line('law', 960, 620, 1.5, '#1d1712'), .3, 'pop'), (swiss_cross(1480, 640, .9), .8, 'pop')], flash=True)),
(364.6, R_(49, '49_schweizer_produkte_kreuz.mp4', 'Productos con cruz suiza en un estante (queso, chocolate, navajas), sin enfocar una marca concreta.', 'Schweizerkreuz Produkte Regal, Swiss made Etikett', STOCK,
        ov=[ov_text('SCHWEIZER SYMBOLE', 420, 160), ov_sticker('nur mit strengen Regeln', 1420, 860, 3.0)])),
(372.1, lambda a, b: stage(a, b, 'WER SIE BENUTZEN WILL …', mascot=False, extra=chain(['KREUZ', 'FAHNE', 'MATTERHORN'], dt=.9))),
(379.7, lambda a, b: stage(a, b, 'DIE KRITERIEN', left=('ROHSTOFFE', 'MEIST CH', 'aus der Schweiz', '#1F9E6E', .3), right=('VERARBEITUNG', 'IN CH', 'entscheidender Schritt', '#1F9E6E', 3.5))),
(386.5, R_(20, '20_schweiz_buero_konzern.mp4', 'Edificio de oficinas moderno en Suiza (Zúrich), genérico.', 'Bürogebäude Zürich modern, Konzernzentrale Schweiz', STOCK,
        ov=[ov_text('MONDELĒZ WUSSTE DAS', 480, 150), ov_lower('EUROPA-ZENTRALE', 'IN DER SCHWEIZ', 3.5)])),
(394.9, lambda a, b: stage(a, b, 'MAN KANNTE ALLES', mascot=False, extra=chain(['DIE REGELN', 'DAS LAND', 'DEN WERT'], dt=1.4))),
(399.9, lambda a, b: figs(a, b, [(960, 900, 1.2, '#CE3859', {'face': 'smile'})], title='EIN WAHRZEICHEN …', sub='… GEGEN EIN PAAR RAPPEN PRO RIEGEL',
                                 extra=[(mountain(420, 860, .6), .3, 'pop'), (coin_stack(1500, 840, 3), 1.6, 'pop'), (icon_line('scale', 960, 380, 1.1), .6, 'pop')])),
(406.3, lambda a, b: black(a, b, 'MÄRZ 2023', 'DIE NACHRICHT GEHT UM DIE WELT', size=340, flash=True)),
(411.7, lambda a, b: tob_scene(a, b, 'TOBLERONE VERLIERT DAS MATTERHORN', [full_bar(400, 660, 1.4, mount='matterhorn'), (icon_line('down', 1500, 380, 1.0, '#CE3859'), .6, 'pop')], bg='black')),
(413.6, lambda a, b: grid(a, b, items=[(mountain(560, 820, .9), .1, 'pop'), lbl(560, 900, 'ECHT', 56, '#54D999', .3), (mountain(1360, 820, .9, fake=True), .9, 'pop'), lbl(1360, 900, 'ERFUNDEN', 56, '#CE3859', 1.1)], title='ERSETZT DURCH …')),
(419.7, lambda a, b: paper(a, b, 'ESTABLISHED IN SWITZERLAND', kicker='STATT „OF SWITZERLAND“', items=[lbl(960, 520, 'TOBLERONE OF SWITZERLAND', 64, '#7a6a55', .2), (f'<path d="M520,505 H1400" stroke="#CE3859" stroke-width="14"/>', 1.0, 'wipe'),
                                                                                                   lbl(960, 760, '= GEGRÜNDET IN DER SCHWEIZ', 60, '#1d1712', 2.4)], flash=False)),
(427.0, lambda a, b: tob_scene(a, b, 'VERSCHWINDET VON VORNE', [full_bar(400, 640, 1.4, mount='fake', est=True), lbl(960, 900, 'SCHWEIZER MILCHSCHOKOLADE', 52, '#CE3859', .6)], bg='stage')),
(431.1, lambda a, b: quote(a, b, 'Ein modernisiertes und gestrafftes Berglogo, passend zur geometrischen Ästhetik der Marke.', 'Sprecherin des Konzerns, März 2023', 'AP / CNN 03-2023')),
(446.9, R_(21, '21_neue_packung_unterschrift.jpg', 'Foto de prensa de la caja nueva con la firma de Theodor Tobler (moverla con zoom lento).', 'Toblerone neues Design 2023 Unterschrift Theodor Tobler', MDLZ,
        ov=[ov_text('FAST SCHON IRONIE', 300, 140), ov_sticker('Theodor Tobler, Bern', 1440, 860, 2.2)])),
(452.0, lambda a, b: paper(a, b, 'DARF NICHT SAGEN: BERN', items=[(icon_line('bear', 960, 640, 1.4, '#1d1712'), .3, 'pop')], stamp=('NICHT AUS BERN', 1300, 820, 1.2), flash=False)),
(455.8, R_(22, '22_bern_menschen_strasse.mp4', 'Gente caminando en una calle de Bern (Lauben, Zytglogge).', 'Bern Altstadt Menschen Lauben Zytglogge', STOCK,
        ov=[ov_text('FASSUNGSLOS', 540, 200)])),
(458.2, lambda a, b: headline(a, b, ['FERTIG SCHWEIZ,', 'FERTIG SWISSNESS'], outlet='SCHWEIZER NACHRICHTENPORTAL')),
(464.7, R_(50, '50_laptop_kommentare_lesen.mp4', 'Persona leyendo comentarios en laptop o celular, gesto de enojo (pantalla desenfocada, sin texto legible de medios).', 'Person liest Kommentare Laptop verärgert, Handy Kommentare lesen', STOCK,
        ov=[ov_text('AUSVERKAUF.', 420, 170), ov_text('VERRAT.', 620, 170, t_in=2.0)])),
(469.5, lambda a, b: headline(a, b, ['NICHT MEHR SCHWEIZERISCH', 'GENUG FÜR DAS MATTERHORN'], outlet='SCHLAGZEILEN WELTWEIT • MÄRZ 2023')),
(477.8, lambda a, b: paper(a, b, 'DER BÄR DURFTE BLEIBEN', items=[(mountain(960, 900, 1.3, bear=True, fake=True), .2, 'pop'), lbl(960, 960, 'in einem Berg, den es nicht gibt', 46, '#7a2a1e', 2.0)], flash=False)),
(482.7, lambda a, b: _sub(stage(a, b, 'GEFÄLLT DIR DAS?', 'JEDE WOCHE EINE MARKE', expr='smug'), 0.6)),
(490.7, lambda a, b: mapa(a, b, hi=('DE',), pins=('Berlin',), title='JETZT WIRD ES', sub='FÜR DICH IN DEUTSCHLAND TEUER', zoom=(1.3, 1.45, (.53, .4), (.53, .42)))),
# ===================== FEHLER 3 (8:15–11:10) =====================
(494.8, lambda a, b: chapter(a, b, 'DREI', 'DIE PREISMAUER', bg='black')),
(496.9, R_(23, '23_eu_kommission_gebaeude.mp4', 'Edificio Berlaymont de la Comisión Europea en Bruselas, banderas de la UE (toma de banco o dominio público).', 'EU Kommission Berlaymont Brüssel, EU Flaggen Brüssel', STOCK + ' / Audiovisual Service der EU-Kommission (frei nutzbar mit Quelle)',
        ov=[ov_lower('NOVEMBER 2019', 'EU-KOMMISSION • RAZZIA', .3), ov_text('RAZZIA', 520, 240, t_in=4.0)])),
(506.6, lambda a, b: mapa(a, b, hi=('DE', 'FR', 'IT', 'AT', 'BE', 'NL', 'PL', 'CZ', 'SK', 'HU', 'ES', 'PT', 'BG', 'RO'), title='DER VERDACHT', sub='FREIER HANDEL IN DER EU VERHINDERT', zoom=(1.0, 1.08, (.5, .5), (.52, .5)))),
(512.8, lambda a, b: closeup(a, b, 'neutral', hud={'corner': ('KLINGT TROCKEN?', .1)})),
(515.1, R_(51, '51_schokolade_kaufen_europa.mp4', 'Varias personas comprando chocolate en supermercados (montaje de 2–3 tomas).', 'Schokolade kaufen Supermarkt Europa, Kunden Süßwaren Regal', STOCK,
        ov=[ov_text('JEDER SCHOKOLADENKÄUFER', 420, 130), ov_text('HAT DRAUFGEZAHLT', 600, 130, t_in=2.6)])),
(520.6, lambda a, b: stage(a, b, 'DIESELBE TAFEL', left=('DEUTSCHLAND', 'GÜNSTIG', 'Preis niedriger', '#1F9E6E', .3), right=('ÖSTERREICH / BELGIEN', 'TEURER', 'Preis höher', '#CE3859', 1.4))),
(526.9, lambda a, b: mapa(a, b, hi=('DE', 'AT'), arrows=[('Berlin', 'Wien', '#54D999')], pins=('Berlin', 'Wien'), title='EINKAUFEN IN DE • VERKAUFEN IN AT', sub='SO FUNKTIONIERT DER BINNENMARKT', zoom=(1.35, 1.5, (.55, .42), (.56, .44)))),
(532.9, R_(24, '24_lkw_autobahn_grenze.mp4', 'Camiones en una autopista europea / paso fronterizo abierto.', 'LKW Autobahn Europa Grenze, Lastwagen Güterverkehr', STOCK,
        ov=[ov_text('SO SINKEN PREISE', 540, 180)])),
(536.9, lambda a, b: paper(a, b, 'GENAU DAS VERHINDERT', kicker='NACH ANSICHT DER KOMMISSION', items=[(icon_line('wall', 960, 640, 1.6, '#1d1712'), .3, 'pop')], stamp=('BLOCKIERT', 1320, 820, 1.4), flash=False)),
(540.8, R_(25, '25_bruessel_eu_flaggen.mp4', 'Banderas de la UE ondeando frente a edificios en Bruselas.', 'EU Flaggen Brüssel wehen, Europäische Union Fahnen', STOCK,
        ov=[ov_lower('MAI 2024', 'NACH 5 JAHREN ERMITTLUNGEN', .3), ov_text('DAS URTEIL', 540, 220, t_in=3.0)])),
(546.8, lambda a, b: black(a, b, '2012–2019', 'HANDEL EINGESCHRÄNKT • LAUT EU-KOMMISSION', size=300)),
(554.3, lambda a, b: paper(a, b, 'HÖHERE PREISE FÜR AUSFUHREN', kicker='EINE VEREINBARUNG SCHRIEB VOR …', items=[(icon_line('up', 960, 640, 1.4, '#CE3859'), .4, 'pop')], flash=False)),
(561.4, lambda a, b: mapa(a, b, hi=('DE',), pins=('Hamburg',), title='HIER WIRD ES INTERESSANT', sub='FÜR UNS IN DEUTSCHLAND', zoom=(1.4, 1.55, (.5, .35), (.5, .37)))),
(564.3, lambda a, b: figs(a, b, [(600, 900, 1.2, '#CE3859', {'face': 'smile'}), (1300, 900, 1.2, '#D9A657', {'face': 'neutral', 'flip': True})], title='2015–2019: NICHT BELIEFERT', sub='EIN ZWISCHENHÄNDLER IN DEUTSCHLAND',
                                 extra=[(f'<rect x="900" y="560" width="120" height="340" fill="#2a1e36" stroke="#CE3859" stroke-width="6"/>', .3, 'pop'), (icon_line('lock', 960, 520, .8, '#CE3859'), .9, 'pop')])),
(572.9, lambda a, b: mapa(a, b, hi=('DE', 'AT', 'BE', 'BG', 'RO'), arrows=[('Berlin', 'Wien', '#CE3859'), ('Berlin', 'Brüssel', '#CE3859'), ('Berlin', 'Sofia', '#CE3859'), ('Berlin', 'Bukarest', '#CE3859')], title='WEITERVERKAUF BLOCKIERT', sub='IN LÄNDER MIT HÖHEREN PREISEN')),
(581.9, lambda a, b: quote(a, b, 'Eklatant illegal.', 'Margrethe Vestager, EU-Kommissarin', 'EU-Kommission, Mai 2024', col='#CE3859')),
(587.6, R_(52, '52_kunden_bezahlen_kasse_eu.mp4', 'Clientes pagando en caja (otra toma distinta a la 02), plano medio.', 'Kunden bezahlen Kasse Supermarkt, Kartenzahlung Kasse', STOCK,
        ov=[ov_text('HÖHERE PREISE', 440, 180), ov_lower('ZUM NACHTEIL', 'DER VERBRAUCHER IN DER GANZEN EU', 1.0)])),
(594.5, lambda a, b: black(a, b, '', 'DIE STRAFE • MAI 2024', count=lambda lt: fmt(min(337.5, 337.5 * min(1, lt / 1.4))) + ' MIO. €', items=[(money_bag(1560, 880, .9, '€'), .8, 'pop')], flash=True)),
(599.0, lambda a, b: stage(a, b, 'EINE DER 10 HÖCHSTEN', 'KARTELLSTRAFEN IN DER GESCHICHTE DER EU', expr='smug')),
(602.6, R_(26, '26_schokolade_einkauf_deutschland.mp4', 'Persona en un supermercado alemán tomando una tableta de chocolate del estante.', 'Schokolade kaufen Supermarkt Deutschland Regal, Tafel Schokolade nehmen', STOCK,
        ov=[ov_text('DEIN EINKAUF', 360, 180), btn('com', 1.0), ov_sticker('Was zahlst du für Schokolade?', 1420, 300, 1.8, bg='#F3D9A4')])),
(610.6, lambda a, b: mapa(a, b, hi=('DE', 'AT', 'BE', 'FR', 'NL', 'PL', 'CZ'), arrows=[('Berlin', 'Wien', '#54D999'), ('Berlin', 'Brüssel', '#54D999')], title='EIN VORTEIL FÜR ALLE', sub='HÄNDLER HÄTTEN PREISE DRÜCKEN KÖNNEN')),
(615.4, lambda a, b: paper(a, b, 'GENAU DIESER WEG', items=[(icon_line('wall', 960, 640, 1.6, '#1d1712'), .2, 'pop')], stamp=('BLOCKIERT', 1320, 820, .6), flash=False)),
(617.7, R_(27, '27_discounter_schokoregal_billig.mp4', 'Estante de chocolate barato en un discounter alemán (Aldi/Lidl), precios bajos visibles.', 'Discounter Schokolade Regal Preise, Aldi Lidl Schokolade günstig', STOCK + ' / grabación propia',
        ov=[ov_text('SCHNÄPPCHENLAND', 540, 200), ov_sticker('… aus dem nichts herausfließt', 1400, 860, 1.6)])),
(621.5, R_(53, '53_wien_einkaufsstrasse.mp4', 'Calle comercial de Viena o Bruselas con gente comprando.', 'Wien Einkaufsstraße Menschen, Brüssel Einkaufsstraße', STOCK,
        ov=[ov_text('ZAHLTEN WEITER MEHR', 540, 160), ov_lower('NACHBARLÄNDER', 'ÖSTERREICH • BELGIEN • BULGARIEN • RUMÄNIEN', .3)])),
(624.7, lambda a, b: stage(a, b, 'VERDIENT AUF BEIDEN SEITEN', left=('DEUTSCHLAND', '€', 'Gewinn', '#D9A657', .3), right=('NACHBARN', '€€', 'Gewinn', '#D9A657', .6), expr='smug')),
(628.1, lambda a, b: quote(a, b, 'Historische Einzelfälle, die meisten lange vor den Ermittlungen beendet.', 'Stellungnahme von Mondelēz', 'Mondelēz, Mai 2024')),
(636.5, lambda a, b: iso(a, b, 'HALT DIESE ZAHL DAGEGEN', [('EU-STRAFE', .37, '#CE3859'), ('AKTIONÄRE 2024', 4.7, '#7A4FAE')], card=('AUSGESCHÜTTET', '4,7 MRD. $', 'Dividenden + Rückkäufe'), unit=' MRD.')),
(648.5, lambda a, b: black(a, b, '', 'NEUES RÜCKKAUFPROGRAMM • DEZEMBER 2024', count=lambda lt: 'BIS ZU ' + str(int(min(9, 9 * min(1, lt / 1.2)))) + ' MRD. $', items=[(money_bag(1560, 880, .9, '$'), .6, 'pop')])),
(654.2, lambda a, b: bars2(a, b, 'RECHNE KURZ MIT', [('EU-STRAFE', .37, '#CE3859'), ('AN AKTIONÄRE', 4.7, '#7A4FAE')], source='EU-Kommission; Mondelēz Geschäftsbericht 2024', unit=' MRD.')),
(660.0, lambda a, b: black(a, b, '< 1/10', 'DIE STRAFE: NICHT EINMAL EIN ZEHNTEL', size=380)),
(666.1, R_(28, '28_preisschild_supermarkt_teurer.mp4', 'Etiqueta de precio en el súper siendo cambiada por una más cara (o manos poniendo etiquetas).', 'Preisschild Supermarkt austauschen, Preiserhöhung Etikett', STOCK,
        ov=[ov_text('AN DER KASSE: TEURER', 540, 160)])),
# ===================== KARMA (11:10–18:30) =====================
(670.3, lambda a, b: black(a, b, 'HIER BEGINNT', 'DAS KARMA', size=300, flash=True)),
(671.4, lambda a, b: figs(a, b, [(560, 900, 1.2, ORANGE, {'face': 'neutral'}), (960, 900, 1.2, ORANGE, {'face': 'neutral'}), (1360, 900, 1.2, ORANGE, {'face': 'neutral'})], title='DIE KUNDEN MACHEN NICHT MEHR MIT')),
(674.9, R_(29, '29_kakao_ernte_westafrika.mp4', 'Plantación de cacao en África Occidental: mazorcas, cosecha (banco con licencia).', 'Kakaoplantage Westafrika Ernte, Kakaobohnen Elfenbeinküste Ghana', STOCK,
        ov=[ov_lower('WESTAFRIKA', 'SCHLECHTE ERNTEN • AB 2023', .3)])),
(684.3, lambda a, b: line(a, b, 'KAKAOPREIS', [.15, .18, .22, .45, .95, .85], ['2021', '2022', '2023', '', '2024', ''], source='Börse ICE / Destatis', col='#E0622A', marks=[(4, '> 10.000 € / t', 1.6)])),
(688.2, R_(30, '30_kakaobohnen_verarbeitung.mp4', 'Granos de cacao siendo procesados o secados.', 'Kakaobohnen trocknen, Kakao Verarbeitung', STOCK,
        ov=[ov_sticker('fairerweise: alle Hersteller betroffen', 1300, 860, .8, bg='#F3D9A4')])),
(694.2, lambda a, b: stage(a, b, 'UND MONDELĒZ?', expr='focus', extra=[lbl(1600, 520, '?', 200, '#D9A657', .4)])),
(696.4, lambda a, b: grid(a, b, items=[lbl(960, 420, 'UNSER MILKA-VIDEO', 70, '#F3D9A4', .1)], title='SCHON GESEHEN?', sticker=('Mogelpackung des Jahres', 960, 760, .9))),
(701.4, lambda a, b: stage(a, b, 'DAS MILKA-MUSTER', mascot=False, extra=chain(['WENIGER', 'TEURER', 'MOGELPACKUNG', 'GERICHT'], dt=1.3))),
(708.1, lambda a, b: paper(a, b, 'DASSELBE MUSTER', kicker='SEIT TOBLERONE 2016', items=[gaps_bar(330, 700, 1.4, .3)], stamp=('WIEDER', 1350, 820, 1.6), flash=False)),
(712.7, lambda a, b: closeup(a, b, 'smug', hud={'corner': ('NUR LEISER', .1)})),
(716.8, lambda a, b: grid(a, b, items=[(icepop(560 + i * 180, 760), .2 + .15 * i, 'pop') for i in range(4)] + [lbl(830, 880, '4', 90, '#F3D9A4', .9)], title='TOBLERONE-EIS AM STIEL')),
(720.5, lambda a, b: grid(a, b, items=[(icepop(650 + i * 180, 760), .1, 'pop') for i in range(3)] + [(icepop(1190, 760, 1, .25), .1, 'fade'), lbl(830, 880, '3', 90, '#CE3859', .3), (f'<path d="M1110,600 L1270,800 M1270,600 L1110,800" stroke="#CE3859" stroke-width="16"/>', .6, 'pop')], title='GLEICHER PREIS', sticker=('Lizenzpartner', 1550, 300, 1.4))),
(726.4, R_(31, '31_new_york_wall_street.mp4', 'New York: Wall Street / skyline de Manhattan.', 'New York Wall Street, Manhattan Skyline Drohne', STOCK,
        ov=[ov_lower('NEW YORK', 'DER CHEF ERKLÄRT ANALYSTEN DIE STRATEGIE', .3)])),
(732.6, R_(32, '32_schokoriegel_fuellung.mp4', 'Barras de chocolate con relleno (nougat, caramelo, nueces) cortadas en primer plano.', 'Schokoriegel Füllung Karamell Nougat Nüsse Nahaufnahme', STOCK,
        ov=[ov_text('MEHR FÜLLUNG', 300, 150), ov_sticker('Nougat • Karamell • Nüsse • Früchte', 960, 860, 1.4, bg='#F3D9A4')])),
(737.8, lambda a, b: stage(a, b, 'WENIGER SCHOKOLADE', 'BEI EINER SCHOKOLADENMARKE', left=('FÜLLUNG', '↑', 'Nougat, Karamell', '#D9A657', .3), right=('SCHOKOLADE', '↓', 'der eigentliche Ruf', '#CE3859', .7))),
(740.6, lambda a, b: closeup(a, b, 'focus', hud={'corner': ('BETRIFFT VOR ALLEM UNS', .1)})),
(746.8, lambda a, b: black(a, b, '', 'DES SCHOKOLADENGESCHÄFTS: EUROPA + SCHWELLENLÄNDER', count=lambda lt: str(int(min(95, 95 * min(1, lt / 1.3)))) + ' %')),
(753.9, R_(33, '33_kundin_europa_supermarkt.mp4', 'Clienta mirando precios en un supermercado europeo, gesto de duda.', 'Kundin Supermarkt Preise vergleichen, Frau Einkauf skeptisch', STOCK,
        ov=[ov_text('AN DIR.', 540, 260, t_in=5.0)])),
(760.3, lambda a, b: headline(a, b, ['SCHON WIEDER', 'MONDELĒZ'], outlet='VERBRAUCHERZENTRALE HAMBURG • 2026')),
(771.7, R_(34, '34_marabou_regal.mp4', 'Tabletas Marabou en un estante de supermercado alemán.', 'Marabou Schokolade Regal, Marabou Tafel', STOCK + ' / grabación propia',
        ov=[ov_lower('MARABU', 'SCHOKOLADE AUS SCHWEDEN', .3)])),
(777.2, lambda a, b: iso(a, b, 'MARABU: GEWICHT', [('BIS 04/24', 250, PURPLE), ('DANN', 220, PURPLE), ('AB 02/26', 170, '#CE3859')], card=('PREIS', '3,99 → 4,99 €', 'bei weniger Inhalt'), unit=' g')),
(796.5, lambda a, b: black(a, b, '+84 %', 'VERSTECKTE PREISERHÖHUNG IN < 2 JAHREN', size=420, flash=True)),
(802.3, R_(35, '35_supermarkt_schokoladengang.mp4', 'Pasillo de chocolates en un supermercado alemán, travelling lateral.', 'Supermarkt Gang Schokolade Deutschland, Süßwarenregal Kamerafahrt', STOCK,
        ov=[ov_text('EIN SYSTEM', 540, 220)])),
(809.1, lambda a, b: figs(a, b, [(560, 900, 1.2, ORANGE, {'walk': 160}), (960, 900, 1.2, ORANGE, {'walk': 560}), (1360, 900, 1.2, ORANGE, {'walk': 960})], title='DIE DEUTSCHEN SAGEN: NEIN', bg='city')),
(813.3, lambda a, b: closeup(a, b, 'neutral', hud={'counter': ('9,5 KG', 'SCHOKOLADE PRO KOPF UND JAHR', .2, 170)})),
(818.2, R_(36, '36_schokolade_alltag.mp4', 'Chocolate en la vida diaria: alguien parte una tableta en la oficina o en casa.', 'Schokolade essen Alltag Büro, Tafel Schokolade brechen', STOCK,
        ov=[ov_lower('KEIN LUXUS', 'SCHOKOLADE GEHÖRT ZUM ALLTAG', .3)])),
(821.9, R_(37, '37_kunde_legt_schokolade_zurueck.mp4', 'Cliente toma una tableta, mira el precio y la devuelve al estante.', 'Kunde legt Schokolade zurück Regal, Preis zu teuer Supermarkt', STOCK,
        ov=[ov_text('DIE LEUTE KAUFEN WENIGER', 400, 140), ov_sticker('2 € oder mehr? Nein danke.', 1420, 860, 2.6)])),
(831.1, R_(54, '54_mondelez_produkte_regal_de.mp4', 'Estante alemán con tabletas de chocolate de marca (vista general, sin enfocar un precio).', 'Tafelschokolade Regal Deutschland Marken, Supermarkt Schokolade Auswahl', STOCK,
        ov=[ov_lower('LAUT LEBENSMITTEL ZEITUNG', 'MONDELĒZ • DEUTSCHLAND • 2025', .3)])),
(836.0, lambda a, b: stage(a, b, 'MONDELĒZ IN DEUTSCHLAND 2025', 'LAUT LEBENSMITTEL ZEITUNG', expr='focus', right=('ABSATZ SÜSSWAREN', 'MINUS', 'zweistelliger Rückgang', '#CE3859', .6))),
(841.5, lambda a, b: black(a, b, 'ZWEISTELLIG.', '', size=330, flash=True)),
(842.5, R_(38, '38_kakao_ernte_gut.mp4', 'Cosecha abundante de cacao, mazorcas maduras, trabajadores recolectando.', 'Kakaoernte reif, Kakaobauer Ernte gut', STOCK,
        ov=[ov_lower('2026', 'BESSERE KAKAOERNTEN', 6.0)])),
(855.1, lambda a, b: line(a, b, 'DER KAKAOPREIS STÜRZT AB', [.95, .85, .6, .35, .24], ['REKORD', '', '', '', '2026'], source='Börse ICE / dpa 2026', col='#54D999', marks=[(4, '-75 %', 1.4)])),
(860.8, R_(39, '39_discounter_preisschild_neu.mp4', 'Discounter: etiqueta de precio de tableta de chocolate de marca propia (0,89 €).', 'Discounter Eigenmarke Schokolade Preis, Preisschild Schokolade günstig', STOCK + ' / grabación propia',
        ov=[ov_text('0,99 € → 0,89 €', 480, 200), ov_lower('DISCOUNTER', 'SENKEN SOFORT DIE PREISE', .4)])),
(869.3, R_(55, '55_lindt_regal.mp4', 'Estante con chocolates Lindt en un súper alemán.', 'Lindt Schokolade Regal Supermarkt', STOCK,
        ov=[ov_text('LINDT SENKT PREISE', 540, 150)])),
(871.5, lambda a, b: stage(a, b, 'UND MONDELĒZ?', left=('LINDT', 'SENKT', 'einzelne Preise', '#1F9E6E', .3), right=('MONDELĒZ', '…', 'äußert sich nicht', '#CE3859', 2.0), expr='neutral')),
(875.6, lambda a, b: grid(a, b, items=[lbl(960, 480, 'KAKAO ↑  →  SCHOKOLADE ↑', 76, '#FFF4E6', .3), lbl(960, 720, 'KAKAO ↓  →  SCHWEIGEN', 76, '#CE3859', 2.6)], title='AUF DER ZUNGE ZERGEHEN LASSEN')),
(884.8, lambda a, b: bars2(a, b, 'TEURER ALS 2020', [('TAFELSCHOKOLADE', 67, '#E0622A'), ('RIEGEL & CO.', 78, '#CE3859')], source='Statistisches Bundesamt, Oktober 2026', unit=' %')),
(899.6, lambda a, b: line(a, b, 'MONDELĒZ EUROPA: PREISE', [.6, .75, .9, .95, .82], ['2023', '2024', '2025', 'Q2 26', 'Q3 26'], source='Mondelēz Q3 2026', col='#E0622A', marks=[(4, '-3,7 PKT.', 1.6)])),
(908.1, R_(40, '40_preise_senken_regal.mp4', 'Empleado de supermercado cambiando etiquetas de precio a la baja.', 'Mitarbeiter Preisschilder austauschen Supermarkt, Preissenkung', STOCK,
        ov=[ov_text('ZURÜCKRUDERN', 540, 220, t_in=2.4), ov_sticker('nicht aus Großzügigkeit', 1420, 860, 6.0)])),
(919.3, lambda a, b: closeup(a, b, 'focus', neural=True, hud={'corner': ('EIN LEISES SCHULDEINGESTÄNDNIS?', .1)})),
(924.8, R_(41, '41_fabrik_bern_bruennen.mp4', 'Fábrica de Toblerone en Bern-Brünnen (exterior) o material de prensa de la inversión de 2025.', 'Toblerone Fabrik Bern Brünnen, Mondelez Bern Investition 2025', MDLZ + ' / ' + STOCK,
        ov=[ov_lower('APRIL 2025', 'BERN-BRÜNNEN', .3), ov_text('65 MIO. FRANKEN', 540, 210, t_in=8.0)])),
(937.9, R_(56, '56_dreiecke_produktion_band.mp4', 'Triángulos de chocolate en la línea de producción (material de prensa o toma genérica de fábrica de chocolate).', 'Toblerone Produktion Fließband, Schokolade Dreiecke Produktion', MDLZ + ' / ' + STOCK,
        ov=[ov_text('KOMPETENZZENTRUM', 540, 170)])),
(942.9, lambda a, b: stage(a, b, 'KOMPETENZZENTRUM', 'BERN • WELTWEIT FÜR TOBLERONE', expr='smug', extra=[(swiss_cross(1600, 560, .8), .4, 'pop'), (factory(330, 860, .8, sign='BERN'), .3, 'pop')])),
(946.7, lambda a, b: black(a, b, '', 'DER TOBLERONE-SCHOKOLADE AUS BERN', count=lambda lt: str(int(min(90, 90 * min(1, lt / 1.2)))) + ' %')),
(954.7, lambda a, b: closeup(a, b, 'focus', neural=True, hud={'corner': ('MERK DIR DIESE ZAHL', .1)})),
(956.3, lambda a, b: iso(a, b, 'IM UMKEHRSCHLUSS', [('BERN', 90, PURPLE), ('BRATISLAVA', 10, '#CE3859')], card=('FÜR 10 %', 'DEN BERG', 'über 50 Jahre geopfert'), unit=' %')),
(967.0, lambda a, b: tob_scene(a, b, 'DAS VERSPROCHENE DETAIL', [full_bar(400, 660, 1.4, mount='fake', cross=True), (icon_line('search', 1500, 460, 1.3), .5, 'pop')], bg='black')),
(970.9, R_(42, '42_neue_packung_schweizerkreuz.jpg', 'Foto de prensa de la caja nueva con cruz suiza (2025). Moverla con zoom lento.', 'Toblerone Schweizerkreuz neue Verpackung 2025', MDLZ,
        ov=[ov_icon('circle', 760, 560, .6, 220), ov_sticker('nur Bern-Produkte', 1440, 860, 2.6), ov_text('NICHT AUF ALLE', 300, 140, t_in=6.0)])),
(978.1, lambda a, b: paper(a, b, 'DAS MATTERHORN?', items=[(mountain(960, 900, 1.3), .2, 'pop')], stamp=('KOMMT NICHT ZURÜCK', 1250, 760, 1.0), flash=False)),
(980.7, lambda a, b: quote(a, b, 'Ein Fehler? Keine Antwort.', 'Mondelēz auf Nachfrage', 'SRF 2025', col='#CE3859')),
(987.3, R_(57, '57_aufkleber_packung_kreuz.mp4', 'Manos pegando una etiqueta / caja nueva saliendo de la línea con una cruz suiza.', 'Verpackung Etikett aufkleben, Schokolade Verpackung Produktion', STOCK,
        ov=[ov_text('65 MIO. FRANKEN', 400, 170), ov_text('… FÜR EIN KREUZ', 600, 120, t_in=3.6)])),
(996.0, lambda a, b: stage(a, b, 'DAS SAGT EIGENTLICH ALLES', left=('INVESTITION', '65 MIO.', 'Franken für Vertrauen', '#D9A657', .3), right=('DER BERG', 'NEIN', 'kommt nicht zurück', '#CE3859', .6))),
(1000.8, lambda a, b: mapa(a, b, hi=('SK',), route=('Bern', 'Bratislava'), pins=('Bratislava',), title='DER PLAN MIT BRATISLAVA', sub='MÜSSTE EIN FEHLER SEIN', zoom=(1.6, 1.75, (.55, .5), (.56, .5)))),
(1005.2, lambda a, b: tob_scene(a, b, 'SOLANGE EIN RIEGEL IN DER SLOWAKEI LÄUFT …', [(factory(960, 800, 1.2, sign='BRATISLAVA'), .2, 'pop')], bg='stage')),
(1010.2, lambda a, b: black(a, b, 'DAS EIGENTLICHE KARMA', '', size=230, flash=True)),
(1013.4, R_(63, '63_toblerone_regal_nahaufnahme.mp4', 'Primer plano lento de varias Toblerone en un estante de tienda, foco que pasa de una a otra.', 'Toblerone Regal Nahaufnahme, Toblerone Supermarkt Regal Kamerafahrt', STOCK + ' / grabación propia',
        ov=[ov_text('EINE MARKE, DIE SICH ERKLÄREN MUSS', 540, 110)])),
(1016.9, lambda a, b: grid(a, b, items=[(swiss_cross(420, 520, .8), .1, 'pop'), lbl(1060, 540, 'EIN KREUZ – ABER NICHT ÜBERALL', 58, '#FFF4E6', .3),
                                       (mountain(420, 780, .45, fake=True), 3.1, 'pop'), lbl(1060, 760, 'EIN BERG – ABER NICHT DER ECHTE', 58, '#FFF4E6', 3.2),
                                       lbl(1060, 940, 'GEGRÜNDET – ABER NICHT VON DORT', 58, '#CE3859', 5.0)], title='HEUTE')),
(1024.8, lambda a, b: paper(a, b, 'EIN FALL FÜRS KLEINGEDRUCKTE', items=[lbl(960, 600, '* gegründet in der Schweiz', 64, '#5a4a3a', .5), lbl(960, 720, '* teilweise hergestellt in …', 64, '#7a2a1e', 1.6)], flash=False)),
(1031.1, R_(43, '43_alte_toblerone_nostalgie.mp4', 'Toblerone vieja/clásica, ambiente nostálgico (cocina, viaje familiar).', 'Toblerone Nostalgie, alte Schokolade Kindheit Erinnerung', STOCK,
        ov=[ov_text('100 JAHRE VERTRAUEN', 540, 170), ov_sticker('kein neues Logo kauft das zurück', 1400, 860, 2.6)])),
(1036.6, lambda a, b: stage(a, b, 'FAIRERWEISE', 'TOBLERONE IST NICHT IN GEFAHR', expr='neutral', left=('MARKE', 'WELTBEKANNT', '', '#1F9E6E', 1.2), right=('BERN', 'AUSGEBAUT', '', '#1F9E6E', 2.4))),
(1041.2, R_(44, '44_arbeiter_schokoladenfabrik.mp4', 'Trabajadores en una fábrica de chocolate (cascos, batas), trabajando con cuidado.', 'Arbeiter Schokoladenfabrik, Mitarbeiter Lebensmittelproduktion', STOCK,
        ov=[ov_lower('MENSCHEN', 'IN BERN GENAUSO WIE IN BRATISLAVA', .5)])),
(1050.7, R_(45, '45_premium_schokolade_boutique.mp4', 'Chocolatería de lujo / estantería premium con chocolates caros.', 'Premium Schokolade Boutique, Luxus Pralinen Regal', STOCK,
        ov=[ov_text('PREMIUM?', 540, 260, t_in=2.0), ov_sticker('teurer, edler, hochwertiger', 1400, 860, 7.2)])),
(1060.7, lambda a, b: stage(a, b, 'PREMIUM FUNKTIONIERT NUR …', '… WENN DIE KUNDEN DIR GLAUBEN', expr='focus')),
(1063.7, lambda a, b: grid(a, b, items=[gaps_bar(160, 560, .55, .2), (mountain(960, 760, .6, fake=True), 2.4, 'pop'), (icon_line('wall', 1600, 640, 1.0, '#CE3859'), 5.0, 'pop'),
                                       lbl(390, 820, 'LÜCKEN', 52, '#F3D9A4', .4), lbl(960, 860, 'ERFUNDENER BERG', 52, '#F3D9A4', 2.6), lbl(1600, 860, 'PREISMAUER', 52, '#F3D9A4', 5.2)], title='UND JETZT PREMIUM?')),
(1073.9, lambda a, b: line(a, b, 'UND WENN DER KAKAO WIEDER STEIGT?', [.3, .25, .3, .55, .8], ['', '', '', '', '?'], col='#E0622A')),
(1076.7, lambda a, b: closeup(a, b, 'focus', hud={'corner': ('WIEDER ZUR SCHERE?', .1)})),
(1079.1, lambda a, b: stage(a, b, 'KAUFST DU NOCH TOBLERONE?', expr='smug')),
(1083.5, R_(58, '58_handy_kommentar_tippen.mp4', 'Primer plano de manos escribiendo un comentario en el celular.', 'Handy tippen Kommentar Nahaufnahme, Smartphone schreiben Hände', STOCK,
        ov=[btn('com', .4), ov_sticker('Lücken? Berg? Preis?', 1420, 300, 1.2, bg='#F3D9A4')])),
(1089.5, lambda a, b: _btn(stage(a, b, 'SCHREIB ES IN DIE KOMMENTARE', 'ICH LESE ALLE ANTWORTEN', expr='smug'), 'com', .4)),
(1101.6, R_(59, '59_sportwagen_landstrasse.mp4', 'Deportivo genérico en carretera de montaña (sin logo visible, sin decir la marca).', 'Sportwagen Landstraße Drohne, Sportwagen Kurve Berge', STOCK,
        ov=[ov_text('NÄCHSTES VIDEO', 300, 120), ov_text('GEWINN: -90 %', 560, 200, t_in=4.6)])),
(1095.9, lambda a, b: _btn(stage(a, b, 'NÄCHSTES VIDEO', 'EIN SPORTWAGEN • GEWINN -90 %', mascot=False, extra=[(car(960, 640, 1.3), .4, 'pop'), lbl(1500, 420, '?', 200, '#D9A657', 1.0)]), 'sub', .4)),
(1111.7, lambda a, b: figs(a, b, [(300, 900, 1.2, ORANGE, {'walk': 1100})], bg='air', hud={'lower': ('FLUGHAFEN', 'KURZ VOR DEM ABFLUG', .3)})),
(1116.8, R_(46, '46_reisender_dreht_packung.mp4', 'Viajero en el duty free toma una Toblerone y la gira buscando algo en la caja.', 'Reisender Flughafen Schokolade umdrehen, Duty Free Toblerone', STOCK + ' / grabación propia',
        ov=[ov_sticker('Wo ist der Berg?', 1440, 860, 1.6)])),
(1122.7, lambda a, b: paper(a, b, 'ER SUCHT DEN BERG', items=[(mountain(960, 900, 1.3, bear=True), .2, 'pop')], flash=False)),
(1129.0, R_(60, '60_packung_established_nah.jpg', 'Primer plano del texto "Established in Switzerland" en la caja nueva (foto de prensa, con zoom lento).', 'Toblerone Established in Switzerland Verpackung', MDLZ,
        ov=[ov_text('ESTABLISHED.', 360, 160), ov_text('GEGRÜNDET.', 540, 160, t_in=4.0), ov_text('NICHT HERGESTELLT.', 720, 160, t_in=6.0, col='#CE3859')])),
(1137.9, lambda a, b: paper(a, b, 'EIN STÜCK SCHWEIZ', kicker='TOBLERONE HAT EINMAL VERSPROCHEN', items=[full_bar(310, 700, 1.45, mount='fake', cross=True)], stamp=('MEISTENS.', 1360, 860, 4.2), flash=False)),
(1145.0, lambda a, b: black(a, b, 'SELBST SCHULD', 'KEIN UNTERNEHMEN FÄLLT ZUFÄLLIG', size=300, flash=True)),
]

def _btn(sh, kind, t_in):
    sh.screen.append(btn(kind, t_in)); sh.sub_btn = kind; return sh
def _sub(sh, t_in):
    return _btn(sh, 'sub', t_in)

KARMA_T = (52.5, 670.3, 1010.2)
def build(mg_on=True):
    SH.sort(key=lambda e: e[0])
    shots = []
    for i, (t0, fn) in enumerate(SH):
        t1 = SH[i + 1][0] if i + 1 < len(SH) else END
        shots.append(fn(t0, t1))
    if mg_on:
        import mg, json
        mg.apply(shots, json.load(open('/home/claude/de/tob/words.json')), hook_end=END + 1)
    return shots

if __name__ == '__main__':
    sh = build()
    real_t = sum(s.t1 - s.t0 for s in sh if getattr(s, 'real', None))
    print(len(sh), 'planos ·', sum(1 for s in sh if getattr(s, 'real', None)), 'huecos reales ·', round(real_t), 's reales =', round(100 * real_t / END, 1), '%')
    first8 = [s for s in sh if s.t0 < 480]
    print('primeros 8 min:', len(first8), 'planos; duración media', round(480 / len(first8), 2), 's')

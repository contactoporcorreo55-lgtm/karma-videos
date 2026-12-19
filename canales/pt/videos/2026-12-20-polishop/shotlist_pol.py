# Guion de planos — Bem Feito · Polishop (20-dic-2026) · 60% Claude / 40% editor · estándar dopamínico (ref. Prime DE)
# (base: Doritos) (18-dic-2026). Reparto pedido: ~35% material real del editor / ~65% Claude
# (fondos, formato 2D HUMANO, gráficas, mapas, contadores). Primeros 8 min con máxima densidad (cortes de ~2,5 s).
import engine
from scenes_dor import *
from anchors import find
from mgkit import *
from polkit import *
counter_card = counter_hero; stamps_should_be = None
engine.DENSE_UNTIL = 480.0
engine.VARY = dict(seed=2012, zones=[(300, 2.2), (600, 2.9), (900, 3.6), (99999, 3.2)], lo=1.3, hi=4.8)

P = "Pexels/Pixabay (licencia libre)"; PROP = "Grabación propia del editor"; WM = "Wikimedia Commons (revisar licencia CC)"
KIT = "Sala de prensa Polishop (crédito 'Polishop/Divulgação')"
IMP, DES, OPC = 'IMPRESCINDIBLE', 'DESEABLE', 'OPCIONAL'

def RM(key, ext, desc, search, src, prio, *ov):
    def f(a, b, num):
        return real_slot(a, b, num, f'{num}_{key}.{ext}', desc, list(ov))
    f.spec = dict(key=key, ext=ext, desc=desc, search=search, src=src, prio=prio)
    return f
CUTS = {}
def CUT(key, desc, search, src):
    CUTS.setdefault(key, dict(desc=desc, search=search, src=src)); return f'RECORTE_{key}.png'

def held_bag(col='#e8452c'): return f'<g transform="translate(30,-200) scale(.28)">' + bag(0, 0, 1, col) + '</g>'
def C(x=900, face='smile', arm='down', extra='', s=1.5, shirt=GREEN, flip=False, y=900, **k):
    return Stander(x, y, s, shirt, face=face, arm=arm, extra=extra, flip=flip, **k)
def EX(x, face='sly', flip=False, s=1.3, y=900, col=CORAL, extra=None, **k):
    return Stander(x, y, s, col, face=face, arm='down', extra=extra if extra is not None else tie('#ffd9dc'), flip=flip, **k)
def G(x, face='neutral', flip=False, s=1.2, y=900, col=None, **k):
    return Stander(x, y, s, col or R.choice(GREYS + ['#5a6b66', '#4b5d58']), face=face, flip=flip, **k)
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
def TR(fn, kind):
    """marca a transição de entrada (whip / glitch)"""
    if hasattr(fn, 'spec'): return fn
    def g(a, b):
        sh = fn(a, b); sh.trans = kind; return sh
    return g
SUB = lambda t: btn_layer('sub', t); COM = lambda t: btn_layer('com', t)
T = ov_text; ST = ov_sticker; IC = ov_icon; LO = ov_lower
def CO(txt, t=.2): return ov_hud(corner=(txt, t))
def pct(v, d=0, pre='', suf='%'):
    s = f'{v:.{d}f}'.replace('.', ','); return f'{pre}{s}{suf}'

# ---------- fábricas próprias do Doritos ----------
_CHIP = {}
def with_rain(sh, n=12, seed=1):
    sh.layers.insert(0, chip_rain(n, seed)); return sh
def chip_rain(n=14, seed=3, speed=1.0):
    if 'img' not in _CHIP: _CHIP['img'] = svg_layer(chip(960, 540, 1.0))['img']
    rg = np.random.default_rng(seed)
    X = rg.uniform(80, 2030, n); Y0 = rg.uniform(-200, 1200, n); V = rg.uniform(90, 260, n) * speed; S = rg.uniform(.45, 1.1, n); W0 = rg.uniform(-90, 90, n); A0 = rg.uniform(0, 360, n)
    def f(img, lt, dur):
        base = _CHIP['img']
        for i in range(n):
            s = S[i]; h, w = base.shape[:2]; big = int(max(w, h) * s * 1.5) + 4
            M = cv2.getRotationMatrix2D((w / 2, h / 2), A0[i] + W0[i] * lt, s); M[0, 2] += big / 2 - w / 2; M[1, 2] += big / 2 - h / 2
            t = cv2.warpAffine(base, M, (big, big), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
            y = (Y0[i] + V[i] * lt) % 1400 - 150
            blend(img, t, X[i] - big / 2, y - big / 2, min(1, lt / .3))
    return Fn(f)

def chapter(t0, t1, num, title, bg='filme'):
    plate = plate_tex(bg, dark=.6 if bg == 'mapa' else 1.0) if bg in ('filme', 'papel', 'mapa') else bgplate(bg)
    ink = '#1f2a25' if bg == 'papel' else '#f3fff9'; acc = '#c0392b' if bg == 'papel' else '#FFD23F'
    D = .85
    lays = [L(f'<text x="960" y="330" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="40" letter-spacing="14" fill="{acc}">ERRO NÚMERO</text>', D + .05, 'up'),
            L(f'<text x="960" y="640" text-anchor="middle" font-family="Anton" font-size="330" fill="{ink}">{num}</text>', D + .15, 'stamp'),
            L(f'<text x="960" y="820" text-anchor="middle" font-family="Anton" font-size="84" fill="{acc}">{title}</text>', D + .7, 'up'),
            fn_underline(560, 1360, 860, acc, D + 1.0), countdown_fn(D)]
    sh = Shot(t0, t1, plate, lays, cam=(1.06, 1.0, (.5, .5), (.5, .5)), flash=True); sh.kind = 'paper'; sh.nosplit = True; sh.bgname = bg; return sh

def quote(t0, t1, lines, source, bg='papel', col=None):
    plate = plate_tex(bg, dark=.6 if bg == 'mapa' else 1.0)
    ink = col or ('#1f2a25' if bg == 'papel' else '#f3fff9')
    lays = [L(f'<text x="250" y="330" font-family="DM Serif Display" font-size="260" fill="{"#c0392b" if bg=="papel" else "#3DFFB0"}">“</text>', 0, 'pop')]
    y0 = 430
    for i, ln in enumerate(lines):
        lays.append(L(f'<text x="960" y="{y0+i*100}" text-anchor="middle" font-family="DM Serif Display" font-size="78" fill="{ink}">{ln}</text>', .25 + i * .55, 'up'))
    lays.append(L(f'<text x="960" y="{y0+len(lines)*100+40}" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="30" letter-spacing="6" fill="{"#0b6b47" if bg=="papel" else "#9dffd0"}">— {source}</text>', .3 + len(lines) * .55, 'fade'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5))); sh.kind = 'datacard'; return sh

def tagshot(t0, t1, price, sub, bg='filme', kicker='', chips=True, flash=False):
    plate = plate_tex(bg, dark=.6 if bg == 'mapa' else 1.0)
    lays = []
    if chips: lays.append(chip_rain(14, int(t0)))
    lays.append(L(pricetag(960, 560, 1.7, price, sub), .1, 'stamp'))
    if kicker: lays.append(L(f'<text x="960" y="150" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="34" letter-spacing="10" fill="#FFD23F">{kicker}</text>', .4, 'fade'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.12, (.5, .5), (.5, .54)), flash=flash); sh.kind = 'datacard'; return sh

def phone_post(t0, t1, text_lines, user='@alguem_no_brasil', likes='48,2 MIL', kicker='11 DE JUNHO DE 2022', price='R$ 21,99', sub='2x SEM JUROS'):
    """post fictício genérico (sem logo de rede social)"""
    plate = plate_tex('filme')
    body = phone(960, 540, 1.95)
    card = (f'<g><circle cx="790" cy="190" r="30" fill="#2FD690"/><text x="836" y="184" font-family="Montserrat" font-weight="800" font-size="30" fill="#f2fff8">{user}</text>'
            f'<text x="836" y="218" font-family="Montserrat" font-weight="600" font-size="22" fill="#8fb9aa">agora</text></g>')
    txt = ''.join(f'<text x="760" y="{290+i*44}" font-family="Montserrat" font-weight="700" font-size="34" fill="#eafff3">{l}</text>' for i, l in enumerate(text_lines))
    tag = f'<g transform="translate(960,{560+44*max(0,len(text_lines)-2)}) scale(.82)">' + pricetag(0, 0, 1, price, sub) + '</g>'
    foot = (f'<g><path d="M770,{870} q0,-22 22,-22 q22,0 22,22 q0,22 -22,40 q-22,-18 -22,-40z" fill="#FF4F5E"/>'
            f'<text x="830" y="882" font-family="Montserrat" font-weight="800" font-size="30" fill="#ffd9dc">{likes}</text></g>')
    lays = [L(body, 0, 'up', .35), L(card, .25, 'fade'), L(txt, .45, 'up'), L(tag, .8, 'pop'), L(foot, 1.3, 'pop')]
    lays.append(L(f'<text x="330" y="160" font-family="Space Grotesk Light" font-weight="700" font-size="30" letter-spacing="8" fill="#FFD23F">{kicker}</text>', .2, 'fade'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.1, (.5, .5), (.5, .55))); sh.kind = 'scene'; return sh

def stamps_old(t0, t1, title, items, bg='grid', kicker='', strike=False, cols=None):
    """lista de carimbos/stickers (2D) em fundo do editor"""
    ink = '#1f2a25' if bg == 'papel' else '#f3fff9'
    texts = []
    n = len(items)
    for i, it in enumerate(items):
        y = 360 + i * (560 / max(1, n - 1 if n > 1 else 1)) if n > 1 else 560
        c = (cols[i] if cols else ('#c0392b' if bg == 'papel' else ['#3DFFB0', '#FFD23F', '#E6FF3C', '#FF4F5E', '#8B5CF6'][i % 5]))
        texts.append((bigtxt(960, y + 30, it, 84 if n > 3 else 104, c), .3 + i * .5, 'stamp'))
        if strike: texts.append((f'<path d="M{960-36*len(it)},{y} H{960+36*len(it)}" stroke="#FF4F5E" stroke-width="12"/>', .55 + i * .5, 'wipe'))
    return board(t0, t1, bg, title, kicker, [], texts)

def chips_minus(t0, t1, bg='grid', label='−5 SALGADINHOS', lcol='#FFD23F'):
    plate = bgplate(bg) if bg not in ('papel', 'filme', 'mapa') else plate_tex(bg)
    lays = []
    for i in range(5):
        x = 360 + i * 300
        lays.append(L(chip(x, 520, 1.6, R.uniform(-20, 20)), .2 + i * .25, 'pop'))
        lays.append(L(f'<path d="M{x-90},430 L{x+90},610 M{x+90},430 L{x-90},610" stroke="#FF4F5E" stroke-width="16" stroke-linecap="round"/>', 1.6 + i * .18, 'stamp'))
    lays.append(L(bigtxt(960, 860, label, 110, lcol), 1.2, 'up'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .5))); sh.kind = 'bars'; return sh

def versus(t0, t1, l, r, bg='grid', title='', kicker=''):
    return board(t0, t1, bg, title, kicker, [(230, 330, 560, 460, l, .2), (1130, 330, 560, 460, r, .6)],
                 [(bigtxt(960, 620, 'VS', 150, '#FFD23F'), .45, 'stamp')])

stamps = stamps_mg; bars = bars_mg; brmap = brmap_mg; eumap = eumap_mg

def chairs_row(highlight_empty=False):
    o = ''.join(chair_svg(560 + i * 200, 640, .75) for i in range(5))
    if highlight_empty:
        o += '<g transform="translate(1360,560)"><path d="M-90,-90 L90,90 M90,-90 L-90,90" stroke="#FF4F5E" stroke-width="18" stroke-linecap="round"/></g>'
    return o
def search_svg():
    return icon('bank', 820, 620, 1.1, MENTA_) + icon('magnifier', 1110, 560, .9, AMAR_)
def wifi_svg(x, y):
    return f'<g transform="translate({x},{y})" fill="none" stroke="#3DFFB0" stroke-width="12" stroke-linecap="round" filter="url(#glow)"><path d="M-80,-20 Q0,-90 80,-20"/><path d="M-50,10 Q0,-35 50,10"/><circle cx="0" cy="40" r="10" fill="#3DFFB0"/></g>'
def magic_tv():
    return tv_svg(960, 620, 1.3, content=sparkle(0, 0, 150, AMAR_, 16) + '<text y="20" text-anchor="middle" font-family="Anton" font-size="70" fill="#FFD23F">✦</text>')
def thousands(v): return f'{int(v):,}'.replace(',', '.') + '+'

S = [
# ================= GANCHO 0:00–1:22 (máxima densidad) =================
("Maio de 2024", RM('forum_justica_sp', 'jpg', 'Fachada de un fórum / tribunal de justicia en São Paulo (foto libre, sin personas identificables).', 'Fórum João Mendes Júnior São Paulo fachada', WM, IMP, T('MAIO DE 2024', 540, 190, col='#FFD23F'), ST('São Paulo', 1450, 820, t_in=.6))),
("Segundo o Portal Metrópoles", lambda a, b: stamp_icon(a, b, 'JUSTIÇA DE SÃO PAULO', 'law', 'COBRANÇA')),
("fez uma busca nas contas bancárias", lambda a, b: prop_scene(a, b, 'BUSCA NAS CONTAS', search_svg(), 'PROCESSO DE COBRANÇA', sticker='ordem da Justiça')),
("de um dos empresários mais conhecidos", lambda a, b: prop_scene(a, b, 'UM EMPRESÁRIO DA TV', tv_svg(960, 620, 1.3, content='<text y="25" text-anchor="middle" font-family="Anton" font-size="90" fill="#3DFFB0">?</text>'), 'DOS MAIS CONHECIDOS DO BRASIL')),
("A dívida cobrada passava de", lambda a, b: counter_card(a, b, 0, 24, 'R$ {} MILHÕES', 'A DÍVIDA COBRADA', 'MAIS DE', bg='filme')),
("O sistema devolve o resultado", lambda a, b: prop_scene(a, b, 'O RESULTADO…', icon('magnifier', 960, 600, 1.6, AMAR_), 'O SISTEMA RESPONDE')),
("Foi tudo o que a busca encontrou", lambda a, b: counter_card(a, b, 0, 30, 'R$ {},00', 'FOI TUDO O QUE A BUSCA ENCONTROU', col='#FF4F5E', bg='filme', dur=1.0, flash=True)),
("O nome do empresário", lambda a, b: withscreen(lambda a2, b2: closeup_word(a2, b2, 'stage', 'neutral', 'APPOLINÁRIO', AMAR_), LO('JOÃO APPOLINÁRIO', 'FUNDADOR DA POLISHOP'))(a, b)),
("o fundador da Polishop", lambda a, b: prop_scene(a, b, 'O FUNDADOR DA POLISHOP', store_svg(960, 640, 1.1), 'A LOJA DA TV')),
("durante oito temporadas", lambda a, b: prop_scene(a, b, '8 TEMPORADAS', chairs_row(), 'SHARK TANK BRASIL', sticker='na cadeira de jurado')),
("decidindo quais empreendedores", RM('estudio_tv_generico', 'mp4', 'Estudio de TV genérico con luces y cámaras (banco de imágenes), sin logos ni programas reconocibles.', 'estúdio de TV luzes câmeras; tv studio set', P, IMP, T('QUEM MERECE O DINHEIRO?', 540, 160, col='#FFD23F'))),
("E sabe quem estava cobrando", lambda a, b: hero(a, b, '?', 'QUEM ESTAVA COBRANDO', 'magnifier', AMAR_, size=380)),
("A Versúni", lambda a, b: board(a, b, 'papel', 'QUEM COBRAVA', 'A FABRICANTE', [], [(badge_svg(620, 560, 1.1, 'VERSÚNI', '#1d3a33', '#ffffff', '#3DFFB0'), .2, 'pop'), ('<path d="M900,560 H1050" stroke="#c0392b" stroke-width="14"/><path d="M1030,525 l40,35 l-40,35" stroke="#c0392b" stroke-width="14" fill="none"/>', .6, 'wipe'), (badge_svg(1380, 560, 1.0, 'PHILIPS WALITA', '#0d2a6b', '#ffffff', '#6ab7ff'), .9, 'pop')])),
("a mesma marca da Air Fryer", RM('airfryer_cozinha', 'mp4', 'Air fryer en una cocina: se abre la canasta con papas doradas (banco o grabación propia, sin marca visible si es posible).', 'air fryer cozinha batata; air fryer cooking', P + ' · ' + PROP, IMP, T('A FEBRE DA AIR FRYER', 540, 160, col='#FFD23F'), ST('a mesma marca', 1450, 820, t_in=.8))),
("Hoje eu vou te contar", RM('tv_madrugada_sala', 'mp4', 'Sala oscura de madrugada iluminada solo por una TV encendida (pantalla sin contenido reconocible).', 'televisão ligada sala escura madrugada', P + ' · ' + PROP, IMP, T('A LOJA QUE VENDIA O FUTURO', 540, 140))),
("ficou presa no passado", lambda a, b: neon(a, b, 'down', 'Vendia o futuro.', 'Ficou no passado.', CORAL)),
("São três erros", TR(lambda a, b: hero(a, b, '3 ERROS', 'E TODOS VOLTARAM', 'warn', CORAL_), 'whip')),
("em forma de karma", TR(lambda a, b: title_card(a, b, 'KARMA', 'grid'), 'glitch')),
("E fica até o final", lambda a, b: quote(a, b, ['UMA FRASE.', 'CINCO PALAVRAS.'], 'NO FINAL DO VÍDEO', bg='filme')),
("Cinco palavras", lambda a, b: counter_card(a, b, 0, 5, '{} PALAVRAS', 'QUE EXPLICAM A HISTÓRIA INTEIRA', 'MAIO DE 2026', bg='mapa')),
("qualquer balanço", RM('balanco_papeis_calculadora', 'mp4', 'Manos con calculadora sobre papeles de balance financiero (banco).', 'balanço financeiro calculadora mãos', P, DES, T('MELHOR QUE QUALQUER BALANÇO', 540, 140))),
("Mas antes, uma pergunta", TR(lambda a, b: hero(a, b, '?', 'UMA PERGUNTA', 'magnifier', AMAR_, size=380), 'whip')),
("Como é que a empresa que ensinou", lambda a, b: side_cards(a, b, 'ENSINOU A DESEJAR', ('A POLISHOP', 'ENSINOU', 'A DESEJAR', MENTA_), ('O CLIENTE', 'APRENDEU', 'A COMPARAR', CORAL_), 'bust')),
("foi derrotada justamente por esse cliente", RM('cliente_celular_loja', 'mp4', 'Cliente (sin cara) mirando su celular dentro de una tienda de electrodomésticos.', 'cliente celular loja eletrodomésticos', PROP + ' · ' + P, IMP, T('DERROTADA PELO CLIENTE', 540, 160, col='#FF4F5E'))),
# ================= ORIGEM 1:22–2:59 =================
("Anos 90. Numa viagem", TR(lambda a, b: film(a, b, 'ANOS 90', 'UMA VIAGEM AOS EUA', 'PLAY', '', flash=False), 'glitch')),
("aos Estados Unidos", lambda a, b: usmap(a, b, 'VIAGEM AOS EUA', 'ANOS 90')),
("conhece uma dieta americana", lambda a, b: prop_scene(a, b, '7 DIAS', bag_svg(960, 620, 1.2, '#14B8A6', 'DIETA', '#ffffff', '#0b2a2e', '#E6FF3C', '7 DIAS'), 'A PROMESSA', sticker='resultado em 7 dias')),
("Traz o produto para o Brasil", lambda a, b: brmap(a, b, 'BRASIL', 'sp')),
("com o ex-piloto", RM('carro_corrida_antigo', 'jpg', 'Auto de carreras de época (años 70–80), foto libre, sin piloto identificable.', 'carro fórmula 1 antigo foto; vintage race car', WM, IMP, LO('EMERSON FITTIPALDI', 'SÓCIO E GAROTO-PROPAGANDA'))),
("Os especialistas de marketing", lambda a, b: scene(a, b, 'room', [EX(620, 'sly'), EX(1300, 'angry', True, col='#FF8A3D')], [(bubble(960, 250, 'NÃO VAI DAR CERTO', size=40), .3)])),
("Caixa grande", lambda a, b: seq(a, b, 'OS "PROBLEMAS"', [('box', 'CAIXA GRANDE'), ('tag', 'PREÇO ERRADO'), ('phone', 'VENDA À DISTÂNCIA')], 'filme')),
("Deu certo", TR(lambda a, b: hero(a, b, 'DEU CERTO', 'E VIROU UMA LIÇÃO', 'up', MENTA_), 'whip')),
("Tem produto que não se vende", lambda a, b: side_cards(a, b, 'A LIÇÃO', ('NA PRATELEIRA', 'NÃO VENDE', 'PARADO', CORAL_), ('DEMONSTRADO', 'VENDE', 'NA TELA', MENTA_), 'bust')),
("Em 1999", lambda a, b: hero(a, b, '1999', 'NASCE A POLISHOP', 'store', AMAR_, flash=True)),
("Comerciais longos", lambda a, b: prop_scene(a, b, 'COMERCIAIS LONGOS', tv_svg(960, 620, 1.3, content=tv_ad()), 'VÁRIOS MINUTOS', sticker='um produto só')),
("O grill do George Foreman", RM('grill_gordura_escorrendo', 'mp4', 'Grill eléctrico cocinando carne, la grasa escurriendo por la bandeja (banco, sin marca visible).', 'grill elétrico gordura escorrendo; electric grill fat draining', P, IMP, T('O GRILL', 540, 170, col='#FFD23F'), ST('a gordura escorrendo', 1420, 820, t_in=.7))),
("um dos maiores", lambda a, b: hero(a, b, 'SUCESSO', 'UM DOS MAIORES DA EMPRESA', 'chart', LIMA_)),
("A panela onde nada grudava", RM('panela_ovo_deslizando', 'mp4', 'Huevo frito deslizándose en una sartén antiadherente (banco o grabación propia).', 'ovo deslizando frigideira antiaderente', P + ' · ' + PROP, IMP, T('NADA GRUDA', 540, 170))),
("O telefone na tela", lambda a, b: prop_scene(a, b, 'LIGUE JÁ!', tv_svg(960, 620, 1.3, content=tv_ad('10x SEM JUROS', '0800 000 0000')), 'O TELEFONE NA TELA')),
("o parcelamento no cartão", RM('cartao_credito_maquininha', 'mp4', 'Tarjeta de crédito entrando en una maquinita; pantalla con "10x" (sin banco visible).', 'cartão de crédito maquininha parcelado', PROP + ' · ' + P, IMP, T('EM 10X NO CARTÃO', 540, 160, col='#E6FF3C'))),
("as primeiras dez lojas", lambda a, b: prop_scene(a, b, '2003', mall_svg(960, 660, .95), 'AS PRIMEIRAS 10 LOJAS', sticker='nos shoppings')),
("Agora você podia ver ao vivo", RM('loja_demonstracao_shopping', 'mp4', 'Tienda de electrodomésticos en un shopping con pantallas y un vendedor demostrando un producto (banco, sin logos).', 'loja demonstração produto shopping vendedor', P, IMP, T('AO VIVO', 540, 170, col='#FFD23F'), ST('o que viu na TV', 1450, 820, t_in=.8))),
("Em 2016, o dono virou celebridade", lambda a, b: prop_scene(a, b, '2016', chairs_row(), 'O DONO VIROU CELEBRIDADE', sticker='elenco fixo')),
("Entrou para o elenco fixo", RM('estudio_tv_luzes', 'mp4', 'Plató de televisión con focos encendiéndose (banco).', 'estúdio de televisão luzes acendendo', P, IMP, LO('SHARK TANK BRASIL', 'ELENCO FIXO A PARTIR DE 2016'))),
("E no auge", lambda a, b: counter_card(a, b, 0, 280, '{} LOJAS', 'NO AUGE', 'CERCA DE', bg='mapa', flash=True)),
("3 mil funcionários", lambda a, b: counter_card(a, b, 0, 3000, thousands, 'FUNCIONÁRIOS', bg='mapa', col='#3DFFB0')),
("Guarda esse número, 280", lambda a, b: film(a, b, '280', 'GUARDA ESSE NÚMERO', 'REC', 'LOJAS', flash=True)),
("No final do vídeo, eu vou te mostrar", lambda a, b: side_cards(a, b, 'PROMETIDO × ENTREGUE', ('2026', 'PROMETEU', '?', AMAR_), ('2026', 'ENTREGOU', '?', CORAL_), 'bust')),
("Se você gosta de entender", withscreen(RM('shopping_corredor_movimento', 'mp4', 'Corredor de shopping con gente caminando (time-lapse o cámara lenta, sin caras en primer plano).', 'shopping center corredor pessoas time lapse', P, IMP, CO('TODA SEMANA, UM KARMA')), SUB(1.2))),
# ================= ERRO 1 (película) 2:59–5:18 =================
("Erro número 1", lambda a, b: chapter(a, b, '1', 'COBRAR PELA NOVIDADE', 'grid')),
("O modelo da Polishop tinha uma base", lambda a, b: neon(a, b, 'bar', 'Uma base', 'invisível.', LIMA)),
("o cliente brasileiro não tinha como comparar", lambda a, b: side_cards(a, b, 'SEM COMO COMPARAR', ('NA TV', 'VIU', 'DE MADRUGADA', AMAR_), ('NO SHOPPING', 'COMPROU', 'E PRONTO', MENTA_), 'bust')),
("Não existia um aplicativo", lambda a, b: prop_scene(a, b, 'SEM APLICATIVO', phone(960, 600, 1.3) + '<g transform="translate(960,600)"><path d="M-170,-170 L170,170 M170,-170 L-170,170" stroke="#FF4F5E" stroke-width="22" stroke-linecap="round"/></g>', 'NENHUM COMPARADOR NO BOLSO')),
("Nesse mundo, faz sentido cobrar caro", RM('vitrine_loja_eletro', 'mp4', 'Vitrina iluminada de tienda de electrodomésticos con etiquetas de precio altas (sin logos).', 'vitrine loja eletrodomésticos preço', P + ' · ' + PROP, IMP, T('COBRAR CARO', 540, 170, col='#FFD23F'))),
("O cliente não está pagando só pelo produto", lambda a, b: seq(a, b, 'O CLIENTE PAGAVA POR', [('box', 'O PRODUTO'), ('magnifier', 'A DESCOBERTA')], 'grid')),
("E o próprio Appolinário resumia", lambda a, b: withscreen(lambda a2, b2: closeup_word(a2, b2, 'stage', 'smile', '2020', AMAR_), LO('O FUNDADOR', 'ENTREVISTA · 2020'))(a, b)),
("Produto tem preço", lambda a, b: quote(a, b, ['PRODUTO TEM PREÇO.', 'BENEFÍCIO TEM VALOR.'], 'JOÃO APPOLINÁRIO · 2020')),
("O problema é que toda novidade", lambda a, b: prop_scene(a, b, 'PRAZO DE VALIDADE', calendar_svg(960, 620, 1.5, 'VENCE'), 'TODA NOVIDADE TEM')),
("Pega o exemplo mais famoso", lambda a, b: prop_scene(a, b, 'A AIR FRYER', airfryer_svg(960, 640, 1.3), 'O EXEMPLO MAIS FAMOSO')),
("se orgulha de ter sido pioneira", RM('airfryer_cesto_batata', 'mp4', 'Canasta de air fryer saliendo con papas doradas, cámara lenta (banco o propia).', 'air fryer cesto batata frita', P + ' · ' + PROP, IMP, T('PIONEIRA', 540, 170, col='#FFD23F'), ST('no Brasil', 1450, 820, t_in=.7))),
("de verdade a criar essa febre", lambda a, b: hero(a, b, 'FEBRE', 'A AIR FRYER NO BRASIL', 'fire', CORAL_)),
("Mas olha o que aconteceu depois", TR(lambda a, b: film(a, b, 'FEV/22', 'O LANÇAMENTO', 'PLAY', '', flash=False), 'whip')),
("a primeira Air Fryer conectada", lambda a, b: prop_scene(a, b, 'A PRIMEIRA CONECTADA', airfryer_svg(960, 660, 1.2) + wifi_svg(1300, 380), 'WI-FI E COMANDO DE VOZ', sticker='exclusiva')),
("Preço à vista", lambda a, b: tagshot(a, b, 'R$ 1.899', 'AIR FRYER CONECTADA'[:9], kicker='PHILIPS WALITA · FEV 2022', chips=False)),
("Hoje, uma Air Fryer da mesma marca", lambda a, b: side_cards(a, b, 'A MESMA MARCA', ('2022', 'R$ 1.899', 'CONECTADA', CORAL_), ('HOJE', '−R$ 700', 'MENOS DE R$ 700', MENTA_), airfryer_svg(960, 650, .9))),
("E existem dezenas de marcas", RM('prateleira_airfryers_varias', 'mp4', 'Estante de tienda con muchas air fryers de distintas marcas y precios.', 'prateleira várias air fryers loja', PROP + ' · ' + P, IMP, T('DEZENAS DE MARCAS', 540, 160))),
("A Air Fryer deixou de ser inovação", lambda a, b: side_cards(a, b, 'VIROU COMUM', ('ANTES', 'INOVAÇÃO', 'NOVIDADE', AMAR_), ('HOJE', 'COMUM', 'COMO LIQUIDIFICADOR', MENTA_), airfryer_svg(960, 650, .9))),
("E quando o produto vira comum", lambda a, b: seq(a, b, 'O CLIENTE PASSA A PAGAR', [('magnifier', 'DESCOBERTA ✗'), ('box', 'SÓ O PRODUTO ✓')], 'filme')),
("E aí veio a cena", TR(lambda a, b: film(a, b, '!', 'A CENA QUE NINGUÉM QUERIA VER', 'REC', '', flash=False), 'glitch')),
("O cliente entrava na loja", RM('cliente_assiste_demonstracao', 'mp4', 'Cliente de espaldas mirando una demostración de un producto de cocina en una tienda.', 'cliente assistindo demonstração loja', P + ' · ' + PROP, IMP, T('A DEMONSTRAÇÃO', 540, 160))),
("e tirava o celular do bolso", lambda a, b: prop_scene(a, b, 'O CELULAR', phone_price(960, 620, 1.0), 'NO CORREDOR DO SHOPPING')),
("Ali mesmo, no corredor", RM('celular_comparando_preco', 'mp4', 'Primer plano: mano con celular buscando precios dentro de una tienda (pantalla genérica).', 'celular pesquisando preço dentro da loja', PROP, IMP, T('ALI MESMO', 540, 170, col='#FF4F5E'))),
("Pensa na conta que isso cria", lambda a, b: seq(a, b, 'A CONTA DA LOJA', [('store', 'ALUGUEL'), ('people', 'VENDEDOR'), ('fire', 'ENERGIA')], 'grid')),
("Tudo para fazer a demonstração perfeita", RM('vendedor_demonstrando', 'mp4', 'Vendedor (sin cara clara) demostrando un electrodoméstico a un cliente.', 'vendedor demonstrando produto cliente', P, IMP, T('A DEMONSTRAÇÃO PERFEITA', 540, 150))),
("E no final, quem fechava a venda", lambda a, b: side_cards(a, b, 'QUEM FECHAVA A VENDA', ('A LOJA', 'MOSTRAVA', 'E PAGAVA TUDO', CORAL_), ('OUTRO SITE', 'VENDIA', 'ENTREGA EM 2 DIAS', MENTA_), 'bust')),
("na casa do cliente dois dias depois", RM('entrega_caixa_porta', 'mp4', 'Caja de envío dejada en la puerta de una casa / repartidor entregando (sin caras).', 'entrega caixa porta de casa', P, IMP, T('2 DIAS DEPOIS', 540, 170, col='#3DFFB0'))),
("A loja que vendia novidade virou vitrine", lambda a, b: stamp_icon(a, b, 'A LOJA DA NOVIDADE', 'store', 'VITRINE')),
("Mas esse foi só o começo", lambda a, b: neon(a, b, 'down', 'Só o começo.', 'O 2º erro custava caro.', CORAL)),
# ================= ERRO 2 (cuadrícula) 5:18–7:35 =================
("Erro número 2", lambda a, b: chapter(a, b, '2', 'APOSTAR NO PONTO MAIS CARO', 'papel')),
("A Polishop não tinha franquias", lambda a, b: hero(a, b, '100%', 'LOJAS PRÓPRIAS · SEM FRANQUIAS', 'store', MENTA_)),
("cada uma das quase 300", lambda a, b: counter_card(a, b, 0, 300, 'QUASE {}', 'UNIDADES PRÓPRIAS', bg='mapa')),
("tinha aluguel de shopping", lambda a, b: seq(a, b, 'CADA LOJA PAGAVA', [('store', 'ALUGUEL'), ('bank', 'CONDOMÍNIO'), ('chart', 'PROMOÇÃO'), ('people', 'SALÁRIOS'), ('box', 'ESTOQUE')], 'grid')),
("Tudo saindo do caixa", RM('caixa_registradora_dinheiro', 'mp4', 'Caja registradora / cajón con billetes que se vacía (banco).', 'caixa registradora dinheiro', P, IMP, T('DO PRÓPRIO CAIXA', 540, 170))),
("Enquanto as vendas cresciam", lambda a, b: brmap(a, b, 'EM TODO LUGAR', 'sp')),
("Só que a estrutura grande", lambda a, b: neon(a, b, 'down', 'Estrutura grande', 'não encolhe rápido.', CORAL)),
("e em 2020 veio o golpe", lambda a, b: film(a, b, '2020', 'O GOLPE', 'REC', '', flash=True)),
("A pandemia fechou os shoppings", RM('shopping_vazio_pandemia', 'mp4', 'Shopping vacío con cortinas metálicas bajadas durante la pandemia (banco).', 'shopping fechado pandemia vazio', P, IMP, T('SHOPPINGS FECHADOS', 540, 160, col='#FF4F5E'))),
("as lojas pararam de vender", lambda a, b: prop_scene(a, b, 'LOJAS PARADAS', store_svg(960, 640, 1.1, closed=True), 'AS CONTAS CONTINUARAM CHEGANDO')),
("E depois veio uma armadilha", lambda a, b: hero(a, b, 'IGP-M', 'O ÍNDICE DO ALUGUEL', 'warn', CORAL_)),
("Em 2020, ele fechou o ano", lambda a, b: iso_bars(a, b, 'IGP-M', [('2020', 23.14, CORAL_, '23,14%'), ('2021', 17.78, CORAL_, '17,78%')], 'FGV', callout=('2020', '23,14%', 'MAIOR ALTA DESDE 2002'))),
("Enquanto o movimento nos corredores", RM('corredor_shopping_pouca_gente', 'mp4', 'Corredor de shopping casi vacío, pocas personas, luces encendidas.', 'shopping vazio corredor poucas pessoas', P + ' · ' + PROP, IMP, T('O CUSTO DISPARAVA', 540, 160, col='#FF4F5E'))),
("Em 2022, a", lambda a, b: counter_card(a, b, 0, 30, '{} PROCESSOS', 'POR ALUGUEL ATRASADO · 2022', 'CERCA DE', bg='papel')),
("Em julho de 2023, a rede", lambda a, b: iso_bars(a, b, 'LOJAS', [('AUGE', 280, MENTA_, '280'), ('JUL 2023', 122, CORAL_, '122')], '', callout=('JULHO 2023', '122', 'LOJAS'))),
("ainda tinha mais uma nuvem", RM('ceu_tempestade', 'mp4', 'Nubes de tormenta sobre la ciudad (time-lapse, banco).', 'nuvens tempestade time lapse cidade', P, DES, T('MAIS UMA NUVEM', 540, 170))),
("A taxa Selic ficou em", lambda a, b: counter_card(a, b, 0, 13.75, lambda v: pct(v, 2), 'SELIC · AO ANO', '2022–2023 · POR CERCA DE UM ANO', bg='mapa', col='#FF4F5E')),
("caso Americanas", RM('predio_banco_centro', 'mp4', 'Fachadas de edificios de bancos en el centro financiero (Av. Paulista o Faria Lima), sin logos en primer plano.', 'avenida paulista bancos prédios; faria lima prédios', P + ' · ' + WM, IMP, LO('CASO AMERICANAS', 'INÍCIO DE 2023'), T('BANCOS DESCONFIADOS', 540, 160))),
("A Polishop dependia", lambda a, b: stamp_icon(a, b, 'CRÉDITO', 'bank', 'DEPENDIA')),
("E segundo os números que ela própria", RM('documentos_tribunal', 'mp4', 'Pila de documentos / expediente judicial sobre una mesa, manos pasando hojas.', 'processo judicial documentos pilha', P, IMP, T('OS NÚMEROS DA EMPRESA', 540, 150))),
("Para cada real de dívida", lambda a, b: side_cards(a, b, 'CURTO PRAZO', ('DÍVIDA', 'R$ 1,00', 'QUE VENCIA', CORAL_), ('NO CAIXA', 'R$ 0,51', 'DISPONÍVEL', AMAR_), coin_stack(960, 700, 1.4, 5))),
("E aqui eu quero saber de você", withscreen(lambda a, b: prop_scene(a, b, 'E VOCÊ?', airfryer_svg(760, 660, .7) + pan_svg(1180, 700, .6) + grill_svg(960, 900, .5), 'JÁ COMPROU NA POLISHOP?'), COM(.4))),
("você já comprou alguma coisa", RM('cozinha_eletrodomesticos', 'mp4', 'Cocina con varios electrodomésticos (air fryer, sartén, grill) sobre la mesada.', 'cozinha eletrodomésticos bancada', PROP + ' · ' + P, IMP, COM(.2), T('VALEU O PREÇO?', 540, 160, col='#FFD23F'))),
("Eu quero ver quantas", lambda a, b: seq(a, b, 'NOS COMENTÁRIOS', [('fire', 'AIR FRYERS'), ('box', 'PANELAS'), ('chip', 'GRILLS')], 'grid')),
("Porque o terceiro", lambda a, b: neon(a, b, 'bar', 'O terceiro erro', 'é o mais revelador.', LIMA)),
# ================= ERRO 3 (papel) 7:35–9:46 =================
("Erro número 3", lambda a, b: chapter(a, b, '3', 'PROMETER MAIS DO QUE O CAIXA AGUENTAVA', 'filme')),
("Olha que dado curioso", lambda a, b: hero(a, b, '?', 'UM DADO CURIOSO', 'magnifier', AMAR_, size=380)),
("a Polishop faturou", lambda a, b: counter_card(a, b, 0, 1112, lambda v: f'R$ {v/1000:.3f} BI'.replace('.', ','), 'FATUROU EM 2023', 'PLANO DE RECUPERAÇÃO', bg='mapa', col='#3DFFB0')),
("Mais do que nos dois anos", RM('loja_cheia_clientes', 'mp4', 'Tienda de electrodomésticos con varios clientes comprando (banco).', 'loja cheia clientes comprando eletrodomésticos', P, IMP, T('VENDIA MAIS', 540, 170, col='#3DFFB0'))),
("E mesmo assim, teve um prejuízo", lambda a, b: side_cards(a, b, '2023', ('FATURAMENTO', 'R$ 1,1 BI', 'MAIS QUE 2021 E 2022', MENTA_), ('RESULTADO', '−R$ 155 MI', 'PREJUÍZO', CORAL_), 'bust')),
("E é aqui que está a resposta", lambda a, b: closeup_word(a, b, 'stage', 'focus', 'A RESPOSTA', AMAR_, True)),
("A Polishop não perdeu o cliente", RM('cliente_saindo_loja_sacola', 'mp4', 'Cliente saliendo de una tienda con una bolsa de compras (sin cara).', 'cliente saindo loja sacola compras', P, IMP, T('O CLIENTE CONTINUOU COMPRANDO', 540, 140))),
("Ele só parou de aceitar", lambda a, b: neon(a, b, 'tag', 'Parou de pagar', 'o preço da estrutura.', CORAL)),
("A empresa ensinou o brasileiro", lambda a, b: side_cards(a, b, 'ENSINOU E APRENDEU', ('A POLISHOP', 'ENSINOU', 'A QUERER', AMAR_), ('O BRASILEIRO', 'APRENDEU', 'A ACHAR MAIS BARATO', MENTA_), 'bust')),
("Em abril de 2024", lambda a, b: stamp_icon(a, b, 'ABRIL DE 2024', 'law', 'PROTEÇÃO')),
("Mesmo assim, apresentava ao mercado", RM('apresentacao_negocios', 'mp4', 'Presentación de negocios: pantalla con gráfico de crecimiento en una sala (banco).', 'apresentação de negócios gráfico crescimento', P, IMP, T('UM PLANO AMBICIOSO', 540, 150))),
("Segundo a revista", lambda a, b: timeline(a, b, [('2024', 'PEDIDO DE PROTEÇÃO', '#FF4F5E'), ('2026', '182 FRANQUIAS', '#FFD23F'), ('2028', '314 LOJAS', '#3DFFB0')], 'A PROJEÇÃO · ISTOÉ DINHEIRO')),
("Guarda esse número também", lambda a, b: film(a, b, '182', 'GUARDA ESSE NÚMERO TAMBÉM', 'REC', 'FRANQUIAS', flash=True)),
("Só que o caixa contava", RM('calculadora_contas', 'mp4', 'Manos con calculadora y facturas sobre una mesa, números en rojo.', 'calculadora contas mesa', P + ' · ' + PROP, IMP, T('OUTRA HISTÓRIA', 540, 170, col='#FF4F5E'))),
("Segundo a Bloomberg", lambda a, b: side_cards(a, b, 'JAN–ABR 2024', ('FATUROU', 'R$ 70,5 MI', '4 MESES', MENTA_), ('PREJUÍZO', 'R$ 66,7 MI', '4 MESES', CORAL_), 'bust', 'BLOOMBERG LÍNEA')),
("Praticamente cada real", lambda a, b: hero(a, b, 'PERDA', 'CADA REAL QUE ENTRAVA', 'down', CORAL_)),
("O próprio Appolinário colocou", RM('dinheiro_cedulas_mesa', 'mp4', 'Billetes de reales sobre una mesa, mano empujándolos (banco).', 'dinheiro cédulas real mesa', P, IMP, T('DO PRÓPRIO BOLSO', 540, 160))),
("Em maio de 2024, a negociação", lambda a, b: stamp_icon(a, b, 'MAIO DE 2024', 'handshake', 'SEM ACORDO')),
("e veio o pedido de recuperação", RM('forum_justica_fachada_2', 'jpg', 'Otra foto de fachada de tribunal / fórum en São Paulo (distinta de la del inicio).', 'Tribunal de Justiça São Paulo fachada', WM, IMP, LO('RECUPERAÇÃO JUDICIAL', 'MAIO DE 2024'))),
("A dívida declarada", lambda a, b: counter_card(a, b, 0, 352, 'R$ {} MILHÕES', 'A DÍVIDA DECLARADA', bg='filme', col='#FF4F5E', flash=True)),
("Entre os credores", lambda a, b: seq(a, b, 'ENTRE OS CREDORES', [('bank', 'BANCO DO BRASIL'), ('bank', 'BRADESCO'), ('bank', 'ITAÚ'), ('store', 'SHOPPINGS'), ('globe', 'GOOGLE')], 'grid')),
("Naquele momento, a rede tinha", lambda a, b: counter_card(a, b, 0, 58, '{} PONTOS', 'NAQUELE MOMENTO', bg='mapa')),
("e corria risco de despejo", lambda a, b: stamp_icon(a, b, '17 LOJAS', 'store', 'DESPEJO')),
("Pensa nisso por um segundo", lambda a, b: closeup_word(a, b, 'stage', 'smug', 'PENSA.', AMAR_)),
("A empresa que", lambda a, b: side_cards(a, b, 'EM PARCELAS', ('O CLIENTE', '10X', 'NO CARTÃO', MENTA_), ('A POLISHOP', 'SOBREVIVÊNCIA', 'EM PARCELAS', CORAL_), 'bust')),
# ================= O KARMA 9:46–11:02 =================
("Aqui começa o karma", TR(lambda a, b: prop_scene(a, b, 'AQUI COMEÇA O KARMA', store_svg(960, 640, 1.1, lit=False), 'A LOJA QUE VENDIA O FUTURO', sticker='a conta chegou'), 'whip')),
("A primeira coisa que mudou foi a cadeira", lambda a, b: prop_scene(a, b, 'A CADEIRA', chair_svg(960, 640, 1.5), 'A PRIMEIRA COISA QUE MUDOU')),
("O homem que passou oito temporadas", RM('estudio_tv_vazio', 'mp4', 'Plató de TV vacío con luces apagándose (banco).', 'estúdio de TV vazio luzes apagando', P, IMP, T('8 TEMPORADAS', 540, 170))),
("ficou fora da nona temporada", lambda a, b: prop_scene(a, b, 'FORA DA 9ª TEMPORADA', chairs_row(True), 'SHARK TANK BRASIL', sticker='segundo a emissora')),
("Depois veio o plano", lambda a, b: hero(a, b, 'O PLANO', 'JULHO DE 2024', 'doc', AMAR_)),
("propôs a maioria dos credores", lambda a, b: counter_card(a, b, 0, 90, '−{}%', 'DE DESCONTO NA DÍVIDA', 'CREDORES SEM GARANTIA', bg='papel')),
("Pagando o resto em até", lambda a, b: timeline(a, b, [('HOJE', 'O PLANO', '#FFD23F'), ('20 MESES', 'CARÊNCIA', '#E6FF3C'), ('10 ANOS', 'PAGAR O RESTO', '#FF4F5E')], 'O PAGAMENTO')),
("Ou seja, de cada", lambda a, b: side_cards(a, b, 'DE CADA R$ 100', ('DEVIA', 'R$ 100', '', CORAL_), ('PROPOSTA', 'R$ 10', 'EM 10 ANOS', AMAR_), coin_stack(960, 700, 1.4, 2))),
("Na época do plano", lambda a, b: iso_bars(a, b, 'LOJAS', [('AUGE', 280, MENTA_, '280'), ('NO PLANO', 48, CORAL_, '48')], '', callout=('NO PLANO', '48', 'LOJAS'))),
("de mais de 3 mil pessoas", lambda a, b: iso_bars(a, b, 'FUNCIONÁRIOS', [('AUGE', 3000, MENTA_, '3.000+'), ('NO PLANO', 400, CORAL_, '~400')], '')),
("E a projeção de faturamento", lambda a, b: side_cards(a, b, 'FATURAMENTO', ('2023', 'R$ 1,1 BI', 'O AUGE', MENTA_), ('1º ANO DO PLANO', 'R$ 415 MI', 'PROJEÇÃO', CORAL_), 'bust')),
("Ainda havia mais uma conta", lambda a, b: stamp_icon(a, b, 'IMPOSTOS', 'doc', 'R$ 42,5 MI')),
("E é justamente esse tipo de dívida", RM('formularios_impostos', 'mp4', 'Formularios de impuestos / guías sobre un escritorio, sello y calculadora (banco).', 'impostos documentos escritório', P, DES, T('VOLTARIA A ATRAPALHAR', 540, 150))),
("Se você está gostando dessa história", withscreen(RM('pessoa_sofa_celular', 'mp4', 'Persona en el sofá mirando el celular de noche (sin cara).', 'pessoa sofá celular noite', P, IMP, CO('ATIVA O SININHO')), SUB(.4))),
# ================= O FUNDADOR (tono neutral) 11:02–13:06 =================
("porque agora a crise sai da empresa", lambda a, b: neon(a, b, 'down', 'A crise sai da empresa', 'e chega ao fundador.', CORAL)),
("Como o Appolinário tinha assinado", lambda a, b: stamp_icon(a, b, 'GARANTIAS PESSOAIS', 'doc', 'AVALISTA')),
("alguns credores passaram a cobrar", RM('assinatura_contrato', 'mp4', 'Mano firmando un contrato con bolígrafo (banco).', 'assinatura contrato caneta', P, IMP, T('COBRANÇA DIRETA', 540, 170))),
("Isso é comum quando o dono", lambda a, b: hero(a, b, 'AVALISTA', 'O DONO GARANTE A EMPRESA', 'handshake', AMAR_)),
("Lembra da busca que encontrou", lambda a, b: counter_card(a, b, 0, 30, 'R$ {},00', 'LEMBRA DA BUSCA?', bg='filme', col='#FF4F5E', dur=1.0)),
("Em janeiro de 2026, segundo reportagens", RM('tribunal_corredor', 'mp4', 'Corredor o escalinata de un fórum (banco o Wikimedia), sin personas identificables.', 'fórum corredor justiça', P + ' · ' + WM, IMP, LO('JANEIRO DE 2026', 'PROCESSO DA VERSÚNI · R$ 24,9 MI'))),
("autorizou a", lambda a, b: stamp_icon(a, b, 'BENS PESSOAIS', 'law', 'PENHORA')),
("A defesa disse que os imóveis", lambda a, b: quote(a, b, ['OS IMÓVEIS QUE ELE USA', 'SÃO ALUGADOS.'], 'A DEFESA · CABE RECURSO')),
("E é importante ser justo", lambda a, b: neon(a, b, 'scale', 'É importante', 'ser justo aqui.', LIMA)),
("30 reais numa busca bancária", lambda a, b: side_cards(a, b, 'O QUE SIGNIFICA', ('NÃO É', 'NECESSIDADE', '', CORAL_), ('É', 'OUTRO LUGAR', 'ONDE ESTAVA O DINHEIRO', MENTA_), 'bust')),
("E é a justiça, não este canal", lambda a, b: stamp_icon(a, b, 'QUEM DECIDE', 'law', 'A JUSTIÇA')),
("Também houve outras medidas", RM('pilha_processos', 'mp4', 'Carpetas de expedientes apiladas en un archivo (banco).', 'pilha de processos arquivo', P, DES, T('SUJEITAS A RECURSO', 540, 160))),
("E a gente não vai entrar", lambda a, b: hero(a, b, 'EMPRESAS', 'ESTE CANAL FALA DE DECISÕES DE', 'store', MENTA_)),
("O que importa para essa história", lambda a, b: neon(a, b, 'bar', 'A lição', 'de negócio.', LIMA)),
("Quando uma", lambda a, b: side_cards(a, b, 'SEPARAR DESDE O COMEÇO', ('PATRIMÔNIO', 'EMPRESA', '', MENTA_), ('PATRIMÔNIO', 'FUNDADOR', '', AMAR_), 'bust')),
("E é exatamente por isso que tantos", RM('reuniao_contador', 'mp4', 'Reunión con contador o asesor revisando documentos (banco, sin caras claras).', 'reunião contador consultor documentos', P, IMP, T('SEPARAR O PATRIMÔNIO', 540, 150))),
("Repara na virada", TR(lambda a, b: film(a, b, '↺', 'REPARA NA VIRADA', 'PLAY', '', flash=False), 'whip')),
("ele avaliou planos de negócio", lambda a, b: side_cards(a, b, 'A VIRADA', ('ANTES', 'AVALIAVA', 'PLANOS NA TV', AMAR_), ('AGORA', 'AVALIADO', 'PELA JUSTIÇA', CORAL_), 'bust')),
("Porque até o plano", lambda a, b: hero(a, b, 'PROBLEMA', 'ATÉ NO PLANO', 'warn', CORAL_)),
("Os credores aprovaram", lambda a, b: stamp_icon(a, b, 'OUTUBRO DE 2025', 'doc', 'APROVADO')),
("apontou 23 cláusulas", lambda a, b: counter_card(a, b, 0, 23, '{} CLÁUSULAS', 'CONSIDERADAS NULAS', bg='papel')),
("E a empresa ainda precisava", RM('documentos_fisco', 'mp4', 'Documentos con sellos oficiales y calculadora (banco).', 'documentos fiscais carimbo', P, DES, T('A PENDÊNCIA COM O FISCO', 540, 150))),
("Em 2026, a Polishop seguia", lambda a, b: hero(a, b, '2026', 'AINDA EM RECUPERAÇÃO JUDICIAL', 'clock', AMAR_)),
# ================= O CONSUMIDOR 13:06–14:28 =================
("E aqui vale olhar para quem estava", lambda a, b: closeup_word(a, b, 'stage', 'focus', 'VOCÊ', AMAR_)),
("Você, o consumidor brasileiro", RM('consumidor_rua_sacolas', 'mp4', 'Personas en una calle comercial brasileña con bolsas de compras (sin caras en primer plano).', 'consumidores rua comercial sacolas', P, IMP, T('O CONSUMIDOR BRASILEIRO', 540, 150))),
("É sobre uma mudança enorme", lambda a, b: hero(a, b, 'MUDANÇA', 'NO JEITO COMO O BRASIL COMPRA', 'cart', MENTA_)),
("a Polishop apostou numa ideia", lambda a, b: seq(a, b, 'A EXPERIÊNCIA', [('people', 'DEMONSTRAÇÃO'), ('people', 'VENDEDOR'), ('box', 'CAIXA BONITA'), ('tag', 'MARCA CONHECIDA')], 'grid')),
("E por muito tempo, o brasileiro pagou", RM('cliente_pagando_caixa', 'mp4', 'Cliente pagando en la caja de una tienda con tarjeta (sin caras).', 'cliente pagando caixa loja cartão', P, IMP, T('E O BRASILEIRO PAGOU', 540, 160))),
("Mas o brasileiro mudou", lambda a, b: neon(a, b, 'up', 'O cliente mudou', 'mais rápido que a loja.', LIMA)),
("Ele aprendeu a pesquisar preço", lambda a, b: seq(a, b, 'O CLIENTE APRENDEU', [('phone', 'PESQUISAR'), ('cart', 'APLICATIVO'), ('box', 'ENTREGA'), ('people', 'AVALIAÇÕES')], 'grid')),
("Aprendeu que o mesmo produto", RM('produtos_parecidos_marcas', 'mp4', 'Estante con electrodomésticos casi iguales de marcas distintas (grabación propia o banco).', 'eletrodomésticos parecidos marcas diferentes prateleira', PROP + ' · ' + P, IMP, T('O MESMO PRODUTO', 540, 150), ST('nomes diferentes', 1450, 820, t_in=.8))),
("Para o consumidor, isso foi uma vitória", lambda a, b: hero(a, b, 'VITÓRIA', 'PARA O CONSUMIDOR', 'up', MENTA_)),
("E foi exatamente esse poder", lambda a, b: prop_scene(a, b, 'SEM CHÃO', store_svg(960, 640, 1.1, lit=False), 'O MODELO DA POLISHOP')),
("A demonstração continuou valendo", RM('demonstracao_cozinha', 'mp4', 'Demostración de producto en una cocina-showroom (banco).', 'demonstração produto cozinha showroom', P, IMP, T('VALE MENOS', 540, 170, col='#FF4F5E'))),
("E tem um detalhe", lambda a, b: closeup_word(a, b, 'stage', 'sly', 'DETALHE', AMAR_)),
("não era uma loja qualquer", lambda a, b: prop_scene(a, b, 'A LOJA DA NOVIDADE', store_svg(960, 640, 1.1), 'NÃO ERA UMA LOJA QUALQUER')),
("Quando a novidade passou", RM('lojas_varias_shopping', 'mp4', 'Varias tiendas de electrónica una al lado de otra en un shopping.', 'várias lojas eletrônicos shopping', P + ' · ' + PROP, IMP, T('EM TODO LUGAR', 540, 170))),
("Por que eu pagaria mais aqui", lambda a, b: hero(a, b, '?', 'POR QUE PAGAR MAIS AQUI', 'tag', AMAR_, size=380)),
# ================= O OUTRO LADO 14:28–15:50 =================
("Agora, para ser justo", lambda a, b: neon(a, b, 'scale', 'O outro lado,', 'com todas as letras.', LIMA)),
("No pedido de recuperação, a empresa", lambda a, b: seq(a, b, 'O QUE A EMPRESA EXPLICOU', [('warn', 'PANDEMIA'), ('chart', 'JUROS ALTOS')], 'papel')),
("E isso é verdade", RM('shopping_fechado_pandemia_2', 'mp4', 'Otra toma: shopping cerrado / estacionamiento vacío en la pandemia.', 'shopping fechado estacionamento vazio pandemia', P, IMP, T('É VERDADE', 540, 170, col='#3DFFB0'))),
("Muita varejista de shopping", lambda a, b: prop_scene(a, b, 'A MESMA TEMPESTADE', mall_svg(960, 660, .95), 'MUITAS VAREJISTAS SOFRERAM')),
("E ela tem méritos reais", lambda a, b: hero(a, b, 'MÉRITO', 'PIONEIRA NO OMNICANAL', 'up', MENTA_)),
("Televisão,", lambda a, b: seq(a, b, 'OMNICANAL', [('store', 'TV'), ('phone', 'TELEFONE'), ('globe', 'INTERNET'), ('store', 'LOJA')], 'grid')),
("E a empresa não fechou", RM('loja_inauguracao', 'mp4', 'Tienda nueva con luces encendidas / inauguración (banco), sin logos de otras marcas.', 'inauguração loja nova luzes', P + ' · ' + KIT, IMP, T('NÃO FECHOU', 540, 170, col='#3DFFB0'))),
("Em 2026 ela voltou a crescer", lambda a, b: counter_card(a, b, 0, 11, '{} LOJAS', 'ABERTAS NO 1º SEMESTRE DE 2026', bg='mapa', col='#3DFFB0')),
("Disse que pretendia abrir", lambda a, b: hero(a, b, '+19', 'PLANEJADAS ATÉ O FIM DO ANO', 'store', MENTA_)),
("Na plataforma Reclame", lambda a, b: stamp_icon(a, b, 'REPUTAÇÃO · NOV 2026', 'people', 'ÓTIMA')),
("E o Appolinário afirma", lambda a, b: side_cards(a, b, 'SEGUNDO O FUNDADOR', ('ELE AFIRMA', 'PAGANDO', 'TODO MUNDO', MENTA_), ('INCLUSIVE', 'OS', 'TRABALHADORES', AMAR_), coin_stack(960, 700, 1.4, 4))),
("Ele também comanda outros negócios", RM('loja_tintas', 'mp4', 'Tienda de pinturas: estantes con latas de colores (banco o propia, sin logos).', 'loja de tintas prateleira latas', P + ' · ' + PROP, DES, LO('OUTROS NEGÓCIOS', 'REDE DE TINTAS · ~600 UNIDADES'))),
("aqui não é o fim da Polishop", lambda a, b: neon(a, b, 'down', 'Não é o fim.', 'É outra coisa.', LIMA)),
("É o investidor que avaliava", lambda a, b: side_cards(a, b, 'O KARMA', ('ANTES', 'AVALIAVA', 'PLANOS', AMAR_), ('AGORA', 'AVALIADO', 'LINHA POR LINHA', CORAL_), 'bust')),
("É a loja que vendia o futuro", lambda a, b: prop_scene(a, b, 'RECOMEÇAR', store_svg(960, 640, 1.1, lit=False), 'QUASE DO ZERO')),
# ================= OS DOIS NÚMEROS 15:50–17:06 =================
("E agora, como prometido", lambda a, b: film(a, b, '280 · 182', 'COMO PROMETIDO', 'PLAY', '', flash=True)),
("Lembra das 280", lambda a, b: counter_card(a, b, 0, 280, '{} LOJAS', 'NO AUGE', bg='mapa')),
("E das 182 franquias", lambda a, b: counter_card(a, b, 0, 182, '{} FRANQUIAS', 'PROJETADAS PARA 2026', bg='mapa', col='#FFD23F')),
("Em agosto de 2026, segundo o portal", RM('fachada_franquia_shopping', 'mp4', 'Fachada de tienda pequeña en un shopping (cualquier franquicia genérica, sin logo visible).', 'loja pequena shopping fachada', P + ' · ' + PROP, IMP, LO('AGOSTO DE 2026', 'PORTAL DO FRANCHISING'))),
("operações franqueadas funcionando", lambda a, b: iso_bars(a, b, 'FRANQUIAS 2026', [('PROJEÇÃO', 182, AMAR_, '182'), ('REALIDADE', 11, CORAL_, '11')], 'PORTAL DO FRANCHISING · AGO 2026', callout=('AGOSTO 2026', '11', 'FRANQUIAS FUNCIONANDO'))),
("E mesmo somando todas", lambda a, b: side_cards(a, b, 'MUITO LONGE', ('NO AUGE', '280', 'LOJAS', MENTA_), ('2026', 'LONGE', 'MESMO SOMANDO TUDO', CORAL_), 'bust')),
("E a frase de cinco palavras", lambda a, b: film(a, b, '5', 'A FRASE', 'REC', 'CINCO PALAVRAS', flash=True)),
("Em maio de 2026, numa entrevista", RM('jornais_banca', 'mp4', 'Pila de periódicos impresos en un kiosco (genérico, sin titulares legibles de un medio concreto).', 'jornais banca pilha; newspapers stack', P, IMP, LO('MAIO DE 2026', 'ENTREVISTA À FOLHA DE S.PAULO'))),
("ser barato não adianta nada", lambda a, b: quote(a, b, ['SER BARATO', 'NÃO ADIANTA NADA.'], 'JOÃO APPOLINÁRIO · FOLHA DE S.PAULO · MAIO 2026', bg='filme')),
("Pensa no peso dessa frase", lambda a, b: closeup_word(a, b, 'stage', 'focus', 'O PESO', AMAR_, True)),
("cliente sacar o celular", lambda a, b: prop_scene(a, b, 'O CELULAR NA LOJA', phone_price(960, 620, 1.0), 'O MESMO PRODUTO MAIS BARATO')),
("que viu a empresa chegar", lambda a, b: counter_card(a, b, 0, 352, 'R$ {} MI', 'A DÍVIDA', bg='filme', col='#FF4F5E')),
("e que mesmo assim continua defendendo", lambda a, b: neon(a, b, 'tag', 'O caminho', 'não é o preço?', AMAR)),
("Talvez ele esteja certo", lambda a, b: side_cards(a, b, 'O FUTURO', ('VENDER', 'VALOR', 'A APOSTA DELE', MENTA_), ('OU', 'PREÇO', 'O QUE O CLIENTE OLHA', CORAL_), 'bust')),
("Mas o mercado já deu", lambda a, b: prop_scene(a, b, 'A PRIMEIRA RESPOSTA', store_svg(960, 640, 1.1, closed=True), 'DO MERCADO')),
("E aqui eu quero saber de você. Você acha", withscreen(RM('loja_fechada_aluga_se', 'mp4', 'Local comercial cerrado con cartel de "aluga-se" en un shopping o calle.', 'loja fechada aluga-se', PROP + ' · ' + P, IMP, T('E VOCÊ, O QUE ACHA?', 540, 160, col='#FFD23F')), COM(.3))),
("ainda consegue", lambda a, b: side_cards(a, b, 'E VOCÊ?', ('VOLTA', 'A SER O QUE ERA', '', MENTA_), ('OU', 'O TEMPO PASSOU', '', CORAL_), 'bust')),
# ================= PRÓXIMO VÍDEO + FECHO =================
("No próximo vídeo", lambda a, b: hero(a, b, '?', 'UMA MARCA QUE VIROU PALAVRA', 'magnifier', AMAR_, size=380, flash=True)),
("Você provavelmente fala o nome", RM('banheiro_pia_espelho', 'mp4', 'Lavamanos con espejo empañado en un baño (sin personas ni productos con marca).', 'banheiro pia espelho embaçado', P, IMP, T('VOCÊ FALA O NOME DELA', 540, 150))),
("Se inscreve para não perder", withscreen(lambda a, b: hero(a, b, 'INSCREVA-SE', 'PARA NÃO PERDER', 'up', MENTA_), SUB(.3))),
("Volta comigo para maio", TR(lambda a, b: hero(a, b, 'MAIO 2024', 'DE VOLTA À BUSCA', 'clock', AMAR_), 'glitch')),
("Para aquela busca nas contas", lambda a, b: prop_scene(a, b, 'A BUSCA', search_svg(), 'DE QUEM DECIDIA NA TV')),
("30 reais", lambda a, b: counter_card(a, b, 0, 30, 'R$ {},00', '', bg='filme', col='#FF4F5E', dur=.8, flash=True)),
("A Polishop passou duas décadas", lambda a, b: prop_scene(a, b, 'PARECIA MÁGICA', magic_tv(), '20 ANOS NA TELA')),
("Mas a única mágica", lambda a, b: prop_scene(a, b, 'A MÁGICA QUE FALTOU', phone_price(960, 620, 1.0), 'IMPEDIR O CLIENTE DE COMPARAR')),
("Porque nenhuma marca", lambda a, b: title_card(a, b, 'NENHUMA MARCA É\nGRANDE DEMAIS…', 'stage')),
("Bem feito", lambda a, b: prop_scene(a, b, 'BEM FEITO.', store_svg(960, 640, 1.1, closed=True), 'NENHUMA MARCA É GRANDE DEMAIS')),
]

EXTRA = [
("frase que o próprio", RM('microfone_entrevista', 'mp4', 'Micrófono de entrevista / grabadora sobre una mesa (banco), sin persona identificable.', 'microfone entrevista mesa gravador', P, DES, T('MAIO DE 2026', 540, 170, col='#FFD23F'))),
("prometeu para 2026 e", RM('vitrine_shopping_noite', 'mp4', 'Vitrinas de un shopping de noche, luces encendiéndose (banco).', 'vitrine shopping noite luzes', P, IMP, T('PROMETIDO × ENTREGUE', 540, 160))),
("via o produto na", RM('tv_comercial_sala', 'mp4', 'Persona en el sofá viendo TV, de espaldas; la pantalla no muestra contenido reconocible.', 'pessoa assistindo televisão sofá costas', P + ' · ' + PROP, IMP, T('VIA NA TV…', 540, 170), ST('…e comprava', 1450, 820, t_in=.7))),
("Fi e comando de", RM('cozinha_moderna_smart', 'mp4', 'Cocina moderna, mano tocando la pantalla de un celular junto a un electrodoméstico (banco).', 'cozinha moderna celular eletrodoméstico inteligente', P, IMP, T('WI-FI E COMANDO DE VOZ', 540, 150))),
("aparece em grandes sites", RM('site_compras_notebook', 'mp4', 'Persona navegando una tienda online en notebook, scroll de productos (pantalla genérica, sin marca legible).', 'compras online notebook rolando produtos', PROP + ' · ' + P, IMP, T('MENOS DE R$ 700', 540, 160, col='#3DFFB0'))),
("eletrodoméstico comum, como liquidificador", RM('liquidificador_cozinha', 'mp4', 'Licuadora funcionando en una cocina común (banco).', 'liquidificador cozinha batendo', P, IMP, T('VIROU COMUM', 540, 170))),
("pagar só pelo produto", RM('caixa_produto_abrindo', 'mp4', 'Manos abriendo la caja de un electrodoméstico nuevo (sin marca visible).', 'abrindo caixa eletrodoméstico unboxing mãos', PROP + ' · ' + P, IMP, T('SÓ O PRODUTO', 540, 170))),
("energia das telas ligadas", RM('telas_ligadas_loja', 'mp4', 'Pared de pantallas encendidas dentro de una tienda de electrónica (banco).', 'telas ligadas loja eletrônicos parede de tvs', P, IMP, T('TELAS LIGADAS O DIA INTEIRO', 540, 140))),
("salário de vendedor e", RM('estoque_caixas_deposito', 'mp4', 'Depósito con cajas apiladas en estanterías (banco).', 'estoque caixas depósito prateleiras', P, IMP, T('ESTOQUE', 540, 170))),
("alta desde 2002", RM('contrato_aluguel', 'mp4', 'Contrato de alquiler sobre la mesa, manos firmando; calculadora al lado (banco).', 'contrato de aluguel assinatura', P, IMP, T('O ALUGUEL DISPARA', 540, 160, col='#FF4F5E'))),
("processos na justiça de São Paulo", RM('martelo_juiz', 'mp4', 'Martillo de juez sobre la mesa (banco).', 'martelo juiz justiça', P, IMP, T('30 PROCESSOS', 540, 170, col='#FFD23F'))),
("ao ano por cerca", RM('grafico_juros_tela', 'mp4', 'Pantalla con gráfico financiero subiendo en rojo / tablero de bolsa genérico (banco).', 'gráfico financeiro juros tela vermelho', P, IMP, T('JUROS NAS ALTURAS', 540, 160, col='#FF4F5E'))),
("tinha 51 centavos disponíveis", RM('moedas_mao', 'mp4', 'Mano con pocas monedas de real (banco o propia).', 'moedas real mão poucas', PROP + ' · ' + P, IMP, T('51 CENTAVOS', 540, 170, col='#FF4F5E'))),
("aparece nos números que", RM('planilhas_numeros', 'mp4', 'Hojas de cálculo con números y marcador resaltando (banco).', 'planilha números marca texto', P, DES, T('OS NÚMEROS DA PRÓPRIA EMPRESA', 540, 140))),
("a 314 lojas até", RM('shopping_fachada_dia', 'mp4', 'Fachada de shopping center brasileño de día, drone o plano general (banco).', 'shopping center fachada drone brasil', P, IMP, T('314 LOJAS ATÉ 2028', 540, 160, col='#FFD23F'))),
("teve prejuízo de 66", RM('grafico_queda_papel', 'mp4', 'Gráfico impreso con línea cayendo; mano señalando con bolígrafo (banco).', 'gráfico queda papel caneta', P, IMP, T('PREJUÍZO', 540, 170, col='#FF4F5E'))),
("de Shopping e até", RM('agencia_bancaria_fachada', 'mp4', 'Calle con agencias bancarias, plano general, sin logos dominantes (banco).', 'agências bancárias rua centro', P + ' · ' + WM, DES, T('OS CREDORES', 540, 170))),
("emissora, ele não estaria", RM('camera_tv_desligando', 'mp4', 'Cámara de estudio de TV y luz roja de "on air" apagándose (banco).', 'câmera estúdio tv luz on air', P, IMP, T('FORA DA TEMPORADA', 540, 160))),
("era pagar 10, em", RM('calendario_paginas', 'mp4', 'Calendario pasando hojas / años (banco).', 'calendário folhas passando anos', P, IMP, T('10 ANOS', 540, 170, col='#FFD23F'))),
("menos da metade do", RM('loja_vazia_poucos', 'mp4', 'Tienda con poca gente, vendedor esperando (sin caras).', 'loja vazia vendedor esperando', P, IMP, T('MENOS DA METADE', 540, 160, col='#FF4F5E'))),
("Significa que o dinheiro", RM('cofre_vazio', 'mp4', 'Caja fuerte abriéndose, vacía (banco).', 'cofre vazio abrindo', P, IMP, T('NÃO ESTAVA ALI', 540, 170))),
("da empresa deixa de", RM('escritorio_noite_vazio', 'mp4', 'Oficina vacía de noche con luces encendidas (banco).', 'escritório vazio noite luzes', P, DES, T('A CRISE CHEGA AO DONO', 540, 150))),
("recuperação da própria empresa", RM('pastas_processo_mesa', 'mp4', 'Carpeta gruesa de expediente judicial siendo abierta (banco).', 'pasta processo judicial abrindo', P, IMP, T('NO CRIVO DA JUSTIÇA', 540, 160))),
("A demonstração, o vendedor", RM('vendedor_cliente_loja_2', 'mp4', 'Vendedor atendiendo a una pareja en una tienda de electrodomésticos (sin caras claras).', 'vendedor atendendo casal loja eletrodomésticos', P, IMP, T('A EXPERIÊNCIA', 540, 170))),
("esperar a entrega em", RM('entregador_moto', 'mp4', 'Repartidor en moto con caja de envío por la ciudad (banco).', 'entregador moto caixa cidade', P, IMP, T('ENTREGA EM CASA', 540, 170))),
("a avaliação de outros", RM('celular_avaliacoes_estrelas', 'mp4', 'Celular mostrando estrellas de valoración genéricas (pantalla sin marca).', 'celular avaliações estrelas', PROP + ' · ' + P, IMP, T('AVALIAÇÕES', 540, 170))),
("pelo fechamento do comércio", RM('rua_comercio_fechado', 'mp4', 'Calle comercial con cortinas metálicas bajadas en la pandemia (banco).', 'comércio fechado pandemia rua portas', P, IMP, T('PANDEMIA', 540, 170, col='#FF4F5E'))),
("loja física trabalhando juntos", RM('compra_online_cartao', 'mp4', 'Persona comprando en el celular con tarjeta en la mano (sin caras).', 'compra online celular cartão', P, IMP, T('PIONEIRA', 540, 170, col='#3DFFB0'))),
("semestre, abriu 11 lojas", RM('loja_abrindo_porta', 'mp4', 'Cortina metálica de tienda subiendo por la mañana (banco).', 'porta de aço loja abrindo manhã', P, IMP, T('11 LOJAS NOVAS', 540, 170, col='#3DFFB0'))),
("longe das 280 lojas", RM('corredor_shopping_lojas_vazias', 'mp4', 'Corredor de shopping con varios locales vacíos y cerrados (banco).', 'shopping lojas vazias fechadas corredor', P, IMP, T('LONGE DAS 280', 540, 170, col='#FF4F5E'))),
("Talvez a Polishop consiga", RM('vitrine_produtos_cozinha', 'mp4', 'Vitrina con electrodomésticos de cocina iluminados (sin logos).', 'vitrine eletrodomésticos cozinha iluminada', P, DES, T('VENDER VALOR?', 540, 170, col='#FFD23F'))),
]
EXTRA += [
("ser demonstrado", RM('demo_produto_maos', 'mp4', 'Manos demostrando un utensilio de cocina sobre una mesada (grabación propia o banco).', 'demonstração produto cozinha mãos', PROP + ' · ' + P, IMP, T('DEMONSTRAR', 540, 170, col='#FFD23F'))),
("mostrando um único", RM('infomercial_estilo_cozinha', 'mp4', 'Plató de cocina iluminado, toma genérica (banco), sin presentadores reconocibles ni logos.', 'estúdio cozinha iluminado gravação', P, IMP, T('UM PRODUTO SÓ', 540, 170))),
("quanto aquilo custava em", RM('celular_bolso_tirando', 'mp4', 'Mano sacando el celular del bolsillo (banco o propia).', 'tirando celular do bolso', PROP + ' · ' + P, IMP, T('NENHUM APP NO BOLSO', 540, 160))),
("descoberto o produto", RM('cliente_surpreso_vitrine', 'mp4', 'Persona (de espaldas o perfil) acercándose curiosa a una vitrina iluminada.', 'pessoa olhando vitrine curiosa', P, IMP, T('A DESCOBERTA', 540, 170))),
("lançou com exclusividade", RM('lancamento_produto_caixa', 'mp4', 'Caja de producto nuevo sobre un pedestal con luz (banco), sin marca.', 'lançamento produto caixa pedestal luz', P, DES, T('FEVEREIRO DE 2022', 540, 160, col='#FFD23F'))),
("segundo erro custava caro", RM('boletos_contas_mesa', 'mp4', 'Facturas y boletos acumulándose sobre una mesa (banco).', 'boletos contas pilha mesa', P, IMP, T('TODO SANTO MÊS', 540, 170, col='#FF4F5E'))),
("lojas eram próprias", RM('fachada_loja_propria', 'mp4', 'Tienda propia en un shopping, plano de fachada genérico (sin logos de terceros).', 'fachada loja shopping', P + ' · ' + KIT, IMP, T('LOJAS PRÓPRIAS', 540, 170))),
("vantagem, presença em todo", RM('mapa_cidade_drone', 'mp4', 'Vista aérea de São Paulo (drone, banco).', 'são paulo vista aérea drone', P, IMP, T('EM TODO LUGAR', 540, 170, col='#3DFFB0'))),
("índice usado para reajustar", RM('calculadora_contrato_reajuste', 'mp4', 'Calculadora y contrato con porcentaje subrayado (banco).', 'reajuste aluguel contrato calculadora', P, IMP, T('REAJUSTE DO ALUGUEL', 540, 150))),
("rede tinha caído para", RM('loja_fechando_porta', 'mp4', 'Cortina metálica de tienda bajando (banco).', 'porta de aço loja fechando', P, IMP, T('122 LOJAS', 540, 170, col='#FF4F5E'))),
("um prejuízo de 155", RM('dinheiro_queimando_conta', 'mp4', 'Números rojos en una pantalla de contabilidad / extracto (pantalla genérica).', 'extrato números vermelhos tela', P, IMP, T('−R$ 155 MILHÕES', 540, 160, col='#FF4F5E'))),
("aprendeu a achar o", RM('comparando_precos_celular_2', 'mp4', 'Persona comparando dos precios en el celular, deslizando (pantalla genérica).', 'comparando preços celular', PROP + ' · ' + P, IMP, T('MAIS BARATO', 540, 170, col='#3DFFB0'))),
("justiça proteção contra credores", RM('escudo_documento_tribunal', 'mp4', 'Escalinata o puerta de un tribunal (banco/Wikimedia).', 'escadaria tribunal porta', P + ' · ' + WM, IMP, T('PROTEÇÃO', 540, 170))),
("dez vezes agora precisava", RM('maquininha_parcelas', 'mp4', 'Maquinita de tarjeta mostrando "parcelas" (pantalla genérica).', 'maquininha cartão parcelas', PROP + ' · ' + P, IMP, T('EM PARCELAS', 540, 170, col='#FF4F5E'))),
("desconto de 90", RM('tesoura_documento', 'mp4', 'Documento siendo tachado o cortado (banco).', 'riscando documento caneta vermelha', P, IMP, T('−90%', 540, 170, col='#FF4F5E'))),
("280 para 48", RM('loja_desmontagem', 'mp4', 'Tienda siendo vaciada / estantes vacíos (banco).', 'loja vazia prateleiras vazias desmontando', P, IMP, T('DE 280 PARA 48', 540, 160, col='#FF4F5E'))),
("dívidas com impostos", RM('guia_imposto_calculadora', 'mp4', 'Guías de impuestos con calculadora y sello (banco).', 'guia imposto calculadora', P, DES, T('R$ 42,5 MILHÕES', 540, 160, col='#FFD23F'))),
("manter o sustento da", RM('chaves_porta_casa', 'mp4', 'Llaves en una cerradura de puerta (genérico, sin casa identificable).', 'chave porta fechadura', P, DES, T('CABE RECURSO', 540, 170))),
("decisões de empresas", RM('predios_corporativos', 'mp4', 'Edificios corporativos de São Paulo, contrapicado (banco).', 'prédios corporativos são paulo', P, IMP, T('DECISÕES DE EMPRESAS', 540, 150))),
("decisão, o juiz do", RM('juiz_toga_maos', 'mp4', 'Manos de juez con toga sobre documentos (banco, sin rostro).', 'juiz toga mãos documentos', P, IMP, T('23 CLÁUSULAS', 540, 170, col='#FF4F5E'))),
("sem data para sair", RM('relogio_parede', 'mp4', 'Reloj de pared corriendo (banco).', 'relógio parede ponteiros', P, DES, T('SEM DATA PARA SAIR', 540, 150))),
("se chama varejo Omnicanal", RM('pessoa_compra_loja_celular', 'mp4', 'Persona en tienda con el celular comprando y retirando un producto (sin caras).', 'omnichannel compra loja celular retirada', P, IMP, T('OMNICANAL', 540, 170, col='#3DFFB0'))),
("reputação aparecia como ótima", RM('cliente_satisfeito_entrega', 'mp4', 'Cliente recibiendo un paquete en la puerta, sonriendo (sin cara clara).', 'cliente recebendo pacote porta', P, DES, T('REPUTAÇÃO: ÓTIMA', 540, 160))),
("ser examinado linha por", RM('lupa_documento', 'mp4', 'Lupa sobre un documento (banco).', 'lupa documento', P, IMP, T('LINHA POR LINHA', 540, 170))),
("projetou para 2026", RM('apresentacao_meta_grafico', 'mp4', 'Pantalla de presentación con gráfico de metas (banco).', 'apresentação metas gráfico', P, DES, T('182 PROJETADAS', 540, 160, col='#FFD23F'))),
("em forma de lojas", RM('aluga_se_placa', 'mp4', 'Cartel de "aluga-se" en una vitrina vacía (banco o propia).', 'placa aluga-se vitrine vazia', PROP + ' · ' + P, IMP, T('LOJAS FECHADAS', 540, 160, col='#FF4F5E'))),
("produtos que pareciam mágica", RM('cozinha_brilho_produto', 'mp4', 'Electrodoméstico brillante girando bajo luz de estudio (banco), sin marca.', 'eletrodoméstico girando estúdio luz', P, DES, T('PARECIA MÁGICA', 540, 170, col='#FFD23F'))),
]

EXTRA += [
("ensinou o brasileiro a", RM('vitrine_novidades_cozinha', 'mp4', 'Vitrina con utensilios de cocina "novedosos" iluminados (sin marca).', 'vitrine utensílios cozinha novidade', P, IMP, T('PRODUTOS QUE NINGUÉM CONHECIA', 540, 140))),
("chegou a ter cerca", RM('shopping_aereo_noite', 'mp4', 'Shopping center iluminado de noche, plano aéreo (banco).', 'shopping center noite aéreo drone', P, IMP, T('280 LOJAS', 540, 180, col='#FFD23F'))),
("filosofia assim, numa", RM('cafe_entrevista_mesa', 'mp4', 'Mesa con café y libreta de entrevista (sin personas identificables).', 'mesa café caderno entrevista', P, DES, T('A FILOSOFIA', 540, 170))),
("salário de vendedor treinado", RM('vendedor_uniforme_loja', 'mp4', 'Vendedor de espaldas con uniforme en una tienda (sin cara).', 'vendedor uniforme loja costas', P, IMP, T('VENDEDOR TREINADO', 540, 170))),
("o ano em 23", RM('placa_aluguel_reajuste', 'mp4', 'Manos con calculadora y contrato de alquiler, resaltando un porcentaje (banco).', 'calculadora contrato aluguel porcentagem', P, IMP, T('23,14%', 540, 190, col='#FF4F5E'))),
("franquias em 2026", RM('franquia_fachada_generica', 'mp4', 'Fachada de una franquicia pequeña genérica en un shopping (sin logo legible).', 'franquia loja pequena shopping', P, IMP, T('182 FRANQUIAS?', 540, 170, col='#FFD23F'))),
("70 milhões e meio", RM('notas_reais_contagem', 'mp4', 'Billetes de real siendo contados a mano (banco).', 'contando notas de real', P, IMP, T('R$ 70,5 MILHÕES', 540, 170))),
("e pouco mais de 400", RM('escritorio_mesas_vazias', 'mp4', 'Oficina con escritorios vacíos (banco).', 'escritório mesas vazias', P, IMP, T('~400 FUNCIONÁRIOS', 540, 170, col='#FF4F5E'))),
("415 milhões de reais", RM('grafico_barras_papel_queda', 'mp4', 'Gráfico de barras impreso, mano señalando la barra más baja (banco).', 'gráfico barras papel caindo', P, IMP, T('R$ 415 MILHÕES', 540, 170))),
("garantias pessoais em", RM('caneta_assinatura_garantia', 'mp4', 'Primer plano de una firma en un contrato (banco).', 'assinatura contrato close', P, IMP, T('GARANTIAS PESSOAIS', 540, 160))),
("decidir cada um desses", RM('balanca_justica', 'mp4', 'Balanza de la justicia sobre una mesa (banco).', 'balança da justiça mesa', P, IMP, T('A JUSTIÇA DECIDE', 540, 170))),
("dizer o outro lado", RM('balanca_pesos', 'mp4', 'Balanza antigua equilibrándose (banco).', 'balança equilíbrio pesos', P, DES, T('O OUTRO LADO', 540, 170, col='#3DFFB0'))),
("contra uma projeção de 182", RM('loja_franquia_vazia', 'mp4', 'Local comercial con vidriera vacía en un shopping (banco).', 'loja vazia vitrine shopping', P, IMP, T('11 CONTRA 182', 540, 180, col='#FF4F5E'))),
("Eu leio tudo", RM('maos_digitando_celular', 'mp4', 'Manos escribiendo un comentario en el celular (pantalla genérica).', 'mãos digitando celular comentário', P, IMP, COM(.1), T('COMENTA AQUI', 540, 170, col='#FFD23F'))),
("decidiu na televisão quem", RM('estudio_tv_cadeiras_vazias', 'mp4', 'Estudio de TV vacío con sillas (banco), sin logos.', 'estúdio tv cadeiras vazias', P, IMP, T('QUEM MERECIA INVESTIMENTO', 540, 150))),
]

END = 1079.0
def plan():
    out = []; last = 0
    for ph, fn in S:
        t0, _ = find(ph, max(0, last - 0.5)); out.append((t0, ph, fn)); last = t0
    for ph, fn in EXTRA:
        t0, _ = find(ph, 0); out.append((t0, ph, fn))
    out.sort(key=lambda e: e[0])
    return out
def build():
    entries = plan(); shots = []; n = 0
    import random as _r; global _TRR, _LASTTR; _TRR = _r.Random(77); _LASTTR = [-9]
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
            if not getattr(sh, 'trans', None) and not sh.flash:
                x = _TRR.random()
                if x < .16 and _LASTTR[0] < i - 1: sh.trans = 'whip'; _LASTTR[0] = i
                elif x < .24 and _LASTTR[0] < i - 1: sh.trans = 'glitch'; _LASTTR[0] = i
        sh.name = sh.name or ph; sh.anchor = ph
        if not getattr(sh, 'real', None):
            bright = float(sh.plate.mean()) > 110
            k = getattr(sh, 'kind', '')
            if k in ('datacard', 'paper', 'film', 'neon', 'title_card') and not bright: sh.rays = True
            if bright: sh.raycol = (40, 90, 160)
            if k in ('datacard', 'film', 'linechart', 'bars', 'brmap', 'stage_cards') or (t0 < 480 and k in ('board', 'neon')): sh.brackets = True
            if getattr(sh, 'bgname', '') == 'grid': sh.gridbg = True
        shots.append(sh)
    enrich(shots)
    return shots

# ---------- enriquecimento: etiqueta do capítulo + palavras-chave sincronizadas com a narração ----------
import json as _json, re as _re
_W0 = [(a, w) for sg in _json.load(open('words.json')) for a, b, w in sg['w']]
_W = []
for a, w in _W0:
    if _W and w.startswith(',') and _re.match(r'^,\d', w) and _re.search(r'\d$', _W[-1][1]): _W[-1] = (_W[-1][0], _W[-1][1] + w.rstrip('.,;')); continue
    if _W and w == '$' and _W[-1][1] in ('R', 'US'): _W[-1] = (_W[-1][0], _W[-1][1] + '$'); continue
    _W.append((a, w))
CHAPTERS = [('Anos 90. Numa viagem', 'A ORIGEM'), ('Erro número 1', 'ERRO 1 · COBRAR PELA NOVIDADE'), ('Erro número 2', 'ERRO 2 · O PONTO MAIS CARO'),
            ('Erro número 3', 'ERRO 3 · PROMETER DEMAIS'), ('Aqui começa o karma', 'O KARMA'), ('porque agora a crise sai da empresa', 'O FUNDADOR'),
            ('E aqui vale olhar para quem estava', 'O CONSUMIDOR'), ('Agora, para ser justo', 'O OUTRO LADO'), ('E agora, como prometido', 'OS DOIS NÚMEROS'), ('No próximo vídeo', 'PRÓXIMO VÍDEO')]
NAMES = {'versúni', 'walita', 'philips', 'fittipaldi', 'bloomberg', 'selic', 'igp-m', 'americanas', 'bradesco', 'itaú', 'google', 'franchising', 'folha'}
def _chip(txt):
    t = text_tile(txt, 'mont', 26, '#06140f', 2, var='ExtraBold')
    h, w = t.shape[:2]; pad = 14
    card = np.zeros((h + 2 * pad, w + 2 * pad + 18, 4), np.uint8)
    cv2.rectangle(card, (0, 0), (card.shape[1] - 1, card.shape[0] - 1), (176, 255, 61, 255), -1)
    cv2.circle(card, (14, card.shape[0] // 2), 6, (6, 20, 15, 255), -1, cv2.LINE_AA)
    blend(card, t, pad + 16, pad); return card
def _keywords(a, b):
    out = []; ws = [(t, w) for t, w in _W if a + .25 <= t < b - .45]
    k = 0
    while k < len(ws):
        t, w = ws[k]; c = _re.sub(r'[^\w$%,\-\']', '', w).strip(',')
        if c.upper() in ('R$', 'US$') and k + 1 < len(ws):
            nxt = _re.sub(r'[^\w,%]', '', ws[k + 1][1]); out.append((t, f'{c.upper()} {nxt}')); k += 2; continue
        if _re.search(r'\d', c):
            nx = _re.sub(r'[^\w%]', '', ws[k + 1][1]).lower() if k + 1 < len(ws) else ''
            units = {'%': '%', 'por': '%', 'anos': 'ANOS', 'meses': 'MESES', 'trimestres': 'TRIMESTRES', 'bilhões': 'BILHÕES', 'bilhão': 'BILHÃO',
                     'milhões': 'MILHÕES', 'gramas': 'GRAMAS', 'centavos': 'CENTAVOS', 'lojas': 'LOJAS', 'vezes': 'VEZES', 'franquias': 'FRANQUIAS', 'funcionários': 'FUNCIONÁRIOS', 'temporadas': 'TEMPORADAS'}
            if nx == 'reais': out.append((t, f'R$ {c}'))
            elif nx == 'dólares': out.append((t, f'US$ {c}'))
            elif nx in units: out.append((t, f'{c}%' if units[nx] == '%' else f'{c} {units[nx]}'))
            elif '%' in c or ',' in c or (len(c) == 4 and c.isdigit()): out.append((t, c.upper()))
        elif c.lower() in NAMES and c[:1].isupper():
            out.append((t, c.upper()))
        k += 1
    seen = set(); res = []
    for t, l in out:
        if l in seen: continue
        seen.add(l); res.append((t, l))
    return res[:2]
class _Streak:
    world = False
    def __init__(self, col=(120, 235, 255)): self.col = col
    def draw(self, fr, lt, dur):
        if lt > .3: return
        p = lt / .3; x = int(-300 + p * (1920 + 600))
        ov = fr.copy() if fr.shape[2] == 3 else None
        pts = np.int32([[x - 40, -20], [x + 40, -20], [x - 260, 1080 + 20], [x - 340, 1080 + 20]])
        if fr.shape[2] == 4: cv2.fillPoly(fr, [pts], (200, 245, 255, 235), cv2.LINE_AA)
        else:
            cv2.fillPoly(ov, [pts], (200, 245, 255), cv2.LINE_AA); cv2.addWeighted(ov, .85, fr, .15, 0, dst=fr)
class _Frame:
    world = False
    def draw(self, fr, lt, dur):
        a = min(1.0, lt / .25); c = (110, 255, 170, int(255 * a)) if fr.shape[2] == 4 else (110, 255, 170)
        m = 28; L_ = 90
        cv2.rectangle(fr, (m, m), (1920 - m, 1080 - m), c, 2, cv2.LINE_AA)
        for (x, y, sx, sy) in ((m, m, 1, 1), (1920 - m, m, -1, 1), (m, 1080 - m, 1, -1), (1920 - m, 1080 - m, -1, -1)):
            cv2.line(fr, (x, y), (x + sx * L_, y), c, 7, cv2.LINE_AA); cv2.line(fr, (x, y), (x, y + sy * L_), c, 7, cv2.LINE_AA)
_BUG = None
def _bug():
    global _BUG
    if _BUG is None:
        t = text_tile('BEM FEITO', 'anton', 34, '#effff7', 2)
        h, w = t.shape[:2]; c = np.zeros((h + 16, w + 60, 4), np.uint8)
        cv2.circle(c, (22, c.shape[0] // 2), 15, (176, 255, 61, 255), -1, cv2.LINE_AA)
        cv2.putText(c, 'B', (14, c.shape[0] // 2 + 9), cv2.FONT_HERSHEY_DUPLEX, .7, (6, 20, 15, 255), 2, cv2.LINE_AA)
        blend(c, t, 46, 8); c[..., 3] = (c[..., 3] * .85).astype(np.uint8); _BUG = c
    return _BUG
def enrich(shots):
    times = []
    for ph, lab in CHAPTERS:
        try: times.append((find(ph, 0)[0], lab))
        except Exception: pass
    times.sort(); last = None
    for sh in shots:
        lab = None
        for t, l in times:
            if sh.t0 >= t - .05: lab = l
        if lab:
            tile = _chip(lab)
            sh.screen.append(Layer({'img': tile, 'x': 1860 - tile.shape[1], 'y': 92}, .15, 'left', .35, world=False))
        real = bool(getattr(sh, 'real', None))
        bug = _bug(); sh.screen.append(Layer({'img': bug, 'x': W - 60 - bug.shape[1], 'y': 1080 - 58 - bug.shape[0]}, 0, 'fade', .2, world=False))
        if real:
            sh.screen.insert(0, _Frame()); sh.screen.append(_Streak())
        k = getattr(sh, 'kind', '')
        if k in ('datacard', 'bars', 'linechart', 'paper', 'title_card'): continue
        top = real or ('lower' in (sh.hud or {}))
        for i, (t, l) in enumerate(_keywords(sh.t0, sh.t1)):
            if l == last: continue
            last = l
            x, y = ((1500, 260 + i * 110) if top else (330 + i * 40, 930 - i * 110))
            sh.screen.append(ov_sticker(l, x, y, t_in=max(.05, t - sh.t0 - .05), rot=(-5 if i % 2 == 0 else 4), size=46))

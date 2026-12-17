# Guion de planos — Bem Feito · Doritos (18-dic-2026). Reparto pedido: ~35% material real del editor / ~65% Claude
# (fondos, formato 2D HUMANO, gráficas, mapas, contadores). Primeros 8 min con máxima densidad (cortes de ~2,5 s).
import engine
from scenes_dor import *
from anchors import find
from mgkit import *
counter_card = counter_hero; stamps_should_be = None
engine.DENSE_UNTIL = 480.0

P = "Pexels/Pixabay (licencia libre)"; PROP = "Grabación propia del editor"; WM = "Wikimedia Commons (revisar licencia CC)"
KIT = "Sala de prensa PepsiCo / Elma Chips (crédito 'PepsiCo/Divulgação')"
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
# ---------- recortes ----------
BAG_DOR = CUT('pacote_doritos', 'Bolsa de Doritos Queijo Nacho (frente), sin fondo.', 'pacote Doritos queijo nacho', PROP + ' (foto en casa, recortar fondo)')
BAG_LAYS = CUT('pacote_lays', "Bolsa de Lay's (frente), sin fondo.", "pacote Lay's", PROP)
BAG_CHE = CUT('pacote_cheetos', 'Bolsa de Cheetos (frente), sin fondo.', 'pacote Cheetos', PROP)
BAG_TOS = CUT('pacote_tostitos', 'Bolsa de Tostitos (frente), sin fondo. Si no se consigue en Brasil, usar foto de prensa.', 'Tostitos bag', KIT + ' · ' + PROP)
BAG_RUF = CUT('pacote_ruffles', 'Bolsa de Ruffles (frente), sin fondo.', 'pacote Ruffles', PROP)
BAG_MP = CUT('pacote_marca_propria', 'Bolsa de salgadinho de marca propia de supermercado (cualquier cadena), sin fondo.', 'salgadinho marca própria supermercado', PROP)
LATA_PEP = CUT('lata_pepsi', 'Lata de Pepsi, sin fondo.', 'lata Pepsi', PROP)
LOGO_PEP = CUT('logo_pepsico', 'Logo de PepsiCo, PNG sin fondo.', 'logo PepsiCo png', 'Wikimedia (logo) · ' + KIT)
LOGO_FL = CUT('logo_frito_lay', 'Logo de Frito-Lay, PNG sin fondo.', 'logo Frito-Lay png', 'Wikimedia (logo) · ' + KIT)
LOGO_ELMA = CUT('logo_elma_chips', 'Logo de Elma Chips, PNG sin fondo.', 'logo Elma Chips png', 'Wikimedia (logo) · ' + KIT)
BAG_DOR_OLD = CUT('doritos_antigo', 'Bolsa antigua de Doritos (años 70/80), foto de colección o de prensa histórica.', 'Doritos embalagem antiga anos 70', KIT + ' · ' + WM)

S = [
# ================= GANCHO 0:00–1:32 (máxima densidad) =================
("Sábado, 11 de junho", lambda a, b: with_rain(board(a, b, 'filme', '', '', [], [(bigtxt(960, 470, 'SÁBADO', 120, '#FFD23F'), .05, 'stamp'), (bigtxt(960, 700, '11 · 06 · 2022', 210, '#f3fff9'), .35, 'stamp')], flash=True), 12, 5)),
("Uma foto começa a rodar", lambda a, b: phone_post(a, b, ['olha o que eu achei', 'no mercado hoje kkkk'])),
("É a etiqueta de um supermercado", RM('etiqueta_doritos_prateleira', 'mp4', 'Close de una bolsa de Doritos en el estante con su etiqueta de precio debajo (grabación propia en un súper brasileño). Enfoque que entra a la etiqueta.', 'Doritos prateleira supermercado etiqueta preço', PROP, IMP, CO('NO SUPERMERCADO'), IC('circle', 960, 760, t_in=1.0, size=260))),
("Um pacote de Doritos por", lambda a, b: tagshot(a, b, 'R$ 21,99', 'DORITOS', kicker='UM PACOTE DE SALGADINHO')),
("E embaixo do preço, uma oferta", lambda a, b: tagshot(a, b, 'R$ 21,99', '2x SEM JUROS', bg='mapa', chips=False)),
("Dá para pagar em duas vezes", RM('maquininha_parcelas', 'mp4', 'Maquinita de tarjeta (POS) en un súper; un dedo selecciona "2 parcelas". Sin marca de banco visible.', 'maquininha cartão parcelar; pagamento parcelado maquininha', PROP + ' · ' + P, IMP, T('2x SEM JUROS', 540, 170, col='#FFD23F'), ST('NUM SALGADINHO!', 1450, 820, t_in=1.2))),
("A internet fez o que sempre faz", lambda a, b: scene(a, b, 'home', [G(560, 'smile', s=1.2, col='#e85d75'), C(960, 'smile', 'ear', s=1.4), G(1360, 'smile', True, s=1.2, col='#6ab7ff')], [(bubble(330, 300, 'KKKKKK', size=50), .3), (bubble(1100, 260, 'PARCELOU?!', size=42, tail='right'), .9)])),
("Piada atrás de piada", lambda a, b: board(a, b, 'grid', 'PIADA ATRÁS DE PIADA', '', [], [], [('ENTRADA + 1x', 520, 420, .2), ('CARNÊ DO SALGADINHO', 1400, 380, .5), ('CONSIGNADO PRO DORITOS', 700, 700, .8), ('SPC POR UM NACHO', 1350, 720, 1.1)])),
("O Brasil tinha chegado ao ponto", RM('corredor_salgadinhos_br', 'mp4', 'Persona de espaldas (sin cara) caminando por el pasillo de salgadinhos de un súper brasileño, cámara siguiéndola.', 'corredor salgadinhos supermercado; pessoa corredor supermercado', PROP + ' · ' + P, IMP, T('PARCELAR SALGADINHO', 540, 140), CO('BRASIL · 2022'))),
("Quatro anos depois", TR(lambda a, b: film(a, b, '2026', 'QUATRO ANOS DEPOIS', 'PLAY', 'QUEM SE EXPLICOU?', flash=False), 'glitch')),
("Foi a dona do Doritos", lambda a, b: board(a, b, 'papel', 'A DONA DO DORITOS', 'NÃO FOI O SUPERMERCADO', [(660, 320, 600, 420, LOGO_PEP, .2)], [(qmark(1440, 560, 1.2, '#c0392b'), .7, 'pop')])),
("Em fevereiro de 2026, a PepsiCo", lambda a, b: usmap(a, b, 'FEVEREIRO DE 2026', 'ESTADOS UNIDOS')),
("baixar os preços dos seus", RM('sede_pepsico', 'jpg', 'Sede de PepsiCo en Purchase, Nueva York (foto libre).', 'PepsiCo headquarters Purchase New York', WM + ' · ' + KIT, IMP, LO('PEPSICO', 'VAI BAIXAR OS PREÇOS'), T('▼ PREÇO', 540, 150, col='#3DFFB0', t_in=.8))),
("Lay's, Cheetos e Tostitos", lambda a, b: board(a, b, 'grid', 'A LINHA INTEIRA', '', [(110, 330, 400, 480, BAG_DOR, .1), (560, 330, 400, 480, BAG_LAYS, .35), (1010, 330, 400, 480, BAG_CHE, .6), (1460, 330, 400, 480, BAG_TOS, .85)], [])),
("Até quase 15", lambda a, b: counter_card(a, b, 0, 15, lambda v: f'−{int(round(v))}%', 'MAIS BARATOS · ATÉ QUASE', 'FEVEREIRO 2026 · EUA', bg='mapa')),
("E a frase oficial da empresa", RM('pepsico_placa_fachada', 'jpg', 'Placa o fachada con el nombre de PepsiCo (foto libre).', 'PepsiCo sign building', WM + ' · ' + KIT, IMP, LO('A FRASE OFICIAL', 'PEPSICO · FEVEREIRO 2026'))),
("Passamos o último ano", lambda a, b: quote(a, b, ['PASSAMOS O ÚLTIMO ANO OUVINDO', 'OS CONSUMIDORES. ELES DISSERAM', 'QUE ESTÃO SENTINDO O APERTO.'], 'PEPSICO · FEV 2026')),
("Hoje eu vou te contar", RM('prateleira_doritos_travelling', 'mp4', 'Travelling lateral lento por una pared de bolsas de Doritos en el súper.', 'prateleira Doritos supermercado', PROP, IMP, T('A MAIS FAMOSA', 540, 170), CO('DO PLANETA'))),
("do jeito mais caro possível", lambda a, b: neon(a, b, 'tag', 'Fidelidade de cliente', 'não é cheque em branco.', LIMA)),
("São três erros", TR(lambda a, b: hero(a, b, '3 ERROS', 'QUE A PEPSICO COMETEU', 'warn', CORAL_), 'whip')),
("E todos eles voltaram", lambda a, b: neon(a, b, 'down', '3 erros.', '3 karmas.', CORAL)),
("E fica até o final", lambda a, b: film(a, b, 'OUT/26', 'FICA ATÉ O FINAL', 'REC', 'O ANÚNCIO', flash=False)),
("o que a PepsiCo anunciou em outubro", RM('doritos_mesa_noite', 'mp4', 'Bolsa de Doritos sola sobre una mesa de noche, luz lateral, cámara acercándose despacio.', 'pacote Doritos mesa noite', PROP, IMP, IC('q', 1550, 320, t_in=.5, size=240))),
("Oito meses depois de pedir", lambda a, b: counter_card(a, b, 0, 8, '{} MESES', 'DEPOIS DE PEDIR DESCULPAS', bg='filme')),
("E você vai entender por que", lambda a, b: closeup_word(a, b, 'street', 'focus', 'POR QUÊ?', AMAR_, True)),
("Mas antes, uma pergunta", TR(lambda a, b: hero(a, b, '?', 'UMA PERGUNTA', 'magnifier', AMAR_, size=380), 'whip')),
("Como é que uma empresa consegue", lambda a, b: stage_cards(a, b, ('PACOTES', 'MENOS', 'ANO APÓS ANO', 'r'), ('FATURAMENTO', 'MAIS', 'COMO?', 'g'), 'VENDER MENOS, FATURAR MAIS?', '', mascot='neutral')),
# ================= ORIGEM 1:32–3:37 =================
("Califórnia, começo dos anos 60", TR(lambda a, b: film(a, b, 'ANOS 60', 'CALIFÓRNIA', 'PLAY', 'EUA', flash=False), 'glitch')),
("Dentro da Disneylândia funcionava", lambda a, b: scene(a, b, 'rest', [G(600, 'smile', s=1.1, col='#c9a86a'), G(1350, 'smile', True, s=1.1, col='#e3e6c0')], hud=H(lo=('CASA DE FRITOS', 'RESTAURANTE MEXICANO · ANOS 60')))),
("um restaurante mexicano chamado", RM('restaurante_mexicano_fachada', 'mp4', 'Fachada o interior de un restaurante mexicano clásico (banco de imágenes), sin nombres legibles.', 'restaurante mexicano fachada; mexican restaurant exterior', P, DES, CO('ANOS 60'))),
("Todo dia sobravam tortilhas", RM('tortilhas_pilha', 'mp4', 'Pila de tortillas de maíz sobre una mesa de cocina; manos separándolas.', 'tortilhas de milho; tortilla stack', P + ' · ' + PROP, IMP, T('SOBRAS', 540, 200), IC('x', 1600, 300, t_in=1.2))),
("Até que um vendedor do fornecedor", lambda a, b: scene(a, b, 'rest', [C(900, 'sly', s=1.4, shirt='#c9a86a')], [(thought(1250, 300, 'E SE…?', 52), .5)])),
("Cortar aquelas tortilhas", RM('cortando_tortilhas', 'mp4', 'Cuchillo cortando tortillas en triángulos sobre una tabla (grabación propia o banco).', 'cortando tortilha triângulos; cutting tortillas triangles', PROP + ' · ' + P, IMP, ST('TRIÂNGULOS', 1450, 280, t_in=.4))),
("Fritar, salgar e servir", RM('fritando_nachos', 'mp4', 'Triángulos de tortilla friéndose en aceite y luego con sal en un bowl.', 'fritando tortilha chips óleo; frying tortilla chips', P + ' · ' + PROP, IMP, ST('FRITAR', 420, 260, t_in=.1), ST('SALGAR', 1480, 300, t_in=.8, rot=5), ST('SERVIR', 960, 830, t_in=1.5))),
("O Petisco fez sucesso", lambda a, b: scene(a, b, 'rest', [G(500, 'smile', col='#e85d75'), G(860, 'smile', col='#6ab7ff'), G(1250, 'smile', True, col='#c9a86a')], [(bubble(300, 300, 'MAIS UM!', size=46), .3), (bubble(1050, 260, 'QUE CROCANTE!', size=38, tail='right'), .9)])),
("E um executivo de marketing", lambda a, b: scene(a, b, 'room', [EX(900, 'smile', extra=tie('#ffd9dc') + glasses(), col='#FF8A3D', s=1.5)], hud=H(lo=('ARCH WEST', 'MARKETING · FRITO-LAY')))),
("percebeu que aquilo podia ir", lambda a, b: neon(a, b, 'up', 'De um restaurante', 'para o país inteiro.', LIMA)),
("Em 1966, o Doritos virou", lambda a, b: usmap(a, b, '1966 · EM TODO O PAÍS', 'O PRIMEIRO DE TORTILHA')),
("o primeiro salgadinho de tortilha", RM('doritos_sabores_variados', 'mp4', 'Varias bolsas de Doritos de distintos sabores sobre una mesa, cámara girando (grabación propia).', 'Doritos sabores pacotes mesa', PROP, DES, CO('O PRIMEIRO DE TORTILHA'))),
("Em 1972, chegou o sabor", TR(lambda a, b: film(a, b, '1972', 'QUEIJO NACHO', 'PLAY', 'EUA', flash=False), 'whip')),
("aquele pó laranja", RM('macro_po_laranja', 'mp4', 'Macro del polvo naranja de queso en un chip de Doritos, cámara lenta (grabación propia).', 'Doritos macro queijo nacho', PROP, IMP, T('O PÓ LARANJA', 540, 170, col='#FFD23F'))),
("O nome vem do Espanhol", lambda a, b: board(a, b, 'papel', 'DORITOS', 'DO ESPANHOL', [(1300, 340, 420, 480, BAG_DOR_OLD, .9)], [(bigtxt(640, 560, '“PEQUENAS', 110, '#c0392b'), .4, 'up'), (bigtxt(640, 700, 'COISAS', 110, '#c0392b'), .7, 'up'), (bigtxt(640, 840, 'DOURADAS”', 110, '#c08a1c'), 1.0, 'stamp')])),
("E o Arch West tinha tanto orgulho", lambda a, b: timeline(a, b, [('1966', 'NACIONAL', '#3DFFB0'), ('1972', 'QUEIJO NACHO', '#FFD23F'), ('2011', 'ARCH WEST · 97 ANOS', '#E6FF3C')], 'ARCH WEST')),
("a família espalhou Doritos", lambda a, b: board(a, b, 'filme', 'UMA DESPEDIDA', 'COM DORITOS', [], [(chip(500 + i * 180, 560 + (i % 2) * 120, 1.1, i * 40), .3 + i * .2, 'pop') for i in range(6)])),
("Aqui no Brasil, o Doritos chegou", lambda a, b: brmap(a, b, 'CURITIBA, PR', 'cwb')),
("Em Curitiba, no fim dos anos 50", RM('curitiba_antiga', 'jpg', 'Foto histórica de Curitiba (años 40–60), blanco y negro.', 'Curitiba antiga foto anos 50; Curitiba histórica', WM, IMP, LO('CURITIBA', 'FIM DOS ANOS 50'))),
("Elfriede Wagner e Maria Unger", lambda a, b: scene(a, b, 'kitchen', [G(760, 'smile', s=1.3, col='#e85d75'), G(1120, 'smile', True, s=1.3, col='#c9a86a')], hud=H(lo=('ELFRIEDE E MARIA', 'UM FORNO DE CASA · CURITIBA')))),
("começaram a fazer salgadinho num forno", RM('maos_massa_caseira', 'mp4', 'Manos amasando o cortando masa casera sobre una mesa de cocina (sin caras).', 'mãos massa caseira cozinha', PROP + ' · ' + P, IMP, CO('PARA PAGAR AS CONTAS'))),
("O negócio cresceu e ganhou", RM('forno_caseiro_antigo', 'mp4', 'Horno doméstico antiguo o bandeja de salgadinhos caseros saliendo del horno (banco o grabación).', 'forno antigo casa; salgadinho caseiro forno', P + ' · ' + PROP, DES, CO('O NEGÓCIO CRESCEU'))),
("El, de Elfriede", lambda a, b: board(a, b, 'papel', '', '', [], [(bigtxt(600, 520, 'EL', 260, '#c0392b'), .1, 'stamp'), (bigtxt(600, 650, 'ELFRIEDE', 60, '#1f2a25'), .3, 'up'), (bigtxt(1320, 520, 'MA', 260, '#0b6b47'), 1.4, 'stamp'), (bigtxt(1320, 650, 'MARIA', 60, '#1f2a25'), 1.6, 'up')])),
("Elma", lambda a, b: hero(a, b, 'ELMA', 'ELFRIEDE + MARIA', 'store', AMAR_, flash=True)),
("Em 1974, a PepsiCo comprou", lambda a, b: board(a, b, 'papel', '1974', 'A PEPSICO COMPRA', [(230, 360, 520, 360, LOGO_ELMA, .2), (1170, 360, 520, 360, LOGO_PEP, .9)], [('<path d="M800,540 H1110" stroke="#c0392b" stroke-width="14"/><path d="M1080,505 l40,35 l-40,35" stroke="#c0392b" stroke-width="14" fill="none"/>', .6, 'wipe')])),
("Nascia a Elma Chips", RM('elma_chips_prateleira', 'mp4', 'Estante de productos Elma Chips en un súper brasileño, travelling.', 'Elma Chips prateleira supermercado', PROP, IMP, T('É IMPOSSÍVEL', 450, 150), T('COMER UM SÓ', 640, 150, col='#FFD23F', t_in=1.0))),
("Daí em diante, a máquina", RM('linha_producao_chips', 'mp4', 'Línea de producción de papas/chips (fábrica genérica), cinta transportadora llena.', 'linha de produção batata chips fábrica; chips factory conveyor', P, IMP, LO('A MÁQUINA', 'NÃO PAROU'))),
("Dentro da PepsiCo, a divisão", RM('escritorio_corporativo', 'mp4', 'Oficina corporativa con pantallas de gráficas en crecimiento, gente de espaldas (banco).', 'escritório corporativo gráficos crescimento', P, DES, T('LEMA INTERNO', 540, 170, col='#E6FF3C'))),
("cinco para sempre", lambda a, b: neon(a, b, 'up', 'Frito-Lay:', '5 para sempre.', LIMA)),
("A meta era crescer", lambda a, b: counter_card(a, b, 0, 5, '+{}%', 'AO ANO · A META', bg='mapa')),
("Todo ano, sem parar", RM('esteira_embalagem_pacotes', 'mp4', 'Cinta de empaquetado con muchas bolsas de chips saliendo (fábrica genérica, banco).', 'esteira embalagem salgadinho fábrica; chips packaging line', P, IMP, T('TODO ANO', 540, 170), CO('SEM PARAR'))),
("a receita dessa divisão cresceu", lambda a, b: counter_card(a, b, 0, 53, '{}', 'TRIMESTRES SEGUIDOS DE ALTA', 'BLOOMBERG · RECONSTRUÇÃO', bg='filme')),
("mais de 13 anos sem", lambda a, b: hero(a, b, '13 ANOS', 'SEM UM TRIMESTRE RUIM', 'chart', LIMA_)),
("Guarda esse número, cinco", lambda a, b: film(a, b, '5', 'GUARDA ESSE NÚMERO', 'REC', 'CINCO', flash=True)),
("E da próxima vez", RM('mao_pega_doritos_close', 'mp4', 'Close: una mano toma una bolsa de Doritos del estante, cámara lenta.', 'mão pegando Doritos close', PROP, IMP, T('LEMBRA DO CINCO', 540, 170, col='#FFD23F'))),
("Se você gosta de entender", withscreen(RM('carrinho_com_salgadinhos', 'mp4', 'Carrito de súper con bolsas de salgadinho y otros productos, avanzando por el pasillo (sin caras).', 'carrinho supermercado salgadinhos', PROP + ' · ' + P, IMP, CO('TODA SEMANA, UM KARMA')), SUB(1.0))),
("E repara no tamanho do trono", RM('corredor_salgadinhos_largo', 'mp4', 'Plano abierto del pasillo de salgadinhos de un súper brasileño, cámara avanzando por el centro.', 'corredor salgadinhos supermercado', PROP, IMP, T('O TRONO', 540, 190, col='#FFD23F'))),
("Nos Estados Unidos, a Frito-Lay controla", lambda a, b: usmap(a, b, 'FRITO-LAY', 'UMA FATIA GIGANTESCA')),
("Ruffles, Tostitos", lambda a, b: board(a, b, 'papel', 'O IMPÉRIO', '', [(60, 330, 340, 430, BAG_DOR, .05), (420, 330, 340, 430, BAG_LAYS, .25), (780, 330, 340, 430, BAG_CHE, .45), (1140, 330, 340, 430, BAG_RUF, .65), (1500, 330, 340, 430, BAG_TOS, .85)], [])),
("Não é só a líder do corredor", RM('corredor_salgadinhos_eua', 'mp4', 'Pasillo de salgadinhos tipo supermercado estadounidense, muy lleno, travelling largo (banco de imágenes).', 'snack aisle supermarket USA chips', P, IMP, T('ELA É O CORREDOR', 540, 150, t_in=1.8), CO('EUA'))),
("E quando uma empresa domina", lambda a, b: scene(a, b, 'aisle', [EX(960, 'sly', s=1.4)], [(thought(1180, 300, 'ATÉ ONDE AGUENTAM?', 36), .6)])),
("o poder de subir o preço", lambda a, b: neon(a, b, 'up', 'O poder de subir o preço', 'sem perder o cliente.', CORAL)),
# ================= ERRO 1 (fondo negro/película) 4:13–5:38 =================
("Erro número um", lambda a, b: chapter(a, b, '1', 'TESTAR ATÉ ONDE O CLIENTE AGUENTA', 'filme')),
("como você compra salgadinho", RM('mao_pega_doritos', 'mp4', 'Mano tomando una bolsa de Doritos del estante sin mirar el precio (grabación propia).', 'mão pegando Doritos prateleira', PROP, IMP, CO('SEM OLHAR O PREÇO'))),
("Ninguém faz pesquisa de preço", lambda a, b: scene(a, b, 'aisle', [C(760, 'smile', 'hold', held_bag(), s=1.4)], [(thought(1150, 320, 'SÓ VONTADE', 46), .5)])),
("É impulso, é vontade", lambda a, b: seq(a, b, 'NA HORA DA COMPRA', [('fire', 'IMPULSO'), ('cart', 'VONTADE')], 'filme')),
("É o pacote que entra no carrinho", RM('salgadinho_no_caixa', 'mp4', 'Bolsa de salgadinho entrando al carrito junto a la caja del súper (de último momento).', 'salgadinho perto do caixa supermercado; compra por impulso', PROP, IMP, CO('PERTO DO CAIXA'))),
("Na pandemia, os custos subiram", RM('supermercado_pandemia', 'mp4', 'Súper en pandemia: personas con cubrebocas, estantes medio vacíos (banco de imágenes).', 'supermercado pandemia máscara; prateleiras vazias pandemia', P, IMP, T('2020', 540, 230, col='#FFD23F'), LO('PANDEMIA', 'OS CUSTOS SOBEM'))),
("Milho, óleo, embalagem", lambda a, b: seq(a, b, 'TUDO SUBIU', [('chip', 'MILHO'), ('fire', 'ÓLEO'), ('box', 'EMBALAGEM'), ('globe', 'TRANSPORTE'), ('people', 'SALÁRIO')], 'filme')),
("Toda empresa de alimentos teve", RM('fabrica_alimentos_generica', 'mp4', 'Interior de fábrica de alimentos / almacén con pallets (banco de imágenes).', 'fábrica de alimentos armazém; food factory warehouse', P, DES, T('O QUE FAZER?', 540, 170))),
("A PepsiCo escolheu repassar", lambda a, b: stamp_icon(a, b, 'A ESCOLHA DA PEPSICO', 'tag', 'REPASSAR', 'filme')),
("Segundo o jornal Boston Globe", lambda a, b: bars(a, b, 'REAJUSTE DE 2 DÍGITOS · 8 TRIMESTRES', [(q, 10, CORAL, '2 DÍG.') for q in ('T1·22', 'T2·22', 'T3·22', 'T4·22', 'T1·23', 'T2·23', 'T3·23', 'T4·23')], 'FONTE: BOSTON GLOBE', grow=1.0)),
("em 2022 e 2023", RM('etiquetas_preco_trocando', 'mp4', 'Etiquetas de precio de salgadinhos en el estante, close, cámara recorriendo varios precios.', 'etiquetas preço salgadinho prateleira close', PROP, IMP, LO('2022 E 2023', 'REAJUSTE ATRÁS DE REAJUSTE'))),
("2 anos inteiros de reajuste", lambda a, b: counter_card(a, b, 0, 10, '+{}%', 'OU MAIS · DOIS ANOS INTEIROS', bg='filme')),
("E no começo, funcionou", lambda a, b: scene(a, b, 'aisle', [C(700, 'angry', 'hold', held_bag(), s=1.35), G(1250, 'neutral', True)], [(bubble(380, 300, 'TÁ CARO…', size=46), .4), (bubble(1000, 260, 'MAS EU LEVO', size=40, tail='right'), 1.4)])),
("O consumidor reclamava", RM('cliente_balanca_cabeca', 'mp4', 'Persona (sin cara) mira el precio en el estante, duda y aun así toma la bolsa.', 'cliente olhando preço prateleira', PROP, IMP, T('MAS COMPRAVA', 540, 160))),
("Os relatórios saíam bonitos", RM('relatorio_grafico_subindo', 'mp4', 'Manos pasando hojas de un reporte con gráficas que suben, o laptop mostrando gráfica en alza (banco).', 'relatório gráfico crescimento mãos', P, IMP, T('RELATÓRIOS BONITOS', 540, 140), ST('RECEITA ▲', 1450, 820, t_in=.6))),
("E é aqui que está a resposta", lambda a, b: closeup_word(a, b, 'room', 'focus', 'A RESPOSTA', AMAR_, True)),
("Dá para vender menos pacotes", lambda a, b: stage_cards(a, b, ('PACOTES', 'MENOS', 'VOLUME CAINDO', 'r'), ('CADA PACOTE', 'MAIS CARO', 'RECEITA SUBINDO', 'g'), 'A RESPOSTA', '', mascot='sly')),
("Segundo dados da empresa", lambda a, b: linechart(a, b, 'DORITOS NO WALMART', [.22, .38, .52, .64, .72], ['2021', '2022', '2023', '2024', '2025'], 'DATASEMBLY VIA BLOOMBERG', col=CORAL, marks=((4, 'QUASE +50%'),))),
("Em algumas lojas, os pacotes grandes", lambda a, b: tagshot(a, b, 'US$ 7+', '≈ R$ 35', kicker='UM SACO DE SALGADINHO')),
("Mas existe um tipo de reajuste", RM('verso_pacote_peso', 'mp4', 'Mano girando una bolsa de Doritos para mostrar el peso impreso atrás; enfoque al número de gramos.', 'pacote Doritos verso peso gramas', PROP, IMP, T('NA ETIQUETA, NÃO', 540, 160))),
("E foi esse o segundo erro", TR(lambda a, b: closeup_word(a, b, 'room', 'smug', 'ERRO 2', AMAR_, False), 'glitch')),
# ================= ERRO 2 (cuadrícula) 5:38–7:34 =================
("Erro número 2", lambda a, b: chapter(a, b, '2', 'TIRAR O SALGADINHO DE DENTRO DO PACOTE', 'grid')),
("No começo de 2022, consumidores", RM('pacote_na_balanca', 'mp4', 'Bolsa de salgadinho sobre una báscula de cocina, se ve el número (grabación propia).', 'pacote salgadinho balança cozinha', PROP, IMP, T('MAIS LEVE?', 540, 170), CO('EUA · 2022'))),
("A Frito-Lay confirmou", lambda a, b: board(a, b, 'papel', '', '', [(660, 260, 600, 380, LOGO_FL, .1)], [('<g transform="translate(960,800) rotate(-6)"><rect x="-330" y="-80" width="660" height="160" rx="14" fill="none" stroke="#c0392b" stroke-width="12"/><text y="40" text-anchor="middle" font-family="Anton" font-size="120" fill="#c0392b">CONFIRMADO</text></g>', .6, 'stamp')])),
("O pacote tinha caído de", lambda a, b: product_spot(a, b, 'O PACOTE ENCOLHEU', '276 g → 262 g · 9,75 → 9,25 ONÇAS', 'shrink')),
("em gramas de cerca de", RM('dois_pacotes_lado_a_lado', 'mp4', 'Dos bolsas de Doritos lado a lado sobre la mesa, la cámara pasa de una a otra.', 'dois pacotes Doritos mesa', PROP, IMP, T('276 g → 262 g', 540, 150, col='#FFD23F'))),
("Na prática, uns 5 salgadinhos", lambda a, b: chips_minus(a, b)),
("Lembra do número", lambda a, b: film(a, b, '5', 'LEMBRA DO NÚMERO?', 'REC', 'CINCO', flash=True)),
("E a explicação da empresa", lambda a, b: scene(a, b, 'room', [EX(960, 'smile', s=1.5, col='#FF8A3D')], hud=H(lo=('O PORTA-VOZ', 'FRITO-LAY · 2022')))),
("Um porta-voz disse que a inflação", lambda a, b: quote(a, b, ['A INFLAÇÃO ESTÁ ATINGINDO TODO MUNDO.', 'TIRAMOS SÓ UM POUQUINHO DO PACOTE', 'PARA MANTER O MESMO PREÇO.'], 'PORTA-VOZ DA FRITO-LAY · 2022', bg='mapa')),
("só um pouquinho do pacote", RM('mao_comendo_salgadinho', 'mp4', 'Mano sacando chips de una bolsa y comiendo (sin cara), luz cálida.', 'mão comendo salgadinho pacote', PROP, IMP, ST('SÓ UM POUQUINHO', 1400, 820, t_in=.4))),
("Agora olha o outro lado", lambda a, b: neon(a, b, 'scale', 'Pacote mais leve.', 'Lucro mais pesado.', CORAL)),
("Um relatório do gabinete", RM('capitolio_eua', 'jpg', 'Capitolio de Estados Unidos en Washington (foto libre).', 'US Capitol Washington', WM + ' · ' + P, IMP, LO('SENADO DOS EUA', 'GABINETE DO SEN. BOB CASEY'), ST('REDUFLAÇÃO', 1450, 300, t_in=.8))),
("o lucro operacional da Frito-Lay", lambda a, b: iso_bars(a, b, '2021 → 2022', [('PACOTE', 5, CORAL_, '−5%'), ('LUCRO', 9, MENTA_, '+9%')], 'GABINETE DO SEN. BOB CASEY', callout=('LUCRO OPERACIONAL', '+9%', 'FRITO-LAY · AMÉRICA DO NORTE'))),
("Enquanto isso, o seu pacote", RM('balanca_close_numero', 'mp4', 'Close al display de la báscula con la bolsa encima (otra toma).', 'balança digital close número', PROP, DES, T('MAIS LEVE', 540, 170, col='#FF4F5E'))),
("E salgadinho é o pior produto", lambda a, b: product_spot(a, b, 'O PRODUTO PERFEITO', 'PARA ESCONDER A REDUÇÃO', 'air')),
("O pacote já vem cheio de ar", RM('apertando_pacote_ar', 'mp4', 'Manos apretando una bolsa de salgadinho inflada (se nota el aire).', 'apertando pacote salgadinho ar', PROP, IMP, ST('AR', 450, 300, t_in=.3), ST('PARA NÃO QUEBRAR', 1400, 820, t_in=1.2, rot=4))),
("Quando você abre um saco estufado", RM('abrindo_pacote_meio_vazio', 'mp4', 'Bolsa abierta mirada desde arriba: se ve medio vacía.', 'pacote salgadinho aberto meio vazio', PROP, IMP, T('ENGANAÇÃO', 540, 200, col='#FF4F5E', t_in=3.2))),
("E o brasileiro conhece bem", lambda a, b: brmap(a, b, 'BRASÍLIA', 'bsb')),
("Foi por causa dele que, desde 2021", lambda a, b: stamp_icon(a, b, 'DESDE 2021', 'doc', 'AVISO OBRIGATÓRIO')),
("obriga as empresas a avisar", RM('aviso_quantidade_reduzida', 'jpg', 'Cualquier empaque brasileño con el aviso de cantidad reducida al frente.', 'embalagem aviso quantidade reduzida; reduflação aviso', PROP, IMP, ST('QUANTIDADE REDUZIDA', 960, 830, t_in=.5, rot=-3))),
("E aqui eu quero saber de você", withscreen(lambda a, b: scene(a, b, 'aisle', [C(960, 'smile', s=1.4)], [(bubble(1150, 280, 'E VOCÊ?', size=56, tail='right'), .3)]), COM(.5))),
("Doritos ou a marca do próprio", lambda a, b: versus(a, b, BAG_DOR, BAG_MP, 'grid', 'O QUE VAI PRO CARRINHO?')),
("Doritos ou marca própria", RM('mao_entre_dois_pacotes', 'mp4', 'Mano dudando entre una bolsa de Doritos y una de marca propia en el estante.', 'mão escolhendo salgadinho marca própria', PROP, IMP, COM(.1))),
("Porque essa escolha, repetida", lambda a, b: counter_card(a, b, 0, 1000000, lambda v: f'{int(v):,}'.replace(',', '.'), 'VEZES · ESSA ESCOLHA', bg='mapa', dur=1.4)),
("Mas o terceiro erro", lambda a, b: scene(a, b, 'room', [EX(960, 'sly', s=1.5)], [(thought(1300, 300, 'NÃO É COMIGO', 42), .5)])),
# ================= ERRO 3 (papel crema) 7:34–9:28 =================
("Erro número 3", lambda a, b: chapter(a, b, '3', 'IGNORAR QUEM AVISOU', 'papel')),
("Janeiro de 2024", lambda a, b: eumap(a, b)),
("O Carrefour, uma das maiores", RM('fachada_carrefour', 'jpg', 'Fachada de un hipermercado Carrefour (foto libre; idealmente de Francia).', 'Carrefour hypermarché façade', WM + ' · ' + P, IMP, LO('CARREFOUR', 'FRANÇA · JANEIRO DE 2024'))),
("dizendo que não vai mais vender", lambda a, b: scene(a, b, 'aisle_empty', [], [('<g transform="translate(960,470)"><rect x="-470" y="-150" width="940" height="300" rx="16" fill="#fffdf4" stroke="#FF4F5E" stroke-width="10"/><text y="-50" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="46" fill="#c0392b">AVISO AOS CLIENTES</text><text y="30" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="40" fill="#1f2a25">NÃO VENDEMOS MAIS ESTA MARCA</text><text y="94" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="34" fill="#1f2a25">AUMENTO DE PREÇO INACEITÁVEL</text></g>', .3)], hud=H(co='FRANÇA · 2024'))),
("A briga atinge lojas também", RM('supermercado_europa', 'mp4', 'Pasillo de supermercado europeo (banco de imágenes), sin marcas legibles.', 'European supermarket aisle', P, DES, LO('ITÁLIA · BÉLGICA · ESPANHA', 'A BRIGA SE ESPALHA'))),
("Pepsi, tudo", lambda a, b: board(a, b, 'papel', 'TUDO FORA', '', [(200, 330, 440, 460, BAG_DOR, .05), (740, 330, 440, 460, BAG_LAYS, .25), (1280, 330, 440, 460, LATA_PEP, .45)], [(f'<path d="M{x},380 L{x+340},760 M{x+340},380 L{x},760" stroke="#c0392b" stroke-width="18" stroke-linecap="round"/>', 1.0 + i * .25, 'stamp') for i, x in enumerate((250, 790, 1330))])),
("Para ser justo, supermercado", RM('negociacao_aperto_mao', 'mp4', 'Dos personas negociando en una mesa / apretón de manos tenso (banco, sin caras claras).', 'negociação empresarial mesa aperto de mão', P, IMP, T('QUEDA DE BRAÇO', 540, 150, col='#FF4F5E'))),
("A PepsiCo disse que o problema", lambda a, b: quote(a, b, ['UMA NEGOCIAÇÃO DE CONTRATO', 'QUE DEU ERRADO.'], 'PEPSICO (VERSÃO DA EMPRESA)')),
("E depois de uns três meses", lambda a, b: counter_card(a, b, 0, 3, '{} MESES', 'ATÉ O ACORDO NA FRANÇA', bg='papel')),
("Mas o recado ficou pendurado", RM('prateleira_buraco', 'mp4', 'Estante de salgadinhos con un hueco vacío en el medio (grabación propia).', 'prateleira vazia salgadinho', PROP, IMP, CO('À VISTA DE TODO MUNDO'))),
("Esse salgadinho está caro demais", lambda a, b: neon(a, b, 'tag', 'Esse salgadinho', 'está caro demais.', CORAL)),
("E nos Estados Unidos, outro gigante", lambda a, b: usmap(a, b, 'OUTRO GIGANTE', 'EUA')),
("Segundo a Bloomberg, o Walmart", RM('fachada_walmart', 'jpg', 'Fachada de una tienda Walmart en EE. UU. (foto libre).', 'Walmart store exterior', WM + ' · ' + P, IMP, LO('WALMART', 'MAIS DE 1 ANO AVISANDO'))),
("Os preços não caíram", lambda a, b: stamp_icon(a, b, 'OS PREÇOS', 'tag', 'NÃO CAÍRAM')),
("Então o Walmart fez", lambda a, b: shelfshare(a, b)),
("Os metros que eram da Frito-Lay", RM('prateleira_marca_propria_eua', 'mp4', 'Estante de salgadinhos de marca propia de un súper estadounidense (banco de imágenes).', 'store brand chips shelf supermarket', P, IMP, T('MARCA PRÓPRIA', 450, 140), T('E CONCORRENTES', 640, 120, col='#FFD23F', t_in=1.2))),
("Um salgadinho enrolado", RM('salgadinho_enrolado_picante', 'mp4', 'Bolsa de Takis o salgadinho enrollado picante (grabación propia).', 'Takis salgadinho', PROP, IMP, LO('TAKIS', 'DE UMA EMPRESA MEXICANA'))),
("E a prateleira, nesse negócio", RM('prateleira_altura_olhos', 'mp4', 'Estante de salgadinhos a la altura de los ojos, cámara a la altura de una persona; luego la mano señala los productos de abajo.', 'prateleira altura dos olhos supermercado', PROP, IMP, ST('ALTURA DOS OLHOS', 1400, 300, t_in=.3), T('O HÁBITO', 540, 860, t_in=3.0, col='#FFD23F'))),
("Quando ele some da vista", RM('pacote_empurrado_fundo', 'mp4', 'Bolsa de salgadinho empujada al fondo del estante / estante inferior.', 'prateleira de baixo salgadinho', PROP, DES, T('O HÁBITO ENFRAQUECE', 540, 140))),
("Segundo a mesma reconstrução", RM('reuniao_executivos_debate', 'mp4', 'Reunión de ejecutivos discutiendo alrededor de una mesa (banco, de espaldas o desenfocados).', 'reunião executivos discussão sala', P, IMP, LO('MESES DE DEBATE', 'SEGUNDO A BLOOMBERG'), ST('BAIXAR OU NÃO?', 1450, 300, t_in=1.0))),
("Quando Rachel Ferdinando assumiu", lambda a, b: scene(a, b, 'room', [EX(960, 'neutral', s=1.5, col='#8B5CF6')], hud=H(lo=('RACHEL FERDINANDO', 'PEPSICO FOODS EUA · 2025')))),
("Os preços precisavam cair", lambda a, b: neon(a, b, 'down', 'Os preços', 'precisavam cair.', LIMA)),
("Mesmo assim, o corte amplo", lambda a, b: timeline(a, b, [('2025', 'A CONCLUSÃO', '#3DFFB0'), ('2026', 'O CORTE', '#FF4F5E')], 'UM ANO DE ESPERA')),
("E enquanto a empresa esperava", RM('relogio_parede', 'mp4', 'Reloj de pared avanzando (time-lapse) o caja registradora imprimiendo un ticket largo.', 'relógio parede time lapse; nota fiscal imprimindo', P, DES, CO('A CONTA CRESCIA'))),
("E foi aí que tudo voltou", lambda a, b: closeup_word(a, b, 'street', 'focus', 'VOLTOU.', AMAR_, True)),
# ================= O KARMA (cuadrícula + glitch) 9:30–12:51 =================
("Aqui começa o karma", TR(lambda a, b: title_card(a, b, 'AQUI COMEÇA\nO KARMA', 'grid', flash=True), 'glitch')),
("Depois de 53 trimestres", lambda a, b: linechart(a, b, 'RECEITA FRITO-LAY', [.15, .3, .45, .6, .75, .88, .8, .7], ['2012', '', '', '', '', '2024', '', '2025'], 'ILUSTRATIVO · BLOOMBERG', col=CORAL, marks=((5, '53 TRIMESTRES'), (7, 'QUEDA')))),
("Segundo pessoas próximas", RM('executivo_lendo_relatorio', 'mp4', 'Persona en traje revisando un informe/gráfica en una oficina (sin cara, banco de imágenes).', 'executivo lendo relatório gráfico escritório', P, DES, CO('ABAIXO DA META'))),
("a divisão de salgadinhos ficou abaixo", lambda a, b: bars(a, b, 'META × RESULTADO', [('META', 100, GREEN, 'META'), ('2023', 88, CORAL, 'ABAIXO'), ('2024', 86, CORAL, 'ABAIXO')], 'BLOOMBERG · FONTES PRÓXIMAS', grow=1.0)),
("Mais de um bilhão de dólares", lambda a, b: counter_card(a, b, 0, 1, '−US$ {} BI', 'POR ANO · ABAIXO DA META', bg='mapa')),
("Lembra do Lema", lambda a, b: film(a, b, '5', 'FRITO-LAY 5 PARA SEMPRE', 'REC', 'O LEMA', flash=True)),
("O cinco que era orgulho", lambda a, b: chips_minus(a, b, 'papel', 'OS 5 QUE SUMIRAM', '#c0392b')),
("E o para sempre durou", RM('cliente_fazendo_conta', 'mp4', 'Persona en el súper haciendo cuentas en el celular frente al estante (sin cara).', 'pessoa calculando celular supermercado', PROP + ' · ' + P, IMP, T('ATÉ O CLIENTE', 450, 150), T('FAZER A CONTA', 640, 150, col='#FFD23F', t_in=1.2))),
("Em fevereiro de 2025, a própria", lambda a, b: quote(a, b, ['ANOS DE AUMENTOS DE DOIS DÍGITOS', 'ENFRAQUECERAM A DEMANDA.'], 'PEPSICO ADMITE · FEV 2025 (RESUMO)', bg='filme')),
("junto com mudanças no gosto", RM('consumidor_escolhe_saudavel', 'mp4', 'Persona que en el súper cambia una bolsa de salgadinho por un snack saludable o fruta (sin cara).', 'consumidor escolhendo lanche saudável supermercado', P + ' · ' + PROP, IMP, LO('O GOSTO MUDOU', 'E O PREÇO PESOU'))),
("E aí chegou alguém", lambda a, b: scene(a, b, 'wallst', [WK(-100, 960, s=1.4, shirt='#8B5CF6', t1=b - a)], hud=H(co='WALL STREET'))),
("Setembro de 2025, a Elliott", RM('wall_street_bolsa', 'mp4', 'Wall Street / fachada de la Bolsa de Nueva York (banco de imágenes).', 'Wall Street New York Stock Exchange', P + ' · ' + WM, IMP, LO('ELLIOTT', 'FUNDO ATIVISTA · SET 2025'))),
("revela uma participação de cerca", lambda a, b: counter_card(a, b, 0, 4, 'US$ {} BI', 'PARTICIPAÇÃO NA PEPSICO', 'ELLIOTT · SETEMBRO 2025', bg='filme')),
("Fundo ativista é aquele", RM('bolsa_valores_telas', 'mp4', 'Pantallas de bolsa de valores con números verdes y rojos (banco).', 'bolsa de valores telas cotações', P, IMP, T('FUNDO ATIVISTA', 540, 160, col='#8B5CF6'), ST('COMPRA AÇÕES', 420, 820, t_in=.8), ST('EXIGE MUDANÇAS', 1450, 820, t_in=1.6, rot=4))),
("E a Elliott pressionou", RM('reuniao_conselho', 'mp4', 'Sala de reuniones de directorio, ejecutivos de espaldas o desenfocados (banco).', 'reunião conselho executivos sala', P, DES, CO('PRESSÃO'))),
("Em dezembro de 2025 veio o acordo", lambda a, b: stamp_icon(a, b, 'DEZEMBRO DE 2025', 'handshake', 'ACORDO')),
("A PepsiCo prometeu cortar quase", lambda a, b: counter_card(a, b, 0, 20, '−{}%', 'DOS PRODUTOS NOS EUA', bg='papel')),
("e usar a economia para baixar", RM('prateleira_muitos_sabores', 'mp4', 'Estante con muchísimos sabores/variedades de salgadinho (sensación de exceso).', 'prateleira muitos sabores salgadinho', PROP + ' · ' + P, DES, T('MENOS PRODUTOS', 450, 140), T('PREÇO MENOR', 640, 140, col='#3DFFB0', t_in=1.0))),
("Pouco antes, a empresa já tinha", RM('fabrica_eua_exterior', 'mp4', 'Exterior de una fábrica de alimentos en EE. UU. con portón cerrado (banco de imágenes).', 'factory exterior closed gate USA', P, IMP, ST('FECHADA', 1450, 300, bg='#FF4F5E', col='#ffffff', t_in=.6), LO('FÁBRICAS FRITO-LAY', 'FECHAMENTO NOS EUA'))),
("Se você está curtindo essa história", withscreen(RM('tigela_salgadinho_festa', 'mp4', 'Bowl de salgadinhos en una mesa de fiesta, manos tomando (sin caras).', 'tigela salgadinho festa mãos', PROP + ' · ' + P, IMP, CO('A PARTE MAIS IRÔNICA')), SUB(.4))),
("3 de fevereiro de 2026", TR(lambda a, b: film(a, b, '03/02/26', 'DIAS ANTES DO SUPER BOWL', 'PLAY', 'EUA', flash=False), 'whip')),
("uma das datas que mais vendem", RM('festa_futebol_americano', 'mp4', 'Fiesta en casa con mesa de snacks y pelota de fútbol americano genérica (sin logos de la NFL ni transmisiones).', 'festa futebol americano salgadinhos; game day party snacks', P, IMP, T('DATA DE SALGADINHO', 540, 150))),
("A PepsiCo anuncia o corte", lambda a, b: counter_card(a, b, 0, 15, lambda v: f'−{int(round(v))}%', 'ATÉ QUASE · NO PREÇO', "LAY'S · DORITOS · CHEETOS · TOSTITOS", bg='mapa', col='#3DFFB0')),
("Segundo o Wall Street Journal", lambda a, b: board(a, b, 'filme', 'DORITOS · PREÇO SUGERIDO', 'WALL STREET JOURNAL', [], [(bigtxt(960, 520, 'US$ 6,29', 150, '#8fb9aa'), .2, 'up'), ('<path d="M650,470 H1270" stroke="#FF4F5E" stroke-width="14"/>', .8, 'wipe'), (bigtxt(960, 780, 'US$ 5,49', 210, '#3DFFB0'), 1.2, 'stamp')], [('−80 CENTAVOS', 1550, 300, 1.6)])),
("E o presidente da PepsiCo", lambda a, b: scene(a, b, 'stage', [EX(960, 'neutral', s=1.5)], hud=H(lo=('RAMÓN LAGUARTA', 'PRESIDENTE DA PEPSICO')))),
("que a empresa saberia até o meio", lambda a, b: quote(a, b, ['ATÉ O MEIO DO ANO VAMOS SABER', 'SE OS CORTES FORAM SUFICIENTES.'], 'RAMÓN LAGUARTA (RESUMO)', bg='mapa')),
("Guarda essa frase", lambda a, b: film(a, b, '“…”', 'GUARDA ESSA FRASE', 'REC', 'NO FINAL', flash=True)),
("Mas antes disso, repara na ironia", lambda a, b: closeup_word(a, b, 'street', 'smug', 'IRONIA', AMAR_, False)),
("O consumidor passou anos", RM('clientes_reclamando_preco', 'mp4', 'Personas en el súper mirando precios con cara de molestia o negando con la cabeza (sin caras claras / de espaldas).', 'cliente reclamando preço supermercado', PROP + ' · ' + P, IMP, ST('TÁ CARO!', 420, 260, t_in=.2), ST('ABSURDO!', 1450, 300, t_in=1.0, rot=5))),
("Quem conseguiu fazer a empresa", RM('placa_wall_street', 'mp4', 'Placa de la calle Wall Street / edificios del distrito financiero de Nueva York (banco de imágenes).', 'Wall Street sign New York', P, IMP, LO('UM FUNDO DE WALL STREET', 'CONSEGUIU EM MESES'))),
("O desconto não veio porque", lambda a, b: stage_cards(a, b, ('O CLIENTE', 'PEDIU', 'POR ANOS', 'r'), ('O ACIONISTA', 'EXIGIU', 'E LEVOU', 'g'), 'QUEM FOI OUVIDO?', '', mascot='angry')),
("e ainda tinha outra força", RM('pessoa_saindo_corredor', 'mp4', 'Persona (de espaldas) que pasa de largo el pasillo de salgadinhos sin tomar nada.', 'pessoa passando corredor supermercado', PROP + ' · ' + P, IMP, T('OUTRA FORÇA', 540, 160))),
("pesquisadores da Universidade Cornell", RM('universidade_cornell', 'jpg', 'Campus de la Universidad Cornell (foto libre).', 'Cornell University campus', WM, IMP, LO('UNIVERSIDADE CORNELL', 'ESTUDO · DEZEMBRO 2025'))),
("Seis meses depois que alguém", RM('caneta_injetavel_generica', 'mp4', 'Pluma inyectable genérica sobre una mesa (sin marca legible), luz suave.', 'caneta injetável mesa; injection pen', P + ' · ' + PROP, IMP, LO('REMÉDIOS DA CLASSE GLP-1', 'COMO OZEMPIC E WEGOVY'))),
("os gastos no supermercado caíam", lambda a, b: counter_card(a, b, 0, 5.3, lambda v: pct(v, 1, '−'), 'GASTO NO SUPERMERCADO · EM MÉDIA', 'CORNELL · 6 MESES DEPOIS', bg='mapa')),
("E a categoria que mais caiu", lambda a, b: iso_bars(a, b, 'QUEDA DE GASTOS', [('SUPERMERCADO', 53, CORAL, '−5,3%'), ('SALGADINHOS', 100, CORAL, '≈ −10%')], 'FONTE: UNIVERSIDADE CORNELL', callout=('SALGADINHOS', '≈ −10%', 'A CATEGORIA QUE MAIS CAIU'))),
("Para ser justo, os remédios", lambda a, b: neon(a, b, 'scale', 'Não explicam tudo.', 'Mas pesam.', LIMA)),
("Mas pensa no tamanho", RM('pessoa_passa_sem_comprar', 'mp4', 'Persona (de espaldas) recorre el pasillo de snacks, mira, y sigue de largo sin tomar nada; luego toma fruta.', 'pessoa supermercado sem comprar salgadinho', PROP + ' · ' + P, IMP, T('SEM VONTADE', 540, 160, col='#FF4F5E'), ST('NEM ABRE O PACOTE', 1450, 820, t_in=1.5))),
("começava, literalmente", RM('fechando_armario', 'mp4', 'Mano que cierra la alacena dejando la bolsa de salgadinho adentro (sin cara).', 'fechando armário cozinha', PROP, DES, T('MENOS VONTADE', 540, 160))),
# ================= BRASIL 12:51–14:58 =================
("E agora vem a parte que mais importa", TR(lambda a, b: brmap(a, b, 'BRASIL', 'sp'), 'whip')),
("Para ser honesto com você", lambda a, b: closeup_word(a, b, 'home', 'focus', 'HONESTO', AMAR_, False)),
("Em novembro de 2026, a PepsiCo contou", RM('escritorio_pepsico_brasil', 'jpg', 'Oficina o fábrica de PepsiCo Brasil (foto de prensa).', 'PepsiCo Brasil escritório fábrica divulgação', KIT, IMP, LO('PEPSICO BRASIL', 'NOVEMBRO DE 2026'))),
("dobrou de tamanho aqui", lambda a, b: iso_bars(a, b, 'ALIMENTOS PEPSICO NO BRASIL', [('5 ANOS ATRÁS', 1, GREEN, '×1'), ('2026', 2, LIMA, '×2')], 'PEPSICO AO TIMES BRASIL · NOV 2026', callout=('EM 5 ANOS', '×2', 'DIVISÃO DE ALIMENTOS'))),
("Aqui, a marca ainda está forte", RM('doritos_prateleira_br_cheia', 'mp4', 'Estante brasileño lleno de Doritos (otra toma, distinta a la del inicio).', 'Doritos prateleira cheia supermercado', PROP, IMP, T('AINDA FORTE', 540, 170, col='#3DFFB0'))),
("Mas olha os sinais", lambda a, b: stamps(a, b, '3 SINAIS NA GÔNDOLA', ['1 · O PREÇO', '2 · A MARCA DO MERCADO', '3 · A CANETA'], 'grid')),
("No site do Pão de Açúcar", lambda a, b: tagshot(a, b, 'R$ 14,49', '140 g', kicker='DORITOS · SITE DO PÃO DE AÇÚCAR', bg='mapa')),
("Faz a conta comigo", lambda a, b: counter_card(a, b, 0, 103, 'R$ {}', 'O QUILO · MAIS DE', bg='papel')),
("o quilo de salgadinho de milho", RM('acougue_picanha', 'mp4', 'Mostrador de carnicería con picanha y su precio por kilo.', 'açougue picanha preço quilo', PROP + ' · ' + P, IMP, ST('MAIS QUE PICANHA?!', 1400, 820, t_in=.6))),
("Segundo, a marca do mercado", RM('marca_propria_prateleira_br', 'mp4', 'Estante de salgadinhos de marca propia del súper brasileño (travelling).', 'salgadinho marca própria prateleira', PROP, IMP, LO('SINAL 2', 'A MARCA DO MERCADO'))),
("as marcas próprias cresceram", lambda a, b: iso_bars(a, b, 'VOLUME · 1º SEMESTRE 2026', [('MARCAS PRÓPRIAS', 11, LIMA, '+11%'), ('OUTRAS MARCAS', 1, CORAL, '< +1%')], 'FONTE: NIELSENIQ', callout=('MARCAS PRÓPRIAS', '+11%', 'EM VOLUME · 1º SEM 2026'))),
("Em setembro, quase uma", RM('caixa_supermercado_br', 'mp4', 'Caja de supermercado brasileño: productos pasando por el lector (sin caras).', 'caixa supermercado leitor código de barras', PROP + ' · ' + P, IMP, T('1 EM CADA 5', 540, 170, col='#FFD23F'), LO('COMPRAS COM MARCA PRÓPRIA', 'SETEMBRO DE 2026'))),
("Um ano antes, era pouco", lambda a, b: stage_cards(a, b, ('UM ANO ANTES', '1 EM 8', 'COMPRAS', 'r'), ('SETEMBRO 2026', '1 EM 5', 'COMPRAS', 'g'), 'COM MARCA PRÓPRIA NO CAIXA', 'NIELSENIQ', mascot=False)),
("E terceiro, a caneta", RM('caneta_farmacia_br', 'mp4', 'Pluma inyectable genérica en mostrador de farmacia brasileña (sin marca legible).', 'caneta injetável farmácia', PROP + ' · ' + P, IMP, LO('SINAL 3', 'A CANETA'))),
("Em março de 2026, caiu no Brasil", lambda a, b: timeline(a, b, [('MAR', 'PATENTE CAI', '#3DFFB0'), ('JUN', 'CANETA NACIONAL · R$ 452', '#FFD23F'), ('AGO', 'ANVISA: 1º GENÉRICO', '#E6FF3C')], 'SEMAGLUTIDA NO BRASIL · 2026')),
("chegou as farmácias a primeira", lambda a, b: counter_card(a, b, 0, 452, 'R$ {}', 'A PARTIR DE · CANETA NACIONAL', 'JUNHO DE 2026', bg='mapa')),
("E em agosto, a Anvisa", RM('sede_anvisa', 'jpg', 'Sede de Anvisa en Brasilia (foto libre).', 'sede Anvisa Brasília', WM, IMP, LO('ANVISA', 'AGOSTO · 1º GENÉRICO'))),
("O remédio que mexeu no carrinho", RM('farmacia_brasil_interior', 'mp4', 'Interior de farmacia brasileña genérica (sin nombre de cadena legible).', 'farmácia interior Brasil', P + ' · ' + PROP, DES, T('MAIS ACESSÍVEL', 540, 160))),
("Nada disso derruba o Doritos", lambda a, b: stamps(a, b, 'AS MESMAS 3 FORÇAS', ['PREÇO ALTO', 'MARCA DO MERCADO', 'MENOS VONTADE'], 'papel')),
("O preço alto, a marca do mercado", RM('gondola_precos_br', 'mp4', 'Góndola brasileña con precios de salgadinhos de marca y de marca propia, uno al lado del otro.', 'gôndola salgadinhos preços marca própria', PROP, IMP, ST('AS MESMAS 3 FORÇAS', 1400, 830, t_in=.4))),
("Lá, a PepsiCo demorou", lambda a, b: closeup_word(a, b, 'street', 'focus', 'ANOS.', AMAR_, True)),
("A pergunta é se, aqui", lambda a, b: neon(a, b, 'heart', 'Aqui,', 'vai ouvir mais rápido?', LIMA)),
# ================= O OUTRO LADO 14:58–16:02 =================
("Agora, para ser justo com a empresa", RM('pepsico_brasil_fabrica', 'jpg', 'Foto de prensa de una fábrica de PepsiCo / Elma Chips en Brasil.', 'fábrica PepsiCo Brasil Elma Chips', KIT, IMP, LO('O OUTRO LADO', 'COM TODAS AS LETRAS'))),
("No terceiro trimestre de 2026, a receita", lambda a, b: counter_card(a, b, 0, 5, '+{}%', 'RECEITA TOTAL · 3º TRI 2026', 'MAIS DE', bg='mapa', col='#3DFFB0')),
("Fora dos Estados Unidos, o volume", RM('latam_supermercado_chips', 'mp4', 'Clientes en un súper latinoamericano llevando salgadinhos (sin caras).', 'supermercado América Latina salgadinhos', PROP + ' · ' + P, DES, LO('AMÉRICA LATINA', 'VOLUME EM ALTA'))),
("ganhado participação de mercado", lambda a, b: brmap(a, b, 'GANHOU MERCADO', 'sp')),
("não foi só desculpa", lambda a, b: neon(a, b, 'tag', 'O corte de preço', 'não foi só desculpa.', LIMA)),
("Segundo a Bloomberg, ao aceitar", RM('prateleira_eua_cheia', 'mp4', 'Estante de supermercado lleno y ordenado de salgadinhos (banco de imágenes).', 'chips shelf fully stocked supermarket', P, DES, CO('MAIS ESPAÇO NA PRATELEIRA'))),
("em média um aumento de dois", lambda a, b: bars(a, b, 'ESPAÇO NA PRATELEIRA', [('WALMART', 80, LIMA, '+2 DÍG.'), ('COSTCO', 80, LIMA, '+2 DÍG.'), ('TARGET', 80, LIMA, '+2 DÍG.')], 'BLOOMBERG · EM MÉDIA')),
("A empresa também começou a lançar", RM('doritos_sem_corantes', 'jpg', 'Bolsa de Doritos/Cheetos "sin colorantes artificiales" (foto de prensa).', 'Doritos no artificial colors; Doritos sem corantes', KIT, IMP, T('SEM CORANTES', 450, 140), T('ARTIFICIAIS', 640, 140, col='#3DFFB0', t_in=.6))),
("O doritos continua sendo um", RM('doritos_close_glamour', 'mp4', 'Chips de Doritos cayendo sobre una superficie oscura, cámara lenta (grabación propia).', 'Doritos caindo câmera lenta', PROP, IMP, CO('AINDA UM DOS MAIS FAMOSOS'))),
("O karma aqui não é falência", lambda a, b: neon(a, b, 'down', 'Não é falência.', 'É outra coisa.', LIMA)),
("corredor sendo obrigada", lambda a, b: stamps(a, b, 'O PREÇO DO KARMA', ['PEDIR DESCULPAS', 'FECHAR FÁBRICAS', 'CORTAR PRODUTOS', 'BAIXAR PREÇO', 'DIVIDIR DECISÕES'], 'grid')),
("baixar preço e dividir", RM('reuniao_mesa_documentos', 'mp4', 'Mesa de reunión con documentos y manos firmando/pasando papeles (sin caras, banco).', 'reunião mesa documentos mãos', P, DES, T('DIVIDIR DECISÕES', 540, 150))),
# ================= O PAGAMENTO DO BUCLE 16:02–17:42 =================
("como prometido, outubro de", lambda a, b: film(a, b, 'OUT/26', 'COMO PROMETIDO', 'PLAY', 'O RESULTADO', flash=True)),
("a hora de saber se os cortes", lambda a, b: closeup_word(a, b, 'room', 'focus', 'FUNCIONOU?', AMAR_, True)),
("mesmo depois de todo o desconto", RM('etiquetas_desconto', 'mp4', 'Etiquetas de descuento/promoción en el estante de salgadinhos.', 'etiqueta promoção salgadinho', PROP, IMP, CO('TODO O DESCONTO'))),
("reconquistar o cliente", lambda a, b: linechart(a, b, 'VOLUME · FRITO-LAY AMÉRICA DO NORTE', [.5, .5, .5, .51], ['', '', '', '3º TRI 2026'], 'PEPSICO · 3º TRI 2026', col=MENTA, marks=((3, 'ESTÁVEL'),))),
("O lucro operacional principal", lambda a, b: counter_card(a, b, 0, 12, '−{}%', 'LUCRO OPERACIONAL PRINCIPAL', 'ALIMENTOS · AMÉRICA DO NORTE', bg='filme')),
("E a empresa cortou a previsão", lambda a, b: iso_bars(a, b, 'PREVISÃO · LUCRO POR AÇÃO', [('ANTES', 6, GREEN, '5% a 7%'), ('AGORA', 3, CORAL, '2,5% a 3,5%')], 'PEPSICO · OUT 2026', callout=('NOVA PREVISÃO', '2,5–3,5%', 'ERA 5% A 7%'))),
("E então veio o anúncio", TR(lambda a, b: hero(a, b, 'AUMENTO', 'DE NOVO · INCLUSIVE DORITOS', 'up', CORAL_), 'glitch')),
("de um dígito, por causa", lambda a, b: stamps(a, b, 'O MOTIVO OFICIAL', ['COMBUSTÍVEL ▲', 'ALUMÍNIO ▲', 'MATÉRIA-PRIMA ▲'], 'filme')),
("A empresa garantiu que os novos", RM('troca_etiqueta_preco', 'mp4', 'Mano cambiando una etiqueta de precio en el estante (grabación propia).', 'trocando etiqueta preço prateleira', PROP, IMP, T('AINDA ABAIXO DO COMEÇO DO ANO', 540, 90))),
("Oito meses", lambda a, b: counter_card(a, b, 0, 8, '{} MESES', 'DO "A GENTE OUVIU" AO PRÓXIMO REAJUSTE', bg='mapa')),
("essa história tão reveladora", lambda a, b: stamps(a, b, 'O PREÇO QUE A PEPSICO PAGOU', ['13 ANOS DE ALTA', 'BILHÕES EM METAS', 'ESPAÇO NA PRATELEIRA', 'A PACIÊNCIA DOS MERCADOS'], 'papel', strike=True)),
("e a paciência dos supermercados", RM('repositor_prateleira', 'mp4', 'Empleado de súper reponiendo/reordenando el estante de salgadinhos (sin cara).', 'repositor supermercado prateleira', PROP + ' · ' + P, DES, CO('A PACIÊNCIA DOS MERCADOS'))),
("Mas a lição que o mercado", lambda a, b: neon(a, b, 'scale', 'O cliente tem limite.', 'Eles só querem medir melhor.', CORAL)),
("É que o limite", RM('mao_pesa_dois_pacotes', 'mp4', 'Mano sopesando dos bolsas de salgadinho, una en cada mano, frente al estante.', 'mãos segurando dois pacotes salgadinho', PROP, DES, T('MEDIDO COM CUIDADO', 540, 140))),
("Qual marca você parou", withscreen(RM('devolvendo_produto', 'mp4', 'Persona (sin cara) devuelve un producto al estante y se va.', 'pessoa devolvendo produto prateleira', PROP, IMP, IC('q', 1550, 300, t_in=.3, size=240)), COM(.6))),
("Você trocou por outra", lambda a, b: versus(a, b, BAG_DOR, BAG_MP, 'papel', 'TROCOU OU DESISTIU?', 'CONTA NOS COMENTÁRIOS')),
# ================= PRÓXIMO VÍDEO =================
("No próximo vídeo", lambda a, b: scene(a, b, 'stage', [], [('<g transform="translate(960,560)"><rect x="-330" y="-220" width="660" height="440" rx="30" fill="#0b1513" stroke="#8B5CF6" stroke-width="10" filter="url(#glow)"/><rect x="-290" y="-180" width="580" height="360" rx="16" fill="#1a1036"/><ellipse cx="0" cy="20" rx="160" ry="60" fill="#2b2b2b"/><rect x="150" y="10" width="160" height="22" rx="10" fill="#2b2b2b"/></g>', .2, 'stamp'), ('<text x="960" y="170" text-anchor="middle" font-family="Anton" font-size="96" fill="#f3fff9">PRÓXIMO VÍDEO</text>', .0, 'fade')], hud=H(co='PELA TELEVISÃO, DE MADRUGADA'), flash=True)),
("ginástica pela televisão", RM('tv_antiga_madrugada', 'mp4', 'Televisión encendida en una sala oscura de madrugada, luz azul en la pared (sin contenido de TV reconocible en pantalla).', 'televisão ligada sala escura madrugada', PROP + ' · ' + P, DES, IC('q', 1550, 300, t_in=.6, size=220))),
("num programa de TV e que hoje", withscreen(lambda a, b: board(a, b, 'filme', '', '', [], [(bigtxt(960, 560, 'RECUPERAÇÃO', 170, '#FF4F5E'), .3, 'stamp'), (bigtxt(960, 730, 'JUDICIAL', 170, '#FF4F5E'), .6, 'stamp')]), SUB(2.4))),
# ================= FECHO CIRCULAR =================
("Volta comigo para junho de 2022", TR(lambda a, b: phone_post(a, b, ['o Brasil chegou ao ponto', 'de parcelar salgadinho'], kicker='JUNHO DE 2022'), 'glitch')),
("Quatro anos depois, quem precisou parcelar", lambda a, b: board(a, b, 'filme', 'QUATRO ANOS DEPOIS', '', [], [(bigtxt(960, 560, 'QUEM PARCELOU', 150, '#f3fff9'), .3, 'up'), (bigtxt(960, 760, 'FOI A PEPSICO', 170, '#FFD23F'), 1.0, 'stamp')])),
("parcelou a confiança", lambda a, b: tagshot(a, b, 'CONFIANÇA', 'EM PARCELAS', kicker='A PEPSICO PARCELOU', chips=False)),
("Um corte de preço aqui", lambda a, b: stamps(a, b, 'AS PARCELAS', ['1ª · UM CORTE DE PREÇO', '2ª · UM PRODUTO A MENOS', '3ª · "AGORA VAI SER DIFERENTE"'], 'papel')),
("ainda faltam muitas parcelas", lambda a, b: hero(a, b, '4 DE ?', 'PARCELAS DA CONFIANÇA', 'clock', AMAR_)),
("batizou o seu salgadinho", lambda a, b: scene(a, b, 'rest', [EX(860, 'smile', extra=tie('#ffd9dc') + glasses(), col='#FF8A3D', s=1.5)], [(bubble(1060, 250, 'PEQUENAS COISAS DOURADAS', size=30, tail='right'), .4)])),
("que herdou a ideia", RM('doritos_dourado_macro', 'mp4', 'Macro de chips de Doritos dorados con luz cálida, cámara lenta (grabación propia).', 'Doritos macro dourado', PROP, IMP, T('COMO SE FOSSE OURO', 540, 120, col='#FFD23F', t_in=2.6))),
("Porque nenhuma marca", lambda a, b: title_card(a, b, 'NENHUMA MARCA É\nGRANDE DEMAIS…', 'aisle')),
("Bem feito", lambda a, b: title_card(a, b, 'BEM FEITO.', 'wallst', flash=True)),
]

END = 1123.0
def plan():
    out = []; last = 0
    for ph, fn in S:
        t0, _ = find(ph, max(0, last - 0.5)); out.append((t0, ph, fn)); last = t0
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
            if not getattr(sh, 'trans', None) and not sh.flash and i % 3 == 1: sh.trans = 'whip'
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
CHAPTERS = [('Califórnia, começo dos anos 60', 'A ORIGEM'), ('Erro número um', 'ERRO 1 · TESTAR O LIMITE'), ('Erro número 2', 'ERRO 2 · TIRAR DO PACOTE'),
            ('Erro número 3', 'ERRO 3 · IGNORAR O AVISO'), ('Aqui começa o karma', 'O KARMA'), ('E agora vem a parte que mais importa', 'E NO BRASIL?'),
            ('Agora, para ser justo com a empresa', 'O OUTRO LADO'), ('como prometido, outubro de', 'OUTUBRO DE 2026'), ('No próximo vídeo', 'PRÓXIMO VÍDEO')]
NAMES = {'pepsico', 'frito-lay', 'walmart', 'carrefour', 'elliott', 'cornell', 'takis', 'curitiba', 'bloomberg', 'datasembly', 'anvisa', 'nielseniq',
         'ozempic', 'wegovy', 'laguarta', 'disneylândia', 'califórnia', 'elma', 'arch', 'wall', 'europa', 'frança', 'itália', 'bélgica', 'espanha', 'cheetos', 'tostitos', "lay's", 'ruffles'}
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
                     'milhões': 'MILHÕES', 'gramas': 'GRAMAS', 'centavos': 'CENTAVOS', 'lojas': 'LOJAS', 'vezes': 'VEZES', 'salgadinhos': 'SALGADINHOS'}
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

# Guion de planos v2 — Bem Feito · Garoto. ~60% material real del editor / ~40% Claude (2D, gráficas, fondos con recortes).
from scenes import *
from anchors import find

P = "Pexels/Pixabay (licencia libre)"; PROP = "Grabación propia del editor"; WM = "Wikimedia Commons (revisar licencia CC)"
KIT = "Kit de prensa Garoto/Nestlé (crédito 'Garoto/Divulgação')"; AP = "Arquivo Público do ES (dominio público)"
IMP, DES, OPC = 'IMPRESCINDIBLE', 'DESEABLE', 'OPCIONAL'

def RM(key, ext, desc, search, src, prio, *ov):
    def f(a, b, num):
        return real_slot(a, b, num, f'{num}_{key}.{ext}', desc, list(ov))
    f.spec = dict(key=key, ext=ext, desc=desc, search=search, src=src, prio=prio)
    return f
CUTS = {}
def CUT(key, desc, search, src):
    CUTS.setdefault(key, dict(desc=desc, search=search, src=src)); return f'RECORTE_{key}.png'

def C(x=900, face='smile', arm='down', extra='', s=1.5, shirt=GREEN, flip=False, y=900, **k):
    return Stander(x, y, s, shirt, face=face, arm=arm, extra=extra, flip=flip, **k)
def EX(x, face='sly', flip=False, s=1.3, y=900, col=CORAL, **k):
    return Stander(x, y, s, col, face=face, arm='down', extra=tie('#ffd9dc'), flip=flip, **k)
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
SUB = lambda t: btn_layer('sub', t); COM = lambda t: btn_layer('com', t)
T = ov_text; ST = ov_sticker; IC = ov_icon; LO = ov_lower
def CT(big, cap, t=.2, cy=None): return ov_hud(counter=(big, cap, t, cy))
def CO(txt, t=.2): return ov_hud(corner=(txt, t))

# recortes reutilizáveis
CX500 = CUT('caixa_amarela_antiga_500g', 'Caja amarilla Garoto antigua (años 80/90), foto de colección o de anuncio impreso de la época, sin fondo.', 'caixa de bombom Garoto antiga anos 90; caixa amarela Garoto 500g', WM + ' · ' + PROP + ' (foto de una caja vieja de colección)')
CX250 = CUT('caixa_amarela_hoje_250g', 'Caja amarilla Garoto actual (250 g), foto de frente, sin fondo.', 'caixa de bombom Garoto 250g', PROP + ' (foto en casa, recortar fondo)')
LOGO_G = CUT('logo_garoto', 'Logo de Garoto, PNG sin fondo.', 'logo Garoto png', KIT + ' · Wikimedia (logo)')
LOGO_N = CUT('logo_nestle', 'Logo de Nestlé, PNG sin fondo.', 'logo Nestlé png', 'Wikimedia (logo) · ' + KIT)
SERE_OLD = CUT('serenata_antigo', 'Bombón Serenata de Amor con el empaque antiguo de puntas torcidas.', 'Serenata de Amor embalagem antiga', WM + ' · foto de colección')
SERE_NEW = CUT('serenata_atual', 'Bombón Serenata de Amor con el empaque actual.', 'Serenata de Amor embalagem atual', PROP)
CARIBE = CUT('bombom_caribe', 'Bombón Caribe (empaque), sin fondo.', 'bombom Caribe Garoto', PROP)
OVO = CUT('ovo_caribe', 'Huevo de Pascua Caribe (empaque 2024), sin fondo.', 'ovo de páscoa Caribe Garoto 2024', KIT + ' · ' + PROP)
LACTA = CUT('caixa_lacta', 'Caja de bombones Lacta actual, sin fondo.', 'caixa de bombom Lacta', PROP)

S = [
# ================= GANCHO (casi todo real, texto grande encima) =================
("Dezembro de 2026", RM('fachada_farmacia_noite', 'mp4', 'Fachada de farmacia brasileña de noche con decoración navideña (sin nombre de la cadena legible). Toma estable, 4–5 s.', 'fachada farmácia noite natal; drogaria noite', PROP + ' · ' + P, IMP, LO('BRASIL', 'DEZEMBRO DE 2026'), CO('NATAL'))),
("Numa das maiores redes", RM('farmacia_pilha_natal', 'mp4', 'Pasillo de farmacia con la pila de cajas amarillas de bombones junto a la caja, decoración navideña. Cámara lenta acercándose.', 'farmácia natal caixa de bombom pilha; corredor farmácia natal chocolate', PROP + ' · ' + P, IMP, LO('PERTO DO CAIXA', 'A PILHA DE NATAL'))),
("E no meio dela, ela", RM('close_pilha_caixas', 'mp4', 'Close de la pila de cajas amarillas, foco que entra hasta una caja.', 'pilha caixas de bombom close', PROP, IMP, IC('circle', 960, 560, t_in=.5, size=300))),
("A caixa amarela da Garoto", RM('caixa_na_prateleira', 'mp4', 'La caja amarilla Garoto en el estante con su etiqueta de precio visible.', 'caixa de bombom Garoto prateleira preço', PROP, IMP, T('R$ 22,99', 540, 240, t_in=1.2), ST('A CAIXA AMARELA', 1450, 260, t_in=.3))),
("Agora pega a caixa", RM('maos_pegam_caixa', 'mp4', 'Manos tomando una caja amarilla de la pila y volteándola para ver el reverso.', 'mãos pegando caixa de bombom', PROP, IMP)),
("procura o peso", RM('close_peso_250g', 'mp4', 'Macro del peso impreso en la caja (250 g) y, si existe, de una versión de 220 g. Enfoque que entra despacio.', 'peso líquido embalagem close; caixa bombom 250g', PROP, IMP, T('250 g', 520, 260), ST('220 g?!', 1480, 300, t_in=2.6))),
("Nos anos 80", lambda a, b: board(a, b, 'papel', 'A CAIXA ENCOLHEU', 'MESMA MARCA · MESMA CAIXA', [(250, 330, 600, 420, CX500, .3), (1120, 400, 480, 340, CX250, 1.0)],
        [(bigtxt(550, 880, '500 g', 150, '#0b6b47'), .6, 'stamp'), (bigtxt(1360, 880, '250 g', 150, '#c0392b'), 1.3, 'stamp'), ('<path d="M880,560 Q990,500 1090,560" stroke="#c0392b" stroke-width="12" fill="none"/><path d="M1060,530 l34,32 l-44,12" stroke="#c0392b" stroke-width="12" fill="none"/>', 1.1, 'wipe')], [('MEIO QUILO!', 520, 230, .8)])),
("fazendo a conta pela etiqueta", RM('etiqueta_preco', 'jpg', 'Foto de la etiqueta de precio en el estante (R$ 22,99 o el precio del día, que se vea el precio por kilo).', 'etiqueta preço prateleira farmácia; preço por quilo etiqueta', PROP, IMP, T('+ DE R$ 90', 470, 200), T('O QUILO', 650, 110, t_in=.5))),
("E o brasileiro respondeu", RM('pessoa_devolve_caixa', 'mp4', 'Persona (de espaldas o sin cara) mira una caja de bombones y la deja de nuevo en el estante.', 'pessoa devolvendo produto prateleira; cliente desiste compra supermercado', PROP + ' · ' + P, IMP, CO('SEM PROTESTO'), IC('x', 1600, 260, t_in=1.5))),
("No primeiro trimestre de 2025", lambda a, b: datacard(a, b, 'KANTAR · 1º TRIMESTRE 2025', '−19%', 'CHOCOLATE DENTRO DE CASA (VOLUME)', 'FONTE: KANTAR · VS. 1º TRI 2024', flash=True)),
("brasileiras caiu", RM('carrinho_supermercado', 'mp4', 'Carrito de supermercado pasando por el pasillo de chocolates sin detenerse; o el pasillo de chocolates con poca gente.', 'corredor de chocolates supermercado; carrinho supermercado corredor', P + ' · ' + PROP, DES, T('−19%', 520, 260, col='#ff4f5e'), LO('CONSUMO EM CASA', 'EM VOLUME'))),
("eu vou te contar como", lambda a, b: scene(a, b, 'home', [C(760, 'smile', 'hold', held_box(), s=1.35), G(1120, 'smile', True, s=1.2, col='#e85d75'), G(560, 'angry', False, s=1.0, col='#6ab7ff')], [(thought(950, 330, 'O ÚLTIMO É MEU!', 38), .6)])),
("grama, tirando o motivo da briga", RM('mao_ultimo_bombom', 'mp4', 'Varias manos (familia) alcanzando el último bombón de una caja casi vacía.', 'mãos pegando último bombom; família dividindo chocolate', PROP, IMP, T('GRAMA POR GRAMA', 540, 170))),
("São três decisões", lambda a, b: board(a, b, 'filme', '3 DECISÕES', '', [], [(bigtxt(960, 640, '= 3 KARMAS', 150, '#9dffd0'), .6, 'stamp')], flash=True)),
("E fica até o final", RM('caixa_vazia_um_bombom', 'mp4', 'Caja amarilla abierta casi vacía con un solo bombón al fondo (Caribe). Cámara lenta.', 'caixa de bombom vazia último bombom', PROP, IMP, IC('q', 1500, 360, t_in=.8, size=260), CO('NO FINAL'))),
("provou que o problema", lambda a, b: neon(a, b, 'heart', 'O problema', 'nunca foi o brasileiro.')),
("Mas antes, uma pergunta", RM('caixa_amarela_mesa', 'mp4', 'Caja amarilla sola sobre una mesa, giro lento de cámara alrededor.', 'caixa de bombom mesa giro', PROP, IMP, IC('q', 1550, 320, t_in=.4, size=240))),
("encolheu pela metade, porque", lambda a, b: board(a, b, 'grid', 'POR QUE AINDA ELA?', 'A PERGUNTA DO VÍDEO', [(760, 330, 400, 300, CX250, .2)], [(bigtxt(960, 900, '½', 160, '#e6ff3c'), .8, 'stamp')])),
# ================= ORIGEM =================
("Vila Velha, Espírito Santo", RM('vila_velha_aerea', 'mp4', 'Vista aérea o panorámica de Vila Velha (Prainha / bahía). Foto o video.', 'Vila Velha vista aérea; Vila Velha ES a partir do Convento da Penha', WM + ' · ' + P, IMP, LO('VILA VELHA, ES', '16 DE AGOSTO DE 1929'))),
("Um imigrante alemão", lambda a, b: scene(a, b, 'old', [C(860, 'smile', extra=tophat(), shirt='#8a6a4a', s=1.4)], hud=H(lo=('O FUNDADOR', 'IMIGRANTE ALEMÃO · 1929')))),
("abre uma pequena fábrica de balas", lambda a, b: film(a, b, '1929', 'UMA FÁBRICA DE BALAS NA PRAINHA', 'PLAY', 'VILA VELHA')),
("Para vender, ele", lambda a, b: scene(a, b, 'old', [WK(150, 820, s=.95, shirt='#c9a86a', extra=tray(), t1=b - a), WK(1900, 1150, s=.9, shirt='#a8cdb8', extra=tray(), flip=True, t1=b - a)], hud=H(co='OS MENINOS DOS TABULEIROS'))),
("pontos de bonde da cidade", RM('bonde_antigo', 'jpg', 'Foto histórica de un tranvía (bonde) en Vitória/Vila Velha (años 1920–40), blanco y negro.', 'bonde Vitória ES antigo foto histórica; bondes de Vitória 1930', WM + ' · ' + AP, IMP, LO('OS BONDES', 'VITÓRIA E VILA VELHA'))),
("agência de publicidade", RM('vila_velha_antiga', 'jpg', 'Foto antigua de Vila Velha o Vitória (calles, años 1920–50), blanco y negro.', 'Vila Velha antiga foto; Vitória ES anos 1930', WM + ' · ' + AP, DES, CO('1929'))),
("Os clientes não chamavam", lambda a, b: scene(a, b, 'old', [G(600, 'smile', s=1.2, col='#b9d8c2'), G(1350, 'smile', True, s=1.2, col='#e3e6c0'), C(960, 'smile', extra=tray(), shirt='#c9a86a', s=1.0)], [(bubble(380, 300, 'AS BALAS DO GAROTO!', size=40), .8)])),
("O apelido pegou", lambda a, b: board(a, b, 'papel', '"AS BALAS DO GAROTO"', 'O APELIDO VIROU MARCA', [(710, 330, 500, 380, LOGO_G, .3)], [], [('BATIZADA PELO POVO', 1450, 860, 1.0)])),
("A Garoto não foi batizada", RM('rua_vila_velha', 'mp4', 'Calle con gente caminando en Vila Velha o Vitória (actual), plano general.', 'rua Vila Velha pessoas; centro de Vitória ES pessoas', P + ' · ' + PROP, DES, T('PELO POVO', 540, 200))),
("Poucos anos depois", RM('maquinas_chocolate_antigas', 'jpg', 'Máquinas antiguas de chocolate (museo o foto histórica genérica).', 'máquina antiga de chocolate; fábrica de chocolate antiga foto', WM + ' · ' + P, DES, LO('AS PRIMEIRAS MÁQUINAS', 'DE CHOCOLATE'))),
("E em 1954", lambda a, b: film(a, b, '1954', 'NASCE A CAIXA AMARELA', 'PLAY', 'VILA VELHA')),
("a caixa amarela de bombons", lambda a, b: board(a, b, 'papel', 'A CAIXA AMARELA', 'TRADIÇÃO NACIONAL', [(660, 300, 600, 460, CX500, .2)], [], [('1954', 1500, 300, .8)])),
("Repara no que aquela caixa vendia", RM('abrindo_caixa_amarela', 'mp4', 'Caja amarilla abriéndose sobre una mesa, manos sacando bombones variados. Luz cálida.', 'abrindo caixa de bombom; bombons sortidos mesa', PROP, IMP, T('FARTURA', 540, 230, t_in=1.6), IC('x', 300, 300, t_in=.8), ST('NÃO ERA LUXO', 1480, 260, t_in=.6))),
("pesada, cheia de", RM('bombons_variados_close', 'mp4', 'Close de los bombones variados dentro de la caja (Serenata, Baton, Crocante, Opereta, Caribe), travelling lento.', 'bombons sortidos caixa close', PROP, IMP, ST('GRANDE', 400, 260, t_in=.2), ST('CHEIA', 1500, 300, t_in=1.0, rot=5), ST('NO BOLSO', 960, 830, t_in=1.8))),
("Era o presente da professora", RM('familia_mesa_natal', 'mp4', 'Familia o visitas alrededor de una mesa, entrega de un regalo envuelto, ambiente navideño brasileño (caras desenfocadas o de espaldas).', 'família natal mesa brasil; entregando presente natal; amigo secreto', P, IMP, ST('PROFESSORA', 400, 250, t_in=.2), ST('SOGRA', 1500, 300, t_in=1.0, rot=5), ST('AMIGO SECRETO', 960, 820, t_in=1.8))),
("Era a caixa que aparecia", RM('visita_chegando', 'mp4', 'Puerta que se abre y visitas llegando a una casa con un regalo; o mesa de café con caja de bombones.', 'visita chegando em casa; mesa de café com bombons', P, DES, CO('CHEGOU VISITA'))),
("a fábrica da Garoto divide", RM('fabrica_garoto_fachada', 'jpg', 'Foto de la fábrica de Garoto en Vila Velha (fachada o aérea).', 'fábrica Garoto Vila Velha foto; Chocolates Garoto fábrica divulgação', KIT, IMP)),
("convento da penha o posto", RM('convento_da_penha', 'jpg', 'Convento da Penha en lo alto del cerro.', 'Convento da Penha Vila Velha', WM + ' · ' + P, IMP, LO('AS DUAS ATRAÇÕES', 'DE VILA VELHA'))),
("Guarda esse número", lambda a, b: film(a, b, '500 g', 'GUARDA ESSE NÚMERO', 'REC', 'ANOS 80/90', flash=True)),
("Foi com essa promessa", RM('presente_embrulhado', 'mp4', 'Manos envolviendo una caja amarilla como regalo de Navidad.', 'embrulhando presente natal caixa', PROP + ' · ' + P, DES, CO('A PROMESSA: FARTURA'))),
("encolher. Se você também", RM('abrindo_caixa_infancia', 'mp4', 'Niño o adulto abriendo una caja de bombones (sin cara visible), sensación de nostalgia.', 'criança abrindo caixa de bombom; nostalgia chocolate', P + ' · ' + PROP, DES, T('MAIS LEVE?', 540, 190))),
("se inscreve no canal. Aqui", withscreen(RM('caixa_amarela_maos_inscreva', 'mp4', 'Manos sosteniendo la caja amarilla frente a la cámara (se usa con el botón de suscribirse encima).', 'mãos segurando caixa de bombom', PROP, IMP, CO('TODA SEMANA, UM KARMA')), SUB(.1))),
# ================= A VENDA E O CADE =================
("entender quem tomou as decisões", lambda a, b: scene(a, b, 'room', [EX(700), EX(1250, 'neutral', True)], hud=H(lo=('QUEM DECIDE', 'A HISTÓRIA POR TRÁS DA CAIXA')))),
("Em fevereiro de 2002", lambda a, b: board(a, b, 'papel', 'FEVEREIRO DE 2002', 'A GAROTO É VENDIDA', [(230, 360, 520, 360, LOGO_G, .2), (1170, 360, 520, 360, LOGO_N, .9)], [('<path d="M800,540 H1110" stroke="#c0392b" stroke-width="14"/><path d="M1080,505 l40,35 l-40,35" stroke="#c0392b" stroke-width="14" fill="none"/>', .6, 'wipe')], flash=True)),
("depois de disputas dentro", RM('sede_nestle_brasil', 'jpg', 'Fachada de la sede de Nestlé Brasil en São Paulo (foto de prensa o libre).', 'sede Nestlé Brasil São Paulo', KIT + ' · ' + WM, DES, LO('A VENDA', 'PARA A NESTLÉ'))),
("O negócio foi de cerca", RM('dinheiro_reais_macos', 'mp4', 'Fajos de billetes de real (genérico).', 'notas de real maço dinheiro', P, DES, T('R$ 566 MI', 520, 230, col='#e6ff3c'), LO('O NEGÓCIO · 2002', 'CERCA DE'))),
("Juntas, as duas passariam", lambda a, b: board(a, b, 'grid', '58%', 'DO MERCADO DE CHOCOLATE', [(330, 380, 440, 300, LOGO_N, .3), (1150, 380, 440, 300, LOGO_G, .5)], [(bigtxt(960, 560, '+', 160, '#e6ff3c'), .4, 'stamp')])),
("Mais da metade de todo chocolate", RM('prateleira_chocolates', 'mp4', 'Estante grande de chocolates de supermercado, travelling lateral largo.', 'prateleira de chocolates supermercado', PROP + ' · ' + P, IMP, T('MAIS DA METADE', 540, 190))),
("Só que naquela época", RM('contrato_assinatura', 'mp4', 'Manos firmando un contrato sobre una mesa de oficina (genérico).', 'assinatura de contrato mãos; executivos assinando contrato', P, IMP, T('COMPRAR PRIMEIRO,', 450, 150), T('PEDIR DEPOIS.', 640, 150, col='#ff4f5e', t_in=1.6))),
("E em fevereiro de 2004", lambda a, b: film(a, b, '2004', 'O CADE VETA O NEGÓCIO', 'PLAY', 'FEVEREIRO')),
("o órgão que defende", RM('sede_cade', 'jpg', 'Fachada de la sede del Cade en Brasilia (foto libre).', 'sede do CADE Brasília', WM, IMP, T('VETADO', 540, 240, col='#ff4f5e', t_in=1.2))),
("A Nestlé foi à justiça", lambda a, b: scene(a, b, 'court', [EX(620, 'angry'), C(1300, 'neutral', flip=True, shirt='#3a4a5a')], [(bubble(560, 330, 'RECURSO!', size=44), .5), (bubble(1120, 300, 'NOVO JULGAMENTO', size=34, tail='right'), 1.6)])),
("O caso só terminou", lambda a, b: film(a, b, '2023', 'O CASO TERMINA', 'PLAY', '7 DE JUNHO')),
("quando o Cade aprovou", RM('martelo_juiz', 'mp4', 'Martillo de juez golpeando / sala de tribunal genérica.', 'martelo de juiz; tribunal julgamento', P, DES, T('21 ANOS', 520, 240), LO('APROVADO COM CONDIÇÕES', 'O PROCESSO MAIS LONGO DO CADE'))),
("E foi esse caso que inspirou", RM('documento_lei', 'mp4', 'Documento oficial/legal sobre un escritorio, mano pasando páginas (genérico).', 'documento lei papel mesa; folheando documento oficial', P, DES, T('O CASO MUDOU A LEI', 540, 150), LO('DESDE 2012', 'FUSÃO GRANDE SÓ COM AVAL DO CADE'))),
("Mas enquanto o Brasília", RM('brasilia_esplanada', 'mp4', 'Brasilia: Esplanada dos Ministérios o el Congreso al atardecer. Nada de imágenes de noticieros.', 'Brasília Esplanada dos Ministérios; Brasília entardecer', P + ' · ' + WM, IMP, LO('BRASÍLIA', 'DE QUEM É A GAROTO?'))),
("outra coisa estava acontecendo", RM('prateleira_caixas_bombom', 'mp4', 'Estante con varias cajas de bombones de distintas marcas, travelling lateral.', 'prateleira caixas de bombom supermercado', PROP + ' · ' + P, IMP, CO('NAS PRATELEIRAS'))),
("Devagar, sem anúncio", RM('caixas_close_lento', 'mp4', 'Close lento de cajas de bombones en el estante (otra toma distinta a la anterior).', 'caixas de bombom close prateleira', PROP, DES, T('SEM ANÚNCIO', 540, 200))),
# ================= ERRO 1 =================
("Erro número 1", lambda a, b: paper(a, b, 'ERRO NÚMERO UM', 'A CAIXA QUE ENCOLHEU', [(ybox(380, 560, 2.6), .9), (ybox(1180, 640, 1.3), 1.3), ('<path d="M760,700 Q900,640 1120,690" stroke="#c0392b" stroke-width="12" fill="none"/>', 1.1)])),
("de 80 e 90. Na virada", lambda a, b: bars(a, b, 'PESO DA CAIXA AMARELA', [('ANOS 80/90', 500, GREEN, '500 g'), ('ANOS 2000', 400, GREEN, '~400 g'), ('2010', 300, GREEN, '300 g'), ('HOJE', 250, CORAL, '~250 g'), ('ALGUMAS', 220, CORAL, '220 g')], 'VALORES APROXIMADOS', grow=1.0)),
("a caixa que era símbolo", lambda a, b: board(a, b, 'papel', 'METADE DO PESO', 'EM UNS 30 ANOS', [(250, 330, 600, 420, CX500, .1), (1120, 400, 480, 340, CX250, .4)], [(bigtxt(960, 900, '−50%', 170, '#c0392b'), .8, 'stamp')])),
("Isso tem nome", lambda a, b: board(a, b, 'grid', 'REDUFLAÇÃO', '', [], [], [('ISSO TEM NOME', 1450, 820, .5)], flash=True)),
("É quando o", lambda a, b: stage_cards(a, b, ('PRODUTO', 'ENCOLHE', 'MENOS GRAMAS', 'r'), ('PREÇO', 'IGUAL', 'OU ATÉ SOBE', 'r'), 'O QUE É REDUFLAÇÃO', 'EMBALAGEM PARECIDA', mascot='neutral')),
("Você não sente no momento", RM('cliente_caixa_compra', 'mp4', 'Persona pagando en la caja de farmacia/súper con una caja de bombones (sin cara).', 'cliente pagando caixa supermercado; compra chocolate caixa', PROP + ' · ' + P, DES, CO('NA HORA DA COMPRA'))),
("Você sente quando abre", RM('abre_caixa_metade', 'mp4', 'Caja abriéndose y se ve medio vacía (pocos bombones). Encenado por el editor.', 'caixa de bombom aberta poucos bombons', PROP, IMP, T('?!', 520, 300, col='#e6ff3c'))),
("E a reduflação ficou", RM('congresso_ou_ministerio', 'mp4', 'Edificio del Ministério da Justiça o vista de Brasilia (otra toma distinta).', 'Ministério da Justiça Brasília; prédio governo Brasília', WM + ' · ' + P, DES, LO('O GOVERNO AGE', 'BRASÍLIA'))),
("Desde 2021, uma portaria", lambda a, b: film(a, b, '2021', 'PORTARIA DO MINISTÉRIO DA JUSTIÇA', 'PLAY', 'BRASÍLIA')),
("obriga o fabricante a avisar", RM('aviso_reducao_embalagem', 'jpg', 'Cualquier empaque con el aviso de reducción de cantidad al frente (regla de 2021).', 'embalagem aviso redução de peso; reduflação aviso embalagem', PROP, IMP, ST('QUANTIDADE REDUZIDA', 960, 830, t_in=.6, rot=-3))),
("chegou a um ponto", RM('frente_embalagem_aviso', 'mp4', 'Mano girando un empaque hasta ver el frente con el aviso de cantidad reducida.', 'embalagem frente aviso quantidade reduzida', PROP, DES, ST('UMA REGRA PARA AVISAR QUE É MENOS', 960, 840, t_in=.5, rot=-2))),
("E não foi só uma caixa", RM('outras_caixas_bombom', 'mp4', 'Estante con cajas de otras marcas de bombones (Lacta y otras).', 'caixas de bombom Lacta prateleira', PROP, IMP, CO('A CONCORRÊNCIA TAMBÉM'))),
("A primeira caixa da Lacta", lambda a, b: board(a, b, 'papel', 'LACTA', 'O MESMO CAMINHO', [(660, 300, 600, 420, LACTA, .2)], [(bigtxt(500, 880, '1972: 500 g', 110, '#0b6b47'), .6, 'stamp'), (bigtxt(1420, 880, 'HOJE: ~250 g', 110, '#c0392b'), 2.0, 'stamp')])),
("Hoje, também gira", RM('caixa_lacta_peso', 'jpg', 'Caja de bombones Lacta actual mostrando el peso.', 'caixa bombom Lacta peso', PROP, DES, T('~250 g', 540, 240))),
("caixa amarela é a que mais dói", RM('caixa_amarela_close_memoria', 'mp4', 'Close cálido de la caja amarilla (luz de casa), con desenfoque de fondo.', 'caixa de bombom Garoto close', PROP, IMP, T('A QUE MAIS DÓI', 540, 180))),
("Agora faz a conta", lambda a, b: board(a, b, 'papel', 'FAZ A CONTA', '', [(200, 320, 420, 300, CX250, .2)], [(bigtxt(1250, 520, 'R$ 22,99 ÷ 250 g', 110, '#1f2a25'), .5, 'up'), (bigtxt(1250, 720, '≈ R$ 92 / kg', 150, '#c0392b'), 1.6, 'stamp')])),
("Isso dá quase", RM('calculadora', 'mp4', 'Manos usando una calculadora (o el celular) junto a la etiqueta de precio.', 'calculadora mãos; fazendo conta celular', PROP + ' · ' + P, DES, T('R$ 92 / kg', 520, 220, col='#ff4f5e'))),
("Mais caro do que muito corte", RM('acougue_carne', 'mp4', 'Mostrador de carnicería con cortes y precios.', 'açougue balcão carne preço', P, IMP, T('R$ 92 / kg', 520, 200), ST('MAIS QUE CARNE?!', 1450, 820, t_in=.8))),
("E repara no efeito", RM('mesa_familia_bombons', 'mp4', 'Mesa familiar con caja abierta y varias manos tomando bombones (risas, ambiente de fiesta).', 'família dividindo bombons mesa; mãos pegando bombom', PROP + ' · ' + P, IMP, CO('MEIO QUILO DAVA PRA TODOS'))),
("o bombom acaba antes", lambda a, b: scene(a, b, 'home', [G(600, 'neutral', col='#e85d75'), C(960, 'neutral', 'hold', held_box()), G(1320, 'angry', True, col='#6ab7ff')], [(thought(1150, 320, 'ACABOU?', 44), .5)])),
("Quem tirou o peso da caixa", RM('moedas_centavos', 'mp4', 'Monedas de real cayendo o apiladas (centavos).', 'moedas real centavos caindo; moedas brasileiras', P, DES, T('+ CENTAVOS', 520, 230, col='#e6ff3c'), LO('POR UNIDADE', 'E PERDEU A FARTURA'))),
("A sensação de que tinha", RM('caixa_cheia_aberta', 'mp4', 'Caja llena recién abierta, todos los bombones en fila (abundancia).', 'caixa de bombom cheia aberta', PROP, IMP, T('O SUFICIENTE', 540, 200))),
("Só que encolher a", RM('serenata_mesa_close', 'mp4', 'Un Serenata de Amor solo sobre la mesa, luz lateral, cámara acercándose.', 'Serenata de Amor bombom mesa', PROP, IMP, CO('SÓ O COMEÇO'))),
# ================= ERRO 2 =================
("Erro número 2", lambda a, b: paper(a, b, 'ERRO NÚMERO DOIS', 'O BOMBOM QUE DEIXOU DE SER BOMBOM', [(bombom(960, 650, 2.4, '#8a2a3a', '#e85d75'), .9)])),
("O Serenata de Amor é", RM('serenata_close', 'mp4', 'Close de bombones Serenata de Amor (empaque actual) girando o desenvolviéndose.', 'Serenata de Amor bombom close', PROP, IMP, T('SERENATA DE AMOR', 540, 170, t_in=.4), IC('circle', 960, 540, t_in=1.2, size=260))),
("Na embalagem antiga", lambda a, b: board(a, b, 'papel', 'A EMBALAGEM ANTIGA', '"BOMBOM RECHEADO COM CREME DE CASTANHA DE CAJU"', [(660, 310, 600, 420, SERE_OLD, .2)], [], [('PONTAS TORCIDAS', 1500, 830, 1.0)])),
("Nasceu no Espírito Santo", lambda a, b: brmap(a, b, 'ESPÍRITO SANTO')),
("Em 2022, fãs atentos", RM('serenata_embalagem_atual', 'mp4', 'Manos girando un Serenata con el empaque actual para leer el reverso.', 'Serenata de Amor embalagem verso', PROP, IMP, LO('2022', 'FÃS PERCEBEM A MUDANÇA'))),
("Passou a ser classificado", lambda a, b: board(a, b, 'grid', 'BOMBOM → WAFER', '', [(330, 330, 480, 380, SERE_OLD, .1), (1110, 330, 480, 380, SERE_NEW, .5)], [], [('WAFER?!', 1500, 820, 1.0)])),
("E muita gente jurava", RM('pessoa_provando_bombom', 'mp4', 'Persona probando un bombón y haciendo gesto de duda (cara no reconocible o de lado).', 'pessoa provando chocolate; pessoa comendo bombom dúvida', P + ' · ' + PROP, DES, T('O GOSTO MUDOU?', 540, 180))),
("Parece um detalhe técnico", RM('rotulo_serenata_wafer', 'jpg', 'Foto del reverso del empaque actual del Serenata donde se lea la denominación del producto (wafer).', 'Serenata de Amor embalagem verso denominação', PROP, IMP, T('WAFER', 540, 260, col='#ff4f5e', t_in=.3), IC('x', 380, 300, t_in=1.0))),
("O produto mais simbólico", RM('serenata_desembrulhando', 'mp4', 'Manos desenvolviendo un Serenata, macro del bombón por dentro.', 'desembrulhando bombom close', PROP, IMP, T('NEM A CATEGORIA SERVIA', 540, 130))),
("E aí veio a parte", RM('fabrica_garoto_entrada', 'jpg', 'Otra foto de la fábrica Garoto (entrada o letrero).', 'fábrica Garoto entrada letreiro', KIT + ' · ' + WM, DES, CO('A PARTE MAIS REVELADORA'))),
("encomendou uma pesquisa", lambda a, b: datacard(a, b, 'A PRÓPRIA GAROTO ENCOMENDOU', 'IPSOS', 'PESQUISA COM O PÚBLICO CAPIXABA', 'TESTE ÀS CEGAS EM LARGA ESCALA', bigcol=LIMA)),
("Um teste às cegas", lambda a, b: scene(a, b, 'lab', [G(410, 'neutral', extra=blindfold(), s=1.15, col='#e85d75'), G(1010, 'neutral', extra=blindfold(), s=1.15, col='#6ab7ff'), G(1610, 'neutral', extra=blindfold(), s=1.15, col=GREEN)], hud=H(lo=('TESTE ÀS CEGAS', 'SEM SABER QUAL ERA QUAL')))),
("E a preferida foi", lambda a, b: stage_cards(a, b, ('RECEITA', 'NOVA', 'A DE AGORA', 'r'), ('RECEITA', 'ANTIGA', 'A PREFERIDA', 'g'), 'O RESULTADO', '', mascot='smile')),
("Segundo a imprensa capixaba", lambda a, b: film(a, b, '2002', 'A FÓRMULA PREFERIDA', 'PLAY', 'O ANO DA VENDA')),
("Em maio de 2024", RM('serenata_nova_receita', 'jpg', 'Serenata de Amor de 2024 (receta nueva), foto de prensa o del producto.', 'Serenata de Amor nova receita 2024', KIT + ' · ' + PROP, IMP, LO('MAIO DE 2024', 'RECEITA INSPIRADA NA ORIGINAL'))),
("Pensa nisso", RM('teste_degustacao', 'mp4', 'Personas probando chocolate con los ojos vendados o degustación genérica (sin marca).', 'degustação às cegas chocolate; pessoa provando chocolate', P, DES, T('PRECISOU DE UM TESTE', 540, 150))),
("dizendo de graça", RM('vitoria_orla_pessoas', 'mp4', 'Gente en la playa/orla de Vitória o Vila Velha (público capixaba), plano general.', 'orla Vitória ES pessoas; Praia da Costa Vila Velha', P + ' · ' + WM, DES, T('O DE ANTES ERA MELHOR', 540, 140))),
("E aqui eu quero saber de você. Qual", RM('caixa_aberta_escolha', 'mp4', 'Caja abierta vista desde arriba (cenital) con todos los bombones.', 'caixa de bombom vista de cima', PROP, IMP, IC('q', 1550, 300, t_in=.3, size=240))),
("Qual é o primeiro bombom", RM('mao_escolhe_bombom', 'mp4', 'Mano escogiendo un bombón de la caja abierta.', 'mão escolhendo bombom caixa', PROP, IMP, COM(.2))),
("Serenata, batom, crocante", lambda a, b: scene(a, b, 'stage', [], [(bombom(380, 560, 1.3, '#8a2a3a', '#e85d75'), .0), (bombom(680, 560, 1.3, '#5a2a1a', '#c0392b'), .5), (bombom(980, 560, 1.3, '#7a4a22', '#f2c230'), 1.0), (bombom(1280, 560, 1.3, '#4a2a1a', '#6ab7ff'), 1.5), (bombom(1580, 560, 1.3, '#6a5a12', '#e6ff3c'), 2.1)], hud=H(co='QUAL SOME PRIMEIRO?'))),
("Guarda essa resposta", RM('caixa_fechando', 'mp4', 'Tapa de la caja amarilla cerrándose (cámara lenta).', 'fechando caixa de bombom', PROP, DES, CO('GUARDA ESSA RESPOSTA'))),
("terceiro erro é o que", RM('carteira_dinheiro', 'mp4', 'Manos contando billetes de reales / cartera (dinero brasileño).', 'dinheiro real notas mãos; carteira reais', P, IMP, CO('O QUE MAIS PESA NO BOLSO'))),
# ================= ERRO 3 =================
("Erro número 3", lambda a, b: paper(a, b, 'ERRO NÚMERO TRÊS', 'O PREÇO QUE NÃO DESCE', [('<text x="960" y="760" text-anchor="middle" font-family="Anton" font-size="220" fill="#c0392b">R$ ↑</text>', .9)])),
("preciso ser justo, porque", lambda a, b: neon(a, b, 'scale', 'Aqui é preciso', 'ser justo.')),
("Entre 2024 e 2025", lambda a, b: africa(a, b)),
("cacau na África sofreram", RM('cacau_plantacao', 'mp4', 'Plantación de cacao, frutos en el árbol, manos abriendo una mazorca. Genérico de África o de Espírito Santo.', 'plantação de cacau; fruto de cacau árvore; colheita de cacau', P, IMP, LO('CACAU NA ÁFRICA', 'CLIMA EXTREMO E DOENÇAS'))),
("A oferta despencou", RM('cacau_doente', 'mp4', 'Mazorcas de cacao secas/dañadas o tierra seca (sequía).', 'cacau doente; seca plantação; terra seca', P, DES, T('OFERTA ↓', 540, 220, col='#ff4f5e'))),
("o preço do cacau bateu", RM('amendoas_cacau', 'mp4', 'Granos de cacao secándose / costales de cacao en bodega.', 'amêndoas de cacau secando; sacos de cacau armazém', P, IMP, T('RECORDE', 540, 240, col='#ff4f5e'))),
("Todo fabricante de chocolate", lambda a, b: linechart(a, b, 'PREÇO INTERNACIONAL DO CACAU', [.15, .2, .45, .85, 1.0, .9], ['2023', '', '2024', '', '2025', ''], 'MERCADO INTERNACIONAL', CORAL, marks=((4, 'RECORDE'),))),
("Segundo o IBGE", lambda a, b: datacard(a, b, 'IBGE · 12 MESES ATÉ DEZ/2025', '+27,12%', 'CHOCOLATE EM BARRA E BOMBOM', 'FONTE: IBGE (IPCA)')),
("enquanto a inflação geral", lambda a, b: bars(a, b, 'EM 12 MESES ATÉ DEZEMBRO DE 2025', [('CHOCOLATE E BOMBOM', 27.12, CORAL, '+27,12%'), ('INFLAÇÃO GERAL', 4.6, GREEN, 'ABAIXO DE 5%')], 'FONTE: IBGE')),
("Dos 377 itens", RM('carrinho_compras_precos', 'mp4', 'Persona revisando precios en el súper, carrito con productos.', 'supermercado preços consumidor; carrinho compras Brasil', P + ' · ' + PROP, DES, T('SÓ 5', 470, 240, col='#e6ff3c'), T('DE 377 ITENS SUBIRAM MAIS', 650, 80, t_in=.5))),
("Até aí dá pra entender", RM('barras_chocolate_fabrica', 'mp4', 'Barras de chocolate en línea de producción (genérico).', 'linha de produção chocolate; fábrica de chocolate barras', P, DES, CO('O CACAU FICOU CARO'))),
("Mas olha o que aconteceu", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("o cacau começou a cair", lambda a, b: linechart(a, b, 'PREÇO INTERNACIONAL DO CACAU', [.2, .55, 1.0, .9, .7, .4], ['2024', '', '2025', '', '', 'ABR/26'], 'ABRIL 2026: ~60% ABAIXO DE UM ANO ANTES', GREEN, marks=((5, '−60%'),))),
("E na páscoa daquele mesmo ano", RM('ovos_pascoa_supermercado', 'mp4', 'Pasillo de huevos de Pascua colgados en un supermercado.', 'ovos de páscoa supermercado corredor', PROP + ' (archivo personal) · ' + P, IMP, T('+25%', 520, 260, col='#ff4f5e', t_in=1.5), LO('PÁSCOA 2026', 'VS. PÁSCOA ANTERIOR'))),
("A explicação do setor", RM('fabrica_chocolate_generica', 'mp4', 'Fábrica de chocolate genérica: tanques, chocolate fundido, máquinas.', 'chocolate derretido fábrica; produção de chocolate industrial', P, DES, LO('A EXPLICAÇÃO DO SETOR', 'CACAU COMPRADO NO PICO'))),
("Contratos fechados", RM('armazem_estoque', 'mp4', 'Bodega con cajas/sacos apilados (inventario).', 'armazém estoque caixas; depósito sacos', P, DES, CO('ESTOQUES DO PICO'))),
("Mas para quem está do outro lado", RM('consumidor_prateleira', 'mp4', 'Consumidor frente al estante de chocolates mirando precios (de espaldas).', 'consumidor olhando preço chocolate prateleira', PROP + ' · ' + P, IMP)),
("Quando o cacau sobe", lambda a, b: stage_cards(a, b, ('CACAU', 'SOBE ↑', '', 'r'), ('PREÇO', 'SOBE ↑', 'RÁPIDO', 'r'), 'O RECADO', '', mascot='neutral')),
("Quando o cacau cai", lambda a, b: stage_cards(a, b, ('CACAU', 'CAI ↓', '', 'g'), ('PREÇO', 'ESPERA', '…', 'r'), 'O RECADO', '', mascot='angry')),
("E foi exatamente aí", RM('pessoa_saindo_mercado', 'mp4', 'Persona saliendo del súper con una bolsa pequeña (de espaldas).', 'pessoa saindo do supermercado sacola', P + ' · ' + PROP, DES, CO('A CONTA CHEGOU'))),
# ================= KARMA =================
("Aqui começa o karma", lambda a, b: title_card(a, b, 'AQUI COMEÇA\nO KARMA', 'street', flash=True)),
("Lembra da queda", lambda a, b: datacard(a, b, 'KANTAR · 1º TRIMESTRE 2025', '−19%', 'CHOCOLATE DENTRO DE CASA', 'EM VOLUME', flash=True)),
("Fora de casa", lambda a, b: datacard(a, b, 'KANTAR · 1º TRIMESTRE 2025', '−15%', 'FORA DE CASA', 'EM VOLUME')),
("os segmentos mais atingidos", RM('tabletes_bombons_prateleira', 'mp4', 'Estante con tabletas de chocolate y cajas de bombones juntas.', 'tabletes de chocolate prateleira; bombons prateleira', PROP, IMP, ST('TABLETES', 420, 280, t_in=.4), ST('BOMBONS', 1480, 300, t_in=1.4, rot=5), CO('O CORAÇÃO DA GAROTO'))),
("Só que tem um detalhe", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("Em unidades, a queda", RM('bombons_avulsos_mao', 'mp4', 'Mano con varios bombones sueltos (unidades).', 'bombons avulsos mão', PROP, DES, T('EM UNIDADES: QUEDA MENOR', 540, 120))),
("não parou de comprar", RM('pacote_pequeno_chocolate', 'mp4', 'Mano tomando una barra pequeña o paquete chico de chocolate del estante.', 'barra pequena chocolate prateleira', PROP, IMP, CO('O PACOTE MENOR'))),
("o bombom avulso no caixa", RM('bombom_avulso_caixa', 'mp4', 'Exhibidor de bombones sueltos y barritas en la caja del súper; una mano toma uno.', 'bombom avulso caixa supermercado; chocolate checkout', PROP, IMP, ST('R$ 3', 1450, 300, t_in=1.4))),
("A caixa amarela deixou", RM('carrinho_com_caixa', 'mp4', 'Carrito de súper con una caja de bombones; la persona la saca y la devuelve al estante.', 'carrinho de compras chocolate devolvendo', PROP + ' · ' + P, IMP, T('COMPRA AUTOMÁTICA', 450, 140), T('→ ORÇAMENTO', 640, 140, col='#e6ff3c', t_in=1.4))),
("E quando a marca grande", RM('vitrine_loja_chocolate', 'mp4', 'Vitrina de tienda de chocolates (sin nombre legible), de noche.', 'vitrine loja de chocolate noite', P, DES, CO('ALGUÉM OCUPA O ESPAÇO'))),
("as chocolaterias já representavam", RM('chocolateria_loja', 'mp4', 'Interior de una chocolatería con vitrina (sin nombre de cadena legible).', 'loja de chocolate vitrine; chocolateria interior', P, IMP, T('QUASE 30%', 520, 230), LO('PÁSCOA 2024 · KANTAR', 'CHOCOLATERIAS NO VOLUME'))),
("E a própria Kantar explicou", lambda a, b: datacard(a, b, 'KANTAR · PÁSCOA 2024', 'PREÇO', 'MAIS COMPETITIVO QUE AS GRANDES MARCAS', 'O MOTIVO, SEGUNDO A KANTAR', bigcol=LIMA)),
("Pensa na ironia", RM('chocolate_artesanal_close', 'mp4', 'Close de chocolates artesanales/bombones de chocolatería.', 'chocolate artesanal close; bombons artesanais', P, DES, T('A IRONIA', 540, 220))),
("passou a aparecer", lambda a, b: stage_cards(a, b, ('ANTES', 'CARA', 'CHOCOLATERIA', 'r'), ('AGORA', 'EM CONTA', 'CHOCOLATERIA', 'g'), 'A IRONIA', '', mascot='smile')),
("E isso pesa justamente", lambda a, b: board(a, b, 'grid', 'O FORMATO DA GAROTO', 'A CAIXA DE PRESENTE', [(710, 300, 500, 380, CX250, .2)], [])),
("as caixas de chocolate foram", RM('presente_caixa_chocolate', 'mp4', 'Persona envolviendo o entregando una caja de chocolates como regalo.', 'presente caixa de chocolate; embrulhando presente', P, IMP, T('MAIS DA METADE', 540, 190))),
("A caixa continua sendo", RM('entrega_presente', 'mp4', 'Entrega de un regalo de chocolates entre dos personas (manos).', 'entregando presente chocolate mãos', P + ' · ' + PROP, DES, T('DE QUEM É A CAIXA?', 540, 160))),
("E agora olha para o tamanho", lambda a, b: closeup(a, b, 'pharm', 'focus')),
("Lembra dos mais de", lambda a, b: bars(a, b, 'NESTLÉ + GAROTO NO MERCADO', [('2002', 58, CORAL, '58%+'), ('2023', 35, GREEN, '30–40%')], 'SEGUNDO A PRÓPRIA NESTLÉ, AO CADE (JAN/2023)')),
("Num documento entregue", lambda a, b: paper(a, b, 'DOCUMENTO ENTREGUE AO CADE', 'JANEIRO DE 2023', [('<g transform="translate(960,700)"><rect x="-260" y="-170" width="520" height="340" fill="#fbf6e8" stroke="#1f2a25" stroke-width="4"/><path d="M-200,-110 h400 M-200,-60 h400 M-200,-10 h300" stroke="#1f2a25" stroke-width="10"/><text x="0" y="110" text-anchor="middle" font-family="Anton" font-size="80" fill="#c0392b">30–40%</text></g>', .8)], flash=False)),
("Reparem quem disse isso", lambda a, b: scene(a, b, 'court', [EX(960, 'neutral', s=1.4)], [(bubble(640, 280, 'FOI A DONA DA GAROTO', size=36), .8)])),
("O casamento que o Cade", RM('caixa_amarela_prateleira_lateral', 'mp4', 'La caja amarilla en el estante entre muchas marcas distintas, plano lateral.', 'caixa de bombom entre outras marcas prateleira', PROP, IMP, T('−1/3 DO ESPAÇO', 520, 200, col='#ff4f5e'), LO('EM 20 ANOS', 'SEGUNDO A PRÓPRIA NESTLÉ'))),
("E as marcas de cidades menores", RM('chocolates_regionais', 'mp4', 'Chocolates de marcas regionales/artesanales brasileñas en una feria o tienda (sin marca dominante).', 'chocolate regional brasileiro feira; chocolate artesanal Brasil', P + ' · ' + PROP, DES, CO('AS MENORES CRESCERAM'))),
("E agora vem a resposta", RM('caixa_amarela_mesa_natal', 'mp4', 'Caja amarilla sobre la mesa de Navidad, luces desenfocadas de fondo.', 'caixa de bombom mesa de natal luzes', PROP, IMP, IC('q', 1550, 320, t_in=.4, size=240), CO('A RESPOSTA'))),
("peso? Porque ninguém compra", lambda a, b: neon(a, b, 'heart', 'Ninguém compra 250 g.', 'Compra uma lembrança.')),
("A visita de domingo", RM('visita_domingo', 'mp4', 'Familia reunida un domingo, abrazos en la puerta (caras desenfocadas).', 'família domingo almoço; visita família abraço', P, DES)),
("o natal na casa da avó", RM('natal_casa_avo', 'mp4', 'Escena cálida de Navidad en familia (abuela, mesa, niños), caras desenfocadas o de espaldas.', 'natal em família avó; ceia de natal família', P, IMP, CO('A LEMBRANÇA'))),
("lembrança. E lembrança não", lambda a, b: neon(a, b, 'heart', 'Lembrança não encolhe.', 'Mas se gasta.', LIMA)),
("E cada caixa mais leve", lambda a, b: paper(a, b, 'O QUE GASTOU A LEMBRANÇA', '', [('<text x="960" y="470" text-anchor="middle" font-family="Permanent Marker" font-size="72" fill="#1f2a25">cada caixa mais leve</text>', .2), ('<text x="960" y="620" text-anchor="middle" font-family="Permanent Marker" font-size="72" fill="#1f2a25">cada receita trocada</text>', 1.2), ('<text x="960" y="770" text-anchor="middle" font-family="Permanent Marker" font-size="72" fill="#c0392b">cada reajuste que não volta</text>', 2.4)], flash=False)),
("Se você está curtindo", withscreen(RM('prateleira_bastidores', 'mp4', 'Reposición de estantes en el súper (empleado acomodando productos, sin cara).', 'repositor supermercado prateleira', P, DES), SUB(1.2))),
("capítulo que pode mudar", RM('congresso_noite', 'mp4', 'Congreso Nacional de noche iluminado.', 'Congresso Nacional noite', P + ' · ' + WM, DES, LO('O PRÓXIMO CAPÍTULO', 'NÃO É A GAROTO QUE DECIDE'))),
# ================= A LEI =================
("Em maio de 2026 foi sancionada", RM('congresso_nacional', 'mp4', 'Congreso Nacional en Brasilia (las cúpulas), de día.', 'Congresso Nacional Brasília', P + ' · ' + WM, IMP, LO('LEI 15.404', 'SANCIONADA EM MAIO DE 2026'))),
("Depois de 7 anos", lambda a, b: film(a, b, '7 ANOS', 'DE TRAMITAÇÃO NO CONGRESSO', 'PLAY', 'LEI 15.404')),
("estudo da USP", RM('laboratorio_usp', 'jpg', 'Foto de la USP (campus) o laboratorio de alimentos genérico.', 'USP campus; laboratório de alimentos', WM + ' · ' + P, DES, LO('ESTUDO DA USP', 'O NOME × O QUE HAVIA DENTRO'))),
("define, pela primeira vez", RM('rotulo_chocolate_close', 'mp4', 'Close de la etiqueta de una barra de chocolate mostrando ingredientes / % de cacao.', 'rótulo chocolate porcentagem cacau; ingredientes chocolate close', PROP, IMP, T('QUANTO CACAU?', 540, 190))),
("Para o chocolate ao leite", lambda a, b: datacard(a, b, 'LEI 15.404/2026', 'MÍN. 25%', 'SÓLIDOS DE CACAU · CHOCOLATE AO LEITE', 'PARA PODER SE CHAMAR CHOCOLATE', bigcol=LIMA)),
("E todos os produtos vão", lambda a, b: board(a, b, 'grid', 'NA FRENTE DA CAIXA', '', [(710, 300, 500, 380, CX250, .1)], [], [('CONTÉM __% DE CACAU', 960, 830, .8)])),
("ocupando pelo menos", lambda a, b: datacard(a, b, 'NA FRENTE DA EMBALAGEM', '15%', 'DA PARTE DA FRENTE, NO MÍNIMO', 'LEI 15.404/2026', bigcol=LIMA)),
("As regras passam a valer", RM('calendario_2027', 'mp4', 'Calendario cambiando de página / fecha (genérico).', 'calendário virando página; calendário 2027', P, DES, T('2027', 520, 260), LO('AS REGRAS COMEÇAM A VALER', '360 DIAS DEPOIS'))),
("Repara no que isso muda", RM('verso_embalagem_letra', 'mp4', 'Macro del reverso de un empaque con letra pequeña (tabla nutricional / peso).', 'verso embalagem letra pequena; tabela nutricional close', PROP, IMP, CO('LETRA PEQUENA, LÁ ATRÁS'))),
("só via o peso na etiqueta", RM('peso_verso_close', 'mp4', 'Dedo señalando el peso en el reverso de la caja.', 'dedo apontando peso embalagem', PROP, IMP, T('250 g', 540, 220))),
("Agora, um número que", lambda a, b: stage_cards(a, b, ('ANTES', 'PESO', 'ATRÁS, LETRA PEQUENA', 'r'), ('AGORA', '% CACAU', 'NA FRENTE, LETRA GRANDE', 'g'), 'O QUE MUDA', '', mascot='smile')),
("E o brasileiro, que já aprendeu", RM('consumidor_comparando', 'mp4', 'Persona comparando dos productos de chocolate en el estante (sin cara).', 'consumidor comparando produtos prateleira', PROP + ' · ' + P, IMP, T('COMPARAR O CACAU', 540, 160))),
("A pergunta na prateleira", RM('maos_comparando_barras', 'mp4', 'Manos sosteniendo dos barras de chocolate y comparando las etiquetas.', 'mãos comparando barras de chocolate rótulo', PROP, IMP, T('QUANTO PESA?', 450, 150), T('QUANTO CACAU TEM?', 640, 150, col='#e6ff3c', t_in=1.5))),
# ================= O OUTRO LADO =================
("Agora, para ser justo", RM('fabrica_garoto_dia', 'jpg', 'Foto de la fábrica Garoto de día (otra distinta a las anteriores).', 'fábrica Garoto Vila Velha dia', KIT + ' · ' + WM, IMP, LO('O OUTRO LADO', 'COM TODAS AS LETRAS'))),
("quebrando, nem perto disso", RM('fabrica_garoto_aerea', 'jpg', 'Foto aérea de la fábrica Garoto en Vila Velha.', 'fábrica Garoto aérea Vila Velha', KIT, IMP, LO('A FÁBRICA DE VILA VELHA', 'NÃO ESTÁ QUEBRANDO'))),
("A fábrica de Vila Velha emprega", RM('fabrica_linha_producao', 'jpg', 'Línea de producción de la fábrica Garoto (foto de prensa). Alternativa: línea de chocolate genérica.', 'linha de produção Garoto Vila Velha; fábrica de chocolate linha de produção', KIT + ' · ' + P, IMP, T('≈ 1.500', 470, 230), T('EMPREGOS DIRETOS', 640, 90, t_in=.6))),
("e continua sendo uma das maiores", RM('trabalhadores_fabrica', 'jpg', 'Trabajadores de la fábrica Garoto (foto de prensa) o trabajadores de fábrica de alimentos genéricos.', 'trabalhadores fábrica Garoto; operários fábrica alimentos', KIT + ' · ' + P, DES, LO('UMA DAS MAIORES', 'DA NESTLÉ NO MUNDO'))),
("Em 2023, a empresa anunciou", RM('fabrica_linha_moderna', 'jpg', 'Línea moderna de producción de la fábrica Garoto (foto de prensa).', 'linha de produção moderna Garoto', KIT + ' · ' + P, IMP, T('R$ 430 MI', 520, 230, col='#e6ff3c'), LO('NESTLÉ · 2023', 'INVESTIMENTO SÓ NESSA FÁBRICA'))),
("E em outubro de 2026", RM('produtores_cacau_es', 'mp4', 'Productores de cacao en Espírito Santo / finca de cacao brasileña.', 'produtor de cacau Espírito Santo; fazenda de cacau Brasil', P + ' · ' + KIT, DES, LO('OUTUBRO DE 2026', 'FEITO DE BRASIL'))),
("edição especial com fotos", RM('caixa_edicao_produtores', 'jpg', 'Caja amarilla de la edición especial con productores de cacao de Espírito Santo (oct/2026).', 'caixa Garoto edição especial produtores de cacau Feito de Brasil', KIT + ' · ' + PROP, IMP, LO('EDIÇÃO ESPECIAL', 'PRODUTORES DE CACAU DO ES'))),
("A marca está viva", RM('fabrica_investimento', 'jpg', 'Foto de prensa de la ampliación/nueva línea de la fábrica Garoto.', 'fábrica Garoto ampliação nova linha', KIT, DES, T('VIVA, GRANDE', 450, 160), T('E INVESTINDO', 640, 160, col='#e6ff3c', t_in=.8))),
("O karma aqui não é falência", lambda a, b: board(a, b, 'filme', 'NÃO É FALÊNCIA.', '', [], [(bigtxt(960, 700, 'É OUTRA COISA', 110, '#9dffd0'), .8, 'up')])),
("É ver o consumidor mais fiel", RM('consumidor_pensando', 'mp4', 'Persona con la caja amarilla en la mano, dudando, frente al estante (sin cara o de lado).', 'pessoa pensando comprar chocolate prateleira', PROP, IMP, T('VALE A PENA?', 540, 200), CO('COMPRA PENSADA'))),
# ================= O CARIBE =================
("como prometido", lambda a, b: board(a, b, 'papel', 'O BOMBOM QUE NINGUÉM QUERIA', 'COMO PROMETIDO', [(710, 330, 500, 380, CARIBE, .3)], [(qmark(1250, 560, 1.4, '#c0392b'), .9, 'pop')], flash=True)),
("Toda casa brasileira conhece", RM('caixa_sumindo_bombons', 'mp4', 'Time-lapse o secuencia: caja abierta y los bombones van desapareciendo hasta que queda uno.', 'caixa de bombom esvaziando; bombons sumindo', PROP, IMP, CO('A CENA DE TODA CASA'))),
("sobra ele, o caribe", RM('caribe_bombom', 'mp4', 'Bombón Caribe solo en el fondo de una caja vacía (lo monta el editor).', 'bombom Caribe Garoto', PROP, IMP, T('O CARIBE', 520, 230), ST('BANANA', 1480, 300, t_in=.9))),
("Em fevereiro de 2024, a Garoto", lambda a, b: board(a, b, 'grid', 'FEVEREIRO DE 2024', 'O OVO DE PÁSCOA DO CARIBE', [(710, 300, 500, 400, OVO, .2)], [])),
("lançou um ovo de páscoa", RM('ovo_caribe', 'jpg', 'Foto del huevo de Pascua Caribe (empaque).', 'ovo de páscoa Caribe Garoto', KIT + ' · ' + PROP, IMP, T('215 g', 470, 200), T('A PARTIR DE R$ 39,99', 640, 90, t_in=.6))),
("Pouca gente apostava nele", lambda a, b: closeup(a, b, 'pharm', 'smug')),
("E o Brasil enlouqueceu", lambda a, b: scene(a, b, 'store', [WK(-100 - i * 150, 900 - i * 120, s=1.0, shirt=R.choice(GREYS + ['#e85d75', '#6ab7ff', GREEN]), t1=b - a, speed=1.4 + i * .05) for i in range(6)], hud=H(co='O BRASIL ENLOUQUECEU'))),
("Famílias viajaram horas", RM('loja_fabrica_garoto', 'jpg', 'Fachada de la tienda de la fábrica Garoto en Vila Velha (foto libre o propia). La fila la animo yo; no usar video de noticiero.', 'loja da fábrica Garoto Vila Velha', WM + ' · ' + KIT, IMP, LO('LOJA DA FÁBRICA', 'VILA VELHA'))),
("O ovo esgotou semanas", lambda a, b: scene(a, b, 'store', [G(600 + i * 110, 'neutral', s=1.0) for i in range(4)], [('<g transform="translate(1150,520) rotate(-8)"><rect x="-230" y="-60" width="460" height="120" rx="12" fill="#ff4f5e"/><text y="26" text-anchor="middle" font-family="Anton" font-size="84" fill="#fff">ESGOTADO</text></g>', .4, 'stamp')])),
("A Nestlé anunciou oficialmente", RM('prateleira_vazia', 'mp4', 'Estante vacío de supermercado (agotado).', 'prateleira vazia supermercado', P, DES, T('SÓ NO ANO SEGUINTE', 540, 160))),
("No mercado livre", lambda a, b: datacard(a, b, 'MERCADO LIVRE · PÁSCOA 2024', '2º', 'OVO DE PÁSCOA MAIS VENDIDO', 'O OVO DO BOMBOM QUE SOBRAVA', bigcol=LIMA)),
("E na revenda", lambda a, b: board(a, b, 'papel', 'NA REVENDA', '', [(200, 330, 520, 420, OVO, .1)], [(bigtxt(1280, 560, 'R$ 39,99', 120, '#0b6b47'), .4, 'up'), ('<path d="M1060,520 H1500" stroke="#c0392b" stroke-width="12"/>', 1.0, 'wipe'), (bigtxt(1280, 800, 'R$ 449', 200, '#c0392b'), 1.4, 'stamp')], [('+10×', 1640, 300, 1.8)])),
("No ano seguinte, a Garoto", lambda a, b: bars(a, b, 'PRODUÇÃO DO OVO CARIBE', [('2024', 1, GREEN, '×1'), ('2025', 3, LIMA, '×3')], 'A GAROTO TRIPLICOU A PRODUÇÃO')),
("E o caribe virou até", RM('panetone_caribe', 'jpg', 'Foto del panettone Caribe (empaque).', 'panetone Caribe Garoto', KIT + ' · ' + PROP, OPC, ST('ATÉ PANETONE', 1400, 300, t_in=.3))),
("Agora, juntas duas pontas", lambda a, b: board(a, b, 'grid', 'JUNTA AS DUAS PONTAS', '', [(260, 300, 520, 400, CARIBE, .2), (1140, 300, 520, 400, SERE_OLD, .9)], [(bigtxt(520, 850, 'FILA E REVENDA', 70, '#e6ff3c'), .6, 'up'), (bigtxt(1400, 850, 'A RECEITA ANTIGA', 70, '#9dffd0'), 1.3, 'up')])),
("O que isso diz", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("Diz que o brasileiro nunca", lambda a, b: neon(a, b, 'heart', 'Nunca enjoou.', 'Cansou de pagar mais por menos.', LIMA)),
("Quando a marca entregou", lambda a, b: scene(a, b, 'store', [G(500 + i * 120, 'smile', s=1.0, col=R.choice(['#e85d75', '#6ab7ff', GREEN, '#c9a86a'])) for i in range(6)], hud=H(co='FILA NA PORTA DA FÁBRICA'))),
("O problema nunca foi o carinho", lambda a, b: neon(a, b, 'scale', 'Não foi o carinho.', 'Foi o peso e o preço.', CORAL)),
("quero saber de você. Quando", RM('caixa_amarela_maos_final', 'mp4', 'Manos sosteniendo la caja amarilla frente a la cámara, giro lento.', 'mãos segurando caixa de bombom', PROP, IMP, IC('q', 1550, 300, t_in=.3, size=240), COM(.5))),
# ================= PRÓXIMO VÍDEO =================
("No próximo vídeo", lambda a, b: scene(a, b, 'stage', [], [('<g transform="translate(960,560)"><path d="M0,-210 L230,190 L-230,190 Z" fill="#e8a33a" stroke="#ffd27a" stroke-width="10" stroke-linejoin="round"/><circle cx="-40" cy="40" r="14" fill="#c0642a"/><circle cx="50" cy="90" r="12" fill="#c0642a"/></g>', .2, 'stamp'), ('<text x="960" y="170" text-anchor="middle" font-family="Anton" font-size="96" fill="#f3fff9">PRÓXIMO VÍDEO</text>', .0, 'fade')], hud=H(co='EM 2 PARCELAS SEM JUROS?'), flash=True)),
("E da gigante por trás", RM('corredor_salgadinhos', 'mp4', 'Pasillo de botanas/salgadinhos en supermercado brasileño (sin marca dominante).', 'corredor salgadinhos supermercado', P + ' · ' + PROP, DES, T('A GIGANTE POR TRÁS', 540, 160), IC('q', 1550, 300, t_in=1.0, size=220))),
("Baixar o preço", lambda a, b: board(a, b, 'filme', 'BAIXAR O PREÇO.', '', [], [])),
("Se inscreve para não perder", withscreen(lambda a, b: closeup(a, b, 'pharm', 'smile'), SUB(.1))),
# ================= FECHO =================
("Lembra do número", lambda a, b: film(a, b, '500 g', 'LEMBRA DO NÚMERO?', 'REC', 'O INÍCIO', flash=True)),
("Volta para aquela farmácia", RM('volta_farmacia', 'mp4', 'La farmacia del inicio otra vez, pero con una persona (de espaldas) que regresa la caja a la pila.', 'pessoa devolvendo caixa na prateleira', PROP, IMP, LO('A MESMA FARMÁCIA', 'DEZEMBRO'))),
("Alguém pega", RM('devolve_caixa_close', 'mp4', 'Close de la mano dejando la caja amarilla de nuevo en la pila.', 'mão devolvendo caixa prateleira', PROP, IMP, T('250 g', 520, 230), CO('E COLOCA DE VOLTA'))),
("E leva um bom bom avulso", RM('bombom_avulso_saindo', 'mp4', 'Persona saliendo de la farmacia con un solo bombón en la mano (de espaldas).', 'pessoa saindo farmácia bombom na mão', PROP, IMP, CO('UM BOMBOM AVULSO'))),
("atrás foi o povo", lambda a, b: scene(a, b, 'old', [WK(150, 820, s=.95, shirt='#c9a86a', extra=tray(), t1=b - a), G(1300, 'smile', True, s=1.1, col='#b9d8c2')], hud=H(lo=('VILA VELHA', '97 ANOS ATRÁS')))),
("Hoje é o mesmo", RM('multidao_rua', 'mp4', 'Multitud caminando en una calle brasileña (cámara lenta), caras no identificables.', 'multidão rua Brasil câmera lenta', P, IMP, CO('O MESMO POVO'))),
("Porque nenhuma marca", lambda a, b: title_card(a, b, 'NENHUMA MARCA É\nGRANDE DEMAIS…', 'street')),
("Bem feito", lambda a, b: title_card(a, b, 'BEM FEITO.', 'pharm', flash=True)),
]

END = 1087.0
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
        sh.name = sh.name or ph; sh.anchor = ph
        shots.append(sh)
    return shots

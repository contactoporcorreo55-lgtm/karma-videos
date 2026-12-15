# Guion de planos — Bem Feito · Garoto. Cada entrada: (frase âncora da narração, fábrica(t0,t1)).
from scenes import *
import csv
from anchors import find

MAT = {}
for row in list(csv.reader(open('/home/claude/garoto/lista_material.csv')))[5:]:
    MAT[row[0]] = (row[1], row[5])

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
def RS(num, *ov):
    f, desc = MAT[num]
    return lambda a, b: real_slot(a, b, num, f, desc, list(ov))
def SUB(t): return btn_layer('sub', t)
def COM(t): return btn_layer('com', t)

def withscreen(fn, *ls):
    def g(a, b):
        sh = fn(a, b); sh.screen += list(ls); return sh
    return g

S = [
# ================= GANCHO =================
("Dezembro de 2026", lambda a, b: scene(a, b, 'street', [WK(200, 640, s=1.3, t1=b - a)], hud=H(lo=('BRASIL', 'DEZEMBRO · 2026'), co='NATAL'), flash=True)),
("Numa das maiores redes", RS('01', ov_lower('PERTO DO CAIXA', 'A PILHA DE NATAL'))),
("E no meio dela, ela", lambda a, b: scene(a, b, 'pharm', [WK(300, 1060, s=1.4, t1=2.6)], [(thought(1000, 300, '!', 80), 2.2)])),
("A caixa amarela da Garoto", lambda a, b: scene(a, b, 'pharm', [C(1150, 'smile', 'hold', held_box(), s=1.5)], hud=H(c=('R$ 22,99', 'A CAIXA AMARELA')))),
("Agora pega a caixa", RS('02')),
("procura o peso", RS('03', ov_text('250 g', 520, 260), ov_sticker('220 g?!', 1480, 300, t_in=2.6))),
("Nos anos 80", lambda a, b: stage_cards(a, b, ('ANOS 80 E 90', '500 g', 'MEIO QUILO DE BOMBOM', 'g'), ('HOJE', '250 g', 'MESMA CAIXA AMARELA', 'r'), 'A CAIXA ENCOLHEU', 'MESMA MARCA · MESMA CAIXA')),
("fazendo a conta pela etiqueta", RS('04', ov_text('+ DE R$ 90', 470, 200), ov_text('O QUILO', 650, 110, t_in=.5))),
("E o brasileiro respondeu", lambda a, b: scene(a, b, 'street', [WK(1500, 300, s=1.3, flip=True, face='neutral', t1=b - a)], hud=H(co='SEM PROTESTO'))),
("No primeiro trimestre de 2025", lambda a, b: datacard(a, b, 'KANTAR · 1º TRIMESTRE 2025', '−19%', 'CHOCOLATE DENTRO DE CASA (VOLUME)', 'FONTE: KANTAR · VS. 1º TRI 2024', flash=True)),
("brasileiras caiu", lambda a, b: neon(a, b, 'down', 'O consumo', 'caiu 19%.', CORAL)),
("eu vou te contar como", lambda a, b: scene(a, b, 'home', [C(760, 'smile', 'hold', held_box(), s=1.35), G(1120, 'smile', True, s=1.2, col='#e85d75'), G(560, 'angry', False, s=1.0, col='#6ab7ff')], [(thought(950, 330, 'O ÚLTIMO É MEU!', 38), .6)])),
("grama, tirando o motivo da briga", lambda a, b: closeup(a, b, 'home', 'smug', hud=H(c=('500 → 250 g', 'GRAMA POR GRAMA')))),
("São três decisões", lambda a, b: title_card(a, b, 'TRÊS DECISÕES.\nTRÊS KARMAS.', 'pharm', flash=True)),
("E fica até o final", lambda a, b: scene(a, b, 'stage', [], [(bombom(960, 620, 2.6, '#f2c230', '#f7d046'), .2), (qmark(1120, 520, 1.2), .8)], hud=H(co='NO FINAL'))),
("provou que o problema", lambda a, b: neon(a, b, 'heart', 'O problema', 'nunca foi o brasileiro.')),
("Mas antes, uma pergunta", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("encolheu pela metade, porque", lambda a, b: scene(a, b, 'pharm', [C(800, 'neutral', 'hold', held_box())], [(thought(880, 280, 'POR QUE AINDA ELA?', 40), .3)], hud=H(c=('?', 'A PERGUNTA DO VÍDEO')))),
# ================= ORIGEM =================
("Vila Velha, Espírito Santo", RS('05', ov_lower('VILA VELHA, ES', '16 DE AGOSTO DE 1929'))),
("Um imigrante alemão", lambda a, b: scene(a, b, 'old', [C(860, 'smile', extra=tophat(), shirt='#8a6a4a', s=1.4)], hud=H(lo=('O FUNDADOR', 'IMIGRANTE ALEMÃO · 1929')))),
("abre uma pequena fábrica de balas", lambda a, b: film(a, b, '1929', 'UMA FÁBRICA DE BALAS NA PRAINHA', 'PLAY', 'VILA VELHA')),
("Para vender, ele", lambda a, b: scene(a, b, 'old', [WK(150, 820, s=.95, shirt='#c9a86a', extra=tray(), t1=b - a), WK(1900, 1150, s=.9, shirt='#a8cdb8', extra=tray(), flip=True, t1=b - a)], hud=H(co='OS MENINOS DOS TABULEIROS'))),
("pontos de bonde da cidade", RS('06', ov_lower('OS BONDES', 'VITÓRIA E VILA VELHA'))),
("agência de publicidade", lambda a, b: closeup(a, b, 'old', 'smug')),
("Os clientes não chamavam", lambda a, b: scene(a, b, 'old', [G(600, 'smile', s=1.2, col='#b9d8c2'), G(1350, 'smile', True, s=1.2, col='#e3e6c0'), C(960, 'smile', extra=tray(), shirt='#c9a86a', s=1.0)], [(bubble(380, 300, 'AS BALAS DO GAROTO!', size=40), .8)])),
("O apelido pegou", lambda a, b: film(a, b, 'GAROTO', 'O APELIDO VIROU MARCA', 'PLAY', '1929')),
("A Garoto não foi batizada", lambda a, b: neon(a, b, 'heart', 'Batizada', 'pelo povo, na rua.')),
("Poucos anos depois", lambda a, b: scene(a, b, 'factory', [C(700, 'smile', extra=tophat(), shirt='#8a6a4a', s=1.3)], hud=H(lo=('AS PRIMEIRAS MÁQUINAS', 'DE CHOCOLATE')))),
("E em 1954", lambda a, b: film(a, b, '1954', 'NASCE A CAIXA AMARELA', 'PLAY', 'VILA VELHA')),
("a caixa amarela de bombons", lambda a, b: scene(a, b, 'stage', [], [(ybox(700, 420, 4.2), .15, 'stamp')], hud=H(lo=('A CAIXA AMARELA', 'TRADIÇÃO NACIONAL')))),
("Repara no que aquela caixa vendia", RS('07', ov_text('FARTURA', 540, 230, t_in=1.6), ov_icon('x', 300, 300, t_in=.8), ov_sticker('NÃO ERA LUXO', 1480, 260, t_in=.6))),
("pesada, cheia de", lambda a, b: stage_cards(a, b, ('GRANDE', 'CHEIA', 'BOMBONS VARIADOS', 'g'), ('PREÇO', 'NO BOLSO', 'DE QUALQUER FAMÍLIA', 'g'), 'O QUE A CAIXA VENDIA', '', mascot='smile')),
("Era o presente da professora", RS('08', ov_sticker('PROFESSORA', 400, 250, t_in=.2), ov_sticker('SOGRA', 1500, 300, t_in=1.0, rot=5), ov_sticker('AMIGO SECRETO', 960, 820, t_in=1.8))),
("Era a caixa que aparecia", lambda a, b: scene(a, b, 'home', [WK(1800, 1250, s=1.25, shirt='#e85d75', flip=True, t1=1.6), C(700, 'smile', s=1.3)], [(bubble(820, 330, 'CHEGOU VISITA!', size=40), .6)])),
("a fábrica da Garoto divide", RS('09')),
("convento da penha o posto", RS('10', ov_lower('AS DUAS ATRAÇÕES', 'DE VILA VELHA'))),
("Guarda esse número", lambda a, b: film(a, b, '500 g', 'GUARDA ESSE NÚMERO', 'REC', 'ANOS 80/90', flash=True)),
("Foi com essa promessa", lambda a, b: scene(a, b, 'home', [C(700, 'smile', 'hold', held_box(), s=1.3), G(1050, 'smile', True, col='#e85d75'), G(1250, 'smile', True, s=1.0, col='#6ab7ff')], hud=H(co='A PROMESSA: FARTURA'))),
("encolher. Se você também", lambda a, b: closeup(a, b, 'pharm', 'smug')),
("se inscreve no canal. Aqui", withscreen(lambda a, b: closeup(a, b, 'pharm', 'focus'), SUB(.1))),
# ================= A VENDA E O CADE =================
("entender quem tomou as decisões", lambda a, b: scene(a, b, 'room', [EX(700), EX(1250, 'neutral', True)], hud=H(lo=('QUEM DECIDE', 'A HISTÓRIA POR TRÁS DA CAIXA')))),
("Em fevereiro de 2002", lambda a, b: film(a, b, '2002', 'A GAROTO É VENDIDA', 'PLAY', 'FEVEREIRO', flash=True)),
("depois de disputas dentro", RS('11', ov_lower('A VENDA', 'PARA A NESTLÉ'))),
("O negócio foi de cerca", lambda a, b: datacard(a, b, 'O NEGÓCIO · 2002', 'R$ 566 MI', 'VALOR DA COMPRA (CERCA DE)', 'NESTLÉ COMPRA A GAROTO', bigcol=LIMA)),
("Juntas, as duas passariam", lambda a, b: datacard(a, b, 'NESTLÉ + GAROTO', '58%', 'DO MERCADO DE CHOCOLATE', 'MAIS DA METADE DO PAÍS', bigcol=CORAL)),
("Mais da metade de todo chocolate", lambda a, b: scene(a, b, 'room', [EX(640, 'sly'), EX(1280, 'sly', True)], [(f'<g transform="translate(960,360)"><circle r="150" fill="#1d3a33"/><path d="M0,0 L0,-150 A150,150 0 1 1 -73,131 Z" fill="#ff4f5e"/><text y="20" text-anchor="middle" font-family="Anton" font-size="80" fill="#fff">58%</text></g>', .3)])),
("Só que naquela época", lambda a, b: neon(a, b, 'law', 'Comprar primeiro,', 'pedir depois.')),
("E em fevereiro de 2004", lambda a, b: film(a, b, '2004', 'O CADE VETA O NEGÓCIO', 'PLAY', 'FEVEREIRO')),
("o órgão que defende", RS('12', ov_text('VETADO', 540, 240, col='#ff4f5e', t_in=1.2))),
("A Nestlé foi à justiça", lambda a, b: scene(a, b, 'court', [EX(620, 'angry'), C(1300, 'neutral', flip=True, shirt='#3a4a5a')], [(bubble(560, 330, 'RECURSO!', size=44), .5), (bubble(1180, 300, 'NOVO JULGAMENTO', size=36, tail='right'), 1.6)])),
("O caso só terminou", lambda a, b: film(a, b, '2023', 'O CASO TERMINA', 'PLAY', '7 DE JUNHO')),
("quando o Cade aprovou", lambda a, b: scene(a, b, 'court', [C(960, 'smile', shirt='#3a4a5a')], hud=H(lo=('21 ANOS DEPOIS', 'APROVADO COM CONDIÇÕES'), co='O MAIS LONGO DO CADE'))),
("E foi esse caso que inspirou", lambda a, b: neon(a, b, 'law', 'O caso', 'mudou a lei.')),
("Mas enquanto o Brasília", lambda a, b: scene(a, b, 'bsb', [WK(300, 900, s=1.1, shirt='#3a4a5a', face='neutral', t1=b - a)], hud=H(lo=('BRASÍLIA', 'DE QUEM É A GAROTO?')))),
("outra coisa estava acontecendo", lambda a, b: scene(a, b, 'pharm', [C(600, 'doubt' if False else 'neutral')], [(ybox(1000, 560, 1.4), .3), (ybox(1240, 600, 1.0), 1.2)], hud=H(co='NAS PRATELEIRAS'))),
("Devagar, sem anúncio", RS('13', ov_text('SEM ANÚNCIO', 540, 200))),
# ================= ERRO 1 =================
("Erro número 1", lambda a, b: paper(a, b, 'ERRO NÚMERO UM', 'A CAIXA QUE ENCOLHEU', [(ybox(380, 560, 2.6), .9), (ybox(1180, 640, 1.3), 1.3), ('<path d="M760,700 Q900,640 1120,690" stroke="#c0392b" stroke-width="12" fill="none"/>', 1.1)])),
("de 80 e 90. Na virada", lambda a, b: bars(a, b, 'PESO DA CAIXA AMARELA', [('ANOS 80/90', 500, GREEN, '500 g'), ('ANOS 2000', 400, GREEN, '~400 g'), ('2010', 300, GREEN, '300 g'), ('HOJE', 250, CORAL, '~250 g'), ('ALGUMAS', 220, CORAL, '220 g')], 'VALORES APROXIMADOS', grow=1.0)),
("a caixa que era símbolo", lambda a, b: neon(a, b, 'box', 'Metade', 'do peso.', CORAL)),
("Isso tem nome", lambda a, b: title_card(a, b, 'REDUFLAÇÃO', 'pharm', flash=True)),
("É quando o", lambda a, b: stage_cards(a, b, ('PRODUTO', 'ENCOLHE', 'MENOS GRAMAS', 'r'), ('PREÇO', 'IGUAL', 'OU ATÉ SOBE', 'r'), 'O QUE É REDUFLAÇÃO', 'EMBALAGEM PARECIDA', mascot='neutral')),
("Você não sente no momento", lambda a, b: scene(a, b, 'pharm', [C(900, 'smile', 'hold', held_box())], hud=H(co='NA HORA DA COMPRA'))),
("Você sente quando abre", lambda a, b: closeup(a, b, 'home', 'neutral', hud=H(c=('?!', 'QUANDO ABRE')))),
("E a reduflação ficou", lambda a, b: scene(a, b, 'bsb', [], hud=H(lo=('O GOVERNO AGE', 'BRASÍLIA')))),
("Desde 2021, uma portaria", lambda a, b: film(a, b, '2021', 'PORTARIA DO MINISTÉRIO DA JUSTIÇA', 'PLAY', 'BRASÍLIA')),
("obriga o fabricante a avisar", RS('14', ov_sticker('QUANTIDADE REDUZIDA', 960, 830, t_in=.6, rot=-3))),
("chegou a um ponto", lambda a, b: neon(a, b, 'tag', 'Uma regra', 'para avisar que é menos.')),
("E não foi só uma caixa", lambda a, b: scene(a, b, 'pharm', [C(700, 'neutral')], [(ybox(1050, 600, 1.2), .2), (f'<g transform="translate(1250,600) scale(1.2)"><rect width="120" height="70" rx="6" fill="#6b2a8f"/><rect x="18" y="24" width="84" height="28" rx="4" fill="#3a1450"/></g>', .6)], hud=H(co='A CONCORRÊNCIA TAMBÉM'))),
("A primeira caixa da Lacta", RS('15', ov_lower('LACTA', '1972 · 500 GRAMAS'))),
("Hoje, também gira", lambda a, b: stage_cards(a, b, ('LACTA · 1972', '500 g', 'PRIMEIRA CAIXA', 'g'), ('LACTA · HOJE', '~250 g', 'O MESMO CAMINHO', 'r'), 'NÃO FOI SÓ A GAROTO', '', mascot='neutral')),
("caixa amarela é a que mais dói", lambda a, b: closeup(a, b, 'home', 'neutral')),
("Agora faz a conta", lambda a, b: scene(a, b, 'pharm', [C(800, 'neutral', 'hold', held_box())], hud=H(c=('R$ 22,99 ÷ 250 g', 'FAZ A CONTA COMIGO')))),
("Isso dá quase", lambda a, b: datacard(a, b, 'O PREÇO DO QUILO', 'R$ 92', 'POR QUILO DE BOMBOM', 'R$ 22,99 ÷ 250 g ≈ R$ 92/kg', bigcol=CORAL)),
("Mais caro do que muito corte", RS('16', ov_text('R$ 92 / kg', 520, 200), ov_sticker('MAIS QUE CARNE?!', 1450, 820, t_in=.8))),
("E repara no efeito", lambda a, b: scene(a, b, 'home', [G(600, 'smile', col='#e85d75'), C(960, 'smile', 'hold', held_box()), G(1320, 'smile', True, col='#6ab7ff')], hud=H(co='MEIO QUILO DAVA PRA TODOS'))),
("o bombom acaba antes", lambda a, b: scene(a, b, 'home', [G(600, 'neutral', col='#e85d75'), C(960, 'neutral', 'hold', held_box()), G(1320, 'angry', True, col='#6ab7ff')], [(thought(1150, 320, 'ACABOU?', 44), .5)])),
("Quem tirou o peso da caixa", lambda a, b: scene(a, b, 'room', [EX(700, 'sly'), EX(1220, 'sly', True)], hud=H(c=('+ CENTAVOS', 'POR UNIDADE')))),
("A sensação de que tinha", lambda a, b: neon(a, b, 'heart', 'O suficiente', 'para todo mundo.')),
("Só que encolher a", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
# ================= ERRO 2 =================
("Erro número 2", lambda a, b: paper(a, b, 'ERRO NÚMERO DOIS', 'O BOMBOM QUE DEIXOU DE SER BOMBOM', [(bombom(960, 650, 2.4, '#8a2a3a', '#e85d75'), .9)])),
("O Serenata de Amor é", RS('17', ov_text('SERENATA DE AMOR', 540, 170, t_in=.4), ov_icon('circle', 960, 540, t_in=1.2, size=260))),
("Na embalagem antiga", lambda a, b: paper(a, b, 'A EMBALAGEM ANTIGA', '"BOMBOM RECHEADO"', [(bombom(960, 640, 2.0, '#8a2a3a', '#e85d75'), .8), ('<text x="960" y="900" text-anchor="middle" font-family="Permanent Marker" font-size="60" fill="#1f2a25">creme de castanha de caju</text>', 1.4)], flash=False)),
("Nasceu no Espírito Santo", lambda a, b: brmap(a, b, 'ESPÍRITO SANTO')),
("Em 2022, fãs atentos", lambda a, b: film(a, b, '2022', 'FÃS PERCEBEM A MUDANÇA', 'PLAY', 'EMBALAGEM NOVA')),
("Passou a ser classificado", RS('18', ov_text('WAFER', 540, 260, col='#ff4f5e', t_in=.3), ov_icon('x', 380, 300, t_in=1.0))),
("E muita gente jurava", lambda a, b: scene(a, b, 'street_day', [G(620, 'angry', s=1.3), G(1300, 'neutral', True, s=1.3, col='#e85d75')], [(bubble(450, 300, 'O GOSTO MUDOU!', size=40), .4), (bubble(1120, 280, 'MUDOU MESMO', size=36, tail='right'), 1.4)], pharmacy=None) if False else scene(a, b, 'street_day', [G(620, 'angry', s=1.3), G(1300, 'neutral', True, s=1.3, col='#e85d75')], [(bubble(450, 300, 'O GOSTO MUDOU!', size=40), .4), (bubble(1120, 280, 'MUDOU MESMO', size=36, tail='right'), 1.4)])),
("Parece um detalhe técnico", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("O produto mais simbólico", lambda a, b: neon(a, b, 'heart', 'Nem a categoria', 'servia mais.')),
("E aí veio a parte", lambda a, b: scene(a, b, 'room', [EX(960, 'neutral', s=1.4)], hud=H(co='A PARTE MAIS REVELADORA'))),
("encomendou uma pesquisa", lambda a, b: datacard(a, b, 'A PRÓPRIA GAROTO ENCOMENDOU', 'IPSOS', 'PESQUISA COM O PÚBLICO CAPIXABA', 'TESTE ÀS CEGAS EM LARGA ESCALA', bigcol=LIMA)),
("Um teste às cegas", RS('19', ov_lower('TESTE ÀS CEGAS', 'SEM SABER QUAL ERA QUAL'))),
("E a preferida foi", lambda a, b: stage_cards(a, b, ('RECEITA', 'NOVA', 'A DE AGORA', 'r'), ('RECEITA', 'ANTIGA', 'A PREFERIDA', 'g'), 'O RESULTADO', '', mascot='smug' if False else 'smile')),
("Segundo a imprensa capixaba", lambda a, b: film(a, b, '2002', 'A FÓRMULA PREFERIDA', 'PLAY', 'O ANO DA VENDA')),
("Em maio de 2024", lambda a, b: scene(a, b, 'pharm', [C(800, 'smile')], [(bombom(1200, 560, 1.4, '#8a2a3a', '#e85d75'), .3)], hud=H(lo=('MAIO DE 2024', 'RECEITA INSPIRADA NA ORIGINAL')))),
("Pensa nisso", lambda a, b: closeup(a, b, 'pharm', 'smug', neural=True)),
("dizendo de graça", lambda a, b: scene(a, b, 'street_day', [G(700, 'smile', s=1.3), G(1250, 'smile', True, s=1.3, col='#e85d75')], [(bubble(560, 300, 'O DE ANTES ERA MELHOR', size=38), .3)])),
("E aqui eu quero saber de você. Qual", lambda a, b: closeup(a, b, 'home', 'smile')),
("Qual é o primeiro bombom", withscreen(RS('20'), COM(.2))),
("Serenata, batom, crocante", lambda a, b: scene(a, b, 'stage', [], [(bombom(380, 560, 1.3, '#8a2a3a', '#e85d75'), .0), (bombom(680, 560, 1.3, '#5a2a1a', '#c0392b'), .5), (bombom(980, 560, 1.3, '#7a4a22', '#f2c230'), 1.0), (bombom(1280, 560, 1.3, '#4a2a1a', '#6ab7ff'), 1.5), (bombom(1580, 560, 1.3, '#6a5a12', '#e6ff3c'), 2.1)], hud=H(co='QUAL SOME PRIMEIRO?'))),
("Guarda essa resposta", lambda a, b: closeup(a, b, 'home', 'smug')),
("terceiro erro é o que", lambda a, b: scene(a, b, 'pharm', [C(800, 'neutral', 'hold', held_box())], hud=H(c=('R$', 'O QUE MAIS PESA NO BOLSO')))),
# ================= ERRO 3 =================
("Erro número 3", lambda a, b: paper(a, b, 'ERRO NÚMERO TRÊS', 'O PREÇO QUE NÃO DESCE', [('<text x="960" y="760" text-anchor="middle" font-family="Anton" font-size="220" fill="#c0392b">R$ ↑</text>', .9)])),
("preciso ser justo, porque", lambda a, b: neon(a, b, 'scale', 'Aqui é preciso', 'ser justo.')),
("Entre 2024 e 2025", lambda a, b: africa(a, b)),
("cacau na África sofreram", RS('21', ov_lower('CACAU NA ÁFRICA', 'CLIMA EXTREMO E DOENÇAS'))),
("o preço do cacau bateu", RS('22', ov_text('RECORDE', 540, 240, col='#ff4f5e'))),
("Todo fabricante de chocolate", lambda a, b: linechart(a, b, 'PREÇO INTERNACIONAL DO CACAU', [.15, .2, .45, .85, 1.0, .9], ['2023', '', '2024', '', '2025', ''], 'MERCADO INTERNACIONAL', CORAL, marks=((4, 'RECORDE'),))),
("Segundo o IBGE", lambda a, b: datacard(a, b, 'IBGE · 12 MESES ATÉ DEZ/2025', '+27,12%', 'CHOCOLATE EM BARRA E BOMBOM', 'FONTE: IBGE (IPCA)')),
("enquanto a inflação geral", lambda a, b: bars(a, b, 'EM 12 MESES ATÉ DEZEMBRO DE 2025', [('CHOCOLATE E BOMBOM', 27.12, CORAL, '+27,12%'), ('INFLAÇÃO GERAL', 4.6, GREEN, 'ABAIXO DE 5%')], 'FONTE: IBGE')),
("Dos 377 itens", lambda a, b: datacard(a, b, 'IBGE · 12 MESES ATÉ JAN/2026', 'SÓ 5', 'DE 377 ITENS SUBIRAM MAIS QUE O CHOCOLATE', 'FONTE: IBGE (IPCA)', bigcol=LIMA)),
("Até aí dá pra entender", lambda a, b: closeup(a, b, 'pharm', 'neutral')),
("Mas olha o que aconteceu", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("o cacau começou a cair", lambda a, b: linechart(a, b, 'PREÇO INTERNACIONAL DO CACAU', [.2, .55, 1.0, .9, .7, .4], ['2024', '', '2025', '', '', 'ABR/26'], 'ABRIL 2026: ~60% ABAIXO DE UM ANO ANTES', GREEN, marks=((5, '−60%'),))),
("E na páscoa daquele mesmo ano", RS('23', ov_text('+25%', 520, 260, col='#ff4f5e', t_in=1.5), ov_lower('PÁSCOA 2026', 'VS. PÁSCOA ANTERIOR'))),
("A explicação do setor", lambda a, b: scene(a, b, 'factory', [EX(900, 'neutral')], hud=H(lo=('A EXPLICAÇÃO DO SETOR', 'CACAU COMPRADO NO PICO')))),
("Contratos fechados", lambda a, b: scene(a, b, 'room', [EX(700, 'neutral'), EX(1220, 'sly', True)], [('<g transform="translate(960,360)"><rect x="-130" y="-100" width="260" height="200" rx="10" fill="#eafff3"/><path d="M-90,-50 h180 M-90,-10 h180 M-90,30 h120" stroke="#06100f" stroke-width="10"/></g>', .4)], hud=H(co='ESTOQUES DO PICO'))),
("Mas para quem está do outro lado", lambda a, b: scene(a, b, 'pharm', [C(800, 'neutral', 'hold', held_box())])),
("Quando o cacau sobe", lambda a, b: stage_cards(a, b, ('CACAU', 'SOBE ↑', '', 'r'), ('PREÇO', 'SOBE ↑', 'RÁPIDO', 'r'), 'O RECADO', '', mascot='neutral')),
("Quando o cacau cai", lambda a, b: stage_cards(a, b, ('CACAU', 'CAI ↓', '', 'g'), ('PREÇO', 'ESPERA', '…', 'r'), 'O RECADO', '', mascot='angry')),
("E foi exatamente aí", lambda a, b: closeup(a, b, 'pharm', 'smug')),
# ================= KARMA =================
("Aqui começa o karma", lambda a, b: title_card(a, b, 'AQUI COMEÇA\nO KARMA', 'street', flash=True)),
("Lembra da queda", lambda a, b: datacard(a, b, 'KANTAR · 1º TRIMESTRE 2025', '−19%', 'CHOCOLATE DENTRO DE CASA', 'EM VOLUME', flash=True)),
("Fora de casa", lambda a, b: datacard(a, b, 'KANTAR · 1º TRIMESTRE 2025', '−15%', 'FORA DE CASA', 'EM VOLUME')),
("os segmentos mais atingidos", lambda a, b: stage_cards(a, b, ('MAIS ATINGIDOS', 'TABLETES', '', 'r'), ('MAIS ATINGIDOS', 'BOMBONS', 'O CORAÇÃO DA GAROTO', 'r'), 'ONDE DOEU', '', mascot='neutral')),
("Só que tem um detalhe", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("Em unidades, a queda", lambda a, b: neon(a, b, 'down', 'Em unidades,', 'a queda foi menor.')),
("não parou de comprar", lambda a, b: scene(a, b, 'pharm', [WK(300, 1100, s=1.4, t1=b - a)], [(bombom(1500, 640, .9), .5)], hud=H(co='O PACOTE MENOR'))),
("o bombom avulso no caixa", RS('24', ov_sticker('R$ 3', 1450, 300, t_in=1.4))),
("A caixa amarela deixou", lambda a, b: neon(a, b, 'tag', 'Compra automática', 'virou decisão de orçamento.')),
("E quando a marca grande", lambda a, b: scene(a, b, 'street', [WK(1500, 700, s=1.3, flip=True, t1=b - a)], hud=H(co='ALGUÉM OCUPA O ESPAÇO'))),
("as chocolaterias já representavam", RS('25', ov_text('QUASE 30%', 520, 230), ov_lower('PÁSCOA 2024 · KANTAR', 'CHOCOLATERIAS NO VOLUME'))),
("E a própria Kantar explicou", lambda a, b: datacard(a, b, 'KANTAR · PÁSCOA 2024', 'PREÇO', 'MAIS COMPETITIVO QUE AS GRANDES MARCAS', 'O MOTIVO, SEGUNDO A KANTAR', bigcol=LIMA)),
("Pensa na ironia", lambda a, b: closeup(a, b, 'street', 'smug')),
("passou a aparecer", lambda a, b: stage_cards(a, b, ('ANTES', 'CARA', 'CHOCOLATERIA', 'r'), ('AGORA', 'EM CONTA', 'CHOCOLATERIA', 'g'), 'A IRONIA', '', mascot='smile')),
("E isso pesa justamente", lambda a, b: scene(a, b, 'stage', [], [(ybox(700, 420, 4.2), .1, 'stamp')], hud=H(co='O FORMATO QUE A GAROTO INVENTOU'))),
("as caixas de chocolate foram", RS('26', ov_text('MAIS DA METADE', 540, 190))),
("A caixa continua sendo", lambda a, b: scene(a, b, 'home', [C(760, 'smile', 'hold', held_box()), G(1180, 'smile', True, col='#e85d75')], [(thought(900, 290, 'DE QUEM É A CAIXA?', 38), 1.2)])),
("E agora olha para o tamanho", lambda a, b: closeup(a, b, 'pharm', 'focus')),
("Lembra dos mais de", lambda a, b: bars(a, b, 'NESTLÉ + GAROTO NO MERCADO', [('2002', 58, CORAL, '58%+'), ('2023', 35, GREEN, '30–40%')], 'SEGUNDO A PRÓPRIA NESTLÉ, AO CADE (JAN/2023)')),
("Num documento entregue", lambda a, b: paper(a, b, 'DOCUMENTO ENTREGUE AO CADE', 'JANEIRO DE 2023', [('<g transform="translate(960,700)"><rect x="-260" y="-170" width="520" height="340" fill="#fbf6e8" stroke="#1f2a25" stroke-width="4"/><path d="M-200,-110 h400 M-200,-60 h400 M-200,-10 h300" stroke="#1f2a25" stroke-width="10"/><text x="0" y="110" text-anchor="middle" font-family="Anton" font-size="80" fill="#c0392b">30–40%</text></g>', .8)], flash=False)),
("Reparem quem disse isso", lambda a, b: scene(a, b, 'court', [EX(960, 'neutral', s=1.4)], [(bubble(700, 280, 'FOI A DONA DA GAROTO', size=38), .8)])),
("O casamento que o Cade", lambda a, b: neon(a, b, 'down', 'Em 20 anos,', 'perto de um terço a menos.', CORAL)),
("E as marcas de cidades menores", lambda a, b: scene(a, b, 'street_day', [WK(200, 800, s=1.2, shirt='#6ab7ff', t1=b - a), G(1300, 'smile', True)], hud=H(co='AS MENORES CRESCERAM'))),
("E agora vem a resposta", lambda a, b: closeup(a, b, 'home', 'focus', neural=True)),
("peso? Porque ninguém compra", lambda a, b: neon(a, b, 'heart', 'Ninguém compra 250 g.', 'Compra uma lembrança.')),
("o natal na casa da avó", RS('27')),
("lembrança. E lembrança não", lambda a, b: neon(a, b, 'heart', 'Lembrança não encolhe.', 'Mas se gasta.', LIMA)),
("E cada caixa mais leve", lambda a, b: paper(a, b, 'O QUE GASTOU A LEMBRANÇA', '', [('<text x="960" y="470" text-anchor="middle" font-family="Permanent Marker" font-size="72" fill="#1f2a25">cada caixa mais leve</text>', .2), ('<text x="960" y="620" text-anchor="middle" font-family="Permanent Marker" font-size="72" fill="#1f2a25">cada receita trocada</text>', 1.2), ('<text x="960" y="770" text-anchor="middle" font-family="Permanent Marker" font-size="72" fill="#c0392b">cada reajuste que não volta</text>', 2.4)], flash=False)),
("Se você está curtindo", withscreen(lambda a, b: closeup(a, b, 'pharm', 'smile'), SUB(1.2))),
("capítulo que pode mudar", lambda a, b: scene(a, b, 'bsb', [], hud=H(lo=('O PRÓXIMO CAPÍTULO', 'NÃO É A GAROTO QUE DECIDE')))),
# ================= A LEI =================
("Em maio de 2026 foi sancionada", RS('28', ov_lower('LEI 15.404', 'SANCIONADA EM MAIO DE 2026'))),
("Depois de 7 anos", lambda a, b: film(a, b, '7 ANOS', 'DE TRAMITAÇÃO NO CONGRESSO', 'PLAY', 'LEI 15.404')),
("estudo da USP", lambda a, b: scene(a, b, 'lab', [C(960, 'focus' if False else 'neutral', extra=glasses(), shirt='#eafff3')], hud=H(lo=('ESTUDO DA USP', 'O NOME NA EMBALAGEM × O QUE HAVIA DENTRO')))),
("define, pela primeira vez", RS('29', ov_text('QUANTO CACAU?', 540, 190))),
("Para o chocolate ao leite", lambda a, b: datacard(a, b, 'LEI 15.404/2026', 'MÍN. 25%', 'SÓLIDOS DE CACAU · CHOCOLATE AO LEITE', 'PARA PODER SE CHAMAR CHOCOLATE', bigcol=LIMA)),
("E todos os produtos vão", lambda a, b: scene(a, b, 'stage', [], [(ybox(700, 420, 4.2), .1, 'stamp'), ('<g transform="translate(960,560) rotate(-6)"><rect x="-300" y="-60" width="600" height="120" rx="14" fill="#e6ff3c"/><text y="22" text-anchor="middle" font-family="Permanent Marker" font-size="54" fill="#0b1f17">CONTÉM __% DE CACAU</text></g>', 1.0)])),
("ocupando pelo menos", lambda a, b: datacard(a, b, 'NA FRENTE DA EMBALAGEM', '15%', 'DA PARTE DA FRENTE, NO MÍNIMO', 'LEI 15.404/2026', bigcol=LIMA)),
("As regras passam a valer", lambda a, b: film(a, b, '2027', 'AS REGRAS COMEÇAM A VALER', 'PLAY', '360 DIAS DEPOIS')),
("Repara no que isso muda", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("só via o peso na etiqueta", lambda a, b: scene(a, b, 'pharm', [C(800, 'neutral', 'hold', held_box())], [(thought(880, 290, 'CADÊ O PESO?', 40), .4)], hud=H(co='LETRA PEQUENA, LÁ ATRÁS'))),
("Agora, um número que", lambda a, b: stage_cards(a, b, ('ANTES', 'PESO', 'ATRÁS, LETRA PEQUENA', 'r'), ('AGORA', '% CACAU', 'NA FRENTE, LETRA GRANDE', 'g'), 'O QUE MUDA', '', mascot='smile')),
("E o brasileiro, que já aprendeu", lambda a, b: closeup(a, b, 'pharm', 'smug', neural=True)),
("A pergunta na prateleira", lambda a, b: neon(a, b, 'cacao', 'Quanto pesa?', 'Quanto cacau tem?', LIMA)),
# ================= O OUTRO LADO =================
("Agora, para ser justo", lambda a, b: neon(a, b, 'scale', 'O outro lado,', 'com todas as letras.')),
("quebrando, nem perto disso", lambda a, b: scene(a, b, 'factory', [], hud=H(lo=('A FÁBRICA DE VILA VELHA', 'NÃO ESTÁ QUEBRANDO')))),
("A fábrica de Vila Velha emprega", RS('30', ov_text('≈ 1.500', 470, 230), ov_text('EMPREGOS DIRETOS', 640, 90, t_in=.6))),
("e continua sendo uma das maiores", lambda a, b: scene(a, b, 'factory_n', [], hud=H(lo=('UMA DAS MAIORES', 'DA NESTLÉ NO MUNDO')))),
("Em 2023, a empresa anunciou", lambda a, b: datacard(a, b, 'NESTLÉ · 2023', 'R$ 430 MI', 'DE INVESTIMENTO SÓ NESSA FÁBRICA', 'ANÚNCIO OFICIAL', bigcol=LIMA)),
("edição especial com fotos", RS('31', ov_lower('EDIÇÃO ESPECIAL', 'OUT/2026 · PRODUTORES DE CACAU DO ES'))),
("A marca está viva", lambda a, b: neon(a, b, 'up', 'Viva, grande', 'e investindo.')),
("O karma aqui não é falência", lambda a, b: title_card(a, b, 'NÃO É FALÊNCIA.', 'pharm')),
("É ver o consumidor mais fiel", lambda a, b: scene(a, b, 'pharm', [C(900, 'neutral', 'hold', held_box())], [(thought(980, 290, 'VALE A PENA?', 42), .6)], hud=H(co='COMPRA PENSADA'))),
# ================= O CARIBE =================
("como prometido", lambda a, b: scene(a, b, 'stage', [], [(bombom(960, 620, 2.6, '#6a5a12', '#e6ff3c'), .2), (qmark(1140, 520, 1.2), .8)], hud=H(lo=('COMO PROMETIDO', 'O BOMBOM QUE NINGUÉM QUERIA')), flash=True)),
("Toda casa brasileira conhece", lambda a, b: scene(a, b, 'home', [G(600, 'smile', col='#e85d75'), C(960, 'smile', 'hold', held_box()), G(1320, 'smile', True, col='#6ab7ff')], hud=H(co='A CENA DE TODA CASA'))),
("sobra ele, o caribe", RS('32', ov_text('O CARIBE', 520, 230), ov_sticker('BANANA', 1480, 300, t_in=.9))),
("Em fevereiro de 2024, a Garoto", lambda a, b: film(a, b, '2024', 'O OVO DE PÁSCOA DO CARIBE', 'PLAY', 'FEVEREIRO')),
("lançou um ovo de páscoa", RS('33', ov_text('215 g', 470, 200), ov_text('A PARTIR DE R$ 39,99', 640, 90, t_in=.6))),
("Pouca gente apostava nele", lambda a, b: closeup(a, b, 'pharm', 'smug')),
("E o Brasil enlouqueceu", lambda a, b: scene(a, b, 'store', [WK(-100 - i * 150, 900 - i * 120, s=1.0, shirt=R.choice(GREYS + ['#e85d75', '#6ab7ff', GREEN]), t1=b - a, speed=1.4 + i * .05) for i in range(6)], hud=H(co='O BRASIL ENLOUQUECEU'))),
("Famílias viajaram horas", RS('34', ov_lower('LOJA DA FÁBRICA', 'VILA VELHA'))),
("O ovo esgotou semanas", lambda a, b: scene(a, b, 'store', [G(600 + i * 110, 'neutral', s=1.0) for i in range(4)], [('<g transform="translate(1150,520) rotate(-8)"><rect x="-230" y="-60" width="460" height="120" rx="12" fill="#ff4f5e"/><text y="26" text-anchor="middle" font-family="Anton" font-size="84" fill="#fff">ESGOTADO</text></g>', .4, 'stamp')])),
("A Nestlé anunciou oficialmente", lambda a, b: neon(a, b, 'egg', 'Só voltaria', 'no ano seguinte.')),
("No mercado livre", lambda a, b: datacard(a, b, 'MERCADO LIVRE · PÁSCOA 2024', '2º', 'OVO DE PÁSCOA MAIS VENDIDO', 'O OVO DO BOMBOM QUE SOBRAVA', bigcol=LIMA)),
("E na revenda", lambda a, b: datacard(a, b, 'NA REVENDA', 'R$ 449', 'MAIS DE 10× O PREÇO ORIGINAL', 'ERA A PARTIR DE R$ 39,99', bigcol=CORAL)),
("No ano seguinte, a Garoto", lambda a, b: bars(a, b, 'PRODUÇÃO DO OVO CARIBE', [('2024', 1, GREEN, '×1'), ('2025', 3, LIMA, '×3')], 'A GAROTO TRIPLICOU A PRODUÇÃO')),
("E o caribe virou até", RS('35')),
("Agora, juntas duas pontas", lambda a, b: stage_cards(a, b, ('O CARIBE', 'FILA', 'VIAGEM E REVENDA', 'g'), ('O SERENATA', 'ANTIGA', 'A RECEITA ESCOLHIDA', 'g'), 'JUNTA AS DUAS PONTAS', '', mascot='smile')),
("O que isso diz", lambda a, b: closeup(a, b, 'pharm', 'focus', neural=True)),
("Diz que o brasileiro nunca", lambda a, b: neon(a, b, 'heart', 'Nunca enjoou.', 'Cansou de pagar mais por menos.', LIMA)),
("Quando a marca entregou", lambda a, b: scene(a, b, 'store', [G(500 + i * 120, 'smile', s=1.0, col=R.choice(['#e85d75', '#6ab7ff', GREEN, '#c9a86a'])) for i in range(6)], hud=H(co='FILA NA PORTA DA FÁBRICA'))),
("O problema nunca foi o carinho", lambda a, b: neon(a, b, 'scale', 'Não foi o carinho.', 'Foi o peso e o preço.', CORAL)),
("quero saber de você. Quando", withscreen(lambda a, b: scene(a, b, 'home', [C(900, 'smile', 'hold', held_box())], [(thought(980, 280, 'QUANTOS BOMBONS?', 40), 1.2)]), COM(.5))),
# ================= PRÓXIMO VÍDEO =================
("No próximo vídeo", lambda a, b: scene(a, b, 'stage', [], [('<g transform="translate(960,560)"><path d="M0,-210 L230,190 L-230,190 Z" fill="#e8a33a" stroke="#ffd27a" stroke-width="10" stroke-linejoin="round"/><circle cx="-40" cy="40" r="14" fill="#c0642a"/><circle cx="50" cy="90" r="12" fill="#c0642a"/></g>', .2, 'stamp'), ('<text x="960" y="170" text-anchor="middle" font-family="Anton" font-size="96" fill="#f3fff9">PRÓXIMO VÍDEO</text>', .0, 'fade')], hud=H(co='EM 2 PARCELAS SEM JUROS?'), flash=True)),
("E da gigante por trás", lambda a, b: closeup(a, b, 'stage', 'smug')),
("Baixar o preço", lambda a, b: title_card(a, b, 'BAIXAR O PREÇO.', 'pharm')),
("Se inscreve para não perder", withscreen(lambda a, b: closeup(a, b, 'pharm', 'smile'), SUB(.1))),
# ================= FECHO =================
("Lembra do número", lambda a, b: film(a, b, '500 g', 'LEMBRA DO NÚMERO?', 'REC', 'O INÍCIO', flash=True)),
("Volta para aquela farmácia", RS('36', ov_lower('A MESMA FARMÁCIA', 'DEZEMBRO'))),
("Alguém pega", lambda a, b: scene(a, b, 'pharm', [Stander(1150, 900, 1.5, '#5a6b66', face='neutral', arm='hold', extra=held_box(), pose2={'arm': 'down', 'extra': '', 'face': 'neutral'}, t_pose=3.4)], hud=H(c=('250 g', 'E COLOCA DE VOLTA')))),
("E leva um bom bom avulso", lambda a, b: scene(a, b, 'street', [WK(800, 1700, s=1.3, shirt='#5a6b66', face='smile', t1=b - a)], hud=H(co='UM BOMBOM AVULSO'))),
("atrás foi o povo", lambda a, b: scene(a, b, 'old', [WK(150, 820, s=.95, shirt='#c9a86a', extra=tray(), t1=b - a), G(1300, 'smile', True, s=1.1, col='#b9d8c2')], hud=H(lo=('VILA VELHA', '97 ANOS ATRÁS')))),
("Hoje é o mesmo", lambda a, b: scene(a, b, 'street', [G(500 + i * 180, 'neutral', s=1.05, flip=i % 2 == 1) for i in range(6)], hud=H(co='O MESMO POVO'))),
("Porque nenhuma marca", lambda a, b: title_card(a, b, 'NENHUMA MARCA É\nGRANDE DEMAIS…', 'street')),
("Bem feito", lambda a, b: title_card(a, b, 'BEM FEITO.', 'pharm', flash=True)),
]

END = 1087.0
def build(verbose=False):
    entries = []; last = 0
    for ph, fn in S:
        t0, _ = find(ph, max(0, last - 0.5)); entries.append((t0, ph, fn)); last = t0
    entries.sort(key=lambda e: e[0])
    shots = []
    for i, (t0, ph, fn) in enumerate(entries):
        t1 = entries[i + 1][0] if i + 1 < len(entries) else END
        if i == 0: t0 = 0.0
        sh = fn(round(t0, 3), round(t1, 3)); sh.name = sh.name or ph; sh.anchor = ph
        shots.append(sh)
    return shots

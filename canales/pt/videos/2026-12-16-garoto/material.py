from anchors import find
import csv
P="Pexels/Pixabay (licencia libre)"
PROP="Grabación propia del editor"
WM="Wikimedia Commons (revisar la licencia CC del archivo)"
KIT="Kit de prensa Garoto/Nestlé (fotos con crédito 'Garoto/Divulgação')"
# (arquivo, frase âncora, duração s, o que precisa, busca PT, onde buscar, prioridade)
R=[
("01_farmacia_pilha_natal.mp4","Numa das maiores redes de farmácia",6,"Pasillo de farmacia o súper con la pila de cajas amarillas de bombones junto a la caja, decoración navideña. Cámara lenta acercándose. Sin logo de la cadena en primer plano.","farmácia natal caixa de bombom pilha; corredor supermercado natal chocolate",PROP+" (prioritario) · "+P,"IMPRESCINDIBLE"),
("02_maos_pegam_caixa.mp4","Agora pega a caixa",5,"Manos tomando una caja amarilla Garoto de la pila y volteándola para ver el reverso.","mãos pegando caixa de bombom; close caixa de bombom Garoto",PROP,"IMPRESCINDIBLE"),
("03_close_peso_250g.mp4","procura o peso",6,"Macro del peso impreso en la caja (250 g) y, si existe, de una versión de 220 g. Enfoque que entra despacio.","peso líquido embalagem close; caixa bombom 250g",PROP,"IMPRESCINDIBLE"),
("04_etiqueta_preco_2299.jpg","fazendo a conta pela etiqueta",4,"Foto de la etiqueta de precio en el estante (R$ 22,99 o el precio del día, que se vea el precio por kilo).","etiqueta preço prateleira farmácia; preço por quilo etiqueta",PROP,"DESEABLE"),
("05_vila_velha_aerea.mp4","Vila Velha, Espírito Santo",6,"Vista aérea o panorámica de Vila Velha (Prainha / bahía). Foto o video.","Vila Velha vista aérea; Vila Velha ES a partir do Convento da Penha",WM+" (p. ej. 'Vila Velha ES a partir do Convento da Penha.JPG') · "+P,"IMPRESCINDIBLE"),
("06_bonde_antigo_vitoria.jpg","pontos de bonde da cidade",5,"Foto histórica de un tranvía (bonde) en Vitória/Vila Velha (años 1920–40), blanco y negro.","bonde Vitória ES antigo foto histórica; bondes de Vitória 1930",WM+" · Arquivo Público do Estado do ES (dominio público)","DESEABLE"),
("07_fabrica_garoto_fachada.jpg","a fábrica da garoto divide com o convento",5,"Foto de la fábrica de Garoto en Vila Velha (fachada o aérea).","fábrica Garoto Vila Velha foto; Chocolates Garoto fábrica divulgação",KIT+" (aparece en A Gazeta y Folha Vitória con crédito 'Garoto/Divulgação')","IMPRESCINDIBLE"),
("08_convento_da_penha.jpg","convento da penha",4,"Convento da Penha en lo alto del cerro.","Convento da Penha Vila Velha",WM+" · "+P,"IMPRESCINDIBLE"),
("09_abrindo_caixa_amarela.mp4","Repara no que aquela caixa vendia",8,"Caja amarilla abriéndose sobre una mesa, manos sacando bombones variados. Luz cálida.","abrindo caixa de bombom; bombons sortidos mesa",PROP,"IMPRESCINDIBLE"),
("10_familia_mesa_natal.mp4","Era o presente da professora",7,"Familia o visitas alrededor de una mesa, entrega de un regalo envuelto, ambiente navideño brasileño (caras desenfocadas o de espaldas).","família natal mesa brasil; entregando presente natal; amigo secreto",P,"DESEABLE"),
("11_brasilia_esplanada.mp4","depois de disputas dentro da família fundadora",5,"Brasilia: Esplanada dos Ministérios o un edificio público, para el capítulo de la venta y el Cade. Nada de imágenes de noticieros.","Brasília Esplanada dos Ministérios; prédio governo Brasília",P+" · "+WM,"DESEABLE"),
("12_sede_cade.jpg","o órgão que defende",4,"Fachada de la sede del Cade en Brasilia (foto libre).","sede do CADE Brasília",WM,"OPCIONAL"),
("13_prateleira_caixas_bombom.mp4","Devagar, sem anúncio",6,"Estante con varias cajas de bombones de distintas marcas, travelling lateral.","prateleira caixas de bombom supermercado",PROP+" · "+P,"IMPRESCINDIBLE"),
("14_caixa_lacta_comparacao.jpg","A primeira caixa da Lacta",5,"Caja actual de bombones Lacta mostrando el peso (para la comparación justa).","caixa bombom Lacta peso",PROP,"DESEABLE"),
("15_aviso_reducao_embalagem.jpg","obriga o fabricante a avisar",5,"Cualquier empaque con el aviso de reducción de cantidad al frente (regla de 2021).","embalagem aviso redução de peso; reduflação aviso embalagem",PROP,"DESEABLE"),
("16_acougue_carne.mp4","Mais caro do que muito corte",4,"Mostrador de carnicería con cortes y precios.","açougue balcão carne preço",P,"DESEABLE"),
("17_serenata_close.mp4","O Serenata de Amor é",7,"Close de bombones Serenata de Amor (empaque actual) girando o desenvolviéndose.","Serenata de Amor bombom close",PROP,"IMPRESCINDIBLE"),
("18_embalagem_wafer_texto.jpg","Passou a ser classificado como wafer",5,"Foto del reverso del empaque actual del Serenata donde se lea la denominación del producto (wafer).","Serenata de Amor embalagem verso denominação",PROP,"IMPRESCINDIBLE"),
("19_degustacao_generica.mp4","Um teste às cegas",5,"Personas probando chocolate con los ojos vendados o una degustación genérica (sin marca).","degustação às cegas chocolate; pessoa provando chocolate",P,"OPCIONAL"),
("20_mao_escolhe_bombom.mp4","Qual é o primeiro bombom",6,"Mano escogiendo un bombón de la caja abierta (para la pregunta de comentarios).","mão escolhendo bombom caixa",PROP,"DESEABLE"),
("21_cacau_plantacao.mp4","as plantações de",7,"Plantación de cacao, frutos en el árbol, manos abriendo una mazorca. Genérico de África o de Espírito Santo.","plantação de cacau; fruto de cacau árvore; colheita de cacau",P,"IMPRESCINDIBLE"),
("22_amendoas_cacau.mp4","o preço do cacau bateu recordes",5,"Granos de cacao secándose / costales de cacao en bodega.","amêndoas de cacau secando; sacos de cacau armazém",P,"DESEABLE"),
("23_ovos_pascoa_supermercado.mp4","E na páscoa daquele mesmo ano",6,"Pasillo de huevos de Pascua colgados en un supermercado.","ovos de páscoa supermercado corredor",PROP+" (archivo personal) · "+P,"IMPRESCINDIBLE"),
("24_bombom_avulso_caixa.mp4","o bombom avulso no caixa",5,"Exhibidor de bombones sueltos y barritas en la caja del súper; una mano toma uno.","bombom avulso caixa supermercado; chocolate checkout",PROP,"IMPRESCINDIBLE"),
("25_chocolateria_loja.mp4","as chocolaterias já representavam",6,"Interior de una chocolatería con vitrina (sin nombre de cadena legible).","loja de chocolate vitrine; chocolateria interior",P,"DESEABLE"),
("26_presente_caixa_chocolate.mp4","as caixas de chocolate foram mais da metade",5,"Persona envolviendo o entregando una caja de chocolates como regalo.","presente caixa de chocolate; embrulhando presente",P,"DESEABLE"),
("27_natal_casa_avo.mp4","o natal na casa da avó",6,"Escena cálida de Navidad en familia (abuela, mesa, niños), caras desenfocadas o de espaldas.","natal em família avó; ceia de natal família",P,"DESEABLE"),
("28_congresso_nacional.mp4","Em maio de 2026 foi sancionada",5,"Congreso Nacional en Brasilia (las cúpulas).","Congresso Nacional Brasília",P+" · "+WM,"IMPRESCINDIBLE"),
("29_rotulo_chocolate_close.mp4","quanto cacau um produto precisa",6,"Close de la etiqueta de una barra de chocolate mostrando ingredientes / % de cacao.","rótulo chocolate porcentagem cacau; ingredientes chocolate close",PROP,"IMPRESCINDIBLE"),
("30_fabrica_linha_producao.jpg","A fábrica de Vila Velha emprega",6,"Línea de producción de la fábrica Garoto (foto de prensa). Alternativa: línea de chocolate genérica.","linha de produção Garoto Vila Velha; fábrica de chocolate linha de produção",KIT+" · "+P+" (genérico)","IMPRESCINDIBLE"),
("31_caixa_edicao_produtores.jpg","edição especial com fotos",5,"Caja amarilla de la edición especial con productores de cacao de Espírito Santo (oct/2026).","caixa Garoto edição especial produtores de cacau Feito de Brasil",KIT+" (notas de oct/2026 en A Gazeta, Meio & Mensagem y GiroNews con crédito 'Garoto/Divulgação') · "+PROP,"IMPRESCINDIBLE"),
("32_caribe_bombom.mp4","sobra ele, o caribe",6,"Bombón Caribe solo en el fondo de una caja vacía (lo monta el editor).","bombom Caribe Garoto",PROP,"IMPRESCINDIBLE"),
("33_ovo_caribe.jpg","lançou um ovo de páscoa do caribe",5,"Foto del huevo de Pascua Caribe (empaque).","ovo de páscoa Caribe Garoto",KIT+" · "+PROP,"IMPRESCINDIBLE"),
("34_loja_fabrica_garoto.jpg","Famílias viajaram horas",5,"Fachada de la tienda de la fábrica Garoto en Vila Velha (foto libre o propia). La fila la animo yo; no usar video de noticiero.","loja da fábrica Garoto Vila Velha",WM+" · "+KIT,"DESEABLE"),
("35_panetone_caribe.jpg","E o caribe virou até Panetone",3,"Foto del panettone Caribe (empaque).","panetone Caribe Garoto",KIT+" · "+PROP,"OPCIONAL"),
("36_volta_farmacia.mp4","Volta para aquela farmácia de dezembro",7,"La farmacia del inicio otra vez, pero con una persona (de espaldas) que regresa la caja a la pila y se lleva un bombón suelto.","pessoa devolvendo caixa na prateleira",PROP,"IMPRESCINDIBLE"),
]
rows=[]
for i,(f,ph,d,o,b,w,p) in enumerate(R,1):
    s,_=find(ph)
    rows.append([f"{i:02d}",f,ph if False else None,f"{int(s//60):02d}m {s%60:04.1f}s",d,o,b,w,p,s])
# frase exata: pegar texto do transcript entre s e s+d
import json
from anchors import W
for r in rows:
    s=r[-1]; d=r[4]
    r[2]=' '.join(w for a,b,w in [(x[0],x[1],x[2]) for x in []])
segs=json.load(open('words.json'))
words=[(a,w) for sg in segs for a,b,w in sg['w']]
for r in rows:
    s=r[-1]; d=r[4]
    r[2]=' '.join(w for a,w in words if s-0.01<=a<s+d)
rows.sort(key=lambda r:r[-1])
for k,r in enumerate(rows,1):
    r[0]=f'{k:02d}'; r[1]=f'{k:02d}_'+r[1].split('_',1)[1]
hdr=["Nº","Nombre de archivo esperado","Frase exacta de la narración (PT)","Inicio (mm:ss)","Duración (s)","Qué se necesita / qué debe verse","Palabras de búsqueda (en portugués)","Dónde buscar / referencias","Prioridad"]
with open('lista_material.csv','w',newline='') as fh:
    c=csv.writer(fh)
    c.writerow(['LISTA DE MATERIAL — Bem Feito · Garoto (publicación 16-dic-2026) · narración 18:04'])
    c.writerow(['REGLAS: cero clips de noticieros, programas de TV, entrevistas de otros creadores o comerciales de la marca. Solo grabación propia, bancos con licencia libre, kit de prensa de la marca o dominio público. Nada real hecho con IA.'])
    c.writerow(['ENTREGA: subir a 01 MATERIAL EDITOR con el nombre exacto de la columna B. Video 1080p o más (horizontal), fotos de 1920 px o más. Todo lo demás (animaciones, gráficas, textos, sonidos) lo hace Claude.'])
    c.writerow([])
    c.writerow(hdr)
    for r in rows: c.writerow(r[:9])
print(len(rows))
for r in rows: print(r[0],r[3],r[1],'|',r[2][:70])

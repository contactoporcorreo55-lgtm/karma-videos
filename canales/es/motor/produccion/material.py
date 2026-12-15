import csv, json
import shotlist2 as S2
e = S2.plan()
words = [(a, w) for sg in json.load(open('words.json')) for a, b, w in sg['w']]
def said(a, b): return ' '.join(w for t, w in words if a - .01 <= t < b)
rows = []; n = 0
for i, (t0, ph, fn) in enumerate(e):
    t1 = e[i + 1][0] if i + 1 < len(e) else S2.END
    if i == 0: t0 = 0.0
    if hasattr(fn, 'spec'):
        n += 1; sp = fn.spec; num = f'{n:02d}'
        rows.append([num, f'{num}_{sp["key"]}.{sp["ext"]}', 'Foto' if sp['ext'] == 'jpg' else 'Video', said(t0, t1), f'{int(t0//60):02d}m {t0%60:04.1f}s', f'{t1-t0:.1f}', sp['desc'], sp['search'], sp['src'], sp['prio']])
cut_rows = [['PNG', f'RECORTE_{k}.png', 'Recorte PNG sin fondo', '(va encima del recuadro punteado con su nombre; ver mapa de tiempos)', '', '', c['desc'], c['search'], c['src'], 'IMPRESCINDIBLE'] for k, c in S2.CUTS.items()]
hdr = ["Nº", "Nombre de archivo esperado", "Tipo", "Frase exacta de la narración", "Inicio", "Duración (s)", "Qué se necesita / qué debe verse", "Palabras de búsqueda", "Dónde buscar / referencias", "Prioridad"]
with open('out/lista_material.csv', 'w', newline='') as fh:
    c = csv.writer(fh)
    c.writerow([f'LISTA DE MATERIAL — Ya Les Tocó · KFC (16-dic-2026) · ~35 % material real · narración {int(S2.END//60)}:{int(S2.END%60):02d}'])
    c.writerow(['REGLAS: cero clips de noticieros, programas de TV, entrevistas de otros creadores o comerciales de la marca (eso causó los strikes). Solo grabación propia, bancos con licencia libre (Pexels/Pixabay), salas de prensa de las marcas o Wikimedia con licencia CC/dominio público.'])
    c.writerow(['ENTREGA: subir a "01 MATERIAL EDITOR" con el nombre exacto de la columna B. Video horizontal 1080p o más; fotos de 1920 px o más; recortes PNG sin fondo. Si una toma dura más de lo pedido, mejor: se recorta. Si un hueco dura más de 6 s, puedes usar 2 tomas seguidas.'])
    c.writerow([]); c.writerow(hdr); c.writerows(rows); c.writerow([]); c.writerow(['RECORTES PNG (para los fondos de papel, película, mapa y cuadrícula)']); c.writerows(cut_rows)
print(len(rows), len(cut_rows))

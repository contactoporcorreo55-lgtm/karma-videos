import csv, json
import shotlist_dor as S2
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
cut_rows = []
for k, c in S2.CUTS.items():
    cut_rows.append(['PNG', f'RECORTE_{k}.png', 'Recorte PNG sin fondo', '(se usa en los fondos crema / cuadrícula; ver mapa de tiempos)', '', '', c['desc'], c['search'], c['src'], 'IMPRESCINDIBLE'])
hdr = ["Nº", "Nombre de archivo esperado", "Tipo", "Frase exacta de la narración (PT)", "Inicio", "Duración (s)", "Qué se necesita / qué debe verse", "Palabras de búsqueda (en portugués)", "Dónde buscar / referencias", "Prioridad"]
with open('out/lista_material_doritos.csv', 'w', newline='') as fh:
    c = csv.writer(fh)
    c.writerow(['LISTA DE MATERIAL — Bem Feito · Doritos (18-dic-2026) · ~40% material real del editor · narración 18:41'])
    c.writerow(['REGLAS: cero clips de noticieros, programas de TV, entrevistas de otros creadores o comerciales de la marca (eso causó los strikes). Solo grabación propia, bancos con licencia libre (Pexels/Pixabay), sala de prensa de PepsiCo / Elma Chips o dominio público / Wikimedia con licencia CC. Nada real hecho con IA.'])
    c.writerow(['ENTREGA: subir a 01 MATERIAL EDITOR con el nombre exacto de la columna B. Video horizontal 1080p o más, fotos de 1920 px o más. Si una toma dura más de lo que pide la fila, mejor: se recorta.'])
    c.writerow([])
    c.writerow(hdr); c.writerows(rows); c.writerow([]); c.writerow(['YA NO HAY RECORTES PNG: los productos y logos dentro de las animaciones los dibuja Claude. Todo tu material va a pantalla completa.'])
print(len(rows))

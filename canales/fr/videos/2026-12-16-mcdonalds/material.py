# Lista de material para el editor (CSV -> Google Sheet). Tiempos provisionales hasta tener la narración final.
import csv, sys
from shotlist import build, REAL
import anchors
shots = build()
est = '(ESTIMADO)' if len(sys.argv) > 2 and sys.argv[2] == 'est' else ''
def tc(t): m = int(t // 60); return f'{m:02d}:{t - 60*m:05.2f}'
rows = []
for s in shots:
    if getattr(s, 'real', None):
        r = REAL[s.real[0]]
        rows.append([r['num'], r['fname'], tc(s.t0), f'{s.t1 - s.t0:.1f}', anchors.said(s.t0, s.t1)[:160], r['desc'], r['buscar'], r['ref'], r['prio'],
                     'Sí: overlay con transparencia encima (lo entrego yo)'])
    for c in getattr(s, 'cuts', []) or []:
        rows.append([c.split('_')[0], c, tc(s.t0), f'{s.t1 - s.t0:.1f}', anchors.said(s.t0, s.t1)[:160],
                     'RECORTE PNG con fondo transparente: ' + ('fachada de un McDo francés' if c.startswith('14') else 'foto oficial de Jo Sempels (presidente de McDonald\'s France)'),
                     'restaurant McDonald\'s France façade' if c.startswith('14') else 'Jo Sempels McDonald\'s France président photo',
                     'Kit de prensa McDonald\'s France / grabar uno mismo', 'deseable', 'Va sobre el recuadro punteado del fondo crema'])
rows.sort(key=lambda r: r[2])
out = sys.argv[1]
with open(out, 'w', newline='') as fh:
    c = csv.writer(fh)
    c.writerow([f'LISTA DE MATERIAL — Ils l\'ont cherché · McDonald\'s · publica 16-dic-2026 21:00 MX {est}'])
    c.writerow(['REGLAS: nada de noticieros, programas de TV, entrevistas de otros creadores ni comerciales de marcas. Solo grabado propio, bancos con licencia (Pexels/Pixabay), kits de prensa oficiales o dominio público (Wikimedia). Nada de material real hecho con IA. Formato 1920x1080, 30 fps, sin texto quemado.'])
    c.writerow([])
    c.writerow(['Nº', 'Nombre de archivo', 'Inicio (mm:ss)', 'Duración (s)', 'Narración en ese momento (FR)', 'Qué se necesita (qué debe verse)', 'Palabras de búsqueda (FR)', 'Dónde buscar', 'Prioridad', 'Texto encima'])
    c.writerows(rows)
print(len(rows), 'filas', round(sum(float(r[3]) for r in rows if r[9].startswith('Sí')), 1), 's de tomas')

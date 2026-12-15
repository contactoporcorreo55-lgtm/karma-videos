# Paquete del editor: overlays con transparencia (ProRes 4444), clips guía de huecos reales, mapa de tiempos y lista de material.
# Uso: python3 post_de.py <outdir> [overlays|guias|csv]
import sys, os, csv, json, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_de as R
from engine import encode, W, H, FPS
OD = sys.argv[1]; what = sys.argv[2] if len(sys.argv) > 2 else 'csv'
words = json.load(open('/home/claude/de/tob/words.json'))
def said(a, b): return ' '.join(x['w'] for x in words if a - .01 <= x['s'] < b - .01)
def tc(t): m = int(t // 60); s = t - 60 * m; return f'{m:02d}:{s:05.2f}'
KIND = {'stage': 'Escenario con reflectores', 'map': 'Mapa', 'black': 'Fondo negro (cifra/título)', 'paper': 'Papel crema', 'grid': 'Cuadrícula azul',
        'iso': 'Bloques 3D isométricos', 'bars': 'Barras', 'line': 'Línea', 'quote': 'Cita en pantalla', 'headline': 'Titular en papel',
        'chapter': 'Título de capítulo', 'countdown': 'Cuenta regresiva', 'product': 'Producto animado', 'closeup': 'Mascota primer plano',
        'figs': 'Muñecos', 'city': 'Ciudad nocturna', 'real': 'MATERIAL REAL'}
bl = R.blocks()
os.makedirs(f'{OD}/overlays', exist_ok=True); os.makedirs(f'{OD}/guias', exist_ok=True)

def ov_name(b): return f'OV_{b["num"]:02d}_{b["fname"].rsplit(".", 1)[0]}.mov'

if what == 'overlays':
    for b in bl:
        if b['kind'] != 'real' or not b['shot'].screen: continue
        out = f'{OD}/overlays/{ov_name(b)}'
        if os.path.exists(out): continue
        s = b['shot']; nf = b['f1'] - b['f0']; dur = nf / FPS
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'prores_ks', '-profile:v', '4', '-pix_fmt', 'yuva444p10le', '-vendor', 'apl0', '-qscale:v', '9', out + '.tmp.mov'], stdin=subprocess.PIPE)
        for f in range(nf):
            fr = np.zeros((H, W, 4), np.uint8)
            for L in s.screen: L.draw(fr, f / FPS, dur)
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait(); os.rename(out + '.tmp.mov', out); print('ov', out, flush=True)

if what == 'guias':
    for b in bl:
        if b['kind'] != 'real': continue
        out = f'{OD}/guias/R{b["num"]:02d}_{b["f0"]/FPS:07.2f}.mp4'
        if os.path.exists(out): continue
        encode([b['shot']], out + '.tmp.mp4', t_start=b['f0'] / FPS, t_end=b['f1'] / FPS, crf=26); os.rename(out + '.tmp.mp4', out)

if what == 'csv':
    rows = []; mat = []
    for i, b in enumerate(bl):
        t0, t1 = b['f0'] / FPS, b['f1'] / FPS
        if b['kind'] == 'anim':
            kinds = []
            for s in b['shots']:
                k = KIND.get(getattr(s, 'kind', ''), '')
                if k and (not kinds or kinds[-1] != k): kinds.append(k)
            rows.append([f'{i+1:03d}', tc(t0), tc(t1), f'{t1-t0:.2f}', 'Animación de Claude', b['fname'], '', ' → '.join(kinds), said(t0, t1)])
        else:
            r = b['shot'].real; ov = ov_name(b) if b['shot'].screen else ''
            rows.append([f'{i+1:03d}', tc(t0), tc(t1), f'{t1-t0:.2f}', 'MATERIAL DEL EDITOR', r['fname'], ov, 'Toma real (V2) + overlay (V3)', said(t0, t1)])
            mat.append([f'{r["num"]:02d}', r['fname'], tc(t0), f'{t1-t0:.1f} s', said(t0, t1), r['desc'], r['search'], r['ref'], r['prio'], ov])
    with open(f'{OD}/mapa_de_tiempos.csv', 'w', newline='') as fh:
        c = csv.writer(fh)
        c.writerow(['MAPA DE TIEMPOS — Selbst Schuld · Toblerone · 19:22 · 30 fps · 1920x1080 · ~66 % animación / ~34 % material real'])
        c.writerow(['CÓMO ARMAR EN FILMORA: V1 = "Selbst Schuld - Toblerone - GUIA COMPLETA.mp4" en 00:00 (trae narración, efectos y música mezclados a -14 LUFS). '
                    'Cada fila "MATERIAL DEL EDITOR": tu toma en V2 con el inicio y la duración exactos (tapa el recuadro "MATERIAL DEL EDITOR"); si tiene overlay, ponlo en V3 en el mismo inicio. '
                    'Las animaciones también vienen sueltas (A01…A50) por si quieres reemplazar un tramo. Ninguna foto quieta: aplica zoom o paneo lento. Huecos de más de 5 s = montaje de 2–3 tomas de 2–4 s (ritmo del canal).'])
        c.writerow([]); c.writerow(['Nº', 'Inicio', 'Fin', 'Duración (s)', 'Qué va', 'Archivo', 'Overlay transparente (V3)', 'Tipo de plano', 'Narración (DE)']); c.writerows(rows)
    with open(f'{OD}/lista_material_editor.csv', 'w', newline='') as fh:
        c = csv.writer(fh)
        c.writerow(['Nº', 'Nombre de archivo', 'Inicio', 'Duración', 'Frase exacta (DE)', 'Qué se necesita y qué debe verse', 'Palabras de búsqueda (DE)', 'Referencias / fuente con licencia', 'Prioridad', 'Overlay que va encima'])
        c.writerows(sorted(mat, key=lambda r: r[2]))
    json.dump([dict(kind=b['kind'], f0=b['f0'], f1=b['f1'], num=b['num'], fname=b['fname']) for b in bl], open(f'{OD}/bloques.json', 'w'))
    print('filas', len(rows), 'material', len(mat))

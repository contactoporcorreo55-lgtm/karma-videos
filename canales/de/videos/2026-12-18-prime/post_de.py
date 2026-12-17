# Paquete del editor: overlays con transparencia (ProRes 4444), clips guía de huecos reales, mapa de tiempos y lista de material.
# Uso: python3 post_de.py <outdir> [overlays|guias|csv]
import sys, os, csv, json, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_de as R
from engine import encode, W, H, FPS
OD = sys.argv[1]; what = sys.argv[2] if len(sys.argv) > 2 else 'csv'
words = json.load(open('/home/claude/de/prime/words_fix.json'))
def said(a, b): return ' '.join(x['w'] for x in words if a - .01 <= x['s'] < b - .01)
def ovdesc(sh):
    out = [getattr(L, 'desc', 'palabra clave animada (entra con la voz)') for L in sh.screen]
    return ' · '.join(dict.fromkeys(out))
def tc(t): m = int(t // 60); s = t - 60 * m; return f'{m:02d}:{s:05.2f}'
KIND = {'stage': 'Escenario con reflectores', 'map': 'Mapa', 'black': 'Fondo negro (cifra/título)', 'paper': 'Papel crema', 'grid': 'Cuadrícula azul',
        'iso': 'Bloques 3D isométricos', 'bars': 'Barras', 'line': 'Línea', 'quote': 'Cita en pantalla', 'headline': 'Titular en papel',
        'chapter': 'Título de capítulo', 'countdown': 'Cuenta regresiva', 'product': 'Producto animado', 'closeup': 'Mascota primer plano',
        'figs': 'Muñecos', 'city': 'Ciudad nocturna', 'real': 'MATERIAL REAL'}
bl = R.blocks(); S_END = R.S.END
os.makedirs(f'{OD}/overlays', exist_ok=True); os.makedirs(f'{OD}/guias', exist_ok=True)

def ov_name(b): return f'OV_{b["num"]:02d}.mov'

if what == 'pista':
    # UNA sola pista de overlays (QuickTime Animation con alfa) de 00:00 al final: tramos transparentes + overlays de cada hueco
    import mg
    pieces = []; cur = 0; NF = round(S_END * FPS)
    def gap(n, name):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black@0.0:s={W}x{H}:r={FPS},format=argb', '-frames:v', str(n),
                        '-c:v', 'qtrle', '-pix_fmt', 'argb', name], check=True)
    for b in bl:
        if b['kind'] != 'real': continue
        if b['f0'] > cur:
            g = f'{OD}/overlays/gap_{cur:06d}.mov'
            if not os.path.exists(g): gap(b['f0'] - cur, g)
            pieces.append(g)
        out = f'{OD}/overlays/{ov_name(b)}'
        pieces.append(out); cur = b['f1']
    if NF > cur:
        g = f'{OD}/overlays/gap_{cur:06d}.mov'
        if not os.path.exists(g): gap(NF - cur, g)
        pieces.append(g)
    open(f'{OD}/overlays/lista.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in pieces))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OD}/overlays/lista.txt', '-c', 'copy', f'{OD}/PISTA_UNICA_OVERLAYS.mov'], check=True)
    print('pista', len(pieces), 'piezas')

if what == 'overlays':
    for b in bl:
        if b['kind'] != 'real': continue
        out = f'{OD}/overlays/{ov_name(b)}'
        if os.path.exists(out): continue
        s = b['shot']; nf = b['f1'] - b['f0']; dur = nf / FPS
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'qtrle', '-pix_fmt', 'argb', out + '.tmp.mov'], stdin=subprocess.PIPE)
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
            rows.append([f'{i+1:03d}', tc(t0), tc(t1), f'{t1-t0:.2f}', 'MATERIAL DEL EDITOR', r['fname'], 'ya está en la PISTA ÚNICA (V3)', r.get('ed', ''), said(t0, t1)])
            mat.append([f'{r["num"]:02d}', r['fname'], tc(t0), tc(t1), f'{t1-t0:.1f} s', said(t0, t1), r['desc'], r.get('ed', ''), ovdesc(b['shot']), r['search'], r['ref'], r['prio']])
    with open(f'{OD}/mapa_de_tiempos.csv', 'w', newline='') as fh:
        c = csv.writer(fh)
        c.writerow(['MAPA DE TIEMPOS — Selbst Schuld · Logan Pauls PRIME · 19:20 · 30 fps · 1920x1080 · ~60 % animación / ~40 % material real'])
        c.writerow(['CÓMO ARMAR EN FILMORA (3 pistas, todo empieza en 00:00): V1 = "ANIMACION COMPLETA (con huecos).mp4" (trae narración, efectos y música a -14 LUFS). '
                    'V3 = "PISTA_UNICA_OVERLAYS.mov" (UN solo archivo con TODOS los textos/stickers/íconos de los huecos, transparente fuera de ellos: se pone una vez y queda sincronizado). '
                    'V2 = tus tomas reales a pantalla completa, en el inicio y duración de cada fila "MATERIAL DEL EDITOR". Nada de recuadros: siempre pantalla completa. '
                    'Columna "Instrucciones del editor": movimiento, cortes, extras y sonido de cada hueco. Ninguna foto quieta.'])
        c.writerow([]); c.writerow(['Nº', 'Inicio', 'Fin', 'Duración (s)', 'Qué va', 'Archivo', 'Overlays', 'Tipo de plano / instrucciones', 'Narración (DE)']); c.writerows(rows)
    with open(f'{OD}/lista_material_editor.csv', 'w', newline='') as fh:
        c = csv.writer(fh)
        c.writerow(['Nº', 'Nombre de archivo', 'Inicio', 'Fin', 'Duración', 'Frase exacta (DE)', 'Qué se necesita y qué debe verse', 'INSTRUCCIONES DEL EDITOR (tomas, movimiento, extras, sonido)', 'Lo que YA trae la pista de overlays encima', 'Palabras de búsqueda (DE)', 'Referencias / fuente con licencia', 'Prioridad'])
        c.writerows(sorted(mat, key=lambda r: r[2]))
    json.dump([dict(kind=b['kind'], f0=b['f0'], f1=b['f1'], num=b['num'], fname=b['fname']) for b in bl], open(f'{OD}/bloques.json', 'w'))
    print('filas', len(rows), 'material', len(mat))

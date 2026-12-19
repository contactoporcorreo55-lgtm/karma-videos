# Entregables para el editor (v2): UN solo archivo de textos con transparencia (toda la duración), mapa de tiempos,
# lista de material y guía .srt para Filmora.
import csv, subprocess, json, os, numpy as np, cv2, sys
import shotlist2 as _S
from engine import W, H, FPS
shots = _S.build(); MAT = _S.MATERIAL
words = [(w[0], w[2].strip()) for g in json.load(open('words.json')) for w in g['w']]
def said(a, b): return ' '.join(w for t, w in words if a - .01 <= t < b)
def tc(t): m = int(t // 60); s = t - 60 * m; return f'{m:02d}:{s:05.2f}'
def srt(t): h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'
OUT = 'out/ov'; os.makedirs(OUT, exist_ok=True)
VIDEO = 'Ya Les Toco - Pizza Hut - ANIMACION COMPLETA.mp4'
END = _S.END; NF = int(round(END * FPS))

# ---------- 1) pista única de overlays (qtrle con alfa): huecos transparentes + textos de cada toma real ----------
def enc(path, frames_iter, n):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-frames:v', str(n), '-c:v', 'qtrle', '-pix_fmt', 'argb', path], stdin=subprocess.PIPE)
    for fr in frames_iter: p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
def blank(path, n):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black@0.0:s={W}x{H}:r={FPS},format=argb', '-frames:v', str(n),
                    '-c:v', 'qtrle', '-pix_fmt', 'argb', path], check=True)
if not os.environ.get('SKIP_OV'):
    parts = []; cur = 0; k = 0
    reals = [s for s in shots if getattr(s, 'real', None)]
    for s in reals:
        f0, f1 = int(round(s.t0 * FPS)), int(round(s.t1 * FPS))
        if f0 > cur:
            pth = f'{OUT}/g_{k:03d}.mov'; blank(pth, f0 - cur); parts.append(pth); k += 1
        n = f1 - f0
        def gen(s=s, n=n):
            for i in range(n):
                fr = np.zeros((H, W, 4), np.uint8)
                lt = i / FPS
                for L in s.screen: L.draw(fr, lt, s.t1 - s.t0)
                yield fr
        pth = f'{OUT}/r_{k:03d}.mov'; enc(pth, gen(), n); parts.append(pth); k += 1
        cur = f1
    if NF > cur:
        pth = f'{OUT}/g_{k:03d}.mov'; blank(pth, NF - cur); parts.append(pth)
    with open(f'{OUT}/lista.txt', 'w') as fh:
        for p_ in parts: fh.write(f"file '{os.path.basename(p_)}'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/lista.txt', '-c', 'copy',
                    'out/TEXTOS_ENCIMA_transparencia_PizzaHut.mov'], check=True)
    print('overlay track ok', len(parts))

# ---------- 2) mapa de tiempos ----------
KIND = _S.KIND_ES if hasattr(_S, 'KIND_ES') else {}
rows = []
for i, s in enumerate(shots):
    real = getattr(s, 'real', None); kind = getattr(s, 'kind', '')
    m = next((x for x in MAT if real and x['num'] == real[0]), None)
    if real:
        ov = m['ov']; enc_ = []
        if ov.get('text'): enc_.append(f'texto grande "{ov["text"]}"')
        if ov.get('ct'): enc_.append(f'cifra "{ov["ct"][0]}" + "{ov["ct"][1]}"')
        if ov.get('lo'): enc_.append(f'rótulo "{ov["lo"][0]}"')
        if ov.get('icon'): enc_.append(f'sticker ({ov["icon"]})')
        if ov.get('st'): enc_.append(f'etiqueta "{ov["st"]}"')
        if ov.get('co'): enc_.append(f'esquina "{ov["co"]}"')
        if ov.get('sub') is not None: enc_.append('botón SUSCRÍBETE')
        if ov.get('com') is not None: enc_.append('botón COMENTA AQUÍ')
        que = f'TOMA REAL {real[0]} → {real[1]}'
        detalle = m['desc']; encima = ' · '.join(enc_) or '—'
        extra = 'Si queda espacio libre, puedes sumar un sticker o flecha del mismo tema. Mueve la toma (zoom lento o paneo): nada quieto.'
    else:
        que = 'Animación (ya está en el video, no tocar)'; detalle = KIND.get(kind, kind); encima = '—'; extra = ''
    rows.append([f'{i+1:03d}', tc(s.t0), tc(s.t1), f'{s.t1-s.t0:.2f}', que, detalle, encima, extra, said(s.t0, s.t1)])
with open('out/mapa_de_tiempos.csv', 'w', newline='') as fh:
    c = csv.writer(fh)
    c.writerow([f'MAPA DE TIEMPOS — Ya Les Tocó · Pizza Hut · {int(END//60)}:{int(END%60):02d} · 30 fps · 1920x1080 · ~40 % material real / ~60 % animación'])
    c.writerow(['CÓMO ARMAR EN FILMORA: V1 = video completo en 00:00. V2 = tus tomas reales (pantalla completa, inicio y duración exactos de cada fila TOMA REAL). '
                'V3 = PISTA_UNICA_OVERLAYS_PizzaHut_1080p.webm en 00:00 (un solo archivo: ya trae todos los textos, stickers, marco y botones de tus tomas, sincronizados).'])
    c.writerow([])
    c.writerow(['Nº', 'Inicio (mm:ss.cc)', 'Fin', 'Duración (s)', 'Qué va', 'Qué debe verse', 'Lo que ya va encima (pista V3)', 'Puedes agregar', 'Narración'])
    c.writerows(rows)

# ---------- 3) lista de material ----------
with open('out/lista_material.csv', 'w', newline='') as fh:
    c = csv.writer(fh)
    c.writerow([f"LISTA DE MATERIAL — Ya Les Tocó · Pizza Hut (20-dic-2026) · {len(MAT)} tomas reales · ~40 % del video"])
    c.writerow(['REGLAS: cero clips de noticieros, programas de TV, entrevistas de otros creadores o comerciales de la marca. Solo grabación propia, Pexels/Pixabay, salas de prensa o archivo de dominio público. Tomas a pantalla completa, sin audio, con movimiento (nada de foto quieta: zoom lento o paneo).'])
    c.writerow([])
    c.writerow(['Nº', 'Archivo esperado', 'Inicio', 'Duración (s)', 'Frase de la narración', 'Qué debe verse', 'Palabras de búsqueda', 'Dónde buscar', 'Prioridad'])
    for m in MAT:
        c.writerow([m['num'], m['fname'], tc(m['t0']), f"{m['dur']:.2f}", said(m['t0'], m['t0'] + m['dur']), m['desc'], m['search'], m['src'], m['prio']])

# ---------- 4) guía SRT ----------
out = []
for i, s in enumerate(shots):
    real = getattr(s, 'real', None)
    lab = f'TOMA REAL {real[0]} · {real[1]}' if real else '(animación)'
    out.append(f'{i+1}\n{srt(s.t0)} --> {srt(s.t1)}\n{lab}\n')
open('out/GUIA_FILMORA_PizzaHut.srt', 'w', encoding='utf-8').write('\n'.join(out))
json.dump([{'t0': s.t0, 't1': s.t1, 'real': getattr(s, 'real', None)} for s in shots], open('out/shots.json', 'w'))
print('rows', len(rows), 'material', len(MAT))

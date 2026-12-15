# Mapa de tiempos (CSV) + overlays MOV con transparencia (qtrle) para cada toma del editor.
import csv, subprocess, os, sys, numpy as np
from shotlist import build, REAL
import anchors
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'motor', 'produccion'))
from engine import W, H, FPS
from scenes import KIND_ES
OUT = sys.argv[1]; os.makedirs(OUT + '/overlays', exist_ok=True)
shots = build()
def tc(t): m = int(t // 60); return f'{m:02d}:{t - 60*m:05.2f}'
rows = []; n_ov = 0
for i, s in enumerate(shots):
    real = getattr(s, 'real', None); ovname = ''
    h = s.hud or {}; texts = []
    for k in ('counter', 'counter2'):
        if k in h and not callable(h[k][0]): texts.append(f'{h[k][0]} / {h[k][1]}')
    if 'lower' in h: texts.append(f'{h["lower"][0]} / {h["lower"][1]}')
    if 'corner' in h: texts.append(h['corner'][0])
    if 'title' in h: texts.append(h['title'][0].replace('\n', ' '))
    if real and s.screen and '--no-ov' not in sys.argv:
        n_ov += 1; ovname = f'OV_{real[1].rsplit(".", 1)[0]}.mov'
        dur = s.t1 - s.t0; nf = int(round(dur * FPS))
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'qtrle', '-pix_fmt', 'argb', f'{OUT}/overlays/{ovname}'], stdin=subprocess.PIPE)
        for f in range(nf):
            fr = np.zeros((H, W, 4), np.uint8)
            for L in s.screen: L.draw(fr, f / FPS, dur)
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
    elif real: ovname = ''
    rows.append([f'{i+1:03d}', tc(s.t0), tc(s.t1), f'{s.t1 - s.t0:.2f}', 'MATERIAL DEL EDITOR' if real else 'Animación de Claude (ya está en el video)',
                 KIND_ES.get(getattr(s, 'kind', ''), ''), real[1] if real else '', ovname, ' + '.join(getattr(s, 'cuts', []) or []), ' · '.join(texts), anchors.said(s.t0, s.t1)])
with open(f'{OUT}/mapa_de_tiempos.csv', 'w', newline='') as fh:
    c = csv.writer(fh)
    c.writerow([f"MAPA DE TIEMPOS — Ils l'ont cherché · McDonald's · {tc(shots[-1].t1)} · 30 fps · 1920x1080"])
    c.writerow(["CÓMO ARMAR EN FILMORA: V1 = «ILC McDonalds - ANIMACION COMPLETA.mp4» en 00:00 (ya trae narración, efectos y música). En cada fila MATERIAL DEL EDITOR pon tu toma en V2 con el inicio y la duración exactos (tapa el recuadro azul). Si hay overlay (carpeta overlays), ponlo en V3 en el mismo inicio. En los fondos crema, coloca el RECORTE PNG sobre el recuadro punteado que dice su nombre. Las pistas de audio sueltas (narración, efectos, música) van aparte por si quieres ajustar volúmenes."])
    c.writerow([])
    c.writerow(['Nº', 'Inicio', 'Fin', 'Duración (s)', 'Qué va', 'Tipo de plano', 'Toma del editor (V2)', 'Overlay con transparencia (V3)', 'Recorte PNG', 'Texto en pantalla (HUD)', 'Narración (FR)'])
    c.writerows(rows)
print('filas', len(rows), 'overlays', n_ov)

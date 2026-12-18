import csv, subprocess, json, os, numpy as np, cv2
from shotlist_pol import build
from engine import split_long, SubShot, W, H, FPS
from scenes import KIND_ES
shots = build()
words = [(a, w) for sg in json.load(open('words.json')) for a, b, w in sg['w']]
def said(a, b): return ' '.join(w for t, w in words if a - .01 <= t < b)
def tc(t): m = int(t // 60); s = t - 60 * m; return f'{m:02d}:{s:05.2f}'
import math
MOVES = ['Zoom-in lento 100% → 112%', 'Paneo lateral izquierda → derecha', 'Push-in rápido 100% → 118% en 0,4 s y luego lento', 'Zoom-out 115% → 100%', 'Paneo vertical de abajo hacia arriba']
def direccion(s, idx):
    d = s.t1 - s.t0; dense = s.t0 < 480
    n = max(1, math.ceil(d / (2.5 if dense else 3.5)))
    foto = s.real[1].endswith('.jpg')
    out = [f'{n} toma(s) distinta(s), corte cada ~{d/n:.1f} s' if n > 1 else 'Una sola toma']
    out.append(('Foto con Ken Burns: ' if foto else 'Movimiento: ') + MOVES[idx % len(MOVES)])
    if foto: out.append('Si se puede, separa el objeto del fondo y anímalo en 2 capas (parallax)')
    out.append('Corte en la primera sílaba de la frase; whoosh de entrada ya va en la pista de efectos' + ('; agrega un swish suave en cada corte interno' if n > 1 else ''))
    out.append('Textos y stickers: YA vienen en la pista de OVERLAYS (no los dupliques)')
    if dense: out.append('Zona de retención (primeros 8 min): ritmo rápido, nada estático')
    return ' · '.join(out)
rows = []; n_ov = 0; ri = 0
for i, s in enumerate(shots):
    kind = KIND_ES.get(getattr(s, 'kind', ''), '')
    real = getattr(s, 'real', None)
    texts = []
    h = s.hud or {}
    for k in ('counter', 'counter2'):
        if k in h and h[k][0] and not callable(h[k][0]): texts.append(f'{h[k][0]} / {h[k][1]}')
    if 'lower' in h: texts.append(f'{h["lower"][0]} / {h["lower"][1]}')
    if 'corner' in h: texts.append(h['corner'][0])
    if 'title' in h: texts.append(h['title'][0].replace('\n', ' '))
    ed = ''
    if real: ed = direccion(s, ri); ri += 1; s.edit = ed
    rows.append([f'{i+1:03d}', tc(s.t0), tc(s.t1), f'{s.t1-s.t0:.2f}', 'MATERIAL DEL EDITOR (V2, pantalla completa)' if real else 'Animación de Claude (ya está en el video, no tocar)',
                 kind, f'{real[1]}' if real else '', ed, ' · '.join(texts), said(s.t0, s.t1)])
hdr = ['Nº', 'Inicio (mm:ss.cc)', 'Fin', 'Duración (s)', 'Qué va', 'Tipo de plano', 'Material del editor (pista V2)', 'CÓMO EDITARLO (instrucciones exactas)', 'Texto en pantalla', 'Narración (PT)']
with open('out/mapa_de_tiempos.csv', 'w', newline='') as fh:
    c = csv.writer(fh)
    c.writerow(['MAPA DE TIEMPOS — Bem Feito · Polishop (20-dic-2026) · 17:59 · 30 fps · 1920x1080 · ~40% material real del editor / ~60% Claude'])
    c.writerow(['CÓMO ARMAR EN FILMORA: V1 = video base de Claude en 00:00 (trae narración, efectos y música). V2 = tu material, SIEMPRE a pantalla completa, en el inicio y duración exactos de cada fila "MATERIAL DEL EDITOR". V3 = las 3 partes de la PISTA DE OVERLAYS una tras otra (00:00, 06:00, 12:00): ya traen todos los textos, stickers y etiquetas sincronizados. No hay recuadros que rellenar.'])
    c.writerow([])
    c.writerow(hdr); c.writerows(rows)
# pista única de overlays (3 partes), transparente fora do material do editor
reals = [s for s in shots if getattr(s, 'real', None) and s.screen]
PARTS = [(0.0, 360.0), (360.0, 720.0), (720.0, 1079.0)]
def mmss(t): return f'{int(t//60):02d}m{int(t%60):02d}s'
for pi, (A, B) in enumerate(PARTS):
    name = f'out/PISTA_OVERLAYS_Polishop_{pi+1}de3_empieza_{mmss(A)}.mov'
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'qtrle', '-pix_fmt', 'argb', name], stdin=subprocess.PIPE)
    empty = np.zeros((H, W, 4), np.uint8).tobytes()
    nf = int(round((B - A) * FPS))
    for f in range(nf):
        t = A + f / FPS
        act = [s for s in reals if s.t0 <= t < s.t1]
        if not act: pr.stdin.write(empty); continue
        s = act[0]; fr = np.zeros((H, W, 4), np.uint8)
        for L in s.screen: L.draw(fr, t - s.t0, s.t1 - s.t0)
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait(); n_ov += 1
print('rows', len(rows), 'overlays', n_ov)
json.dump([{'t0': s.t0, 't1': s.t1, 'real': getattr(s, 'real', None)} for s in shots], open('out/shots.json', 'w'))

# guía SRT para Filmora (un subtítulo por plano: qué va)
def st(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s%1)*1000))%1000:03d}"
with open('out/GUIA_FILMORA_Polishop.srt','w') as f:
    k=0
    for s in shots:
        real=getattr(s,'real',None)
        if real: txt=f"V2 ▶ {real[1]}\n{getattr(s,'edit','')}"
        else: continue
        k+=1; f.write(f"{k}\n{st(s.t0)} --> {st(s.t1-0.02)}\n{txt}\n\n")
print('srt',k)

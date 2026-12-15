import csv, subprocess, json, os, numpy as np, cv2
from shotlist_dor import build
from engine import split_long, SubShot, W, H, FPS
from scenes import KIND_ES
shots = build()
words = [(a, w) for sg in json.load(open('words.json')) for a, b, w in sg['w']]
def said(a, b): return ' '.join(w for t, w in words if a - .01 <= t < b)
def tc(t): m = int(t // 60); s = t - 60 * m; return f'{m:02d}:{s:05.2f}'
os.makedirs('out/overlays', exist_ok=True)
rows = []; n_ov = 0
for i, s in enumerate(shots):
    kind = KIND_ES.get(getattr(s, 'kind', ''), '')
    real = getattr(s, 'real', None)
    ovname = ''
    texts = []
    h = s.hud or {}
    for k in ('counter', 'counter2'):
        if k in h and h[k][0] and not callable(h[k][0]): texts.append(f'{h[k][0]} / {h[k][1]}')
    if 'lower' in h: texts.append(f'{h["lower"][0]} / {h["lower"][1]}')
    if 'corner' in h: texts.append(h['corner'][0])
    if 'title' in h: texts.append(h['title'][0].replace('\n', ' '))
    if real and s.screen:
        n_ov += 1
        ovname = f'OV_{real[0]}_{real[1].rsplit(".",1)[0]}.mov'
        dur = s.t1 - s.t0; nf = int(round(dur * FPS))
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'qtrle', '-pix_fmt', 'argb', 'out/overlays/' + ovname], stdin=subprocess.PIPE)
        for f in range(nf):
            fr = np.zeros((H, W, 4), np.uint8)
            for L in s.screen: L.draw(fr, f / FPS, dur)
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
    rows.append([f'{i+1:03d}', tc(s.t0), tc(s.t1), f'{s.t1-s.t0:.2f}', 'MATERIAL DEL EDITOR' if real else 'Animación de Claude (ya está en el video)',
                 kind, f'{real[1]}' if real else '', ovname, ' + '.join(getattr(s, 'cuts', [])), ' · '.join(texts), said(s.t0, s.t1)])
hdr = ['Nº', 'Inicio (mm:ss.cc)', 'Fin', 'Duración (s)', 'Qué va', 'Tipo de plano', 'Material del editor (pista V2)', 'Overlay con transparencia (pista V3, encima del material)', 'Recortes PNG (pista V2, sobre el recuadro punteado)', 'Texto en pantalla (HUD)', 'Narración (PT)']
with open('out/mapa_de_tiempos.csv', 'w', newline='') as fh:
    c = csv.writer(fh)
    c.writerow(['MAPA DE TIEMPOS — Bem Feito · Doritos (18-dic-2026) · 18:43 · 30 fps · 1920x1080 · ~35% material real del editor / ~65% Claude'])
    c.writerow(['CÓMO ARMAR EN FILMORA: V1 = Bem Feito - Doritos - ANIMACION COMPLETA.mp4 en 00:00 (trae narración, efectos y música). En cada fila "MATERIAL DEL EDITOR" pon tu clip en V2 con el inicio y la duración exactos (tapa el marcador verde). Si hay overlay, ponlo en V3 en el mismo inicio. En los fondos crema/cuadrícula, coloca el RECORTE PNG encima del recuadro punteado que dice su nombre.'])
    c.writerow([])
    c.writerow(hdr); c.writerows(rows)
print('rows', len(rows), 'overlays', n_ov)
json.dump([{'t0': s.t0, 't1': s.t1, 'real': getattr(s, 'real', None)} for s in shots], open('out/shots.json', 'w'))

# guía SRT para Filmora (un subtítulo por plano: qué va)
def st(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s%1)*1000))%1000:03d}"
with open('out/GUIA_FILMORA_Doritos.srt','w') as f:
    k=0
    for s in shots:
        real=getattr(s,'real',None)
        if real: txt=f"V2 ▶ {real[1]}" + ("  +  V3 overlay" if s.screen else "")
        elif getattr(s,'cuts',None): txt="V2 ▶ RECORTE " + " + ".join(c.replace('RECORTE_','') for c in s.cuts)
        else: continue
        k+=1; f.write(f"{k}\n{st(s.t0)} --> {st(s.t1-0.02)}\n{txt}\n\n")
print('srt',k)

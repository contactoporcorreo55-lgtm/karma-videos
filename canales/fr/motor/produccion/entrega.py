# Entrega al editor (v2, desde Dacia): pista ÚNICA de overlays con transparencia, mapa de tiempos, lista de material
# con instrucciones exactas por toma y guía .srt para Filmora.
import csv, os, subprocess, numpy as np
from engine import W, H, FPS
from scenes import KIND_ES

def tc(t): m = int(t // 60); return f'{m:02d}:{t - 60 * m:05.2f}'
def srt_ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'

def _enc(args, out):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y'] + args + ['-c:v', 'qtrle', '-pix_fmt', 'argb', out], stdin=subprocess.PIPE)

def overlay_track(shots, out_dir, name):
    """Un solo MOV (qtrle con alfa) de toda la duración: transparente salvo encima de las tomas del editor."""
    seg = os.path.join(out_dir, '_ovseg'); os.makedirs(seg, exist_ok=True)
    total = int(round(shots[-1].t1 * FPS)); cur = 0; parts = []; k = 0
    blank = os.path.join(seg, 'blank_1f.mov')
    def gap(n):
        nonlocal k
        if n <= 0: return
        f = os.path.join(seg, f'{k:04d}_gap.mov'); k += 1
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black@0.0:s={W}x{H}:r={FPS},format=argb', '-frames:v', str(n), '-c:v', 'qtrle', '-pix_fmt', 'argb', f], check=True)
        parts.append(f)
    for s in shots:
        if not (getattr(s, 'real', None) and s.screen): continue
        f0 = int(round(s.t0 * FPS)); f1 = int(round(s.t1 * FPS))
        if f0 < cur: f0 = cur
        gap(f0 - cur)
        n = f1 - f0
        if n <= 0: continue
        f = os.path.join(seg, f'{k:04d}_ov.mov'); k += 1
        p = _enc(['-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'], f)
        dur = s.t1 - s.t0
        for i in range(n):
            fr = np.zeros((H, W, 4), np.uint8)
            for L in s.screen: L.draw(fr, i / FPS, dur)
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait(); parts.append(f); cur = f1
    gap(total - cur)
    lst = os.path.join(seg, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    outf = os.path.join(out_dir, name)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', outf], check=True)
    return outf

def timing_map(shots, said, out, title, video_name, ov_name):
    rows = []
    for i, s in enumerate(shots):
        real = getattr(s, 'real', None); h = s.hud or {}; texts = []
        for k in ('counter', 'counter2'):
            if k in h and not callable(h[k][0]): texts.append(f'{h[k][0]} / {h[k][1]}')
        if 'lower' in h: texts.append(f'{h["lower"][0]} / {h["lower"][1]}')
        rows.append([f'{i + 1:03d}', tc(s.t0), tc(s.t1), f'{s.t1 - s.t0:.2f}', 'TOMA DEL EDITOR (pantalla completa)' if real else 'Animación de Claude (ya está)',
                     KIND_ES.get(getattr(s, 'kind', ''), ''), real[1] if real else '', getattr(s, 'ov_desc', ''), ' · '.join(texts), said(s.t0, s.t1)])
    with open(out, 'w', newline='') as fh:
        c = csv.writer(fh)
        c.writerow([title])
        c.writerow([f'FILMORA: V1 = «{video_name}» en 00:00. V2 = tus tomas (empiezan y terminan donde dice la fila, a pantalla completa). V3 = «{ov_name}» en 00:00: UNA sola pista con todos los textos, íconos y stickers ya sincronizados. Importa la guía .srt para ver qué toma va en cada momento.'])
        c.writerow([])
        c.writerow(['Nº', 'Inicio', 'Fin', 'Duración (s)', 'Qué va', 'Tipo de plano', 'Toma del editor (V2)', 'Lo que ya va encima (pista V3)', 'Texto en pantalla (HUD)', 'Narración (FR)'])
        c.writerows(rows)

def material_list(shots, said, REAL, out, title):
    rows = []
    for s in shots:
        r = getattr(s, 'real', None)
        if not r: continue
        m = REAL[r[0]]
        rows.append([m['num'], m['fname'], tc(s.t0), f'{s.t1 - s.t0:.1f}', said(s.t0, s.t1)[:180], m['desc'], m.get('encima', getattr(s, 'ov_desc', '')),
                     m.get('extra', ''), m['buscar'], m['ref'], m['prio']])
    with open(out, 'w', newline='') as fh:
        c = csv.writer(fh)
        c.writerow([title])
        c.writerow(['REGLAS: nada de noticieros, programas de TV, entrevistas de otros creadores ni comerciales de marcas. Solo grabado propio, bancos con licencia (Pexels/Pixabay/Mixkit), salas de prensa oficiales de la marca (fotos de prensa, no anuncios) o Wikimedia con licencia. Nada de material real hecho con IA. 1920x1080, 30 fps, sin texto quemado. Toda toma llena el cuadro; fotos con zoom lento.'])
        c.writerow([])
        c.writerow(['Nº', 'Nombre de archivo', 'Inicio (mm:ss)', 'Duración (s)', 'Narración en ese momento (FR)', 'Qué debe verse (exacto)', 'Lo que ya va encima (pista única de overlays)',
                    'Extra que puedes agregar tú', 'Palabras de búsqueda (FR/EN)', 'Dónde buscar', 'Prioridad'])
        c.writerows(rows)
    return len(rows)

def guide_srt(shots, REAL, out, ov_name):
    rows = []
    for s in shots:
        r = getattr(s, 'real', None)
        if r:
            m = REAL[r[0]]; t = f'TOMA {r[0]} · {r[1]}\n{m["desc"][:90]}'
            rows.append((s.t0, s.t1, t))
    with open(out, 'w') as f:
        for i, (a, b, t) in enumerate(sorted(rows), 1): f.write(f'{i}\n{srt_ts(a)} --> {srt_ts(b - .02)}\n{t}\n\n')
    return len(rows)

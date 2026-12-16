# Pista guía para Filmora (.srt): en cada toma del editor dice qué material, qué overlay y qué recorte van.
import sys
from shotlist import build, REAL
out = sys.argv[1]
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'
rows = []
for s in build():
    r = getattr(s, 'real', None)
    if r:
        txt = f'MATERIAL {r[0]} · {r[1]}'
        if s.screen: txt += f'\nOVERLAY: OV_{r[1].rsplit(".", 1)[0]}.mov'
        rows.append((s.t0, s.t1, txt))
    for c in getattr(s, 'cuts', []) or []:
        rows.append((s.t0, s.t1, f'RECORTE PNG: {c}\n(encima del recuadro punteado)'))
rows.sort()
with open(out, 'w') as f:
    for i, (a, b, t) in enumerate(rows, 1):
        f.write(f'{i}\n{ts(a)} --> {ts(b - 0.02)}\n{t}\n\n')
print(len(rows))

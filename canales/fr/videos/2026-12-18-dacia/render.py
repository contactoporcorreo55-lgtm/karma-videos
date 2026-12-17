# Uso: python3 render.py INICIO FIN salida.mp4  (segundos; render por tramos en paralelo, máx. 2 procesos)
import sys, time, os
from shotlist import build
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'motor', 'produccion'))
from engine import split_long, encode
a, b, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
shots = split_long(build())
sel = [s for s in shots if s.t1 > a and s.t0 < b]
t = time.time(); n = encode(sel, out, t_start=a, t_end=b, crf=21)
print('done', out, n, round(time.time() - t, 1))

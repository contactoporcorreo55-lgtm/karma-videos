import sys, time
from shotlist2 import build, Dummy
from engine import split_long, encode
a, b, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
shots = split_long([s for s in build((a, b)) if not isinstance(s, Dummy)])
sel = [s for s in shots if s.t1 > a and s.t0 < b]
t = time.time()
n = encode(sel, out, t_start=a, t_end=b, crf=18)
print('done', out, n, round(time.time() - t, 1))

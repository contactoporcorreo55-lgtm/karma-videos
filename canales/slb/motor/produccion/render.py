import sys, time
import importlib, os as _os; _SL = importlib.import_module(_os.environ.get("SL", "shotlist")); build, END = _SL.build, _SL.END
from engine import split_long, encode
a, b, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
shots = getattr(_SL, 'split', split_long)(build())
sel = [s for s in shots if s.t1 > a and s.t0 < b]
t = time.time()
n = encode(sel, out, t_start=a, t_end=min(b, END), crf=18)
print('done', out, n, round(time.time() - t, 1))

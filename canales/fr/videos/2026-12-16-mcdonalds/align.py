# Tiempos por palabra del GUION a partir de la transcripción de Whisper (whisper.json).
# Whisper escribe cifras con dígitos; el guion las tiene en letras. Se alinean los tokens con difflib
# y las palabras sin pareja se interpolan entre sus vecinas. Sin whisper.json: tiempos estimados (3.3 tokens/s).
import json, re, sys, unicodedata, difflib, os
def norm(t):
    t = unicodedata.normalize('NFKD', t.lower()); t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", t)
script = open('guion.txt').read()
S = norm(script)
if os.path.exists('whisper.json'):
    W = [(a, b, tok) for seg in json.load(open('whisper.json')) for a, b, w in seg['w'] for tok in norm(w)]
    sm = difflib.SequenceMatcher(None, S, [w[2] for w in W], autojunk=False)
    T = [None] * len(S)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): T[a + k] = (W[b + k][0], W[b + k][1])
    known = [i for i, t in enumerate(T) if t]
    end = W[-1][1]
    for i in range(len(S)):
        if T[i]: continue
        p = max([k for k in known if k < i], default=None); q = min([k for k in known if k > i], default=None)
        ta = T[p][1] if p is not None else 0.0; tb = T[q][0] if q is not None else end
        pa = p if p is not None else -1; qb = q if q is not None else len(S)
        f0 = (i - pa - 1) / (qb - pa - 1); f1 = (i - pa) / (qb - pa - 1)
        T[i] = (ta + (tb - ta) * f0, ta + (tb - ta) * f1)
    print('matched', len(known), 'of', len(S), 'end', end)
else:
    T = [(i / 3.3, (i + 1) / 3.3) for i in range(len(S))]
    print('ESTIMADO', len(S), 'palabras', T[-1][1])
json.dump({'tok': S, 't': T}, open('words.json', 'w'))

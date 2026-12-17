import json, re, unicodedata
import os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json'))); TOK = D['tok']; T = D['t']
END = T[-1][1]
def n(t):
    t = unicodedata.normalize('NFKD', t.lower()); t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", t)
_last = [0]
def find(ph, after=None):
    """Inicio y fin de la primera aparición de la frase después del índice de la anterior (orden del guion)."""
    p = n(ph); start = _last[0] if after is None else after
    for i in range(start, len(TOK) - len(p) + 1):
        if TOK[i:i + len(p)] == p:
            _last[0] = i + 1; return T[i][0], T[i + len(p) - 1][1]
    raise ValueError('ancla no encontrada: ' + ph)
def said(a, b): return ' '.join(TOK[i] for i in range(len(TOK)) if a - .01 <= T[i][0] < b)

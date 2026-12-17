# Alinea el guion (lo que se narró) con las marcas de whisper -> tiempo de inicio de cada palabra del guion.
import json, re, unicodedata, difflib, os
HERE = os.path.dirname(os.path.abspath(__file__))
def norm(t):
    t = unicodedata.normalize('NFKD', t.lower()); t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", t)
TXT = open('/home/claude/tts/kavak/paras.txt').read()
ST = norm(TXT)
WW = []
for s in json.load(open(os.path.join(HERE, 'words_kavak.json'))):
    for a, b, w in s['w']:
        for tok in norm(w): WW.append((a, b, tok))
WT = [w[2] for w in WW]
sm = difflib.SequenceMatcher(None, ST, WT, autojunk=False)
TS = [None] * len(ST); TE = [None] * len(ST)
for blk in sm.get_matching_blocks():
    for k in range(blk.size): TS[blk.a + k] = WW[blk.b + k][0]; TE[blk.a + k] = WW[blk.b + k][1]
# interpola huecos
known = [i for i, v in enumerate(TS) if v is not None]
for i in range(len(TS)):
    if TS[i] is None:
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        if lo is None: TS[i] = TS[hi]; TE[i] = TS[hi]
        elif hi is None: TS[i] = TE[lo]; TE[i] = TE[lo]
        else:
            f = (i - lo) / (hi - lo); TS[i] = TE[lo] + (TS[hi] - TE[lo]) * f; TE[i] = TS[i]
MATCH = len(known) / len(ST)
_pos = [0]
def T(phrase, after=None):
    """Tiempo (s) en que empieza 'phrase' (primera aparición a partir de la última encontrada)."""
    p = norm(phrase); start = _pos[0] if after is None else after
    for i in range(start, len(ST) - len(p) + 1):
        if ST[i:i + len(p)] == p:
            _pos[0] = i + 1; return round(TS[i], 3)
    raise ValueError('no encontrado: ' + phrase)
END = round(TE[-1] + 3.4, 2)
if __name__ == '__main__':
    print('palabras', len(ST), 'coincidencia', round(MATCH, 3), 'fin', END)

def TT(phrase, t_from):
    """Primera aparición de 'phrase' que empieza en o después de t_from (s)."""
    p = norm(phrase)
    for i in range(len(ST) - len(p) + 1):
        if TS[i] >= t_from - .05 and ST[i:i + len(p)] == p: return round(TS[i], 3)
    raise ValueError('no encontrado: ' + phrase)

# --- remapeo de tiempos de la voz provisional (piper) a la voz oficial ---
def _align(path):
    ww=[]
    for s_ in json.load(open(path)):
        for a,b,w in s_['w']:
            for tok in norm(w): ww.append((a,b,tok))
    sm_=difflib.SequenceMatcher(None, ST, [w[2] for w in ww], autojunk=False)
    ts=[None]*len(ST)
    for blk in sm_.get_matching_blocks():
        for k in range(blk.size): ts[blk.a+k]=ww[blk.b+k][0]
    kn=[i for i,v in enumerate(ts) if v is not None]
    import bisect
    for i in range(len(ts)):
        if ts[i] is None:
            j=bisect.bisect_left(kn,i); lo=kn[j-1] if j>0 else kn[0]; hi=kn[j] if j<len(kn) else kn[-1]
            ts[i]=ts[lo] if hi==lo else ts[lo]+(ts[hi]-ts[lo])*(i-lo)/(hi-lo)
    return ts
_OLD='/home/claude/tts/kavak/words_kavak_piper.json'
if os.path.exists(_OLD):
    _TSO=_align(_OLD)
    def R(t):
        import bisect
        i=bisect.bisect_left(_TSO,t)
        i=min(max(i,0),len(TS)-1)
        return TS[i]
else:
    def R(t): return t

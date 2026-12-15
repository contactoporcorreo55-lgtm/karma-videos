# Motion graphics de Ya Les Tocó: subtítulos cinéticos (palabra por palabra), transiciones entre planos,
# números que cuentan y anillos con pulso. Se aplican sobre los planos ya construidos.
import re, json, unicodedata, difflib, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from engine import FONTS, ease, eob, blend, hexrgb, text_tile, Layer, Fn, W, H

# ---------------- alineación guion ↔ narración ----------------
NOMBRES = [('Chik fil Ei', 'Chick-fil-A'), ('Pópais', 'Popeyes'), ('Réising Kéins', "Raising Cane's"), ('Wíngstop', 'Wingstop'),
           ('Teknómik', 'Technomic'), ('Ku Es Ar', 'QSR'), ('Téisti Chíken', 'Tasty Chicken'), ('Taco Bel', 'Taco Bell'),
           ('Kentáki', 'Kentucky'), ('Córbin', 'Corbin'), ('Jarland Sánders', 'Harland Sanders'), ('Sánders', 'Sanders'),
           ('gravi', 'gravy'), ('Scot Mezvínski', 'Scott Mezvinsky'), ('Lúivil', 'Louisville'), ('Sóssi', 'Saucy'),
           ('Yam Brands', 'Yum! Brands'), ('Yam Chaina', 'Yum China'), ('Kei Cófi', 'K Coffee'), ('Dóminos', "Domino's"),
           ('Coca Cola', 'Coca-Cola')]
NUMW = set('''cero un uno una dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete
dieciocho diecinueve veinte veintiun veintiuno veintidos veintitres veinticuatro veinticinco veintiseis veintisiete veintiocho
veintinueve treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento doscientos trescientos cuatrocientos
quinientos seiscientos setecientos ochocientos novecientos mil millones millon y punto por ciento'''.split())

def norm(t):
    t = unicodedata.normalize('NFKD', t.lower()); t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", t)

def align(script_text, words):
    """words: [(start, end, text)] de whisper. Devuelve [(start, end, texto_a_mostrar)] con el texto del guion
    (nombres reales en lugar de los alias) y cifras con dígitos donde el guion las escribe con letra."""
    for a, b in NOMBRES: script_text = script_text.replace(a, b)
    sw = script_text.split()
    stoks = []                                     # (idx palabra guion, token)
    for i, w in enumerate(sw):
        for t in norm(w): stoks.append((i, t))
    wtoks = []
    for j, (s, e, w) in enumerate(words):
        for t in norm(w): wtoks.append((j, t))
    sm = difflib.SequenceMatcher(None, [t for _, t in stoks], [t for _, t in wtoks], autojunk=False)
    disp = []                                      # elementos (s, e, texto)
    used_s = set()
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        sidx = sorted(set(stoks[k][0] for k in range(i1, i2)))
        widx = sorted(set(wtoks[k][0] for k in range(j1, j2)))
        if op == 'equal':
            for k in range(i1, i2):
                si = stoks[k][0]
                if si in used_s: continue
                used_s.add(si); wj = wtoks[j1 + (k - i1)][0]
                disp.append([words[wj][0], words[wj][1], sw[si]])
        elif op == 'replace' and sidx and widx and all(all(t in NUMW for t in norm(sw[si])) for si in sidx if si not in used_s):
            # el guion dice la cifra con letra; mostramos la de la narración (dígitos)
            for si in sidx: used_s.add(si)
            for wj in widx: disp.append([words[wj][0], words[wj][1], words[wj][2]])
        else:
            todo = [si for si in sidx if si not in used_s]
            if not todo: continue
            if widx: a, b = words[widx[0]][0], words[widx[-1]][1]
            else: a = b = None
            for n, si in enumerate(todo):
                used_s.add(si)
                if a is not None: disp.append([a + (b - a) * n / len(todo), a + (b - a) * (n + 1) / len(todo), sw[si]])
                else: disp.append([None, None, sw[si]])
    # rellenar tiempos faltantes por interpolación
    for i, d in enumerate(disp):
        if d[0] is None:
            p = next((disp[k][1] for k in range(i - 1, -1, -1) if disp[k][0] is not None), 0.0)
            nx = next((disp[k][0] for k in range(i + 1, len(disp)) if disp[k][0] is not None), p + .4)
            d[0], d[1] = p, max(p + .05, nx)
    disp.sort(key=lambda d: d[0])
    return [tuple(d) for d in disp]

def chunks(disp, maxw=6, maxc=40):
    out = []; cur = []
    for d in disp:
        cur.append(d)
        txt = ' '.join(x[2] for x in cur)
        if d[2][-1:] in '.?!:;' or len(cur) >= maxw or len(txt) >= maxc or (d[2][-1:] == ',' and len(cur) >= 3):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return [(c[0][0], c[-1][1], c) for c in out]

# ---------------- subtítulos cinéticos ----------------
_F = {}
def _font(size, key='sgb'):
    k = (key, size)
    if k not in _F: _F[k] = ImageFont.truetype(FONTS[key], size)
    return _F[k]
_SC = {}
def sub_tile(chunk, n, size=46):
    """Barra de subtítulo con las primeras n palabras del bloque; la última en rojo."""
    key = (id(chunk), n, size)
    if key in _SC: return _SC[key]
    words = [w for _, _, w in chunk]
    f = _font(size)
    d0 = ImageDraw.Draw(Image.new('RGBA', (4, 4)))
    sp = d0.textlength(' ', font=f)
    widths = [d0.textlength(w, font=f) for w in words]
    full = sum(widths) + sp * (len(words) - 1)
    pad = 34; bw = int(full + 2 * pad); bh = int(size * 1.55)
    im = Image.new('RGBA', (bw + 10, bh + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw, bh], 12, fill=(16, 4, 7, 220))
    d.rectangle([0, 0, 6, bh], fill=(255, 52, 72, 255))
    x = pad
    for i, (w, ww) in enumerate(zip(words, widths)):
        if i < n:
            col = (255, 52, 72, 255) if i == n - 1 else (255, 241, 224, 255)
            d.text((x, bh / 2), w, font=f, fill=col, anchor='lm')
        x += ww + sp
    arr = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
    _SC[key] = arr
    return arr

class Subs:
    """Capa de pantalla: subtítulo del bloque que se está narrando, palabra por palabra."""
    world = False
    def __init__(self, shot_t0, CH, y=1032):
        self.t0 = shot_t0; self.CH = CH; self.y = y
    def draw(self, fr, lt, dur):
        t = self.t0 + lt
        for a, b, ch in self.CH:
            if a - .05 <= t <= b + .35:
                n = sum(1 for s, _, _ in ch if s <= t + .02)
                if n == 0: return
                tile = sub_tile(ch, n)
                # la palabra nueva entra con un pequeño salto
                last = ch[n - 1][0]; p = min(1, max(0, (t - last) / .12))
                yy = self.y - tile.shape[0] / 2 + (1 - eob(p)) * 4
                blend(fr, tile, 960 - (tile.shape[1] - 10) / 2, yy, 1.0)
                return

# ---------------- transiciones ----------------
def tr_whip(fr, lt, col=(72, 52, 255)):
    """Barrido diagonal rojo que cruza la pantalla en 0.28 s."""
    p = lt / .28
    if p >= 1: return
    x = -900 + 3600 * ease(p)
    pts = np.int32([[x, 0], [x + 520, 0], [x + 520 - 600, H], [x - 600, H]])
    cv2.fillPoly(fr, [pts], col, cv2.LINE_AA)
    pts2 = np.int32([[x + 560, 0], [x + 620, 0], [x + 20, H], [x - 40, H]])
    cv2.fillPoly(fr, [pts2], (224, 241, 255), cv2.LINE_AA)

def tr_glitch(fr, lt):
    """Separación RGB + franjas desplazadas en 0.22 s."""
    if lt >= .22: return
    k = int((1 - lt / .22) * 28)
    b, g, r = cv2.split(fr)
    fr[:] = cv2.merge([np.roll(b, -k, 1), g, np.roll(r, k, 1)])
    rng = np.random.default_rng(int(lt * 1000))
    for _ in range(6):
        y = int(rng.integers(0, H - 40)); h = int(rng.integers(8, 40)); s = int(rng.integers(-80, 80))
        fr[y:y + h] = np.roll(fr[y:y + h], s, 1)

def tr_zoom(fr, lt):
    """Entrada con zoom rápido (1.18 → 1) y desenfoque de movimiento en 0.25 s."""
    if lt >= .25: return
    s = 1 + .18 * (1 - ease(lt / .25))
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
    z = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    k = max(1, int(18 * (1 - lt / .25)))
    z = cv2.blur(z, (k, 1))
    fr[:] = z

def tr_iris(fr, lt):
    """Círculo que se abre desde el centro (0.3 s)."""
    if lt >= .3: return
    r = int(1200 * ease(lt / .3))
    m = np.zeros((H, W), np.uint8); cv2.circle(m, (W // 2, H // 2), r, 255, -1, cv2.LINE_AA)
    fr[m == 0] = (7, 4, 10)
    cv2.circle(fr, (W // 2, H // 2), r, (72, 52, 255), 10, cv2.LINE_AA)

TRANS = [tr_whip, tr_glitch, tr_zoom, tr_iris]

# ---------------- números que cuentan ----------------
NUM_RE = re.compile(r'^([^\d]*?)(\d[\d,]*(?:\.\d+)?)(.*)$')
def roll_text(s, p):
    """'$23.9 MMD' con p∈[0,1] → el número interpolado desde 0, con el mismo formato."""
    m = NUM_RE.match(s)
    if not m: return s
    pre, num, post = m.groups()
    dec = len(num.split('.')[1]) if '.' in num else 0
    v = float(num.replace(',', '')) * ease(p)
    txt = f'{v:,.{dec}f}' if ',' in num else f'{v:.{dec}f}'
    return pre + txt + post

class Pulse:
    """Anillos que laten detrás de un punto (cx, cy en pantalla)."""
    world = False
    def __init__(self, cx, cy, col=(72, 52, 255), r0=120, t_in=.3):
        self.cx, self.cy, self.col, self.r0, self.t_in = cx, cy, col, r0, t_in
    def draw(self, fr, lt, dur):
        if lt < self.t_in: return
        for k in range(3):
            ph = ((lt - self.t_in) * .8 + k / 3) % 1
            r = int(self.r0 * (0.6 + 1.4 * ph)); a = (1 - ph) * .55
            ov = fr.copy(); cv2.circle(ov, (self.cx, self.cy), r, self.col, 4, cv2.LINE_AA)
            cv2.addWeighted(ov, a, fr, 1 - a, 0, dst=fr)

# ---------------- subtítulos desde la transcripción (con correcciones de nombres y errores) ----------------
FIX = [('QFC', 'KFC'), ('Racing', "Raising"), ('Canes', "Cane's"), ('Wings', 'Wingstop'), ('Top', ''), ('Wingshot', 'Wingstop'),
       ('serrenta', 'se renta'), ('Alze,', 'Alsea,'), ('Alze', 'Alsea'), ('Jam', 'Yum'), ('Chana,', 'China,'), ('Poppies?', '¿Popeyes?'),
       ('Mesvinsky,', 'Mezvinsky,'), ('Lubil,', 'Louisville,'), ('Sosy,', 'Saucy,'), ('ópera', 'opera'), ('Yarlan', 'Harland'),
       ('Tecnomic,', 'Technomic,'), ('grave', 'gravy'), ('grudo', 'engrudo'), ('Domino', "Domino's"), ('Scott', 'Scott'),
       ('Chick', 'Chick-fil-A'), ('-fil', ''), ('-A', ''), ('-A,', ','), ('-A.', '.'), ('Coca', 'Coca-Cola'), ('-Cola', ''),
       ('K', 'K'), ('-Coffee.', 'Coffee.'), ('$399', '399'), ('Sánders.', 'Sanders.'), ('vídeo?', 'video?')]
REPL_T = [  # (desde, hasta, texto correcto) para tramos que whisper oyó mal
    (26.27, 29.95, 'Y en el país donde nació, ya no lo quieren. Hoy te voy a contar cómo'),
    (108.7, 112.47, 'porque la gente dejara de comer pollo frito. Perdió justo'),
    (123.15, 126.39, 'Harland Sanders vendía pollo frito.'),
    (126.39, 127.27, 'Harland Sanders'),
    (134.45, 135.79, 'Sanders'),
    (553.9, 554.4, None),
]
def words_fixed(words):
    out = []
    for s, e, w in words:
        if any(a <= s < b for a, b, _ in REPL_T): continue
        for a_, b_ in FIX:
            if w == a_ or (a_ in ('-fil', '-A', '-A,', '-A.', '-Cola', 'Top') and w == a_):
                w = b_; break
        w = w.replace('QFC', 'KFC').replace('Racing', 'Raising').replace('Wingshot', 'Wingstop').replace('Pópais', 'Popeyes').replace('Poppies', 'Popeyes')
        if w: out.append((s, e, w))
    for a, b, txt in REPL_T:
        if not txt: continue
        ws = txt.split()
        for i, w in enumerate(ws): out.append((a + (b - a) * i / len(ws), a + (b - a) * (i + 1) / len(ws), w))
    out.sort(key=lambda x: x[0])
    # unir "Chick" + "-fil" + "-A" ya convertidos; quitar duplicados vacíos
    res = []
    for s, e, w in out:
        if res and w in ("Cane's", "Cane's,", "Cane's.") and res[-1][2] == 'Raising': res[-1] = (res[-1][0], e, "Raising " + w); continue
        if res and w == 'Wingstop' and res[-1][2] == 'Wingstop': continue
        if res and w.strip('.,') == 'mil' and re.search(r'\d,\d{3}$', res[-1][2]): res[-1] = (res[-1][0], e, res[-1][2] + ',000' + w[3:]); continue
        if res and res[-1][2] == 'al' and w.startswith('sea'): res[-1] = (res[-1][0], e, 'Alsea' + w[3:]); continue
        if res and w in (',', '.', '?', ':'): res[-1] = (res[-1][0], e, res[-1][2] + w); continue
        m = re.match(r'^([.,])(\d+)(.*)$', w)
        if res and m and re.search(r'\d$', res[-1][2]):
            sep = ',' if re.match(r'^\d{3}(\D|$)', m.group(2) + m.group(3)) else '.'
            res[-1] = (res[-1][0], e, res[-1][2] + sep + m.group(2) + m.group(3)); continue
        res.append((s, e, w))
    return res

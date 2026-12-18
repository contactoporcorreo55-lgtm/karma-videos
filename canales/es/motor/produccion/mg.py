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

# ================= motion graphics estilo "gancho" (referencia del canal alemán, con identidad roja) =================
from engine import Fn as _Fn, WW, WH
import math as _m

class Rays:
    """Rayos de luz que giran detrás de un objeto (coordenadas del mundo 1920x1080, se escalan x1.1)."""
    world = True
    def __init__(self, cx, cy, t_in=.2, col=(90, 70, 255), n=18, amt=.42, r=1100, speed=7):
        self.cx, self.cy, self.t_in, self.col, self.n, self.amt, self.r, self.speed = cx * 1.1, cy * 1.1, t_in, col, n, amt, r, speed
    def draw(self, img, lt, dur):
        if lt < self.t_in: return
        a = ease((lt - self.t_in) / .5) * self.amt
        q = 4; h, w = img.shape[0] // q, img.shape[1] // q
        buf = np.zeros((h, w, 3), np.uint8)
        cx, cy = self.cx / q, self.cy / q; ang0 = _m.radians(lt * self.speed)
        for i in range(self.n):
            t = ang0 + 2 * _m.pi * i / self.n; dt = _m.pi / self.n * .38
            p = np.float32([[cx, cy], [cx + _m.cos(t - dt) * self.r / q, cy + _m.sin(t - dt) * self.r / q], [cx + _m.cos(t + dt) * self.r / q, cy + _m.sin(t + dt) * self.r / q]])
            cv2.fillConvexPoly(buf, p.astype(np.int32), self.col, cv2.LINE_AA)
        # caída radial: más fuerte cerca del centro
        yy, xx = np.ogrid[:h, :w]; d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / (self.r / q)
        fall = np.clip(1 - d, 0, 1).astype(np.float32) ** 1.6
        buf = (buf.astype(np.float32) * fall[..., None]).astype(np.uint8)
        buf = cv2.GaussianBlur(buf, (0, 0), 2.2)
        big = cv2.resize(buf, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_LINEAR)
        cv2.addWeighted(img, 1.0, big, a, 0, dst=img)

class HandCircle:
    """Círculo rojo dibujado a mano alrededor de un dato (coordenadas del mundo 1920x1080)."""
    world = True
    def __init__(self, cx, cy, rx, ry, t_in=1.2, dur=.5, col=(72, 52, 255), th=7, seed=0):
        self.__dict__.update(locals())
        r = np.random.default_rng(seed); self.wob = r.uniform(-1, 1, 4)
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        p = ease(min(1, (lt - self.t_in) / self.dur))
        tot = 2 * _m.pi * 1.08 * p; n = max(2, int(120 * p))
        a0 = -2.2
        ts = np.linspace(a0, a0 + tot, n)
        k = 1 + .05 * np.sin(ts * 2 + self.wob[0]) + .03 * np.sin(ts * 3 + self.wob[1]) + .04 * (ts - a0) / (2 * _m.pi)
        xs = (self.cx + np.cos(ts) * self.rx * k) * 1.1; ys = (self.cy + np.sin(ts) * self.ry * k + 6 * np.sin(ts + self.wob[2])) * 1.1
        pts = np.stack([xs, ys], 1) * 16
        cv2.polylines(img, [pts.astype(np.int32)], False, self.col, int(self.th * 1.1), cv2.LINE_AA, shift=4)

class FlyWord:
    """Palabra grande que entra volando desde un lado con desenfoque de movimiento (pantalla)."""
    world = False
    def __init__(self, txt, t_in=.35, y=380, side='left', size=118):
        self.txt, self.t_in, self.y, self.side = txt, t_in, y, side
        self.tile = text_tile(txt, 'anton', size, '#fff1e0', 2, glow=8, glowcol='#ff3448', shadow=8)
    def draw(self, fr, lt, d):
        if lt < self.t_in: return
        t = self.tile; w = t.shape[1]
        p = min(1, (lt - self.t_in) / .38); e = eob(p)
        x1 = 110 if self.side == 'left' else W - 110 - w
        x0 = -w - 80 if self.side == 'left' else W + 80
        x = x0 + (x1 - x0) * e
        v = abs((x1 - x0) * (eob(min(1, p + .08)) - e))                  # px por fotograma aprox.
        tt = t
        if v > 3 and p < 1:
            k = int(min(90, v * .9)) | 1; tt = cv2.blur(t, (k, 1))
        blend(fr, tt, x, self.y, ease(p * 3))

def exit_blur(fr, lt, d, t=.24):
    """Salida con zoom y desenfoque en los últimos t segundos del plano."""
    r = d - lt
    if r > t or r < 0: return
    q = 1 - r / t
    s = 1 + .14 * ease(q)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
    z = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    k = int(2 + 26 * q) | 1
    z = cv2.GaussianBlur(z, (k, k), 0)
    cv2.addWeighted(z, 1, np.zeros_like(z), 0, -40 * q, dst=fr)

_FOG = []
def _fog_tex():
    if not _FOG:
        rng = np.random.default_rng(5); acc = np.zeros((270, 480 * 2), np.float32)
        for oc, amp in ((8, 1), (16, .5), (32, .25), (64, .12)):
            nz = rng.random((270 // oc + 2, 960 // oc + 2)).astype(np.float32)
            acc += cv2.resize(nz, (960, 270), interpolation=cv2.INTER_CUBIC) * amp
        acc = (acc - acc.min()) / (acc.max() - acc.min())
        _FOG.append(cv2.GaussianBlur(acc, (0, 0), 6))
    return _FOG[0]

def tr_fog(fr, lt):
    """Humo que cubre el corte y se disipa (0.55 s)."""
    if lt >= .55: return
    a = 1 - ease(lt / .55)
    tex = _fog_tex(); off = int(lt * 260)
    m = tex[:, off:off + 480]
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
    m = np.clip((m * 1.5 - .1) * a * 1.25, 0, 1)
    fog = np.full_like(fr, (58, 52, 60))
    m3 = cv2.merge([m, m, m])
    fr[:] = (fr.astype(np.float32) * (1 - m3) + fog.astype(np.float32) * m3).astype(np.uint8)

class PinPulse:
    world = True
    def __init__(self, x, y, t_in=.6, col=(46, 203, 255)):
        self.x, self.y, self.t_in, self.col = x * 1.1, y * 1.1, t_in, col
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        for k in range(2):
            ph = ((lt - self.t_in) * .9 + k / 2) % 1
            r = 40 + 80 * ph
            ov = img.copy(); cv2.circle(ov, (int(self.x * 16), int(self.y * 16)), int(r * 16), self.col, 3, cv2.LINE_AA, shift=4)
            cv2.addWeighted(ov, (1 - ph) * .7, img, 1 - (1 - ph) * .7, 0, dst=img)

class Route:
    """Ruta punteada que se dibuja entre puntos (mundo 1920x1080)."""
    world = True
    def __init__(self, pts, t_in=1.0, dur=1.2, col=(72, 52, 255)):
        self.pts, self.t_in, self.dur, self.col = pts, t_in, dur, col
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        segs = len(self.pts) - 1
        for i in range(segs):
            p = min(1, max(0, (lt - self.t_in - i * self.dur / segs) / (self.dur / segs)))
            if p <= 0: continue
            (x0, y0), (x1, y1) = self.pts[i], self.pts[i + 1]
            mx, my = (x0 + x1) / 2, min(y0, y1) - abs(x1 - x0) * .25
            ts = np.linspace(0, ease(p), max(2, int(80 * p)))
            xs = (1 - ts) ** 2 * x0 + 2 * (1 - ts) * ts * mx + ts ** 2 * x1; ys = (1 - ts) ** 2 * y0 + 2 * (1 - ts) * ts * my + ts ** 2 * y1
            P = (np.stack([xs, ys], 1) * 1.1 * 16).astype(np.int32)
            for j in range(0, len(P) - 1, 4): cv2.line(img, tuple(P[j]), tuple(P[min(j + 2, len(P) - 1)]), self.col, 5, cv2.LINE_AA, shift=4)
            cv2.circle(img, tuple(P[-1]), 7 * 16, (224, 241, 255), -1, cv2.LINE_AA, shift=4)

TRANS2 = [tr_whip, tr_fog, tr_zoom, tr_glitch, tr_fog, tr_zoom, tr_whip, tr_fog]


def punch_fx(fr, lt, bounds, dur=.13):
    """Golpe de zoom + destello en cada corte interno (punch-in) de los primeros minutos."""
    for b in bounds:
        dt = lt - b
        if 0 <= dt < dur:
            q = 1 - dt / dur
            M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + .05 * q)
            z = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
            cv2.addWeighted(z, 1, np.full_like(z, 255), .18 * q, 0, dst=fr)
            return

class brand_bug:
    """Marca fija del canal: flecha Tocó + YA LES TOCÓ, abajo a la derecha (fija, para no pesar en el overlay)."""
    world = False
    def __init__(self):
        from engine import svg_layer
        from ylt import arrow_mascot
        import cv2 as _c
        m = svg_layer(arrow_mascot(860, 760, 1.0, 'smug'))['img']
        h = 46; m = _c.resize(m, (int(m.shape[1] * h / m.shape[0]), h), interpolation=_c.INTER_AREA)
        t = text_tile('YA LES TOCÓ', 'sgb', 26, '#fff1e0', 3)
        w = m.shape[1] + 10 + t.shape[1]; hh = max(h, t.shape[0])
        tile = np.zeros((hh + 20, w + 36, 4), np.uint8)
        cv2.rectangle(tile, (0, 0), (tile.shape[1] - 1, tile.shape[0] - 1), (12, 8, 22, 150), -1)
        blend(tile, m, 16, 10); blend(tile, t, m.shape[1] + 26, 10 + (h - t.shape[0]) / 2)
        tile[..., 3] = (tile[..., 3] * .82).astype(np.uint8)
        self.tile = tile; self.x = W - 40 - tile.shape[1]; self.y = H - 34 - tile.shape[0]
    def draw(self, fr, lt, d): blend(fr, self.tile, self.x, self.y)

# ================= v3: recursos tomados de la referencia "Prime" (canal alemán), con identidad roja =================
class RealFrame:
    """Marco de marca sobre el material real: línea fina crema + esquinas rojas (fijo, ligero en el overlay)."""
    world = False
    _t = None
    def __init__(self):
        if RealFrame._t is None:
            t = np.zeros((H, W, 4), np.uint8); m = 22; L_ = 70
            cv2.rectangle(t, (m, m), (W - m, H - m), (224, 241, 255, 90), 2, cv2.LINE_AA)
            for (x, y, dx, dy) in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
                cv2.line(t, (x, y), (x + dx * L_, y), (72, 52, 255, 255), 6, cv2.LINE_AA)
                cv2.line(t, (x, y), (x, y + dy * L_), (72, 52, 255, 255), 6, cv2.LINE_AA)
            # viñeta suave en los bordes para que el material se sienta "dentro" del canal
            yy, xx = np.ogrid[:H, :W]; d = np.maximum(np.abs(xx - W / 2) / (W / 2), np.abs(yy - H / 2) / (H / 2))
            v = np.clip((d - .82) / .18, 0, 1) ** 2 * 120
            t[..., 3] = np.maximum(t[..., 3], v.astype(np.uint8))
            RealFrame._t = t
        self.tile = RealFrame._t
    def draw(self, fr, lt, d): blend(fr, self.tile, 0, 0, min(1, lt / .2))

CHIP_COLS = [(72, 52, 255), (166, 181, 28), (46, 203, 255)]
class Chip:
    """Etiqueta de sección arriba a la izquierda (o derecha): cambia en cada plano y dice de qué se habla."""
    world = False
    def __init__(self, txt, side='l', t_in=.15, k=0):
        self.txt, self.side, self.t_in = txt.upper(), side, t_in
        col = CHIP_COLS[k % 3]
        t = text_tile(self.txt, 'mono', 32, '#fff1e0', 2)
        tile = np.zeros((t.shape[0] + 22, t.shape[1] + 32, 4), np.uint8)
        cv2.rectangle(tile, (0, 0), (tile.shape[1] - 1, tile.shape[0] - 1), (12, 8, 22, 200), -1)
        cv2.rectangle(tile, (0, 0), (tile.shape[1] - 1, tile.shape[0] - 1), col + (255,), 3)
        blend(tile, t, 16, 11); self.tile = tile
        self.x = 44 if side == 'l' else W - 44 - tile.shape[1]; self.y = 40
    def draw(self, fr, lt, d):
        if lt < self.t_in: return
        p = min(1, (lt - self.t_in) / .22); w = self.tile.shape[1]; cw = int(w * ease(p))
        if cw > 2: blend(fr, self.tile[:, :cw], self.x, self.y)

class EchoWords:
    """La misma palabra repetida en stickers que aparecen alrededor del personaje (énfasis)."""
    world = False
    def __init__(self, txt, t_in=.6, n=3):
        self.t_in = t_in
        cols = ['#FF3448', '#FFCB2E', '#FFF1E0']; self.items = []
        pos = [(1590, 520), (380, 800), (1560, 250), (330, 560)]
        for i in range(n):
            t = text_tile(txt.upper(), 'anton', 64, '#141414' if i else '#fff1e0', 1)
            bg = np.zeros((t.shape[0] + 20, t.shape[1] + 30, 4), np.uint8); c = hexrgb(cols[i % 3])[::-1]
            bg[...] = c + (255,); blend(bg, t, 15, 10); self.items.append((bg, pos[i]))
    def draw(self, fr, lt, d):
        for i, (bg, (x, y)) in enumerate(self.items):
            ti = self.t_in + .35 * i
            if lt < ti: continue
            s = .6 + .4 * eob(min(1, (lt - ti) / .3))
            blend(fr, bg, x - bg.shape[1] * s / 2, y - bg.shape[0] * s / 2, 1.0, s)

def tr_sweep(fr, lt, dur=.38):
    """Barrido de luz: una línea diagonal brillante cruza la pantalla y revela el plano nuevo."""
    if lt >= dur: return
    p = ease(lt / dur); x = int(-400 + (W + 800) * p)
    m = np.zeros((H, W), np.uint8)
    pts = np.int32([[x - 160, 0], [W + 200, 0], [W + 200, H], [x - 420, H]])
    cv2.fillPoly(m, [pts], 255)                       # lo que aún no se revela
    dark = cv2.addWeighted(fr, 0.15, np.zeros_like(fr), 0, 0)
    fr[m > 0] = dark[m > 0]
    line = np.zeros_like(fr); cv2.line(line, (x - 160, 0), (x - 420, H), (110, 120, 255), 14, cv2.LINE_AA)
    line = cv2.GaussianBlur(line, (0, 0), 6); cv2.add(fr, line, dst=fr)
    cv2.line(fr, (x - 160, 0), (x - 420, H), (224, 241, 255), 4, cv2.LINE_AA)

def tr_slice(fr, lt, dur=.3):
    """Corte en franjas horizontales que se deslizan (glitch de rebanadas)."""
    if lt >= dur: return
    q = 1 - lt / dur; r = np.random.default_rng(int(lt * 1000))
    n = 7; h = H // n
    for i in range(n):
        dx = int((r.random() - .5) * 2 * 260 * q)
        fr[i * h:(i + 1) * h] = np.roll(fr[i * h:(i + 1) * h], dx, axis=1)
    if q > .5: fr[:] = cv2.addWeighted(fr, 1, np.zeros_like(fr), 0, -60 * q)

TRANS3 = [tr_sweep, tr_zoom, tr_slice, tr_whip, tr_fog, tr_glitch, tr_sweep, tr_zoom, tr_slice, tr_fog]

class LightStreak:
    """Destello diagonal que cruza la toma real al entrar (va en el archivo de textos, con transparencia)."""
    world = False
    _t = None
    def __init__(self, dur=.42):
        self.dur = dur
        if LightStreak._t is None:
            w, h = 900, H
            t = np.zeros((h, w, 4), np.uint8)
            ms = []
            for wid, sg in ((170, 60), (50, 18), (12, 3)):
                m = np.zeros((h, w), np.uint8); cv2.line(m, (w // 2 + 180, 0), (w // 2 - 180, h), 255, wid, cv2.LINE_AA)
                ms.append(cv2.GaussianBlur(m, (0, 0), sg).astype(np.float32) / 255)
            glow = np.clip(ms[0] * 1.6, 0, 1) * .55 + ms[1] * .6; core = np.clip(ms[2] * 1.4, 0, 1)
            al = np.clip(glow + core, 0, 1)
            c = (np.array((72, 52, 255), np.float32)[None, None] * glow[..., None] + np.array((236, 246, 255), np.float32)[None, None] * core[..., None]) / np.maximum(al[..., None], 1e-3)
            t[..., :3] = np.clip(c, 0, 255).astype(np.uint8); t[..., 3] = (al * 255).astype(np.uint8)
            LightStreak._t = t
    def draw(self, fr, lt, d):
        if lt >= self.dur: return
        p = ease(lt / self.dur); x = -900 + (W + 900) * p
        blend(fr, LightStreak._t, x, 0, 1 - max(0, (p - .8) / .2))

# Branding + anti-encimado para Se Lo Buscaron (se aplica al final de build()).
#  - Sello del canal fijo arriba a la izquierda (lupa + SE LO BUSCARON).
#  - Capítulos: tarjeta de entrada ultravioleta + etiqueta fija abajo a la izquierda.
#  - Anti-encimado: stickers, palabras de impacto y cifras se reubican o se quitan si tapan contenido.
import math
import numpy as np, cv2
from engine import W, H, blend, ease, eob, text_tile, Layer, svg_layer
from estilo3 import rsvg3
from slb import lupe
import mg, dinamica as DN

UV = (255, 70, 166)       # BGR de #a646ff
AMB = (48, 184, 255)      # BGR de #ffb830

def _scr(body):
    lay = svg_layer(body)
    img = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    return img, lay['x'] / 1.1, lay['y'] / 1.1

# ------------------------------------------------------------------ sello fijo del canal
_BUG = {}
BUG_POS = 'tl'
def bug_tile():
    if BUG_POS not in _BUG:
        ox, oy = (0, 0) if BUG_POS == 'tl' else (1920 - 400, 1080 - 104)
        body = (f'<g transform="translate({ox},{oy})"><g transform="translate(70,62) scale(.34)">{lupe(0, 0, 1, "smug", ang=-14)}</g>'
                '<rect x="104" y="30" width="268" height="54" rx="27" fill="#120a24" fill-opacity=".72" stroke="#a646ff" stroke-width="3"/>'
                '<text x="238" y="68" text-anchor="middle" font-family="SLB Display" font-size="34" letter-spacing="3" fill="#ffffff">SE LO BUSCARON</text></g>')
        _BUG[BUG_POS] = _scr(body)
    return _BUG[BUG_POS]
BUG_RECT = (20, 10, 360, 95)
def bug_rect(): return BUG_RECT if BUG_POS == 'tl' else (1920 - 380, 1080 - 94, 1900, 1070)

class BrandBug:
    world = False
    def __init__(self, first=False): self.first = first; self.tile = None
    def draw(self, fr, lt, d):
        im, x, y = bug_tile()
        a = .92 if not self.first else min(.92, lt / .5)
        blend(fr, im, x, y, a)

# ------------------------------------------------------------------ capítulos
CAPS = [('Todo empezó en dos mil diecisiete', 'LA RECETA'), ('Pero la verdadera genialidad', 'EL CONTRATO'),
        ('Durante un tiempo, a nadie le importó', 'LA FIEBRE'), ('Y mientras la máquina aceleraba', 'LO QUE NO VENÍA EN LA CAJA'),
        ('Volvamos a las cifras del principio', 'EL DINERO'), ('Y eso no es todo', 'LAS MULTAS'),
        ('Las galletas ya no alcanzaban', 'LAS SODAS'), ('En la colonia Roma Norte', 'MÉXICO'),
        ('Mientras tanto, en Estados Unidos, la sacudida', 'LA SACUDIDA'), ('Ese es el karma de Crámbol', 'EL KARMA')]

_CT = {}
def tag_tile(n, title):
    k = (n, title)
    if k not in _CT:
        txt = f'{n} · {title}'; w = len(txt) * 15.5 + 70
        body = (f'<rect x="28" y="1002" width="{w:.0f}" height="46" rx="23" fill="#120a24" fill-opacity=".78" stroke="#a646ff" stroke-width="3"/>'
                f'<circle cx="52" cy="1025" r="9" fill="#ffb830"/>'
                f'<text x="{70 + (w-60)/2:.0f}" y="1034" text-anchor="middle" font-family="SLB UI" font-size="24" letter-spacing="3" fill="#ffffff">{txt}</text>')
        _CT[k] = _scr(body)
    return _CT[k]

class ChapterTag:
    world = False
    def __init__(self, n, title, t_in=0.0): self.n, self.title, self.t_in = n, title, t_in; self.tile = None
    def rect(self):
        im, x, y = tag_tile(self.n, self.title); return (x, y, x + im.shape[1], y + im.shape[0])
    def draw(self, fr, lt, d):
        if lt < self.t_in: return
        im, x, y = tag_tile(self.n, self.title)
        a = .95 if self.t_in == 0 else min(.95, (lt - self.t_in) / .3)
        blend(fr, im, x, y, a)

class ChapterCard:
    """Entrada de capítulo: franja ultravioleta que barre la pantalla con número y título."""
    world = False
    DUR = 1.55
    def __init__(self, n, title):
        self.n, self.title = n, title; self.tile = None; self.t_in = 0.0
        self.big = text_tile(title, 'anton', 120 if len(title) < 16 else 92, '#ffffff', 3, shadow=8)
        self.small = text_tile(f'CAPÍTULO {n}', 'mont', 34, '#ffb830', 8)
        self.lu = _scr(f'<g transform="translate(400,540) scale(.62)">{lupe(0, 0, 1, "smug", ang=-14)}</g>')
    def draw(self, fr, lt, d):
        if lt > self.DUR: return
        if lt < .32: p = ease(lt / .32); off = (1 - p) * W
        elif lt > self.DUR - .3: p = ease((lt - (self.DUR - .3)) / .3); off = -p * W
        else: off = 0
        y0, y1 = 360, 720; x0 = int(off)
        xa, xb = max(0, x0), min(W, x0 + W)
        if xb > xa:
            ov = fr[y0:y1, xa:xb].astype(np.float32)
            ov = ov * .12 + np.array((60, 18, 40), np.float32) * .88
            fr[y0:y1, xa:xb] = ov.astype(np.uint8)
            cv2.rectangle(fr, (xa, y0), (xb, y0 + 8), UV, -1); cv2.rectangle(fr, (xa, y1 - 8), (xb, y1), UV, -1)
            # rayas diagonales de marca
            sub = fr[y0 + 8:y1 - 8]
            for k in range(0, 23):
                xs = x0 + k * 90
                if xs + 60 > xb or xs < xa: continue
                cv2.line(sub, (xs, sub.shape[0]), (xs + 60, 0), (82, 26, 58), 10, cv2.LINE_AA)
        im, lx, ly = self.lu
        blend(fr, im, lx + off, ly, 1)
        bw, bh = self.big.shape[1], self.big.shape[0]; sw = self.small.shape[1]
        tx = 560 + off
        q = min(1, max(0, (lt - .18) / .3))
        blend(fr, self.small, tx, 400 + (1 - q) * 20, q)
        blend(fr, self.big, tx, 452 + (1 - q) * 30, q)
        cv2.rectangle(fr, (int(tx), 452 + bh + 10), (int(tx + bw * ease(q)), 452 + bh + 18), AMB, -1)

# ------------------------------------------------------------------ anti-encimado
DECOR = ('Rays', 'Particles', 'Falling', 'Confetti', 'Tr', 'Sticker', 'Kinetic', 'NumBadge', 'BrandBug', 'ChapterTag', 'ChapterCard')

def content_mask(sh, plate_ref=None):
    """Máscara (1/8 de resolución, coordenadas de pantalla) de lo que se ve en el plano: objetos, textos, personajes."""
    keep = [L for L in sh.layers if type(L).__name__ not in DECOR]
    dur = sh.t1 - sh.t0
    world0 = sh.plate.copy()
    acc = np.zeros(world0.shape[:2], np.uint8)
    for lt in (min(dur * .55, dur - .05), max(0, dur - .05)):
        w = sh.plate.copy()
        for L in keep:
            try: L.draw(w, lt, dur)
            except Exception: pass
        diff = cv2.absdiff(w, world0).max(2)
        acc |= (diff > 22).astype(np.uint8)
    acc = cv2.dilate(acc, np.ones((25, 25), np.uint8))
    # mundo -> pantalla con los encuadres posibles (cámara del plano + reencuadres de hasta 1.35x)
    m = np.zeros((H // 8, W // 8), np.uint8)
    small = cv2.resize(acc, (acc.shape[1] // 8, acc.shape[0] // 8), interpolation=cv2.INTER_NEAREST)
    z0, z1, c0, c1 = sh.cam
    for z, c in ((z0, c0), (z1, c1), (1.12, (.5, .52))):
        Wd, Hd = small.shape[1], small.shape[0]
        sw = Wd / z; shh = sw * 9 / 16
        x0 = min(max(c[0] * Wd - sw / 2, 0), Wd - sw); y0 = min(max(c[1] * Hd - shh / 2, 0), Hd - shh)
        sx = (W // 8) / sw
        M = np.float32([[sx, 0, -x0 * sx], [0, sx, -y0 * sx]])
        m |= cv2.warpAffine(small, M, (W // 8, H // 8), flags=cv2.INTER_NEAREST)
    # capas de pantalla con imagen (etiquetas, globos, botones)
    for L in sh.screen:
        t = getattr(L, 'tile', None)
        if isinstance(L, Layer) and isinstance(t, dict):
            x, y = int(t['x'] // 8), int(t['y'] // 8); h, w_ = t['img'].shape[:2]
            m[max(0, y):y + h // 8 + 2, max(0, x):x + w_ // 8 + 2] = 1
    return m

def _over(m, x0, y0, x1, y1):
    a, b = max(0, int(x0 // 8)), min(m.shape[1], int(x1 // 8)); c, d = max(0, int(y0 // 8)), min(m.shape[0], int(y1 // 8))
    if b <= a or d <= c: return 1.0
    return float(m[c:d, a:b].mean())

STK_POS = [(1690, 255), (1690, 830), (235, 830), (235, 255), (1690, 540), (235, 540)]
def declutter(shots, protect=()):
    moved = dropped = kd = nd = 0
    for sh in shots:
        if not hasattr(sh, 'plate'): continue
        stk = [L for L in sh.screen if isinstance(L, (DN.Sticker, DN.Kinetic, DN.NumBadge))]
        if not stk: continue
        m = content_mask(sh)
        bx0, by0, bx1, by1 = bug_rect(); m[by0 // 8:by1 // 8 + 1, bx0 // 8:bx1 // 8 + 1] = 1
        for L in sh.screen:
            if isinstance(L, ChapterTag):
                x0, y0, x1, y1 = L.rect(); m[int(y0 // 8):int(y1 // 8) + 1, int(x0 // 8):int(x1 // 8) + 1] = 1
        rm = []
        for L in stk:
            if isinstance(L, DN.Sticker):
                R = 160
                best = min(STK_POS, key=lambda p: (_over(m, p[0] - R, p[1] - R, p[0] + R, p[1] + R), (p[0] - L.x) ** 2 + (p[1] - L.y) ** 2))
                if _over(m, best[0] - R, best[1] - R, best[0] + R, best[1] + R) > .06: rm.append(L); dropped += 1; continue
                if best != (L.x, L.y): moved += 1
                L.x, L.y = best
                m[(best[1] - R) // 8:(best[1] + R) // 8, (best[0] - R) // 8:(best[0] + R) // 8] = 1   # dos stickers no se enciman
            elif isinstance(L, DN.Kinetic):
                w, h = L.tile.shape[1], L.tile.shape[0]
                ok = None
                for y in (900, 190, 540):
                    if _over(m, 960 - w / 2 - 20, y - h / 2 - 10, 960 + w / 2 + 20, y + h / 2 + 10) < .03: ok = y; break
                if ok is None: rm.append(L); kd += 1
                else: L.y = ok
            else:
                if _over(m, L.x - 230, L.y - 90, L.x + 230, L.y + 90) > .03: rm.append(L); nd += 1
        sh.screen = [L for L in sh.screen if L not in rm]
    print('anti-encimado: stickers movidos', moved, 'quitados', dropped, '· palabras quitadas', kd, '· cifras quitadas', nd)

def brand(shots, starts):
    """starts: [(t, n, titulo)] inicio de cada capítulo."""
    cap = None; j = 0
    for i, sh in enumerate(shots):
        if not hasattr(sh, 'screen'): continue
        nm = getattr(sh, 'name', '')
        while j < len(starts) and starts[j][0] <= sh.t0 + .05:
            cap = starts[j]; j += 1
            if hasattr(sh, 'plate') and nm != 'cierre':
                sh.screen.append(ChapterCard(cap[1], cap[2]))
        if nm == 'cierre': continue
        sh.screen.append(BrandBug(first=(i == 0)))
        if cap is not None and nm not in ('suscribete',):
            sh.screen.append(ChapterTag(cap[1], cap[2], t_in=ChapterCard.DUR if abs(sh.t0 - cap[0]) < .06 else 0.0))

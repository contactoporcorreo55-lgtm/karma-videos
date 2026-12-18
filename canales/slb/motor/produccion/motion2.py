# Motion graphics v2 para Se Lo Buscaron (a partir del referente "Prime" del canal alemán, con nuestra identidad).
# Piezas: etiquetas de tema en esquinas, notas de cinta escritas a mano, corchetes de cámara, palabra-golpe con brillo,
# escenario con reflectores y tarjetas, rejilla neón con íconos que se tachan, líneas de "pensamiento", palabras-eco,
# y transiciones nuevas (rayo de luz diagonal, humo).
import math
import numpy as np, cv2
from engine import W, H, blend, ease, eob, text_tile, Layer, svg_layer, Shot, Fn
from estilo3 import LS, rsvg3
from paneles import panel_shot, carbon, pill
from slb import lupe
import mg

UV, AMB, MAG, AQUA = '#a646ff', '#ffb830', '#ff2d95', '#2ce5c3'

def scr(body, t_in=0.0, anim='pop', dur=.35):
    """Capa de pantalla (no se mueve con la cámara) a partir de SVG en coordenadas 1920x1080."""
    lay = svg_layer(body); lay['x'] = lay['x'] / 1.1; lay['y'] = lay['y'] / 1.1
    lay['img'] = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    L = Layer(lay, t_in, anim, dur, world=False); L.sfx = 'tag'; return L

# ------------------------------------------------------------------ etiquetas de tema (esquinas superiores)
def topic_tag(txt, side='l', col=UV, y=26):
    w = len(txt) * 15 + 44
    x = 26 if side == 'l' else 1920 - 26 - w
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="40" rx="6" fill="#0f0a1c" fill-opacity=".85" stroke="{col}" stroke-width="3"/>'
            f'<text x="{x + w/2}" y="{y + 28}" text-anchor="middle" font-family="SLB UI" font-size="21" letter-spacing="3" fill="#ffffff">{txt}</text></g>')

def tags(left='', right='', t=.25, colr=AQUA):
    out = []
    if left: out.append(scr(topic_tag(left, 'l'), t))
    if right: out.append(scr(topic_tag(right, 'r', colr), t + .35))
    return out

# ------------------------------------------------------------------ nota de cinta escrita a mano
def tape(txt, x, y, rot=-6, size=40, paper='#e9c98f', ink='#3a2414'):
    w = len(txt) * size * .5 + 60; h = size * 1.5
    zz = ''.join(f'L{x - w/2 + (k % 2) * 7:.0f},{y + h/2 - k * h / 6:.0f} ' for k in range(7))
    zr = ''.join(f'L{x + w/2 - (k % 2) * 7:.0f},{y - h/2 + k * h / 6:.0f} ' for k in range(7))
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x - w/2},{y - h/2} H{x + w/2} {zr} H{x - w/2} {zz} Z" fill="{paper}" opacity=".96"/>'
            f'<path d="M{x - w/2},{y - h/2 + 6} H{x + w/2}" stroke="#ffffff" stroke-opacity=".25" stroke-width="4"/>'
            f'<text x="{x}" y="{y + size * .34}" text-anchor="middle" font-family="SLB Mano" font-size="{size}" fill="{ink}">{txt}</text></g>')

# ------------------------------------------------------------------ corchetes tipo visor
def brackets(cx, cy, w, h, col='#f5eeff', L=46, sw=6):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    p = (f'M{x0},{y0+L} V{y0} H{x0+L} M{x1-L},{y0} H{x1} V{y0+L} M{x1},{y1-L} V{y1} H{x1-L} M{x0+L},{y1} H{x0} V{y1-L}')
    return f'<path d="{p}" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linecap="square"/>'

# ------------------------------------------------------------------ fondo de humo (oscuro, animado)
_SMOKE = {}
def smoke_bg():
    if 's' not in _SMOKE:
        rr = np.random.default_rng(3); base = carbon().astype(np.float32)
        hh, ww = base.shape[:2]; n = np.zeros((hh // 8, ww // 8), np.float32)
        for k in range(5):
            s = 2 ** k; m = rr.random((hh // 8 // s + 2, ww // 8 // s + 2)).astype(np.float32)
            n += cv2.resize(m, (ww // 8, hh // 8), interpolation=cv2.INTER_CUBIC) / (k + 1)
        n = cv2.GaussianBlur(cv2.resize(n, (ww, hh)), (0, 0), 25); n = (n - n.min()) / (n.max() - n.min())
        tint = np.array((60, 30, 45), np.float32)   # violeta oscuro (BGR)
        out = base + (n[..., None] ** 2) * tint * 1.4
        _SMOKE['s'] = np.clip(out, 0, 255).astype(np.uint8)
    return _SMOKE['s'].copy()

class Drift:
    """Niebla que se mueve lento por encima (capa de mundo)."""
    world = True
    def __init__(self, seed=0, amt=.22):
        rr = np.random.default_rng(seed); self.amt = amt
        m = rr.random((14, 24)).astype(np.float32); m = cv2.resize(m, (2112 + 600, 1188), interpolation=cv2.INTER_CUBIC)
        self.fog = cv2.GaussianBlur(m, (0, 0), 60)
        self.tile = None
    def draw(self, img, lt, d):
        x = int((lt * 40) % 600); f = self.fog[:, x:x + img.shape[1]][:img.shape[0]]
        if f.shape[1] < img.shape[1]: return
        a = (f[..., None] * self.amt * 255).astype(np.float32)
        img[:] = np.clip(img.astype(np.float32) + a * np.array((.9, .7, 1.0), np.float32), 0, 255).astype(np.uint8)

# ------------------------------------------------------------------ palabra-golpe (pantalla completa)
def slam(t0, t1, word, sub='', col='#ffe9c2', glowcol=AMB, size=230, tag_l='', tag_r=''):
    sh = Shot(t0, t1, smoke_bg(), [], cam=(1.0, 1.06, (.5, .5), (.5, .5)), name='golpe')
    sh.kind = 'panel'; sh.layers.append(Drift(int(t0) % 7))
    big = text_tile(word, 'anton', size, col, 4, glow=10, glowcol=glowcol)
    smt = text_tile(sub, 'mont', 34, '#e8dcff', 8) if sub else None
    pl = text_tile(word, 'anton', size, col, 4); rows = np.where(pl[..., 3].max(1) > 128)[0]; gb = (rows.max() if len(rows) else pl.shape[0]) - pl.shape[0] / 2
    def f(img, lt, d):
        p = min(1, lt / .22); s = 1.35 - .35 * eob(p) if p < 1 else 1.0
        im = big if abs(s - 1) < 1e-3 else cv2.resize(big, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR)
        jx = (6 * math.sin(lt * 80) * max(0, 1 - lt / .35))
        blend(img, im, 960 * 1.1 - im.shape[1] / 2 + jx, 520 * 1.1 - im.shape[0] / 2, min(1, p * 2))
        if smt is not None and lt > .35:
            q = min(1, (lt - .35) / .3)
            blend(img, smt, 960 * 1.1 - smt.shape[1] / 2, 520 * 1.1 + gb + 40 + (1 - q) * 20, q)
    fn = Fn(f); fn.sfx = 'slam'; sh.layers.append(fn)
    sh.screen += tags(tag_l, tag_r)
    return sh

# ------------------------------------------------------------------ escenario con reflectores
def spot_cone(x, top=0, w=520, h=1080, a=.22):
    return (f'<defs><linearGradient id="cg{x}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2a8" stop-opacity="{a}"/>'
            f'<stop offset="1" stop-color="#ffe2a8" stop-opacity="0"/></linearGradient></defs>'
            f'<path d="M{x-34},{top+30} L{x+34},{top+30} L{x+w/2},{top+h} L{x-w/2},{top+h}Z" fill="url(#cg{x})"/>'
            f'<rect x="{x-46}" y="{top+6}" width="92" height="30" rx="10" fill="#2a2338"/><ellipse cx="{x}" cy="{top+34}" rx="40" ry="8" fill="#fff4d6"/>')

def glow_title(txt, y=110, size=78, col='#ffe9c2', glow=AMB):
    return f'<text x="960" y="{y}" text-anchor="middle" font-family="SLB Display" font-size="{size}" letter-spacing="3" fill="{col}" style="filter:url(#glow2)">{txt}</text>'

def info_card(cx, cy, label, value, sub='', col=UV, w=380, h=240):
    vs = 92 if len(value) <= 7 else 66 if len(value) <= 11 else 50
    return (f'<g><rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16" fill="#110b20" fill-opacity=".9" stroke="{col}" stroke-width="5"/>'
            f'<text x="{cx}" y="{cy-h/2+44}" text-anchor="middle" font-family="SLB UI" font-size="24" letter-spacing="4" fill="{col}">{label}</text>'
            f'<text x="{cx}" y="{cy+vs*.38+6}" text-anchor="middle" font-family="SLB Display" font-size="{vs}" fill="#ffffff">{value}</text>'
            + (f'<text x="{cx}" y="{cy+h/2-20}" text-anchor="middle" font-family="SLB UI Semi" font-size="26" fill="#b9acd6">{sub}</text>' if sub else '') + '</g>')

def stage(t0, t1, title='', sub='', cards=(), expr='smug', items=(), tag_l='', tag_r='', mascot=True, cones=(560, 1360), name='escenario'):
    """Escenario oscuro con reflectores, título con brillo, Lupe al centro y tarjetas a los lados."""
    it = [(''.join(spot_cone(x) for x in cones), 0, 'fade')]
    if title: it.append((glow_title(title), .05, 'focus'))
    if sub: it.append((f'<text x="960" y="160" text-anchor="middle" font-family="SLB UI" font-size="24" letter-spacing="6" fill="#d9c9ff">{sub}</text>', .3, 'up'))
    if mascot: it.append((lupe(960, 760, 1.25, expr, ang=-10), .15, 'popbob'))
    for k, (cx, cy, lab, val, s2, col) in enumerate(cards):
        it.append((info_card(cx, cy, lab, val, s2, col), .45 + k * .35, 'pop'))
    it += list(items)
    sh = panel_shot(t0, t1, it, name=name, cam=(1.0, 1.05, (.5, .52), (.5, .5)))
    sh.layers.insert(0, mg.Rays(960, 760, t_in=.1, amt=.12, r=900))
    sh.screen += tags(tag_l, tag_r)
    return sh

# ------------------------------------------------------------------ rejilla neón en perspectiva
_GRIDN = {}
def neon_bg(col=(255, 60, 150)):
    k = col
    if k not in _GRIDN:
        Wd, Hd = 2112, 1188
        im = np.zeros((Hd, Wd, 3), np.uint8); im[:] = (40, 8, 22)
        hz = int(Hd * .42)
        lay = np.zeros_like(im)
        for i in range(-30, 31):
            x0 = Wd / 2 + i * 60; x1 = Wd / 2 + i * 600
            cv2.line(lay, (int(x0), hz), (int(x1), Hd), col, 3, cv2.LINE_AA)
        for j in range(1, 22):
            y = hz + (Hd - hz) * (j / 21) ** 1.9
            cv2.line(lay, (0, int(y)), (Wd, int(y)), col, 3, cv2.LINE_AA)
        for j in range(0, 14):
            y = int(hz * j / 13); cv2.line(lay, (0, y), (Wd, y), tuple(int(c * .45) for c in col), 2, cv2.LINE_AA)
        for i in range(0, 36):
            x = int(Wd * i / 35); cv2.line(lay, (x, 0), (x, hz), tuple(int(c * .45) for c in col), 2, cv2.LINE_AA)
        glow = cv2.GaussianBlur(lay, (0, 0), 6)
        im = cv2.add(im, cv2.add(lay, glow))
        vg = np.ones((Hd, Wd), np.float32); yy, xx = np.mgrid[0:Hd, 0:Wd]
        vg = 1 - .55 * (((xx - Wd / 2) / (Wd / 2)) ** 2 + ((yy - Hd / 2) / (Hd / 1.6)) ** 2)
        _GRIDN[k] = np.clip(im * np.clip(vg, .25, 1)[..., None], 0, 255).astype(np.uint8)
    return _GRIDN[k].copy()

def line_icon(kind, x, y, s=1, col='#ffffff'):
    st = f'stroke="{col}" stroke-width="{7/s:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    P = {'phone': '<rect x="-40" y="-70" width="80" height="140" rx="14"/><path d="M-12,52 H12"/>',
         'shoe': '<path d="M-80,30 L-80,-10 Q-40,-10 -20,-40 L10,-40 Q30,0 80,10 Q90,30 80,30Z M-80,30 H80"/>',
         'game': '<path d="M-80,10 Q-80,-40 -40,-40 H40 Q80,-40 80,10 Q80,40 55,40 Q40,40 30,20 H-30 Q-40,40 -55,40 Q-80,40 -80,10Z M-50,0 H-20 M-35,-15 V15"/><circle cx="35" cy="-5" r="6"/><circle cx="52" cy="10" r="6"/>',
         'bottle': '<path d="M-14,-80 H14 V-60 Q34,-40 34,-10 V70 Q34,80 24,80 H-24 Q-34,80 -34,70 V-10 Q-34,-40 -14,-60Z"/><path d="M-34,0 H34"/>',
         'cookie': '<circle r="70"/><circle cx="-25" cy="-20" r="7"/><circle cx="20" cy="-30" r="7"/><circle cx="25" cy="20" r="7"/><circle cx="-15" cy="30" r="7"/>',
         'money': '<rect x="-80" y="-45" width="160" height="90" rx="12"/><circle r="24"/>',
         'store': '<path d="M-80,-20 H80 V70 H-80Z M-90,-20 L-70,-70 H70 L90,-20 M-20,70 V20 H20 V70"/>',
         'law': '<path d="M0,-70 V60 M-60,-40 H60 M-60,-40 L-85,20 H-35Z M60,-40 L35,20 H85Z M-40,60 H40"/>',
         'chart': '<path d="M-80,70 H80 M-80,70 V-70 M-60,40 L-20,0 L10,20 L70,-50 M70,-50 H40 M70,-50 V-20"/>',
         'people': '<circle cx="-30" cy="-30" r="22"/><circle cx="30" cy="-30" r="22"/><path d="M-70,50 Q-30,-10 10,50 M-10,50 Q30,-10 70,50"/>',
         'clock': '<circle r="70"/><path d="M0,-40 V0 L30,20"/>', 'box': '<path d="M-80,-40 H80 V60 H-80Z M-80,-40 L-60,-70 H60 L80,-40"/>',
         'warning': '<path d="M0,-70 L75,60 H-75Z M0,-25 V15"/><circle cy="35" r="5"/>'}
    return f'<g transform="translate({x},{y}) scale({s})"><g {st}>{P.get(kind, P["box"])}</g></g>'

def cross(x, y, r=70, col=MAG):
    return f'<path d="M{x-r},{y-r} L{x+r},{y+r} M{x+r},{y-r} L{x-r},{y+r}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'

def neon(t0, t1, title='', icons=(), tag_l='', tag_r='', items=(), name='neon'):
    """icons: [(tipo, etiqueta, tachar(bool), t)] se acomodan centrados en fila."""
    it = []
    if title: it.append((f'<text x="960" y="130" text-anchor="middle" font-family="SLB Display" font-size="96" letter-spacing="3" fill="#ffffff" style="filter:url(#glow2)">{title}</text>', .05, 'focus'))
    n = len(icons); gap = 400 if n <= 3 else 330
    for k, (kind, lab, x_, t) in enumerate(icons):
        cx = 960 + (k - (n - 1) / 2) * gap
        it.append((line_icon(kind, cx, 540, 1.75) + f'<text x="{cx}" y="760" text-anchor="middle" font-family="SLB UI" font-size="{min(42, int(gap * .86 / max(1, len(lab) * .68)))}" letter-spacing="2" fill="#ffffff">{lab}</text>', t, 'pop'))
        if x_: it.append((cross(cx, 540, 120), t + .45, 'stamp'))
    it += list(items)
    sh = Shot(t0, t1, neon_bg(), [LS(s, t, a) for s, t, a in it], cam=(1.0, 1.05, (.5, .52), (.5, .5)), name=name)
    sh.kind = 'panel'; sh.screen += tags(tag_l, tag_r)
    return sh

# ------------------------------------------------------------------ líneas de pensamiento y palabras-eco
class ThinkLines:
    world = True
    def __init__(self, cx, cy, t_in=.2, n=14, r0=260, r1=700, seed=1, col=(150, 220, 255)):
        rr = np.random.default_rng(seed); self.cx, self.cy = cx * 1.1, cy * 1.1; self.t_in = t_in; self.col = col; self.tile = None
        self.segs = []
        for k in range(n):
            a = k / n * 2 * math.pi + rr.uniform(-.2, .2)
            pts = [(r0, a)]
            for j in range(3): pts.append((pts[-1][0] + rr.uniform(90, 170), pts[-1][1] + rr.uniform(-.35, .35)))
            self.segs.append([(self.cx + r * math.cos(b) * 1.1, self.cy + r * math.sin(b) * 1.1) for r, b in pts])
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        p = min(1, (lt - self.t_in) / .8)
        for pts in self.segs:
            m = p * (len(pts) - 1)
            for j in range(int(math.ceil(m))):
                a = pts[j]; b = pts[j + 1]; f = min(1, m - j)
                e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
                cv2.line(img, (int(a[0] * 16), int(a[1] * 16)), (int(e[0] * 16), int(e[1] * 16)), self.col, 3, cv2.LINE_AA, shift=4)
                cv2.circle(img, (int(e[0] * 16), int(e[1] * 16)), 5 * 16, self.col, -1, cv2.LINE_AA, shift=4)

def echo(word, pts, t0=.4, dt=.35, col=MAG):
    """La misma palabra aparece varias veces alrededor (énfasis)."""
    out = []
    for k, (x, y, r) in enumerate(pts):
        w = len(word) * 34 + 50
        out.append((f'<g transform="rotate({r} {x} {y})"><rect x="{x-w/2}" y="{y-38}" width="{w}" height="76" rx="8" fill="{col}"/>'
                    f'<text x="{x}" y="{y+22}" text-anchor="middle" font-family="SLB Display" font-size="60" fill="#ffffff">{word}</text></g>', t0 + k * dt, 'stamp'))
    return out

# ------------------------------------------------------------------ transiciones nuevas
def tr_slash(fr, lt, d=.34):
    """Rayo de luz ámbar que cruza en diagonal y destapa el plano nuevo."""
    if lt >= d: return
    p = ease(lt / d); x = int(-300 + p * (W + 600))
    mask = np.zeros(fr.shape[:2], np.uint8)
    pts = np.array([[x - 260, 0], [W + 400, 0], [W + 400, H], [x - 560, H]], np.int32)
    cv2.fillPoly(mask, [pts], 255)
    dark = (fr * .15).astype(np.uint8)
    fr[mask > 0] = dark[mask > 0]
    ov = fr.copy(); cv2.line(ov, (x - 260, -20), (x - 560, H + 20), (120, 210, 255), 22, cv2.LINE_AA)
    cv2.line(ov, (x - 260, -20), (x - 560, H + 20), (235, 250, 255), 7, cv2.LINE_AA)
    g = cv2.GaussianBlur(ov, (0, 0), 3); cv2.addWeighted(g, .55, ov, .45, 0, dst=fr)

def tr_smoke(fr, lt, d=.45):
    """Humo gris que se disipa."""
    if lt >= d: return
    q = 1 - ease(lt / d)
    if 'n' not in _SMOKE:
        rr = np.random.default_rng(9); m = rr.random((9, 16)).astype(np.float32)
        _SMOKE['n'] = cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 40)
    n = _SMOKE['n']; a = np.clip((n * 1.6 - (1 - q) * 1.4), 0, 1) * q
    fog = np.empty_like(fr); fog[:] = (96, 62, 92)
    fr[:] = (fr * (1 - a[..., None]) + fog * a[..., None]).astype(np.uint8)

def tr_bars_glitch(fr, lt, d=.3):
    """Franjas negras horizontales que cortan la imagen (glitch de cine)."""
    if lt >= d: return
    q = 1 - lt / d; rr = np.random.default_rng(int(lt * 100))
    for k in range(6):
        y = int(rr.uniform(0, H)); h = int(rr.uniform(20, 90) * q)
        fr[y:y + h] = (fr[y:y + h] * .1).astype(np.uint8)
        if k % 2: fr[y:y + h] = np.roll(fr[y:y + h], int(80 * q), axis=1)

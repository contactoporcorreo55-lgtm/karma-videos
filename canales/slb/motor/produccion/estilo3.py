# Estilo HUMANO 3.0 (día) para Se Lo Buscaron: escenas con personajes que actúan, diálogos, etiquetas,
# documentos, celulares y datos sobre fondo crema. Se apoya en engine.py (Shot, Layer, blend, cámara, subpíxel).
import sys, os, math, subprocess, hashlib, re
import numpy as np, cv2
from engine import *
import engine as _E
sys.path.insert(0, os.path.dirname(HERE))
from humano3 import person3, bust3, head
from cuartos import BGS3, GRAD, car_side, plant, sign_box
from post3 import day_post
from PIL import ImageFont
import mg

DEFS3 = DEFS + GRAD
CACHE3 = os.path.join(HERE, 'cache3'); os.makedirs(CACHE3, exist_ok=True)

def rsvg3(body, w, h, vb=None):
    vb = vb or f'0 0 {w} {h}'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}"><defs>{DEFS3}</defs>{body}</svg>'
    key = hashlib.md5(svg.encode()).hexdigest(); p = os.path.join(CACHE3, key + '.png')
    if not os.path.exists(p):
        r = subprocess.run(['rsvg-convert'], input=svg.encode(), capture_output=True, check=True); open(p, 'wb').write(r.stdout)
    return cv2.imread(p, cv2.IMREAD_UNCHANGED)

def layer3(body):
    """SVG (coords 1920x1080) -> capa del mundo recortada."""
    im = rsvg3(body, WW, WH, '0 0 1920 1080')
    a = im[..., 3]; ys, xs = np.nonzero(a > 2)
    if len(xs) == 0: return None
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    return {'img': np.ascontiguousarray(im[y0:y1, x0:x1]), 'x': int(x0), 'y': int(y0)}

_PL = {}
def plate3(name, blur=0):
    k = (name, blur)
    if k not in _PL:
        im = rsvg3(BGS3[name](), WW, WH, '0 0 1920 1080')[..., :3].copy()
        if blur: im = cv2.GaussianBlur(im, (0, 0), blur)
        _PL[k] = im
    return _PL[k]

_TX = {}
def crema():
    if 'c' not in _TX: _TX['c'] = cv2.resize(cv2.imread(os.path.join(HERE, '..', '..', 'texturas', 'fondo_crema.png')), (WW, WH), interpolation=cv2.INTER_CUBIC)
    return _TX['c'].copy()

# ------------------------------------------------------------------ actores
class Actor:
    """Personaje que actúa: parpadea, respira, cambia de gesto/pose (keys) y puede caminar.
    keys: [(t, {expr:…, arm_l:…, arm_r:…, view:…, look:(x,y)})]"""
    def __init__(self, x, y, s=1.9, t_in=0.0, keys=(), walk=None, enter=None, **kw):
        self.x, self.y, self.s, self.t_in, self.keys, self.walk, self.enter, self.kw = x, y, s, t_in, sorted(keys, key=lambda k: k[0]), walk, enter, kw
        self.cache = {}
        self.seed = (x * 7 + y) % 3.1
    def state(self, lt):
        st = dict(self.kw)
        for t, d in self.keys:
            if lt >= t: st.update(d)
        return st
    AUTO = [dict(arm_l='front'), dict(arm_r='point'), dict(arm_l='hips', arm_r='hips'), dict(arm_r='front'), dict(arm_l='down', arm_r='down'), dict(arm_l='cross', arm_r='cross')]
    LOOKS = [(.5, -.1), (-.4, .1), (0, -.3), (.3, .2), (-.5, -.2)]
    def changes(self, dur=60):
        """Tiempos de cambio de gesto (keys + actuación automática) para el rebote."""
        if not hasattr(self, '_ch'):
            ch = [t for t, _ in self.keys]
            if not self.walk:
                k = int(self.seed * 10) % 5; t = 1.5 + (self.seed % .7)
                while t < dur: ch.append(t); t += 1.6 + ((k + len(ch)) % 3) * .35
            self._ch = sorted(ch)
        return self._ch
    def state(self, lt):
        st = dict(self.kw)
        for t, d in self.keys:
            if lt >= t: st.update(d)
        if not self.walk and not getattr(self, 'noact', False):   # actuación automática: gesto y mirada nuevos cada ~2 s
            auto = [t for t in self.changes() if t not in [k for k, _ in self.keys] and t <= lt]
            if auto:
                n = len(auto) + int(self.seed * 10)
                g = dict(self.AUTO[n % len(self.AUTO)])
                if st.get('arm_r') in ('ear', 'hold', 'up', 'wave') or st.get('arm_l') in ('ear', 'hold', 'up'):   # no romper gestos con utilería
                    g = {}
                st.update(g); st['look'] = self.LOOKS[n % len(self.LOOKS)]
        return st
    def draw(self, img, lt, dur):
        if lt < self.t_in: return
        st = self.state(lt)
        blink = ((lt + self.seed) % 3.3) < .11
        x, phase = self.x, None
        if self.walk:
            (x0, x1, ta, tb) = self.walk
            p = min(1, max(0, (lt - ta) / max(.01, tb - ta))); x = x0 + (x1 - x0) * p
            if ta <= lt <= tb: phase = round(((lt - ta) * 2 * math.pi * 1.6) / (math.pi / 12)) * (math.pi / 12)
        key = tuple(sorted((k, str(v)) for k, v in st.items())) + (blink, phase)
        if key not in self.cache:
            s = self.s; w, h = int(400 * s), int(420 * s)
            body = person3(200 * s, 400 * s, s, blink=blink, phase=phase, **st)
            self.cache[key] = rsvg3(body, w, h)
            if len(self.cache) > 40: self.cache.pop(next(iter(self.cache)))
        t = self.cache[key]
        bob = 5.0 * math.sin(lt * 2.3 + self.seed) * self.s if phase is None else 0
        sway = 3.0 * math.sin(lt * 1.3 + self.seed * 2) * self.s if phase is None else 0
        sc = 1.0
        prev = [c for c in self.changes(dur + 5) if c <= lt]
        if prev and lt - prev[-1] < .22:   # rebote al cambiar de gesto (oculta el salto de pose)
            sc = 1 + .06 * math.sin(math.pi * (lt - prev[-1]) / .22)
        a = 1.0; dx = 0
        if self.enter:   # entra desde un lado
            pe = ease((lt - self.t_in) / .5); dx = (1 - pe) * self.enter; a = pe
        h, w = t.shape[:2]
        blend(img, t, (x + dx + sway) * 1.1 - 200 * self.s - w * (sc - 1) / 2, self.y * 1.1 - 400 * self.s + bob - h * (sc - 1), a, sc)

def P(x, s=1.9, y=960, **k): return Actor(x, y, s, **k)
PROTA = dict(top='#7b4dff', hair='cap')                # protagonista del canal: sudadera ultravioleta + gorra ámbar

class Bust:
    """Primer plano con gesto animado (keys) sobre fondo desenfocado."""
    def __init__(self, cx=960, cy=560, r=230, keys=(), **kw):
        self.cx, self.cy, self.r, self.keys, self.kw = cx, cy, r, sorted(keys, key=lambda k: k[0]), kw; self.cache = {}
    LOOKS = [(.5, -.2), (-.45, .1), (0, -.35), (.35, .25), (-.3, -.3), (0, 0)]
    def draw(self, img, lt, dur):
        st = dict(self.kw)
        for t, d in self.keys:
            if lt >= t: st.update(d)
        # actuación automática: la mirada cambia cada ~1.3 s; rebote al cambiar
        ch = [t for t, _ in self.keys] + [k * 1.3 + .9 for k in range(int(dur / 1.3) + 2)]
        n = int(max(0, lt - .9) / 1.3) + (1 if lt >= .9 else 0)
        if 'look' not in dict(self.keys[-1][1] if self.keys else {}) or lt > 1.5: st['look'] = self.LOOKS[n % len(self.LOOKS)] if n else st.get('look', (0, 0))
        blink = (lt % 3.1) < .11
        key = tuple(sorted((k, str(v)) for k, v in st.items())) + (blink,)
        if key not in self.cache:
            self.cache[key] = layer3(bust3(self.cx, self.cy, self.r, blink=blink, **st))
            if len(self.cache) > 30: self.cache.pop(next(iter(self.cache)))
        t = self.cache[key]; bob = 5 * math.sin(lt * 1.9); sway = 4 * math.sin(lt * 1.1)
        prev = [c for c in ch if c <= lt]; sc = 1.0
        if prev and lt - prev[-1] < .22: sc = 1 + .045 * math.sin(math.pi * (lt - prev[-1]) / .22)
        h, w = t['img'].shape[:2]
        blend(img, t['img'], t['x'] + sway - w * (sc - 1) / 2, t['y'] + bob - h * (sc - 1) * .5, 1, sc)

# ------------------------------------------------------------------ textos del estilo
_FUI = os.path.join(HERE, '..', '..', 'fuentes', 'Manrope-ExtraBold.ttf')
def _tw(txt, size):
    return ImageFont.truetype(_FUI, size).getlength(txt)

def dialog_svg(txt, tx, ty=110, size=34, tail_to=None):
    """Globo de diálogo del estilo: caja blanca redondeada, borde fino, texto oscuro, colita hacia quien habla."""
    w = _tw(txt, size) + 56; h = size * 1.85
    x = min(max(40, tx - w / 2), 1880 - w)
    o = f'<rect x="{x+4:.0f}" y="{ty+6:.0f}" width="{w:.0f}" height="{h:.0f}" rx="12" fill="#000" opacity=".12"/>'
    o += f'<rect x="{x:.0f}" y="{ty:.0f}" width="{w:.0f}" height="{h:.0f}" rx="12" fill="#ffffff" stroke="#2a2440" stroke-width="3"/>'
    if tail_to is not None:
        cx = min(max(x + 30, tail_to), x + w - 30)
        o += f'<path d="M{cx-14:.0f},{ty+h-2:.0f} L{cx:.0f},{ty+h+22:.0f} L{cx+14:.0f},{ty+h-2:.0f}Z" fill="#ffffff" stroke="#2a2440" stroke-width="3" stroke-linejoin="round"/><rect x="{cx-15:.0f}" y="{ty+h-6:.0f}" width="30" height="7" fill="#ffffff"/>'
    o += f'<text x="{x+w/2:.0f}" y="{ty+h*.66:.0f}" text-anchor="middle" font-family="SLB UI" font-size="{size}" fill="#1e1a2e">{txt}</text>'
    return o

def tag_svg(txt, hl='', y=40, size=26):
    """Etiqueta de lugar/tiempo: cajita índigo arriba al centro con barra ultravioleta; 'hl' en ámbar."""
    full = (txt + ' ' + hl).strip(); w = _tw(full, size) + 48 + len(full) * 2; h = size * 1.7; x = 960 - w / 2
    o = f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h:.0f}" rx="6" fill="#1e1238"/><rect x="{x:.0f}" y="{y+h-6:.0f}" width="{w:.0f}" height="6" rx="3" fill="#a646ff"/>'
    if hl:
        w1 = _tw(txt + ' ', size) + len(txt) * 2
        o += f'<text x="{x+24:.0f}" y="{y+h*.64:.0f}" font-family="SLB UI" font-size="{size}" letter-spacing="2" fill="#f5eeff">{txt}</text>'
        o += f'<text x="{x+24+w1:.0f}" y="{y+h*.64:.0f}" font-family="SLB UI" font-size="{size}" letter-spacing="2" fill="#ffb830">{hl}</text>'
    else:
        o += f'<text x="960" y="{y+h*.64:.0f}" text-anchor="middle" font-family="SLB UI" font-size="{size}" letter-spacing="2" fill="#f5eeff">{txt}</text>'
    return o

def SAY(txt, speaker_x, t=.2, t_out=None, size=34, y=110):
    """Diálogo en pantalla (capa de pantalla, entra con un pequeño salto)."""
    lay = layer3(dialog_svg(txt, speaker_x, y, size, tail_to=speaker_x))
    lay['x'] /= 1.1; lay['y'] /= 1.1; lay['img'] = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    return Layer(lay, t, 'pop', .3, world=False, t_out=t_out)

def TAG(txt, hl='', t=.15):
    lay = layer3(tag_svg(txt, hl))
    lay['x'] /= 1.1; lay['y'] /= 1.1; lay['img'] = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    return Layer(lay, t, 'fade', .3, world=False)

def LS(svg, t=0.0, anim='pop', dur=.35, t_out=None):
    return Layer(layer3(svg), t, anim, dur, t_out=t_out)

# ------------------------------------------------------------------ fábricas de planos
CAMS3 = [(1.0, 1.06, (.5, .55), (.5, .52)), (1.06, 1.0, (.48, .5), (.5, .52)), (1.03, 1.09, (.45, .55), (.5, .53)),
         (1.08, 1.03, (.55, .52), (.5, .54)), (1.0, 1.05, (.5, .5), (.53, .5))]
_ci3 = [0]
def cam3():
    _ci3[0] += 1; return CAMS3[_ci3[0] % len(CAMS3)]

def escena(t0, t1, bg, actors=(), over=(), screen=(), cam=None, name='', props=()):
    """Plano de personajes en un cuarto. props: SVG del mundo [(svg, t, anim)]."""
    lays = [LS(s, t, a) for s, t, a in props] + list(actors) + list(over)
    sh = Shot(t0, t1, plate3(bg), lays, screen=list(screen), cam=cam or cam3(), name=name)
    sh.postfn = day_post; sh.kind = 'escena3'; return sh

def primer_plano(t0, t1, bg, keys=(), screen=(), name='', cam=(1.0, 1.05, (.5, .5), (.5, .47)), **kw):
    sh = Shot(t0, t1, plate3(bg, blur=14), [Bust(960, 560, 235, keys=keys, **kw)], screen=list(screen), cam=cam, name=name)
    sh.postfn = day_post; sh.kind = 'primer_plano'; return sh

def sobre_hombro(t0, t1, bg, front, back, screen=(), name=''):
    """Toma sobre el hombro: cabeza de espaldas enorme y desenfocada en primer plano, el otro personaje al fondo."""
    sh = Shot(t0, t1, plate3(bg, blur=3), [front], screen=list(screen), cam=(1.04, 1.08, (.55, .5), (.56, .5)), name=name)
    fg = layer3(person3(330, 1500, 4.2, view='back', **back))
    if fg is not None:
        fg['img'] = cv2.GaussianBlur(fg['img'], (0, 0), 5)
        sh.layers.append(Layer(fg, 0, 'fade', .01))
    sh.postfn = day_post; sh.kind = 'sobre_hombro'; return sh

def inserto(t0, t1, items=(), screen=(), name='', cam=(1.0, 1.05, (.5, .5), (.5, .5))):
    """Inserción sobre fondo crema (documentos, celulares, datos)."""
    sh = Shot(t0, t1, crema(), [LS(s, t, a) for s, t, a in items], screen=list(screen), cam=cam, name=name)
    sh.postfn = lambda fr, i: day_post(fr, i, bloom=.12)
    sh.kind = 'inserto'; return sh

# ------------------------------------------------------------------ piezas de inserción
def doc_card(x, y, w, h, title, rows=(), total=None, rot=-2, head='#7b4dff'):
    o = f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x+8}" y="{y+12}" width="{w}" height="{h}" rx="12" fill="#000" opacity=".14"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#ffffff"/><rect x="{x}" y="{y}" width="{w}" height="80" rx="12" fill="{head}"/><rect x="{x}" y="{y+60}" width="{w}" height="20" fill="{head}"/>'
    o += f'<text x="{x+w/2}" y="{y+53}" text-anchor="middle" font-family="SLB UI" font-size="34" letter-spacing="3" fill="#ffffff">{title}</text>'
    for i, (a, b) in enumerate(rows):
        yy = y + 135 + i * 56
        o += f'<text x="{x+36}" y="{yy}" font-family="SLB UI Semi" font-size="26" fill="#6b6680">{a}</text><text x="{x+w-36}" y="{yy}" text-anchor="end" font-family="SLB UI" font-size="26" fill="#1e1a2e">{b}</text>'
    if total:
        yy = y + h - 60
        o += f'<line x1="{x+30}" y1="{yy-44}" x2="{x+w-30}" y2="{yy-44}" stroke="#d8d4e6" stroke-width="3"/><text x="{x+36}" y="{yy}" font-family="SLB UI" font-size="30" fill="#1e1a2e">{total[0]}</text><text x="{x+w-36}" y="{yy}" text-anchor="end" font-family="SLB Display" font-size="52" fill="#d61f7f">{total[1]}</text>'
    return o + '</g>'

def stamp3(txt, x, y, rot=-10, col='#d61f7f', size=78):
    w = _tw(txt, int(size * .8)) * 1.05 + 70
    return (f'<g transform="rotate({rot} {x} {y})" opacity=".92"><rect x="{x-w/2:.0f}" y="{y-size*.7:.0f}" width="{w:.0f}" height="{size*1.3:.0f}" rx="10" fill="none" stroke="{col}" stroke-width="8"/>'
            f'<text x="{x}" y="{y+size*.3:.0f}" text-anchor="middle" font-family="SLB Display" font-size="{size}" letter-spacing="3" fill="{col}">{txt}</text></g>')

def phone(x, y, s=1.0, screen=''):
    """Celular sostenido por una mano (bolita negra)."""
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-300" width="300" height="600" rx="40" fill="#1b1826"/>'
            f'<rect x="-136" y="-282" width="272" height="564" rx="30" fill="#ffffff"/><rect x="-40" y="-292" width="80" height="12" rx="6" fill="#1b1826"/>'
            f'{screen}<circle cx="120" cy="260" r="62" fill="#0c0a12"/></g>')

def app_listing(title, price, sub=''):
    """Pantalla genérica de app de autos (sin marca real)."""
    return (f'<rect x="-136" y="-282" width="272" height="70" fill="#7b4dff"/><text x="0" y="-236" text-anchor="middle" font-family="SLB UI" font-size="22" fill="#fff" letter-spacing="2">AUTOS</text>'
            + car_side(0, -60, .78, '#ff7a59') +
            f'<text x="-116" y="40" font-family="SLB UI" font-size="26" fill="#1e1a2e">{title}</text><text x="-116" y="84" font-family="SLB Display" font-size="44" fill="#7b4dff">{price}</text>'
            f'<text x="-116" y="120" font-family="SLB UI Semi" font-size="18" fill="#6b6680">{sub}</text>'
            f'<rect x="-116" y="170" width="232" height="56" rx="28" fill="#2ce5c3"/><text x="0" y="207" text-anchor="middle" font-family="SLB UI" font-size="24" fill="#0b2a26">COMPRAR</text>')

def big_number(x, y, txt, col='#7b4dff', size=200):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="SLB Display" font-size="{size}" fill="{col}">{txt}</text>'

def source_line(txt, y=1010):
    return f'<text x="960" y="{y}" text-anchor="middle" font-family="SLB Mono" font-size="22" letter-spacing="2" fill="#6b6680">{txt}</text>'

def scale_icon(cx=960, cy=560, tilt=-10, left='', right='', col='#7a6f3a'):
    """Balanza de línea (para comparaciones)."""
    a = math.radians(tilt); dx, dy = 300 * math.cos(a), 300 * math.sin(a)
    o = f'<g stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"><path d="M{cx},{cy-200} V{cy+260} M{cx-120},{cy+260} H{cx+120}"/>'
    o += f'<path d="M{cx-dx},{cy-200-dy} L{cx+dx},{cy-200+dy}"/></g>'
    for sx, lab in ((-1, left), (1, right)):
        px, py = cx + sx * dx, cy - 200 + sx * dy
        o += f'<path d="M{px},{py} L{px-80},{py+150} M{px},{py} L{px+80},{py+150}" stroke="{col}" stroke-width="4"/><path d="M{px-110},{py+150} Q{px},{py+200} {px+110},{py+150}Z" fill="{col}"/>'
        o += f'<text x="{px}" y="{py+250}" text-anchor="middle" font-family="SLB UI" font-size="34" fill="#1e1a2e">{lab}</text>'
    return o

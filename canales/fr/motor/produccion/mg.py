# Motion graphics de Ils l'ont cherché: texto cinético, contadores que corren, barridos de transición,
# anillos/ráfagas, líneas que se dibujan, arcos, partículas y destellos. Todas son capas de pantalla (o de mundo con world=True)
# con draw(img, lt, dur), compatibles con Shot.screen / Shot.layers del motor.
import re
from engine import *

def eout(a): a = max(0.0, min(1.0, a)); return 1 - (1 - a) ** 3
def _bgr(h): return tuple(int(v) for v in hexrgb(h)[::-1])
def _pt(v, world): return v * 1.1 if world else v

# ---------------- texto cinético (palabra por palabra)
class KText:
    """Palabras que entran una a una (sube + escala + fundido). hl: índices de palabras resaltadas (color y caja que barre detrás)."""
    def __init__(self, txt, y=540, size=170, col='#ffffff', t_in=.05, stagger=.09, font='anton', hl=(), hlcol=FRAMB, box=False,
                 maxw=1700, x=960, shadow=12, glow=0, world=False, style='up', underline=False, t_out=None):
        self.__dict__.update(locals()); self.world = world; self._lay = None
    def _layout(self):
        words = self.txt.split(' ')
        tiles = []
        for i, w in enumerate(words):
            c = self.col
            if i in self.hl and not self.box: c = self.hlcol
            tiles.append(text_tile(w, self.font, self.size, c, 2, glow=self.glow, glowcol=self.hlcol if i in self.hl else None, shadow=self.shadow, crop='x'))
        f_ = font(self.font, self.size); sp = ImageDraw.Draw(Image.new('L', (4, 4))).textlength(' ', font=f_) * .9 - 2 * (self.glow * 3 + 20 + self.shadow) * 0; lines = [[]]; wcur = 0
        for i, t in enumerate(tiles):
            if lines[-1] and wcur + t.shape[1] > self.maxw: lines.append([]); wcur = 0
            lines[-1].append(i); wcur += t.shape[1] + sp
        lh = max(t.shape[0] for t in tiles) * (.62 if self.shadow or self.glow else .8)
        pos = []
        y0 = self.y - lh * len(lines) / 2
        for li, ln in enumerate(lines):
            tw = sum(tiles[i].shape[1] for i in ln) + sp * (len(ln) - 1); x = self.x - tw / 2
            for i in ln:
                pos.append((i, x, y0 + li * lh)); x += tiles[i].shape[1] + sp
        pos.sort()
        self._lay = (tiles, [(p[1], p[2]) for p in pos])
    def draw(self, img, lt, dur):
        if lt < self.t_in: return
        if self._lay is None: self._layout()
        tiles, pos = self._lay; k = 1.1 if self.world else 1.0
        fade_out = 1.0
        if self.t_out is not None and lt > self.t_out: fade_out = 1 - ease((lt - self.t_out) / .25)
        for i, (t, (x, y)) in enumerate(zip(tiles, pos)):
            p = (lt - self.t_in - i * self.stagger) / .38
            if p <= 0: continue
            e = eob(p) if self.style == 'pop' else eout(p); a = ease(p * 1.6) * fade_out
            if self.box and i in self.hl:
                bw = int(t.shape[1] * eout((lt - self.t_in - i * self.stagger - .1) / .3));
                if bw > 0:
                    x0, y0 = int((x - 10) * k), int((y + t.shape[0] * .18) * k)
                    cv2.rectangle(img, (x0, y0), (x0 + int((bw + 20) * k), y0 + int(t.shape[0] * .66 * k)), _bgr(self.hlcol)[:3] + ((255,) if img.shape[2] == 4 else ()), -1)
            if self.style == 'up': dy = (1 - e) * self.size * .55; s = .9 + .1 * e
            elif self.style == 'pop': dy = 0; s = .4 + .6 * e
            else: dy = 0; s = 1.0
            dx = (1 - e) * -80 if self.style == 'left' else 0
            tt = t
            if abs(s - 1) > .01:
                tt = cv2.resize(t, (max(1, int(t.shape[1] * s)), max(1, int(t.shape[0] * s))), interpolation=cv2.INTER_LINEAR)
            if k != 1.0: tt = cv2.resize(tt, (max(1, int(tt.shape[1] * k)), max(1, int(tt.shape[0] * k))), interpolation=cv2.INTER_LINEAR)
            cx = (x + t.shape[1] / 2 + dx) * k; cy = (y + t.shape[0] / 2 + dy) * k
            blend(img, tt, cx - tt.shape[1] / 2, cy - tt.shape[0] / 2, a)
        if self.underline:
            last = len(tiles) - 1; x, y = pos[last]; t = tiles[last]
            p = eout((lt - self.t_in - last * self.stagger - .25) / .4)
            if p > 0:
                xs = int(pos[0][0] * k); xe = int((pos[0][0] + (x + t.shape[1] - pos[0][0]) * p) * k); yy = int((y + t.shape[0] * .95) * k)
                cv2.rectangle(img, (xs, yy), (xe, yy + int(12 * k)), _bgr(self.hlcol)[:3] + ((255,) if img.shape[2] == 4 else ()), -1)

# ---------------- contador que corre
_NUM = re.compile(r'(\d[\d\s ]*(?:,\d+)?)')
def _fmt(v, dec):
    s = f'{v:,.{dec}f}'.replace(',', ' ').replace('.', ',')
    return s
class Counter:
    """Hace correr la cifra de un texto ('6,15 Md€', '1 629', '+40 %') de 'frm' hasta su valor."""
    def __init__(self, txt, x=960, y=540, size=220, col=FRAMB, t_in=.15, dur=.9, frm=0.0, font='anton', glow=8, world=False, shadow=0):
        self.__dict__.update(locals())
        m = _NUM.search(txt)
        self.ok = bool(m)
        if m:
            num = m.group(1).replace(' ', '').replace(' ', ''); self.dec = len(num.split(',')[1]) if ',' in num else 0
            self.val = float(num.replace(',', '.')); self.pre = txt[:m.start()]; self.suf = txt[m.end():]
            if m.group(1)[-1:].isspace(): self.suf = ' ' + self.suf  # conserva el espacio antes de la unidad ('8 OCTOBRE', '178 M $')
    def text(self, lt):
        if not self.ok: return self.txt
        p = eout((lt - self.t_in) / self.dur)
        v = self.frm + (self.val - self.frm) * p
        if self.dec == 0 and 1800 <= self.val <= 2100 and float(self.frm) >= 1000: return self.pre + str(int(round(v))) + self.suf  # años: sin separador
        return self.pre + _fmt(v, self.dec) + self.suf
    def draw(self, img, lt, dur):
        if lt < self.t_in: return
        k = 1.1 if self.world else 1.0
        t = text_tile(self.text(lt), self.font, int(self.size * k), self.col, 2, glow=min(self.glow, 6), glowcol=self.col, shadow=self.shadow)
        a = ease((lt - self.t_in) / .2); pop = 1 + .12 * max(0, 1 - abs((lt - self.t_in - self.dur) / .12)) if lt - self.t_in < self.dur + .15 else 1
        if pop != 1: t = cv2.resize(t, None, fx=pop, fy=pop)
        blend(img, t, self.x * k - t.shape[1] / 2, self.y * k - t.shape[0] / 2, a)

# ---------------- anillos y ráfaga (impacto)
class Burst:
    def __init__(self, x, y, col=AZUL, t_in=.2, r=160, rays=12, world=False, dur=.6):
        self.__dict__.update(locals())
    def draw(self, img, lt, d):
        p = (lt - self.t_in) / self.dur
        if p <= 0 or p >= 1: return
        k = 1.1 if self.world else 1.0; c = _bgr(self.col)[:3] + ((255,) if img.shape[2] == 4 else ())
        cx, cy = int(self.x * k), int(self.y * k); e = eout(p); fade = 1 - p
        ov = img.copy()
        for j, rr in enumerate((self.r * e, self.r * .7 * eout(p * 1.3))):
            th = max(1, int(10 * fade * k))
            cv2.circle(ov, (cx, cy), int(rr * k), c, th, cv2.LINE_AA)
        for i in range(self.rays):
            a = 2 * math.pi * i / self.rays + .3
            r0 = self.r * (.55 + .5 * e) * k; r1 = r0 + 40 * fade * k
            cv2.line(ov, (int(cx + r0 * math.cos(a)), int(cy + r0 * math.sin(a))), (int(cx + r1 * math.cos(a)), int(cy + r1 * math.sin(a))), c, max(1, int(6 * k)), cv2.LINE_AA)
        cv2.addWeighted(ov, .85 * fade + .15, img, 1 - (.85 * fade + .15), 0, dst=img)

# ---------------- barrido de transición (dos bandas diagonales al empezar el plano)
class Wipe:
    def __init__(self, cols=(AZUL, FRAMB), dur=.45, direction=1):
        self.cols, self.dur, self.direction = cols, dur, direction
    def draw(self, img, lt, d):
        p = lt / self.dur
        if p >= 1: return
        e = eout(p)
        for j, col in enumerate(self.cols):
            off = -700 + (W + 1400) * min(1, e * (1.15 - .15 * j))
            x = off if self.direction > 0 else W - off
            w = 380 - j * 120
            pts = np.int32([[x - w, 0], [x + 260 - w, 0], [x + 260 - w - 420 + w * 0, H], [x - w - 420, H]]) if False else \
                  np.int32([[x, 0], [x + w, 0], [x + w - 420, H], [x - 420, H]])
            c = _bgr(col)[:3] + ((255,) if img.shape[2] == 4 else ())
            cv2.fillPoly(img, [pts], c, cv2.LINE_AA)

# ---------------- destello de luz que cruza (lens sweep)
class Sweep:
    def __init__(self, t_in=.1, dur=.7, col='#dce6ff', strength=.35):
        self.t_in, self.dur, self.col, self.strength = t_in, dur, col, strength
        self._band = None
    def draw(self, img, lt, d):
        p = (lt - self.t_in) / self.dur
        if p <= 0 or p >= 1: return
        if self._band is None:
            b = np.zeros((H, 420), np.float32)
            for i in range(420): b[:, i] = math.exp(-((i - 210) / 90) ** 2)
            self._band = b
        x = int(-600 + (W + 1200) * eout(p)); band = self._band
        x0, x1 = max(0, x), min(W, x + 420)
        if x1 <= x0: return
        sl = band[:, x0 - x:x1 - x][..., None] * self.strength
        reg = img[:, x0:x1, :3].astype(np.float32)
        col = np.array(_bgr(self.col)[:3], np.float32)
        img[:, x0:x1, :3] = np.clip(reg + (col - reg) * sl, 0, 255).astype(np.uint8)

# ---------------- línea que se dibuja
class DrawLine:
    def __init__(self, pts, col=FRAMB, t_in=.3, dur=.5, width=10, world=False, arrow=False):
        self.__dict__.update(locals())
    def draw(self, img, lt, d):
        p = eout((lt - self.t_in) / self.dur)
        if p <= 0: return
        k = 1.1 if self.world else 1.0; P = [(x * k, y * k) for x, y in self.pts]
        seg = [math.dist(P[i], P[i + 1]) for i in range(len(P) - 1)]; tot = sum(seg); want = tot * p; out = [P[0]]; acc = 0
        for i, sl in enumerate(seg):
            if acc + sl >= want:
                f = (want - acc) / max(sl, 1e-6); out.append((lerp(P[i][0], P[i + 1][0], f), lerp(P[i][1], P[i + 1][1], f))); break
            acc += sl; out.append(P[i + 1])
        c = _bgr(self.col)[:3] + ((255,) if img.shape[2] == 4 else ())
        cv2.polylines(img, [np.int32(out)], False, c, int(self.width * k), cv2.LINE_AA)
        if self.arrow and p > .95 and len(out) > 1:
            (x0, y0), (x1, y1) = out[-2], out[-1]; a = math.atan2(y1 - y0, x1 - x0); L_ = 34 * k
            for da in (2.6, -2.6):
                cv2.line(img, (int(x1), int(y1)), (int(x1 + L_ * math.cos(a + da)), int(y1 + L_ * math.sin(a + da))), c, int(self.width * k), cv2.LINE_AA)

# ---------------- arco que gira alrededor de una cifra
class Arc:
    def __init__(self, x, y, r=230, col=AZUL, t_in=.1, dur=.9, width=10, world=False, frac=1.0):
        self.__dict__.update(locals())
    def draw(self, img, lt, d):
        p = eout((lt - self.t_in) / self.dur)
        if p <= 0: return
        k = 1.1 if self.world else 1.0; c = _bgr(self.col)[:3] + ((255,) if img.shape[2] == 4 else ())
        rot = (lt * 40) % 360
        cv2.ellipse(img, (int(self.x * k), int(self.y * k)), (int(self.r * k), int(self.r * k)), rot - 90, 0, 360 * p * self.frac, c, int(self.width * k), cv2.LINE_AA)
        cv2.ellipse(img, (int(self.x * k), int(self.y * k)), (int((self.r + 26) * k), int((self.r + 26) * k)), -rot, 0, 120 * p, _bgr(HIELO)[:3] + ((255,) if img.shape[2] == 4 else ()), max(1, int(3 * k)), cv2.LINE_AA)

# ---------------- partículas (euros que suben, chispas)
class Particles:
    def __init__(self, n=24, kind='dot', col=LIMON, t_in=0, seed=3, speed=60, area=(0, 0, 1920, 1080), size=34):
        self.__dict__.update(locals()); rg = random.Random(seed)
        self.P = [(rg.uniform(area[0], area[2]), rg.uniform(area[1], area[3]), rg.uniform(.5, 1.2), rg.uniform(0, 6.28)) for _ in range(n)]
        self.tile = text_tile('€', 'anton', size, col, 0) if kind == '€' else None
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        a = ease((lt - self.t_in) / .4); c = _bgr(self.col)[:3] + ((255,) if img.shape[2] == 4 else ())
        for x, y, s, ph in self.P:
            yy = (y - (lt - self.t_in) * self.speed * s) % H; xx = x + 20 * math.sin(lt * 1.3 + ph)
            if self.tile is not None: blend(img, self.tile, xx, yy, a * (.35 + .4 * s))
            else: cv2.circle(img, (int(xx), int(yy)), max(1, int(3 * s)), c, -1, cv2.LINE_AA)

# ---------------- tachar (línea que cruza un precio)
def Strike(x0, y0, x1, y1, t_in=.6, col=FRAMB, width=14, world=False):
    return DrawLine([(x0, y0), (x1, y1)], col, t_in, .3, width, world)

# ---------------- barra de capítulo/etiqueta que entra deslizando (arriba a la izquierda)
class TagIn:
    Y = 60
    def __init__(self, txt, t_in=.1, col=AZUL):
        self.t = text_tile(txt, 'sgb', 26, '#ffffff', 5); self.t_in = t_in; self.col = col
    def draw(self, img, lt, d):
        p = eout((lt - self.t_in) / .35)
        if p <= 0: return
        w = self.t.shape[1] + 50; x = int(-w + (70 + w) * p)
        c = _bgr(self.col)[:3] + ((255,) if img.shape[2] == 4 else ())
        Y = self.Y; cv2.rectangle(img, (x, Y), (x + w, Y + self.t.shape[0] + 24), c, -1)
        blend(img, self.t, x + 25, Y + 12)

# ======================= estilo "gancho" (referencia del editor): rayos, sellos, círculo a mano, cuenta atrás, light leak, sacudida
class Rays:
    """Rayos de luz que giran detrás de un objeto o cifra."""
    def __init__(self, x, y, col=LIMON, t_in=0, n=18, r0=60, r1=520, alpha=.28, speed=8, world=False):
        self.__dict__.update(locals())
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        k = 1.1 if self.world else 1.0; a = ease((lt - self.t_in) / .4) * self.alpha
        ov = np.zeros_like(img[..., :3]); c = _bgr(self.col)[:3]; rot = math.radians(lt * self.speed)
        cx, cy = self.x * k, self.y * k
        for i in range(self.n):
            a0 = rot + 2 * math.pi * i / self.n; w = math.pi / self.n * .45
            pts = np.int32([[cx + self.r0 * k * math.cos(a0), cy + self.r0 * k * math.sin(a0)],
                            [cx + self.r1 * k * math.cos(a0 - w), cy + self.r1 * k * math.sin(a0 - w)],
                            [cx + self.r1 * k * math.cos(a0 + w), cy + self.r1 * k * math.sin(a0 + w)]])
            cv2.fillPoly(ov, [pts], c, cv2.LINE_AA)
        small = cv2.resize(ov, (ov.shape[1] // 4, ov.shape[0] // 4)); small = cv2.GaussianBlur(small, (0, 0), 6)
        ov = cv2.resize(small, (ov.shape[1], ov.shape[0]))
        img[..., :3] = cv2.add(img[..., :3], (ov.astype(np.float32) * a).astype(np.uint8))

class Stamp:
    """Sello de goma que cae girado sobre el papel (con sacudida)."""
    def __init__(self, txt, x=1300, y=720, col=FRAMB, t_in=.8, rot=-8, size=110, world=False):
        self.__dict__.update(locals()); self._t = None
    def _tile(self):
        t = text_tile(self.txt, 'anton', self.size, self.col, 3)
        h, w = t.shape[:2]; pad = 26
        c = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.uint8)
        cv2.rectangle(c, (6, 6), (c.shape[1] - 7, c.shape[0] - 7), _bgr(self.col)[:3] + (255,), 10, cv2.LINE_AA)
        blend(c, t, pad, pad)
        rg = np.random.default_rng(5); mask = (rg.random(c.shape[:2]) > .12).astype(np.uint8)  # textura de tinta
        c[..., 3] = c[..., 3] * mask
        big = int(max(c.shape[:2]) * 1.25); M = cv2.getRotationMatrix2D((c.shape[1] / 2, c.shape[0] / 2), -self.rot, 1.0)
        M[0, 2] += (big - c.shape[1]) / 2; M[1, 2] += (big - c.shape[0]) / 2
        self._t = cv2.warpAffine(c, M, (big, big), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        if self._t is None: self._tile()
        p = (lt - self.t_in) / .22; s = 1.0 + 1.1 * (1 - eout(p)) if p < 1 else 1.0
        a = min(1, p * 2) * .92; k = 1.1 if self.world else 1.0
        t = cv2.resize(self._t, None, fx=s * k, fy=s * k, interpolation=cv2.INTER_LINEAR)
        blend(img, t, self.x * k - t.shape[1] / 2, self.y * k - t.shape[0] / 2, a)

class Shake:
    """Sacudida breve de toda la imagen (impactos). Debe ir al final de la lista de pantalla."""
    def __init__(self, t_in=.8, dur=.25, amp=14): self.t_in, self.dur, self.amp = t_in, dur, amp
    def draw(self, img, lt, d):
        p = (lt - self.t_in) / self.dur
        if p <= 0 or p >= 1: return
        a = self.amp * (1 - p); dx = a * math.sin(lt * 90); dy = a * math.cos(lt * 70)
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        img[:] = cv2.warpAffine(img, M, (img.shape[1], img.shape[0]), borderMode=cv2.BORDER_REFLECT)

class Scribble:
    """Círculo dibujado a mano alrededor de una cifra (como marcador)."""
    def __init__(self, x, y, rx=230, ry=120, col=FRAMB, t_in=1.2, dur=.5, width=7, world=False):
        self.__dict__.update(locals())
        rg = random.Random(int(x + y)); self.P = []
        for i in range(70):
            a = -2.2 + 2 * math.pi * 1.12 * i / 69; j = 1 + rg.uniform(-.04, .04)
            self.P.append((x + rx * j * math.cos(a), y + ry * j * math.sin(a)))
    def draw(self, img, lt, d):
        p = eout((lt - self.t_in) / self.dur)
        if p <= 0: return
        k = 1.1 if self.world else 1.0; n = max(2, int(len(self.P) * p))
        c = _bgr(self.col)[:3] + ((255,) if img.shape[2] == 4 else ())
        cv2.polylines(img, [np.int32([(x * k, y * k) for x, y in self.P[:n]])], False, c, int(self.width * k), cv2.LINE_AA)

class Countdown:
    """Cuenta atrás de película (3-2-1) en los primeros segundos del plano."""
    def __init__(self, n=3, step=.45, t_in=0): self.n, self.step, self.t_in = n, step, t_in
    def draw(self, img, lt, d):
        p = (lt - self.t_in) / self.step
        if p < 0 or p >= self.n: return
        num = self.n - int(p); f = p - int(p)
        img[..., :3] = (img[..., :3] * .15).astype(np.uint8)
        c = (230, 220, 210); cx, cy = W // 2, H // 2
        cv2.line(img, (0, cy), (W, cy), c, 2, cv2.LINE_AA); cv2.line(img, (cx, 0), (cx, H), c, 2, cv2.LINE_AA)
        ov = img.copy(); cv2.ellipse(ov, (cx, cy), (900, 900), -90, 0, 360 * f, (90, 80, 75), -1)
        cv2.addWeighted(ov, .5, img, .5, 0, dst=img)
        for r in (210, 240): cv2.circle(img, (cx, cy), r, c, 4, cv2.LINE_AA)
        t = text_tile(str(num), 'anton', 330, '#f4f1ff', 0); blend(img, t, cx - t.shape[1] / 2, cy - t.shape[0] / 2)

class LightLeak:
    """Mancha de luz cálida/fría que cruza la imagen (transición tipo película)."""
    def __init__(self, t_in=0, dur=.9, col=FRAMB, strength=.55):
        self.t_in, self.dur, self.col, self.strength = t_in, dur, col, strength
    def draw(self, img, lt, d):
        p = (lt - self.t_in) / self.dur
        if p <= 0 or p >= 1: return
        sw, sh = W // 8, H // 8; yy, xx = np.mgrid[0:sh, 0:sw]
        cx = -0.3 * sw + 1.6 * sw * eout(p); g = np.exp(-(((xx - cx) / (sw * .22)) ** 2 + ((yy - sh * .3) / (sh * .9)) ** 2))
        g = cv2.resize(g.astype(np.float32), (W, H))[..., None] * self.strength * math.sin(math.pi * p)
        col = np.array(_bgr(self.col)[:3], np.float32)
        reg = img[..., :3].astype(np.float32); img[..., :3] = np.clip(reg + (255 - reg) * g * (col / 255), 0, 255).astype(np.uint8)

class Hero:
    """Objeto ilustrado (SVG) que entra con rebote, con brillo que lo recorre."""
    def __init__(self, svg, t_in=.2, world=True):
        self.t = svg_layer(svg); self.t_in = t_in; self.world = world
    def draw(self, img, lt, d):
        if lt < self.t_in or self.t is None: return
        p = (lt - self.t_in) / .45; s = .55 + .45 * eob(p) if p < 1 else 1 + .012 * math.sin(lt * 2.5)
        im = self.t['img']; h, w = im.shape[:2]
        im2 = cv2.resize(im, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_LINEAR)
        x = self.t['x'] + w / 2 - im2.shape[1] / 2; y = self.t['y'] + h / 2 - im2.shape[0] / 2
        blend(img, im2, x, y, ease(p * 2))
        q = (lt - self.t_in - .5) / .6
        if 0 < q < 1:  # brillo que recorre el objeto
            band = np.zeros(im2.shape[:2], np.float32); bx = int(-80 + (im2.shape[1] + 160) * q)
            cv2.line(band, (bx, 0), (bx - im2.shape[0] // 2, im2.shape[0]), 1.0, 40)
            band = cv2.GaussianBlur(band, (0, 0), 12) * (im2[..., 3] / 255.0)
            gl = np.zeros_like(im2); gl[..., :3] = 255; gl[..., 3] = (band * 200).astype(np.uint8)
            blend(img, gl, x, y)

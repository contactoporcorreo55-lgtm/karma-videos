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
            tiles.append(text_tile(w, self.font, self.size, c, 2, glow=self.glow, glowcol=self.hlcol if i in self.hl else None, shadow=self.shadow))
        sp = self.size * .1; lines = [[]]; wcur = 0
        for i, t in enumerate(tiles):
            if lines[-1] and wcur + t.shape[1] > self.maxw: lines.append([]); wcur = 0
            lines[-1].append(i); wcur += t.shape[1] + sp
        lh = max(t.shape[0] for t in tiles) * .92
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
    def text(self, lt):
        if not self.ok: return self.txt
        p = eout((lt - self.t_in) / self.dur)
        v = self.frm + (self.val - self.frm) * p
        return self.pre + _fmt(v, self.dec) + self.suf
    def draw(self, img, lt, dur):
        if lt < self.t_in: return
        k = 1.1 if self.world else 1.0
        t = text_tile(self.text(lt), self.font, int(self.size * k), self.col, 2, glow=self.glow, glowcol=self.col, shadow=self.shadow)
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
    def __init__(self, txt, t_in=.1, col=AZUL):
        self.t = text_tile(txt, 'sgb', 26, '#ffffff', 5); self.t_in = t_in; self.col = col
    def draw(self, img, lt, d):
        p = eout((lt - self.t_in) / .35)
        if p <= 0: return
        w = self.t.shape[1] + 50; x = int(-w + (70 + w) * p)
        c = _bgr(self.col)[:3] + ((255,) if img.shape[2] == 4 else ())
        cv2.rectangle(img, (x, 60), (x + w, 60 + self.t.shape[0] + 24), c, -1)
        blend(img, self.t, x + 25, 72)

# Motor de render Bem Feito — formato HUMANO 2.0 en verde, por capas.
import math, random, io, subprocess, json, os, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
# ---------- rig HUMANO 2.0 recolorido (person, bust, lamp, parts, make_neural, neural_svg, DEFS, wrap...) ----------
_src = open(os.path.join(HERE, 'bf.py')).read()
_src = _src[:_src.index('def fnt(name, sz)')]          # só a parte de recolor + exec do rig
_src = _src.replace("MONT = glob.glob", "#")
exec(_src)
W, H = 1920, 1080
WW, WH = 2112, 1188          # mundo (overscan p/ câmera)
FPS = 30
GREEN = "#2fd690"; CORAL = "#ff4f5e"; MENTA = "#3dffb0"; LIMA = "#e6ff3c"; TXT = "#effff7"; DARK = "#04201b"
GREYS = ['#2c3a37', '#34413c', '#26332f', '#3a4842']

FONTS = {
    'anton': '/root/.fonts/Anton-Regular.ttf',
    'sgb': '/root/.fonts/SpaceGrotesk-Bold.ttf',
    'sg': '/root/.fonts/SpaceGrotesk-Regular.ttf',
    'pm': '/root/.fonts/PermanentMarker.ttf',
    'serif': '/root/.fonts/DMSerifDisplay.ttf',
    'mont': '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',
}
_fc = {}
def font(name, size, var=None):
    k = (name, size, var)
    if k not in _fc:
        f = ImageFont.truetype(FONTS[name], size)
        if var: f.set_variation_by_name(var)
        _fc[k] = f
    return _fc[k]

# ---------- utilidades de imagem ----------
CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
def rsvg_np(svg, w=WW, h=WH):
    key = hashlib.md5((svg + f'{w}x{h}').encode()).hexdigest()
    p = os.path.join(CACHE, key + '.png')
    if not os.path.exists(p):
        r = subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h)], input=svg.encode(), capture_output=True, check=True)
        open(p, 'wb').write(r.stdout)
    return cv2.imread(p, cv2.IMREAD_UNCHANGED)      # BGRA

def svg_world(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{WW}" height="{WH}" viewBox="0 0 1920 1080"><defs>{DEFS}</defs>{body}</svg>'

def svg_layer(body):
    """Renderiza um snippet SVG (coords 1920x1080) em BGRA do tamanho do mundo e recorta ao bbox."""
    im = rsvg_np(svg_world(body))
    a = im[..., 3]
    ys, xs = np.nonzero(a > 2)
    if len(xs) == 0: return None
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    return {'img': np.ascontiguousarray(im[y0:y1, x0:x1]), 'x': int(x0), 'y': int(y0)}

def bloom(bgr, amt=.33, blur=0):
    im = bgr
    if blur: im = cv2.GaussianBlur(im, (0, 0), blur * 1.1)
    if amt:
        small = cv2.resize(im, (im.shape[1] // 4, im.shape[0] // 4), interpolation=cv2.INTER_AREA)
        b = cv2.GaussianBlur(small, (0, 0), 5)
        b = cv2.resize(b, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)
        b = (b.astype(np.float32) * amt)
        im = 255 - ((255 - im.astype(np.float32)) * (255 - b) / 255)
        im = np.clip(im, 0, 255).astype(np.uint8)
    return im

def plate_from_svg(body, amt=.33, blur=0):
    im = rsvg_np(svg_world(body))
    bgr = im[..., :3].copy()
    return bloom(bgr, amt, blur)

TEX = {}
def texture(name):
    if name not in TEX:
        p = {'mapa': '/home/claude/bf_id/tex/fundo_mapa_granulado.png', 'papel': '/home/claude/bf_id/tex/fundo_papel.png',
             'filme': '/home/claude/bf_id/tex/fundo_filme.png'}[name]
        TEX[name] = cv2.resize(cv2.imread(p), (WW, WH), interpolation=cv2.INTER_CUBIC)
    return TEX[name]

def blend(dst, tile, x, y, a=1.0):
    if tile is None or a <= 0.003: return
    h, w = tile.shape[:2]
    # posição subpixel (movimento fluido): desloca o tile pela fração antes de colar
    fx, fy = x - math.floor(x), y - math.floor(y)
    if tile.shape[2] == 4 and h * w < 1_200_000 and (0.08 < fx < 0.92 or 0.08 < fy < 0.92):
        M = np.float32([[1, 0, fx], [0, 1, fy]])
        tile = cv2.warpAffine(tile, M, (w + 1, h + 1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        h, w = tile.shape[:2]; x, y = int(math.floor(x)), int(math.floor(y))
    else:
        x, y = int(round(x)), int(round(y))
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, dst.shape[1]), min(y + h, dst.shape[0])
    if x1 <= x0 or y1 <= y0: return
    t = tile[y0 - y:y1 - y, x0 - x:x1 - x]
    d = dst[y0:y1, x0:x1]
    if t.shape[2] == 3:
        if a >= 0.999: d[:] = t
        else: cv2.addWeighted(t, a, d, 1 - a, 0, dst=d)
        return
    al = t[..., 3:4].astype(np.float32) * (a / 255.0)
    if d.shape[2] == 4:
        d[..., :3] = (t[..., :3].astype(np.float32) * al + d[..., :3].astype(np.float32) * (1 - al)).astype(np.uint8)
        d[..., 3] = np.maximum(d[..., 3], (al[..., 0] * 255).astype(np.uint8)); return
    d[:] = (t[..., :3].astype(np.float32) * al + d.astype(np.float32) * (1 - al)).astype(np.uint8)

def ease(a):
    a = max(0.0, min(1.0, a)); return a * a * (3 - 2 * a)
def eob(a):  # ease out back
    a = max(0.0, min(1.0, a)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (a - 1) ** 3 + c1 * (a - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t

# ---------- texto (PIL -> BGRA) ----------
_tc = {}
def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def text_tile(txt, fname, size, color=TXT, spacing=0, glow=0, glowcol=None, var=None, stroke=0, strokecol='#000000', shadow=0):
    key = (txt, fname, size, color, spacing, glow, glowcol, var, stroke, shadow)
    if key in _tc: return _tc[key]
    f = font(fname, size, var)
    d = ImageDraw.Draw(Image.new('RGBA', (4, 4)))
    ws = [d.textlength(ch, font=f) for ch in txt]
    tw = int(sum(ws) + spacing * max(0, len(txt) - 1)) + 2 * (glow * 3 + stroke + 20 + shadow)
    asc, desc = f.getmetrics(); th = asc + desc + 2 * (glow * 3 + stroke + 20 + shadow)
    pad = glow * 3 + stroke + 20
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); x = pad
    col = hexrgb(color) + (255,)
    for ch, w in zip(txt, ws):
        dr.text((x, pad), ch, font=f, fill=col, stroke_width=stroke, stroke_fill=hexrgb(strokecol) + (255,)); x += w + spacing
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(shadow)).point(lambda v: int(v * .8)))
        base = Image.new('RGBA', im.size, (0, 0, 0, 0)); base.alpha_composite(sh, (0, shadow // 2)); base.alpha_composite(im); im = base
    if glow:
        g = Image.new('RGBA', im.size, hexrgb(glowcol or color) + (0,))
        g.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(glow)).point(lambda v: min(255, int(v * 1.7))))
        base = Image.new('RGBA', im.size, (0, 0, 0, 0)); base.alpha_composite(g); base.alpha_composite(g); base.alpha_composite(im); im = base
    bb = im.getbbox() or (0, 0, 1, 1)
    im = im.crop(bb)
    arr = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
    _tc[key] = arr
    return arr

# ---------- HUD (estilo HUMANO 2.0, verde) ----------
def hud_counter_tiles(big, cap):
    return (text_tile(big, 'mont', 104, '#d8ff5a', 3, glow=16, glowcol='#7dff7a', var='ExtraBold'),
            text_tile(cap, 'mont', 24, '#eafff3', 7, var='Bold'))
def hud_lower_tiles(title, sub):
    return (text_tile(title, 'mont', 42, '#f2fff8', 4, var='ExtraBold'), text_tile(sub, 'mont', 20, '#bfe9d8', 6, var='Bold'))
def hud_corner_tile(t): return text_tile(t, 'mont', 22, '#7dffc4', 6, var='Bold')

def draw_hud(fr, hud, lt):
    """hud: dict com chaves opcionais counter=(big,cap,t0,cy|None), lower=(title,sub,t0), corner=(txt,t0), title=(txt,t0)"""
    if not hud: return
    if 'lower' in hud:
        ti, su = hud_lower_tiles(hud['lower'][0], hud['lower'][1]); a = ease((lt - hud['lower'][2]) / 0.4); dx = (1 - a) * -40
        if a > 0:
            cv2.rectangle(fr, (int(70 + dx), 905), (int(75 + dx), 1000), (196, 255, 125, 255)[:fr.shape[2]], -1) if a > .5 else None
            blend(fr, ti, 92 + dx, 912, a); blend(fr, su, 94 + dx, 912 + ti.shape[0] + 10, a * .9)
    if 'corner' in hud:
        t = hud_corner_tile(hud['corner'][0]); a = ease((lt - hud['corner'][1]) / 0.4)
        blend(fr, t, 1850 - t.shape[1], 66, a)
    for key in ('counter', 'counter2'):
        if key in hud:
            c = hud[key]; big = c[0]
            if callable(big): big = big(lt)
            bt, ct = hud_counter_tiles(big, c[1]); a = ease((lt - c[2]) / 0.3); cy = c[3] if len(c) > 3 and c[3] else 150
            pop = eob((lt - c[2]) / 0.35)
            if a > 0:
                s = 0.8 + 0.2 * pop
                b2 = cv2.resize(bt, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR) if abs(s - 1) > .01 else bt
                blend(fr, b2, 960 - b2.shape[1] / 2, cy - b2.shape[0] / 2, a)
                blend(fr, ct, 960 - ct.shape[1] / 2, cy + bt.shape[0] / 2 + 8, a)
    if 'title' in hud:
        a = ease((lt - hud['title'][1]) / 0.45)
        if a > 0:
            dark = np.zeros_like(fr); cv2.addWeighted(dark, a * .78, fr, 1 - a * .78, 0, dst=fr)
            lines = hud['title'][0].split('\n')
            tiles = [text_tile(l, 'anton', 140, '#ffffff', 3, glow=8, glowcol='#3dffb0', shadow=10) for l in lines]
            tot = sum(t.shape[0] for t in tiles) + 10 * (len(tiles) - 1); y = 540 - tot / 2
            for t in tiles:
                s = 0.94 + 0.06 * a; t2 = cv2.resize(t, None, fx=s, fy=s)
                blend(fr, t2, 960 - t2.shape[1] / 2, y, a); y += t.shape[0] + 10

# ---------- sprites de personagens ----------
def person_sprite(**kw):
    """Renderiza person() em canvas pequeno. Retorna dict img, ax, ay (âncora = pés no ponto (0,0) em unidades viewBox)."""
    s = kw.get('s', 1)
    extra = kw.pop('extra', '')
    x0, y0, w, h = -110 * s, -300 * s, 230 * s, 330 * s
    body = person(0, 0, **kw) + extra
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w*1.1)}" height="{int(h*1.1)}" viewBox="{x0} {y0} {w} {h}"><defs>{DEFS}</defs>{body}</svg>'
    im = rsvg_np(svg, int(w * 1.1), int(h * 1.1))
    return {'img': im, 'ox': x0 * 1.1, 'oy': y0 * 1.1}

class Walker:
    def __init__(self, x0, x1, y, s, shirt, t0=0, t1=None, speed=1.55, arm='swing', face='smile', flip=False, extra='', dim=0.0, blur=0):
        self.__dict__.update(locals()); self.cache = {}
    def tile(self, ph_idx):
        if ph_idx not in self.cache:
            ph = 2 * math.pi * ph_idx / 16
            sp = person_sprite(s=self.s, shirt=self.shirt, phase=ph, arm=self.arm, face=self.face, flip=self.flip, extra=self.extra, dim=self.dim)
            if self.blur: sp['img'] = cv2.GaussianBlur(sp['img'], (0, 0), self.blur)
            self.cache[ph_idx] = sp
        return self.cache[ph_idx]
    def draw(self, img, lt, dur):
        t1 = self.t1 if self.t1 is not None else dur
        p = max(0, min(1, (lt - self.t0) / max(.01, t1 - self.t0)))
        x = lerp(self.x0, self.x1, p)
        moving = self.t0 <= lt <= t1 and self.x0 != self.x1
        idx = int((lt * self.speed * 16)) % 16 if moving else 0
        sp = self.tile(idx) if moving else self.tile_static()
        cv2.ellipse(img, (int(x * 1.1), int(self.y * 1.1 + 4)), (int(55 * self.s), int(9 * self.s)), 0, 0, 360, (8, 14, 12), -1) if not self.dim else None
        blend(img, sp['img'], x * 1.1 + sp['ox'], self.y * 1.1 + sp['oy'])
    def tile_static(self):
        if 'st' not in self.cache:
            sp = person_sprite(s=self.s, shirt=self.shirt, phase=None, arm='down' if self.arm == 'swing' else self.arm, face=self.face, flip=self.flip, extra=self.extra, dim=self.dim)
            if self.blur: sp['img'] = cv2.GaussianBlur(sp['img'], (0, 0), self.blur)
            self.cache['st'] = sp
        return self.cache['st']

class Stander:
    """Personagem parado com respiração e piscada; pose pode trocar em t_pose."""
    def __init__(self, x, y, s, shirt, face='smile', arm='down', flip=False, extra='', dim=0.0, blur=0, t_in=0, pose2=None, t_pose=None, armt=1.0):
        self.__dict__.update(locals()); self.cache = {}
    def sp(self, key, **kw):
        if key not in self.cache:
            a = dict(s=self.s, shirt=self.shirt, face=self.face, arm=self.arm, flip=self.flip, extra=self.extra, dim=self.dim, armt=self.armt); a.update(kw)
            sp = person_sprite(**a)
            if self.blur: sp['img'] = cv2.GaussianBlur(sp['img'], (0, 0), self.blur)
            self.cache[key] = sp
        return self.cache[key]
    def draw(self, img, lt, dur):
        if lt < self.t_in: return
        a = ease((lt - self.t_in) / 0.3)
        blink = (lt % 3.1) < 0.12 and not self.dim
        if self.pose2 and self.t_pose is not None and lt >= self.t_pose:
            sp = self.sp('p2' + str(blink), blink=blink, **self.pose2)
        else:
            sp = self.sp('p1' + str(blink), blink=blink)
        bob = 2.5 * math.sin(lt * 2.4 + self.x)
        if not self.dim: cv2.ellipse(img, (int(self.x * 1.1), int(self.y * 1.1 + 4)), (int(55 * self.s), int(9 * self.s)), 0, 0, 360, (8, 14, 12), -1)
        blend(img, sp['img'], self.x * 1.1 + sp['ox'], self.y * 1.1 + sp['oy'] + bob, a)

# ---------- camada estática animada (pop/fade/up/wipe) ----------
MG = {'cur': 0.8}
class Layer:
    def __init__(self, tile, t_in=0.0, anim='fade', dur=0.35, world=True, t_out=None, drift=(0, 0)):
        self.tile = tile; self.t_in = t_in; self.anim = anim; self.dur = dur; self.world = world; self.t_out = t_out; self.drift = drift
        self.ph = (hash((t_in, anim, id(tile))) % 628) / 100.0
    def draw(self, img, lt, dur_shot):
        if self.tile is None or lt < self.t_in: return
        if self.t_out is not None and lt > self.t_out + .25: return
        im, x, y = self.tile['img'], self.tile['x'], self.tile['y']
        h, w = im.shape[:2]
        p = (lt - self.t_in) / self.dur
        a = ease(p)
        if self.t_out is not None and lt > self.t_out: a *= 1 - ease((lt - self.t_out) / .25)
        x += self.drift[0] * lt; y += self.drift[1] * lt
        mg = MG['cur']
        # movimento contínuo depois da entrada (flutuação) — só em elementos que não ocupam a tela inteira
        if w < 1500 and h < 900:
            k = min(1.0, max(0.0, p - 1) * 2) * mg
            x += k * 4.0 * math.cos(1.3 * lt + self.ph); y += k * 6.0 * math.sin(1.7 * lt + self.ph)
        if self.anim in ('pop', 'stamp'):
            s = (0.55 + 0.45 * eob(p)) if self.anim == 'pop' else (1.45 - 0.45 * ease(p * 1.4))
            ang = 0.0
            if self.anim == 'pop' and w < 1000: ang = (1 - ease(min(1, p))) * -16 * mg + (1.2 * mg * math.sin(1.1 * lt + self.ph) if p > 1 and w < 700 else 0)
            if abs(s - 1) > .005 or abs(ang) > .05:
                if abs(ang) > .05:
                    big = int(max(w, h) * max(s, 1) * 1.25) + 4
                    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, s); M[0, 2] += big / 2 - w / 2; M[1, 2] += big / 2 - h / 2
                    ch = im.shape[2]
                    im2 = cv2.warpAffine(im, M, (big, big), flags=cv2.INTER_LINEAR, borderValue=(0,) * ch)
                else:
                    im2 = cv2.resize(im, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_LINEAR)
                blend(img, im2, x + w / 2 - im2.shape[1] / 2, y + h / 2 - im2.shape[0] / 2, a); return
        elif self.anim == 'up':
            # tipografia cinética: o texto sobe de trás de uma linha de base (máscara)
            q = min(1.0, max(0.0, p * 0.85))
            off = int((1 - eob(q)) * h * 1.05) if q < 1 else 0
            off = max(0, min(h, off))
            if off >= h: return
            blend(img, im[:h - off], x, y + off, min(1.0, p * 4)); return
        elif self.anim == 'left':
            x -= (1 - eob(min(1, p))) * 160
        elif self.anim == 'wipe':
            cw = max(1, int(w * ease(p)))
            blend(img, im[:, :cw], x, y, 1.0 if p > 0 else 0); return
        blend(img, im, x, y, a)

class Fn:
    """Desenho dinâmico arbitrário f(img, lt, dur)."""
    def __init__(self, f, world=True): self.f = f; self.world = world
    def draw(self, img, lt, dur): self.f(img, lt, dur)

# ---------- pós ----------
_yy, _xx = np.mgrid[0:H, 0:W]
_d = np.sqrt(((_xx - W / 2) / (W / 2)) ** 2 + ((_yy - H / 2) / (H / 2)) ** 2)
VIG = np.clip(1 - 0.40 * np.clip(_d - 0.45, 0, None) ** 1.6, 0, 1).astype(np.float32)
VIG3 = cv2.merge([VIG, VIG, VIG])
_rg = np.random.default_rng(1)
GRAIN = []
for _ in range(4):
    g = _rg.normal(0, 3.2, (H, W)).astype(np.float32)
    g = cv2.merge([g, g, g])
    GRAIN.append((np.clip(g, 0, None).astype(np.uint8), np.clip(-g, 0, None).astype(np.uint8)))
def post(fr, i):
    fr = cv2.multiply(fr.astype(np.float32), VIG3).astype(np.uint8)
    gp, gn = GRAIN[i % 4]
    # grão sem padrão repetido: desloca o bloco de grão a cada quadro
    dx, dy = (i * 337) % W, (i * 211) % H
    gp = np.roll(gp, (dy, dx), axis=(0, 1)); gn = np.roll(gn, (dy, dx), axis=(0, 1))
    fr = cv2.add(fr, gp); fr = cv2.subtract(fr, gn)
    return fr

# ---------- motion graphics globais ----------
MG_STRONG_UNTIL = 480.0
def MG_AT(T): return 1.0 if T < MG_STRONG_UNTIL else 0.6
_PR = np.random.default_rng(7)
_PX = _PR.uniform(0, W, 70); _PY = _PR.uniform(0, H, 70); _PV = _PR.uniform(14, 60, 70); _PS = _PR.uniform(1.5, 4.2, 70); _PC = _PR.integers(0, 3, 70)
_PCOL = [(176, 255, 61), (60, 255, 230), (63, 210, 255)]
def mg_particles(fr, T, mg):
    n = int(70 * mg)
    ys = (_PY[:n] - _PV[:n] * T) % H; xs = (_PX[:n] + 18 * np.sin(T * .5 + _PY[:n])) % W
    for i in range(n):
        cv2.circle(fr, (int(xs[i]), int(ys[i])), int(_PS[i]), _PCOL[_PC[i]], -1, cv2.LINE_AA)
def mg_rays(world, T, mg, col):
    h, w = world.shape[:2]; cx, cy = w / 2, h / 2; R_ = 1600
    ov = world.copy(); n = 16; a0 = T * 0.35
    for k in range(n):
        a = a0 + k * 2 * math.pi / n
        pts = np.int32([[cx, cy], [cx + R_ * math.cos(a), cy + R_ * math.sin(a)], [cx + R_ * math.cos(a + .11), cy + R_ * math.sin(a + .11)]])
        cv2.fillPoly(ov, [pts], col)
    cv2.addWeighted(ov, .07 * mg, world, 1 - .07 * mg, 0, dst=world)
def mg_grid(world, T, mg):
    h, w = world.shape[:2]; hz = int(560 * 1.1)
    for k in range(9):
        f = ((k + (T * 0.9) % 1.0) / 9.0)
        y = int(hz + (h - hz) * f ** 2.2)
        cv2.line(world, (0, y), (w, y), (130, 255, 170), 2, cv2.LINE_AA)
def mg_brackets(fr, lt, T, mg):
    a = ease(min(1, lt / .4)); L_ = int(70 * a); c = (60, 255, 160); m = 56
    for (x, y, sx, sy) in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
        cv2.line(fr, (x, y), (x + sx * L_, y), c, 3, cv2.LINE_AA); cv2.line(fr, (x, y), (x, y + sy * L_), c, 3, cv2.LINE_AA)
    yy = int((T * 260) % H); ov = fr[max(0, yy - 2):yy + 2]
    if ov.size: cv2.add(ov, np.full_like(ov, 40), dst=ov)

# ---------- plano ----------
class Shot:
    def __init__(self, t0, t1, plate, layers=(), screen=(), cam=(1.0, 1.06, (.5, .5), (.5, .5)), hud=None, flash=False, name='', sfx=()):
        self.t0, self.t1, self.plate, self.layers, self.screen, self.cam, self.hud, self.flash, self.name, self.sfx = t0, t1, plate, list(layers), list(screen), cam, hud, flash, name, list(sfx)
    def frame(self, lt, fi, cam=None, camp=None, flash=True):
        dur = self.t1 - self.t0
        T = self.t0 + lt
        mg = MG_AT(T) if not getattr(self, 'real', None) else 0.0
        MG['cur'] = max(mg, 0.6)
        world = self.plate.copy()
        if mg and getattr(self, 'rays', False): mg_rays(world, T, mg, getattr(self, 'raycol', (60, 255, 160)))
        if mg and getattr(self, 'gridbg', False): mg_grid(world, T, mg)
        for L in self.layers: L.draw(world, lt, dur)
        z0, z1, c0, c1 = cam or self.cam; p = ease(lt / max(dur, .01)) if camp is None else ease(camp)
        z = lerp(z0, z1, p); cx = lerp(c0[0], c1[0], p) * world.shape[1]; cy = lerp(c0[1], c1[1], p) * world.shape[0]
        sw = world.shape[1] / z; sh = sw * 9 / 16
        if sh > world.shape[0] / z: sh = world.shape[0] / z; sw = sh * 16 / 9
        x0 = min(max(cx - sw / 2, 0), world.shape[1] - sw); y0 = min(max(cy - sh / 2, 0), world.shape[0] - sh)
        sx = W / sw
        M = np.float32([[sx, 0, -x0 * sx], [0, sx, -y0 * sx]])
        if mg:
            kick = 0.0
            for L in list(self.layers) + list(self.screen):
                if getattr(L, 'anim', '') == 'stamp':
                    d = lt - L.t_in
                    if 0 <= d < .32: kick = max(kick, 1 - d / .32)
            sh_x = (10 * math.sin(.63 * T) + 4 * math.sin(1.7 * T + 1)) * mg + kick * 18 * math.sin(lt * 95)
            sh_y = (7 * math.sin(.81 * T + 2) + 3 * math.sin(2.1 * T)) * mg + kick * 14 * math.cos(lt * 83)
            rot = (0.55 * math.sin(.45 * T) + .25 * math.sin(1.3 * T)) * mg
            zp = 1 + 0.045 * kick * mg
            R = cv2.getRotationMatrix2D((W / 2, H / 2), rot, zp); R[0, 2] += sh_x; R[1, 2] += sh_y
            M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2].astype(np.float32)
        fr = cv2.warpAffine(world, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if mg: mg_particles(fr, T, mg)
        for L in self.screen: L.draw(fr, lt, dur)
        draw_hud(fr, self.hud, lt)
        if mg and getattr(self, 'brackets', False): mg_brackets(fr, lt, T, mg)
        if self.flash and flash and lt < 0.2:
            a = 1 - lt / 0.2; cv2.addWeighted(np.full_like(fr, 255), a * .85, fr, 1 - a * .85, 0, dst=fr)
        tr = getattr(self, 'trans', None)
        if tr and flash and lt < 0.24:
            k = 1 - lt / 0.24
            if tr == 'glitch':
                sh = int(28 * k)
                b, g, r = cv2.split(fr)
                fr = cv2.merge([np.roll(b, -sh, axis=1), g, np.roll(r, sh, axis=1)])
                rng_ = np.random.default_rng(int(lt * 1000))
                for _ in range(int(10 * k)):
                    y0 = int(rng_.integers(0, H - 40)); hh = int(rng_.integers(8, 40))
                    fr[y0:y0 + hh] = np.roll(fr[y0:y0 + hh], int(rng_.integers(-90, 90)), axis=1)
            elif tr == 'whip':
                n = int(60 * k) | 1
                if n > 2:
                    kern = np.zeros((1, n), np.float32); kern[0, :] = 1.0 / n
                    fr = cv2.filter2D(fr, -1, kern)
                    M = np.float32([[1, 0, -220 * k * k], [0, 1, 0]]); fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        return post(fr, fi)

def _camstate(cam, p):
    z0, z1, c0, c1 = cam; q = ease(p)
    return (lerp(z0, z1, q), lerp(c0[0], c1[0], q), lerp(c0[1], c1[1], q))
class SubShot:
    def __init__(self, parent, t0, t1, cam, prev=None, pscale=1.0):
        self.parent, self.t0, self.t1, self.cam = parent, t0, t1, cam
        self.name = parent.name; self.sfx = []; self.flash = False
        self.prev = prev; self.pscale = pscale   # prev = estado (z,cx,cy) no fim do sub-plano anterior
    def endstate(self): return _camstate(self.cam, self.pscale)
    def frame(self, lt, fi):
        off = self.t0 - self.parent.t0
        d = max(.01, self.t1 - self.t0); p = lt / d * self.pscale
        z, cx, cy = _camstate(self.cam, p)
        if self.prev is not None and lt < 0.42:
            k = eob(lt / 0.42) if lt > 0 else 0.0
            z = lerp(self.prev[0], z, k); cx = lerp(self.prev[1], cx, k); cy = lerp(self.prev[2], cy, k)
        return self.parent.frame(lt + off, fi, cam=(z, z, (cx, cy), (cx, cy)), camp=0.0, flash=(self.prev is None))

PUNCH = [(1.10, 1.14, (.48, .51), (.49, .51)), (1.14, 1.10, (.52, .5), (.51, .5)), (1.08, 1.12, (.5, .47), (.5, .48)),
         (1.12, 1.16, (.5, .52), (.5, .52)), (1.10, 1.06, (.47, .5), (.48, .5)), (1.12, 1.15, (.53, .48), (.52, .49))]

DENSE_UNTIL = 0.0
# Variação por vídeo (anti "conteúdo repetitivo"): durações com dispersão real e câmera sorteada.
# VARY = None mantém o comportamento antigo. Ex.: VARY = dict(seed=20, zones=[(360, 2.3), (720, 3.0), (9999, 3.8)], lo=1.3, hi=4.8)
VARY = None
def _cam_random(r):
    kind = r.choice(['push', 'pull', 'panL', 'panR', 'tiltU', 'tiltD', 'drift', 'push'])
    z = 1.04 + r.random() * .10; dz = .03 + r.random() * .05
    c = (.5, .5)
    if kind == 'push': return (z, min(1.16, z + dz), c, (.5 + r.uniform(-.02, .02), .5 + r.uniform(-.02, .02)))
    if kind == 'pull': return (min(1.16, z + dz), z, c, c)
    if kind == 'panL': return (1.12, 1.12, (.54, .5), (.46, .5))
    if kind == 'panR': return (1.12, 1.12, (.46, .5), (.54, .5))
    if kind == 'tiltU': return (1.12, 1.13, (.5, .54), (.5, .47))
    if kind == 'tiltD': return (1.12, 1.13, (.5, .46), (.5, .53))
    return (1.06, 1.08, (.49, .5), (.51, .5))
def _durs(d, tg, lo, hi, r):
    n = max(1, int(round(d / tg)))
    if n == 1: return [d]
    w = [r.lognormvariate(0, .38) for _ in range(n)]; sw = sum(w)
    ds = [d * x / sw for x in w]
    for _ in range(6):
        ds = [min(hi, max(lo, x)) for x in ds]; k = d / sum(ds); ds = [x * k for x in ds]
    return ds
def split_long(shots, maxd=4.6, target=3.5):
    out = []; k = 0
    r = random.Random(VARY['seed']) if VARY else None
    lastcam = None
    for s in shots:
        d = s.t1 - s.t0
        if VARY:
            tg = next(t for until, t in VARY['zones'] if s.t0 < until); md = min(VARY['hi'], tg * 1.45)
        else:
            md, tg = (3.3, 2.5) if s.t0 < DENSE_UNTIL else (maxd, target)
        if d <= md or getattr(s, 'real', None) or getattr(s, 'nosplit', False):
            out.append(s); continue
        if VARY:
            ds = _durs(d, tg, VARY['lo'], VARY['hi'], r)
            bounds = [s.t0]
            for x in ds: bounds.append(bounds[-1] + x)
            bounds[-1] = s.t1
        else:
            n = int(math.ceil(d / tg)); step = d / n; bounds = [s.t0 + i * step for i in range(n + 1)]
        s.t1_full = s.t1; prev = None
        for i in range(len(bounds) - 1):
            a, b = bounds[i], bounds[i + 1]
            if i == 0:
                sub = SubShot(s, a, b, s.cam, None, 0.6); sub.flash = s.flash
            elif VARY:
                cam = _cam_random(r)
                while lastcam is not None and cam[2:] == lastcam[2:]: cam = _cam_random(r)
                lastcam = cam
                sub = SubShot(s, a, b, cam, prev, 1.0)
            else:
                sub = SubShot(s, a, b, PUNCH[k % len(PUNCH)] if i % 2 == 1 else s.cam, prev, 1.0); k += 1
            prev = sub.endstate(); out.append(sub)
    return out

def encode(shots, out, fps=FPS, t_start=None, t_end=None, crf=21):
    t_start = shots[0].t0 if t_start is None else t_start
    t_end = shots[-1].t1 if t_end is None else t_end
    n = int(round((t_end - t_start) * fps))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    si = 0
    for i in range(n):
        t = t_start + i / fps
        while si < len(shots) - 1 and t >= shots[si].t1: si += 1
        s = shots[si]
        fr = s.frame(t - s.t0, i)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    return n

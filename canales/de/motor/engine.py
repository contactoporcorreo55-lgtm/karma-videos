# Motor de render Bem Feito — formato HUMANO 2.0 en verde, por capas.
import math, random, io, subprocess, json, os, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
# ---------- rig HUMANO original (noche morada, naranja y oro = identidad Selbst Schuld) ----------
_src = open(os.path.join(HERE, 'rig_base.py')).read()
exec(_src)
W, H = 1920, 1080
WW, WH = 2112, 1188          # mundo (overscan p/ câmera)
FPS = 30
ORANGE = "#E0622A"; GOLD2 = "#D9A657"; GOLDT = "#F3D9A4"; GREEN = "#1F9E6E"; GREENL = "#54D999"; RED = "#CE3859"; PURPLE = "#7A4FAE"; PINK = "#C05F9A"; BLUEG = "#2D0BA5"; PAPER = "#E0CAA1"; TXT = "#FFF4E6"; DARK = "#0E0B09"
GREYS = ['#3b3450', '#463a52', '#34304a', '#4a3d55']

FD = os.path.join(HERE, 'fonts')
FONTS = {
    'bebas': FD + '/BebasNeue.ttf', 'iblack': FD + '/Inter-Black.ttf', 'ixb': FD + '/Inter-ExtraBold.ttf',
    'ib': FD + '/Inter-Bold.ttf', 'isb': FD + '/Inter-SemiBold.ttf', 'hand': FD + '/CaveatBrush.ttf',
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
        r = subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h)], input=svg.replace("&", "&amp;").encode(), capture_output=True, check=True)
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
        TEX[name] = cv2.resize(cv2.imread(os.path.join(HERE, 'tex', name + '.png')), (WW, WH), interpolation=cv2.INTER_CUBIC)
    return TEX[name]

def blend(dst, tile, x, y, a=1.0):
    if tile is None or a <= 0.003: return
    h, w = tile.shape[:2]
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
    txt = txt.replace('ē', 'e').replace('Ē', 'E').replace('→', '>').replace('≈', '~').replace('≠', '=/=').replace('↓', '').replace('×', 'x')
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

# ---------- HUD (identidad Selbst Schuld: oro, Inter, Bebas) ----------
def hud_counter_tiles(big, cap):
    return (text_tile(big, 'bebas', 150, GOLDT, 2, glow=18, glowcol='#E0922A'),
            text_tile(cap, 'ib', 30, '#F0E2CF', 6))
def hud_lower_tiles(title, sub):
    return (text_tile(title, 'iblack', 50, '#F4EADF', 2), text_tile(sub, 'ib', 26, '#B9A58E', 4))
def hud_corner_tile(t): return text_tile(t, 'ib', 28, GOLD2, 5)

def draw_hud(fr, hud, lt):
    if not hud: return
    if 'lower' in hud:
        ti, su = hud_lower_tiles(hud['lower'][0], hud['lower'][1]); a = ease((lt - hud['lower'][2]) / 0.4); dx = (1 - a) * -40
        if a > 0:
            if a > .5: cv2.rectangle(fr, (int(70 + dx), 862), (int(77 + dx), 962), (87, 166, 217), -1)
            blend(fr, ti, 96 + dx, 864, a); blend(fr, su, 98 + dx, 864 + ti.shape[0] + 8, a * .9)
    if 'corner' in hud:
        t = hud_corner_tile(hud['corner'][0]); a = ease((lt - hud['corner'][1]) / 0.4)
        blend(fr, t, 1860 - t.shape[1], 56, a)
    for key in ('counter', 'counter2'):
        if key in hud:
            c = hud[key]; big = c[0]
            if callable(big): big = big(lt)
            bt, ct = hud_counter_tiles(big, c[1]); a = ease((lt - c[2]) / 0.3); cy = c[3] if len(c) > 3 and c[3] else 170
            cx = c[4] if len(c) > 4 else 960
            pop = eob((lt - c[2]) / 0.35)
            if a > 0:
                s = 0.8 + 0.2 * pop
                b2 = cv2.resize(bt, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR) if abs(s - 1) > .01 else bt
                blend(fr, b2, cx - b2.shape[1] / 2, cy - b2.shape[0] / 2, a)
                blend(fr, ct, cx - ct.shape[1] / 2, cy + bt.shape[0] / 2 + 4, a)
    if 'title' in hud:
        a = ease((lt - hud['title'][1]) / 0.45)
        if a > 0:
            dark = np.zeros_like(fr); cv2.addWeighted(dark, a * .78, fr, 1 - a * .78, 0, dst=fr)
            lines = hud['title'][0].split('\n')
            tiles = [text_tile(l, 'bebas', 190, '#FFFFFF', 3, glow=10, glowcol='#E0622A', shadow=10) for l in lines]
            tot = sum(t.shape[0] for t in tiles) + 6 * (len(tiles) - 1); y = 540 - tot / 2
            for t in tiles:
                s = 0.94 + 0.06 * a; t2 = cv2.resize(t, None, fx=s, fy=s)
                blend(fr, t2, 960 - t2.shape[1] / 2, y, a); y += t.shape[0] + 6
    if 'sub' in hud:   # barra de subtítulo
        txt = hud['sub']
        t = text_tile(txt, 'isb', 40, '#FFFFFF')
        w = t.shape[1] + 80; x0 = int(960 - w / 2); y0 = 980
        ov = fr.copy(); cv2.rectangle(ov, (x0, y0), (x0 + w, y0 + 74), (20, 12, 19), -1); cv2.addWeighted(ov, .82, fr, .18, 0, dst=fr)
        cv2.rectangle(fr, (x0, y0), (x0 + w, y0 + 74), (70, 55, 66), 2)
        blend(fr, t, 960 - t.shape[1] / 2, y0 + 37 - t.shape[0] / 2)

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
        cv2.ellipse(img, (int(x * 1.1), int(self.y * 1.1 + 4)), (int(55 * self.s), int(9 * self.s)), 0, 0, 360, (20, 12, 16), -1) if not self.dim else None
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
        if not self.dim: cv2.ellipse(img, (int(self.x * 1.1), int(self.y * 1.1 + 4)), (int(55 * self.s), int(9 * self.s)), 0, 0, 360, (20, 12, 16), -1)
        blend(img, sp['img'], self.x * 1.1 + sp['ox'], self.y * 1.1 + sp['oy'] + bob, a)

# ---------- camada estática animada (pop/fade/up/wipe) ----------
class Layer:
    def __init__(self, tile, t_in=0.0, anim='fade', dur=0.35, world=True, t_out=None, drift=(0, 0)):
        self.tile = tile; self.t_in = t_in; self.anim = anim; self.dur = dur; self.world = world; self.t_out = t_out; self.drift = drift
    def draw(self, img, lt, dur_shot):
        if self.tile is None or lt < self.t_in: return
        if self.t_out is not None and lt > self.t_out + .25: return
        im, x, y = self.tile['img'], self.tile['x'], self.tile['y']
        p = (lt - self.t_in) / self.dur
        a = ease(p)
        if self.t_out is not None and lt > self.t_out: a *= 1 - ease((lt - self.t_out) / .25)
        x += self.drift[0] * lt; y += self.drift[1] * lt
        if self.anim == 'pop' or self.anim == 'stamp':
            s = (0.6 + 0.4 * eob(p)) if self.anim == 'pop' else (1.35 - 0.35 * ease(p * 1.4))
            if abs(s - 1) > .005:
                h, w = im.shape[:2]; im2 = cv2.resize(im, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_LINEAR)
                blend(img, im2, x + w / 2 - im2.shape[1] / 2, y + h / 2 - im2.shape[0] / 2, a); return
        elif self.anim == 'slam':
            s = 1 + 1.1 * (1 - ease(p)); a = min(1.0, (lt - self.t_in) / 0.06)
            h, w = im.shape[:2]; im2 = cv2.resize(im, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_LINEAR)
            blend(img, im2, x + w / 2 - im2.shape[1] / 2, y + h / 2 - im2.shape[0] / 2, a); return
        elif self.anim == 'up':
            y += (1 - ease(p)) * 50
        elif self.anim == 'left':
            x -= (1 - ease(p)) * 80
        elif self.anim == 'wipe':
            w = im.shape[1]; cw = max(1, int(w * ease(p)))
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
    fr = cv2.add(fr, gp); fr = cv2.subtract(fr, gn)
    return fr

# ---------- plano ----------
class Shot:
    def __init__(self, t0, t1, plate, layers=(), screen=(), cam=(1.0, 1.06, (.5, .5), (.5, .5)), hud=None, flash=False, name='', sfx=()):
        self.t0, self.t1, self.plate, self.layers, self.screen, self.cam, self.hud, self.flash, self.name, self.sfx = t0, t1, plate, list(layers), list(screen), cam, hud, flash, name, list(sfx)
    def frame(self, lt, fi, cam=None, camp=None, flash=True):
        dur = self.t1 - self.t0
        world = self.plate.copy()
        for L in self.layers: L.draw(world, lt, dur)
        if cam is None and getattr(self, 'campath', None):
            z, cx, cy = campath_at(self.campath, lt / max(dur, .01)); cx *= world.shape[1]; cy *= world.shape[0]
        else:
            z0, z1, c0, c1 = cam or self.cam; p = ease(lt / max(dur, .01)) if camp is None else ease(camp)
            z = lerp(z0, z1, p); cx = lerp(c0[0], c1[0], p) * world.shape[1]; cy = lerp(c0[1], c1[1], p) * world.shape[0]
        sw = world.shape[1] / z; sh = sw * 9 / 16
        if sh > world.shape[0] / z: sh = world.shape[0] / z; sw = sh * 16 / 9
        x0 = min(max(cx - sw / 2, 0), world.shape[1] - sw); y0 = min(max(cy - sh / 2, 0), world.shape[0] - sh)
        sx = W / sw
        M = np.float32([[sx, 0, -x0 * sx], [0, sx, -y0 * sx]])
        fr = cv2.warpAffine(world, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        for L in self.screen: L.draw(fr, lt, dur)
        draw_hud(fr, self.hud, lt)
        if self.flash and flash and lt < 0.2:
            a = 1 - lt / 0.2; cv2.addWeighted(np.full_like(fr, 255), a * .85, fr, 1 - a * .85, 0, dst=fr)
        return post(fr, fi)

class SubShot:
    def __init__(self, parent, t0, t1, cam):
        self.parent, self.t0, self.t1, self.cam = parent, t0, t1, cam
        self.name = parent.name; self.sfx = []; self.flash = False
    def frame(self, lt, fi):
        off = self.t0 - self.parent.t0
        return self.parent.frame(lt + off, fi, cam=self.cam, camp=lt / max(.01, self.t1 - self.t0), flash=False)

PUNCH = [(1.22, 1.28, (.42, .52), (.44, .52)), (1.28, 1.22, (.58, .5), (.56, .5)), (1.15, 1.2, (.5, .42), (.5, .45)),
         (1.3, 1.36, (.5, .55), (.5, .55)), (1.18, 1.12, (.38, .5), (.42, .5)), (1.25, 1.3, (.62, .45), (.6, .47))]
def campath_at(K, u):
    """Catmull-Rom sobre fotogramas clave (z, cx, cy) repartidos en 0..1: movimiento continuo, sin saltos."""
    n = len(K) - 1; u = min(max(u, 0.0), 1.0) * n; i = min(int(u), n - 1); t = u - i
    P = [K[max(0, i - 1)], K[i], K[i + 1], K[min(n, i + 2)]]
    t2, t3 = t * t, t * t * t
    return tuple(.5 * (2 * P[1][j] + (-P[0][j] + P[2][j]) * t + (2 * P[0][j] - 5 * P[1][j] + 4 * P[2][j] - P[3][j]) * t2 + (-P[0][j] + 3 * P[1][j] - 3 * P[2][j] + P[3][j]) * t3) for j in range(3))

def split_long(shots, maxd=4.6, target=3.5):
    """Planos largos: en vez de cortes de zoom (se veían como saltos), un recorrido de cámara continuo y suave."""
    import random as _r
    out = []
    for k, s in enumerate(shots):
        d = s.t1 - s.t0
        if d <= maxd or getattr(s, 'real', None) or getattr(s, 'nosplit', False):
            out.append(s); continue
        n = int(math.ceil(d / target)); rr = _r.Random(int(s.t0 * 100))
        z0, z1, c0, c1 = s.cam
        K = [(z0, c0[0], c0[1])]
        for i in range(1, n + 1):
            zz = 1.05 + rr.uniform(0, .06) if i % 2 else 1.0 + rr.uniform(.01, .04)
            K.append((zz, .5 + rr.uniform(-.025, .025), .5 + rr.uniform(-.02, .02)))
        s.campath = K
        out.append(s)
    return out

def split_long_old(shots, maxd=4.6, target=3.5):
    out = []; k = 0
    for s in shots:
        d = s.t1 - s.t0
        if d <= maxd or getattr(s, 'real', None) or getattr(s, 'nosplit', False):
            out.append(s); continue
        n = int(math.ceil(d / target)); step = d / n
        s.t1_full = s.t1
        for i in range(n):
            a, b = s.t0 + i * step, s.t0 + (i + 1) * step
            if i == 0:
                first = SubShot(s, a, b, s.cam); first.flash = s.flash; first.frame = (lambda ss=s, A=a, B=b: (lambda lt, fi: ss.frame(lt, fi, camp=lt / (B - A) * 0.6)))()
                out.append(first)
            else:
                out.append(SubShot(s, a, b, PUNCH[k % len(PUNCH)] if i % 2 == 1 else s.cam)); k += 1
    return out

FX = [None]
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
        if FX[0] is not None: fr = FX[0](fr, t)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    return n

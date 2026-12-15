# Motor de render Ils l'ont cherché (FR) — HUMANO 2.0 en azul eléctrico + frambuesa. Basado en el de Bem Feito (canales/pt), recoloreado.
import math, random, io, subprocess, json, os, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
# ---------- rig HUMANO 2.0 recolorido (person, bust, lamp, parts, make_neural, neural_svg, DEFS, wrap...) ----------
os.chdir(os.path.join(HERE, '..'))
_src = open(os.path.join(HERE, '..', 'ilc.py')).read()
_src = _src[:_src.index('BLEU="#3f6fff"')]           # solo recolor + exec del rig
_src = _src.replace("HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)", "")
exec(_src)
os.chdir(HERE)
W, H = 1920, 1080
WW, WH = 2112, 1188          # mundo (overscan p/ câmera)
FPS = 30
BLEU = "#3f6fff"; AZUL = "#4f7dff"; FRAMB = "#ff3d7f"; HIELO = "#8fb0ff"; BRILLO = "#dce6ff"; VERDE = "#26d07c"; VIOLETA = "#7b5cff"; CIAN = "#3de0ff"; LIMON = "#ffe14d"
CREMA = "#ede6d6"; TXT = "#f4f1ff"; DARK = "#04050d"
GREEN = BLEU; CORAL = FRAMB; MENTA = AZUL; LIMA = LIMON
GREYS = ['#2b3160', '#333a6e', '#262c58', '#3a4278']

FONTS = {
    'anton': '/root/.fonts/LeagueGothic.ttf',   # nombre heredado: aquí es League Gothic
    'sgb': '/root/.fonts/Sora-Bold.ttf',
    'sg': '/root/.fonts/Sora-SemiBold.ttf',
    'pm': '/root/.fonts/RockSalt.ttf',
    'serif': '/root/.fonts/PlayfairDisplay-BoldItalic.ttf',
    'mont': '/root/.fonts/Sora-ExtraBold.ttf',
}
_VARMAP = {('mont', 'Bold'): 'sgb', ('mont', 'SemiBold'): 'sg'}
_fc = {}
def font(name, size, var=None):
    k = (name, size, var)
    if k not in _fc:
        f = ImageFont.truetype(FONTS[_VARMAP.get((name, var), name)], size)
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
        p = os.path.join(HERE, '..', '..', 'texturas', {'mapa': 'fond_nuit.png', 'papel': 'fond_papier.png', 'filme': 'fond_film.png', 'noir': 'fond_noir.png', 'grille': 'fond_grille.png'}[name])
        TEX[name] = cv2.resize(cv2.imread(p), (WW, WH), interpolation=cv2.INTER_CUBIC)
    return TEX[name]

def blend(dst, tile, x, y, a=1.0):
    if tile is None or a <= 0.003: return
    h, w = tile.shape[:2]
    # posición subpíxel: los elementos que se mueven despacio no avanzan a saltos de 1 px (se ven fluidos)
    fx, fy = x - math.floor(x), y - math.floor(y)
    if (fx > .08 or fy > .08) and h * w <= 900 * 900 and tile.shape[2] == 4:
        M = np.float32([[1, 0, fx], [0, 1, fy]])
        tile = cv2.warpAffine(tile, M, (w + 1, h + 1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        h, w = tile.shape[:2]
    x, y = int(math.floor(x)), int(math.floor(y))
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
import re as _re
_NUMR = _re.compile(r'(\d[\d ]*(?:,\d+)?)')
def _roll(txt, p):
    m = _NUMR.search(txt)
    if not m or p >= 1: return txt
    num = m.group(1).replace(' ', ''); dec = len(num.split(',')[1]) if ',' in num else 0
    v = float(num.replace(',', '.')) * (1 - (1 - max(0, min(1, p))) ** 3)
    s = f'{v:,.{dec}f}'.replace(',', ' ').replace('.', ',')
    return txt[:m.start()] + s + txt[m.end():]
_tc = {}
_nd = {}
def _missing(f, ch):
    # True si la fuente no tiene el glifo (se dibuja la caja .notdef)
    if ch == ' ': return False
    if f not in _nd: _nd[f] = bytes(f.getmask('\uffff'))
    return bytes(f.getmask(ch)) == _nd[f]
_fbc = {}
def _fallback(size, fname):
    k = (size, fname)
    if k not in _fbc: _fbc[k] = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(size * (.78 if fname == 'anton' else .92)))
    return _fbc[k]
def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def text_tile(txt, fname, size, color=TXT, spacing=0, glow=0, glowcol=None, var=None, stroke=0, strokecol='#000000', shadow=0, crop='xy'):
    key = (txt, fname, size, color, spacing, glow, glowcol, var, stroke, shadow, crop)
    if key in _tc: return _tc[key]
    f = font(fname, size, var)
    d = ImageDraw.Draw(Image.new('RGBA', (4, 4)))
    fb = _fallback(size, fname)
    fonts = [fb if _missing(f, ch) else f for ch in txt]
    ws = [d.textlength(ch, font=ff) for ch, ff in zip(txt, fonts)]
    tw = int(sum(ws) + spacing * max(0, len(txt) - 1)) + 2 * (glow * 3 + stroke + 20 + shadow)
    asc, desc = f.getmetrics(); th = asc + desc + 2 * (glow * 3 + stroke + 20 + shadow)
    pad = glow * 3 + stroke + 20
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); x = pad
    col = hexrgb(color) + (255,)
    for ch, w, ff in zip(txt, ws, fonts):
        dy = 0 if ff is f else int(size * {'anton': .18, 'pm': .55}.get(fname, .0))
        dr.text((x, pad + dy), ch, font=ff, fill=col, stroke_width=stroke, stroke_fill=hexrgb(strokecol) + (255,)); x += w + spacing
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(shadow)).point(lambda v: int(v * .8)))
        base = Image.new('RGBA', im.size, (0, 0, 0, 0)); base.alpha_composite(sh, (0, shadow // 2)); base.alpha_composite(im); im = base
    if glow:
        g = Image.new('RGBA', im.size, hexrgb(glowcol or color) + (0,))
        g.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(glow)).point(lambda v: min(255, int(v * 1.7))))
        base = Image.new('RGBA', im.size, (0, 0, 0, 0)); base.alpha_composite(g); base.alpha_composite(g); base.alpha_composite(im); im = base
    bb = im.getbbox() or (0, 0, 1, 1)
    if crop == 'x': bb = (bb[0], 0, bb[2], im.height)
    im = im.crop(bb)
    arr = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
    _tc[key] = arr
    return arr

# ---------- HUD (estilo HUMANO 2.0, verde) ----------
def hud_counter_tiles(big, cap):
    return (text_tile(big, 'anton', 150, '#ff5c96', 3, glow=10, glowcol='#ff2878'),
            text_tile(cap, 'sgb', 24, '#eef2ff', 7))
def hud_lower_tiles(title, sub):
    return (text_tile(title, 'mont', 42, '#f4f1ff', 4), text_tile(sub, 'sgb', 20, '#aabeff', 6))
def hud_corner_tile(t): return text_tile(t, 'sgb', 22, '#8fb0ff', 6)

def draw_hud(fr, hud, lt):
    """hud: dict com chaves opcionais counter=(big,cap,t0,cy|None), lower=(title,sub,t0), corner=(txt,t0), title=(txt,t0)"""
    if not hud: return
    if 'lower' in hud:
        ti, su = hud_lower_tiles(hud['lower'][0], hud['lower'][1]); a = ease((lt - hud['lower'][2]) / 0.4); dx = (1 - a) * -40
        if a > 0:
            (cv2.rectangle(fr, (int(70 + dx), 905), (int(76 + dx), 1000), (255, 125, 79, 255)[:fr.shape[2]], -1), cv2.circle(fr, (int(73 + dx), 902), 11, (127, 61, 255, 255)[:fr.shape[2]], -1, cv2.LINE_AA)) if a > .5 else None
            blend(fr, ti, 92 + dx, 912, a); blend(fr, su, 94 + dx, 912 + ti.shape[0] + 10, a * .9)
    if 'corner' in hud:
        t = hud_corner_tile(hud['corner'][0]); a = ease((lt - hud['corner'][1]) / 0.4)
        blend(fr, t, 1850 - t.shape[1], 66, a)
    for key in ('counter', 'counter2'):
        if key in hud:
            c = hud[key]; big = c[0]
            if callable(big): big = big(lt)
            else: big = _roll(big, (lt - c[2]) / .8)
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
            tiles = [text_tile(l, 'anton', 170, '#ffffff', 3, glow=10, glowcol='#4f7dff', shadow=10) for l in lines]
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
        cv2.ellipse(img, (int(x * 1.1), int(self.y * 1.1 + 4)), (int(55 * self.s), int(9 * self.s)), 0, 0, 360, (14, 8, 6), -1) if not self.dim else None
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
        if not self.dim: cv2.ellipse(img, (int(self.x * 1.1), int(self.y * 1.1 + 4)), (int(55 * self.s), int(9 * self.s)), 0, 0, 360, (14, 8, 6), -1)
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
def split_long(shots, maxd=4.6, target=3.5):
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

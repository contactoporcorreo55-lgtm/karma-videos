# Motion graphics de Selbst Schuld: capa que se aplica encima de cualquier guion de planos.
#   apply(shots, words, hook_end)  -> añade partículas, rayos, brillo, trazos, tipografía cinética, mapa vivo
#   make_fx(shots)                 -> transiciones animadas en cada corte + sacudida en impactos (post por cuadro)
import math, random, numpy as np, cv2
import engine
from engine import W, H, WW, WH, Layer, Fn, text_tile, ease, eob, hexrgb
S = WW / 1920.0
RNG = random.Random(7)

def bgr(h): r, g, b = hexrgb(h); return (b, g, r)

# ---------------------------------------------------------------- sprites
def _glow(r, col, core=1.0):
    d = 2 * r + 1; yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    f = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / r, 0, 1) ** 2.2 * core
    return (f[..., None] * np.array(bgr(col), np.float32)).astype(np.uint8)
SPR = {k: _glow(r, c) for k, (r, c) in {'s': (5, '#F3D9A4'), 'm': (9, '#D9A657'), 'l': (16, '#E0622A')}.items()}

def add_sprite(img, spr, x, y, a=1.0):
    h, w = spr.shape[:2]; x0, y0 = int(x - w / 2), int(y - h / 2)
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(img.shape[1], x0 + w), min(img.shape[0], y0 + h)
    if xb <= xa or yb <= ya: return
    s = spr[ya - y0:yb - y0, xa - x0:xb - x0]
    if a < .99: s = (s.astype(np.float32) * a).astype(np.uint8)
    cv2.add(img[ya:yb, xa:xb], s, dst=img[ya:yb, xa:xb])

# ---------------------------------------------------------------- partículas doradas (pantalla)
def particles(n=30, seed=0, rise=40):
    r = random.Random(seed)
    P = [(r.uniform(0, W), r.uniform(0, H), r.uniform(.4, 1.0), r.choice('ssm'), r.uniform(0, 6.28), r.uniform(.6, 1.4)) for _ in range(n)]
    def f(img, lt, dur):
        for x, y, sp, k, ph, amp in P:
            yy = (y - lt * rise * sp) % (H + 40) - 20; xx = x + 18 * amp * math.sin(lt * .8 * sp + ph)
            add_sprite(img, SPR[k], xx, yy, .55 + .45 * math.sin(lt * 2.3 + ph))
    return Fn(f, world=False)

# ---------------------------------------------------------------- rayos girando detrás de un objeto (mundo)
_RAYS = {}
def _rays_img(R, col):
    k = (R, col)
    if k not in _RAYS:
        im = np.zeros((2 * R, 2 * R), np.float32); yy, xx = np.mgrid[-R:R, -R:R]
        ang = np.arctan2(yy, xx); rad = np.sqrt(xx ** 2 + yy ** 2) / R
        im = (np.clip(np.cos(ang * 14), 0, 1) ** 6) * np.clip(1 - rad, 0, 1) ** 1.4
        im += np.clip(1 - rad * 1.6, 0, 1) ** 2 * .6
        _RAYS[k] = (im[..., None] * np.array(bgr(col), np.float32) * .55).astype(np.uint8)
    return _RAYS[k]
def rays(cx, cy, R=520, col='#D9A657', t_in=0.0, speed=9):
    base = _rays_img(int(R * S), col); h = base.shape[0]
    def f(img, lt, dur):
        if lt < t_in: return
        a = min(1.0, (lt - t_in) / .5)
        M = cv2.getRotationMatrix2D((h / 2, h / 2), lt * speed, 1.0)
        r = cv2.warpAffine(base, M, (h, h))
        if a < 1: r = (r.astype(np.float32) * a).astype(np.uint8)
        x0, y0 = int(cx * S - h / 2), int(cy * S - h / 2)
        xa, ya = max(0, x0), max(0, y0); xb, yb = min(img.shape[1], x0 + h), min(img.shape[0], y0 + h)
        cv2.add(img[ya:yb, xa:xb], r[ya - y0:yb - y0, xa - x0:xb - x0], dst=img[ya:yb, xa:xb])
    fn = Fn(f, world=True); fn.sfx = [('shimmer', t_in)]; return fn

# ---------------------------------------------------------------- brillo que recorre un objeto (usa el alfa de su capa)
def sheen(layer, period=2.6, t_first=.5):
    t = layer.tile; m = t['img'][..., 3].astype(np.float32) / 255.0; h, w = m.shape
    xx = np.arange(w, dtype=np.float32)[None, :] + np.arange(h, dtype=np.float32)[:, None] * .6
    def f(img, lt, dur):
        if lt < max(t_first, layer.t_in + .4): return
        ph = ((lt - t_first) % period) / .7
        if ph > 1: return
        c = -0.3 * w + ph * 1.6 * w
        band = np.exp(-((xx - c) / (w * .07)) ** 2) * m * 150
        x0, y0 = t['x'], t['y']; roi = img[y0:y0 + h, x0:x0 + w]
        if roi.shape[:2] != band.shape: return
        cv2.add(roi, cv2.merge([band.astype(np.uint8)] * 3), dst=roi)
    fn = Fn(f, world=True); t0_ = max(t_first, layer.t_in + .4); fn.sfx = [('sparkle', t0_ + k * period) for k in range(6)]; return fn

# ---------------------------------------------------------------- trazos que se dibujan (pantalla)
def draw_ellipse(cx, cy, rx, ry, t_in, col='#CE3859', dur=.45, rot=-6, th=9):
    def f(img, lt, d):
        if lt < t_in: return
        p = ease((lt - t_in) / dur); end = int(-30 + 380 * p)
        cv2.ellipse(img, (int(cx), int(cy)), (int(rx), int(ry)), rot, -30, end, bgr('#000000'), th + 8, cv2.LINE_AA)
        cv2.ellipse(img, (int(cx), int(cy)), (int(rx), int(ry)), rot, -30, end, bgr(col), th, cv2.LINE_AA)
    fn = Fn(f, world=False); fn.sfx = [('marker', t_in)]; return fn
def underline(x0, x1, y, t_in, col='#D9A657', dur=.35, th=12):
    def f(img, lt, d):
        if lt < t_in: return
        p = ease((lt - t_in) / dur); xe = int(x0 + (x1 - x0) * p)
        for k, (yo, tt) in enumerate(((0, th), (16, th // 2))):
            xs = int(x0 + 30 * k); xe2 = int(xs + (xe - x0) * (1 - .15 * k))
            if xe2 > xs:
                cv2.line(img, (xs, y + yo), (xe2, y + yo - 6 * k), bgr('#000000'), tt + 6, cv2.LINE_AA)
                cv2.line(img, (xs, y + yo), (xe2, y + yo - 6 * k), bgr(col), tt, cv2.LINE_AA)
    fn = Fn(f, world=False); fn.sfx = [('marker', t_in)]; return fn
def arrow(p0, p1, t_in, col='#F3D9A4', dur=.4, th=10, bend=-120):
    (x0, y0), (x1, y1) = p0, p1; mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + bend
    pts = [((1 - s) ** 2 * x0 + 2 * (1 - s) * s * mx + s * s * x1, (1 - s) ** 2 * y0 + 2 * (1 - s) * s * my + s * s * y1) for s in np.linspace(0, 1, 40)]
    def f(img, lt, d):
        if lt < t_in: return
        p = ease((lt - t_in) / dur); k = max(2, int(len(pts) * p))
        q = np.array(pts[:k], np.int32)
        cv2.polylines(img, [q], False, bgr('#000000'), th + 6, cv2.LINE_AA); cv2.polylines(img, [q], False, bgr(col), th, cv2.LINE_AA)
        if p > .95:
            (ax, ay), (bx, by) = pts[-4], pts[-1]; a = math.atan2(by - ay, bx - ax)
            for s in (-1, 1):
                hx, hy = bx - 40 * math.cos(a + s * .5), by - 40 * math.sin(a + s * .5)
                cv2.line(img, (int(bx), int(by)), (int(hx), int(hy)), bgr(col), th, cv2.LINE_AA)
    return Fn(f, world=False)

def brackets(cx, cy, w, h, t_in, col='#F3D9A4', dur=.3, th=8, L=70):
    def f(img, lt, d):
        if lt < t_in: return
        p = ease((lt - t_in) / dur); g = int(40 * (1 - p)); ll = int(L * p)
        for sx in (-1, 1):
            for sy in (-1, 1):
                x = int(cx + sx * (w / 2 + g)); y = int(cy + sy * (h / 2 + g))
                for (a, b) in (((x, y), (x - sx * ll, y)), ((x, y), (x, y - sy * ll))):
                    cv2.line(img, a, b, bgr('#000000'), th + 6, cv2.LINE_AA); cv2.line(img, a, b, bgr(col), th, cv2.LINE_AA)
    fn = Fn(f, world=False); fn.sfx = [('marker', t_in)]; return fn
def marker_bar(x0, x1, y, h, t_in, col='#E0622A', dur=.35):
    def f(img, lt, d):
        if lt < t_in: return
        p = ease((lt - t_in) / dur); xe = int(x0 + (x1 - x0) * p)
        if xe <= x0: return
        roi = img[int(y - h / 2):int(y + h / 2), int(x0):xe]
        if roi.size: cv2.addWeighted(roi, .55, np.full_like(roi, bgr(col)), .45, 0, dst=roi)
    fn = Fn(f, world=False); fn.sfx = [('marker', t_in)]; return fn
def pulse_rings(cx, cy, t_in=0.0, col='#D9A657', R=380):
    def f(img, lt, d):
        if lt < t_in: return
        for k in range(3):
            ph = ((lt - t_in) * .6 + k / 3) % 1.0; r = int(R * (.3 + .9 * ph) * S); a = (1 - ph) * .9
            cv2.circle(img, (int(cx * S), int(cy * S)), r, tuple(int(c * a) for c in bgr(col)), max(2, int(5 * S)), cv2.LINE_AA)
    fn = Fn(f, world=True); fn.sfx = [('ping', t_in)]; return fn
def light_sweep(t_in=.3, period=3.2, col='#F3D9A4'):
    """Barrido de luz diagonal por toda la pantalla (pantalla)."""
    def f(img, lt, d):
        ph = ((lt - t_in) % period) / .9
        if lt < t_in or ph > 1: return
        off = int((ph * 1.4 - .2) * 2 * W); b = _band()[:, max(0, 3 * W - W - off):][:, :W]
        if b.shape[1] == W: cv2.addWeighted(img, 1, b, .35, 0, dst=img)
    return Fn(f, world=False)
def sparks(n=22, seed=0):
    r = random.Random(seed)
    P = [(r.uniform(0, W), r.uniform(0, H), r.uniform(0, 6.28), r.uniform(1.5, 3)) for _ in range(n)]
    def f(img, lt, d):
        for x, y, ph, sp in P:
            a = max(0, math.sin(lt * sp + ph)) ** 6
            if a > .05: add_sprite(img, SPR['s'], x, y, a)
    return Fn(f, world=False)

# ---------------------------------------------------------------- tipografía cinética
STOP = set('''der die das den dem des ein eine einen einem einer eines und oder aber nicht auch noch schon nur so wie was wer wo
ist sind war waren wird werden wurde hat haben hatte dass weil wenn dann denn doch mit von zu zum zur im in an am auf aus bei für über
unter nach vor bis um es er sie wir ihr ich du dir dich mich mir sich uns euch man hier dort jetzt heute dieser diese dieses diesem
genau einmal mehr sehr kein keine keinen eben also alles etwas dabei damit dafür daran darauf dort ganz immer wieder'''.split())
def key_words(words, a, b, k=3):
    c = [w for w in words if a + .15 <= w['s'] < b - .5]
    good = [w for w in c if not w['w'].startswith('-') and w['w'].strip('.,!?:;„“"…').upper() not in ('GEITO','PEF') and (w['w'].strip('.,!?:;„“"…').lower() not in STOP and len(w['w'].strip('.,!?:;„“"…')) >= 5) or any(ch.isdigit() for ch in w['w'])]
    good = sorted(sorted(good, key=lambda w: -len(w['w']))[:k], key=lambda w: w['s'])
    return good
def kinetic(sh, words, positions=((380, 400), (1540, 560), (380, 740)), size=130):
    out = []
    kw = key_words(words, sh.t0, sh.t1)
    for i, w in enumerate(kw):
        txt = w['w'].strip('.,!?:;„“"…').upper()
        col = '#F3D9A4' if i == len(kw) - 1 else '#FFFFFF'
        boxed = (int(sh.t0 * 10) % 2 == 1)
        t = text_tile(txt, 'bebas', size, '#0E0B09' if boxed else col, 0, glow=0 if boxed else 12, glowcol='#E0622A', shadow=0 if boxed else 10)
        if boxed:
            h_, w_ = t.shape[:2]; box = np.zeros((h_ + 30, w_ + 50, 4), np.uint8); box[..., :3] = bgr('#F3D9A4' if i == len(kw) - 1 else '#E0622A'); box[..., 3] = 255
            engine.blend(box, t, 25, 15); t = box
        if t.shape[1] > 600: t = cv2.resize(t, (600, int(t.shape[0] * 600 / t.shape[1])), interpolation=cv2.INTER_AREA)
        x, y = positions[i % len(positions)]
        out.append(Layer({'img': t, 'x': x - t.shape[1] / 2, 'y': y - t.shape[0] / 2}, w['s'] - sh.t0, 'slam', .16, world=False))
    return out

# ---------------------------------------------------------------- chips de palabras clave en huecos libres (densidad)
SPOTS = [(70, 60, 'l'), (1850, 60, 'r'), (70, 880, 'l'), (1850, 880, 'r'), (70, 470, 'l'), (1850, 470, 'r')]
def _occupied(sh):
    R = []
    for L in list(sh.screen):
        if isinstance(L, Layer) and L.tile is not None:
            h, w = L.tile['img'].shape[:2]; R.append((L.tile['x'], L.tile['y'], w, h))
    for L in list(sh.layers):
        if isinstance(L, Layer) and getattr(L, 'tile', None) is not None and L.tile['img'].shape[1] < WW * .9:
            h, w = L.tile['img'].shape[:2]; R.append((L.tile['x'] / S, L.tile['y'] / S, w / S, h / S))
    return R
def _free(rect, R, pad=30):
    x, y, w, h = rect
    return all(x + w + pad < a or a + c + pad < x or y + h + pad < b or b + d + pad < y for a, b, c, d in R)
_RECENT = []
FIX = {'PRAME': 'PRIME', 'PREM': 'PRIME', 'PRAIM': 'PRIME'}
def _screen_text(sh):
    import re
    t = ' '.join(getattr(L, 'svg', '') or '' for L in list(sh.layers) + list(sh.screen)) + ' ' + ' '.join(getattr(L, 'desc', '') or '' for L in sh.screen)
    t += ' ' + str(getattr(sh, 'title_txt', '')) + ' ' + str(getattr(sh, 'real', {}) or '')
    return ' '.join(re.findall(r'>([^<>]+)<', t)).upper() + ' ' + t.upper()
def noun_words(words, a, b, sh, k=2):
    c = [(i, w) for i, w in enumerate(words) if a + .15 <= w['s'] < b - .6]
    txt = _screen_text(sh); out = []
    for i, w in c:
        core = w['w'].strip('.,!?:;„“"…()')
        if not core or core.startswith('-') or '-' == core[-1]: continue
        prev = words[i - 1]['w'] if i else '.'
        digit = any(ch.isdigit() for ch in core)
        if not digit and (not core[0].isupper() or prev.rstrip()[-1:] in '.!?' or len(core) < 5 or core.lower() in STOP): continue
        if digit and len(core) < 3: continue
        u = FIX.get(core.upper(), core.upper())
        if u in txt or u in _RECENT or len(u) > 16 or any(o['w'] == u for o in out): continue
        out.append(dict(w, w=u))
    out = sorted(sorted(out, key=lambda w: -len(w['w']))[:k], key=lambda w: w['s'])
    for w in out: _RECENT.append(w['w']); del _RECENT[:-10]
    return out
def chips(sh, words, maxn=2, style=0):
    kw = noun_words(words, sh.t0, sh.t1, sh, k=maxn)
    if not kw: return []
    R = _occupied(sh); out = []
    for i, w in enumerate(kw):
        txt = w['w'].strip('.,!?:;„“"…').upper()
        if len(txt) > 16: continue
        col = ['#D9A657', '#E0622A', '#CE3859', '#1F9E6E'][(style + i) % 4]
        t = text_tile(txt, 'ixb', 44, '#FFF4E6', 3)
        h_, w_ = t.shape[:2]; box = np.zeros((h_ + 36, w_ + 64, 4), np.uint8); box[..., :3] = bgr('#17181B'); box[..., 3] = 235
        cv2.rectangle(box, (2, 2), (box.shape[1] - 3, box.shape[0] - 3), bgr(col) + (255,), 5, cv2.LINE_AA)
        engine.blend(box, t, 32, 18)
        for sx, sy, side in SPOTS:
            x = sx if side == 'l' else sx - box.shape[1]; rect = (x, sy, box.shape[1], box.shape[0])
            if _free(rect, R):
                R.append(rect)
                lay = Layer({'img': box, 'x': x, 'y': sy}, max(0, w['s'] - sh.t0), 'slam', .16, world=False); lay.desc = f'palabra clave «{txt}»'; out.append(lay); break
    return out

# ---------------------------------------------------------------- mapa vivo (mundo)
def map_life(sh):
    pins = getattr(sh, 'pins', []); routes = getattr(sh, 'routes', [])
    def f(img, lt, dur):
        for x, y, ti in pins:
            if lt < ti + .3: continue
            for k in range(2):
                ph = ((lt - ti) * .8 + k * .5) % 1.0
                r = int((20 + 80 * ph) * S); a = 1 - ph
                cv2.circle(img, (int(x * S), int(y * S)), r, tuple(int(c * a) for c in bgr('#F3D9A4')), max(1, int(4 * S)), cv2.LINE_AA)
        for x0, y0, mx, my, x1, y1, col, ti in routes:
            if lt < ti: continue
            for j in range(7):
                s = ((lt - ti) / 1.5 - j * .025) % 1.0
                px = (1 - s) ** 2 * x0 + 2 * (1 - s) * s * mx + s * s * x1; py = (1 - s) ** 2 * y0 + 2 * (1 - s) * s * my + s * s * y1
                add_sprite(img, SPR['l'] if j == 0 else SPR['m'], px * S, py * S, 1 - j / 7)
    fn = Fn(f, world=True); fn.sfx = [('ping', ti + .3) for _, _, ti in pins] + [('swish', r[7]) for r in routes]; return fn

def line_head(sh):
    P = sh.linepts
    def f(img, lt, dur):
        p = ease((lt - .3) / 1.6)
        if p <= 0: return
        seg = p * (len(P) - 1); i = min(int(seg), len(P) - 2); u = seg - i
        x = P[i][0] + (P[i + 1][0] - P[i][0]) * u; y = P[i][1] + (P[i + 1][1] - P[i][1]) * u
        add_sprite(img, SPR['l'], x * S, y * S, 1.0); add_sprite(img, SPR['l'], x * S, y * S, .8)
    return Fn(f, world=True)

# ---------------------------------------------------------------- aplicar a un guion de planos
DARK = {'stage', 'black', 'grid', 'product', 'closeup', 'iso', 'bars', 'line', 'quote', 'map', 'countdown', 'figs', 'city'}
HERO = ('#E8B83A', 'url(#mtn', 'fill="#CFE0F2"', 'money', '#c9a36a')
def _bbox_center(layer):
    t = layer.tile; h, w = t['img'].shape[:2]
    return (t['x'] + w / 2) / S, (t['y'] + h / 2) / S, max(w, h) / S

def apply(shots, words, hook_end=495.0):
    last = {'hero': None, 'call': None, 'amb': None}
    def pick(key, opts, k):
        r = random.Random(k * 7 + len(key)); o = [x for x in opts if x != last[key]] or opts
        c = r.choice(o); last[key] = c; return c
    for k, sh in enumerate(shots):
        kind = getattr(sh, 'kind', '')
        if kind == 'real': continue
        early = sh.t0 < hook_end
        dur = sh.t1 - sh.t0
        # ambiente: rota entre brasas doradas, destellos, barrido de luz
        if kind in DARK:
            amb = pick('amb', ['embers', 'sparks', 'sweep', 'embers2'], k)
            if amb == 'embers': sh.screen.insert(0, particles(34, seed=k))
            elif amb == 'embers2': sh.screen.insert(0, particles(18, seed=k, rise=90))
            elif amb == 'sparks': sh.screen.insert(0, sparks(26, k))
            else: sh.screen.insert(0, light_sweep(.4 + (k % 3) * .3))
        heroes = [L for L in sh.layers if isinstance(L, Layer) and getattr(L, 'svg', '') and L.tile is not None
                  and any(m in L.svg for m in ('#E8B83A', '#cfd8e6', 'Q90,-60 90,10', '#D52B1E', '<!--hero-->'))]
        bars = [L for L in sh.layers if getattr(L, 'svg', '') and '#E8B83A' in L.svg and L.tile is not None]
        for b in bars: sh.layers.append(sheen(b, period=2.2 + (k % 4) * .4))
        if kind in ('product', 'grid', 'black', 'stage', 'figs', 'paper') and heroes:
            cx, cy, sz = _bbox_center(heroes[0])
            h = pick('hero', ['rays', 'rings', 'rays_fast', 'none'], k)
            if h == 'rays': sh.layers.insert(0, rays(cx, cy, min(700, max(380, sz * .75)), t_in=heroes[0].t_in))
            elif h == 'rays_fast': sh.layers.insert(0, rays(cx, cy, min(800, max(420, sz * .85)), col='#E0622A', t_in=heroes[0].t_in, speed=-16))
            elif h == 'rings': sh.layers.insert(0, pulse_rings(cx, cy, heroes[0].t_in + .1, R=min(520, max(300, sz * .6))))
        if kind == 'map': sh.layers.append(map_life(sh))
        if kind == 'grid': sh.screen.insert(0, scanline(k))
        if kind == 'paper':
            sh.screen.insert(0, particles(12, seed=k, rise=30))
            sh.screen.insert(1, tape(k))
        if kind in ('figs', 'city'): sh.screen.insert(0, sparks(16, k))
        if kind == 'line' and hasattr(sh, 'linepts'): sh.layers.append(line_head(sh))
        hud = sh.hud or {}
        if kind == 'black' and 'counter' in hud:
            c = pick('call', ['under', 'brack', 'bar'], k); y = int(hud['counter'][3])
            sh.screen.append(underline(560, 1360, y + 110, 1.4) if c == 'under' else brackets(960, y, 820, 200, 1.2) if c == 'brack' else marker_bar(520, 1400, y + 120, 26, 1.3))
        elif kind == 'black' and getattr(sh, 'big', None) and sh.big[0]:
            big, size, by, hs = sh.big
            w_ = min(1700, text_tile(big, 'bebas', size, '#FFFFFF').shape[1])
            c = pick('call', ['under', 'brack', 'bar'], k)
            if c == 'under': sh.screen.append(underline(int(960 - w_ / 2), int(960 + w_ / 2), int(by + size * .40), .55, col='#E0622A'))
            elif c == 'brack': sh.screen.append(brackets(960, by, w_, size * .75, .5))
            else: sh.screen.append(marker_bar(int(960 - w_ / 2 - 20), int(960 + w_ / 2 + 20), int(by + size * .38), 22, .5))
        if kind == 'iso': sh.screen.append(draw_ellipse(1520, 540, 320, 270, min(dur - .6, 1.9), col='#CE3859') if k % 2 else brackets(1520, 540, 560, 480, min(dur - .6, 1.7)))
        if kind == 'quote': sh.screen.append(underline(420, 1500, 745, .9, col='#D9A657', th=8) if k % 2 else marker_bar(400, 1520, 742, 18, .9, col='#D9A657'))
        if kind == 'headline': sh.screen.append(draw_ellipse(960, 480, 600, 150, 1.0, col='#CE3859', rot=-3) if k % 2 else brackets(960, 480, 1150, 260, .9, col='#CE3859'))
        if kind == 'chapter': sh.screen.append(underline(560, 1360, 655, .9, col='#E0622A') if k % 2 else marker_bar(540, 1380, 650, 24, .9))
        if kind == 'closeup': sh.screen += kinetic(sh, words)
        elif CHIPS[0] and dur > 2.2 and not getattr(sh, 'nochips', False): sh.screen += chips(sh, words, 2 if dur > 5.5 else 1, k)
    return shots
CHIPS = [False]

def enrich_real(shots, words):
    """Huecos del editor: además del texto principal, palabras clave que entran con la voz (van en la pista de overlays)."""
    for k, sh in enumerate(shots):
        if getattr(sh, 'kind', '') != 'real': continue
        sh.screen += chips(sh, words, 2 if sh.t1 - sh.t0 > 5.5 else 1, k + 1)
    return shots

# ---------------------------------------------------------------- transiciones + sacudida (post por cuadro)
_BAND = None
def _band():
    global _BAND
    if _BAND is None:
        xx = np.arange(3 * W, dtype=np.float32)[None, :] + np.arange(H, dtype=np.float32)[:, None] * .45
        g = np.exp(-((xx - 1.5 * W) / 260.0) ** 2)
        _BAND = (g[..., None] * np.array(bgr('#F3B45A'), np.float32)).astype(np.uint8)
    return _BAND
def make_fx(shots, karma_times=()):
    cuts = []; imp = []
    for i, sh in enumerate(shots[1:], 1):
        pool = ['whip', 'zoom', 'gold', 'slide', 'flash', 'iris', 'shutter', 'spin', 'whipv']
        rr = random.Random(i * 13); cand = [p for p in pool if not cuts or p not in [c[1] for c in cuts[-2:]]]
        cuts.append((sh.t0, 'glitch' if any(abs(sh.t0 - kt) < .2 for kt in karma_times) else rr.choice(cand),
                     1 if i % 2 else -1, getattr(shots[i - 1], 'kind', '') == 'real', getattr(sh, 'kind', '') == 'real'))
        if getattr(sh, 'flash', False): imp.append(sh.t0)
        for L in list(sh.screen) + list(sh.layers):
            if isinstance(L, Layer) and L.anim in ('stamp', 'slam') and L.tile is not None: imp.append(sh.t0 + L.t_in)
    imp = sorted(imp); imp2 = []
    for t in imp:
        if not imp2 or t - imp2[-1] > .8: imp2.append(t)
    cuts.sort(); ct = np.array([c[0] for c in cuts]); it = np.array(imp2)
    rng = np.random.default_rng(3)
    def fx(fr, t):
        # sacudida
        if len(it):
            j = np.searchsorted(it, t) - 1
            if j >= 0 and t - it[j] < .35:
                a = 16 * (1 - (t - it[j]) / .35) ** 2
                M = np.float32([[1, 0, a * math.sin(t * 95)], [0, 1, a * math.cos(t * 71)]])
                fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        if not len(ct): return fr
        j = int(np.argmin(np.abs(ct - t))); T0, typ, sg, prev_real, next_real = cuts[j]
        d = t - T0; win = .25 if typ == 'glitch' else .13
        if abs(d) >= win: return fr
        w = 1 - abs(d) / win
        if typ == 'whip':
            sh_ = sg * w * 260 * (1 if d < 0 else -1)
            M = np.float32([[1, 0, sh_], [0, 1, 0]]); fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
            k = int(w * 110) | 1
            if k > 1: fr = cv2.blur(fr, (k, 1))
        elif typ == 'zoom':
            s = 1 + .28 * w; M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s); fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
            k = int(w * 18) | 1
            if k > 1: fr = cv2.blur(fr, (k, k))
        elif typ == 'gold':
            off = int((.5 + d / win * .5) * 2 * W); b = _band()[:, max(0, 3 * W - W - off):][:, :W]
            if b.shape[1] == W: fr = cv2.add(fr, b)
        elif typ == 'flash':
            fr = cv2.addWeighted(fr, 1 - .75 * w, np.full_like(fr, 255), .75 * w, 0)
        elif typ == 'whipv':
            sh_ = sg * w * 200 * (1 if d < 0 else -1); M = np.float32([[1, 0, 0], [0, 1, sh_]]); fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
            k = int(w * 90) | 1
            if k > 1: fr = cv2.blur(fr, (1, k))
        elif typ == 'slide':
            off = int(w * 300 * sg * (1 if d < 0 else -1)); M = np.float32([[1, 0, off], [0, 1, 0]])
            fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_CONSTANT, borderValue=bgr('#0E0B09'))
            x = W // 2 + off * 2; cv2.line(fr, (x, 0), (x, H), bgr('#D9A657'), 10, cv2.LINE_AA)
        elif typ == 'iris':
            r = int((1 - w) * 1150); mask = np.zeros((H, W), np.uint8); cv2.circle(mask, (W // 2, H // 2), max(r, 1), 255, -1, cv2.LINE_AA)
            dark = np.full_like(fr, bgr('#0E0B09')); fr = np.where(mask[..., None] > 0, fr, dark)
            cv2.circle(fr, (W // 2, H // 2), max(r, 1), bgr('#D9A657'), 8, cv2.LINE_AA)
        elif typ == 'shutter':
            n = 8; hh = H // n; cov = int(hh * w)
            for b in range(n):
                y0 = b * hh + (0 if b % 2 else hh - cov); fr[y0:y0 + cov] = bgr('#17181B')
        elif typ == 'spin':
            M = cv2.getRotationMatrix2D((W / 2, H / 2), sg * 9 * w * (1 if d < 0 else -1), 1 + .2 * w); fr = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
            k = int(w * 14) | 1
            if k > 1: fr = cv2.blur(fr, (k, k))
        elif typ == 'glitch':
            dx = int(30 * w * (1 if rng.random() > .5 else -1)); b, g, r = cv2.split(fr)
            fr = cv2.merge([np.roll(b, dx, 1), g, np.roll(r, -dx, 1)])
            for _ in range(int(6 * w)):
                y0 = int(rng.integers(0, H - 60)); hh = int(rng.integers(10, 60)); fr[y0:y0 + hh] = np.roll(fr[y0:y0 + hh], int(rng.integers(-120, 120)), 1)
        return fr
    fx.cuts = cuts
    return fx


def tape(k):
    """Cinta adhesiva en las esquinas del papel (decoración de marca)."""
    im = np.zeros((H, W, 4), np.uint8); col = bgr('#D9A657')
    for (cx, cy, ang) in ((150, 150, -35), (W - 150, 150, 35), (150, H - 120, 35), (W - 150, H - 120, -35))[: 2 + k % 3]:
        box = cv2.boxPoints(((cx, cy), (230, 56), ang)).astype(np.int32)
        cv2.fillPoly(im, [box], col + (150,), cv2.LINE_AA)
    lay = Layer({'img': im, 'x': 0, 'y': 0}, .05, 'fade', .3, world=False); return lay
def scanline(k):
    """Línea de neón que recorre la cuadrícula azul."""
    def f(img, lt, dur):
        y = int(((lt * 260 + k * 137) % (H + 300)) - 150)
        for d, a in ((0, 1.0), (10, .45), (24, .2)):
            yy = y - d
            if 0 <= yy < H: cv2.line(img, (0, yy), (W, yy), tuple(int(c * a) for c in bgr('#7C6CFF')), 3, cv2.LINE_AA)
    return Fn(f, world=False)

# ---------------------------------------------------------------- marca: barra de progreso del canal + marco de huecos reales
def _tracker_tiles(sections):
    tiles = []
    for cur in range(len(sections)):
        parts = []
        logo = text_tile('SELBST SCHULD', 'bebas', 44, '#F3D9A4', 2)
        parts.append(('logo', logo))
        for j, (_, _, name) in enumerate(sections):
            parts.append((j, text_tile(name, 'ixb', 23, '#F3D9A4' if j == cur else ('#FFF4E6' if j < cur else '#a397ab'), 2)))
        gap = 30; W_ = sum(p[1].shape[1] for p in parts) + gap * (len(parts) - 1) + 60 + 22; H_ = 58
        im = np.zeros((H_, W_, 4), np.uint8); im[..., :3] = bgr('#120E14'); im[..., 3] = 215
        cv2.rectangle(im, (1, 1), (W_ - 2, H_ - 2), bgr('#D9A657') + (255,), 2, cv2.LINE_AA)
        x = 24; pos = {}
        for key, t in parts:
            y = (H_ - t.shape[0]) // 2
            engine.blend(im, t, x, y); pos[key] = (x, t.shape[1]); x += t.shape[1] + gap
            if key == 'logo':
                cv2.line(im, (x - gap // 2 - 2, 10), (x - gap // 2 - 2, H_ - 10), bgr('#D9A657') + (255,), 2, cv2.LINE_AA)
        tiles.append((im, pos))
    return tiles
_TT = {}
def tracker(sh, sections):
    key = tuple(sections)
    if key not in _TT: _TT[key] = _tracker_tiles(sections)
    tiles = _TT[key]
    def f(img, lt, dur):
        t = sh.t0 + lt
        j = max(i for i, (a, b, _) in enumerate(sections) if t >= a - 1e-6) if t >= sections[0][0] else 0
        im, pos = tiles[j]; a, b, _ = sections[j]
        x0 = 30; y0 = 12
        engine.blend(img, im, x0, y0)
        px, pw = pos[j]; p = min(1, max(0, (t - a) / max(1, b - a)))
        cv2.line(img, (x0 + px, y0 + 50), (x0 + px + int(pw * p), y0 + 50), bgr('#E0622A') + ((255,) if img.shape[2] == 4 else ()), 3, cv2.LINE_AA)
        if t - a < 1.2:                                   # destello al entrar en una sección nueva
            g = (t - a) / 1.2; gx = int(x0 + g * (im.shape[1] + 200) - 100)
            cv2.line(img, (gx, y0 + 4), (gx - 30, y0 + 54), bgr('#FFF4E6') + ((255,) if img.shape[2] == 4 else ()), 6, cv2.LINE_AA)
    return Fn(f, world=False)

_VIGA = None
def real_frame(sh):
    """Marco de marca sobre la toma real: viñeta suave, esquinas doradas que entran, línea de luz."""
    global _VIGA
    if _VIGA is None:
        yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a = np.clip((d - .62) / .75, 0, 1) ** 1.5 * 150
        _VIGA = np.zeros((H, W, 4), np.uint8); _VIGA[..., :3] = bgr('#0E0B09'); _VIGA[..., 3] = a.astype(np.uint8)
        global _VMUL
        _VMUL = cv2.merge([(255 - a).astype(np.uint8)] * 3)
    def f(img, lt, dur):
        if img.shape[2] == 4: engine.blend(img, _VIGA, 0, 0)
        else: cv2.multiply(img, _VMUL, dst=img, scale=1 / 255)
        p = ease(lt / .35); L = int(90 * p); m = 34; th = 5; col = bgr('#D9A657') + ((255,) if img.shape[2] == 4 else ())
        for (cx, cy, sx, sy) in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
            if L > 2:
                cv2.line(img, (cx, cy), (cx + sx * L, cy), col, th, cv2.LINE_AA); cv2.line(img, (cx, cy), (cx, cy + sy * L), col, th, cv2.LINE_AA)
        if lt < .6:                                      # barrido de luz al entrar
            gx = int(-200 + lt / .6 * (W + 400))
            cv2.line(img, (gx, 0), (gx - 260, H), bgr('#F3D9A4') + ((110,) if img.shape[2] == 4 else ()), 26, cv2.LINE_AA)
    return Fn(f, world=False)

def brand(shots, sections, end_hide=1e9):
    for sh in shots:
        kind = getattr(sh, 'kind', '')
        if kind == 'real':
            fr_ = real_frame(sh); fr_.desc = 'marco de marca (esquinas doradas, viñeta, barrido de luz)'; sh.screen.insert(0, fr_)
        wm_ = watermark(); wm_.desc = 'marca de agua SELBST SCHULD (abajo a la derecha)'; sh.screen.append(wm_)
    return shots

_WM = None
def watermark():
    """Marca de agua del canal abajo a la derecha: insignia de la mascota + SELBST SCHULD, ~60 % de opacidad."""
    global _WM
    if _WM is None:
        txt = text_tile('SELBST SCHULD', 'bebas', 40, '#FFF4E6', 2)
        h = 64; w = h + 12 + txt.shape[1] + 8
        im = np.zeros((h, w, 4), np.uint8)
        c = (h // 2, h // 2)
        cv2.circle(im, c, 28, bgr('#E0622A') + (255,), -1, cv2.LINE_AA)
        cv2.circle(im, c, 22, bgr('#0E0B09') + (255,), -1, cv2.LINE_AA)
        cv2.circle(im, c, 28, bgr('#F3D9A4') + (255,), 2, cv2.LINE_AA)
        for dx in (-8, 8): cv2.circle(im, (c[0] + dx, c[1] - 3), 4, bgr('#FFF4E6') + (255,), -1, cv2.LINE_AA)
        cv2.ellipse(im, (c[0], c[1] + 6), (9, 5), 0, 0, 180, bgr('#FFF4E6') + (255,), 2, cv2.LINE_AA)
        engine.blend(im, txt, h + 12, (h - txt.shape[0]) // 2)
        sh_ = np.zeros_like(im); sh_[..., 3] = cv2.GaussianBlur(im[..., 3], (0, 0), 3) // 2   # sombra suave para leerse sobre fondos claros
        out = np.zeros((h + 6, w + 6, 4), np.uint8); engine.blend(out, sh_, 4, 4); engine.blend(out, im, 0, 0)
        out[..., 3] = (out[..., 3].astype(np.uint16) * 160 // 255).astype(np.uint8)
        _WM = out
    def f(img, lt, dur):
        engine.blend(img, _WM, W - _WM.shape[1] - 70, H - _WM.shape[0] - 48)
    return Fn(f, world=False)

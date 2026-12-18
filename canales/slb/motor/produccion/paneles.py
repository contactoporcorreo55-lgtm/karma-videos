# Paneles de datos oscuros (estilo editorial del canal, como en los videos de Crumbl/Labubu) + hoja de expediente con recortes ilustrados.
# Base ultravioleta; 'acc' = color de acento del video (puede tomarse de la marca).
from estilo3 import *
import mg
from scenes import MAPS

_CH = {}
def carbon():
    """Fondo carbón con grano fino y luz central tenue."""
    if 'c' not in _CH:
        rng = np.random.default_rng(9); h, w = WH, WW
        a = np.empty((h, w, 3), np.float32); a[:] = (22, 17, 17)
        yy, xx = np.mgrid[0:h, 0:w]; d = np.sqrt(((xx - w / 2) / w) ** 2 + ((yy - h / 2) / h) ** 2)
        a += (np.clip(.5 - d, 0, 1) ** 1.4 * 40)[..., None] * np.array([1.0, .75, .9], np.float32)
        n = cv2.resize(rng.random((h // 60, w // 60)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
        a *= (0.9 + 0.2 * n)[..., None]; a += rng.normal(0, 4, (h, w))[..., None]
        _CH['c'] = np.clip(a, 0, 255).astype(np.uint8)
    return _CH['c'].copy()

def papel():
    if 'p' not in _CH: _CH['p'] = texture('papel').copy()
    return _CH['p'].copy()

# ------------------------------------------------------------------ piezas SVG
def pill(cx, y, txt, col='#a646ff', filled=True, size=18, fg=None):
    w = len(txt) * size * .68 + 40; h = size * 1.7
    fill = col if filled else '#121218'; fg = fg or ('#ffffff' if filled else col)
    return (f'<rect x="{cx-w/2:.0f}" y="{y}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{fill}" stroke="{col}" stroke-width="2"/>'
            f'<text x="{cx}" y="{y+h*.68:.0f}" text-anchor="middle" font-family="SLB UI" font-size="{size}" letter-spacing="2" fill="{fg}">{txt}</text>')

def frame(x, y, w, h, col='#a646ff', fill='#121218', op=.92, glow=True):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="3" {"filter=\"url(#glow2)\"" if glow else ""}/>'
            f'<rect x="{x+8}" y="{y+8}" width="{w-16}" height="{h-16}" rx="10" fill="none" stroke="{col}" stroke-opacity=".25" stroke-width="1.5"/>')

def title_box(cx, y, txt, kicker='', col='#a646ff', size=46):
    w = max(len(txt) * size * .62 + 120, len(kicker) * 12 + 120); h = size * 2.1
    o = frame(cx - w / 2, y, w, h, col)
    if kicker: o += pill(cx, y - 15, kicker, col, size=16)
    o += f'<text x="{cx}" y="{y+h*.64:.0f}" text-anchor="middle" font-family="SLB UI" font-size="{size}" letter-spacing="3" fill="#f5eeff">{txt}</text>'
    return o

# ------------------------------------------------------------------ planos oscuros
def panel_shot(t0, t1, items, screen=(), name='', cam=(1.0, 1.05, (.5, .5), (.5, .5))):
    sh = Shot(t0, t1, carbon(), [LS(s, t, a) for s, t, a in items], screen=list(screen), cam=cam, name=name)
    sh.kind = 'panel'; return sh

def panel_number(t0, t1, kicker, big, caption, sub='', source='', acc='#a646ff', numcol='#f5eeff'):
    items = [(frame(460, 300, 1000, 420, acc), 0, 'fade'), (pill(960, 285, kicker, acc), .1, 'pop'),
             (f'<text x="960" y="640" text-anchor="middle" font-family="SLB UI" font-size="36" letter-spacing="5" fill="#cbb8ec">{caption}</text>', .9, 'up')]
    if sub: items.append((pill(960, 690, sub, acc, size=20), 1.2, 'pop'))
    if source: items.append((f'<text x="960" y="800" text-anchor="middle" font-family="SLB Mono" font-size="22" letter-spacing="2" fill="#8f86a8">{source}</text>', 1.4, 'up'))
    sh = panel_shot(t0, t1, items, name='dato')
    sh.layers.insert(0, mg.Rays(960, 500, t_in=.2, amt=.16, r=900))
    def f(img, lt, d, big=big):
        if lt < .3: return
        p = min(1, (lt - .3) / .9); has = bool(mg.NUM_RE.match(big))
        txt = mg.roll_text(big, p) if has else big
        t, dx, dy, wc, hc = roll_tile(txt, big, 'anton', 210, numcol, 2, glow=6, glowcol=acc)
        blend(img, t, 960 * 1.1 - wc / 2 + dx, 560 * 1.1 - hc + dy, ease(min(1, (lt - .3) / .15)))
    fn = Fn(f); fn.roll = (.3, .9, bool(mg.NUM_RE.match(big))); sh.layers.append(fn)
    return sh

def panel_list(t0, t1, kicker, title, rows, hl=0, acc='#a646ff', source='', times=None, cross=False):
    items = [(title_box(960, 150, title, kicker, acc, 40), 0, 'pop')]
    for i, r in enumerate(rows):
        y = 330 + i * 130; ti = times[i] if times else .5 + i * .3
        on = (i == hl)
        col = '#ff2d95' if on else acc
        items.append((f'<g><rect x="460" y="{y}" width="1000" height="100" rx="12" fill="{"#2a1030" if on else "#141418"}" stroke="{col}" stroke-width="{4 if on else 2.5}"/>'
                      f'<text x="510" y="{y+66}" font-family="SLB UI" font-size="40" letter-spacing="2" fill="#f5eeff">{i+1}. {r}</text>'
                      f'<rect x="1360" y="{y+34}" width="60" height="32" rx="16" fill="{col}"/><text x="1390" y="{y+57}" text-anchor="middle" font-family="SLB UI" font-size="18" fill="#fff">0{i+1}</text></g>', ti, 'left'))
        if cross:
            items.append((f'<path d="M490,{y+50} H1330" stroke="#ff2d95" stroke-width="8" stroke-linecap="round"/>', ti + .4, 'wipe'))
    if source: items.append((f'<text x="960" y="900" text-anchor="middle" font-family="SLB Mono" font-size="22" fill="#8f86a8">{source}</text>', 1.0, 'up'))
    return panel_shot(t0, t1, items, name='lista')

def panel_line(t0, t1, kicker, title, pts, col='#a646ff', label_end=''):
    items = [(frame(300, 230, 1320, 640, col), 0, 'fade'), (title_box(960, 150, title, kicker, col, 34), 0, 'pop'),
             ('<path d="M380,780 H1540 M380,330 V780" stroke="#3a3450" stroke-width="3"/>', .1, 'fade')]
    sh = panel_shot(t0, t1, items, name='linea_osc')
    P_ = [((380 + i * 1160 / (len(pts) - 1)) * 1.1, (780 - 420 * v) * 1.1) for i, v in enumerate(pts)]
    c = tuple(int(v) for v in hexrgb(col)[::-1])
    def f(img, lt, dur):
        p = ease((lt - .3) / max(1.0, dur * .7)); upto = p * (len(P_) - 1); out = [P_[0]]
        for i in range(1, len(P_)):
            if i <= upto: out.append(P_[i])
            else:
                fr = upto - (i - 1)
                if fr > 0: out.append((lerp(P_[i - 1][0], P_[i][0], fr), lerp(P_[i - 1][1], P_[i][1], fr)))
                break
        if len(out) > 1:
            pts_ = np.int32(np.array(out) * 16)
            cv2.polylines(img, [pts_], False, tuple(int(v * .45) for v in c), 26, cv2.LINE_AA, shift=4)
            cv2.polylines(img, [pts_], False, c, 9, cv2.LINE_AA, shift=4)
        hx, hy = out[-1]; cv2.circle(img, (int(hx * 16), int(hy * 16)), 12 * 16, (255, 245, 250), -1, cv2.LINE_AA, shift=4)
    sh.layers.append(Fn(f)); return sh

def panel_compare(t0, t1, kicker, left, right, foot='', acc='#a646ff'):
    """Dos tarjetas lado a lado (izq. buena / der. mala)."""
    def card(x, lab, big, small, col):
        return (frame(x, 330, 560, 380, col) + pill(x + 280, 315, lab, col) +
                f'<text x="{x+280}" y="{560}" text-anchor="middle" font-family="SLB Display" font-size="{min(120, int(500 / max(1, len(str(big)) * .56)))}" fill="#f5eeff">{big}</text>'
                f'<text x="{x+280}" y="{640}" text-anchor="middle" font-family="SLB Mono" font-size="24" letter-spacing="2" fill="#cbb8ec">{small}</text>')
    items = [(f'<text x="960" y="200" text-anchor="middle" font-family="SLB UI" font-size="28" letter-spacing="6" fill="#8f86a8">{kicker}</text>', 0, 'fade'),
             (card(300, *left, '#2ce5c3'), .2, 'pop'), (card(1060, *right, '#ff2d95'), .9, 'pop'),
             ('<circle cx="960" cy="520" r="34" fill="#121218" stroke="#a646ff" stroke-width="3"/><text x="960" y="532" text-anchor="middle" font-family="SLB UI" font-size="30" fill="#f5eeff">→</text>', .6, 'pop')]
    if foot: items.append((pill(960, 800, foot, acc, size=26), 1.6, 'pop'))
    sh = panel_shot(t0, t1, items, name='compara'); sh.layers.append(mg.HandCircle(1340, 520, 330, 220, t_in=1.8, seed=3, col=(149, 45, 255)))
    return sh

def panel_quote(t0, t1, kicker, line1, line2='', acc='#a646ff'):
    f1 = min(60, int(1120 / max(1, len(line1) * .6))); f2 = min(38, int(1500 / max(1, len(line2) * .62))); cw = f2 * .9
    items = [(frame(360, 380, 1200, 300, acc), 0, 'fade'), (pill(960, 365, kicker, acc), .1, 'pop'),
             (f'<text x="960" y="{520 if line2 else 550}" text-anchor="middle" font-family="SLB UI" font-size="{f1}" letter-spacing="3" fill="#f5eeff">{line1}</text>', .2, 'focus')]
    if line2: items.append((f'<g><rect x="{960 - len(line2)*cw/2 - 30}" y="565" width="{len(line2)*cw + 60}" height="66" rx="8" fill="#ff2d95"/><text x="960" y="611" text-anchor="middle" font-family="SLB UI" font-size="{f2}" letter-spacing="3" fill="#ffffff">{line2}</text></g>', .9, 'stamp'))
    return panel_shot(t0, t1, items, name='cita')

def panel_map_mx(t0, t1, lab, acc='#a646ff'):
    nb = ''.join(f'<path d="{d}" fill="#18151f" stroke="#2a2438" stroke-width="2"/>' for d in MAPS['mexico_nb'])
    x, y = MAPS['mx_pins']['cdmx']
    items = [(nb, 0, 'fade'), (f'<path d="{MAPS["mexico"]}" fill="#1e1238" stroke="{acc}" stroke-width="5" filter="url(#glow2)"/>', .1, 'fade'),
             (f'<g><path d="M{x},{y} L{x-160},{y+120} H{x-600}" stroke="#f5eeff" stroke-width="3" fill="none"/>' + pill(x - 380, y + 70, lab, acc, size=26) + '</g>', .8, 'pop')]
    sh = panel_shot(t0, t1, items, name='mapa_mx', cam=(1.0, 1.1, (.5, .5), (.47, .5)))
    sh.layers.append(mg.PinPulse(x, y, .6, col=(149, 45, 255))); return sh

# ------------------------------------------------------------------ hoja de expediente (papel) con recortes ilustrados
class Polaroid:
    """Recorte tipo foto: una escena de día dibujada por nosotros, con marco blanco y cinta."""
    world = True
    def __init__(self, bg, actors_svg, cx, cy, w=560, rot=-4, t_in=.2):
        import subprocess as _sp
        img = rsvg3(BGS3[bg]() + actors_svg, 960, 540, '0 0 1920 1080')[..., :3]
        img = day_post(cv2.resize(img, (1920, 1080)))
        h = int(w * 9 / 16); ph = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
        b = 18; card = np.full((h + b * 2 + 50, w + b * 2, 3), 246, np.uint8); card[b:b + h, b:b + w] = ph
        card = cv2.cvtColor(card, cv2.COLOR_BGR2BGRA)
        M = cv2.getRotationMatrix2D((card.shape[1] / 2, card.shape[0] / 2), rot, 1.0)
        S = int(max(card.shape[:2]) * 1.2); M[0, 2] += (S - card.shape[1]) / 2; M[1, 2] += (S - card.shape[0]) / 2
        r = cv2.warpAffine(card, M, (S, S), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        sh = np.zeros_like(r); sh[..., 3] = cv2.GaussianBlur(r[..., 3], (0, 0), 10) * .45
        self.sh, self.img, self.x, self.y, self.t_in = sh, r, cx * 1.1 - S / 2, cy * 1.1 - S / 2, t_in
    def draw(self, img, lt, d):
        if lt < self.t_in: return
        p = eob(min(1, (lt - self.t_in) / .4)); s = .85 + .15 * p; a = ease(min(1, (lt - self.t_in) / .2))
        H_, W_ = self.img.shape[:2]
        blend(img, self.sh, self.x + 14 + W_ * (1 - s) / 2, self.y + 22 + H_ * (1 - s) / 2, a, s)
        blend(img, self.img, self.x + W_ * (1 - s) / 2, self.y + H_ * (1 - s) / 2, a, s)

def paper_shot(t0, t1, serif_lines=(), items=(), polaroids=(), name=''):
    """Hoja de expediente: frase en serif itálica + recortes ilustrados + notas/sellos."""
    lays = []
    for i, (txt, x, y, size, t) in enumerate(serif_lines):
        lays.append(LS(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="SLB Serif" font-size="{size}" fill="#2a2030">{txt}</text>', t, 'fade', .5))
    lays += [LS(s, t, a) for s, t, a in items] + list(polaroids)
    sh = Shot(t0, t1, papel(), lays, cam=(1.0, 1.06, (.5, .5), (.52, .5)), name=name)
    sh.postfn = lambda fr, i: day_post(fr, i, bloom=.1); sh.kind = 'papel'
    return sh

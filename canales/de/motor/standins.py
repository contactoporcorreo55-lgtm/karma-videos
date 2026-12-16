# Escenas animadas de respaldo para los huecos de material real (versión "VIDEO COMPLETO").
# El editor puede taparlas con su toma real; si no hay toma, el video ya se ve completo y en movimiento.
import math, random, numpy as np, cv2
from scenes_de import *
from scenes_de import _sh
import mg
from engine import Fn, Walker, svg_layer, blend

def _tile(svg):
    return svg_layer(svg)

# ---------------------------------------------------------------- piezas con movimiento continuo (mundo)
def conveyor(item_svg, y, gap=360, speed=170, belt=True):
    t = _tile(item_svg); w = t['img'].shape[1]
    belt_t = _tile(f'<rect x="0" y="{y+12}" width="1920" height="26" rx="13" fill="#2a1e36" stroke="#D9A657" stroke-width="3"/>') if belt else None
    def f(img, lt, dur):
        if belt_t: blend(img, belt_t['img'], belt_t['x'], belt_t['y'])
        off = (lt * speed * mg.S) % (gap * mg.S)
        x = -w + off
        while x < img.shape[1]:
            blend(img, t['img'], x, t['y']); x += gap * mg.S
    return Fn(f, world=True)

def drive(svg, y, x0=-400, x1=2300, t_in=0.2, dur=3.0):
    t = _tile(svg); w = t['img'].shape[1]
    lines = [(random.uniform(0, 1), random.uniform(-90, 90)) for _ in range(9)]
    def f(img, lt, d):
        p = (lt - t_in) / dur
        if p < 0: return
        p = min(1.2, p); x = (x0 + (x1 - x0) * ease(min(1, p))) * mg.S
        for u, dy in lines:
            lx = x - (80 + 400 * u) * mg.S; ly = int((y + dy) * mg.S)
            cv2.line(img, (int(lx), ly), (int(lx - 260 * mg.S), ly), (150, 210, 240), 3, cv2.LINE_AA)
        blend(img, t['img'], x - w / 2, t['y'])
    fn = Fn(f, world=True); fn.sfx = [('passby', t_in + dur * .35)]; return fn

def rain(kind='coin', n=14, seed=0, t_in=.3):
    r = random.Random(seed)
    svg = coin_stack(0, 0, 1, .8) if kind == 'coin' else cocoa(0, 0, .6)
    t = _tile(svg.replace('translate(0,0)', 'translate(200,200)')); h = t['img'].shape[0]
    P = [(r.uniform(100, 1820), r.uniform(0, 1.5), r.uniform(.8, 1.3)) for _ in range(n)]
    def f(img, lt, d):
        for x, ph, sp in P:
            tt = lt - t_in - ph
            if tt < 0: continue
            y = (-150 + tt * 520 * sp) % 1300 - 150
            blend(img, t['img'], x * mg.S, y * mg.S)
    fn = Fn(f, world=True); fn.sfx = [('coins' if kind == 'coin' else 'thud', t_in + ph + .3) for x, ph, sp in P[:5]]; return fn

def float_up(svgs, seed=0, t_in=.4):
    """Burbujas / corazones / likes que suben (redes sociales)."""
    r = random.Random(seed); ts = [_tile(f'<g transform="translate(200,200)">{s}</g>') for s in svgs]
    P = [(r.uniform(1000, 1750), r.uniform(0, 3), r.choice(range(len(ts)))) for _ in range(12)]
    def f(img, lt, d):
        for x, ph, k in P:
            tt = lt - t_in - ph
            if tt < 0: continue
            y = 950 - (tt * 230) % 900; a = min(1, tt * 3) * max(0, min(1, (y - 120) / 200))
            blend(img, ts[k]['img'], x * mg.S, y * mg.S, a)
    fn = Fn(f, world=True); fn.sfx = [('bubble', t_in + ph) for x, ph, k in P[:8]]; return fn

# ---------------------------------------------------------------- dibujos
TAB_COLS = ['#7A4FAE', '#C8102E', '#E8B83A', '#1F9E6E', '#3d6bd6', '#E0622A', '#C05F9A', '#5b3a22']
def shelf_unit(x, y, w=1500, rows=3, seed=0, price=None):
    r = random.Random(seed); o = ''
    for i in range(rows):
        yy = y + i * 190
        o += f'<rect x="{x}" y="{yy+130}" width="{w}" height="18" fill="#3a2a44" stroke="#D9A657" stroke-width="2"/>'
    o += f'<rect x="{x-12}" y="{y-40}" width="14" height="{rows*190+30}" fill="#2a1e36"/><rect x="{x+w-2}" y="{y-40}" width="14" height="{rows*190+30}" fill="#2a1e36"/>'
    return o
def tablets_row(x, y, w, seed=0):
    r = random.Random(seed); o = ''; xx = x + 20
    while xx < x + w - 80:
        c = r.choice(TAB_COLS); ww = r.randint(60, 90)
        o += f'<rect x="{xx}" y="{y}" width="{ww}" height="120" rx="6" fill="{c}"/><rect x="{xx+8}" y="{y+40}" width="{ww-16}" height="22" rx="3" fill="#FFF4E6" opacity=".8"/>'
        xx += ww + r.randint(10, 18)
    return o
def price_tag(x, y, txt, col='#FFF4E6', strike=False):
    o = (f'<g><rect x="{x-80}" y="{y}" width="160" height="70" rx="8" fill="{col}" stroke="#0E0B09" stroke-width="4"/>'
         f'<text x="{x}" y="{y+50}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#1d1712">{txt}</text>')
    if strike: o += f'<path d="M{x-70},{y+60} L{x+70},{y+12}" stroke="#CE3859" stroke-width="8"/>'
    return o + '</g>'
def phone(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-170" y="-330" width="340" height="660" rx="40" fill="#120e16" stroke="#D9A657" stroke-width="8" filter="url(#glow2)"/>'
            f'<rect x="-140" y="-280" width="280" height="560" rx="16" fill="#1d1630"/>'
            + ''.join(f'<rect x="-120" y="{-250+i*110}" width="{200 if i%2 else 240}" height="80" rx="14" fill="{["#7A4FAE","#3a2a4a"][i%2]}"/>' for i in range(5)) + '</g>')
HEART = '<path transform="translate(0,0) scale(1.3)" d="M0,30 C-40,0 -30,-30 0,-14 C30,-30 40,0 0,30Z" fill="#CE3859"/>'
LIKE = '<g><circle cx="0" cy="0" r="34" fill="#C05F9A"/><text x="0" y="14" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#fff">!</text></g>'
LAUGH = '<g><circle cx="0" cy="0" r="34" fill="#E8B83A"/><path d="M-16,-6 h8 M8,-6 h8 M-18,8 Q0,28 18,8Z" stroke="#1d1712" stroke-width="5" fill="#1d1712"/></g>'
def truck(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-150" width="360" height="150" rx="10" fill="#2a1e36" stroke="#D9A657" stroke-width="5"/>'
            f'<path d="M100,-110 h90 l50,60 v50 h-140Z" fill="#E0622A"/><circle cx="-190" cy="10" r="34" fill="#0E0B09" stroke="#D9A657" stroke-width="5"/>'
            f'<circle cx="160" cy="10" r="34" fill="#0E0B09" stroke="#D9A657" stroke-width="5"/><text x="-80" y="-60" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#F3D9A4">EU</text></g>')
def car_svg(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})" filter="url(#glow2)"><path d="M-260,40 Q-250,-20 -160,-40 Q-80,-110 40,-110 Q150,-100 230,-30 Q270,-20 270,40 Z" fill="#1a1420" stroke="#D9A657" stroke-width="6"/>'
            f'<circle cx="-150" cy="46" r="46" fill="#0E0B09" stroke="#D9A657" stroke-width="6"/><circle cx="160" cy="46" r="46" fill="#0E0B09" stroke="#D9A657" stroke-width="6"/></g>')

def _cam(seed):
    r = random.Random(seed)
    return [(1.0, 1.14, (.5, .5), (.5, .5)), (1.12, 1.0, (.5, .5), (.5, .5)), (1.08, 1.08, (.45, .5), (.55, .5)), (1.06, 1.16, (.55, .52), (.48, .5))][r.randint(0, 3)]

# ---------------------------------------------------------------- escena según el hueco
def build(sh):
    r = sh.real; f = r['fname'].lower(); n = r['num']; t0, t1 = sh.t0, sh.t1
    has = lambda *ks: any(k in f for k in ks)
    lays = []; extra_w = []; plate = None; kind = 'standin'
    if has('sportwagen'):
        plate = PL(('city', ''), lambda: bg_city('')); lays = []; extra_w = [drive(car_svg(500, 860, 1.4), 860, -500, 2500, .1, max(2.5, t1 - t0 - .3))]
    elif has('lkw'):
        plate = plate_from_svg(bg_map() + eu_paths(('DE', 'AT', 'BE', 'FR', 'NL', 'PL', 'CZ')), .25)
        extra_w = [drive(truck(500, 760, 1.1), 760, -400, 2400, .1, max(2.5, t1 - t0 - .3))]
    elif has('handy', 'laptop', 'kommentar', 'social'):
        plate = PL(('stage', 1), lambda: bg_stage(1))
        lays = [L(phone(700, 560, 1.1), .05, 'up', .4)]
        extra_w = [float_up([HEART, LIKE, LAUGH], seed=n)]
    elif has('kakao'):
        plate = TEXP('negro')
        lays = [L(cocoa(560 + i * 200, 620 + (i % 2) * 60, 1.3, -20 + i * 12), .1 + .12 * i, 'pop') for i in range(5)]
        extra_w = [rain('cocoa', 10, n, .6)]
    elif has('fabrik', 'produktion', 'arbeiter', 'zutaten', 'fuellung', 'aufkleber', 'dreiecke_produktion'):
        plate = PL(('stage', 2), lambda: bg_stage(2))
        lays = [L(factory(960, 560, 1.6, sign='BERN' if 'bern' in f else ''), .05, 'up', .4)]
        extra_w = [conveyor(tob(300, 860, .55, mount=None, label=False), 860, 420, 190)]
    elif has('kasse', 'supermarkt', 'regal', 'discounter', 'preis', 'einkauf', 'kunde', 'kundin', 'marabou', 'lindt', 'mondelez_produkte', 'quengel', 'schokolade_alltag', 'schokolade_kaufen', 'schokolade_einkauf', 'schokoregal'):
        v = n % 3
        if v == 0:
            plate = TEXP('cuadricula') if n % 2 else PL(('stage', 3), lambda: bg_stage(3))
            lays = [L(shelf_unit(210, 330, 1500, 3), 0, 'fade', .3)]
            for i in range(3): lays.append(L(tablets_row(210, 340 + i * 190, 1500, seed=n * 10 + i), .1 + .18 * i, 'left', .45))
            if has('zurueck', 'kunde', 'kundin'): extra_w.append(Walker(-100, 2100, 1020, 1.4, ORANGE, speed=1.4))
        elif v == 1:
            plate = PL(('stage', 2), lambda: bg_stage(2))
            lays = [L(price_tag(420, 250, '1,99 €'), .1, 'pop'), L(price_tag(1500, 250, '2,49 €', '#F3D9A4'), .9, 'stamp'),
                    L(icon_line('cart', 960, 840, 1.3), .4, 'up')]
            extra_w = [rain('coin', 9, n, .8)]
        else:
            plate = PL(('city', 'SUPERMARKT'), lambda: bg_city('SUPERMARKT'))
            extra_w = [Walker(-100, 2100, 1000, 1.45, ORANGE, speed=1.5, extra=''), Walker(2100, -100, 1012, 1.3, '#1F9E6E', speed=1.3, flip=True)]
    elif has('duty_free', 'flughafen', 'reisender'):
        plate = PL(('air',), bg_airport)
        extra_w = [Walker(-100, 2100, 1000, 1.5, ORANGE, speed=1.5)]
        lays = [L(tob(760, 760, .9, mount='fake' if 'reisender' in f else 'matterhorn'), .3, 'pop')]
    elif has('bern_altstadt', 'bern_menschen'):
        plate = PL(('city', 'BERN'), lambda: bg_city('BERN'))
        extra_w = [Walker(-100, 2100, 1000, 1.4, ORANGE, speed=1.5), Walker(2100, -100, 1010, 1.25, '#7A4FAE', speed=1.3, flip=True)]
    elif has('schweiz_buero'):
        plate = PL(('city', 'ZÜRICH'), lambda: bg_city('ZÜRICH'))
        extra_w = [Walker(2100, -100, 1000, 1.4, '#3d6bd6', speed=1.4, flip=True)]
    elif has('fahne', 'schweizer_produkte'):
        plate = PL(('stage', 1), lambda: bg_stage(1))
        lays = [L(swiss_cross(960, 560, 2.6), .05, 'stamp')]
    elif has('zermatt', 'matterhorn', 'bern'):
        plate = PL(('nightmtn',), lambda: '<rect width="1920" height="1080" fill="url(#nsky)"/>' + parts(70, .4))
        lays = [L(mountain(960, 980, 2.4, bear='baer' in f), .05, 'up', .6), L(swiss_cross(1600, 300, .9), .5, 'pop')]
    elif has('bratislava', 'bruessel', 'wien', 'london', 'chicago', 'new_york', 'eu_kommission', 'eu_flaggen', 'poundland', 'einkaufsstrasse'):
        sign = {'bratislava': 'BRATISLAVA', 'bruessel': 'BRÜSSEL', 'wien': 'WIEN', 'london': 'LONDON', 'chicago': 'CHICAGO', 'new_york': 'NEW YORK',
                'eu_kommission': 'EU-KOMMISSION', 'eu_flaggen': 'BRÜSSEL', 'poundland': 'POUNDLAND', 'einkaufsstrasse': 'WIEN'}
        sg = next(v for k, v in sign.items() if k in f)
        plate = PL(('city', sg), lambda: bg_city(sg))
        extra_w = [Walker(-100, 2100, 1000, 1.4, ORANGE, speed=1.5), Walker(2100, -100, 1010, 1.25, '#7A4FAE', speed=1.3, flip=True)]
    elif has('premium', 'boutique', 'nostalgie'):
        plate = PL(('stage', 1), lambda: bg_stage(1))
        lays = [L(tob(560, 680, 1.3, mount='matterhorn'), .1, 'pop')]; extra_w = [rain('coin', 10, n, .5)]
    else:   # producto Toblerone (packung, riegel, oeffnen, dreiecke, 200g, established, unterschrift…)
        plate = [TEXP('negro'), PL(('stage', 1), lambda: bg_stage(1)), TEXP('cuadricula')][n % 3]
        mount = 'fake' if has('neue', 'established', 'schweizerkreuz', 'unterschrift') else 'matterhorn'
        lays = [L(tob(330 if n % 2 else 400, 640, 1.45, gaps=has('oeffnen', 'gleich_lang'), mount=mount, cross=has('schweizerkreuz')), .05, 'pop')]
    def dim(img, lt, d): cv2.convertScaleAbs(img, dst=img, alpha=.8)
    s = _sh(t0, t1, plate, lays + extra_w + [Fn(dim, world=True)], camv=_cam(n), kind='standin', screen=list(sh.screen))
    s.real = r; s.is_standin = True
    return s

def standin_shots(shots, words):
    out = []
    for i, sh in enumerate(shots):
        if getattr(sh, 'kind', '') == 'real':
            s = build(sh); s.kind = 'product'      # recibe rayos / brillo / partículas como las escenas oscuras
            mg.apply([s], words, hook_end=99999); s.kind = 'standin'
            out.append(s)
    return out

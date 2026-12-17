# Biblioteca de escenas Selbst Schuld (DE): identidad noche / oro / naranja / morado
from engine import *
import json as _json
EU = _json.load(open(os.path.join(HERE, 'europa.json')))
R = random.Random(31)
INK = '#1d1712'

# ------------------------------------------------------------------ utilidades
def L(svg, t_in=0.0, anim='fade', dur=0.35, t_out=None):
    lay = Layer(svg_layer(svg), t_in, anim, dur, t_out=t_out); lay.svg = svg; return lay

def T(txt, fnt, size, col, x, y, t_in=0.0, anim='up', anchor='c', spacing=0, glow=0, glowcol=None, shadow=0, dur=.35, t_out=None):
    """Texto nítido en coordenadas de pantalla (1920x1080)."""
    if fnt == 'hand': txt = txt.replace('ē', 'e').replace('Ē', 'E')
    t = text_tile(txt, fnt, size, col, spacing, glow=glow, glowcol=glowcol, shadow=shadow)
    if t.shape[1] > 1800:
        f = 1800 / t.shape[1]; t = cv2.resize(t, (1800, max(1, int(t.shape[0] * f))), interpolation=cv2.INTER_AREA)
    x0 = x - t.shape[1] / 2 if anchor == 'c' else (x if anchor == 'l' else x - t.shape[1])
    lay = Layer({'img': t, 'x': x0, 'y': y - t.shape[0] / 2}, t_in, anim, dur, world=False, t_out=t_out)
    return lay

CAMS = [(1.0, 1.07, (.5, .5), (.52, .48)), (1.07, 1.0, (.48, .52), (.5, .5)), (1.03, 1.09, (.46, .5), (.54, .5)),
        (1.09, 1.03, (.55, .5), (.47, .5)), (1.0, 1.06, (.5, .55), (.5, .46)), (1.1, 1.16, (.5, .5), (.5, .5))]
_ci = [0]
def cam():
    _ci[0] += 1; return CAMS[_ci[0] % len(CAMS)]

_plates = {}
def PL(key, fn, amt=.33, blur=0):
    k = (key, amt, blur)
    if k not in _plates: _plates[k] = plate_from_svg(fn(), amt, blur)
    return _plates[k]
def TEXP(name, dark=1.0):
    k = ('tex', name, dark)
    if k not in _plates:
        im = texture(name).copy()
        if dark != 1.0: im = (im.astype(np.float32) * dark).clip(0, 255).astype(np.uint8)
        _plates[k] = im
    return _plates[k]

# ------------------------------------------------------------------ objetos SVG
def tob(x, y, s=1.0, n=9, gaps=False, mount='matterhorn', cross=False, est=False, op=1, label=True):
    """Barra triangular (vista lateral): caja dorada con picos. gaps=True -> huecos entre picos."""
    w = 90 * n; o = f'<g transform="translate({x},{y}) scale({s})" opacity="{op}">'
    o += f'<rect x="0" y="0" width="{w}" height="120" rx="8" fill="#E8B83A"/><rect x="0" y="0" width="{w}" height="18" fill="#F4CF63"/>'
    o += f'<rect x="0" y="104" width="{w}" height="16" fill="#B98A1E"/>'
    for i in range(n):
        if gaps and i % 2 == 1: continue
        px = i * 90
        o += f'<path d="M{px+4},0 L{px+45},-78 L{px+86},0Z" fill="#8a4a22"/><path d="M{px+45},-78 L{px+86},0 L{px+60},0Z" fill="#6b3418"/>'
    if label:
        o += f'<text x="{w/2}" y="78" text-anchor="middle" font-family="Inter" font-weight="900" font-size="54" letter-spacing="4" fill="#C8102E">TOBLERONE</text>'
    if mount == 'matterhorn':
        o += f'<path d="M{w-170},96 L{w-112},22 L{w-96},40 L{w-60},96Z" fill="#fff" opacity=".9"/><path d="M{w-112},22 L{w-104},50 L{w-96},40Z" fill="#c9d3e0"/>'
    elif mount == 'fake':
        o += f'<path d="M{w-170},96 L{w-122},40 L{w-110},52 L{w-90},30 L{w-56},96Z" fill="#fff" opacity=".75"/>'
    if cross:
        o += f'<g transform="translate(46,60)"><rect x="-26" y="-26" width="52" height="52" rx="6" fill="#D52B1E"/><rect x="-6" y="-17" width="12" height="34" fill="#fff"/><rect x="-17" y="-6" width="34" height="12" fill="#fff"/></g>'
    if est:
        o += f'<text x="{w/2}" y="100" text-anchor="middle" font-family="Inter" font-weight="700" font-size="16" letter-spacing="3" fill="#7a5410">ESTABLISHED IN SWITZERLAND</text>'
    return o + '</g>'

def mountain(x, y, s=1, snow=True, bear=False, fake=False):
    o = f'<g transform="translate({x},{y}) scale({s})">'
    if fake:
        o += '<path d="M-260,0 L-90,-250 L-40,-190 L40,-300 L260,0Z" fill="#cfd8e6"/><path d="M40,-300 L90,-230 L60,-215 L20,-260Z" fill="#fff"/>'
    else:
        o += '<path d="M-260,0 L-60,-220 L-10,-330 L30,-260 L260,0Z" fill="#cfd8e6"/><path d="M-10,-330 L30,-260 L5,-245 L-25,-280 L-45,-250Z" fill="#fff"/><path d="M-10,-330 L30,-260 L260,0 L120,0Z" fill="#9fb0c8" opacity=".6"/>'
    if bear:
        o += '<path d="M-70,-90 q10,-28 40,-26 q8,-14 20,-4 q18,4 20,26 q14,8 4,22 l-70,6 q-22,-4 -14,-24z" fill="#8aa0bc" stroke="#F3D9A4" stroke-width="5" filter="url(#glow)"/>'
    return o + '</g>'

def swiss_cross(x, y, s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-60" width="120" height="120" rx="12" fill="#D52B1E"/><rect x="-14" y="-40" width="28" height="80" fill="#fff"/><rect x="-40" y="-14" width="80" height="28" fill="#fff"/></g>'

def coin_stack(x, y, n=6, s=1):
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<ellipse cx="0" cy="{-i*16}" rx="60" ry="18" fill="#D9A657" stroke="#8a6420" stroke-width="3"/>' for i in range(n)) + '</g>'

def money_bag(x, y, s=1, label='$'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-120 L30,-120 L18,-96 Q90,-60 90,10 Q90,70 0,70 Q-90,70 -90,10 Q-90,-60 -18,-96Z" fill="#D9A657" stroke="#7a5410" stroke-width="5"/>'
            f'<text x="0" y="40" text-anchor="middle" font-family="Bebas Neue" font-size="110" fill="#5a3a0a">{label}</text></g>')

def cocoa(x, y, s=1, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="34" ry="70" fill="#C46A23"/>'
            f'<path d="M-14,-64 Q-20,0 -14,64 M14,-64 Q20,0 14,64 M0,-70 L0,70" stroke="#000" stroke-opacity=".2" stroke-width="4" fill="none"/></g>')

def factory(x, y, s=1, col='#3a2a4a', sign=''):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-160" width="400" height="160" fill="{col}"/><path d="M-200,-160 l60,-50 v50 l60,-50 v50 l60,-50 v50 l60,-50 v50" fill="{col}"/>'
    o += '<rect x="120" y="-300" width="44" height="140" fill="#2a1e36"/>' + ''.join(f'<rect x="{-170+i*70}" y="-110" width="40" height="40" rx="4" fill="#ffcf8a" opacity=".7"/>' for i in range(5))
    if sign: o += f'<rect x="-150" y="-60" width="300" height="46" rx="6" fill="#170d22" stroke="#D9A657" stroke-width="3"/><text x="0" y="-27" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" letter-spacing="4" fill="#F3D9A4">{sign}</text>'
    return o + '</g>'

def icon_line(kind, x, y, s=1, col='#F3D9A4'):
    P = {
        'plane': '<path d="M-90,10 L90,-10 L110,0 L90,10 L-90,-10Z M-10,0 L-60,-70 L-30,-70 L40,0 L-30,70 L-60,70Z M-80,0 L-110,-40 L-95,-40 L-60,0 L-95,40 L-110,40Z"/>',
        'cart': '<path d="M-110,-70 h40 l30,110 h110 l25,-80 h-150"/><circle cx="-20" cy="70" r="14"/><circle cx="70" cy="70" r="14"/>',
        'scale': '<path d="M0,-90 V90 M-80,90 H80 M-110,-50 H110"/><path d="M-110,-50 L-140,30 H-80 Z M110,-50 L80,30 H140 Z"/>',
        'law': '<path d="M-90,90 H90 M-70,90 V-20 M-25,90 V-20 M25,90 V-20 M70,90 V-20 M-100,-20 H100 L0,-90 Z"/>',
        'search': '<circle cx="-20" cy="-20" r="60"/><path d="M25,25 L90,90"/>',
        'chart': '<path d="M-100,90 H100 M-100,90 V-90"/><path d="M-80,50 L-30,0 L10,30 L80,-60"/>',
        'down': '<path d="M-100,-60 L-20,20 L20,-10 L100,70"/><path d="M50,70 H100 V20"/>',
        'up': '<path d="M-100,70 L-20,-10 L20,20 L100,-60"/><path d="M50,-60 H100 V-10"/>',
        'bubble': '<path d="M-100,-70 H100 V40 H-20 L-60,80 V40 H-100Z"/>',
        'eye': '<path d="M-110,0 Q0,-90 110,0 Q0,90 -110,0Z"/><circle cx="0" cy="0" r="30"/>',
        'lock': '<rect x="-70" y="-10" width="140" height="100" rx="12"/><path d="M-40,-10 V-50 Q0,-100 40,-50 V-10"/>',
        'wall': '<path d="M-120,-80 H120 V80 H-120Z M-120,-27 H120 M-120,27 H120 M-60,-80 V-27 M40,-80 V-27 M-20,-27 V27 M80,-27 V27 M-80,27 V80 M20,27 V80"/>',
        'ice': '<path d="M-50,-80 H50 L40,40 H-40Z"/><path d="M0,40 V110"/>',
        'bear': '<path d="M-80,40 q0,-80 60,-80 q20,-30 50,-10 q40,10 40,50 q30,20 10,50 l-140,10 q-30,-6 -20,-20z"/>',
        'flag': '<path d="M-80,100 V-100 M-80,-90 H90 L60,-40 L90,10 H-80"/>',
        'factory': '<path d="M-110,90 V-20 L-60,-60 V-20 L-10,-60 V-20 L40,-60 V-20 L110,-20 V90Z M70,-20 V-100 H100 V-20"/>',
        'warn': '<path d="M0,-95 L105,85 H-105Z"/><path d="M0,-30 V25"/><circle cx="0" cy="55" r="6"/>',
        'question': '<path d="M-40,-50 Q-40,-100 0,-100 Q50,-100 50,-55 Q50,-20 0,0 V30"/><circle cx="0" cy="75" r="8"/>',
    }[kind]
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)">{P}</g>'

# ------------------------------------------------------------------ fondos
def bg_stage(n=2, tint='#0E0B09'):
    xs = {1: (960,), 2: (430, 1490), 3: (330, 960, 1590)}[n]
    o = f'<rect width="1920" height="1080" fill="{tint}"/><radialGradient id="flo" cx=".5" cy="1" r=".7"><stop offset="0" stop-color="#3a2238" stop-opacity=".8"/><stop offset="1" stop-color="#0E0B09" stop-opacity="0"/></radialGradient>'
    o += '<rect width="1920" height="1080" fill="url(#flo)"/>'
    o += ''.join(lamp(x, 0, 70) for x in xs)
    o += '<rect x="0" y="930" width="1920" height="150" fill="#0a0709" opacity=".5"/>' + parts(80, .45)
    return o

def bg_city(sign='SUPERMARKT'):
    crowd = ''
    for i, x in enumerate([120, 260, 1480, 1640, 1800]):
        crowd += person(x, 830 + R.randint(-6, 6), 0.62, GREYS[i % 4], face="neutral", hood=False, rim=False, dim=0.3, flip=R.random() < .5)
    bld = ''; x = -20
    while x < 1960:
        w = R.randint(80, 170); h = R.randint(150, 420)
        bld += f'<rect x="{x}" y="{790-h}" width="{w}" height="{h}" fill="#2b1f36"/>'
        for wy in range(790 - h + 20, 770, 34):
            for wx in range(x + 14, x + w - 14, 26):
                if R.random() < .45: bld += f'<rect x="{wx}" y="{wy}" width="13" height="16" fill="#ffcf8a" opacity="{R.uniform(.25,.7):.2f}"/>'
        x += w + R.randint(4, 30)
    sg = ''
    if sign:
        sg = (f'<rect x="1210" y="300" width="{len(sign)*26+60}" height="64" rx="10" fill="#1a0d1c" stroke="#C05F9A" stroke-width="4" filter="url(#glow)"/>'
              f'<text x="{1240+len(sign)*13}" y="344" text-anchor="middle" font-family="Inter" font-weight="800" font-size="32" letter-spacing="3" fill="#ff9fd0" filter="url(#glow)">{sign}</text>')
    return f'''<rect width="1920" height="1080" fill="url(#nsky)"/>{''.join(f'<circle cx="{R.uniform(0,1920):.0f}" cy="{R.uniform(0,380):.0f}" r="{R.uniform(1,2.2):.1f}" fill="#fff" opacity="{R.uniform(.2,.7):.2f}"/>' for _ in range(70))}
{bld}{sg}<rect x="0" y="600" width="1920" height="200" fill="url(#haze)" opacity=".5"/><rect x="0" y="790" width="1920" height="290" fill="#14101f"/>
<rect x="0" y="786" width="1920" height="6" fill="#3a2a44"/>{street_lamps()}<g filter="url(#blur3)">{crowd}</g>
<path d="M0,990 L1920,990" stroke="#f0c090" stroke-opacity=".12" stroke-width="4" stroke-dasharray="80 60"/>{parts(50,.4)}'''

def bg_airport():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="0" width="1920" height="70" fill="#0c080f"/>'
    for i in range(6):
        x = 60 + i * 320
        o += f'<rect x="{x}" y="160" width="260" height="520" rx="10" fill="#21162a"/>'
        for r in range(4):
            for c in range(3):
                o += f'<rect x="{x+20+c*80}" y="{200+r*120}" width="64" height="40" rx="4" fill="{R.choice(["#E8B83A","#C8102E","#7A4FAE","#E8B83A"])}" opacity=".55"/>'
    o += '<rect x="600" y="80" width="720" height="60" rx="8" fill="#170d22" stroke="#D9A657" stroke-width="3"/><text x="960" y="122" text-anchor="middle" font-family="Inter" font-weight="800" font-size="34" letter-spacing="10" fill="#F3D9A4">DUTY FREE</text>'
    o += '<rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>' + ''.join(lamp(x, 0, 40) for x in (480, 1440))
    return o + parts(60, .4)

def bg_map():
    return '<rect width="1920" height="1080" fill="#0b0d14"/><radialGradient id="mg" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#1d1630"/><stop offset="1" stop-color="#07080c"/></radialGradient><rect width="1920" height="1080" fill="url(#mg)"/>' + parts(60, .35)

def eu_paths(hi=(), col_hi='#7A4FAE', base='#1e1a2a', stroke='#D9A657'):
    o = ''
    for k, d in EU.items():
        if k.startswith('_') or k in ('CI', 'GH'): continue
        f = col_hi if k in hi else base
        o += f'<path d="{d}" fill="{f}" fill-opacity="{.85 if k in hi else .9}" stroke="{stroke}" stroke-opacity="{.9 if k in hi else .35}" stroke-width="{3 if k in hi else 1.5}"/>'
    return o

# ------------------------------------------------------------------ fábricas de planos
def _sh(t0, t1, plate, lays, camv=None, hud=None, flash=False, name='', kind='', screen=()):
    s = Shot(t0, t1, plate, lays, screen=list(screen), cam=camv or cam(), hud=hud, flash=flash, name=name)
    s.kind = kind; return s

def mascot_fn(cx=960, cy=640, r=150, expr='smug', look=0.0, t_in=0.0):
    cache = {}
    def f(img, lt, dur):
        if lt < t_in: return
        bl = (lt % 3.1) < 0.12
        key = (bl,)
        if key not in cache: cache[key] = svg_layer(bust(cx, cy, r, ORANGE, expr, blink=bl, look=look))
        t = cache[key]; bob = 4 * math.sin(lt * 2.2)
        blend(img, t['img'], t['x'], t['y'] + bob, ease((lt - t_in) / .3))
    return Fn(f)

def card_svg(x, y, w, h, kicker, big, label, col='#1F9E6E', bigcol=None):
    bigcol = bigcol or col
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#120e16" fill-opacity=".92" stroke="{col}" stroke-width="5" filter="url(#glow2)"/>'
            f'<text x="{x+w/2}" y="{y+62}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="34" letter-spacing="4" fill="{col}">{kicker}</text>'
            f'<text x="{x+w/2}" y="{y+h*0.62}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="{min(96, int((w-40)/(len(big)*0.62+0.01)))}" fill="#FFF4E6">{big}</text>'
            f'<text x="{x+w/2}" y="{y+h-38}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="32" fill="#d8c8b6">{label}</text></g>')

def stage(t0, t1, title='', sub='', left=None, right=None, expr='smug', mascot=True, extra=(), hud=None, n=2, flash=False, name=''):
    """Escenario con reflectores, mascota y tarjetas. left/right = (kicker, big, label, color, t_in)."""
    lays = []; _st[0] += 1; v = _st[0]
    mx = 960 if (left or right) else [960, 640, 1280][v % 3]
    if mascot: lays.append(mascot_fn(mx, 650, 150, expr, t_in=0))
    for side, c in (('l', left), ('r', right)):
        if not c: continue
        x = 140 if side == 'l' else 1340
        lays.append(L(card_svg(x, 330, 440, 330, c[0], c[1], c[2], c[3]), c[4] if len(c) > 4 else .3, 'pop'))
    for s, ti, an in extra: lays.append(L(s, ti, an))
    scr = []
    if title: scr.append(T(title, 'iblack', 96, GOLDT, 960, 150, .1, 'pop', glow=18, glowcol='#D9A657'))
    if sub: scr.append(T(sub, 'ib', 34, '#E8DCCD', 960, 228, .35, 'fade', spacing=6))
    n2 = [2, 3, 1, 2][v % 4] if n == 2 else n; tint = ['#0E0B09', '#140e1c', '#17181B', '#100b0a'][(v // 2) % 4]
    return _sh(t0, t1, PL(('stage', n2, tint), lambda: bg_stage(n2, tint)), lays, hud=hud, flash=flash, name=name, kind='stage', screen=scr)
_st = [0]

def city(t0, t1, sign='SUPERMARKT', walk=(300, 1100), y=840, s=1.25, shirt=ORANGE, lower=None, corner=None, extra=(), arm='swing', flash=False, name=''):
    lays = [Walker(walk[0], walk[1], y, s, shirt, arm=arm)]
    for s_, ti, an in extra: lays.append(L(s_, ti, an))
    hud = {}
    if lower: hud['lower'] = (lower[0], lower[1], .3)
    if corner: hud['corner'] = (corner, .2)
    return _sh(t0, t1, PL(('city', sign), lambda: bg_city(sign)), lays, camv=(1.0, 1.05, (.45, .55), (.55, .55)), hud=hud, flash=flash, name=name, kind='city')

def figs(t0, t1, people=(), title='', sub='', extra=(), bg='stage', hud=None, flash=False, name=''):
    """Monitos: people = [(x, y, s, shirt, dict(pose))]. Escenario oscuro o ciudad."""
    lays = []
    for p in people:
        x, y, s, shirt = p[:4]; kw = p[4] if len(p) > 4 else {}; s = s * 1.45
        if 'walk' in kw:
            k = dict(kw); w = k.pop('walk'); lays.append(Walker(x, w, y, s, shirt, **k))
        else:
            lays.append(Stander(x, y, s, shirt, **kw))
    for s_, ti, an in extra: lays.append(L(s_, ti, an))
    scr = []
    if title: scr.append(T(title, 'iblack', 84, GOLDT, 960, 140, .1, 'pop', glow=16, glowcol='#D9A657'))
    if sub: scr.append(T(sub, 'ib', 32, '#E8DCCD', 960, 212, .3, 'fade', spacing=6))
    plate = PL(('stage', 3), lambda: bg_stage(3)) if bg == 'stage' else (PL(('city', ''), lambda: bg_city('')) if bg == 'city' else PL(('air',), bg_airport))
    return _sh(t0, t1, plate, lays, hud=hud, flash=flash, name=name, kind='figs', screen=scr)

def closeup(t0, t1, expr='focus', neural=False, hud=None, extra=(), look=0.0, bgk='city', flash=False, name=''):
    plate = PL(('cu', bgk), (lambda: bg_city('')) if bgk == 'city' else (lambda: bg_stage(1)), blur=24)
    neu = make_neural(14, 960, 560, 300, 180, 520) if neural else None
    cache = {}
    def f(img, lt, dur):
        bl = (lt % 2.7) < 0.12
        g = min(1.0, max(0, (lt - 0.2) / 1.4)) if neural else 0
        gi = int(g * 12); key = (bl, gi, round(look * min(1, lt / 1.0), 1))
        if key not in cache:
            cache[key] = svg_layer(bust(960, 600, 290, ORANGE, expr, blink=bl, look=key[2]) + (neural_svg(neu, gi / 12, 3.2, 6) if neural and gi else ''))
        t = cache[key]; blend(img, t['img'], t['x'], t['y'] + 4 * math.sin(lt * 2))
    lays = [Fn(f)] + [L(s, ti, an) for s, ti, an in extra]
    return _sh(t0, t1, plate, lays, camv=(1.0, 1.06, (.5, .5), (.5, .48)), hud=hud, flash=flash, name=name, kind='closeup')

def mapa(t0, t1, hi=(), route=None, pins=(), title='', sub='', arrows=(), hud=None, flash=False, name='', zoom=None):
    """Mapa de Europa: hi = países resaltados; route = (ciudad A, ciudad B); pins = ciudades; arrows = [(A,B,col)]."""
    C = EU['_cities']
    plate = plate_from_svg(bg_map() + eu_paths(()), .25)
    lays = [L(eu_paths(hi), .15, 'fade', .6)] if hi else []
    for i, p in enumerate(pins):
        x, y = C[p]
        lays.append(L(f'<g filter="url(#glow)"><circle cx="{x}" cy="{y}" r="14" fill="#F3D9A4"/><circle cx="{x}" cy="{y}" r="30" fill="none" stroke="#D9A657" stroke-width="4"/></g>'
                      f'<text x="{x}" y="{y-44}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#FFF4E6" stroke="#0b0d14" stroke-width="6" paint-order="stroke">{p.upper()}</text>', .3 + .25 * i, 'pop'))
    allr = ([route + (GOLD2,)] if route else []) + list(arrows)
    for j, (a, b, col) in enumerate(allr):
        (x0, y0), (x1, y1) = C[a], C[b]; mx, my = (x0 + x1) / 2, min(y0, y1) - 140
        lays.append(L(f'<path d="M{x0},{y0} Q{mx},{my} {x1},{y1}" stroke="{col}" stroke-width="8" fill="none" stroke-dasharray="22 14" filter="url(#glow)"/><circle cx="{x1}" cy="{y1}" r="16" fill="{col}"/>', .7 + .4 * j, 'wipe', .9))
    scr = []
    if title: scr.append(T(title, 'iblack', 84, GOLDT, 960, 110, .05, 'pop', glow=16, glowcol='#D9A657'))
    if sub: scr.append(T(sub, 'ib', 32, '#E8DCCD', 960, 180, .3, 'fade', spacing=6))
    cv = zoom or (1.0, 1.12, (.5, .5), (.5, .52))
    sh = _sh(t0, t1, plate, lays, camv=cv, hud=hud, flash=flash, name=name, kind='map', screen=scr)
    sh.pins = [(C[p][0], C[p][1], .3 + .25 * i) for i, p in enumerate(pins)]
    sh.routes = []
    for j, (a, b, col) in enumerate(allr):
        (x0, y0), (x1, y1) = C[a], C[b]; sh.routes.append((x0, y0, (x0 + x1) / 2, min(y0, y1) - 140, x1, y1, col, .7 + .4 * j + .9))
    return sh

def iso(t0, t1, title, bars, card=None, pill='', name='', flash=False, unit=''):
    """Panel 3D isométrico morado: bars=[(label, valor, color)], card=(kicker, big, label)."""
    o = '<rect x="80" y="220" width="1100" height="640" rx="22" fill="#0d0e15" stroke="#7A4FAE" stroke-width="4" filter="url(#glow2)"/>'
    mx = max(b[1] for b in bars); n = len(bars); bw = 120
    lays = [L(o, 0, 'fade')]
    for i, (lab, v, col) in enumerate(bars):
        h = 380 * v / mx; x = 250 + i * (760 / max(1, n - 1) if n > 1 else 0); y = 760
        top = f'M{x},{y-h} l{bw/2},{-bw/4} l{bw/2},{bw/4} l{-bw/2},{bw/4}Z'
        left = f'M{x},{y-h} v{h} l{bw/2},{bw/4} v{-h}Z'; right = f'M{x+bw},{y-h} v{h} l{-bw/2},{bw/4} v{-h}Z'
        shade = col
        s = (f'<g><path d="{left}" fill="{shade}" opacity=".9"/><path d="{right}" fill="{shade}" opacity=".65"/><path d="{top}" fill="#c9a8ff" opacity=".9"/>'
             f'<path d="{top} {left} {right}" fill="none" stroke="#c9a8ff" stroke-width="2" opacity=".8"/>'
             f'<text x="{x+bw/2}" y="{y-h-60}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#FFF4E6">{fmt(v)}{unit}</text>'
             f'<text x="{x+bw/2}" y="{y+90}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="#E8DCCD">{lab}</text></g>')
        lays.append(L(s, .3 + .35 * i, 'up', .5))
    scr = [T(title, 'iblack', 64, '#FFF4E6', 630, 160, .05, 'pop')]
    if card:
        lays.append(L(card_svg(1240, 300, 560, 480, card[0], card[1], card[2], '#D9A657'), .5 + .35 * n, 'pop'))
    if pill:
        scr.append(T(pill, 'ib', 34, '#F3D9A4', 960, 950, .9, 'up', spacing=3))
    return _sh(t0, t1, PL(('dark',), lambda: '<rect width="1920" height="1080" fill="#0b0b10"/>' + parts(70, .35)), lays, camv=(1.0, 1.05, (.5, .5), (.52, .5)), flash=flash, name=name, kind='iso', screen=scr)

def fmt(v):
    if isinstance(v, str): return v
    return (f'{v:,.0f}' if v == int(v) else f'{v:,.1f}').replace(',', 'X').replace('.', ',').replace('X', '.')

def paper(t0, t1, title, kicker='', items=(), stamp=None, flash=True, name=''):
    """Papel crema: título Bebas, objetos SVG, sello rojo opcional (texto)."""
    scr = []
    if kicker: scr.append(T(kicker, 'ib', 36, '#7a2a1e', 960, 120, .05, 'fade', spacing=8))
    scr.append(T(title, 'bebas', 150, INK, 960, 215, .12, 'stamp'))
    lays = [L(s, ti, an) for s, ti, an in items]
    if stamp:
        lays.append(L(f'<g transform="translate({stamp[1]},{stamp[2]}) rotate(-9)"><rect x="-300" y="-70" width="600" height="140" rx="14" fill="none" stroke="#CE3859" stroke-width="12"/>'
                      f'<text x="0" y="36" text-anchor="middle" font-family="Bebas Neue" font-size="110" fill="#CE3859">{stamp[0]}</text></g>', stamp[3] if len(stamp) > 3 else 1.0, 'stamp'))
    return _sh(t0, t1, TEXP('papel'), lays, camv=(1.0, 1.06, (.5, .48), (.5, .52)), flash=flash, name=name, kind='paper', screen=scr)

def black(t0, t1, big, sub='', items=(), col='#FFFFFF', size=330, count=None, flash=False, name='', bigy=500):
    """Fondo negro texturizado: cifra gigante (o contador) + recortes SVG."""
    lays = [L(s, ti, an) for s, ti, an in items]
    scr = []
    hud = None
    if count:
        hud = {'counter': (count, '', .1, bigy)}; _iscount = True
    else:
        scr.append(T(big, 'bebas', size, col, 960, bigy, .1, 'stamp', glow=10, glowcol='#E0622A', shadow=12))
    if sub: scr.append(T(sub, 'ib', 44, '#E8DCCD', 960, bigy + size * .55, .5, 'up', spacing=5))
    sh = _sh(t0, t1, TEXP('negro'), lays, camv=(1.0, 1.07, (.5, .5), (.5, .5)), hud=hud, flash=flash, name=name, kind='black', screen=scr)
    sh.big = (big, size, bigy, bool(sub)); return sh

def grid(t0, t1, items=(), title='', sticker=None, flash=False, name=''):
    lays = [L(s, ti, an) for s, ti, an in items]
    scr = []
    if title: scr.append(T(title, 'bebas', 130, '#FFFFFF', 960, 150, .05, 'stamp', glow=10, glowcol='#2D0BA5', shadow=10))
    if sticker: scr.append(sticker_layer(*sticker))
    return _sh(t0, t1, TEXP('cuadricula'), lays, camv=(1.0, 1.06, (.5, .5), (.5, .5)), flash=flash, name=name, kind='grid', screen=scr)

def bars2(t0, t1, title, data, source='', unit='', flash=False, name=''):
    """Barras 2D en escenario: data=[(label, valor, color)]."""
    mx = max(v for _, v, _ in data); n = len(data); bw = min(220, 1100 / n)
    lays = []
    for i, (lab, v, col) in enumerate(data):
        h = 470 * v / mx; x = 960 - (n * bw * 1.35) / 2 + i * bw * 1.35
        lays.append(L(f'<g><rect x="{x}" y="{860-h}" width="{bw}" height="{h}" rx="10" fill="{col}" filter="url(#glow2)"/>'
                      f'<text x="{x+bw/2}" y="{840-h}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="56" fill="#FFF4E6">{fmt(v)}{unit}</text>'
                      f'<text x="{x+bw/2}" y="{915}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="32" fill="#E8DCCD">{lab}</text></g>', .3 + .4 * i, 'up', .5))
    scr = [T(title, 'iblack', 76, GOLDT, 960, 140, .05, 'pop', glow=14, glowcol='#D9A657')]
    if source: scr.append(T('Quelle: ' + source, 'ib', 26, '#9e8c7a', 1860, 1040, .5, 'fade', anchor='r'))
    return _sh(t0, t1, PL(('stage', 2), lambda: bg_stage(2)), lays, camv=(1.0, 1.04, (.5, .5), (.5, .5)), flash=flash, name=name, kind='bars', screen=scr)

def line(t0, t1, title, pts, labels, source='', col='#CE3859', marks=(), flash=False, name=''):
    """Línea que se dibuja: pts en [0..1] (y=1 arriba)."""
    X0, X1, Y0, Y1 = 220, 1700, 860, 320
    P_ = [(X0 + (X1 - X0) * i / (len(pts) - 1), Y0 - (Y0 - Y1) * v) for i, v in enumerate(pts)]
    d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in P_)
    axis = f'<path d="M{X0},{Y0} H{X1}" stroke="#5a4a5a" stroke-width="3"/>' + ''.join(
        f'<text x="{P_[i][0]:.0f}" y="{Y0+56}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="32" fill="#cbb9a6">{l}</text>' for i, l in enumerate(labels) if l)
    lays = [L(axis, 0, 'fade'), L(f'<path d="{d}" stroke="{col}" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round" filter="url(#glow)"/>', .3, 'wipe', 1.6)]
    for (i, txt, ti) in marks:
        x, y = P_[i]
        lays.append(L(f'<circle cx="{x}" cy="{y}" r="16" fill="#FFF4E6"/><text x="{x}" y="{y-36}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="48" fill="#FFF4E6" stroke="#0E0B09" stroke-width="8" paint-order="stroke">{txt}</text>', ti, 'pop'))
    scr = [T(title, 'iblack', 72, GOLDT, 960, 140, .05, 'pop', glow=14, glowcol='#D9A657')]
    if source: scr.append(T('Quelle: ' + source, 'ib', 26, '#9e8c7a', 1860, 1040, .5, 'fade', anchor='r'))
    sh = _sh(t0, t1, PL(('dark2',), lambda: '<rect width="1920" height="1080" fill="#0c0a10"/>' + lamp(960, 0, 40) + parts(50, .3)), lays,
               camv=(1.0, 1.04, (.5, .5), (.5, .5)), flash=flash, name=name, kind='line', screen=scr)
    sh.linepts = P_; sh.linecol = col; return sh

def quote(t0, t1, text, who, source='', flash=False, name='', col='#D9A657'):
    """Cita en pantalla con fuente (sustituye clips de TV/entrevistas)."""
    lines = wrap_txt(text, 34)
    o = f'<rect x="200" y="{470-len(lines)*45-90}" width="1520" height="{len(lines)*90+250}" rx="24" fill="#120e16" stroke="{col}" stroke-width="5" filter="url(#glow2)"/>'
    o += f'<text x="260" y="{470-len(lines)*45+10}" font-family="Bebas Neue" font-size="200" fill="{col}" opacity=".6">„</text>'
    lays = [L(o, 0, 'pop')]
    scr = [T(l, 'iblack', 76, '#FFF4E6', 960, 470 - len(lines) * 45 + 60 + k * 90, .25 + .12 * k, 'up') for k, l in enumerate(lines)]
    scr.append(T('— ' + who, 'ib', 36, col, 960, 470 + len(lines) * 45 + 100, .6 + .1 * len(lines), 'fade'))
    if source: scr.append(T('Quelle: ' + source, 'ib', 26, '#9e8c7a', 1860, 1040, .5, 'fade', anchor='r'))
    return _sh(t0, t1, PL(('stage', 1), lambda: bg_stage(1)), lays, camv=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name, kind='quote', screen=scr)

def wrap_txt(s, n):
    out = []; cur = ''
    for w in s.split():
        if len(cur) + len(w) + 1 > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: out.append(cur)
    return out

def headline(t0, t1, lines, outlet='', flash=False, name=''):
    """Recorte de periódico (titular) sobre papel; recreado, sin logos de medios."""
    o = '<g transform="rotate(-2 960 540)"><rect x="300" y="250" width="1320" height="560" fill="#f4ede0" stroke="#b9ab92" stroke-width="3"/>'
    o += '<path d="M340,330 H1580" stroke="#1d1712" stroke-width="5"/><path d="M340,760 H1580 M340,730 H1400" stroke="#cfc3ad" stroke-width="14"/></g>'
    lays = [L(o, 0, 'pop')]
    scr = []
    if outlet: scr.append(T(outlet, 'ib', 30, '#5a4a3a', 960, 300, .1, 'fade', spacing=8))
    for k, l in enumerate(lines):
        scr.append(T(l, 'bebas', 120, INK, 960, 430 + k * 120, .3 + .2 * k, 'up'))
    return _sh(t0, t1, TEXP('papel', .8), lays, camv=(1.0, 1.06, (.5, .5), (.5, .5)), flash=flash, name=name, kind='headline', screen=scr)

def chapter(t0, t1, num, title, bg='paper', flash=True, name=''):
    """Título de capítulo; el fondo varía (paper / black / grid / stage)."""
    if bg == 'paper': plate, ink, sub = TEXP('papel'), INK, '#7a2a1e'
    elif bg == 'black': plate, ink, sub = TEXP('negro'), '#FFFFFF', '#E0622A'
    elif bg == 'grid': plate, ink, sub = TEXP('cuadricula'), '#FFFFFF', '#F3D9A4'
    else: plate, ink, sub = PL(('stage', 1), lambda: bg_stage(1)), GOLDT, '#E0622A'
    scr = [T(f'FEHLER NUMMER {num}', 'bebas', 120, sub, 960, 400, .05, 'stamp', spacing=4),
           T(title, 'bebas', 220, ink, 960, 560, .45, 'up', shadow=8 if bg != 'paper' else 0)]
    return _sh(t0, t1, plate, [], camv=(1.0, 1.08, (.5, .5), (.5, .5)), flash=flash, name=name, kind='chapter', screen=scr)

def countdown(t0, t1, start=3, name=''):
    def f(fr, lt, dur):
        k = max(1, start - int(lt / (dur / start)))
        ph = (lt % (dur / start)) / (dur / start)
        cv2.circle(fr, (960, 540), 330, (230, 230, 230), 4, cv2.LINE_AA); cv2.circle(fr, (960, 540), 300, (230, 230, 230), 2, cv2.LINE_AA)
        cv2.line(fr, (0, 540), (1920, 540), (200, 200, 200), 2); cv2.line(fr, (960, 0), (960, 1080), (200, 200, 200), 2)
        ang = int(360 * ph)
        ov = fr.copy(); cv2.ellipse(ov, (960, 540), (900, 900), -90, 0, ang, (60, 60, 60), -1); cv2.addWeighted(ov, .5, fr, .5, 0, dst=fr)
        t = text_tile(str(k), 'bebas', 420, '#F4F4F4'); blend(fr, t, 960 - t.shape[1] / 2, 540 - t.shape[0] / 2)
    class _S:
        world = False
        def draw(self, fr, lt, dur): f(fr, lt, dur)
    plate = (TEXP('negro', .7) * np.array([1, 1, 1])).astype(np.uint8)
    return _sh(t0, t1, plate, [], camv=(1, 1, (.5, .5), (.5, .5)), name=name, kind='countdown', screen=[_S()])

def tob_scene(t0, t1, title='', items=(), bg='stage', flash=False, name='', sub=''):
    """Producto dibujado en el centro sobre escenario/negro/cuadrícula."""
    plate = {'stage': PL(('stage', 1), lambda: bg_stage(1)), 'black': TEXP('negro'), 'grid': TEXP('cuadricula'), 'paper': TEXP('papel')}[bg]
    lays = [L(s, ti, an) for s, ti, an in items]
    scr = []
    if title: scr.append(T(title, 'bebas' if bg in ('black', 'grid', 'paper') else 'iblack', 140 if bg != 'stage' else 88,
                           INK if bg == 'paper' else (GOLDT if bg == 'stage' else '#FFFFFF'), 960, 160, .05, 'pop', glow=0 if bg == 'paper' else 14, glowcol='#D9A657'))
    if sub: scr.append(T(sub, 'ib', 34, '#5a4a3a' if bg == 'paper' else '#E8DCCD', 960, 240, .3, 'fade', spacing=5))
    return _sh(t0, t1, plate, lays, flash=flash, name=name, kind='product', screen=scr)

# ------------------------------------------------------------------ material del editor + superposiciones
def real(t0, t1, num, fname, desc, search='', ref='', prio='imprescindible', ov=(), name=''):
    base = np.zeros((WH, WW, 3), np.uint8); base[:] = (24, 14, 20)
    cv2.rectangle(base, (60, 60), (WW - 60, WH - 60), (87, 166, 217), 3, cv2.LINE_AA)
    a = text_tile(f'MATERIAL DEL EDITOR  {num:02d}', 'iblack', 60, GOLDT, 3); b = text_tile(fname, 'ib', 44, '#FFF4E6')
    blend(base, a, WW / 2 - a.shape[1] / 2, 220); blend(base, b, WW / 2 - b.shape[1] / 2, 330)
    for i, ln in enumerate(wrap_txt(desc, 60)[:4]):
        t = text_tile(ln, 'isb', 36, '#cbb9a6'); blend(base, t, WW / 2 - t.shape[1] / 2, 440 + i * 56)
    sh = Shot(t0, t1, base, [], cam=(1.0, 1.0, (.5, .5), (.5, .5)), name=name or f'real{num}')
    sh.real = dict(num=num, fname=fname, desc=desc, search=search, ref=ref, prio=prio); sh.kind = 'real'
    sh.screen += list(ov)
    return sh

def ov_text(txt, y=540, size=200, col='#FFFFFF', t_in=.1, anim='stamp', fnt='bebas', glow=0, shadow=16, x=960):
    return T(txt, fnt, size, col, x, y, t_in, anim, glow=glow, glowcol='#E0622A', shadow=shadow)

def sticker_layer(txt, x, y, t_in=.6, bg='#D9A657', col='#1d1712', rot=-6, size=64):
    t = text_tile(txt.replace('ē', 'e').replace('Ē', 'E'), 'hand', size, col)
    h, w = t.shape[:2]; pad = 22
    card = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.uint8)
    cv2.rectangle(card, (0, 0), (card.shape[1] - 1, card.shape[0] - 1), tuple(hexrgb(bg)[::-1]) + (255,), -1)
    blend(card, t, pad, pad); card[..., 3] = 255
    sh = np.zeros((card.shape[0] + 12, card.shape[1] + 12, 4), np.uint8); sh[12:, 12:, 3] = 90; blend(sh, card, 0, 0)
    M = cv2.getRotationMatrix2D((sh.shape[1] / 2, sh.shape[0] / 2), -rot, 1.0); big = int(max(sh.shape[:2]) * 1.3)
    M[0, 2] += (big - sh.shape[1]) / 2; M[1, 2] += (big - sh.shape[0]) / 2
    r = cv2.warpAffine(sh, M, (big, big), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    return Layer({'img': r, 'x': x - big / 2, 'y': y - big / 2}, t_in, 'pop', .35, world=False)
ov_sticker = sticker_layer

_icache = {}
def ov_icon(kind, x, y, t_in=.4, size=200):
    k = (kind, size)
    if k not in _icache:
        s = size
        if kind == 'x': body = f'<path d="M{-s*.32},{-s*.32} L{s*.32},{s*.32} M{s*.32},{-s*.32} L{-s*.32},{s*.32}" stroke="#CE3859" stroke-width="{s*0.12}" stroke-linecap="round"/>'
        elif kind == 'check': body = f'<path d="M{-s*.3},0 L{-s*.08},{s*.22} L{s*.32},{-s*.25}" stroke="#54D999" stroke-width="{s*0.12}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == 'circle': body = f'<ellipse cx="0" cy="0" rx="{s*.9}" ry="{s*.5}" fill="none" stroke="#CE3859" stroke-width="{s*0.05}"/>'
        elif kind == 'arrow': body = f'<path d="M{-s*.6},{s*.3} Q{-s*.1},{-s*.4} {s*.45},{-s*.05}" stroke="#F3D9A4" stroke-width="{s*0.06}" fill="none" stroke-linecap="round"/><path d="M{s*.2},{-s*.25} L{s*.5},{-s*.03} L{s*.22},{s*.18}" stroke="#F3D9A4" stroke-width="{s*0.06}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == 'warn': body = f'<path d="M0,{-s*.4} L{s*.42},{s*.32} H{-s*.42}Z" fill="#E0622A" stroke="#fff" stroke-width="{s*.04}" stroke-linejoin="round"/><path d="M0,{-s*.12} V{s*.1}" stroke="#fff" stroke-width="{s*.07}" stroke-linecap="round"/><circle cx="0" cy="{s*.2}" r="{s*.04}" fill="#fff"/>'
        elif kind == 'q': body = f'<text x="0" y="{s*.35}" text-anchor="middle" font-family="Bebas Neue" font-size="{s}" fill="#F3D9A4">?</text>'
        elif kind == 'bang': body = f'<text x="0" y="{s*.35}" text-anchor="middle" font-family="Bebas Neue" font-size="{s}" fill="#CE3859">!!!</text>'
        elif kind == 'no': body = f'<circle cx="0" cy="0" r="{s*.42}" fill="none" stroke="#CE3859" stroke-width="{s*.08}"/><path d="M{-s*.3},{s*.3} L{s*.3},{-s*.3}" stroke="#CE3859" stroke-width="{s*.08}"/>'
        else: body = icon_line(kind, 0, 0, s / 200)
        _icache[k] = svg_layer(f'<g transform="translate(960,540)" filter="url(#glow)">{body}</g>')
    t = _icache[k]
    return Layer({'img': t['img'], 'x': x - t['img'].shape[1] / 2 / 1.0, 'y': y - t['img'].shape[0] / 2}, t_in, 'pop', .35, world=False)

def ov_lower(title, sub, t_in=.2):
    class _L:
        world = False
        def draw(self, fr, lt, dur): draw_hud(fr, {'lower': (title, sub, t_in)}, lt)
    return _L()
def ov_hud(**h):
    class _H:
        world = False
        def draw(self, fr, lt, dur): draw_hud(fr, h, lt)
    return _H()

def btn(kind, t_in, y=880):
    if kind == 'sub':
        body = (f'<g transform="translate(960,{y})"><rect x="-330" y="-70" width="660" height="140" rx="70" fill="#CE3859" filter="url(#glow2)"/>'
                '<text x="40" y="24" text-anchor="middle" font-family="Inter" font-weight="900" font-size="62" letter-spacing="4" fill="#fff">ABONNIEREN</text>'
                '<path d="M-270,-28 l54,28 l-54,28z" fill="#fff"/></g>')
    else:
        body = (f'<g transform="translate(960,{y})"><rect x="-360" y="-70" width="720" height="140" rx="70" fill="#120e16" stroke="#D9A657" stroke-width="6" filter="url(#glow2)"/>'
                '<text x="60" y="22" text-anchor="middle" font-family="Inter" font-weight="900" font-size="56" letter-spacing="3" fill="#F3D9A4">KOMMENTIEREN</text>'
                '<path d="M-310,-36 h84 a12,12 0 0 1 12,12 v42 a12,12 0 0 1 -12,12 h-52 l-22,20 v-20 h-10 a12,12 0 0 1 -12,-12 v-42 a12,12 0 0 1 12,-12z" fill="#F3D9A4"/></g>')
    lay = svg_layer(body)
    lay['x'] = lay['x'] / 1.1; lay['y'] = lay['y'] / 1.1
    lay['img'] = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    return Layer(lay, t_in, 'pop', .4, world=False)

def with_sub(shot, txt):
    shot.hud = dict(shot.hud or {}); shot.hud['sub'] = txt; return shot

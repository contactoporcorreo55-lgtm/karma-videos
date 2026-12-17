# Piezas nuevas (desde Prime): mapa mundial, objetos de bebidas, iconos extra y "chips" de palabras clave.
import json, os
from scenes_de import *
from scenes_de import _sh

WELT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'welt.json')))

def welt_paths(hi=(), col_hi='#7A4FAE', base='#1e1a2a', stroke='#D9A657'):
    o = ''
    for k, d in WELT.items():
        if k.startswith('_') or k == 'ATA': continue
        f = col_hi if k in hi else base
        o += f'<path d="{d}" fill="{f}" fill-opacity="{.9 if k in hi else .9}" stroke="{stroke}" stroke-opacity="{.9 if k in hi else .3}" stroke-width="{2.5 if k in hi else 1}"/>'
    return o

def welt(t0, t1, hi=(), pins=(), arrows=(), title='', sub='', zoom=None, hud=None, flash=False, extra=(), col_hi='#7A4FAE'):
    """Mapa mundial: hi = códigos ISO3 (USA, GBR, DEU…); pins = ciudades de welt.json; arrows = [(A, B, color)]."""
    C = WELT['_cities']
    plate = plate_from_svg(bg_map() + welt_paths(()), .25)
    lays = [L(welt_paths(hi, col_hi), .15, 'fade', .6)] if hi else []
    for i, p in enumerate(pins):
        x, y = C[p]
        lays.append(L(f'<g filter="url(#glow)"><circle cx="{x}" cy="{y}" r="10" fill="#F3D9A4"/><circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#D9A657" stroke-width="4"/></g>'
                      f'<text x="{x}" y="{y-34}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#FFF4E6" stroke="#0b0d14" stroke-width="6" paint-order="stroke">{p.upper()}</text>', .3 + .25 * i, 'pop'))
    for j, (a, b, col) in enumerate(arrows):
        (x0, y0), (x1, y1) = C[a], C[b]; mx, my = (x0 + x1) / 2, min(y0, y1) - 160
        lays.append(L(f'<path d="M{x0},{y0} Q{mx},{my} {x1},{y1}" stroke="{col}" stroke-width="7" fill="none" stroke-dasharray="20 12" filter="url(#glow)"/><circle cx="{x1}" cy="{y1}" r="12" fill="{col}"/>', .7 + .35 * j, 'wipe', .9))
    for it in extra: lays.append(L(*it) if isinstance(it, tuple) else it)
    scr = []
    if title: scr.append(T(title, 'iblack', 84, GOLDT, 960, 110, .05, 'pop', glow=16, glowcol='#D9A657'))
    if sub: scr.append(T(sub, 'ib', 32, '#E8DCCD', 960, 180, .3, 'fade', spacing=6))
    sh = _sh(t0, t1, plate, lays, camv=zoom or (1.0, 1.1, (.5, .5), (.5, .5)), hud=hud, flash=flash, kind='map', screen=scr)
    sh.pins = [(C[p][0], C[p][1], .3 + .25 * i) for i, p in enumerate(pins)]
    sh.routes = [(C[a][0], C[a][1], (C[a][0] + C[b][0]) / 2, min(C[a][1], C[b][1]) - 160, C[b][0], C[b][1], col, .7 + .35 * j + .9) for j, (a, b, col) in enumerate(arrows)]
    return sh

# ---------------------------------------------------------------- objetos
FLAV = {'blau': ('#2a7bff', '#8fd3ff'), 'rot': ('#e3264f', '#ff9db0'), 'gelb': ('#ffc21a', '#fff19a'), 'lila': ('#8c3cff', '#d2a8ff'),
        'gruen': ('#22c46e', '#a8f5c9'), 'orange': ('#ff7a1a', '#ffd0a0'), 'eis': ('#4fd8ff', '#e2fbff')}
def bottle(x, y, s=1.0, flav='blau', label='PRIME', ice=False):
    """Botella deportiva genérica de colores (sin logotipo de marca, solo el nombre en texto)."""
    c1, c2 = FLAV[flav]
    return (f'<g transform="translate({x},{y}) scale({s})"><!--hero-->'
            f'<rect x="-34" y="-330" width="68" height="44" rx="8" fill="#1d1d24" stroke="#fff" stroke-opacity=".25"/>'
            f'<path d="M-30,-290 L30,-290 L58,-230 L70,-160 L70,250 Q70,290 30,290 L-30,290 Q-70,290 -70,250 L-70,-160 L-58,-230 Z" fill="{c1}"/>'
            f'<path d="M-44,-225 L-50,240" stroke="{c2}" stroke-width="14" stroke-linecap="round" opacity=".55"/>'
            f'<rect x="-70" y="-60" width="140" height="170" fill="#0f0f16" opacity=".88"/>'
            f'<text x="0" y="40" text-anchor="middle" font-family="Bebas Neue" font-size="72" fill="{c2}">{label}</text>'
            + ('<text x="0" y="90" text-anchor="middle" font-family="Inter" font-weight="900" font-size="22" fill="#e2fbff">ICE</text>' if ice else '')
            + '</g>')
def can(x, y, s=1.0, col='#e3264f', label='ENERGY', mg=None):
    return (f'<g transform="translate({x},{y}) scale({s})"><!--hero-->'
            f'<rect x="-70" y="-200" width="140" height="400" rx="22" fill="{col}"/><rect x="-70" y="-200" width="140" height="26" rx="12" fill="#cfd3dc"/>'
            f'<rect x="-70" y="174" width="140" height="26" rx="12" fill="#9aa0ad"/><path d="M-52,-160 L-52,160" stroke="#fff" stroke-width="10" opacity=".35"/>'
            f'<text x="0" y="10" text-anchor="middle" font-family="Bebas Neue" font-size="54" fill="#fff" transform="rotate(-90 0 0)">{label}</text>'
            + (f'<g transform="translate(0,120)"><rect x="-62" y="-30" width="124" height="54" rx="10" fill="#0E0B09"/><text x="0" y="12" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#F3D9A4">{mg} mg</text></g>' if mg else '')
            + '</g>')
def cup(x, y, s=1.0, mg=None):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,-90 L80,-90 L64,110 Q60,130 40,130 L-40,130 Q-60,130 -64,110 Z" fill="#f2e6d0"/>'
            f'<path d="M80,-50 Q140,-50 130,20 Q120,70 70,60" stroke="#f2e6d0" stroke-width="18" fill="none"/><ellipse cx="0" cy="-88" rx="80" ry="16" fill="#5b3a22"/>'
            f'<path d="M-30,-130 q-20,-30 0,-60 M10,-130 q-20,-30 0,-60" stroke="#c9c2d6" stroke-width="6" fill="none" opacity=".6"/>'
            + (f'<text x="0" y="40" text-anchor="middle" font-family="Inter" font-weight="900" font-size="34" fill="#1d1712">{mg} mg</text>' if mg else '') + '</g>')
def gloves(x, y, s=1.0, col='#CE3859'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-120,-60 Q-120,-140 -40,-140 Q20,-140 20,-60 L20,40 Q20,80 -20,80 L-90,80 Q-120,80 -120,40 Z" fill="{col}"/>'
            f'<rect x="-110" y="80" width="120" height="50" rx="10" fill="#fff4e6"/>'
            f'<g transform="translate(150,0) scale(-1,1)"><path d="M-120,-60 Q-120,-140 -40,-140 Q20,-140 20,-60 L20,40 Q20,80 -20,80 L-90,80 Q-120,80 -120,40 Z" fill="#2a7bff"/><rect x="-110" y="80" width="120" height="50" rx="10" fill="#fff4e6"/></g></g>')
def live_screen(x, y, s=1.0, txt='LIVE'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-320" y="-190" width="640" height="380" rx="20" fill="#120e16" stroke="#D9A657" stroke-width="6" filter="url(#glow2)"/>'
            f'<rect x="-290" y="-160" width="580" height="320" rx="10" fill="#1d1630"/><rect x="-270" y="-140" width="120" height="44" rx="8" fill="#CE3859"/>'
            f'<text x="-210" y="-108" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="#fff">{txt}</text>'
            f'<circle cx="-90" cy="40" r="60" fill="#E0622A"/><circle cx="90" cy="40" r="60" fill="#2a7bff"/><rect x="-300" y="190" width="40" height="70" fill="#2a2234"/><rect x="-60" y="190" width="120" height="30" fill="#2a2234"/></g>')
def doc(x, y, s=1.0, title='KLAGE', line2=''):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-4)"><rect x="-170" y="-220" width="340" height="440" fill="#E0CAA1"/><path d="M110,-220 L170,-160 L110,-160Z" fill="#b89d6e"/>'
            f'<text x="0" y="-140" text-anchor="middle" font-family="Bebas Neue" font-size="64" fill="#1d1712">{title}</text>'
            + ''.join(f'<rect x="-130" y="{-100+i*36}" width="{260 - (i % 3) * 50}" height="12" fill="#7a6a55" opacity=".6"/>' for i in range(8))
            + (f'<text x="0" y="200" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#CE3859">{line2}</text>' if line2 else '') + '</g>')
def crowd(x0, x1, y, n=9, seed=1):
    import random
    r = random.Random(seed); o = ''
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + r.uniform(-14, 14); s = r.uniform(.8, 1.05); c = r.choice(['#3a2f4a', '#2f3a4a', '#4a2f38', '#2f4a3a'])
        o += f'<g transform="translate({x:.0f},{y}) scale({s:.2f})"><circle cx="0" cy="-150" r="30" fill="#14101a"/><path d="M-40,-115 Q0,-130 40,-115 L48,0 L-48,0Z" fill="{c}"/></g>'
    return o
def flag(x, y, s, cols):
    w = 180 / len(cols)
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<rect x="{-90 + i * w}" y="-60" width="{w + .5}" height="120" fill="{c}"/>' for i, c in enumerate(cols)) + ('<path d="M-62,-38 H-28 V-6 Q-28,14 -45,22 Q-62,14 -62,-6Z" fill="#0000FF" stroke="#FF0000" stroke-width="4"/><path d="M-58,8 L-50,-12 L-45,-2 L-40,-12 L-32,8Z" fill="#fff"/>' if cols == SI_FLAG else '') + '<rect x="-90" y="-60" width="180" height="120" fill="none" stroke="#fff4e6" stroke-width="4"/></g>'
def flag_h(x, y, s, cols):
    h = 120 / len(cols)
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<rect x="-90" y="{-60 + i * h}" width="180" height="{h + .5}" fill="{c}"/>' for i, c in enumerate(cols)) + ('<path d="M-62,-38 H-28 V-6 Q-28,14 -45,22 Q-62,14 -62,-6Z" fill="#0000FF" stroke="#FF0000" stroke-width="4"/><path d="M-58,8 L-50,-12 L-45,-2 L-40,-12 L-32,8Z" fill="#fff"/>' if cols == SI_FLAG else '') + '<rect x="-90" y="-60" width="180" height="120" fill="none" stroke="#fff4e6" stroke-width="4"/></g>'
def uk_flag(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-60" width="180" height="120" fill="#012169"/><path d="M-90,-60 L90,60 M90,-60 L-90,60" stroke="#fff" stroke-width="24"/>'
            f'<path d="M-90,-60 L90,60 M90,-60 L-90,60" stroke="#C8102E" stroke-width="8"/><path d="M0,-60 V60 M-90,0 H90" stroke="#fff" stroke-width="36"/><path d="M0,-60 V60 M-90,0 H90" stroke="#C8102E" stroke-width="20"/></g>')
DE_FLAG = ['#000000', '#DD0000', '#FFCE00']; AT_FLAG = ['#C8102E', '#FFFFFF', '#C8102E']; PL_FLAG = ['#FFFFFF', '#DC143C']; SI_FLAG = ['#FFFFFF', '#0000FF', '#FF0000']
def us_flag(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<rect x="-90" y="{-60 + i * 120 / 13}" width="180" height="{120 / 13 + .3}" fill="{"#B22234" if i % 2 == 0 else "#fff"}"/>' for i in range(13))
    return o + '<rect x="-90" y="-60" width="80" height="64" fill="#3C3B6E"/><rect x="-90" y="-60" width="180" height="120" fill="none" stroke="#fff4e6" stroke-width="4"/></g>'
def tag(x, y, txt, col='#CE3859', size=44, rot=-6):
    w = len(txt) * size * .62 + 50
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w/2}" y="{-size*.9}" width="{w}" height="{size*1.5}" rx="12" fill="{col}" stroke="#0E0B09" stroke-width="5"/>'
            f'<text x="0" y="{size*.25}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="{size}" fill="#FFF4E6">{txt}</text></g>')
def pill(x, y, txt, col='#D9A657', size=36):
    w = len(txt) * size * .62 + 60
    return (f'<g><rect x="{x-w/2}" y="{y-size}" width="{w}" height="{size*1.6}" rx="{size*.8}" fill="#17181B" stroke="{col}" stroke-width="4"/>'
            f'<text x="{x}" y="{y+size*.3}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="{size}" fill="#FFF4E6">{txt}</text></g>')

def ov_svg(svg, t_in=.3, anim='pop', dur=.35):
    """SVG dibujado en coordenadas de pantalla (1920x1080) como capa de pantalla."""
    t = svg_layer(svg); im = t['img']; f = 1 / mg_S()
    im2 = cv2.resize(im, (max(1, int(im.shape[1] * f)), max(1, int(im.shape[0] * f))), interpolation=cv2.INTER_AREA)
    return Layer({'img': im2, 'x': t['x'] * f, 'y': t['y'] * f}, t_in, anim, dur, world=False)
def mg_S():
    from engine import WW
    return WW / 1920.0
def X(sh, *layers):
    sh.screen += [l for l in layers if l is not None]; return sh

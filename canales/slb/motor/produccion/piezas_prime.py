# Piezas propias para el video de Prime (Se Lo Buscaron). Todo dibujado por nosotros: sin logos reales.
from fabricas import *
import motion2 as M2
from motion2 import UV, AMB, MAG, AQUA
import cuartos as _C
from cuartos import room, window, ceiling_lamp, shade

AZUL, ROJA, AMAR, MORA = '#2f7dff', '#ff3b4f', '#ffcf2e', '#8a4dff'
SABOR = {'azul': AZUL, 'roja': ROJA, 'amarilla': AMAR, 'morada': MORA, 'verde': '#2ce5a0', 'naranja': '#ff8a2e'}

def bottle(x, y, s=1, col=AZUL, label='PRIME', rot=0, water=False):
    """Botella deportiva genérica (cuerpo transparente con líquido de color, tapa del mismo color, etiqueta)."""
    liq = '#cfe8ff' if water else col
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><ellipse cx="8" cy="250" rx="90" ry="16" fill="#000" opacity=".15"/>'
            f'<rect x="-46" y="-300" width="92" height="56" rx="12" fill="{col}" stroke="{shade(col,.7)}" stroke-width="5"/>'
            f'<path d="M-40,-246 H40 Q60,-200 86,-160 V220 Q86,250 56,250 H-56 Q-86,250 -86,220 V-160 Q-60,-200 -40,-246Z" fill="#eaf6ff" fill-opacity=".55" stroke="#b9d6ec" stroke-width="5"/>'
            f'<path d="M-80,-120 H80 V218 Q80,244 54,244 H-54 Q-80,244 -80,218Z" fill="{liq}" opacity=".88"/>'
            f'<rect x="-86" y="-60" width="172" height="160" fill="#ffffff"/><rect x="-86" y="-60" width="172" height="26" fill="{col}"/>'
            f'<text x="0" y="40" text-anchor="middle" font-family="SLB Display" font-size="52" letter-spacing="2" fill="#1e1a2e">{label}</text>'
            f'<text x="0" y="80" text-anchor="middle" font-family="SLB UI" font-size="18" letter-spacing="3" fill="{col}">HIDRATACIÓN</text>'
            f'<path d="M-60,-200 Q-70,0 -62,200" stroke="#ffffff" stroke-opacity=".6" stroke-width="10" fill="none" stroke-linecap="round"/></g>')

def bottles_row(y=600, s=.9, cols=('azul', 'roja', 'amarilla', 'morada'), x0=None, gap=330):
    n = len(cols); x0 = x0 if x0 is not None else 960 - (n - 1) * gap / 2
    return ''.join(bottle(x0 + i * gap, y, s, SABOR[c], rot=(i % 2 * 2 - 1) * 3) for i, c in enumerate(cols))

def can(x, y, s=1, col='#1e1a2e', acc=AMAR, label='ENERGY', mg_='200 MG'):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="6" cy="210" rx="80" ry="14" fill="#000" opacity=".15"/>'
            f'<rect x="-80" y="-190" width="160" height="390" rx="26" fill="{col}" stroke="#9aa1ad" stroke-width="6"/>'
            f'<rect x="-70" y="-200" width="140" height="24" rx="10" fill="#c9ced8"/><rect x="-80" y="-60" width="160" height="12" fill="{acc}"/>'
            f'<text x="0" y="20" text-anchor="middle" font-family="SLB Display" font-size="46" fill="#ffffff">PRIME</text>'
            f'<text x="0" y="62" text-anchor="middle" font-family="SLB UI" font-size="20" letter-spacing="3" fill="{acc}">{label}</text>'
            f'<rect x="-62" y="100" width="124" height="44" rx="10" fill="{acc}"/><text x="0" y="132" text-anchor="middle" font-family="SLB Display" font-size="30" fill="#1e1a2e">{mg_}</text></g>')

def coffee(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,-80 H80 L66,90 Q64,110 44,110 H-44 Q-64,110 -66,90Z" fill="#ffffff" stroke="#c9b8c0" stroke-width="6"/>'
            '<path d="M80,-40 Q130,-40 126,10 Q122,50 74,50" stroke="#c9b8c0" stroke-width="12" fill="none"/><ellipse cx="0" cy="-80" rx="80" ry="16" fill="#6b3b26"/>'
            '<path d="M-30,-110 q10,-30 0,-60 M10,-110 q10,-30 0,-60" stroke="#c9c2d8" stroke-width="6" fill="none" stroke-linecap="round"/></g>')

def coconut(x, y, s=1, cut=True):
    o = f'<g transform="translate({x},{y}) scale({s})"><circle r="110" fill="#7a4a2a" stroke="#5a3418" stroke-width="6"/>'
    if cut: o += '<ellipse cx="0" cy="-30" rx="96" ry="40" fill="#ffffff" stroke="#e9dcc8" stroke-width="6"/><ellipse cx="0" cy="-30" rx="60" ry="22" fill="#eaf6ff"/>'
    return o + '</g>'

def gloves(x, y, s=1, col='#ff3b4f'):
    g = lambda dx, r: (f'<g transform="translate({dx},0) rotate({r})"><path d="M-60,-80 Q-70,-140 0,-150 Q80,-150 80,-60 Q80,20 30,40 H-40 Q-70,20 -60,-80Z" fill="{col}" stroke="{shade(col,.7)}" stroke-width="6"/>'
                       f'<rect x="-44" y="36" width="78" height="60" rx="10" fill="#ffffff" stroke="#c9ced8" stroke-width="5"/></g>')
    return f'<g transform="translate({x},{y}) scale({s})">{g(-80, -12)}{g(80, 12)}</g>'

def ball(x, y, s=1):
    o = f'<g transform="translate({x},{y}) scale({s})"><circle r="100" fill="#ffffff" stroke="#1e1a2e" stroke-width="6"/>'
    o += '<path d="M0,-34 L32,-10 L20,28 H-20 L-32,-10Z" fill="#1e1a2e"/>'
    for a in range(5):
        r = math.radians(a * 72 - 90); o += f'<path d="M{34*math.cos(r):.0f},{34*math.sin(r):.0f} L{80*math.cos(r):.0f},{80*math.sin(r):.0f}" stroke="#1e1a2e" stroke-width="6"/>'
    return o + '</g>'

def mic(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-48" y="-200" width="96" height="170" rx="48" fill="#2a2440" stroke="#5b5f6e" stroke-width="6"/>'
            + ''.join(f'<path d="M-40,{-170+k*24} H40" stroke="#5b5f6e" stroke-width="4"/>' for k in range(6)) +
            '<path d="M-70,-90 Q-70,0 0,0 Q70,0 70,-90" stroke="#9aa1ad" stroke-width="10" fill="none"/><path d="M0,0 V90 M-50,90 H50" stroke="#9aa1ad" stroke-width="12"/></g>')

def headphones(x, y, s=1, col=UV):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,20 Q-90,-110 0,-110 Q90,-110 90,20" stroke="#2a2440" stroke-width="18" fill="none"/>'
            f'<rect x="-120" y="0" width="56" height="90" rx="20" fill="{col}"/><rect x="64" y="0" width="56" height="90" rx="20" fill="{col}"/></g>')

def podium(x, y, s=1, label='SENADO'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-160,-260 H160 L130,0 H-130Z" fill="#6b3b26" stroke="#4a2a1c" stroke-width="6"/>'
            f'<rect x="-120" y="-220" width="240" height="70" rx="8" fill="#1e1238"/><text x="0" y="-174" text-anchor="middle" font-family="SLB UI" font-size="30" letter-spacing="4" fill="#ffd27a">{label}</text>'
            '<path d="M-30,-260 L-50,-330 M30,-260 L50,-330" stroke="#5b5f6e" stroke-width="8"/><circle cx="-50" cy="-336" r="12" fill="#1e1a2e"/><circle cx="50" cy="-336" r="12" fill="#1e1a2e"/></g>')

def fridge(x, y, s=1, cols=('azul', 'roja', 'amarilla', 'morada', 'azul', 'roja')):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-300" y="-700" width="600" height="700" rx="20" fill="#e9ecf2" stroke="#9aa1ad" stroke-width="8"/>'
    o += '<rect x="-270" y="-670" width="540" height="640" rx="10" fill="#cfe8f6" opacity=".7"/>'
    for r in range(3):
        o += f'<rect x="-270" y="{-470+r*210}" width="540" height="10" fill="#9aa1ad"/>'
        for c in range(5):
            o += bottle(-220 + c * 110, -540 + r * 210, .28, SABOR[cols[(r * 5 + c) % len(cols)]])
    return o + '</g>'

def shelf_price(x, y, price, s=1, old=''):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-520" y="-40" width="1040" height="40" fill="#c9a77a"/><rect x="-520" y="0" width="1040" height="20" fill="#a8875e"/>'
    o += ''.join(bottle(-420 + i * 140, -170, .42, SABOR[('azul', 'roja', 'amarilla', 'morada')[i % 4]], rot=(i % 3 - 1) * 4) for i in range(7))
    o += f'<g transform="rotate(-4)"><rect x="-200" y="30" width="400" height="140" rx="10" fill="#ffe066" stroke="#d61f7f" stroke-width="6"/>'
    if old: o += f'<text x="0" y="80" text-anchor="middle" font-family="SLB UI" font-size="34" fill="#6b6680" text-decoration="line-through">{old}</text>'
    o += f'<text x="0" y="{150 if old else 125}" text-anchor="middle" font-family="SLB Display" font-size="{70 if old else 84}" fill="#d61f7f">{price}</text></g>'
    return o + '</g>'

def factory(x, y, s=1, label='EMBOTELLADORA', off=False):
    o = (f'<g transform="translate({x},{y}) scale({s})"><path d="M-400,0 V-260 L-260,-340 V-260 L-120,-340 V-260 L20,-340 V-260 H400 V0Z" fill="#d8d2ea" stroke="#9a8fc0" stroke-width="6"/>'
         f'<rect x="200" y="-520" width="70" height="260" fill="#b9b0d6"/>')
    if not off: o += '<circle cx="235" cy="-560" r="40" fill="#e9e4f5" opacity=".8"/><circle cx="270" cy="-620" r="54" fill="#e9e4f5" opacity=".6"/>'
    o += ''.join(f'<rect x="{-360+k*120}" y="-200" width="80" height="80" fill="{"#ffe9a8" if not off else "#8f86a8"}" stroke="#ffffff" stroke-width="5"/>' for k in range(6))
    o += f'<rect x="-200" y="-90" width="400" height="60" rx="8" fill="#1e1238"/><text x="0" y="-48" text-anchor="middle" font-family="SLB UI" font-size="32" letter-spacing="4" fill="#ffd27a">{label}</text>'
    return o + '</g>'

def conveyor(x, y, s=1, n=6, empty=True):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-560" y="0" width="1120" height="40" rx="20" fill="#5b5f6e"/>'
    o += ''.join(f'<circle cx="{-520+k*104}" cy="20" r="14" fill="#9aa1ad"/>' for k in range(11))
    if not empty: o += ''.join(bottle(-450 + k * 180, -130, .4, SABOR[('azul', 'roja', 'amarilla')[k % 3]]) for k in range(n))
    return o + '</g>'

def ring_bg():
    o = room('#2a1f3a', '#241a33', '#1e1530', horizon=700, planks=False)
    o += '<path d="M0,700 L1920,700 L1920,1080 L0,1080Z" fill="#3a3050"/><path d="M200,700 L1720,700 L1920,1080 L0,1080Z" fill="#e9e4f5"/>'
    o += ''.join(f'<path d="M120,{y} H1800" stroke="{c}" stroke-width="12"/>' for y, c in ((430, '#ff3b4f'), (520, '#ffffff'), (610, '#2f7dff')))
    o += ''.join(f'<rect x="{x}" y="380" width="30" height="330" rx="8" fill="#c9ced8"/>' for x in (100, 1790))
    o += ''.join(f'<path d="M{x},0 L{x-220},700 L{x+220},700Z" fill="#fff4d6" opacity=".07"/>' for x in (560, 1360))
    return o

def podcast_bg():
    o = room('#1e1830', '#1a1428', '#2a2238', horizon=760, planks=False)
    o += ''.join(f'<rect x="{x}" y="{y}" width="120" height="120" fill="#2c2440" stroke="#3a3050" stroke-width="4"/>' for x in range(80, 1880, 140) for y in (120, 260, 400))
    o += '<rect x="1440" y="110" width="400" height="170" rx="20" fill="#120a24" stroke="#a646ff" stroke-width="6"/><text x="1640" y="232" text-anchor="middle" font-family="SLB Display" font-size="84" fill="#ff2d95">ON AIR</text>'
    o += '<rect x="300" y="720" width="1320" height="70" rx="14" fill="#4a3a2a"/>'
    return o

def super_bg():
    o = room('#f3f6f9', '#e9eef3', '#d6dde5', horizon=780, planks=False)
    for k, x in enumerate((0, 1280)):
        o += f'<rect x="{x}" y="160" width="640" height="620" fill="#ffffff" stroke="#d6dde5" stroke-width="6"/>'
        for r in range(4):
            o += f'<rect x="{x}" y="{300+r*140}" width="640" height="16" fill="#c9ced8"/>'
            o += ''.join(bottle(x + 60 + c * 90, 240 + r * 140, .2, SABOR[('azul', 'roja', 'amarilla', 'morada', 'verde')[(c + r) % 5]]) for c in range(7))
    o += '<path d="M640,780 L900,420 H1020 L1280,780Z" fill="#e9eef3"/>'
    o += ceiling_lamp(960, 0, 30, '#ffffff')
    return o

_C.BGS3.update({'ring': ring_bg, 'podcast': podcast_bg, 'super': super_bg})

def world_panel(t0, t1, seq=(), closed=(), title='', cam=None, extra=()):
    sh = panel_world(t0, t1, seq, closed, cam=cam, title='')
    sh.layers += [LS(sv, t, a) for sv, t, a in extra]
    if title: sh.screen.append(M2.scr(f'<g>{pill(960, 40, title, UV, size=30)}</g>', .05))
    return sh

# personajes (caricaturas genéricas, identificadas por etiqueta)
LOGAN = dict(top='#2f7dff', style='hoodie', hair='short', hair_col='#e6c27a', pants='#2a2540')
KSI = dict(top='#ff3b4f', style='hoodie', hair='short', hair_col='#1a1410', pants='#2a2540')
SENADOR = dict(top='#2a2540', style='suit', hair='short', hair_col='#d9d9d9', pants='#2a2540', accent='#2f7dff')
BOXEADOR = dict(top='#ff3b4f', style='shirt', hair='short', hair_col='#1a1410', pants='#1e1a2e')
FUTBOL = dict(top='#7ec8ff', style='shirt', hair='short', hair_col='#4a2f1f', pants='#1e1a2e')
STREAMER = dict(top='#2ce5c3', style='hoodie', hair='beanie', hair_col='#2a2a34', pants='#2a2a34')
NINOS = [dict(top=c, style='hoodie', hair=h, hair_col='#4a2f1f', pants='#2f3a5a') for c, h in (('#ffcf2e', 'short'), ('#2f7dff', 'long'), ('#ff3b4f', 'bun'), ('#8a4dff', 'short'), ('#2ce5a0', 'cap'))]

def docb(x, y, w=620, h=780, title='', rows=(), rot=-2, head='#7b4dff', total=None):
    """Hoja grande y legible: encabezado de color y renglones con texto grande."""
    fs = 44 if len(rows) <= 4 else 38
    o = (f'<g transform="rotate({rot} {x + w/2} {y + h/2})"><rect x="{x+10}" y="{y+14}" width="{w}" height="{h}" rx="14" fill="#000" opacity=".14"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fffdf6" stroke="#d9cfb8" stroke-width="4"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="96" rx="14" fill="{head}"/><text x="{x + w/2}" y="{y + 64}" text-anchor="middle" font-family="SLB Display" font-size="{min(50, int(w*.9/max(1, len(title)*.56)))}" fill="#ffffff">{title}</text>')
    step = min(110, (h - 150) / max(1, len(rows)))
    for k, (a, b) in enumerate(rows):
        yy = y + 160 + k * step
        o += f'<text x="{x + 40}" y="{yy}" font-family="SLB UI" font-size="{fs}" fill="#6b6680">{a}</text>'
        o += f'<text x="{x + w - 40}" y="{yy}" text-anchor="end" font-family="SLB Display" font-size="{fs + 4}" fill="#1e1a2e">{b}</text>'
        o += f'<path d="M{x+40},{yy + step*.35} H{x + w - 40}" stroke="#e9e1cc" stroke-width="3"/>'
    return o + '</g>'

def culpables(x=560, y=140, w=800, n=5, unknown=False):
    rows = [('1', 'UN SENADOR'), ('2', 'UN BOXEADOR'), ('3', 'UN FUTBOLISTA'), ('4', 'LAS REFRESQUERAS'), ('5', 'SUS SOCIOS')][:n]
    if unknown: rows.append(('6', '¿ ? ? ?'))
    return docb(x, y, w, 120 + 105 * len(rows) + 60, 'LISTA DE CULPABLES', rows, head='#d61f7f')

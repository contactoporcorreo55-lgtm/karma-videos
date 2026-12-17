# Motor Ya Les Tocó — formato HUMANO 2.0 recolorido en rojo ("rojo tocó": negro cálido + carmesí + crema)
import math, random, io, subprocess, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, '..', 'fuentes')

# ---------- paleta ----------
NAVY = "#0e0507"; NAVY2 = "#2a0a12"; ROJO = "#ff3448"; ROJO2 = "#c4142a"; VERDE = "#27d36a"
HIELO = "#9fd8ff"; CREMA = "#f6e7cf"; TINTA = "#141414"; TXT = "#f6f1ea"
AZUL = "#f1e3c8"      # sudadera crema del protagonista (el espectador)
EJEC = "#1c1c22"      # ejecutivos: traje negro con borde rojo
GRISES = ['#3a2328', '#43282e', '#331f24', '#4a2d33']

src = open(os.path.join(HERE, 'rig_base.py')).read()
recolor = [
    ('LEG="#16152a"; HEAD="#0b0a14"; RIM="#ffb27a"; GOLD="#ffc36b"', 'LEG="#1a0a0e"; HEAD="#0a0405"; RIM="#ff5466"; GOLD="#ffd2d6"'),
    ('<stop offset="0" stop-color="#241d3a"/><stop offset=".38" stop-color="#5e4473"/><stop offset=".55" stop-color="#b06d82"/><stop offset=".64" stop-color="#eea06a"/>',
     '<stop offset="0" stop-color="#0c0306"/><stop offset=".38" stop-color="#3a0a14"/><stop offset=".55" stop-color="#8e1524"/><stop offset=".64" stop-color="#ff5340"/>'),
    ('<stop offset="0" stop-color="#120f24"/><stop offset=".6" stop-color="#33244a"/><stop offset="1" stop-color="#5a3552"/>',
     '<stop offset="0" stop-color="#070204"/><stop offset=".6" stop-color="#1e070d"/><stop offset="1" stop-color="#3a0c16"/>'),
    ('<stop offset="0" stop-color="#6a4a52"/><stop offset=".35" stop-color="#47333f"/><stop offset="1" stop-color="#211a29"/>',
     '<stop offset="0" stop-color="#4a242b"/><stop offset=".35" stop-color="#2a1218"/><stop offset="1" stop-color="#0d0507"/>'),
    ('<stop offset="0" stop-color="#160f1c"/><stop offset=".7" stop-color="#3a2432"/><stop offset="1" stop-color="#4a2e38"/>',
     '<stop offset="0" stop-color="#0a0305"/><stop offset=".7" stop-color="#2a0d14"/><stop offset="1" stop-color="#3a121a"/>'),
    ('<stop offset="0" stop-color="#4a2e36"/><stop offset="1" stop-color="#170f18"/>',
     '<stop offset="0" stop-color="#32121a"/><stop offset="1" stop-color="#0b0305"/>'),
    ('<stop offset="0" stop-color="#fff6dc"/><stop offset=".12" stop-color="#ffe2a8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffb070" stop-opacity=".45"/><stop offset="1" stop-color="#ff9060" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#fff0ea"/><stop offset=".12" stop-color="#ffb8a8" stop-opacity=".95"/><stop offset=".35" stop-color="#ff6a5a" stop-opacity=".45"/><stop offset="1" stop-color="#ff3448" stop-opacity="0"/>'),
    ('<stop offset="0" stop-color="#ffe0a8" stop-opacity=".55"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#fff0e8" stop-opacity=".5"/><stop offset="1" stop-color="#ffb0a0" stop-opacity="0"/>'),
    ('<stop offset="0" stop-color="#ff6fa3" stop-opacity=".5"/><stop offset="1" stop-color="#ff6fa3" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#ff3448" stop-opacity=".45"/><stop offset="1" stop-color="#ff3448" stop-opacity="0"/>'),
    ('stop-color="#ffc58a" stop-opacity="0"/><stop offset=".5" stop-color="#ffc58a" stop-opacity=".33"/><stop offset="1" stop-color="#ffc58a"',
     'stop-color="#ffd2c8" stop-opacity="0"/><stop offset=".5" stop-color="#ffd2c8" stop-opacity=".22"/><stop offset="1" stop-color="#ffd2c8"'),
    ('<stop offset="0" stop-color="#ffe0a8" stop-opacity=".22"/><stop offset="1" stop-color="#ffe0a8" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#fff2ea" stop-opacity=".22"/><stop offset="1" stop-color="#fff2ea" stop-opacity="0"/>'),
    ('stroke="#f0a35e" stroke-width="2.2"', 'stroke="#ff5466" stroke-width="2.2"'),
    ('stroke="#ffe2b0"', 'stroke="#fff0ea"'), ('fill="#fff1d6"', 'fill="#fff4ef"'), ('fill="#fff6e6"', 'fill="#ffffff"'),
    ('fill="#ffe7c4"', 'fill="#ffe2dc"'), ('fill="#2a1e1a"', 'fill="#2a0f14"'),
    ('fill="#4a3456"', 'fill="#3a141c"'), ('fill="#ffcf8a"', 'fill="#ffd9c0"'),
    ('fill="#8d6a9c"', 'fill="#7a2a36"'), ('fill="#7e6192"', 'fill="#6a2230"'), ('fill="#a07a9a"', 'fill="#8e3a44"'), ('fill="#5a3f63"', 'fill="#4a1a24"'),
    ("cols=['#3b3450','#463a52','#34304a','#4a3d55']", "cols=['#3a2328','#43282e','#331f24','#4a2d33']"),
    ('fill="#2a1f2e"', 'fill="#2a0f14"'), ('stroke="#1d1626"', 'stroke="#1e0a0e"'),
]
for a, b in recolor:
    assert a in src, a[:60]
    src = src.replace(a, b)  # (los colores repetidos se cambian todos)
exec(src)

# ---------- fuentes ----------
def F(name, size, wght=None, wdth=None):
    p = {'archivo': 'Archivo.ttf', 'barlow': 'BarlowCondensed-Bold.ttf', 'barlow_s': 'BarlowCondensed-SemiBold.ttf',
         'brush': 'CaveatBrush.ttf', 'mono': 'PlexMono-SemiBold.ttf'}[name]
    f = ImageFont.truetype(os.path.join(FD, p), size)
    if name == 'archivo':
        f.set_variation_by_axes([wght or 900, wdth or 62])
    return f

def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def svg2pil(body):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080"><defs>{DEFS}</defs>{body}</svg>'
    r = subprocess.run(["rsvg-convert"], input=s.encode(), capture_output=True, check=True)
    return Image.open(io.BytesIO(r.stdout)).convert("RGBA")

def text(im, xy, t, font, fill=TXT, anchor='la', glow=0, glowcol=None, spacing=0, stroke=0, strokecol=TINTA, shadow=0):
    """Texto con brillo opcional; spacing = espacio extra entre letras."""
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if spacing:
        w = sum(d.textlength(c, font=font) for c in t) + spacing * (len(t) - 1)
        x, y = xy
        if anchor[0] == 'm': x -= w / 2
        elif anchor[0] == 'r': x -= w
        for c in t:
            d.text((x, y), c, font=font, fill=fill, anchor='l' + anchor[1], stroke_width=stroke, stroke_fill=strokecol)
            x += d.textlength(c, font=font) + spacing
    else:
        d.text(xy, t, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=strokecol)
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(lay.getchannel('A').point(lambda a: a * .6))
        sh = sh.filter(ImageFilter.GaussianBlur(shadow)); im.alpha_composite(sh, (0, shadow // 2))
    if glow:
        g = Image.new('RGBA', im.size, hexrgb(glowcol or fill) + (0,)); g.putalpha(lay.getchannel('A'))
        g = g.filter(ImageFilter.GaussianBlur(glow)); im.alpha_composite(g); im.alpha_composite(g)
    im.alpha_composite(lay)
    return im

def finish(im, grain=10, vig=.45, bloom=.28):
    a = np.array(im.convert('RGB')).astype(np.float32)
    if bloom:
        small = cv2.resize(a, (480, 270), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(small, (0, 0), 6)
        b = cv2.resize(b, (1920, 1080)) * bloom; a = 255 - (255 - a) * (255 - b) / 255
    yy, xx = np.mgrid[0:1080, 0:1920]; r = np.sqrt(((xx - 960) / 960) ** 2 + ((yy - 540) / 540) ** 2)
    a *= (1 - vig * np.clip(r - .55, 0, 1) ** 1.6)[..., None]
    a += np.random.default_rng(1).normal(0, grain, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------- piezas de identidad ----------
def hud_lower(im, title, sub):
    d = ImageDraw.Draw(im); d.rectangle([70, 905, 76, 985], fill=ROJO)
    text(im, (96, 940), title, F('barlow', 54), fill=TXT, anchor='ls', spacing=3)
    text(im, (98, 978), sub, F('mono', 22), fill='#e3c6bf', anchor='ls', spacing=2)

def hud_corner(im, t):
    text(im, (1850, 82), t, F('mono', 24), fill='#f0d6d0', anchor='rs', spacing=4)

def counter(im, x, y, big, cap, col=ROJO, size=150):
    text(im, (x, y), big, F('archivo', size, 900, 70), fill=col, anchor='ms', glow=7, glowcol=col)
    text(im, (x, y + 46), cap, F('barlow_s', 28), fill='#f6e6e0', anchor='ms', spacing=6)

def subbar(im, t, hl=None):
    d = ImageDraw.Draw(im, 'RGBA'); d.rounded_rectangle([170, 960, 1750, 1030], 10, fill=(16, 4, 7, 215))
    d.rectangle([170, 960, 176, 1030], fill=ROJO)
    f = F('barlow_s', 40)
    if hl and hl in t:
        a, b = t.split(hl, 1); w = [d.textlength(s, font=f) for s in (a, hl, b)]; x = 960 - sum(w) / 2
        for s, c, ww in ((a, TXT, w[0]), (hl, '#ff6b7a', w[1]), (b, TXT, w[2])):
            d.text((x, 1007), s, font=f, fill=c, anchor='ls'); x += ww
    else:
        d.text((960, 1007), t, font=f, fill=TXT, anchor='ms')

def arrow_mascot(x, y, s=1, expr='smug'):
    """Mascota 'Tocó': flecha roja en zigzag (la del logo) con cara en la punta."""
    pts = [(-260, -70), (-180, -20), (-120, -60), (-40, 10), (20, -30), (90, 40)]
    d = 'M' + ' L'.join(f'{px},{py}' for px, py in pts)
    eyes = {'smug': '<path d="M105,52 l16,-4 M134,46 l14,2" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="114" cy="64" r="7" fill="#fff"/><circle cx="142" cy="60" r="7" fill="#fff"/><path d="M112,88 Q128,98 146,84" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>',
            'shock': '<circle cx="114" cy="62" r="9" fill="#fff"/><circle cx="144" cy="58" r="9" fill="#fff"/><ellipse cx="130" cy="90" rx="8" ry="11" fill="#fff"/>',
            'angry': '<path d="M102,46 l20,10 M150,44 l-18,10" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="116" cy="64" r="7" fill="#fff"/><circle cx="140" cy="62" r="7" fill="#fff"/><path d="M114,92 Q130,82 146,92" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>',
            'sly': '<path d="M104,58 h20 M134,54 h18" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M112,86 Q132,96 150,80" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>',
            'neutral': '<circle cx="116" cy="62" r="7" fill="#fff"/><circle cx="142" cy="60" r="7" fill="#fff"/><path d="M116,90 H146" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'}.get(expr) or ''
    return (f'<g transform="translate({x},{y}) scale({s})" filter="url(#glow)">'
            f'<path d="{d}" stroke="#2a0008" stroke-width="56" fill="none" stroke-linejoin="miter" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{ROJO}" stroke-width="42" fill="none" stroke-linejoin="miter" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="#ff8a96" stroke-width="8" fill="none" opacity=".6" transform="translate(0,-10)"/>'
            f'<polygon points="60,-10 200,90 50,140" fill="{ROJO}" stroke="#2a0008" stroke-width="7" stroke-linejoin="round"/>'
            f'{eyes}</g>')

def graph_paper(w=1920, h=1080):
    im = Image.new('RGB', (w, h), hexrgb(CREMA)); d = ImageDraw.Draw(im)
    for x in range(0, w, 32): d.line([(x, 0), (x, h)], fill=(232, 212, 182) if x % 160 else (222, 196, 160), width=1 if x % 160 else 2)
    for y in range(0, h, 32): d.line([(0, y), (w, y)], fill=(232, 212, 182) if y % 160 else (222, 196, 160), width=1 if y % 160 else 2)
    a = np.array(im).astype(np.float32)
    n = cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (h // 8, w // 8)).astype(np.float32), (0, 0), 3)
    n = cv2.resize(n, (w, h)); a *= (1 + .05 * n)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

# ---------- paleta completa (rojo principal + apoyo) ----------
PALETA = [
    ('#120709', 'Noche / escenario'), ('#2A0A12', 'Cielo vino'), ('#1C1416', 'Carbón tarjetas'),
    ('#FF3448', 'Rojo Tocó (principal)'), ('#C4142A', 'Carmesí profundo'), ('#FFF1E0', 'Texto crema'),
    ('#27D36A', 'Verde subida +'), ('#1CB5A6', 'Turquesa 3D / rivales'), ('#FFCB2E', 'Mostaza neón / letreros'),
    ('#7A1022', 'Cuadrícula vino'), ('#F6E7CF', 'Papel cuadriculado'), ('#141414', 'Tinta del papel'),
]
TURQ = '#1CB5A6'; MOST = '#FFCB2E'

def iso_bar(x, y, w, h, top, left, right):
    """Bloque 3D isométrico (base en x,y)."""
    d = w * .5
    return (f'<polygon points="{x},{y} {x+w},{y} {x+w},{y-h} {x},{y-h}" fill="{left}"/>'
            f'<polygon points="{x+w},{y} {x+w+d},{y-d*.55} {x+w+d},{y-h-d*.55} {x+w},{y-h}" fill="{right}"/>'
            f'<polygon points="{x},{y-h} {x+w},{y-h} {x+w+d},{y-h-d*.55} {x+d},{y-h-d*.55}" fill="{top}"/>')

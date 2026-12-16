# Motor Se Lo Buscaron — formato HUMANO 2.0 recoloreado en ULTRAVIOLETA
# (noche índigo + violeta principal + ámbar de la lupa + magenta del karma + aqua de lo positivo)
import math, random, io, subprocess, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, '..', 'fuentes')

# ---------- paleta ----------
NOCHE = '#0B0716'; CIELO = '#1E0F33'; CARBON = '#161226'
VIOLETA = '#A646FF'      # PRINCIPAL: aros, marcos, HUD, protagonista
VIOLETA2 = '#5B2BB5'     # violeta profundo: bloques 3D, sombras de marco
LILA = '#D7B6FF'         # brillo, líneas de apoyo, texto secundario
TXT = '#F5EEFF'
AMBAR = '#FFB830'        # la lupa, cifras clave, gorra del protagonista
MAGENTA = '#FF2D95'      # karma, dato negativo, sellos, directivos
AQUA = '#2CE5C3'         # dato positivo (+)
CUAD = '#2A1A4A'         # líneas de cuadrícula
MANILA = '#E8D2A2'       # carpeta de expediente
TINTA = '#1A1424'
GRISES = ['#2c2540', '#352c4a', '#28223a', '#3a3150']
PROTA = VIOLETA; EJEC = '#1B1530'

PALETA = [
    (NOCHE, 'Noche índigo'), (CIELO, 'Cielo ciruela'), (CARBON, 'Carbón de tarjetas'),
    (VIOLETA, 'ULTRAVIOLETA principal'), (VIOLETA2, 'Violeta bloques 3D'), (LILA, 'Lila brillo'),
    (AMBAR, 'Ámbar lupa / cifras'), (MAGENTA, 'Magenta karma'), (AQUA, 'Aqua dato positivo'),
    (CUAD, 'Cuadrícula'), (MANILA, 'Carpeta manila'), (TXT, 'Texto'),
]

src = open(os.path.join(HERE, 'rig_base.py')).read()
recolor = [
    ('LEG="#16152a"; HEAD="#0b0a14"; RIM="#ffb27a"; GOLD="#ffc36b"', 'LEG="#120c22"; HEAD="#07050d"; RIM="#c48bff"; GOLD="#ffd38a"'),
    ('<stop offset="0" stop-color="#241d3a"/><stop offset=".38" stop-color="#5e4473"/><stop offset=".55" stop-color="#b06d82"/><stop offset=".64" stop-color="#eea06a"/>',
     '<stop offset="0" stop-color="#0a0618"/><stop offset=".38" stop-color="#2b1250"/><stop offset=".55" stop-color="#6a2a9e"/><stop offset=".64" stop-color="#d0509e"/>'),
    ('<stop offset="0" stop-color="#120f24"/><stop offset=".6" stop-color="#33244a"/><stop offset="1" stop-color="#5a3552"/>',
     '<stop offset="0" stop-color="#05030c"/><stop offset=".6" stop-color="#1a0d33"/><stop offset="1" stop-color="#341656"/>'),
    ('<stop offset="0" stop-color="#6a4a52"/><stop offset=".35" stop-color="#47333f"/><stop offset="1" stop-color="#211a29"/>',
     '<stop offset="0" stop-color="#3a2660"/><stop offset=".35" stop-color="#211538"/><stop offset="1" stop-color="#0a0614"/>'),
    ('<stop offset="0" stop-color="#160f1c"/><stop offset=".7" stop-color="#3a2432"/><stop offset="1" stop-color="#4a2e38"/>',
     '<stop offset="0" stop-color="#07050e"/><stop offset=".7" stop-color="#1c1234"/><stop offset="1" stop-color="#2a1a48"/>'),
    ('<stop offset="0" stop-color="#4a2e36"/><stop offset="1" stop-color="#170f18"/>',
     '<stop offset="0" stop-color="#2a1a48"/><stop offset="1" stop-color="#08050f"/>'),
    ('<stop offset="0" stop-color="#fff6dc"/><stop offset=".12" stop-color="#ffe2a8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffb070" stop-opacity=".45"/><stop offset="1" stop-color="#ff9060" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#fff0fa"/><stop offset=".12" stop-color="#ffb8e0" stop-opacity=".95"/><stop offset=".35" stop-color="#e05ab8" stop-opacity=".45"/><stop offset="1" stop-color="#a646ff" stop-opacity="0"/>'),
    ('<stop offset="0" stop-color="#ffe0a8" stop-opacity=".55"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#f2e6ff" stop-opacity=".5"/><stop offset="1" stop-color="#c79bff" stop-opacity="0"/>'),
    ('<stop offset="0" stop-color="#ff6fa3" stop-opacity=".5"/><stop offset="1" stop-color="#ff6fa3" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#a646ff" stop-opacity=".45"/><stop offset="1" stop-color="#a646ff" stop-opacity="0"/>'),
    ('stop-color="#ffc58a" stop-opacity="0"/><stop offset=".5" stop-color="#ffc58a" stop-opacity=".33"/><stop offset="1" stop-color="#ffc58a"',
     'stop-color="#d9c2ff" stop-opacity="0"/><stop offset=".5" stop-color="#d9c2ff" stop-opacity=".22"/><stop offset="1" stop-color="#d9c2ff"'),
    ('<stop offset="0" stop-color="#ffe0a8" stop-opacity=".22"/><stop offset="1" stop-color="#ffe0a8" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#efe2ff" stop-opacity=".22"/><stop offset="1" stop-color="#efe2ff" stop-opacity="0"/>'),
    ('stroke="#f0a35e" stroke-width="2.2"', 'stroke="#c48bff" stroke-width="2.2"'),
    ('stroke="#ffe2b0"', 'stroke="#efe0ff"'), ('fill="#fff1d6"', 'fill="#f6eeff"'), ('fill="#fff6e6"', 'fill="#ffffff"'),
    ('fill="#ffe7c4"', 'fill="#e6d6ff"'), ('fill="#2a1e1a"', 'fill="#1a1230"'),
    ('fill="#4a3456"', 'fill="#1f1538"'), ('fill="#ffcf8a"', 'fill="#ffd38a"'),
    ('fill="#8d6a9c"', 'fill="#4a2a7a"'), ('fill="#7e6192"', 'fill="#3e2468"'), ('fill="#a07a9a"', 'fill="#6a2f8a"'), ('fill="#5a3f63"', 'fill="#24163f"'),
    ("cols=['#3b3450','#463a52','#34304a','#4a3d55']", "cols=['#2c2540','#352c4a','#28223a','#3a3150']"),
    ('fill="#2a1f2e"', 'fill="#140e24"'), ('stroke="#1d1626"', 'stroke="#120c20"'),
    ('stroke="#ff6fa3" stroke-width="3" filter="url(#glow)"/><text x="1225" y="333" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#ff8fb8" filter="url(#glow)" letter-spacing="3">CASINO',
     'stroke="#ff2d95" stroke-width="3" filter="url(#glow)"/><text x="1225" y="333" text-anchor="middle" font-family="Manrope" font-weight="800" font-size="30" fill="#ff7cc0" filter="url(#glow)" letter-spacing="3">TACOS'),
    ('fill="#ffd9a0" filter="url(#glow)"', 'fill="#efe0ff" filter="url(#glow)"'), ('fill="#ffd9a0" opacity=".06"', 'fill="#d9c2ff" opacity=".07"'),
    ('stroke="#f0c090" stroke-opacity=".12"', 'stroke="#c79bff" stroke-opacity=".14"'),
]
for a, b in recolor:
    assert a in src, a[:70]
    src = src.replace(a, b)
exec(src)

# ---------- fuentes ----------
_FP = {'display': 'BigShoulders-Black.ttf', 'display_x': 'BigShoulders-ExtraBold.ttf',
       'ui': 'Manrope-ExtraBold.ttf', 'ui_b': 'Manrope-Bold.ttf', 'ui_s': 'Manrope-SemiBold.ttf',
       'mono': 'JetBrainsMono-Bold.ttf', 'mano': 'Kalam-Bold.ttf'}
_FC = {}
def F(name, size):
    k = (name, size)
    if k not in _FC: _FC[k] = ImageFont.truetype(os.path.join(FD, _FP[name]), size)
    return _FC[k]

def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def svg2pil(body, w=1920, h=1080):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{DEFS}</defs>{body}</svg>'
    r = subprocess.run(["rsvg-convert"], input=s.encode(), capture_output=True, check=True)
    return Image.open(io.BytesIO(r.stdout)).convert("RGBA")

def text(im, xy, t, font, fill=TXT, anchor='la', glow=0, glowcol=None, spacing=0, stroke=0, strokecol=TINTA, shadow=0):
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

def finish(im, grain=8, vig=.45, bloom=.26):
    a = np.array(im.convert('RGB')).astype(np.float32)
    h, w = a.shape[:2]
    if bloom:
        small = cv2.resize(a, (w // 4, h // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(small, (0, 0), 6)
        b = cv2.resize(b, (w, h)) * bloom; a = 255 - (255 - a) * (255 - b) / 255
    yy, xx = np.mgrid[0:h, 0:w]; r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a *= (1 - vig * np.clip(r - .55, 0, 1) ** 1.6)[..., None]
    a += np.random.default_rng(1).normal(0, grain, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------- personajes ----------
_person_base = person
def person(*a, inner='', **k):
    """person() del rig con extras (gorra, corbata) dentro del grupo del personaje: siguen su escala, giro y rebote."""
    o = _person_base(*a, **k)
    return o[:-len('</g></g>')] + inner + '</g></g>' if inner else o
CAP = (f'<path d="M-22,-228 Q-20,-252 4,-252 Q28,-252 29,-230 Z" fill="{AMBAR}"/>'
       f'<path d="M22,-232 Q40,-234 50,-227 Q44,-224 26,-226 Z" fill="#e09a18"/>'
       f'<path d="M-22,-228 Q4,-235 29,-230" stroke="#b5760c" stroke-width="2.4" fill="none"/>'
       f'<circle cx="4" cy="-252" r="3" fill="#e09a18"/>')
TIE = f'<path d="M3,-188 l6,0 l2,4 l-2,32 l-3,6 l-3,-6 l-2,-32 z" fill="{MAGENTA}"/>'

def prota(x, y, s=1, **kw):
    """Protagonista: sudadera ultravioleta + gorra ámbar (rasgo propio del canal)."""
    kw.setdefault('shirt', PROTA)
    return person(x, y, s, inner=CAP, **kw)

def ejecutivo(x, y, s=1, **kw):
    """Directivos / antagonistas: traje índigo casi negro con corbata magenta."""
    kw.setdefault('shirt', EJEC); kw.setdefault('hood', False); kw.setdefault('face', 'sly')
    return person(x, y, s, inner=TIE, **kw)

def lupe(x, y, s=1, expr='smug', look=0.0, ang=-18):
    """Mascota LUPE: una lupa con cara (aro ámbar, cristal lila, mango violeta)."""
    ex = look * 10
    faces = {
        'smug': f'<path d="M{-40+ex},-22 l26,4 M{14+ex},-16 l26,-8" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                f'<circle cx="{-26+ex}" cy="-2" r="10" fill="#fff"/><circle cx="{28+ex}" cy="-4" r="10" fill="#fff"/>'
                f'<path d="M{-18+ex},30 Q{6+ex},44 {32+ex},24" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>',
        'shock': f'<path d="M{-42+ex},-34 l26,-6 M{14+ex},-40 l26,6" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                 f'<circle cx="{-26+ex}" cy="-6" r="14" fill="#fff"/><circle cx="{28+ex}" cy="-6" r="14" fill="#fff"/>'
                 f'<ellipse cx="{2+ex}" cy="38" rx="11" ry="15" fill="#fff"/>',
        'focus': f'<path d="M{-44+ex},-30 L{-12+ex},-18 M{46+ex},-30 L{14+ex},-18" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                 f'<circle cx="{-26+ex}" cy="-2" r="9" fill="#fff"/><circle cx="{26+ex}" cy="-2" r="9" fill="#fff"/>'
                 f'<path d="M{-12+ex},32 l26,0" stroke="#fff" stroke-width="7" stroke-linecap="round"/>',
        'wink': f'<path d="M{-38+ex},-2 l24,0" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                f'<circle cx="{28+ex}" cy="-4" r="11" fill="#fff"/><path d="M{16+ex},-24 l26,-6" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M{-20+ex},26 Q{4+ex},46 {30+ex},24" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>',
    }
    return (f'<g transform="translate({x},{y}) scale({s}) rotate({ang})">'
            # mango
            f'<g transform="rotate(38)"><rect x="-19" y="96" width="38" height="46" rx="8" fill="#c98710"/><rect x="-19" y="96" width="10" height="46" rx="4" fill="#ffd27a" opacity=".5"/>'
            f'<rect x="-22" y="134" width="44" height="130" rx="20" fill="{VIOLETA}"/>'
            f'<rect x="-22" y="134" width="12" height="130" rx="6" fill="#d7b6ff" opacity=".35"/>'
            f'<path d="M-22,170 l44,0 M-22,200 l44,0 M-22,230 l44,0" stroke="#5b2bb5" stroke-width="4"/></g>'
            # cristal + aro con brillo
            f'<circle r="118" fill="none" stroke="{AMBAR}" stroke-width="10" opacity=".6" filter="url(#glow)"/>'
            f'<circle r="104" fill="#1b0f33"/><circle r="104" fill="#a646ff" opacity=".22"/>'
            f'<circle r="112" fill="none" stroke="{AMBAR}" stroke-width="22"/>'
            f'<circle r="112" fill="none" stroke="#ffe2a0" stroke-width="5" stroke-dasharray="90 610" transform="rotate(200)"/>'
            f'<path d="M-70,-48 A84,84 0 0 1 -20,-84" stroke="#fff" stroke-width="10" opacity=".55" fill="none" stroke-linecap="round"/>'
            f'<g transform="rotate({-ang})">{faces[expr]}</g></g>')

# ---------- piezas de HUD ----------
def hud_lower(im, title, sub):
    d = ImageDraw.Draw(im)
    d.rectangle([70, 902, 77, 988], fill=VIOLETA); d.rectangle([70, 902, 77, 914], fill=AMBAR)
    text(im, (98, 942), title, F('display', 64), fill=TXT, anchor='ls', spacing=2)
    text(im, (100, 980), sub, F('mono', 22), fill=LILA, anchor='ls', spacing=2)

def hud_corner(im, t):
    text(im, (1850, 82), t, F('mono', 24), fill=LILA, anchor='rs', spacing=3)

def counter(im, x, y, big, cap, col=AMBAR, size=170):
    text(im, (x, y), big, F('display', size), fill=col, anchor='ms', glow=8, glowcol=col)
    text(im, (x, y + 50), cap, F('ui', 26), fill=TXT, anchor='ms', spacing=5)

def fuente(im, t, x=1850, y=1040):
    text(im, (x, y), t, F('mono', 20), fill=LILA, anchor='rs', spacing=2)

def pill(im, cx, cy, t, col=VIOLETA, txt=TXT, size=26):
    d = ImageDraw.Draw(im, 'RGBA'); f = F('ui', size)
    w = d.textlength(t, font=f) + size * 1.6 + len(t) * 2
    d.rounded_rectangle([cx - w / 2, cy - size * .95, cx + w / 2, cy + size * .95], size, fill=hexrgb(col) + (40,), outline=col, width=3)
    text(im, (cx, cy + size * .36), t, f, fill=txt, anchor='ms', spacing=2)

def rays_svg(cx, cy, n=18, r=900, col='#a646ff', op=.22, rot=0):
    o = f'<g transform="translate({cx},{cy}) rotate({rot})" opacity="{op}">'
    for i in range(n):
        a0 = 2 * math.pi * i / n; a1 = a0 + math.pi / n * .55
        o += f'<polygon points="0,0 {r*math.cos(a0):.1f},{r*math.sin(a0):.1f} {r*math.cos(a1):.1f},{r*math.sin(a1):.1f}" fill="{col}"/>'
    return o + '</g>'

def iso_bar(x, y, w, h, top, left, right):
    d = w * .5
    return (f'<polygon points="{x},{y} {x+w},{y} {x+w},{y-h} {x},{y-h}" fill="{left}"/>'
            f'<polygon points="{x+w},{y} {x+w+d},{y-d*.55} {x+w+d},{y-h-d*.55} {x+w},{y-h}" fill="{right}"/>'
            f'<polygon points="{x},{y-h} {x+w},{y-h} {x+w+d},{y-h-d*.55} {x+d},{y-h-d*.55}" fill="{top}"/>')

def manila(w=1920, h=1080):
    """Fondo de carpeta de expediente (papel manila con fibra y manchas)."""
    a = np.empty((h, w, 3), np.float32); a[:] = hexrgb(MANILA)
    rng = np.random.default_rng(7)
    n = cv2.GaussianBlur(rng.normal(0, 1, (h // 6, w // 6)).astype(np.float32), (0, 0), 4); n = cv2.resize(n, (w, h))
    fib = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), sigmaX=9, sigmaY=.6)
    a *= (1 + .06 * n + .05 * fib)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

def grid_bg(w=1920, h=1080, step=48):
    im = Image.new('RGBA', (w, h), hexrgb(NOCHE) + (255,)); d = ImageDraw.Draw(im, 'RGBA')
    for x in range(0, w, step): d.line([(x, 0), (x, h)], fill=hexrgb(CUAD) + (150 if x % (step * 4) else 255,), width=1 if x % (step * 4) else 2)
    for y in range(0, h, step): d.line([(0, y), (w, y)], fill=hexrgb(CUAD) + (150 if y % (step * 4) else 255,), width=1 if y % (step * 4) else 2)
    glow = svg2pil(f'<radialGradient id="g1"><stop offset="0" stop-color="#a646ff" stop-opacity=".28"/><stop offset="1" stop-color="#a646ff" stop-opacity="0"/></radialGradient><ellipse cx="{w/2}" cy="{h*.45}" rx="{w*.55}" ry="{h*.6}" fill="url(#g1)"/>', w, h)
    im.alpha_composite(glow)
    return im

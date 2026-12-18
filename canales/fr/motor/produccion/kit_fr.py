# Kit v2 de Ils l'ont cherché (desde Dacia): marco de marca permanente, autos ilustrados, fondos de fábrica/concesionario/
# gasolinera/puerto, mapa de Europa y capas densas para que ningún plano quede vacío.
from scenes import *
import mg, math
from mg import eout, KText, Counter, Burst, Wipe, Sweep, DrawLine, Arc, Particles, Strike, TagIn, Rays, Stamp, Shake, Scribble, Countdown, LightLeak, Hero

# ======================= marco de marca (en TODOS los planos, también encima de las tomas del editor)
CHAPTERS = ['HISTOIRE', 'ERREUR 1', 'ERREUR 2', 'ERREUR 3', 'KARMA', 'VERDICT']
class BrandFrame:
    """Marca permanente (v3): logo con punto frambuesa que late (arriba a la derecha), barra de capítulos (arriba a la
    izquierda), barra de progreso de marca abajo con marcas de capítulo y, encima de las tomas del editor, esquinas de marca."""
    _cache = {}
    TOTAL = 1.0; CHAP_T = []
    def __init__(self, chap=0, show_bar=True, t0=0.0, real=False):
        self.chap, self.show_bar, self.t0, self.real = chap, show_bar, t0, real
    def _tiles(self):
        k = 'brand'
        if k not in self._cache:
            logo = text_tile("ILS L'ONT CHERCHÉ", 'sgb', 22, '#f4f1ff', 4, shadow=6)
            labs = [(text_tile(c, 'sgb', 18, '#ffffff', 3), text_tile(c, 'sgb', 18, '#aabeff', 3)) for c in CHAPTERS]
            self._cache[k] = (logo, labs)
        return self._cache[k]
    def draw(self, img, lt, d):
        A = (255,) if img.shape[2] == 4 else ()
        logo, labs = self._tiles(); a = (ease(lt / .3) if lt < .3 else 1.0) if self.t0 < .05 else 1.0  # sin parpadeo en los cortes
        x = W - 60 - logo.shape[1]; g = self.t0 + lt
        r = 8 + 2.5 * max(0.0, math.sin(g * 2 * math.pi / 1.6)) ** 4
        cv2.circle(img, (x - 18, 52), int(round(r)), (127, 61, 255) + A, -1, cv2.LINE_AA)
        blend(img, logo, x, 40, .9 * a)
        # barra de progreso de marca (azul eléctrico con cabeza frambuesa) + marcas de capítulo
        y = H - 7; p = min(1.0, max(0.0, g / self.TOTAL)); xe = int(W * p)
        ov = img.copy(); cv2.rectangle(ov, (0, y), (W, H), (60, 30, 20) + A, -1)
        cv2.addWeighted(ov, .45, img, .55, 0, dst=img)
        cv2.rectangle(img, (0, y), (xe, H), (255, 125, 79) + A, -1)
        for ct in self.CHAP_T:
            cx = int(W * ct / self.TOTAL); cv2.rectangle(img, (cx - 1, y - 3), (cx + 1, H), (77, 225, 255) + A, -1)
        cv2.circle(img, (xe, y + 3), 6, (127, 61, 255) + A, -1, cv2.LINE_AA)
        if self.real:   # esquinas de marca sobre las tomas del editor
            q = eout(min(1.0, lt / .35)); L = int(70 * q); m = 26; c = (255, 125, 79) + A
            for (cx, cy, sx, sy) in ((m, 96, 1, 1), (W - m, 96, -1, 1), (m, H - m - 10, 1, -1), (W - m, H - m - 10, -1, -1)):
                cv2.line(img, (cx, cy), (cx + sx * L, cy), c, 5, cv2.LINE_AA); cv2.line(img, (cx, cy), (cx, cy + sy * L), c, 5, cv2.LINE_AA)
        if not self.show_bar: return
        x0 = 60
        for i, (on, off) in enumerate(labs):
            t = on if i == self.chap else off; w = t.shape[1] + 24
            col = (255, 125, 79) if i == self.chap else (60, 30, 20)
            if i < self.chap: col = (140, 70, 50)
            ov = img.copy(); cv2.rectangle(ov, (x0, 34), (x0 + w, 34 + t.shape[0] + 14), col + A, -1)
            cv2.addWeighted(ov, (.95 if i == self.chap else .55) * a, img, 1 - (.95 if i == self.chap else .55) * a, 0, dst=img)
            blend(img, t, x0 + 12, 41, a * (1 if i <= self.chap else .6)); x0 += w + 6

class Stinger:
    """Transición de marca (0,75 s): barrido diagonal azul eléctrico + franja frambuesa, golpe del logo y del nombre del
    capítulo, y salida en barrido. Va al inicio de cada capítulo y de los llamados a suscribirse."""
    _c = {}
    def __init__(self, label='', dur=.75): self.label, self.dur = label, dur; self.t_in = 0
    def draw(self, img, lt, d):
        if lt >= self.dur: return
        A = (255,) if img.shape[2] == 4 else ()
        p = lt / self.dur
        k = (self.label,)
        if k not in self._c:
            self._c[k] = (text_tile("ILS L'ONT CHERCHÉ", 'anton', 120, '#ffffff', 0), text_tile(self.label, 'sgb', 40, '#ffe14d', 4) if self.label else None)
        logo, lab = self._c[k]
        cin = eout(min(1, p / .35)); cout = ease(max(0, (p - .7) / .3))
        sk = 400
        def poly(f0, f1, col):
            xa = -sk + (W + 2 * sk) * f0; xb = -sk + (W + 2 * sk) * f1
            pts = np.array([[xa, 0], [xb, 0], [xb - sk, H], [xa - sk, H]], np.int32)
            cv2.fillPoly(img, [pts], col + A, cv2.LINE_AA)
        if cin > cout:
            poly(cout, cin, (255, 125, 79))
            poly(cin, min(cin + .07, 1.2) if cin < 1 else cin, (127, 61, 255))
            if cout > 0: poly(max(-.2, cout - .07), cout, (127, 61, 255))
        if .25 < p < .8:
            s = 1.0 + .12 * (1 - eout(min(1, (p - .25) / .2)))
            t = cv2.resize(logo, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR)
            blend(img, t, (W - t.shape[1]) / 2, (H - t.shape[0]) / 2 - 30)
            cv2.circle(img, (int((W + t.shape[1]) / 2 + 22), int(H / 2 + 8)), 13, (127, 61, 255) + A, -1, cv2.LINE_AA)
            if lab is not None: blend(img, lab, (W - lab.shape[1]) / 2, H / 2 + 70)

# ======================= autos ilustrados (genéricos, sin logos)
def car(x, y, s=1.0, kind='hatch', col='#4f7dff', flip=False, ev=False, tag=''):
    body = {'sedan': 'M-230,10 L-215,-35 Q-200,-55 -170,-58 L-110,-60 L-60,-110 Q-45,-122 -20,-122 L80,-122 Q105,-122 120,-105 L165,-60 L215,-50 Q240,-45 240,-15 L240,10 Z',
            'hatch': 'M-210,10 L-200,-40 Q-190,-58 -160,-60 L-110,-62 L-60,-118 Q-45,-130 -20,-130 L110,-130 Q150,-130 170,-100 L200,-55 Q215,-45 215,-15 L215,10 Z',
            'suv': 'M-235,10 L-230,-55 Q-225,-75 -195,-78 L-135,-80 L-90,-145 Q-78,-160 -50,-160 L150,-160 Q190,-160 205,-125 L225,-75 Q240,-65 240,-30 L240,10 Z',
            'mini': 'M-170,10 L-165,-45 Q-158,-62 -130,-64 L-95,-66 L-55,-120 Q-42,-132 -20,-132 L95,-132 Q130,-132 145,-100 L165,-55 Q175,-45 175,-15 L175,10 Z'}[kind]
    win = {'sedan': 'M-95,-62 L-55,-105 L35,-105 L35,-62 Z M50,-62 L50,-105 L80,-105 Q100,-105 110,-90 L135,-62 Z',
           'hatch': 'M-95,-64 L-52,-112 L30,-112 L30,-64 Z M45,-64 L45,-112 L110,-112 Q140,-112 155,-90 L175,-64 Z',
           'suv': 'M-120,-82 L-80,-140 L40,-140 L40,-82 Z M55,-82 L55,-140 L150,-140 Q180,-140 192,-115 L208,-82 Z',
           'mini': 'M-82,-66 L-48,-114 L25,-114 L25,-66 Z M38,-66 L38,-114 L95,-114 Q120,-114 130,-92 L148,-66 Z'}[kind]
    wx = {'sedan': (-140, 150), 'hatch': (-125, 130), 'suv': (-140, 150), 'mini': (-100, 100)}[kind]
    o = f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">'
    o += f'<ellipse cx="0" cy="38" rx="250" ry="18" fill="#000" opacity=".35"/>'
    o += f'<path d="{body}" fill="{col}" stroke="#05060f" stroke-width="5"/><path d="{win}" fill="#0c1440" stroke="#8fb0ff" stroke-width="3" opacity=".95"/>'
    o += f'<path d="M-200,-20 H210" stroke="#ffffff" stroke-opacity=".25" stroke-width="5"/><rect x="200" y="-40" width="30" height="16" rx="5" fill="#fff3a0"/><rect x="-228" y="-30" width="22" height="14" rx="4" fill="#ff3d7f"/>'
    for wxx in wx: o += f'<circle cx="{wxx}" cy="10" r="44" fill="#05060f"/><circle cx="{wxx}" cy="10" r="22" fill="#8fb0ff"/>'
    if ev: o += '<g transform="translate(0,-40)"><path d="M10,-30 L-14,6 H2 L-6,32 L20,-6 H4Z" fill="#ffe14d" stroke="#05060f" stroke-width="3"/></g>'
    o += '</g>'
    if tag: o += f'<g><rect x="{x - len(tag) * 13 - 20}" y="{y - 300 * s}" width="{len(tag) * 26 + 40}" height="64" rx="14" fill="#070a1c" stroke="{col}" stroke-width="4"/><text x="{x}" y="{y - 300 * s + 44}" text-anchor="middle" font-family="Sora" font-weight="800" font-size="34" fill="#f4f1ff">{tag}</text></g>'
    return o
def price_tag(x, y, txt, col='#ffe14d', rot=-6, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-150,-55 H120 L165,0 L120,55 H-150 Z" fill="{col}" stroke="#05060f" stroke-width="5"/>'
            f'<circle cx="118" cy="0" r="10" fill="#05060f"/><text x="-15" y="22" text-anchor="middle" font-family="League Gothic" font-size="74" fill="#05060f">{txt}</text></g>')
def flag(x, y, cols, s=1.0, horiz=False):
    o = f'<g transform="translate({x},{y}) scale({s})">'
    for i, c in enumerate(cols):
        o += f'<rect x="{-90 + i * 60 if not horiz else -90}" y="{-60 if not horiz else -60 + i * 40}" width="{60 if not horiz else 180}" height="{120 if not horiz else 40}" fill="{c}"/>'
    return o + '<rect x="-90" y="-60" width="180" height="120" fill="none" stroke="#05060f" stroke-width="4"/></g>'
FR_FLAG = ('#2c4bd8', '#ffffff', '#ff3d5a'); RO_FLAG = ('#2c4bd8', '#ffe14d', '#ff3d5a')
def fuel_pump(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-200" width="140" height="240" rx="16" fill="#1d2660" stroke="#8fb0ff" stroke-width="5"/>'
            f'<rect x="-48" y="-170" width="96" height="70" rx="8" fill="#05060f"/><text x="0" y="-122" text-anchor="middle" font-family="League Gothic" font-size="46" fill="#ff3d7f">2,1 €</text>'
            f'<path d="M70,-120 Q120,-110 110,-40 L110,10" stroke="#8fb0ff" stroke-width="10" fill="none"/><rect x="-90" y="40" width="180" height="20" rx="6" fill="#0c1440"/></g>')
def plug(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="#26d07c" stroke-width="14" stroke-linecap="round"><path d="M-40,-90 V-40 M40,-90 V-40 M-70,-40 H70 V0 Q70,60 0,60 Q-70,60 -70,0Z M0,60 V120"/></g>'
def ship(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-300,0 H300 L250,70 H-260Z" fill="#1d2660" stroke="#8fb0ff" stroke-width="5"/>'
            + ''.join(f'<rect x="{-260 + i * 62}" y="-70" width="56" height="70" fill="{c}"/>' for i, c in enumerate(['#4f7dff', '#ff3d7f', '#ffe14d', '#26d07c', '#7b5cff', '#4f7dff', '#ff3d7f', '#3de0ff']))
            + '<rect x="190" y="-150" width="80" height="150" fill="#0c1440" stroke="#8fb0ff" stroke-width="4"/></g>')

# ======================= fondos nuevos
def bg_usine(stopped=False):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="0" y="120" width="1920" height="26" fill="#0a0d26"/>' + ''.join(f'<rect x="{x}" y="146" width="14" height="140" fill="#0a0d26"/>' for x in range(80, 1920, 300))
    for x in range(-100, 2000, 260): o += f'<rect x="{x}" y="0" width="120" height="110" fill="#dce6ff" opacity=".07"/>'
    o += '<rect x="0" y="700" width="1920" height="34" fill="#1d2660"/><path d="M0,717 H1920" stroke="#4f7dff" stroke-width="3" stroke-dasharray="40 30" opacity=".6"/>'
    for i, x in enumerate((260, 760, 1260, 1760)):
        o += car(x, 690, .85, ['sedan', 'hatch', 'suv', 'hatch'][i], '#8fb0ff' if i % 2 else '#4f7dff')
        o += f'<g transform="translate({x - 150},430)"><rect x="-20" y="0" width="40" height="40" fill="#14182e"/><path d="M0,0 L60,-120 L150,-80" stroke="#ffe14d" stroke-width="22" fill="none" stroke-linecap="round" opacity=".85"/></g>'
    if stopped: o += '<g filter="url(#glow)"><rect x="760" y="200" width="400" height="110" rx="14" fill="#2a0a18" stroke="#ff3d7f" stroke-width="6"/><text x="960" y="276" text-anchor="middle" font-family="League Gothic" font-size="80" fill="#ff8fb6">LIGNE ARRÊTÉE</text></g>'
    return o + ''.join(lamp(x, 0, 50, cone=False) for x in (400, 960, 1520)) + parts(50, .4)
def bg_concession(empty=False):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += '<rect x="80" y="120" width="1760" height="520" rx="10" fill="#0c1440" opacity=".55"/>' + ''.join(f'<path d="M{x},120 V640" stroke="#05060f" stroke-width="8"/>' for x in range(360, 1840, 280))
    if not empty:
        o += car(560, 860, 1.0, 'hatch', '#4f7dff') + car(1360, 860, 1.0, 'suv', '#7b5cff', flip=True)
    o += ''.join(lamp(x, 0, 70) for x in (560, 1360))
    return o + parts(40, .35)
def bg_pompe():
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/><rect x="0" y="760" width="1920" height="320" fill="url(#ground)"/>'
    o += '<rect x="200" y="200" width="1520" height="60" fill="#14182e" stroke="#4f7dff" stroke-width="4"/><rect x="300" y="260" width="20" height="500" fill="#0a0d26"/><rect x="1600" y="260" width="20" height="500" fill="#0a0d26"/>'
    o += fuel_pump(700, 740, 1.2) + fuel_pump(1220, 740, 1.2)
    o += '<g transform="translate(1700,150)"><rect x="-150" y="-60" width="300" height="240" rx="12" fill="#070a1c" stroke="#ff3d7f" stroke-width="5" filter="url(#glow)"/><text x="0" y="0" text-anchor="middle" font-family="Sora" font-weight="800" font-size="28" fill="#8fb0ff">GAZOLE</text><text x="0" y="60" text-anchor="middle" font-family="League Gothic" font-size="64" fill="#ff8fb6">↑ ↑ ↑</text><text x="0" y="130" text-anchor="middle" font-family="Sora" font-weight="800" font-size="28" fill="#8fb0ff">SP95</text></g>'
    return o + parts(40, .35)
def bg_port():
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>'
    o += '<g filter="url(#blur40)" opacity=".6"><ellipse cx="600" cy="200" rx="700" ry="120" fill="#2a2f60"/><ellipse cx="1500" cy="160" rx="600" ry="110" fill="#1d2250"/></g>'
    o += ''.join(f'<path d="M{x},{R.randint(0, 200)} l-40,260" stroke="#8fb0ff" stroke-opacity=".25" stroke-width="3"/>' for x in range(0, 1960, 60))
    o += '<path d="M0,700 Q240,660 480,700 T960,700 T1440,700 T1920,700 V1080 H0Z" fill="#0c1440"/><path d="M0,740 Q240,700 480,740 T960,740 T1440,740 T1920,740" stroke="#4f7dff" stroke-width="4" fill="none" opacity=".5"/>'
    o += ship(960, 690, 1.3)
    return o + parts(60, .5)
BGS.update({'usine': (bg_usine, {}), 'usine_stop': (bg_usine, {'stopped': True}), 'concession': (bg_concession, {}), 'concession_vide': (bg_concession, {'empty': True}),
            'pompe': (bg_pompe, {}), 'port': (bg_port, {})})

# ======================= mapa de Europa
def eumap(t0, t1, hl=(), pins=(), label='', flash=False, name='', routes=()):
    """hl: [(iso, color, t_in)] · pins: [(clave, texto, color, t_in)] · routes: [(clave_a, clave_b, color, t_in)]"""
    plate = plate_tex('mapa', dark=.75)
    base = ''.join(f'<path d="{d}" fill="#0f1844" stroke="#22307a" stroke-width="1.5"/>' for d in MAPS['eu'].values())
    lays = [L(base, 0, 'fade', .4)]
    for iso, col, ti in hl: lays.append(L(f'<path d="{MAPS["eu"][iso]}" fill="{col}" stroke="#ffffff" stroke-width="3" filter="url(#glow2)"/>', ti, 'fade', .35))
    scr = []
    for a, b, col, ti in routes:
        (x0, y0), (x1, y1) = MAPS['eu_pts'][a], MAPS['eu_pts'][b]; mx, my = (x0 + x1) / 2, min(y0, y1) - 160
        pts = [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 4 * u * (1 - u) * (min(y0, y1) - my)) for u in [i / 20 for i in range(21)]]
        scr.append(DrawLine(pts, col, ti, .7, 7, arrow=True))
    for k, txt, col, ti in pins:
        x, y = MAPS['eu_pts'][k]
        lx = x + 40 if x < 1450 else x - 76 - len(txt) * 25
        lays.append(L(f'<g><circle cx="{x}" cy="{y}" r="13" fill="{col}" filter="url(#glow)"/><circle cx="{x}" cy="{y}" r="36" fill="none" stroke="{col}" stroke-width="4"/>'
                      f'<rect x="{lx}" y="{y - 34}" width="{len(txt) * 25 + 36}" height="58" rx="12" fill="#070a1c" stroke="{col}" stroke-width="3"/>'
                      f'<text x="{lx + 18}" y="{y + 7}" font-family="Sora" font-weight="800" font-size="34" fill="#f4f1ff">{txt}</text></g>', ti, 'pop'))
        scr.append(Burst(x, y, col, ti, 110))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.1, (.5, .5), (.5, .5)), flash=flash, name=name or 'eumap'); sh.kind = 'frmap'
    if label: scr.append(KText(label, 1000, 110, '#ffffff', .2, .1, glow=4))
    sh.screen += scr
    return sh

# v2: las etiquetas de esquina bajan para no tapar la barra de capítulos
import mg as _mg; _mg.TagIn.Y = 104

# Kit v4 — Ils l'ont cherché. Ritmo "dopamínico" (aprendido del video de referencia de Prime, sin copiarlo):
# algo nuevo entra cada ~1 s dentro de cada plano, etiquetas de tema en las esquinas, destellos diagonales entre planos,
# íconos que saltan, tarjetas de cita que se escriben solas, titulares de periódico con círculo rojo.
# Todo con la identidad FR: azul eléctrico + frambuesa / limón / verde / violeta / cian, League Gothic + Sora + Rock Salt.
import math, cv2, numpy as np
from engine import W, H, text_tile, blend, ease
from mg import eout, Hero, Scribble, _bgr
from scenes import svg_layer

AZUL, FRAMB, LIMON, VERDE, VIOLETA, CIAN, BLANCO = '#4f7dff', '#ff3d7f', '#ffe14d', '#26d07c', '#7b5cff', '#3de0ff', '#f4f1ff'

# ------------------------------------------------------------------ íconos (trazo grueso, estilo del canal)
def ICON(kind, x, y, s=1.0, col=BLANCO, col2=FRAMB):
    st = f'fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"'
    def S(c): return f'fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"'
    b = {
        'warn': f'<path d="M0,-70 L78,62 L-78,62Z" fill="{col2}" stroke="{col}" stroke-width="8" stroke-linejoin="round"/><path d="M0,-22 V22" stroke="{col}" stroke-width="12" stroke-linecap="round"/><circle cx="0" cy="44" r="7" fill="{col}"/>',
        'eye': f'<path d="M-90,0 Q0,-70 90,0 Q0,70 -90,0Z" {st}/><circle cx="0" cy="0" r="24" fill="{col2}"/>',
        'up': f'<path d="M-80,50 L-25,0 L10,30 L80,-45" {S(VERDE)}/><path d="M40,-48 L82,-48 L82,-6" {S(VERDE)}/>',
        'down': f'<path d="M-80,-50 L-25,0 L10,-30 L80,45" {S(col2)}/><path d="M40,48 L82,48 L82,6" {S(col2)}/>',
        'money': f'<path d="M-55,-40 Q-70,60 0,70 Q70,60 55,-40 Q30,-55 0,-55 Q-30,-55 -55,-40Z" fill="{LIMON}" stroke="#05060f" stroke-width="6"/><path d="M-22,-78 L0,-55 L22,-78" {S(LIMON)}/><text x="0" y="38" text-anchor="middle" font-family="League Gothic" font-size="84" fill="#05060f">€</text>',
        'euro': f'<circle r="72" fill="{LIMON}" stroke="#05060f" stroke-width="6"/><text x="0" y="34" text-anchor="middle" font-family="League Gothic" font-size="100" fill="#05060f">€</text>',
        'clock': f'<circle r="70" {st}/><path d="M0,-40 V0 L30,22" {S(col2)}/>',
        'fire': f'<path d="M0,75 Q-65,60 -55,5 Q-45,-30 -15,-75 Q-10,-30 15,-20 Q20,-55 40,-60 Q70,0 55,30 Q45,70 0,75Z" fill="{col2}"/><path d="M0,70 Q-30,55 -20,25 Q-10,5 5,-15 Q10,20 25,25 Q30,60 0,70Z" fill="{LIMON}"/>',
        'heart': f'<path d="M0,65 L-70,-5 Q-95,-55 -45,-70 Q-12,-75 0,-40 Q12,-75 45,-70 Q95,-55 70,-5Z" fill="{col2}"/>',
        'bubble': f'<path d="M-80,-55 H80 Q95,-55 95,-40 V25 Q95,40 80,40 H-10 L-45,72 L-40,40 H-80 Q-95,40 -95,25 V-40 Q-95,-55 -80,-55Z" {st}/><circle cx="-35" cy="-8" r="9" fill="{col}"/><circle cx="0" cy="-8" r="9" fill="{col}"/><circle cx="35" cy="-8" r="9" fill="{col}"/>',
        'factory': f'<path d="M-85,70 V-10 L-40,-40 V-10 L5,-40 V-10 L50,-40 V-70 H80 V70Z" fill="{col}" opacity=".95"/><rect x="-60" y="20" width="22" height="22" fill="#05060f"/><rect x="-15" y="20" width="22" height="22" fill="#05060f"/><rect x="30" y="20" width="22" height="22" fill="#05060f"/>',
        'scale': f'<path d="M0,-70 V70 M-50,70 H50 M-80,-45 H80" {st}/><path d="M-80,-45 L-105,15 H-55Z M80,-45 L55,15 H105Z" {S(col2)}/>',
        'doc': f'<path d="M-55,-75 H30 L60,-45 V75 H-55Z" fill="#fbfaf5" stroke="#0c1440" stroke-width="5"/>' + ''.join(f'<rect x="-38" y="{-35 + i * 22}" width="{80 if i != 3 else 50}" height="9" fill="{"#ff3d7f" if i == 3 else "#9aa3bd"}"/>' for i in range(5)),
        'store': f'<path d="M-85,-20 H85 L70,-70 H-70Z" fill="{col2}"/><path d="M-75,-20 V70 H75 V-20" {st}/><rect x="-20" y="15" width="40" height="55" fill="{col}"/>',
        'cart': f'<path d="M-90,-55 H-60 L-35,35 H60 L80,-30 H-50" {st}/><circle cx="-25" cy="62" r="12" fill="{col}"/><circle cx="50" cy="62" r="12" fill="{col}"/>',
        'megaphone': f'<path d="M-70,-20 L40,-70 V70 L-70,20Z" fill="{col2}"/><rect x="-95" y="-25" width="30" height="50" rx="6" fill="{col}"/><path d="M60,-30 Q85,0 60,30" {st}/>',
        'chips': f'<path d="M-60,-80 Q0,-95 60,-80 L70,80 Q0,95 -70,80Z" fill="{col2}" stroke="#05060f" stroke-width="6"/><path d="M-62,-70 L-52,-62 L-42,-72 L-32,-62 L-22,-72 L-12,-62 L-2,-72 L8,-62 L18,-72 L28,-62 L38,-72 L48,-62 L60,-72" stroke="#05060f" stroke-width="4" fill="none"/><path d="M-30,10 L35,-20 L20,40Z" fill="{LIMON}" stroke="#05060f" stroke-width="4"/>',
        'chip': f'<path d="M-65,45 L0,-70 L65,45Z" fill="{LIMON}" stroke="#05060f" stroke-width="6" stroke-linejoin="round"/><circle cx="-12" cy="10" r="6" fill="#e0a92a"/><circle cx="18" cy="25" r="5" fill="#e0a92a"/><circle cx="2" cy="-20" r="5" fill="#e0a92a"/>',
        'scissors': f'<circle cx="-50" cy="40" r="22" {st}/><circle cx="-50" cy="-40" r="22" {st}/><path d="M-30,28 L80,-40 M-30,-28 L80,40" {S(col2)}/>',
        'scale_kg': f'<rect x="-80" y="-60" width="160" height="130" rx="22" {st}/><path d="M-40,-25 Q0,-50 40,-25" {S(col2)}/><path d="M0,-30 L15,-50" {S(col2)}/>',
        'x': f'<circle r="70" {st}/><path d="M-32,-32 L32,32 M32,-32 L-32,32" {S(col2)}/>',
        'check': f'<circle r="70" {st}/><path d="M-32,0 L-8,24 L35,-28" {S(VERDE)}/>',
        'q': f'<text x="0" y="70" text-anchor="middle" font-family="League Gothic" font-size="210" fill="{LIMON}">?</text>',
        'excl': f'<text x="0" y="70" text-anchor="middle" font-family="League Gothic" font-size="210" fill="{col2}">!!!</text>',
        'arrow_r': f'<path d="M-80,30 Q0,-60 70,-10" {S(LIMON)}/><path d="M40,-40 L75,-8 L35,15" {S(LIMON)}/>',
        'percent': f'<text x="0" y="62" text-anchor="middle" font-family="League Gothic" font-size="190" fill="{col2}">%</text>',
        'mic': f'<rect x="-28" y="-80" width="56" height="100" rx="28" fill="{col}"/><path d="M-50,0 Q-50,55 0,55 Q50,55 50,0 M0,55 V80 M-30,80 H30" {st}/>',
        'phone': f'<rect x="-45" y="-80" width="90" height="160" rx="16" {st}/><circle cx="0" cy="58" r="7" fill="{col}"/>',
        'pin': f'<path d="M0,80 Q-60,10 -55,-25 Q-50,-75 0,-75 Q50,-75 55,-25 Q60,10 0,80Z" fill="{col2}"/><circle cx="0" cy="-25" r="20" fill="#05060f"/>',
    }[kind]
    return f'<g transform="translate({x},{y}) scale({s})" filter="url(#glow)">{b}</g>'

FLAGS = {'fr': ['#0055a4', '#ffffff', '#ef4135'], 'it': ['#009246', '#ffffff', '#ce2b37'], 'be': ['#000000', '#fdda24', '#ef3340'],
         'us': None, 'mx': ['#006847', '#ffffff', '#ce1126'], 'de': None, 'uk': None}
def FLAG(c, x, y, s=1.0):
    w, h = 150, 100
    if c == 'de': body = f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h/3}" fill="#000"/><rect x="{-w/2}" y="{-h/6}" width="{w}" height="{h/3}" fill="#dd0000"/><rect x="{-w/2}" y="{h/6}" width="{w}" height="{h/3}" fill="#ffce00"/>'
    elif c == 'us': body = ''.join(f'<rect x="{-w/2}" y="{-h/2 + i * h/7}" width="{w}" height="{h/7}" fill="{"#b22234" if i % 2 == 0 else "#fff"}"/>' for i in range(7)) + f'<rect x="{-w/2}" y="{-h/2}" width="{w*.42}" height="{h*.57}" fill="#3c3b6e"/>'
    elif c == 'uk': body = f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#012169"/><path d="M{-w/2},{-h/2} L{w/2},{h/2} M{w/2},{-h/2} L{-w/2},{h/2}" stroke="#fff" stroke-width="18"/><path d="M{-w/2},{-h/2} L{w/2},{h/2} M{w/2},{-h/2} L{-w/2},{h/2}" stroke="#c8102e" stroke-width="7"/><path d="M0,{-h/2} V{h/2} M{-w/2},0 H{w/2}" stroke="#fff" stroke-width="28"/><path d="M0,{-h/2} V{h/2} M{-w/2},0 H{w/2}" stroke="#c8102e" stroke-width="16"/>'
    elif c == 'mx': body = ''.join(f'<rect x="{-w/2 + i * w/3}" y="{-h/2}" width="{w/3+1}" height="{h}" fill="{col}"/>' for i, col in enumerate(FLAGS[c])) + '<circle r="14" fill="#8a5a2b"/><path d="M-12,8 Q0,18 12,8" stroke="#006847" stroke-width="4" fill="none"/>'
    else: body = ''.join(f'<rect x="{-w/2 + i * w/3}" y="{-h/2}" width="{w/3+1}" height="{h}" fill="{col}"/>' for i, col in enumerate(FLAGS[c]))
    return f'<g transform="translate({x},{y}) scale({s})"><g>{body}</g><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="none" stroke="#f4f1ff" stroke-width="4"/></g>'

def Pop(kind, x, y, t_in=.6, s=1.0, col=BLANCO, col2=FRAMB):
    """Ícono que salta con rebote y brillo (suena un 'pop')."""
    h = Hero(ICON(kind, x, y, s, col, col2), t_in, world=False); h.sfx = 'pop'; return h
def Flag(c, x, y, t_in=.6, s=1.0):
    h = Hero(FLAG(c, x, y, s), t_in, world=False); h.sfx = 'pop'; return h

# ------------------------------------------------------------------ etiquetas de tema (dos por plano: izquierda bajo la barra de capítulos, derecha bajo el logo)
class Chip:
    Y = 104
    def __init__(self, txt, side='l', t_in=.15, col=AZUL, outline=False):
        self.t = text_tile(txt.upper(), 'sgb', 24, '#ffffff', 5); self.side, self.t_in, self.col, self.outline = side, t_in, col, outline
    def draw(self, img, lt, d):
        p = eout((lt - self.t_in) / .35)
        if p <= 0: return
        A = (255,) if img.shape[2] == 4 else ()
        w = self.t.shape[1] + 44; h = self.t.shape[0] + 22
        x = int(-w + (60 + w) * p) if self.side == 'l' else int(W - (60 + w) * p)
        c = _bgr(self.col)[:3] + A
        if self.outline:
            ov = img.copy(); cv2.rectangle(ov, (x, self.Y), (x + w, self.Y + h), (28, 12, 8) + A, -1); cv2.addWeighted(ov, .8, img, .2, 0, dst=img)
            cv2.rectangle(img, (x, self.Y), (x + w, self.Y + h), c, 3)
        else: cv2.rectangle(img, (x, self.Y), (x + w, self.Y + h), c, -1)
        blend(img, self.t, x + 22, self.Y + 11)

# ------------------------------------------------------------------ transiciones de corte
class Slash:
    """Destello diagonal de marca que cruza la pantalla al cortar (0,35 s)."""
    def __init__(self, t_in=0.0, col=AZUL, col2=FRAMB, dur=.35): self.t_in, self.col, self.col2, self.dur = t_in, col, col2, dur
    def draw(self, img, lt, d):
        p = (lt - self.t_in) / self.dur
        if p <= 0 or p >= 1: return
        A = (255,) if img.shape[2] == 4 else ()
        x = -500 + (W + 1000) * eout(p); sk = 380
        for off, wdt, c, a in ((0, 26, (255, 255, 255), .95), (-60, 70, _bgr(self.col)[:3], .7), (60, 18, _bgr(self.col2)[:3], .9)):
            ov = img.copy(); pts = np.int32([[x + off, -10], [x + off + wdt, -10], [x + off + wdt - sk, H + 10], [x + off - sk, H + 10]])
            cv2.fillPoly(ov, [pts], c + A, cv2.LINE_AA); k = a * math.sin(math.pi * p)
            cv2.addWeighted(ov, k, img, 1 - k, 0, dst=img)
class Flash:
    """Destello blanco corto (impacto)."""
    def __init__(self, t_in=0.0, dur=.22, a=.85): self.t_in, self.dur, self.a = t_in, dur, a
    def draw(self, img, lt, d):
        p = (lt - self.t_in) / self.dur
        if p <= 0 or p >= 1: return
        k = self.a * (1 - p); img[..., :3] = (img[..., :3] * (1 - k) + 255 * k).astype(np.uint8)

# ------------------------------------------------------------------ tarjetas
class QuoteCard:
    """Cita en un marco que se escribe sola, con comillas y autor (fuente)."""
    def __init__(self, text, author='', t_in=.3, y=540, col=FRAMB, w=1180, size=50, cps=34):
        self.text, self.author, self.t_in, self.y, self.col, self.w, self.size, self.cps = text, author, t_in, y, col, w, size, cps
        from PIL import ImageFont
        import engine
        f = engine.font('sgb', size); words = text.split(' '); lines = []; cur = ''
        for wd in words:
            tst = (cur + ' ' + wd).strip()
            if f.getlength(tst) > w - 140 and cur: lines.append(cur); cur = wd
            else: cur = tst
        lines.append(cur); self.lines = lines
        self.h = int(len(lines) * size * 1.35 + 150 + (50 if author else 0))
        self.auth = text_tile('— ' + author, 'sgb', 26, '#ffe14d', 2) if author else None
        self.q = text_tile('«', 'anton', 140, col, 0)
    def draw(self, img, lt, d):
        p = eout((lt - self.t_in) / .35)
        if p <= 0: return
        A = (255,) if img.shape[2] == 4 else ()
        x0 = (W - self.w) // 2; y0 = self.y - self.h // 2; hh = int(self.h * (.6 + .4 * p))
        ov = img.copy(); cv2.rectangle(ov, (x0, y0), (x0 + self.w, y0 + hh), (28, 12, 8) + A, -1); cv2.addWeighted(ov, .88 * p, img, 1 - .88 * p, 0, dst=img)
        cv2.rectangle(img, (x0, y0), (x0 + self.w, y0 + hh), _bgr(self.col)[:3] + A, 4, cv2.LINE_AA)
        blend(img, self.q, x0 + 30, y0 - 40, p)
        n = int(max(0, lt - self.t_in - .3) * self.cps); yy = y0 + 85
        for ln in self.lines:
            if n <= 0: break
            s = ln[:n]; n -= len(ln) + 1
            t = text_tile(s, 'sgb', self.size, '#f4f1ff', 0); blend(img, t, W / 2 - text_tile(ln, 'sgb', self.size, '#f4f1ff', 0).shape[1] / 2, yy)
            yy += int(self.size * 1.35)
        if self.auth is not None and n > 0:
            blend(img, self.auth, W / 2 - self.auth.shape[1] / 2, y0 + self.h - 75, min(1, n / 10))
    def dur_type(self): return .3 + len(self.text) / self.cps

def HEADLINE(kicker, title, x=960, y=560, rot=-2, w=1100):
    """Recorte de periódico (SVG) con titular; añadir Scribble encima para el círculo rojo."""
    lines = title.split('\n'); hh = 120 + 90 * len(lines)
    t = ''.join(f'<text x="0" y="{-hh/2 + 140 + i * 90}" text-anchor="middle" font-family="League Gothic" font-size="88" fill="#0c1440">{ln}</text>' for i, ln in enumerate(lines))
    rules = f'<rect x="{-w/2+50}" y="{-hh/2+70}" width="{w-100}" height="4" fill="#0c1440"/>' + ''.join(f'<rect x="{-w/2+60}" y="{hh/2-40+i*0}" width="{w-200}" height="8" fill="#c9cfe0"/>' for i in range(1))
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w/2+12}" y="{-hh/2+14}" width="{w}" height="{hh}" fill="#000" opacity=".35"/>'
            f'<rect x="{-w/2}" y="{-hh/2}" width="{w}" height="{hh}" fill="#f6f3ea"/>'
            f'<text x="0" y="{-hh/2+52}" text-anchor="middle" font-family="Sora" font-weight="800" font-size="24" letter-spacing="6" fill="#4f7dff">{kicker}</text>{rules}{t}</g>')
def Headline(kicker, title, t_in=.3, circle=True, x=960, y=560):
    h = Hero(HEADLINE(kicker, title, x, y), t_in, world=False); h.sfx = 'paper'
    out = [h]
    if circle:
        n = len(title.split('\n')); out.append(Circle(x, y + 10, 500, 70 + 45 * n, FRAMB, t_in + .9, .55, 8))
    return out

class Circle:
    """Círculo trazado a mano, suave (marcador), alrededor de una cifra o titular."""
    def __init__(self, x, y, rx=230, ry=120, col=FRAMB, t_in=1.0, dur=.5, width=8):
        self.__dict__.update(locals()); ph = (x * 7 + y * 3) % 6.28
        self.P = [(x + rx * (1 + .035 * math.sin(3 * a + ph) + .02 * a) * math.cos(a), y + ry * (1 + .04 * math.sin(2 * a + ph)) * math.sin(a))
                  for a in np.linspace(-2.3, -2.3 + 2 * math.pi * 1.1, 120)]
    def draw(self, img, lt, d):
        p = eout((lt - self.t_in) / self.dur)
        if p <= 0: return
        n = max(2, int(len(self.P) * p)); c = _bgr(self.col)[:3] + ((255,) if img.shape[2] == 4 else ())
        cv2.polylines(img, [np.int32(self.P[:n])], False, c, self.width, cv2.LINE_AA)

# ================================================================== objetos y fondos nuevos (Doritos)
import random as _rnd
from kit_fr import lamp, parts, BGS
def chip_bag(x, y, s=1.0, col='#ff3d7f', label='CHIPS', grams='', tilt=0, small=1.0):
    """Paquete genérico de chips de tortilla (sin logo de ninguna marca)."""
    w, h = 220 * small, 300 * small
    g = (f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">'
         f'<path d="M{-w/2},{-h/2} Q0,{-h/2-18} {w/2},{-h/2} L{w/2+14},{h/2} Q0,{h/2+20} {-w/2-14},{h/2}Z" fill="{col}" stroke="#05060f" stroke-width="7"/>'
         f'<path d="M{-w/2},{-h/2+22} H{w/2}" stroke="#05060f" stroke-width="4" stroke-dasharray="10 8"/>'
         f'<path d="M{-w*.28},{h*.02} L{w*.3},{-h*.12} L{w*.14},{h*.26}Z" fill="#ffe14d" stroke="#05060f" stroke-width="5" stroke-linejoin="round"/>'
         f'<circle cx="{w*.05}" cy="{h*.04}" r="{5*small}" fill="#e09a1f"/><circle cx="{w*.16}" cy="{h*.12}" r="{4*small}" fill="#e09a1f"/>'
         f'<rect x="{-w*.4}" y="{-h*.36}" width="{w*.8}" height="{h*.17}" rx="8" fill="#05060f"/>'
         f'<text x="0" y="{-h*.235}" text-anchor="middle" font-family="League Gothic" font-size="{44*small}" fill="#f4f1ff" letter-spacing="2">{label}</text>')
    if grams: g += f'<text x="0" y="{h*.44}" text-anchor="middle" font-family="Sora" font-weight="800" font-size="{26*small}" fill="#05060f">{grams}</text>'
    return g + '</g>'
def tortilla(x, y, s=1.0, hard=False):
    c = '#c99a4a' if hard else '#f0d28a'
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse rx="120" ry="34" fill="{c}" stroke="#05060f" stroke-width="5"/>'
            + ''.join(f'<circle cx="{dx}" cy="{dy}" r="6" fill="#a8742c" opacity=".7"/>' for dx, dy in ((-50, -8), (20, 6), (60, -10), (-10, 12))) + '</g>')
def triangle_chip(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-55,40 L0,-55 L55,40Z" fill="#ffb02e" stroke="#05060f" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="-8" cy="8" r="6" fill="#e06a1f"/><circle cx="16" cy="22" r="5" fill="#e06a1f"/><circle cx="2" cy="-18" r="5" fill="#e06a1f"/></g>')
def poubelle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,-70 H80 L65,110 H-65Z" fill="#2a3170" stroke="#05060f" stroke-width="6"/>'
            f'<rect x="-95" y="-95" width="190" height="28" rx="8" fill="#4f7dff" stroke="#05060f" stroke-width="6"/>'
            + ''.join(f'<path d="M{dx},-40 V85" stroke="#05060f" stroke-width="6" opacity=".5"/>' for dx in (-35, 0, 35)) + '</g>')
def etiquette_orange(x, y, s=1.0, rot=-4):
    """Étiquette orange de rayon (texte du dispositif, sans logo)."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-230" y="-110" width="460" height="220" rx="14" fill="#ff8a1f" stroke="#05060f" stroke-width="6"/>'
            f'<text x="0" y="-48" text-anchor="middle" font-family="League Gothic" font-size="52" fill="#05060f">CE PRODUIT A VU</text>'
            f'<text x="0" y="8" text-anchor="middle" font-family="League Gothic" font-size="52" fill="#05060f">SON POIDS BAISSER</text>'
            f'<text x="0" y="64" text-anchor="middle" font-family="League Gothic" font-size="44" fill="#ffffff">ET SON PRIX AUGMENTER</text></g>')
def affichette(x, y, s=1.0, rot=2, lines=('NOUS NE VENDONS PLUS', 'CETTE MARQUE', 'POUR CAUSE DE HAUSSES', 'DE PRIX INACCEPTABLES')):
    t = ''.join(f'<text x="0" y="{-60 + i * 52}" text-anchor="middle" font-family="League Gothic" font-size="46" fill="{"#c8102e" if i >= 2 else "#0c1440"}">{ln}</text>' for i, ln in enumerate(lines))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-260" y="-140" width="540" height="300" fill="#000" opacity=".3"/>'
            f'<rect x="-270" y="-150" width="540" height="300" fill="#fbfaf5" stroke="#0c1440" stroke-width="5"/>{t}</g>')

def bottle(x, y, s=1.0, col='#ffe14d', label='', small=1.0):
    w, h = 120 * small, 330 * small
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M{-w*.2},{-h/2} H{w*.2} V{-h*.32} Q{w/2},{-h*.22} {w/2},{-h*.05} V{h/2} H{-w/2} V{-h*.05} Q{-w/2},{-h*.22} {-w*.2},{-h*.32}Z" fill="{col}" stroke="#05060f" stroke-width="6"/>'
            f'<rect x="{-w/2}" y="{-h*.02}" width="{w}" height="{h*.28}" fill="#05060f"/><text x="0" y="{h*.18}" text-anchor="middle" font-family="League Gothic" font-size="{40*small}" fill="#f4f1ff">{label}</text></g>')
def bg_cantina():
    """Restaurant mexicain des années 50 (générique) : murs crème, papel picado, comptoir, tortillas."""
    o = '<rect width="1920" height="1080" fill="#2a1f4a"/><rect x="0" y="0" width="1920" height="760" fill="#3b2c66"/>'
    for i, x in enumerate(range(0, 1960, 120)):
        col = ['#ff3d7f', '#ffe14d', '#26d07c', '#4f7dff', '#ff8a1f', '#7b5cff'][i % 6]
        o += f'<path d="M{x},120 h110 v70 l-18,-14 l-18,14 l-19,-14 l-18,14 l-18,-14 l-19,14Z" fill="{col}" opacity=".9"/>'
    o += '<path d="M0,120 Q960,150 1920,120" stroke="#f4f1ff" stroke-width="3" fill="none" opacity=".6"/>'
    o += '<rect x="160" y="300" width="420" height="300" rx="150" fill="#0c1440" stroke="#ffb02e" stroke-width="8" opacity=".8"/><rect x="1340" y="300" width="420" height="300" rx="150" fill="#0c1440" stroke="#ffb02e" stroke-width="8" opacity=".8"/>'
    o += '<rect x="0" y="760" width="1920" height="320" fill="#5a3a20"/><rect x="0" y="740" width="1920" height="40" fill="#8a5a2b"/>'
    o += ''.join(lamp(x, 0, 60) for x in (560, 1360))
    return o + parts(30, .35)
def _shelf(y, empty_from=None, seed=1):
    r = _rnd.Random(seed); o = f'<rect x="0" y="{y}" width="1920" height="22" fill="#1d2660"/><rect x="0" y="{y+22}" width="1920" height="10" fill="#05060f" opacity=".5"/>'
    cols = ['#ff3d7f', '#ffb02e', '#4f7dff', '#26d07c', '#7b5cff', '#ff8a1f']
    for i, x in enumerate(range(70, 1900, 150)):
        if empty_from is not None and empty_from[0] <= x <= empty_from[1]: continue
        o += chip_bag(x, y - 92, .56, cols[r.randrange(len(cols))], 'CHIPS')
        o += f'<rect x="{x-40}" y="{y+2}" width="80" height="18" fill="#ffe14d"/>'
    return o
def bg_rayon(vide=False, sign=True):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="860" width="1920" height="220" fill="url(#floor)"/>'
    o += '<rect x="0" y="70" width="1920" height="790" fill="#0a0e2a"/>'
    for k, y in enumerate((420, 640, 860)): o += _shelf(y, (520, 1400) if vide else None, k + 3)
    if vide and sign: o += affichette(960, 560, .8)
    return o + parts(30, .3)
def bg_parc():
    """Parc d'attractions générique la nuit (grande roue, montagnes russes, guirlandes) — sans aucun château ni personnage de marque."""
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>'
    o += ''.join(f'<circle cx="{_rnd.Random(i).randint(0,1920)}" cy="{_rnd.Random(i+99).randint(0,500)}" r="2" fill="#dfe6ff" opacity=".6"/>' for i in range(60))
    cx, cy, r = 1450, 470, 300
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#4f7dff" stroke-width="8" filter="url(#glow2)"/>'
    o += ''.join(f'<path d="M{cx},{cy} L{cx + r * math.cos(a):.0f},{cy + r * math.sin(a):.0f}" stroke="#4f7dff" stroke-width="3" opacity=".7"/><rect x="{cx + r * math.cos(a) - 22:.0f}" y="{cy + r * math.sin(a):.0f}" width="44" height="34" rx="6" fill="{["#ff3d7f","#ffe14d","#26d07c","#7b5cff"][i % 4]}"/>' for i, a in enumerate(np.linspace(0, 2 * math.pi, 12, endpoint=False)))
    o += f'<path d="M{cx-160},860 L{cx},{cy} L{cx+160},860" stroke="#2a3170" stroke-width="18" fill="none"/>'
    o += '<path d="M-20,700 Q180,380 380,640 T780,520 T1100,700" stroke="#ff3d7f" stroke-width="10" fill="none" filter="url(#glow2)"/>' + ''.join(f'<path d="M{x},{y} V860" stroke="#2a3170" stroke-width="8"/>' for x, y in ((120, 560), (300, 560), (520, 620), (700, 560), (900, 610)))
    o += '<rect x="0" y="860" width="1920" height="220" fill="url(#ground)"/>'
    o += '<path d="M0,240 Q480,330 960,250 T1920,260" stroke="#ffe14d" stroke-width="2" fill="none" opacity=".6"/>' + ''.join(f'<circle cx="{x}" cy="{250 + 40 * math.sin(x / 300):.0f}" r="6" fill="{["#ffe14d","#ff3d7f","#3de0ff"][x // 80 % 3]}" filter="url(#glow2)"/>' for x in range(20, 1920, 80))
    return o + parts(40, .4)
def bg_stade():
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/><path d="M0,520 Q960,380 1920,520 V700 H0Z" fill="#14182e"/>'
    o += ''.join(f'<circle cx="{x}" cy="{560 + (x % 7) * 12}" r="4" fill="{["#ff3d7f","#4f7dff","#ffe14d","#f4f1ff"][x % 4]}" opacity=".7"/>' for x in range(10, 1920, 23))
    o += '<path d="M0,700 L1920,700 L1920,1080 L0,1080Z" fill="#0f5a34"/>' + ''.join(f'<path d="M{960 + (x - 960) * 1.0},700 L{960 + (x - 960) * 2.2},1080" stroke="#f4f1ff" stroke-width="5" opacity=".7"/>' for x in range(160, 1800, 160))
    o += ''.join(f'<g transform="translate({x},140)"><rect x="-10" y="0" width="20" height="380" fill="#0a0d26"/><rect x="-80" y="-60" width="160" height="70" fill="#dfe6ff" filter="url(#glow)"/></g>' for x in (220, 1700))
    o += '<g filter="url(#blur40)" opacity=".35"><path d="M140,80 L-200,1080 H900Z M1780,80 L1020,1080 H2100Z" fill="#dfe6ff"/></g>'
    return o + parts(30, .35)
def bg_bourse():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="60" y="120" width="1800" height="600" rx="12" fill="#05060f" stroke="#1d2660" stroke-width="6"/>'
    r = _rnd.Random(4)
    for row in range(8):
        y = 180 + row * 70
        for col in range(5):
            x = 140 + col * 350; up = r.random() > .5
            o += f'<text x="{x}" y="{y}" font-family="Sora" font-weight="800" font-size="30" fill="#8fb0ff">{"".join(r.choice("ABCDEFGHKLMNPRSTXZ") for _ in range(3))}</text>'
            o += f'<text x="{x + 110}" y="{y}" font-family="Sora" font-weight="800" font-size="30" fill="{"#26d07c" if up else "#ff3d7f"}">{"▲" if up else "▼"} {r.uniform(.1, 4.9):.1f}%</text>'
    o += '<rect x="0" y="760" width="1920" height="320" fill="url(#floor)"/>'
    return o + parts(30, .3)
def bg_apero():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/>'
    o += '<g transform="translate(960,330)"><rect x="-430" y="-230" width="860" height="470" rx="18" fill="#05060f" stroke="#2a3170" stroke-width="10"/><rect x="-400" y="-200" width="800" height="410" fill="#0f5a34"/>' + ''.join(f'<path d="M{x},-200 V210" stroke="#f4f1ff" stroke-width="3" opacity=".4"/>' for x in (-200, 0, 200)) + '<circle cx="0" cy="5" r="60" fill="none" stroke="#f4f1ff" stroke-width="3" opacity=".4"/></g>'
    o += '<rect x="0" y="720" width="1920" height="360" fill="#3a2a5e"/><rect x="0" y="720" width="1920" height="16" fill="#5a4790"/>'
    o += '<ellipse cx="960" cy="830" rx="260" ry="70" fill="#f4f1ff"/><ellipse cx="960" cy="812" rx="230" ry="50" fill="#dfe6ff"/>' + ''.join(triangle_chip(960 + dx, 790 + dy, .55, rot) for dx, dy, rot in ((-120, 0, 10), (-50, -20, -20), (30, 5, 35), (110, -10, -5), (-10, 20, 80), (70, 25, 15)))
    o += '<g transform="translate(560,820)"><path d="M-40,-90 H40 L30,70 H-30Z" fill="#ffe14d" opacity=".85"/><rect x="-40" y="-100" width="80" height="14" fill="#f4f1ff" opacity=".5"/></g><g transform="translate(1380,820)"><path d="M-40,-90 H40 L30,70 H-30Z" fill="#ff8a1f" opacity=".85"/></g>'
    o += '<g transform="translate(1660,800)"><ellipse rx="110" ry="40" fill="#26d07c" stroke="#05060f" stroke-width="5"/><ellipse rx="85" ry="26" fill="#7ee08a"/></g>'
    return o + parts(25, .3)
BGS.update({'rayon': (bg_rayon, {}), 'rayon_vide': (bg_rayon, {'vide': True}), 'rayon_trou': (bg_rayon, {'vide': True, 'sign': False}), 'cantina': (bg_cantina, {}), 'parc': (bg_parc, {}), 'stade': (bg_stade, {}),
            'bourse': (bg_bourse, {}), 'apero': (bg_apero, {})})

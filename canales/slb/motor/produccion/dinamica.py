# Capa de dinamismo "dopamina tras dopamina" (Se Lo Buscaron):
#  - transición en CADA corte (rotando 8 tipos) y en cada reencuadre
#  - planos partidos cada ~2 s con encuadres distintos
#  - stickers ilustrados sincronizados con las palabras clave de la narración
#  - palabras de impacto con sacudida de cámara
import math, re, unicodedata
import numpy as np, cv2
from engine import W, H, blend, ease, eob, SubShot, text_tile, Fn
from estilo3 import rsvg3
from slb import lupe
import mg

# ------------------------------------------------------------------ transiciones extra (pantalla)
def tr_flash(fr, lt):
    if lt >= .16: return
    a = 1 - lt / .16; cv2.addWeighted(np.full_like(fr, 255), a * .9, fr, 1 - a * .9, 0, dst=fr)

def tr_push(fr, lt, d=.26):
    if lt >= d: return
    off = int((1 - ease(lt / d)) * W * .35)
    k = max(1, int(60 * (1 - lt / d)))
    sh = np.roll(fr, off, 1); sh[:, :off] = (60, 18, 40)
    fr[:] = cv2.blur(sh, (k, 1))

def tr_spin(fr, lt, d=.28):
    if lt >= d: return
    q = 1 - ease(lt / d)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 9 * q, 1 + .25 * q)
    z = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    k = max(1, int(16 * q)) | 1; fr[:] = cv2.GaussianBlur(z, (k, k), 0)

def tr_shakein(fr, lt, d=.3):
    if lt >= d: return
    q = 1 - lt / d; dx = int(26 * q * math.sin(lt * 90)); dy = int(14 * q * math.cos(lt * 70))
    M = np.float32([[1.06, 0, dx - W * .03], [0, 1.06, dy - H * .03]])
    fr[:] = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)

def tr_punch(fr, lt, d=.18):
    """Reencuadre: golpe de zoom corto."""
    if lt >= d: return
    s = 1 + .09 * (1 - ease(lt / d))
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
    fr[:] = cv2.blur(cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT), (max(1, int(10 * (1 - lt / d))), 1))

def tr_bars(fr, lt, d=.3):
    """Persianas de color de marca que se abren."""
    if lt >= d: return
    p = ease(lt / d); n = 8; bh = H / n
    for i in range(n):
        h = int(bh * (1 - p)); y = int(i * bh)
        fr[y:y + h] = (166, 70, 255) if i % 2 else (48, 184, 255)

MAIN_TR = [mg.tr_zoom, mg.tr_whip, tr_flash, mg.tr_glitch, tr_push, tr_spin, tr_bars, tr_shakein]
SUB_TR = [tr_punch, tr_flash, tr_push, tr_punch, tr_shakein, mg.tr_glitch]

# ------------------------------------------------------------------ stickers (ilustraciones propias, contorno blanco grueso)
OUT = 'stroke="#ffffff" stroke-width="12" paint-order="stroke" stroke-linejoin="round"'
def _face(expr, col='#0c0a12'):
    m = {'shock': '<ellipse cx="0" cy="40" rx="20" ry="26" fill="#ff7cc0"/>', 'enojo': '<path d="M-30,50 Q0,30 30,50" stroke="#fff" stroke-width="9" fill="none"/>',
         'triste': '<path d="M-30,52 Q0,32 30,52" stroke="#fff" stroke-width="9" fill="none"/>', 'feliz': '<path d="M-34,30 Q0,66 34,30" stroke="#fff" stroke-width="9" fill="none"/>'}[expr]
    brows = {'enojo': '<path d="M-60,-46 L-18,-30 M60,-46 L18,-30" stroke="#fff" stroke-width="10"/>', 'triste': '<path d="M-58,-34 L-20,-46 M58,-34 L20,-46" stroke="#fff" stroke-width="8"/>'}.get(expr, '')
    eyes = '<circle cx="-30" cy="-6" r="22" fill="#fff"/><circle cx="30" cy="-6" r="22" fill="#fff"/><circle cx="-26" cy="-4" r="10" fill="#0c0a12"/><circle cx="34" cy="-4" r="10" fill="#0c0a12"/>'
    return f'<circle r="100" fill="{col}" {OUT}/>{eyes}{brows}{m}'

def _car(col='#a646ff'):
    return (f'<g {OUT}><path d="M-120,30 V-5 Q-118,-24 -96,-28 L-60,-34 L-30,-66 Q-22,-74 -10,-74 H46 Q60,-74 70,-64 L98,-34 L112,-30 Q122,-26 122,-12 V30Z" fill="{col}"/></g>'
            f'<path d="M-24,-60 H40 L62,-36 H-40Z" fill="#cfe8f6"/><circle cx="-70" cy="32" r="26" fill="#25222e" stroke="#fff" stroke-width="8"/><circle cx="72" cy="32" r="26" fill="#25222e" stroke="#fff" stroke-width="8"/>')

S = {
 'dinero': f'<g transform="rotate(-8)"><rect x="-120" y="-60" width="240" height="120" rx="10" fill="#7fd39b" {OUT}/><circle r="34" fill="#a8e6bd" stroke="#3f8f5a" stroke-width="5"/><text y="16" text-anchor="middle" font-family="SLB Display" font-size="50" fill="#2c6b42">$</text></g>'
           f'<g transform="translate(60,60)"><circle r="52" fill="#ffd27a" {OUT}/><text y="22" text-anchor="middle" font-family="SLB Display" font-size="66" fill="#a8743a">$</text></g>',
 'sube': '<path d="M-110,90 L-30,10 L10,40 L100,-60" stroke="#ffffff" stroke-width="54" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-110,90 L-30,10 L10,40 L100,-60" stroke="#2ce5c3" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + f'<path d="M40,-80 L120,-80 L120,0Z" fill="#2ce5c3" {OUT}/>',
 'baja': '<path d="M-110,-90 L-30,-10 L10,-40 L100,60" stroke="#ffffff" stroke-width="54" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-110,-90 L-30,-10 L10,-40 L100,60" stroke="#ff2d95" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + f'<path d="M40,80 L120,80 L120,0Z" fill="#ff2d95" {OUT}/>',
 'x': f'<circle r="105" fill="#ff2d95" {OUT}/><path d="M-46,-46 L46,46 M46,-46 L-46,46" stroke="#fff" stroke-width="28" stroke-linecap="round"/>',
 'check': f'<circle r="105" fill="#2ca58d" {OUT}/><path d="M-50,0 L-12,40 L56,-40" stroke="#fff" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'alerta': f'<path d="M0,-115 L118,95 H-118Z" fill="#ffb830" {OUT}/><rect x="-13" y="-48" width="26" height="86" rx="12" fill="#1e1a2e"/><circle cy="66" r="15" fill="#1e1a2e"/>',
 'sirena': f'<path d="M-80,60 V-10 Q-80,-90 0,-90 Q80,-90 80,-10 V60Z" fill="#ff2d4d" {OUT}/><path d="M-40,-60 Q-60,-20 -50,30" stroke="#ffd0d8" stroke-width="12" fill="none"/>'
           f'<rect x="-110" y="56" width="220" height="44" rx="10" fill="#3a3d48" {OUT}/><path d="M-130,-80 L-104,-60 M130,-80 L104,-60 M0,-140 V-112" stroke="#ff2d4d" stroke-width="14" stroke-linecap="round"/>',
 'pregunta': f'<path d="M-110,-80 Q-110,-110 -80,-110 H80 Q110,-110 110,-80 V40 Q110,70 80,70 H-10 L-60,115 L-50,70 H-80 Q-110,70 -110,40Z" fill="#a646ff" {OUT}/><text y="30" text-anchor="middle" font-family="SLB Display" font-size="150" fill="#fff">?</text>',
 'reloj': f'<circle r="100" fill="#ffffff" stroke="#7b4dff" stroke-width="18"/><path d="M0,0 V-62 M0,0 L44,26" stroke="#1e1a2e" stroke-width="14" stroke-linecap="round"/><circle r="12" fill="#ff2d95"/>',
 'fuego': f'<path d="M0,-120 Q70,-40 70,30 Q70,110 0,110 Q-70,110 -70,30 Q-70,-20 -30,-60 Q-20,-10 0,0 Q20,-60 0,-120Z" fill="#ff7a3d" {OUT}/><path d="M0,-10 Q36,30 36,60 Q36,96 0,96 Q-36,96 -36,60 Q-36,30 0,-10Z" fill="#ffd27a"/>',
 'auto': _car(),
 'doc': f'<g transform="rotate(6)"><rect x="-80" y="-105" width="160" height="210" rx="12" fill="#fff" {OUT}/><rect x="-80" y="-105" width="160" height="44" rx="12" fill="#7b4dff"/>'
        + ''.join(f'<rect x="-56" y="{-40+i*30}" width="{112-(i%2)*34}" height="12" rx="6" fill="#d8d2ea"/>' for i in range(5)) + '</g>',
 'queja': f'<path d="M-115,-75 Q-115,-105 -85,-105 H85 Q115,-105 115,-75 V35 Q115,65 85,65 H10 L-40,112 L-30,65 H-85 Q-115,65 -115,35Z" fill="#ff2d95" {OUT}/><text y="10" text-anchor="middle" font-family="SLB Display" font-size="76" fill="#fff">#!@$</text>',
 'shock': _face('shock'), 'enojo': _face('enojo', '#3a0d24'), 'triste': _face('triste', '#1e2a4a'), 'feliz': _face('feliz', '#0c0a12'),
 'cohete': f'<g transform="rotate(40)"><path d="M0,-120 Q60,-60 50,40 H-50 Q-60,-60 0,-120Z" fill="#f5f2ff" {OUT}/><circle cy="-40" r="22" fill="#7b4dff"/><path d="M-50,10 L-90,70 L-46,50Z M50,10 L90,70 L46,50Z" fill="#ff2d95"/><path d="M-30,44 Q0,130 30,44Z" fill="#ffb830"/></g>',
 'mundo': f'<circle r="100" fill="#5aa9e6" {OUT}/><path d="M-60,-60 Q-20,-80 0,-50 Q-30,-10 -70,0Z M10,10 Q60,0 70,40 Q40,80 10,60Z M30,-80 Q70,-60 80,-20 Q50,-30 30,-50Z" fill="#2fbf9b"/>',
 'gente': ''.join(f'<g transform="translate({x},{y})"><circle cy="-40" r="34" fill="{c}" {OUT}/><path d="M-50,60 Q-50,0 0,0 Q50,0 50,60Z" fill="{c}" {OUT}/></g>' for x, y, c in ((-60, 10, '#9b8cff'), (60, 10, '#ffb830'), (0, 40, '#2ce5c3'))),
 'silencio': f'<circle r="100" fill="#0c0a12" {OUT}/><circle cx="-34" cy="-20" r="15" fill="#fff"/><circle cx="34" cy="-20" r="15" fill="#fff"/><rect x="-12" y="0" width="24" height="96" rx="12" fill="#f28c5b" stroke="#fff" stroke-width="6"/>',
 'cangrejo': f'<g transform="translate(-100,110) scale(1.7)"><path d="M0,0 Q40,-10 60,-50" stroke="#ff2d95" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M60,-50 q-8,-56 34,-74 q30,22 18,48 q-22,-6 -30,10 q22,6 24,30 q-34,10 -46,-14z" fill="#ff2d95" {OUT}/></g>',
 'bolsa': f'<path d="M-30,-100 Q0,-120 30,-100 L20,-78 H-20Z" fill="#c9a45a" {OUT}/><path d="M-20,-78 Q-110,-24 -84,44 Q-66,90 0,90 Q66,90 84,44 Q110,-24 20,-78Z" fill="#e0bd6e" {OUT}/><text y="50" text-anchor="middle" font-family="SLB Display" font-size="90" fill="#7a5a1a">$</text>',
 'rayo': f'<path d="M20,-120 L-70,20 H-6 L-30,120 L70,-30 H6Z" fill="#ffd23a" {OUT}/>',
 'candado': f'<path d="M-50,-20 V-60 Q0,-130 50,-60 V-20" stroke="#5b5f6e" stroke-width="26" fill="none"/><rect x="-80" y="-24" width="160" height="130" rx="20" fill="#7b4dff" {OUT}/><circle cy="30" r="16" fill="#fff"/>',
 'grieta': f'<rect x="-110" y="-110" width="220" height="220" rx="20" fill="#f5eeff" {OUT}/><path d="M-80,-90 L-20,-20 L-50,20 L30,60 L10,100 M-20,-20 L50,-50" stroke="#1e1a2e" stroke-width="10" fill="none"/>',
 'micro': f'<rect x="-40" y="-120" width="80" height="140" rx="40" fill="#3a3d48" {OUT}/><path d="M-66,-30 Q-66,60 0,60 Q66,60 66,-30" stroke="#3a3d48" stroke-width="12" fill="none"/><path d="M0,60 V110" stroke="#3a3d48" stroke-width="12"/>',
}
SIZE = 330
BURST = {'x': (149, 45, 255), 'sirena': (77, 45, 255), 'baja': (149, 45, 255), 'dinero': (155, 211, 127), 'bolsa': (110, 189, 224), 'sube': (195, 229, 44), 'check': (141, 165, 44), 'fuego': (61, 122, 255), 'karma': (255, 70, 166)}

_tiles = {}
def sticker_tile(kind):
    if kind not in _tiles:
        body = S[kind] if kind != 'karma' else lupe(0, -75, .72, 'smug', ang=-12)
        im = rsvg3(f'<g transform="translate(160,160) scale(1)">{body}</g>', 320, 320)
        _tiles[kind] = cv2.resize(im, (SIZE, SIZE), interpolation=cv2.INTER_AREA)
    return _tiles[kind]

class Sticker:
    """Sticker de pantalla: entra con rebote y giro, se balancea y sale encogiéndose."""
    world = False
    def __init__(self, kind, t_in, x, y, dur=1.25, rot=0):
        self.kind, self.t_in, self.x, self.y, self.dur, self.rot = kind, t_in, x, y, dur, rot
        self.tile = sticker_tile(kind); self._rc = {}
    def draw(self, fr, lt, d):
        t = lt - self.t_in
        if t < 0 or t > self.dur: return
        if t < .28: s = eob(t / .28); a = min(1, t / .08)
        elif t > self.dur - .18: q = (self.dur - t) / .18; s = q; a = q
        else: s = 1 + .04 * math.sin((t - .28) * 7); a = 1
        ang = self.rot + (1 - min(1, t / .28)) * -25 + 4 * math.sin(t * 5)
        M = cv2.getRotationMatrix2D((SIZE / 2, SIZE / 2), ang, 1)
        im = cv2.warpAffine(self.tile, M, (SIZE, SIZE), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)); s = max(.05, s)
        if t < .55:   # estallido de rayos + anillo que se expande
            q = t / .55; r0 = SIZE * (.35 + .55 * q); r1 = r0 + SIZE * .22 * (1 - q)
            col = BURST.get(self.kind, (255, 255, 255)); th = max(2, int(9 * (1 - q)))
            for k in range(10):
                an = k * math.pi / 5 + t * 2
                cv2.line(fr, (int(self.x + r0 * math.cos(an)), int(self.y + r0 * math.sin(an))), (int(self.x + r1 * math.cos(an)), int(self.y + r1 * math.sin(an))), col, th, cv2.LINE_AA)
            cv2.circle(fr, (int(self.x), int(self.y)), int(SIZE * (.3 + .5 * q)), col, max(1, int(6 * (1 - q))), cv2.LINE_AA)
        blend(fr, im, self.x - SIZE * s / 2, self.y - SIZE * s / 2, a, s)

class Kinetic:
    """Palabra de impacto: cae desde arriba con golpe y sacude el cuadro."""
    world = False
    def __init__(self, txt, t_in, y=900, col='#ffffff', glow='#ff2d95', dur=1.4):
        self.txt, self.t_in, self.y, self.dur = txt, t_in, y, dur
        self.tile = text_tile(txt, 'anton', 132, col, 3, glow=10, glowcol=glow, shadow=10)
    def draw(self, fr, lt, d):
        t = lt - self.t_in
        if t < 0 or t > self.dur: return
        w, h = self.tile.shape[1], self.tile.shape[0]
        if t < .16:
            q = t / .16; s = 2.2 - 1.2 * ease(q); a = q
        elif t > self.dur - .2:
            q = (self.dur - t) / .2; s = 1 + .2 * (1 - q); a = q
        else: s = 1 + .015 * math.sin(t * 9); a = 1
        if .16 <= t < .42:   # sacudida al impactar
            k = (.42 - t) / .26; dx = int(16 * k * math.sin(t * 95)); dy = int(10 * k * math.cos(t * 80))
            M = np.float32([[1, 0, dx], [0, 1, dy]]); fr[:] = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        if .12 <= t < .6:
            q = (t - .12) / .48
            for k in range(18):
                an = k * math.pi / 9 + .2; r0 = 260 + 900 * q; r1 = r0 + 160
                cx, cy = W / 2, self.y
                cv2.line(fr, (int(cx + r0 * math.cos(an)), int(cy + r0 * .55 * math.sin(an))), (int(cx + r1 * math.cos(an)), int(cy + r1 * .55 * math.sin(an))), (255, 255, 255), max(1, int(7 * (1 - q))), cv2.LINE_AA)
        blend(fr, self.tile, W / 2 - w * s / 2, self.y - h * s / 2, a, s)

class Tr:
    """Transición de pantalla aplicada al inicio de un plano."""
    world = False
    def __init__(self, fn): self.fn = fn; self.trans = fn.__name__
    def draw(self, fr, lt, d): self.fn(fr, lt)

# ------------------------------------------------------------------ reencuadres cada ~2 s
PUNCH2 = [(1.18, 1.24, (.42, .52), (.45, .52)), (1.28, 1.22, (.6, .48), (.57, .5)), (1.1, 1.16, (.5, .44), (.5, .47)),
          (1.34, 1.38, (.5, .56), (.5, .54)), (1.22, 1.14, (.36, .5), (.4, .5)), (1.26, 1.32, (.64, .46), (.61, .47)),
          (1.05, 1.12, (.52, .5), (.48, .5)), (1.4, 1.44, (.46, .5), (.48, .5))]
PUNCH_PANEL = [(1.08, 1.12, (.5, .5), (.5, .5)), (1.16, 1.2, (.5, .45), (.5, .46)), (1.05, 1.09, (.48, .52), (.52, .5))]

MOVE = .42
class SubT(SubShot):
    """Reencuadre con movimiento de cámara suave desde el encuadre anterior (sin saltos)."""
    def __init__(self, parent, t0, t1, cam, cont=False, tr=None, prev=None):
        super().__init__(parent, t0, t1, cam, cont); self.tr = tr; self.trans = tr.__name__ if tr else None; self.prev = prev
    def frame(self, lt, fi):
        if self.prev is not None and not self.cont:
            z0, z1, c0, c1 = self.cam; d = max(.01, self.t1 - self.t0)
            if lt < MOVE:
                q = ease(lt / MOVE); pz, pc = self.prev
                zc = pz + (z0 - pz) * q; cc = (pc[0] + (c0[0] - pc[0]) * q, pc[1] + (c0[1] - pc[1]) * q)
                fr = self.parent.frame(lt + self.t0 - self.parent.t0, fi, cam=(zc, zc, cc, cc), camp=0, flash=False)
                k = int(22 * math.sin(math.pi * lt / MOVE))
                if k > 1: fr[:] = cv2.blur(fr, (k, max(1, k // 3)))
            else:
                fr = self.parent.frame(lt + self.t0 - self.parent.t0, fi, cam=self.cam, camp=(lt - MOVE) / max(.01, d - MOVE), flash=False)
        else:
            fr = super().frame(lt, fi)
        if self.tr: self.tr(fr, lt)
        return fr

def split_fast(shots, maxd=2.9, target=2.15):
    out = []; k = 0; j = 0
    for s in shots:
        d = s.t1 - s.t0
        if d <= maxd or getattr(s, 'nosplit', False):
            out.append(s); continue
        n = int(math.ceil(d / target)); step = d / n; s.t1_full = s.t1
        cams = PUNCH_PANEL if getattr(s, 'kind', '') in ('panel', 'papel') else PUNCH2
        z0, z1, c0, c1 = s.cam; p = ease(step / d)
        prev = (z0 + (z1 - z0) * p, (c0[0] + (c1[0] - c0[0]) * p, c0[1] + (c1[1] - c0[1]) * p))
        for i in range(n):
            a, b = s.t0 + i * step, s.t0 + (i + 1) * step
            if i == 0: sub = SubT(s, a, b, s.cam, cont=True); sub.flash = s.flash
            else:
                cam = cams[k % len(cams)]; k += 1; j += 1
                tr = SUB_TR[j % len(SUB_TR)] if j % 4 == 0 else None     # 1 de cada 4 con golpe; el resto, movimiento suave
                sub = SubT(s, a, b, cam, tr=tr, prev=prev); sub.trans = tr.__name__ if tr else 'move'
                prev = (cam[1], cam[3])
            out.append(sub)
    return out

# ------------------------------------------------------------------ palabras clave -> stickers / palabras de impacto
def _n(t):
    t = unicodedata.normalize('NFKD', t.lower()); return ''.join(c for c in t if not unicodedata.combining(c))

KEYS = [  # (regex sobre palabra normalizada, sticker) — orden = prioridad
 (r'cangrejo', 'cangrejo'), (r'karma', 'karma'), (r'silencio', 'silencio'), (r'robo|robad|fiscalia|asegur|demanda', 'sirena'),
 (r'falsa|falso|estaf|fraude|alterad', 'x'), (r'quem|gast|costando', 'fuego'), (r'nepotismo|abuso', 'enojo'),
 (r'queja|redes|comentarios|reclam', 'queja'), (r'despid|despidos|recorte|salieron|mitad', 'triste'),
 (r'cay|caida|desplom|evapor|decadencia|ruina|perdi|menos|bajado', 'baja'), (r'crec|subier|cuadrupl|cielo|ganancia|rentable|valios', 'sube'),
 (r'dolar|pesos|dinero|inversion|inversionista|enganche|compensacion|prest|credito|cobrar|ronda', 'dinero'),
 (r'valuacion|valor|vale|valia|unicornio', 'bolsa'), (r'factura|papeles|folio|permiso|documento|placas|contrato|registro', 'doc'),
 (r'verific|revis|inspecc|garantia|resolver|reconoc', 'check'), (r'grieta|problema|peor|oscura|ojo', 'alerta'),
 (r'rapid|pronto|acelera|explosiv', 'rayo'), (r'carrera|expansion|expand|acelerador|despegue', 'cohete'),
 (r'paises|mundo|oceano|latinoamerica|turquia|emiratos', 'mundo'), (r'empleados|clientes|personas|gente|millones de personas', 'gente'),
 (r'dia|diario|diarios|meses|semana|tiempo|ano|tarde|espera', 'reloj'), (r'confianza|regalo|moda|fiesta|feliz|certeza', 'feliz'),
 (r'increible|ironic|brutal|sorpresa|nadie esperaba', 'shock'), (r'podcast|entrevista|reconocio|admitio', 'micro'),
 (r'cerro|pausaba|descart|vencido|nego|nunca|no pudo|sin respuesta', 'x'), (r'candado|dejaron de repartir', 'candado'),
 (r'=coches?|autos?|camionetas?|vehiculos?', 'auto'),
]
KINETIC = {'confianza': 'CONFIANZA', 'karma': 'KARMA', 'estafaron': '¡ESTAFA!', 'falsa': 'FALSA', 'silencio': 'SILENCIO', 'grua': 'EN GRÚA',
           'confeti': '¡CONFETI!', 'mitad': 'LA MITAD', 'regalo': 'UN REGALO', 'oro': 'ORO', 'nepotismo': 'NEPOTISMO', 'robo': 'ROBO',
           'evaporaron': '¡PUF!', 'cangrejo': 'CANGREJO', 'giro': 'EL GIRO', 'fiesta': 'SE ACABÓ', 'videollamada': 'POR VIDEOLLAMADA',
           'laboratorio': 'LABORATORIO', 'vino': 'VINO 🍷'.replace(' 🍷', ''), 'oscura': 'LO OSCURO', 'nasa': 'SALA NASA', 'unicornio': 'UNICORNIO',
           'vencido': 'VENCIDO', 'rebaso': 'LA REBASÓ', 'casualidad': 'CASUALIDAD',
           'apodo': 'UN APODO', 'promesa': 'LA PROMESA', 'pandemia': 'PANDEMIA', 'chips': 'SIN CHIPS', 'freno': 'SIN FRENO', 'grieta': 'LA GRIETA',
           'despidos': 'DESPIDOS', 'gemela': 'SU GEMELA', 'camioneta': '¿Y LA CAMIONETA?', 'aislados': 'NO ERAN AISLADOS',
           'inspectores': 'POCOS INSPECTORES', 'salvo': '¿SE SALVÓ?', 'cobrarte': 'COBRARTE', 'diecisiete': '17,000', 'nueve': '$9,000',
           'irónico': 'IRÓNICO', 'ironico': 'IRÓNICO', 'clientes': 'LOS CLIENTES', 'ruina': '¿RUINA?', 'lección': 'LA LECCIÓN', 'leccion': 'LA LECCIÓN'}
ONCE = {'camioneta', 'clientes', 'nueve', 'diecisiete'}
POS_R = [(1680, 200), (1690, 870), (1680, 200)]
POS_L = [(240, 870), (240, 200), (240, 870)]

def dinamizar(shots, words, skip_names=('cierre',)):
    """words: [(t_inicio, palabra_original)] de la narración. Añade transiciones, stickers y palabras de impacto."""
    # 1) transición en cada corte entre planos
    for i, s in enumerate(shots):
        s.screen = [L for L in s.screen if not getattr(L, 'trans', None)]
        if i > 0: s.screen.append(Tr(MAIN_TR[i % len(MAIN_TR)]))
    for i, s in enumerate(shots):
        if s.name not in skip_names: s.screen.insert(0, Particles(getattr(s, 'kind', '') == 'panel', seed=i))
    starts = [s.t0 for s in shots]
    def shot_at(t):
        lo, hi = 0, len(shots) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if starts[mid] <= t: lo = mid
            else: hi = mid - 1
        return shots[lo]
    used = set(); last_st = -9; last_kin = -9; side = 0; ns = nk = 0; per_shot = {}
    toks = [(t, _n(w)) for t, w in words]
    for idx, (t, w) in enumerate(toks):
        s = shot_at(t)
        if s.name in skip_names or t - s.t0 < .35 or s.t1 - t < .5: continue
        two = w + ' ' + (toks[idx + 1][1] if idx + 1 < len(toks) else '')
        # palabra de impacto (no en paneles, ya traen texto grande)
        key = re.sub(r'[^a-z]', '', w)
        if key in KINETIC and t - last_kin > 3.2 and getattr(s, 'kind', '') != 'panel' and not (key in ONCE and key in used):
            used.add(key); s.screen.append(Kinetic(KINETIC[key], t - s.t0 + .02)); last_kin = t; nk += 1; continue
        if t - last_st < .85 or per_shot.get(id(s), 0) >= 4: continue
        kind = None
        for rx, k in KEYS:
            if rx.startswith('='):
                if re.fullmatch(rx[1:], w): kind = k; break
                continue
            if re.fullmatch(r'(' + rx + r')\w*', w) or (' ' in rx and re.search(rx, two)):
                kind = k; break
        if not kind: continue
        if kind == 'auto' and getattr(s, 'kind', '') in ('panel', 'papel'): continue
        has_tag = any(getattr(L, 'tile', None) is not None and isinstance(L.tile, dict) and L.tile['x'] < 400 and L.tile['y'] < 200 for L in s.screen)
        if getattr(s, 'kind', '') == 'papel': x, y = POS_R[side % 2 * 1]
        elif side % 2 == 0: x, y = POS_R[(side // 2) % 3]
        else: x, y = POS_L[(side // 2) % 3] if not (has_tag and POS_L[(side // 2) % 3][1] < 300) else (240, 820)
        side += 1
        s.screen.append(Sticker(kind, t - s.t0 - .05, x, y, rot=(-8, 6, -4, 9)[side % 4]))
        last_st = t; per_shot[id(s)] = per_shot.get(id(s), 0) + 1; ns += 1
    # cifras dichas por la voz (fuera de paneles, que ya traen su cifra)
    nb = 0; last_b = -9; ww = [w for _, w in toks]
    kin_t = [s.t0 + L.t_in for s in shots for L in s.screen if isinstance(L, Kinetic)]
    for a, b, v in parse_numbers(ww):
        t = toks[a][0]; s = shot_at(t)
        if getattr(s, 'kind', '') not in ('escena3', 'primer_plano', 'sobre_hombro') or s.name in skip_names or t - s.t0 < .3 or s.t1 - t < .9 or t - last_b < 2.2: continue
        if any(abs(t - k) < 1.6 for k in kin_t): continue
        nxt = ww[b] if b < len(ww) else ''; unit = UNITS.get(nxt, '')
        year = 1990 <= v <= 2030 and not unit
        if v <= 1 or (v < 10 and not unit and not year): continue
        s.screen.append(NumBadge(v, unit, t - s.t0 - .05, year=year)); last_b = t; nb += 1
    print('cifras animadas', nb)
    return ns, nk


class Particles:
    """Partículas que flotan (bokeh) para que ningún cuadro se sienta quieto."""
    world = False
    def __init__(self, dark=False, seed=0, n=26):
        rng = np.random.default_rng(seed)
        self.p = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 13), rng.uniform(14, 40), rng.uniform(0, 6.28)) for _ in range(n)]
        self.col = (200, 120, 255) if dark else (255, 255, 255); self.dark = dark
    def draw(self, fr, lt, d):
        ov = None
        for x, y, r, v, ph in self.p:
            yy = (y - v * lt) % (H + 40) - 20; xx = x + 18 * math.sin(lt * .6 + ph)
            a = .25 + .2 * math.sin(lt * 1.7 + ph)
            x0, y0, rr = int(xx), int(yy), int(r)
            if 0 <= x0 - rr and x0 + rr < W and 0 <= y0 - rr and y0 + rr < H:
                roi = fr[y0 - rr:y0 + rr + 1, x0 - rr:x0 + rr + 1]
                m = np.zeros(roi.shape[:2], np.uint8); cv2.circle(m, (rr, rr), rr, 255, -1, cv2.LINE_AA)
                al = (m.astype(np.float32) / 255 * a)[..., None]
                roi[:] = (roi * (1 - al) + np.array(self.col, np.float32) * al).astype(np.uint8)

# ------------------------------------------------------------------ números dichos por la voz -> cifra animada
UN = {'cero': 0, 'un': 1, 'uno': 1, 'una': 1, 'dos': 2, 'tres': 3, 'cuatro': 4, 'cinco': 5, 'seis': 6, 'siete': 7, 'ocho': 8, 'nueve': 9, 'diez': 10, 'once': 11,
      'doce': 12, 'trece': 13, 'catorce': 14, 'quince': 15, 'dieciseis': 16, 'diecisiete': 17, 'dieciocho': 18, 'diecinueve': 19, 'veinte': 20, 'veintiuno': 21,
      'veintidos': 22, 'veintitres': 23, 'veinticuatro': 24, 'veinticinco': 25, 'veintiseis': 26, 'veintisiete': 27, 'veintiocho': 28, 'veintinueve': 29,
      'treinta': 30, 'cuarenta': 40, 'cincuenta': 50, 'sesenta': 60, 'setenta': 70, 'ochenta': 80, 'noventa': 90, 'cien': 100, 'ciento': 100,
      'doscientos': 200, 'trescientos': 300, 'cuatrocientos': 400, 'quinientos': 500, 'seiscientos': 600, 'setecientos': 700, 'ochocientos': 800, 'novecientos': 900}
UNITS = {'meses': 'MESES', 'mes': 'MES', 'anos': 'AÑOS', 'dias': 'DÍAS', 'pesos': 'PESOS', 'autos': 'AUTOS', 'empleados': 'EMPLEADOS', 'personas': 'PERSONAS',
         'paises': 'PAÍSES', 'quejas': 'QUEJAS', 'operaciones': 'OPERACIONES', 'por': '%', 'millones': 'MILLONES', 'patios': 'PATIOS'}
def _cls(w):
    v = UN[w]
    if v >= 100: return 3
    if v >= 30 and v % 10 == 0: return 2
    return 1
def parse_numbers(toks):
    """Números en palabras -> [(i_inicio, i_fin, valor)] respetando la gramática (centenas > decenas y unidades > 'mil')."""
    out = []; i = 0
    while i < len(toks):
        w = toks[i]
        if (w in UN and not (w == 'ciento' and i > 0 and toks[i - 1] == 'por')) or (w == 'mil' and False):
            j = i; total = 0; cur = 0; last = 9
            while j < len(toks):
                w = toks[j]
                if w == 'mil' and last != 0:
                    total += max(cur, 1) * 1000; cur = 0; last = 4; j += 1; continue
                if w == 'y' and last == 2 and j + 1 < len(toks) and toks[j + 1] in UN and _cls(toks[j + 1]) == 1:
                    cur += UN[toks[j + 1]]; last = 1; j += 2; continue
                if w in UN:
                    c = _cls(w)
                    if (last == 9) or (last == 4) or (last == 3 and c < 3):
                        if w in ('un', 'una') and last == 9 and not (j + 1 < len(toks) and toks[j + 1] == 'mil'): cur = 1; last = 1; j += 1; break
                        cur += UN[w]; last = c; j += 1; continue
                break
            if j > i: out.append((i, j, total + cur)); i = j
            else: i += 1
        else: i += 1
    return out


class NumBadge:
    """Cifra que dice la voz: placa que entra con rebote y el número cuenta desde cero."""
    world = False
    def __init__(self, val, unit, t_in, x=W / 2, y=150, year=False, dur=1.6):
        self.val, self.unit, self.t_in, self.x, self.y, self.year, self.dur = val, unit, t_in, x, y, year, dur
        self.ut = text_tile(unit, 'mont', 30, '#ffffff', 3) if unit else None
    def txt(self, p):
        v = self.val if self.year else int(round(self.val * p))
        s = str(v) if self.year else f'{v:,}'
        return ('$' + s if self.unit == 'PESOS' else s) + (' %' if self.unit == '%' else '')
    def draw(self, fr, lt, d):
        t = lt - self.t_in
        if t < 0 or t > self.dur: return
        p = min(1, t / .55)
        if t < .25: s = eob(t / .25); a = min(1, t / .08)
        elif t > self.dur - .2: q = (self.dur - t) / .2; s = q; a = q
        else: s = 1; a = 1
        num = text_tile(self.txt(ease(p)), 'anton', 96, '#ffffff', 2, glow=6, glowcol='#a646ff', shadow=6)
        w = num.shape[1] + 60; h = num.shape[0] + (44 if self.ut is not None else 26)
        if self.ut is not None: w = max(w, self.ut.shape[1] + 60)
        w, h = int(w * s), int(h * s)
        if w < 8 or h < 8: return
        x0, y0 = int(self.x - w / 2), int(self.y - h / 2)
        ov = fr.copy(); cv2.rectangle(ov, (x0, y0), (x0 + w, y0 + h), (60, 18, 40) if not self.year else (255, 70, 166), -1, cv2.LINE_AA)
        cv2.addWeighted(ov, .82 * a, fr, 1 - .82 * a, 0, dst=fr)
        cv2.rectangle(fr, (x0, y0), (x0 + w, y0 + h), (48, 184, 255) if not self.year else (255, 255, 255), max(2, int(5 * s)), cv2.LINE_AA)
        blend(fr, num, self.x - num.shape[1] * s / 2, y0 + 8 * s, a, s)
        if self.ut is not None: blend(fr, self.ut, self.x - self.ut.shape[1] * s / 2, y0 + h - 40 * s, a, s)

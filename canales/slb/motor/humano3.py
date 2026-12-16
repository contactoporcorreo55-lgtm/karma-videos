# Rig HUMANO 3.0 (estilo día) — Se Lo Buscaron. Dibujo propio.
# Coordenadas locales: pies en (0,0), altura ~330 a escala 1. Todo en SVG.
import math

SKIN = '#0c0a12'          # cabeza/manos negras
EYE = '#ffffff'

def _shade(hexc, k):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    f = lambda v: max(0, min(255, int(v * k)))
    return f'#{f(r):02x}{f(g):02x}{f(b):02x}'

# ------------------------------------------------------------------ cara
def face(cx, cy, r, expr='neutral', look=(0.0, 0.0), blink=False, view='front'):
    """Ojos grandes con reflejo, cejas, mejillas y boca. view: front | left | right (3/4)."""
    vx = {'front': 0, 'left': -.28, 'right': .28}[view]
    lx, ly = look
    ex = r * .38; ey = cy - r * .06; erx, ery = r * .27, r * .32
    o = ''
    eyes = [(-1, 1.0 - max(0, vx) * .5), (1, 1.0 + min(0, vx) * .5)]   # el ojo lejano se achica en 3/4
    brow_tilt = {'neutral': 0, 'happy': 0, 'sad': -.5, 'worried': -.6, 'angry': .7, 'shock': -.2, 'smug': .35, 'think': .2}[expr]
    for side, k in eyes:
        x = cx + side * ex * k + vx * r * .55
        w = erx * k
        if blink or expr == 'happy_closed':
            o += f'<path d="M{x-w},{ey} Q{x},{ey+ery*.5} {x+w},{ey}" stroke="{EYE}" stroke-width="{r*.07:.1f}" fill="none" stroke-linecap="round"/>'
        else:
            h = ery * (1.15 if expr == 'shock' else .78 if expr in ('smug', 'angry') else 1)
            o += f'<ellipse cx="{x:.1f}" cy="{ey:.1f}" rx="{w:.1f}" ry="{h:.1f}" fill="{EYE}"/>'
            pr = r * (.10 if expr == 'shock' else .13)
            px, py = x + (lx + vx * .6) * w * .45, ey + ly * h * .4 + h * .12
            o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="#111"/><circle cx="{px-pr*.35:.1f}" cy="{py-pr*.4:.1f}" r="{pr*.38:.1f}" fill="#fff"/>'
            if expr in ('smug', 'angry'):   # párpado
                o += f'<path d="M{x-w*1.1},{ey-h*1.05} L{x+w*1.1},{ey-h*1.05} L{x+w*1.1},{ey-h*.25 + side*brow_tilt*h*.2} L{x-w*1.1},{ey-h*.25 - side*brow_tilt*h*.2}Z" fill="{SKIN}"/>'
        # ceja
        by = ey - ery * 1.5
        t = brow_tilt * r * .10
        o += f'<path d="M{x-w*.8},{by - side*t:.1f} L{x+w*.8},{by + side*t:.1f}" stroke="{EYE}" stroke-width="{r*.055:.1f}" stroke-linecap="round" opacity=".9"/>'
    # mejillas
    for side in (-1, 1):
        o += f'<ellipse cx="{cx + side*r*.55 + vx*r*.4:.1f}" cy="{cy + r*.30:.1f}" rx="{r*.15:.1f}" ry="{r*.08:.1f}" fill="#ff6f8f" opacity=".55"/>'
    # boca
    mx, my = cx + vx * r * .5, cy + r * .42; mw = r * .16
    if expr in ('happy', 'happy_closed', 'smug'):
        o += f'<path d="M{mx-mw},{my-2} Q{mx},{my+mw*1.1} {mx+mw},{my-2}Z" fill="#e5384f"/><path d="M{mx-mw*.6},{my+mw*.35} Q{mx},{my+mw*.8} {mx+mw*.6},{my+mw*.35}" stroke="#ff9aa8" stroke-width="2" fill="none"/>'
    elif expr in ('sad', 'worried'):
        o += f'<path d="M{mx-mw},{my+mw*.5} Q{mx},{my-mw*.35} {mx+mw},{my+mw*.5}" stroke="#e5384f" stroke-width="{r*.05:.1f}" fill="none" stroke-linecap="round"/>'
    elif expr == 'shock':
        o += f'<ellipse cx="{mx}" cy="{my+mw*.2}" rx="{mw*.6}" ry="{mw*.85}" fill="#e5384f"/>'
    elif expr == 'angry':
        o += f'<path d="M{mx-mw},{my+mw*.3} L{mx+mw},{my+mw*.3}" stroke="#e5384f" stroke-width="{r*.06:.1f}" stroke-linecap="round"/>'
    else:
        o += f'<path d="M{mx-mw*.7},{my} Q{mx},{my+mw*.45} {mx+mw*.7},{my}" stroke="#e5384f" stroke-width="{r*.05:.1f}" fill="none" stroke-linecap="round"/>'
    return o

def head(cx, cy, r, expr='neutral', look=(0, 0), blink=False, view='front', hair=None, hair_col='#4a2f1f'):
    o = ''
    if hair == 'long':   # pelo largo detrás
        o += f'<path d="M{cx-r*1.06},{cy-r*.2} Q{cx-r*1.16},{cy+r*1.0} {cx-r*1.0},{cy+r*1.25} L{cx-r*.55},{cy+r*1.2} L{cx+r*.55},{cy+r*1.2} L{cx+r*1.0},{cy+r*1.25} Q{cx+r*1.16},{cy+r*1.0} {cx+r*1.06},{cy-r*.2}Z" fill="{hair_col}"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}"/>'
    # brillo de la cabeza (acabado "esmaltado")
    o += f'<ellipse cx="{cx-r*.38}" cy="{cy-r*.5}" rx="{r*.34}" ry="{r*.18}" fill="#ffffff" opacity=".16" transform="rotate(-30 {cx-r*.38} {cy-r*.5})"/>'
    o += f'<path d="M{cx+r*.62},{cy-r*.62} A{r*.9},{r*.9} 0 0 1 {cx+r*.9},{cy+r*.05}" stroke="#ffffff" stroke-width="{r*.05:.1f}" fill="none" opacity=".18" stroke-linecap="round"/>'
    if view != 'back':
        o += face(cx, cy, r, expr, look, blink, view)
    if hair in ('short', 'long'):
        o += f'<path d="M{cx-r*1.02},{cy-r*.12} Q{cx-r*1.05},{cy-r*1.12} {cx},{cy-r*1.1} Q{cx+r*1.05},{cy-r*1.12} {cx+r*1.02},{cy-r*.12} Q{cx+r*.6},{cy-r*.62} {cx},{cy-r*.58} Q{cx-r*.6},{cy-r*.62} {cx-r*1.02},{cy-r*.12}Z" fill="{hair_col}"/>'
    elif hair == 'beanie':
        o += (f'<path d="M{cx-r*1.0},{cy-r*.35} Q{cx-r*.95},{cy-r*1.2} {cx},{cy-r*1.2} Q{cx+r*.95},{cy-r*1.2} {cx+r*1.0},{cy-r*.35}Z" fill="{hair_col}"/>'
              f'<rect x="{cx-r*1.02}" y="{cy-r*.5}" width="{r*2.04}" height="{r*.22}" rx="{r*.1}" fill="{_shade(hair_col,.85)}"/><circle cx="{cx}" cy="{cy-r*1.24}" r="{r*.2}" fill="{hair_col}"/>')
    elif hair == 'cap':     # gorra ámbar del protagonista (visera hacia el lado que mira)
        d = 1 if view != 'left' else -1
        o += (f'<path d="M{cx-r*.98},{cy-r*.3} Q{cx-r*.92},{cy-r*1.16} {cx},{cy-r*1.16} Q{cx+r*.92},{cy-r*1.16} {cx+r*.98},{cy-r*.3}Z" fill="#ffb830"/>'
              f'<path d="M{cx-r*.98},{cy-r*.3} Q{cx},{cy-r*.45} {cx+r*.98},{cy-r*.3}" stroke="#c98710" stroke-width="{r*.06:.1f}" fill="none"/>'
              f'<circle cx="{cx}" cy="{cy-r*1.16}" r="{r*.08}" fill="#c98710"/>')
        if view != 'back':
            o += f'<path d="M{cx+d*r*.55},{cy-r*.4} Q{cx+d*r*1.35},{cy-r*.5} {cx+d*r*1.55},{cy-r*.28} Q{cx+d*r*1.1},{cy-r*.2} {cx+d*r*.55},{cy-r*.28}Z" fill="#e09a18"/>'
    elif hair == 'bun':
        o += f'<circle cx="{cx}" cy="{cy-r*1.12}" r="{r*.32}" fill="{hair_col}"/>' + head_cap(cx, cy, r, hair_col)
    return o

def head_cap(cx, cy, r, col):
    return f'<path d="M{cx-r*1.0},{cy-r*.2} Q{cx-r},{cy-r*1.08} {cx},{cy-r*1.08} Q{cx+r},{cy-r*1.08} {cx+r*1.0},{cy-r*.2} Q{cx},{cy-r*.7} {cx-r*1.0},{cy-r*.2}Z" fill="{col}"/>'

# ------------------------------------------------------------------ cuerpo
def _arm(sx, sy, ex, ey, hx, hy, col, w=8.5):
    return (f'<path d="M{sx:.1f},{sy:.1f} Q{ex:.1f},{ey:.1f} {hx:.1f},{hy:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
            f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="9.5" fill="{SKIN}"/>')

ARMS = {   # (codo, mano) relativos al hombro, lado derecho del personaje (x+); el izquierdo se refleja
    'down':   ((6, 40), (8, 80)),
    'front':  ((10, 42), (-16, 66)),        # manos juntas al frente
    'hips':   ((30, 34), (12, 64)),
    'point':  ((48, -6), (96, -14)),
    'wave':   ((30, -30), (40, -80)),
    'ear':    ((26, 26), (2, -38)),         # teléfono al oído
    'hold':   ((22, 40), (30, 52)),         # sostiene algo al frente
    'cross':  ((14, 40), (-30, 44)),
    'up':     ((10, -50), (14, -100)),
}

def person3(x=0, y=0, s=1.0, top='#5aa9e6', pants='#3b4a7a', style='hoodie', hair=None, hair_col='#4a2f1f',
            expr='neutral', look=(0, 0), blink=False, view='front', arm_l='down', arm_r='down', phase=None, bob=0.0,
            prop='', dim=0.0, flip=False, shoes='#1a1a22', accent=None):
    """Personaje HUMANO 3.0. style: hoodie | jacket | suit | dress | shirt. view: front | left | right | back."""
    sx = -s if flip else s
    o = [f'<g transform="translate({x:.1f},{y:.1f}) scale({sx},{s})" opacity="{1-dim:.2f}">']
    o.append(f'<ellipse cx="0" cy="2" rx="44" ry="9" fill="#000" opacity=".16"/>')
    o.append(f'<g transform="translate(0,{bob:.1f})">')
    hipy = -150; legc = pants
    # piernas
    if phase is None:
        for lx in (-11, 11):
            o.append(f'<path d="M{lx},{hipy} L{lx*1.05},-6" stroke="{legc}" stroke-width="13" stroke-linecap="round"/>'
                     f'<ellipse cx="{lx*1.1 + (4 if view=="right" else -4 if view=="left" else 0)}" cy="-3" rx="11" ry="6" fill="{shoes}"/>')
    else:
        for k, lx in ((0, -11), (1, 11)):
            a = .38 * math.sin(phase + k * math.pi)
            fx = lx + 150 * math.sin(a); fy = -6 + 10 * max(0, -math.cos(phase + k * math.pi))
            o.append(f'<path d="M{lx},{hipy} L{fx:.1f},{fy:.1f}" stroke="{_shade(legc, .85 if k == 0 else 1)}" stroke-width="13" stroke-linecap="round"/>'
                     f'<ellipse cx="{fx+4:.1f}" cy="{fy+3:.1f}" rx="11" ry="6" fill="{shoes}"/>')
    # torso
    sh_y = -240; top_d = _shade(top, .82)
    if style == 'dress':
        o.append(f'<path d="M-30,{sh_y+4} Q0,{sh_y-6} 30,{sh_y+4} L46,{hipy+18} Q0,{hipy+30} -46,{hipy+18}Z" fill="{top}"/>')
    else:
        o.append(f'<path d="M-33,{sh_y+10} Q-34,{sh_y-2} -20,{sh_y-4} L20,{sh_y-4} Q34,{sh_y-2} 33,{sh_y+10} L31,{hipy+6} Q0,{hipy+12} -31,{hipy+6}Z" fill="{top}"/>')
        o.append(f'<path d="M-31,{hipy-4} Q0,{hipy+4} 31,{hipy-4} L31,{hipy+6} Q0,{hipy+12} -31,{hipy+6}Z" fill="{top_d}"/>')
    if style == 'hoodie':
        o.append(f'<path d="M-24,{sh_y-2} Q0,{sh_y+22} 24,{sh_y-2}" stroke="{top_d}" stroke-width="8" fill="none"/>')
        if view != 'back':
            o.append(f'<path d="M-6,{sh_y+12} l-3,26 M6,{sh_y+12} l3,26" stroke="#ffffff" stroke-width="2.5" opacity=".75" stroke-linecap="round"/>'
                     f'<path d="M-18,{hipy-34} H18 L14,{hipy-12} H-14Z" fill="{top_d}" opacity=".7"/>')
        else:
            o.append(f'<path d="M-22,{sh_y-4} Q0,{sh_y+40} 22,{sh_y-4}" fill="{top_d}"/>')
    elif style == 'jacket':
        o.append(f'<path d="M-8,{sh_y-2} L8,{sh_y-2} L6,{hipy+8} L-6,{hipy+8}Z" fill="{accent or "#ffffff"}"/>'
                 f'<path d="M-8,{sh_y-2} L-16,{sh_y+30} M8,{sh_y-2} L16,{sh_y+30}" stroke="{top_d}" stroke-width="5"/>')
    elif style == 'suit':
        o.append(f'<path d="M-10,{sh_y-2} L0,{sh_y+30} L10,{sh_y-2}Z" fill="#f5f2ff"/>'
                 f'<path d="M-3,{sh_y+2} L3,{sh_y+2} L5,{sh_y+40} L0,{sh_y+48} L-5,{sh_y+40}Z" fill="{accent or "#ff2d95"}"/>'
                 f'<path d="M-10,{sh_y-2} L-20,{sh_y+40} M10,{sh_y-2} L20,{sh_y+40}" stroke="{top_d}" stroke-width="4"/>')
    elif style == 'shirt':
        o.append(f'<path d="M-10,{sh_y-3} L0,{sh_y+10} L10,{sh_y-3}" stroke="{top_d}" stroke-width="4" fill="none"/>')
    if prop and arm_l in ('hold', 'front') and arm_r in ('hold', 'front'):
        o.append(prop)
    # brazos
    sly, srx = sh_y + 8, 30
    for side, kind in ((-1, arm_l), (1, arm_r)):
        (ex, ey), (hx, hy) = ARMS[kind]
        if phase is not None and kind == 'down':
            a = .35 * math.sin(phase + (0 if side > 0 else math.pi))
            hx, hy = 10 + 70 * math.sin(a), 78; ex, ey = 6 + 35 * math.sin(a), 40
        o.append(_arm(side * srx, sly, side * (srx + ex), sly + ey, side * (srx + hx), sly + hy, top if style != 'dress' else '#0c0a12'))
    if prop and not (arm_l in ('hold', 'front') and arm_r in ('hold', 'front')):
        o.append(prop)
    # cuello y cabeza
    o.append(f'<rect x="-6" y="{sh_y-16}" width="12" height="16" fill="{SKIN}"/>')
    o.append(head(0, sh_y - 52, 50, expr, look, blink, view, hair, hair_col))
    o.append('</g></g>')
    return ''.join(o)

def bust3(cx, cy, r, top='#5aa9e6', style='hoodie', hair=None, hair_col='#4a2f1f', expr='neutral', look=(0, 0), blink=False, view='front'):
    """Primer plano (hombros + cabeza) para cortes cercanos."""
    td = _shade(top, .82)
    o = (f'<path d="M{cx-r*1.35},{cy+r*2.6} Q{cx-r*1.4},{cy+r*1.25} {cx-r*.6},{cy+r*1.08} L{cx+r*.6},{cy+r*1.08} '
         f'Q{cx+r*1.4},{cy+r*1.25} {cx+r*1.35},{cy+r*2.6}Z" fill="{top}"/>')
    if style == 'hoodie':
        o += f'<path d="M{cx-r*.75},{cy+r*1.1} Q{cx},{cy+r*1.75} {cx+r*.75},{cy+r*1.1}" stroke="{td}" stroke-width="{r*.14:.1f}" fill="none"/>'
        o += f'<path d="M{cx-r*.18},{cy+r*1.35} l-{r*.05},{r*.6} M{cx+r*.18},{cy+r*1.35} l{r*.05},{r*.6}" stroke="#fff" stroke-width="{r*.05:.1f}" opacity=".7" stroke-linecap="round"/>'
    elif style == 'suit':
        o += f'<path d="M{cx-r*.3},{cy+r*1.08} L{cx},{cy+r*1.7} L{cx+r*.3},{cy+r*1.08}Z" fill="#f5f2ff"/><path d="M{cx-r*.08},{cy+r*1.15} h{r*.16} l{r*.05},{r*.9} l-{r*.13},{r*.2} l-{r*.13},-{r*.2}Z" fill="#ff2d95"/>'
    o += f'<rect x="{cx-r*.16}" y="{cy+r*.85}" width="{r*.32}" height="{r*.3}" fill="{SKIN}"/>'
    o += head(cx, cy, r, expr, look, blink, view, hair, hair_col)
    return o

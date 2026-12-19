# Escenas "llenas" y motion graphics extra — Ya Les Tocó v2 (pedido del usuario: nada vacío, todo brandeado).
import math, numpy as np, cv2
from engine import *
from scenes import bgplate, plate_tex, L, ov_text, ov_sticker, ov_lower, ov_hud, _rollnum, real_slot, KIND_ES
from iconos import ICO, sticker
import mg

def TAG(txt, x, y, t_in=.6, rot=-5, bg='#FFCB2E', col='#141414', size=44, world=True):
    """Etiqueta de papel (cinta) con texto, en coordenadas 1920x1080."""
    sc = 1.1 if world else 1.0
    t = text_tile(txt, 'pm', int(size * sc), col)
    h, w = t.shape[:2]; pad = int(18 * sc)
    card = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.uint8)
    cv2.rectangle(card, (0, 0), (card.shape[1] - 1, card.shape[0] - 1), tuple(hexrgb(bg)[::-1]) + (255,), -1)
    blend(card, t, pad, pad)
    tape = np.zeros((int(26 * sc), int(90 * sc), 4), np.uint8); tape[...] = (225, 235, 245, 150)
    full = np.zeros((card.shape[0] + int(30 * sc), card.shape[1] + 14, 4), np.uint8)
    full[int(24 * sc) + 10:int(24 * sc) + 10 + card.shape[0], 10:10 + card.shape[1], 3] = 70
    full[..., 3] = cv2.GaussianBlur(full[..., 3], (0, 0), 5)
    blend(full, card, 0, int(16 * sc)); blend(full, tape, full.shape[1] / 2 - tape.shape[1] / 2, 0)
    M = cv2.getRotationMatrix2D((full.shape[1] / 2, full.shape[0] / 2), -rot, 1.0)
    big = int(max(full.shape[:2]) * 1.25)
    M[0, 2] += (big - full.shape[1]) / 2; M[1, 2] += (big - full.shape[0]) / 2
    r = cv2.warpAffine(full, M, (big, big), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    return Layer({'img': r, 'x': x * sc - big / 2, 'y': y * sc - big / 2}, t_in, 'pop', .35, world=world)

# posiciones libres por tipo de plano (coordenadas de pantalla 1920x1080)
SPOTS = {'scene': [(250, 250), (1680, 300), (1700, 760)], 'closeup': [(1640, 260), (300, 820), (1650, 800)],
         'datacard': [(300, 430), (1620, 640), (300, 800)], 'paper': [(260, 300), (1660, 830), (300, 840)],
         'film': [(300, 300), (1620, 820), (1640, 300)], 'map': [(1700, 820), (230, 860), (1720, 260)],
         'mascot': [(330, 330), (1590, 360), (1600, 820)], 'title': [(230, 250), (1690, 840), (1690, 250)],
         'cards': [(960, 640), (960, 900)], 'chart': [(1720, 150)], 'board': [(270, 300), (1650, 300), (1650, 820)]}
def deco(sh, icons=(), tags=(), kind=None, t0=.35, dt=.28, size=170):
    """Llena un plano: íconos tipo sticker que entran escalonados y flotan + etiquetas."""
    kind = kind or getattr(sh, 'kind', 'scene')
    kind = {'stage_cards': 'cards', 'usmap': 'map', 'mexmap': 'map', 'worldmap': 'map', 'title_card': 'title', 'bars': 'chart', 'linechart': 'chart', 'mascot_scene': 'mascot', 'ticket': 'board', 'donut': 'datacard', 'neon': 'chart'}.get(kind, kind)
    spots = SPOTS.get(kind, SPOTS['scene'])
    for i, ic in enumerate(icons):
        if isinstance(ic, tuple): name, x, y = ic[:3]; sz = ic[3] if len(ic) > 3 else size
        else: (x, y), name, sz = spots[i % len(spots)], ic, size
        if kind == 'title':   # encima del oscurecido del título
            sh.late = getattr(sh, 'late', []) + [ICO(name, x, y, sz, t0 + i * dt, rot=(-8, 7, -4, 9)[i % 4], world=False)]
        else: sh.layers.append(ICO(name, x, y, sz, t0 + i * dt, rot=(-8, 7, -4, 9)[i % 4]))
    for j, tg in enumerate(tags):
        txt, x, y = tg[:3]
        sh.layers.append(TAG(txt, x, y, t0 + (len(icons) + j) * dt, rot=(-5, 4, -3)[j % 3], bg=tg[3] if len(tg) > 3 else '#FFCB2E'))
    return sh

# ---------------------------------------------------------------- escena: ticket que se imprime
def ticket(t0, t1, lines, total, total_lbl='TOTAL', title='TICKET', bg='grid', stamp=None, circle=True, icons=(), flash=False, name=''):
    """lines: [(concepto, precio)] ; el ticket sale de una impresora y cada línea aparece en orden."""
    plate = bgplate(bg) if bg != 'papel' else plate_tex('papel')
    H_ = 250 + 70 * len(lines) + 170
    body = [f'<rect x="0" y="0" width="620" height="{H_}" fill="#fbf3e4"/>',
            f'<text x="310" y="90" text-anchor="middle" font-family="YLT Display" font-size="64" fill="#141414">{title}</text>',
            f'<path d="M40 130 H580" stroke="#141414" stroke-width="3" stroke-dasharray="10 8"/>']
    for i, (c_, p_) in enumerate(lines):
        y = 200 + 70 * i
        body += [f'<text x="50" y="{y}" font-family="IBM Plex Mono" font-weight="600" font-size="36" fill="#141414">{c_}</text>',
                 f'<text x="570" y="{y}" text-anchor="end" font-family="IBM Plex Mono" font-weight="600" font-size="36" fill="#141414">{p_}</text>']
    yt = 200 + 70 * len(lines) + 20
    body += [f'<path d="M40 {yt - 30} H580" stroke="#141414" stroke-width="3" stroke-dasharray="10 8"/>',
             f'<text x="50" y="{yt + 50}" font-family="IBM Plex Mono" font-weight="700" font-size="44" fill="#C4142A">{total_lbl}</text>',
             f'<text x="570" y="{yt + 60}" text-anchor="end" font-family="YLT Display" font-size="{96 if len(total_lbl) + len(total) <= 12 else 72}" fill="#C4142A">{total}</text>']
    zz = ''.join(f'L{x} {H_ + (14 if (x // 20) % 2 else 0)} ' for x in range(620, -1, -20))
    svg = f'<g transform="translate(650,170)"><path d="M0 0 H620 V{H_} {zz} Z" fill="#fbf3e4" stroke="#d8c8b0" stroke-width="2"/>{"".join(body[1:])}</g>'
    tk = svg_layer(svg)
    # impresora
    pr = svg_layer('<g><rect x="600" y="70" width="720" height="130" rx="26" fill="#2a1418" stroke="#ff3448" stroke-width="5"/><rect x="640" y="160" width="640" height="18" rx="6" fill="#0a0406"/>'
                   '<circle cx="1270" cy="112" r="12" fill="#27D36A"/><text x="700" y="128" font-family="IBM Plex Mono" font-weight="700" font-size="30" fill="#ffb3ba">CAJA 01</text></g>')
    n = len(lines)
    class _Print:
        world = True
        def draw(self, img, lt, dur):
            p = min(1, max(0, (lt - .2) / (0.45 + .32 * n)))
            hh = int(tk['img'].shape[0] * ease(p) ) if p < 1 else tk['img'].shape[0]
            if hh > 2:
                part = tk['img'][-hh:] if False else tk['img'][:hh]
                yoff = tk['y'] + (tk['img'].shape[0] - hh) * 0  # el papel crece hacia abajo desde la ranura
                blend(img, part, tk['x'], tk['y'])
            blend(img, pr['img'], pr['x'], pr['y'])
    lays = [_Print()]
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.1, (.5, .42), (.5, .58)), flash=flash, name=name)
    tt = .2 + .45 + .32 * n
    if circle: sh.layers.append(mg.HandCircle(1150, 170 + yt + 25, 200, 80, t_in=tt + .1, seed=n))
    if stamp: sh.layers.append(L(f'<g transform="rotate(-12 480 620)"><rect x="250" y="540" width="460" height="150" rx="14" fill="none" stroke="#ff3448" stroke-width="12"/><text x="480" y="645" text-anchor="middle" font-family="YLT Display" font-size="104" fill="#ff3448">{stamp}</text></g>', tt + .45, 'stamp', .3))
    sh.kind = 'ticket'
    return deco(sh, icons, kind='board') if icons else sh
KIND_ES['ticket'] = 'Animación: ticket que se imprime'

# ---------------------------------------------------------------- escena: círculo vicioso
def cycle(t0, t1, steps, center='', bg='stage', flash=False, name=''):
    plate = bgplate(bg)
    cx, cy, r = 960, 560, 330; n = len(steps)
    tiles = [text_tile(s_, 'anton', 50, '#fff1e0', 2, glow=3, glowcol='#8a0c1c') for s_ in steps]
    ct = text_tile(center, 'anton', 74, '#ff3448', 2, glow=6, glowcol='#6a0a16') if center else None
    per = max(.45, min(.8, (t1 - t0 - 1.2) / n))
    class _Cyc:
        world = True
        def draw(self, img, lt, dur):
            for i in range(n):
                a0 = -math.pi / 2 + 2 * math.pi * i / n
                ti = .3 + per * i
                if lt < ti: break
                p = min(1, (lt - ti) / per)
                # arco hacia el siguiente paso
                a1 = a0 + (2 * math.pi / n) * ease(p) * .78 + .2
                pts = [((cx + r * math.cos(a)) * 1.1 * 16, (cy + r * math.sin(a)) * 1.1 * 16) for a in np.linspace(a0 + .2, a1, 40)]
                cv2.polylines(img, [np.int32(pts)], False, (72, 52, 255), 12, cv2.LINE_AA, shift=4)
                # nodo + texto
                x, y = cx + r * math.cos(a0), cy + r * math.sin(a0)
                s = .6 + .4 * eob(min(1, (lt - ti) / .35))
                cv2.circle(img, (int(x * 1.1 * 16), int(y * 1.1 * 16)), int(26 * s * 16), (46, 203, 255), -1, cv2.LINE_AA, shift=4)
                t = tiles[i]; tx = x * 1.1 + (40 if math.cos(a0) > .2 else -40 - t.shape[1] if math.cos(a0) < -.2 else -t.shape[1] / 2)
                ty = y * 1.1 + (-t.shape[0] - 40 if math.sin(a0) < -.5 else 30 if math.sin(a0) > .5 else -t.shape[0] / 2)
                blend(img, t, tx, ty, min(1, (lt - ti) / .25))
            if ct is not None and lt > .3 + per * n:
                focus_draw(img, ct, cx * 1.1 - ct.shape[1] / 2, cy * 1.1 - ct.shape[0] / 2, (lt - .3 - per * n) / .5)
    sh = Shot(t0, t1, plate, [_Cyc()], cam=(1.0, 1.06, (.5, .5), (.5, .5)), flash=flash, name=name)
    sh.kind = 'cycle'; return sh
KIND_ES['cycle'] = 'Animación: diagrama circular'

# ---------------------------------------------------------------- escena: dona de porcentaje
def donut(t0, t1, pct, label='', kicker='', source='', col=(72, 52, 255), bg='grid', icons=(), flash=False, name='', big=None):
    plate = bgplate(bg)
    cx, cy, r = 960, 520, 250
    big = big or f'{pct} %'
    lays = []
    class _Don:
        world = True
        def draw(self, img, lt, dur):
            p = ease(min(1, max(0, (lt - .3) / 1.1)))
            C = (int(cx * 1.1), int(cy * 1.1)); R_ = int(r * 1.1)
            cv2.ellipse(img, C, (R_, R_), -90, 0, 360, (40, 22, 30), 60, cv2.LINE_AA)
            if p > 0: cv2.ellipse(img, C, (R_, R_), -90, 0, 360 * pct / 100 * p, col, 60, cv2.LINE_AA)
    lays.append(_Don())
    lays.append(_rollnum(big, 960, 575, 160, '#fff1e0', .3, 1.1))
    if kicker: lays.append(L(f'<text x="960" y="150" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="34" letter-spacing="6" fill="#ffb3ba">{kicker}</text>', .1, 'fade'))
    lays.append(L(f'<text x="960" y="905" text-anchor="middle" font-family="YLT Display" font-size="70" fill="#fff1e0">{label}</text>', .9, 'focus', .6))
    if source: lays.append(L(f'<text x="960" y="975" text-anchor="middle" font-family="IBM Plex Mono" font-size="24" letter-spacing="2" fill="#ffcb2e">{source}</text>', 1.2, 'fade'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .5)), flash=flash, name=name)
    sh.kind = 'donut'
    return deco(sh, icons, kind='datacard') if icons else sh
KIND_ES['donut'] = 'Animación: gráfica de dona'

# ---------------------------------------------------------------- material real con overlays ricos (todo en un solo archivo)
LAYOUTS = ['A', 'B', 'C', 'D']
_li = [0]
def real_rich(t0, t1, num, fname, desc, text=None, icon=None, lo=None, ct=None, st=None, co=None, sub=None, com=None, layout=None):
    """Toma real a pantalla completa (sin recuadros que tapar). Encima: texto + ícono + etiqueta, con 4 composiciones que rotan."""
    # determinista por número de espacio (igual en el render por partes y en la pista de overlays)
    lay = layout or (LAYOUTS[(int(num) - 1) % 4] if str(num).isdigit() else LAYOUTS[_li[0] % 4]); _li[0] += 1
    ov = []
    if ct: ov.append(ov_hud(counter=(ct[0], ct[1], .25, 170)))
    if text:
        y = {'A': 540, 'B': 470, 'C': 640, 'D': 560}[lay]
        sz = int(min(200, 1500 / (max(1, len(text)) * .5)))
        ov.append(ov_text(text, y, sz, t_in=.15))
    if lo: ov.append(ov_lower(lo[0], lo[1], .25))
    if icon:
        pos = {'A': (1640, 260), 'B': (290, 300), 'C': (1650, 830), 'D': (1650, 850)}[lay]
        if lo and pos[1] > 700: pos = (1650, 300)
        ov.append(ICO(icon, pos[0], pos[1], 190, .45, rot=(-8, 6)[int(num) % 2] if str(num).isdigit() else -6, anim='pop', world=False))
    if st:
        pos = {'A': (360, 230), 'B': (1500, 260), 'C': (380, 250), 'D': (360, 860)}[lay]
        if lo and pos[1] > 700: pos = (420, 250)
        ov.append(TAG(st, pos[0], pos[1], .7, world=False, size=46))
    if co: ov.append(ov_hud(corner=(co, .2)))
    if sub is not None:
        from scenes import btn_layer; ov.append(btn_layer('sub', sub))
    if com is not None:
        from scenes import btn_layer; ov.append(btn_layer('com', com))
    return real_slot(t0, t1, num, fname, desc, ov)


# ---------------------------------------------------------------- escena: lista tachada (referencia Prime)
def strike_list(t0, t1, title, items, answer, kicker='', flash=False, name=''):
    """Pregunta + opciones que aparecen y se tachan una por una + respuesta final resaltada (papel)."""
    plate = plate_tex('papel')
    n = len(items); per = max(.45, min(.8, (t1 - t0 - 1.6) / (n + 1)))
    tt = text_tile(title, 'anton', 112, '#141414')
    its = [text_tile(s_, 'anton', 88, '#5a4a4e') for s_ in items]
    an = text_tile(answer, 'anton', 96 if len(answer) < 22 else 78, '#C4142A')
    kt = text_tile(kicker, 'mono', 30, '#C4142A', 4) if kicker else None
    class _SL:
        world = True
        def draw(self, img, lt, dur):
            S = 1.1
            if kt is not None: blend(img, kt, 960 * S - kt.shape[1] / 2, 150 * S, min(1, lt / .3))
            focus_draw(img, tt, 960 * S - tt.shape[1] / 2, 200 * S, lt / .5, underline=False)
            y = 400 * S
            for i, t in enumerate(its):
                ti = .4 + per * i
                if lt < ti: break
                blend(img, t, 960 * S - t.shape[1] / 2, y, min(1, (lt - ti) / .2))
                ps = min(1, max(0, (lt - ti - per * .55) / .2))
                if ps > 0:
                    x0 = 960 * S - t.shape[1] / 2 - 14; x1 = x0 + (t.shape[1] + 28) * ease(ps); yc = y + t.shape[0] * .55
                    cv2.line(img, (int(x0 * 16), int(yc * 16)), (int(x1 * 16), int((yc - 4) * 16)), (42, 20, 196), 9, cv2.LINE_AA, shift=4)
                y += t.shape[0] + 44
            ta = .4 + per * n
            if lt > ta: focus_draw(img, an, 960 * S - an.shape[1] / 2, y + 30, (lt - ta) / .5)
    sh = Shot(t0, t1, plate, [_SL()], cam=(1.0, 1.05, (.5, .45), (.5, .55)), flash=flash, name=name)
    sh.kind = 'strike_list'; sh.strike = (n, per); return sh
KIND_ES['strike_list'] = 'Animación: lista tachada'

# ---------------------------------------------------------------- pasada de marca (aplicar en todos los videos)
CHIP_KW = [('precio', 'PRECIOS'), ('precios', 'PRECIOS'), ('clientes', 'CLIENTES'), ('ventas', 'VENTAS'), ('acciones', 'ACCIONES'),
           ('franquiciatarios', 'FRANQUICIAS'), ('renta', 'BIENES RAÍCES'), ('mexico', 'MÉXICO'), ('unidos', 'EE. UU.'), ('ticket', 'EL TICKET'),
           ('menu', 'MENÚ'), ('director', 'DIRECCIÓN'), ('demanda', 'DEMANDA'), ('inteligencia', 'IA'), ('computadora', 'IA'),
           ('familia', 'FAMILIAS'), ('pandemia', 'PANDEMIA'), ('inflacion', 'INFLACIÓN'), ('ganancia', 'GANANCIAS'), ('dueño', 'EL DUEÑO'),
           ('pizza', 'PIZZA'), ('hamburguesa', 'PRODUCTO'), ('marca', 'LA MARCA'), ('restaurantes', 'RESTAURANTES'), ('karma', 'KARMA')]
def brand_pass(shots, words_fn):
    """Marco de marca en tomas reales + etiqueta de sección (chip) según lo que se dice en cada plano."""
    import mg as _mg
    last = None; k = 0
    for sh in shots:
        real = getattr(sh, 'real', None); kind = getattr(sh, 'kind', '')
        if real: sh.screen.insert(0, _mg.RealFrame())
        if kind in ('title_card', 'closeup', 'strike_list'): continue
        ws = words_fn(sh.t0, sh.t1); lab = None
        for kw, l in CHIP_KW:
            if kw in ws: lab = l; break
        if lab and lab != last:
            sh.screen.append(_mg.Chip(lab, 'l', .15, k)); k += 1; last = lab

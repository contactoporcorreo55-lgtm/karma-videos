# Kit de motion graphics Bem Feito (paleta verde): héroe con número/palabra, producto bajo reflector, sello sobre ícono,
# barras isométricas con callout circulado, secuencias de íconos, pulsos y rutas en mapas, cuenta regresiva.
from scenes_dor import *
import scenes as SC
import scenes_dor as SD

MENTA_ = '#3DFFB0'; LIMA_ = '#E6FF3C'; AMAR_ = '#FFD23F'; CORAL_ = '#FF4F5E'; VIOL_ = '#8B5CF6'; TURQ_ = '#14B8A6'
def bgr(hx): r, g, b = hexrgb(hx); return (b, g, r)

IC2 = {
 'bank': '<path d="M30 110 L140 40 L250 110 Z"/><path d="M40 120 H240 M60 130 V220 M110 130 V220 M170 130 V220 M220 130 V220 M30 230 H250 M20 255 H260"/>',
 'cart': '<path d="M20 50 H60 L95 190 H225 L255 90 H80"/><circle cx="110" cy="230" r="18"/><circle cx="210" cy="230" r="18"/>',
 'clock': '<circle cx="140" cy="140" r="110"/><path d="M140 70 V140 L190 170"/>',
 'money': '<path d="M100 60 L180 60 L160 95 Q250 140 230 215 Q215 260 140 260 Q65 260 50 215 Q30 140 120 95 Z"/><text x="140" y="215" text-anchor="middle" font-family="Anton" font-size="90" stroke="none" fill="currentColor">R$</text>',
 'factory': '<path d="M20 250 V130 L90 170 V130 L160 170 V130 L230 170 V60 H260 V250 Z"/><path d="M60 210 H100 M140 210 H180 M210 210 H240"/>',
 'magnifier': '<circle cx="115" cy="115" r="80"/><path d="M175 175 L255 255"/>',
 'doc': '<path d="M60 20 H180 L230 70 V260 H60 Z M180 20 V70 H230"/><path d="M95 120 H195 M95 160 H195 M95 200 H160"/>',
 'chart': '<path d="M30 250 H260 M30 250 V30"/><path d="M50 210 L110 150 L160 180 L240 70"/><path d="M200 70 H240 V110"/>',
 'chip': '<path d="M140 30 L255 240 H25 Z"/><circle cx="120" cy="170" r="10"/><circle cx="165" cy="200" r="8"/><circle cx="145" cy="120" r="8"/>',
 'bag': '<path d="M60 30 H220 Q240 140 220 250 H60 Q40 140 60 30 Z"/><path d="M60 80 H220"/><path d="M140 120 L180 200 H100 Z"/>',
 'pen': '<rect x="110" y="20" width="60" height="200" rx="18"/><path d="M110 90 H170 M125 220 V260 H155 V220"/>',
 'store': '<path d="M30 100 L60 40 H220 L250 100 Z M40 100 V250 H240 V100"/><rect x="110" y="170" width="60" height="80"/>',
 'globe': '<circle cx="140" cy="140" r="110"/><path d="M30 140 H250 M140 30 Q70 140 140 250 Q210 140 140 30"/>',
 'warn': '<path d="M140 30 L260 240 H20 Z"/><path d="M140 100 V170 M140 200 V205"/>',
 'people': '<circle cx="95" cy="90" r="35"/><circle cx="190" cy="90" r="35"/><path d="M30 240 Q30 150 95 150 Q160 150 160 240 M130 240 Q130 150 190 150 Q255 150 255 240"/>',
 'cut': '<circle cx="70" cy="210" r="35"/><circle cx="210" cy="210" r="35"/><path d="M95 185 L210 40 M185 185 L70 40"/>',
 'down': '<path d="M140 30 V240 M60 160 L140 240 L220 160"/>',
 'up': '<path d="M140 250 V40 M60 120 L140 40 L220 120"/>',
 'tag': '<path d="M30 130 L130 30 H250 V150 L150 250 Z"/><circle cx="200" cy="80" r="18"/>',
 'scale': ICONS['scale'], 'law': ICONS['law'], 'box': ICONS['box'],
 'fire': '<path d="M140 250 Q50 230 70 150 Q90 90 140 30 Q140 100 180 120 Q200 80 190 60 Q260 140 220 210 Q195 250 140 250 Z"/>',
 'phone': '<rect x="80" y="20" width="120" height="240" rx="18"/><path d="M125 230 H155"/>',
 'handshake': '<path d="M20 130 L80 80 L140 110 L200 80 L260 130 M80 80 L60 60 M200 80 L220 60 M100 150 L130 180 M130 140 L165 175 M160 130 L190 160"/>',
}
def icon(name, x, y, s=1.0, col=MENTA_, sw=10, glow=True):
    body = IC2.get(name, IC2['warn']).replace('currentColor', col)
    return (f'<g transform="translate({x - 140 * s},{y - 140 * s}) scale({s})" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round" color="{col}" {"filter=\"url(#glow)\"" if glow else ""}>{body}</g>')
def sparkle(x, y, r=150, col=AMAR_, n=12):
    return ''.join(f'<path d="M{x},{y} L{x + r * math.cos(k * 6.283 / n):.0f},{y + r * math.sin(k * 6.283 / n):.0f}" stroke="{col}" stroke-width="5" opacity=".55" stroke-linecap="round"/>' for k in range(n))

def auto_icon(txt):
    t = txt.upper()
    for keys, ic in ((('MES', 'ANO', 'DIA'), 'clock'), (('R$', 'US$', 'LUCRO', 'BI', 'RECEITA', 'META'), 'money'), (('PREÇO', 'PRECO', '%', 'DESCONTO'), 'tag'),
                     (('TRIMESTRE', 'VOLUME', 'CRESC'), 'chart'), (('PRODUTO', 'PACOTE', 'SALGADINHO'), 'bag'), (('VEZES', 'COMPRAS', 'CARRINHO', 'CAIXA'), 'cart'),
                     (('FÁBRICA', 'FABRICA'), 'factory'), (('CANETA', 'REMÉDIO', 'ANVISA'), 'pen'), (('SUPERMERCADO', 'PRATELEIRA', 'MERCADO'), 'store'),
                     (('MARCA',), 'store'), (('DECIS', 'ACORDO'), 'handshake'), (('COMBUST', 'ALUMÍN', 'MATÉRIA', 'MILHO', 'ÓLEO'), 'fire')):
        if any(k in t for k in keys): return ic
    return 'chip'

# ---------- Fn: elementos animados desenhados por quadro ----------
def fn_underline(x0, x1, y, col=AMAR_, t_in=.5, dur=.45, th=8):
    c = bgr(col)
    def f(img, lt, d):
        p = ease((lt - t_in) / dur)
        if p <= 0: return
        xa, xb = x0 * 1.1, lerp(x0, x1, p) * 1.1
        cv2.line(img, (int(xa), int(y * 1.1)), (int(xb), int(y * 1.1)), c, th, cv2.LINE_AA)
        cv2.line(img, (int(xa), int(y * 1.1 + 16)), (int(lerp(x0, x1, ease((lt - t_in - .15) / dur)) * 1.1), int(y * 1.1 + 16)), c, max(2, th // 3), cv2.LINE_AA)
    return Fn(f)
def fn_pulse(x, y, col=LIMA_, t_in=.4, period=1.2, rmax=140):
    c = bgr(col)
    def f(img, lt, d):
        if lt < t_in: return
        for k in range(3):
            q = ((lt - t_in) / period + k / 3) % 1.0
            r = int(10 + rmax * q); a = (1 - q) ** 1.5
            x0, y0 = int(x * 1.1), int(y * 1.1); R_ = r + 4
            y1, y2, x1, x2 = max(0, y0 - R_), min(img.shape[0], y0 + R_), max(0, x0 - R_), min(img.shape[1], x0 + R_)
            roi = img[y1:y2, x1:x2]; ov = roi.copy()
            cv2.circle(ov, (x0 - x1, y0 - y1), r, c, 4, cv2.LINE_AA)
            cv2.addWeighted(ov, a, roi, 1 - a, 0, dst=roi)
    return Fn(f)
def fn_dash(pts, col=CORAL_, t_in=.6, dur=1.0, th=5, arrow=True):
    c = bgr(col); P_ = [(x * 1.1, y * 1.1) for x, y in pts]
    segs = []; tot = 0
    for a, b in zip(P_, P_[1:]):
        l = math.hypot(b[0] - a[0], b[1] - a[1]); segs.append((a, b, l)); tot += l
    def f(img, lt, d):
        p = ease((lt - t_in) / dur)
        if p <= 0: return
        lim = tot * p; acc = 0; last = None
        for a, b, l in segs:
            n = int(l // 26) + 1
            for i in range(n):
                s0 = acc + i * 26
                if s0 > lim: break
                s1 = min(s0 + 15, lim, acc + l)
                q0, q1 = (s0 - acc) / l, (s1 - acc) / l
                A = (a[0] + (b[0] - a[0]) * q0, a[1] + (b[1] - a[1]) * q0); B = (a[0] + (b[0] - a[0]) * q1, a[1] + (b[1] - a[1]) * q1)
                cv2.line(img, (int(A[0]), int(A[1])), (int(B[0]), int(B[1])), c, th, cv2.LINE_AA); last = (A, B, a, b)
            acc += l
            if acc > lim: break
        if arrow and p > .98 and last:
            a, b = last[2], last[3]; ang = math.atan2(b[1] - a[1], b[0] - a[0])
            tip = b
            for s in (2.6, -2.6):
                cv2.line(img, (int(tip[0]), int(tip[1])), (int(tip[0] - 26 * math.cos(ang + s / 3)), int(tip[1] - 26 * math.sin(ang + s / 3))), c, th, cv2.LINE_AA)
            cv2.circle(img, (int(tip[0]), int(tip[1])), 12, c, -1, cv2.LINE_AA)
    return Fn(f)
def fn_circle(cx, cy, rx, ry, col=CORAL_, t_in=.8, dur=.55, th=6, screen=False):
    c = bgr(col); k = 1.0 if screen else 1.1
    def f(img, lt, d):
        p = ease((lt - t_in) / dur)
        if p <= 0: return
        cv2.ellipse(img, (int(cx * k), int(cy * k)), (int(rx * k), int(ry * k)), -8, -100, -100 + 380 * p, c, th, cv2.LINE_AA)
    return Fn(f, world=not screen)
def fn_spot(x, top=0, col=(170, 255, 200), w=420, t_in=0):
    """cone de luz com leve oscilação"""
    def f(img, lt, d):
        a = ease((lt - t_in) / .5) * (.16 + .03 * math.sin(lt * 3))
        ov = img.copy(); X = x * 1.1
        sw = math.sin(lt * .8) * 30
        pts = np.int32([[X - 40, top], [X + 40, top], [X + w / 2 + sw, 1188], [X - w / 2 + sw, 1188]])
        cv2.fillPoly(ov, [pts], col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, img, 1 - a, 0, dst=img)
    return Fn(f)

# ---------- composições ----------
def glowtxt(x, y, txt, size=230, col=AMAR_, anchor='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Anton" font-size="{size}" fill="{col}" filter="url(#glow2)" opacity=".75">{txt}</text>'
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Anton" font-size="{size}" fill="#fffbe8" stroke="{col}" stroke-width="4">{txt}</text>')

def hero(t0, t1, big, cap='', ic='auto', col=AMAR_, bg='filme', kicker='', flash=False, size=None):
    """número/palavra gigante com brilho, sublinhado que se desenha, legenda que sobe e ícone com explosão de raios"""
    plate = plate_tex(bg, dark=.6 if bg == 'mapa' else 1.0)
    size = size or (300 if len(big) <= 6 else 230 if len(big) <= 10 else 170)
    w = len(big) * size * .48
    lays = [L(glowtxt(960, 600, big, size, col), .1, 'stamp', .4), fn_underline(960 - w / 2, 960 + w / 2, 650, col, .45)]
    if cap: lays.append(L(f'<text x="960" y="745" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="44" letter-spacing="8" fill="#effff7">{cap}</text>', .65, 'up', .45))
    if kicker: lays.append(L(f'<text x="960" y="300" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="34" letter-spacing="10" fill="{MENTA_}">{kicker}</text>', .2, 'up'))
    if ic:
        name = auto_icon(big + ' ' + cap + ' ' + kicker) if ic == 'auto' else ic
        lays.append(L(sparkle(1640, 860, 170, col), .8, 'pop', .4))
        lays.append(L(icon(name, 1640, 860, .75, col), .85, 'pop', .4))
    sh = Shot(t0, t1, plate, lays, cam=(1.02, 1.1, (.5, .5), (.5, .52)), flash=flash); sh.kind = 'datacard'; sh.nosplit = (t1 - t0) < 6; return sh

def doritos_bag_svg(x, y, s=1.0, alpha=1.0, label='DORITOS'):
    zz = ''.join(f'L{-140 + i * 28},{-200 + (10 if i % 2 else 0)} ' for i in range(11))
    zb = ''.join(f'L{140 - i * 28},{200 - (10 if i % 2 else 0)} ' for i in range(11))
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{alpha}"><path d="M-140,-200 {zz} L140,-200 Q160,0 140,200 {zb} L-140,200 Q-160,0 -140,-200z" fill="#d93a26" stroke="#ff8a6a" stroke-width="5"/>'
            f'<path d="M-140,-120 L140,-160 L140,-90 L-140,-50z" fill="#111" opacity=".85"/>'
            f'<text x="0" y="-88" text-anchor="middle" font-family="Anton" font-size="62" fill="#fff" transform="rotate(-8)">{label}</text>'
            f'<path d="M0,-10 L90,150 L-90,150z" fill="#f0a23a" stroke="#ffd27a" stroke-width="5"/><circle cx="-20" cy="90" r="9" fill="#c26a1c"/><circle cx="25" cy="120" r="8" fill="#c26a1c"/><circle cx="5" cy="50" r="7" fill="#c26a1c"/></g>')

def product_spot(t0, t1, title, sub='', mode='normal', label='DORITOS', tcol=AMAR_):
    plate = bgplate('stage') if 'stage' in BGS else plate_tex('filme')
    lays = [fn_spot(960, 0), L(sparkle(960, 560, 330, AMAR_, 18), .3, 'pop', .5)]
    if mode == 'shrink':
        tile = svg_layer(doritos_bag_svg(960, 560, 1.3, 1.0, label))
        def f(img, lt, d):
            s = 1 - .14 * ease((lt - .9) / .9)
            im = tile['img']; h, w = im.shape[:2]
            im2 = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
            blend(img, im2, tile['x'] + w / 2 - im2.shape[1] / 2, tile['y'] + h - im2.shape[0], ease(lt / .3))
        lays.append(Fn(f))
        lays.append(L(f'<g transform="translate(1340,380)"><rect x="-120" y="-60" width="240" height="120" rx="14" fill="{CORAL_}"/><text y="30" text-anchor="middle" font-family="Anton" font-size="80" fill="#fff">−14 g</text></g>', 1.6, 'stamp'))
    elif mode == 'air':
        tile = svg_layer(doritos_bag_svg(960, 560, 1.3, 1.0, label))
        def f(img, lt, d):
            sx = 1 + .12 * ease((lt - .6) / 1.0) + .01 * math.sin(lt * 6); sy = 1 - .03 * ease((lt - .6) / 1.0)
            im = tile['img']; h, w = im.shape[:2]
            im2 = cv2.resize(im, (int(w * sx), int(h * sy)), interpolation=cv2.INTER_LINEAR)
            blend(img, im2, tile['x'] + w / 2 - im2.shape[1] / 2, tile['y'] + h / 2 - im2.shape[0] / 2, ease(lt / .3))
        lays.append(Fn(f))
        lays.append(L(f'<text x="1300" y="640" font-family="Anton" font-size="130" fill="#cfefff" filter="url(#glow)">AR</text>', 1.2, 'pop'))
    else:
        lays.append(L(doritos_bag_svg(960, 560, 1.3, 1.0, label), .05, 'up', .5))
        if mode == 'ghost':
            lays.append(L(f'<rect x="0" y="0" width="1920" height="1080" fill="#0b1513" opacity=".55"/>', 1.2, 'fade', .5))
            lays.append(L(f'<text x="1260" y="380" font-family="Anton" font-size="180" fill="{CORAL_}" filter="url(#glow)">?</text>', 1.5, 'pop'))
    lays.append(L(icon('magnifier', 1500, 300, .7, AMAR_), .9, 'pop'))
    lays.append(L(glowtxt(960, 150, title, 84, tcol), .15, 'up'))
    if sub: lays.append(L(f'<text x="960" y="900" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="46" letter-spacing="6" fill="#effff7">{sub}</text>', .7, 'up'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.08, (.5, .5), (.5, .5))); sh.kind = 'datacard'; sh.nosplit = (t1 - t0) < 6; return sh

def stamp_icon(t0, t1, title, ic, stamp, bg='papel', col=None):
    plate = plate_tex(bg, dark=.6 if bg == 'mapa' else 1.0)
    ink = '#1f2a25' if bg == 'papel' else '#effff7'; sc = '#c0392b' if bg == 'papel' else CORAL_
    lays = [L(f'<text x="960" y="230" text-anchor="middle" font-family="Anton" font-size="110" fill="{ink}">{title}</text>', .05, 'up', .45),
            L(icon(ic, 960, 590, 1.25, col or ink, 12, glow=bg != 'papel'), .3, 'pop', .45),
            L(f'<g transform="translate(1150,760) rotate(-9)"><rect x="-260" y="-78" width="520" height="156" rx="16" fill="none" stroke="{sc}" stroke-width="12"/>'
              f'<rect x="-246" y="-64" width="492" height="128" rx="10" fill="none" stroke="{sc}" stroke-width="3"/><text y="38" text-anchor="middle" font-family="Anton" font-size="{110 if len(stamp) < 9 else 80}" fill="{sc}">{stamp}</text></g>', 1.0, 'stamp', .3)]
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.07, (.5, .5), (.52, .52))); sh.kind = 'paper'; sh.nosplit = (t1 - t0) < 6; return sh

def iso_bars(t0, t1, title, data, source='', unit='', grow=1.0, callout=None, bg='mapa'):
    """barras 3D isométricas num painel; callout=(kicker, valor, legenda) com círculo desenhado à mão"""
    plate = plate_tex(bg, dark=.55)
    n = len(data); px0, px1 = (200, 1240) if callout else (300, 1620); py0, py1 = 200, 900
    lays = [L(f'<rect x="{px0}" y="{py0}" width="{px1-px0}" height="{py1-py0}" rx="18" fill="#06140f" fill-opacity=".55" stroke="{VIOL_ if False else MENTA_}" stroke-opacity=".6" stroke-width="3"/>'
              f'<text x="{(px0+px1)/2}" y="{py0-30}" text-anchor="middle" font-family="Anton" font-size="62" fill="#effff7">{title}</text>', 0, 'up', .4)]
    vmax = max(abs(d[1]) for d in data) or 1
    slot = (px1 - px0 - 80) / n; bw = min(120, slot * .5); dep = bw * .45
    base = py1 - 90
    tiles = []
    for i, d in enumerate(data):
        lab, v, c = d[0], d[1], d[2]; txt = d[3] if len(d) > 3 else f'{v}{unit}'
        tiles.append((text_tile(txt, 'mont', 36, '#ffffff', 2, var='ExtraBold', shadow=6), text_tile(lab, 'mont', 26, '#bfeedd', 4, var='ExtraBold')))
    def f(img, lt, dd):
        for i, d in enumerate(data):
            v, c = d[1], d[2]
            p = eob(min(1.0, max(0.0, (lt - .3 - i * .18) / (.8 * grow))))
            hgt = max(4, (py1 - py0 - 240) * abs(v) / vmax * p)
            cx = px0 + 40 + slot * (i + .5)
            x0_, x1_ = (cx - bw / 2) * 1.1, (cx + bw / 2) * 1.1; yb, yt = base * 1.1, (base - hgt) * 1.1; dx, dy = dep * 1.1, -dep * .55 * 1.1
            col = np.array(bgr(c), float)
            front = np.int32([[x0_, yb], [x1_, yb], [x1_, yt], [x0_, yt]]); side = np.int32([[x1_, yb], [x1_ + dx, yb + dy], [x1_ + dx, yt + dy], [x1_, yt]])
            top = np.int32([[x0_, yt], [x1_, yt], [x1_ + dx, yt + dy], [x0_ + dx, yt + dy]])
            cv2.fillPoly(img, [front], tuple(int(v_) for v_ in col * .8), cv2.LINE_AA); cv2.fillPoly(img, [side], tuple(int(v_) for v_ in col * .55), cv2.LINE_AA)
            cv2.fillPoly(img, [top], tuple(int(min(255, v_ * 1.15)) for v_ in col), cv2.LINE_AA)
            vt, lt_ = tiles[i]; a = ease((lt - .6 - i * .18) / .3)
            blend(img, vt, (cx * 1.1 + dx / 2) - vt.shape[1] / 2, yt + dy - vt.shape[0] - 12, a)
            blend(img, lt_, cx * 1.1 - lt_.shape[1] / 2 + dx / 2, yb + 14, a)
    lays.append(Fn(f))
    if source: lays.append(L(f'<text x="{(px0+px1)/2}" y="{py1+50}" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="26" letter-spacing="5" fill="#9dffd0">{source}</text>', .8, 'fade'))
    if callout:
        k, v, s = callout
        lays.append(L(f'<g><rect x="1330" y="380" width="420" height="300" rx="16" fill="#0b1513" stroke="{AMAR_}" stroke-width="4"/>'
                      f'<text x="1540" y="440" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" letter-spacing="5" fill="{AMAR_}">{k}</text>'
                      f'<text x="1540" y="560" text-anchor="middle" font-family="Anton" font-size="{110 if len(v) < 7 else 80}" fill="#ffffff">{v}</text>'
                      f'<text x="1540" y="630" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="26" fill="#cfe9dc">{s}</text></g>', .9 + .18 * n, 'left', .45))
        lays.append(fn_circle(1540, 530, 240, 150, CORAL_, 1.5 + .18 * n))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .5))); sh.kind = 'bars'; return sh

def seq(t0, t1, title, items, bg='grid', ink=None):
    """itens que aparecem em sequência com ícone + rótulo (ERST… DANN… DANN…)"""
    plate = bgplate(bg) if bg not in ('papel', 'filme', 'mapa') else plate_tex(bg, dark=.6 if bg == 'mapa' else 1.0)
    ink = ink or ('#1f2a25' if bg == 'papel' else '#effff7')
    n = len(items); cols = [MENTA_, AMAR_, LIMA_, CORAL_, VIOL_]
    if bg == 'papel': cols = ['#0b6b47', '#c0392b', '#8a5a00', '#1f2a25', '#5b3fb0']
    lays = [L(f'<text x="960" y="200" text-anchor="middle" font-family="Anton" font-size="92" fill="{ink}">{title}</text>', .0, 'up', .4)]
    span = min(1500, 500 * n) if n <= 3 else 1680; x0 = 960 - span / 2 + span / n / 2
    per = min(.9, max(.45, (t1 - t0 - 1.2) / max(1, n)))
    for i, it in enumerate(items):
        lab = it if isinstance(it, str) else it[1]; ic = auto_icon(lab) if isinstance(it, str) else it[0]
        x = x0 + i * span / n; c = cols[i % len(cols)]
        lays.append(L(sparkle(x, 520, 120, c, 10), .4 + i * per, 'pop', .3))
        lays.append(L(icon(ic, x, 520, .62 if n > 3 else .8, c, 10, glow=bg != 'papel'), .42 + i * per, 'pop', .35))
        fs = 32 if n > 3 else 46
        fs = int(min(fs, (span / n * .92) / (.62 * max(1, len(lab)))))
        lays.append(L(f'<text x="{x}" y="{720 if n > 3 else 760}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{fs}" fill="{ink}">{lab}</text>', .55 + i * per, 'up', .35))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5))); sh.kind = 'board'; sh.bgname = bg; sh.nosplit = True; return sh

def countdown_fn(t_end=.85, col=(230, 245, 240)):
    """líder de filme (3·2·1) antes do capítulo"""
    def f(img, lt, d):
        if lt > t_end: return
        p = lt / t_end; num = 3 - int(p * 3)
        ov = img.copy(); ov[:] = (16, 22, 20)
        cx, cy = img.shape[1] // 2, img.shape[0] // 2
        ang = (p * 3 % 1) * 360
        cv2.ellipse(ov, (cx, cy), (900, 900), -90, 0, ang, (40, 60, 52), -1)
        cv2.line(ov, (0, cy), (img.shape[1], cy), col, 2, cv2.LINE_AA); cv2.line(ov, (cx, 0), (cx, img.shape[0]), col, 2, cv2.LINE_AA)
        cv2.circle(ov, (cx, cy), 250, col, 3, cv2.LINE_AA); cv2.circle(ov, (cx, cy), 290, col, 2, cv2.LINE_AA)
        t = text_tile(str(num), 'anton', 300, '#effff7', 2)
        blend(ov, t, cx - t.shape[1] / 2, cy - t.shape[0] / 2)
        k = 1.0 if p < .85 else 1 - (p - .85) / .15
        cv2.addWeighted(ov, k, img, 1 - k, 0, dst=img)
    return Fn(f)

def closeup_word(t0, t1, bg, expr, word, col=AMAR_, neural=False):
    sh = closeup(t0, t1, bg, expr, neural=neural)
    sh.layers.append(L(glowtxt(400, 520, word, 100 if len(word) < 10 else 76, col), .35, 'stamp', .35)); return sh

# ---------- mapas com pulsos e rotas ----------
def add_pulse(sh, x, y, col=LIMA_, t_in=.5): sh.layers.insert(2, fn_pulse(x, y, col, t_in)); return sh

# ---------- envolturas para trocar fábricas antigas ----------
_cc = SD.counter_card
def counter_hero(t0, t1, n0, n1, fmt, cap, kicker='', col='#FFD23F', bg='filme', dur=1.6, flash=False):
    sh = _cc(t0, t1, n0, n1, fmt, cap, kicker, col, bg, dur, flash)
    fin = fmt(n1) if callable(fmt) else fmt.format(int(round(n1)))
    w = min(1400, len(fin) * 150)
    c = '#c0392b' if bg == 'papel' else col
    sh.layers.append(fn_underline(960 - w / 2, 960 + w / 2, 640, c, dur * .8 + .2))
    ic = auto_icon(fin + ' ' + cap + ' ' + kicker)
    sh.layers.append(L(sparkle(1660, 860, 160, c), .9, 'pop', .4)); sh.layers.append(L(icon(ic, 1660, 860, .7, c, 10, glow=bg != 'papel'), .95, 'pop', .4))
    return sh
def stamps_mg(t0, t1, title, items, bg='grid', kicker='', strike=False, cols=None):
    return seq(t0, t1, title, items, bg)
def bars_mg(t0, t1, title, data, source='', unit='', grow=1.0, **k):
    return iso_bars(t0, t1, title, data, source, unit, grow)
_br = SD.brmap
def brmap_mg(t0, t1, label='', pin='sp', **k):
    sh = _br(t0, t1, label, pin, **k); x, y = MAPS[pin]; return add_pulse(sh, x, y, LIMA_, .5)
_eu = SD.eumap
def eumap_mg(t0, t1, flash=False):
    sh = _eu(t0, t1, flash); fx, fy = MAPS['fr']
    sh.layers.insert(1, fn_pulse(fx, fy, CORAL_, .3))
    for i, k in enumerate(('it', 'be', 'es')):
        x, y = MAPS[k]; mx, my = (fx + x) / 2, min(fy, y) - 90
        sh.layers.append(fn_dash([(fx, fy), (mx, my), (x, y)], CORAL_, 1.0 + i * .5, .7))
    return sh

# ---------- produtos desenhados (substituem os recortes PNG do editor) ----------
def bag_svg(x, y, s=1.0, col='#d93a26', label='DORITOS', ink='#ffffff', band='#111111', chip_col='#f0a23a', sub=''):
    zz = ''.join(f'L{-140 + i * 28},{-200 + (10 if i % 2 else 0)} ' for i in range(11))
    zb = ''.join(f'L{140 - i * 28},{200 - (10 if i % 2 else 0)} ' for i in range(11))
    fs = 62 if len(label) <= 8 else 46 if len(label) <= 11 else 36
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-140,-200 {zz} L140,-200 Q160,0 140,200 {zb} L-140,200 Q-160,0 -140,-200z" fill="{col}" stroke="#ffffff55" stroke-width="5"/>'
            f'<path d="M-150,-200 L-150,200 L-120,200 L-120,-200z" fill="#ffffff" opacity=".12"/>'
            f'<path d="M-140,-120 L140,-160 L140,-90 L-140,-50z" fill="{band}" opacity=".85"/>'
            f'<text x="0" y="-88" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="{ink}" transform="rotate(-8)">{label}</text>'
            + (f'<text x="0" y="-20" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" fill="{ink}">{sub}</text>' if sub else '')
            + f'<path d="M0,10 L80,150 L-80,150z" fill="{chip_col}" stroke="#ffd27a" stroke-width="5"/><circle cx="-18" cy="100" r="8" fill="#c26a1c"/><circle cx="22" cy="125" r="7" fill="#c26a1c"/></g>')
def can_svg(x, y, s=1.0, col='#1d4fb8', label='PEPSI'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-95" y="-190" width="190" height="380" rx="30" fill="{col}" stroke="#cfd8e8" stroke-width="6"/>'
            f'<rect x="-95" y="-190" width="190" height="34" rx="16" fill="#c9d1dc"/><rect x="-95" y="156" width="190" height="34" rx="16" fill="#aab3c0"/>'
            f'<rect x="-70" y="-150" width="22" height="300" rx="10" fill="#ffffff" opacity=".22"/>'
            f'<text x="0" y="20" text-anchor="middle" font-family="Anton" font-size="70" fill="#ffffff" transform="rotate(-90)">{label}</text></g>')
def badge_svg(x, y, s=1.0, label='PepsiCo', col='#0b2a2e', ink='#ffffff', acc='#3DFFB0'):
    w = max(380, len(label) * 60 + 90)
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2}" y="-110" width="{w}" height="220" rx="28" fill="{col}" stroke="{acc}" stroke-width="6"/>'
            f'<text x="0" y="30" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="84" fill="{ink}">{label}</text></g>')
SD_PROD = {
 'RECORTE_pacote_doritos.png': lambda x, y, s: bag_svg(x, y, s, '#d93a26', 'DORITOS'),
 'RECORTE_pacote_lays.png': lambda x, y, s: bag_svg(x, y, s, '#f2c21b', "LAY'S", '#c8102e', '#ffffff', '#f7d24a'),
 'RECORTE_pacote_cheetos.png': lambda x, y, s: bag_svg(x, y, s, '#f07a1a', 'CHEETOS', '#ffffff', '#c13a12', '#ff9d3a'),
 'RECORTE_pacote_tostitos.png': lambda x, y, s: bag_svg(x, y, s, '#f4f1e6', 'TOSTITOS', '#1b5e20', '#e9d27a', '#e0b040'),
 'RECORTE_pacote_ruffles.png': lambda x, y, s: bag_svg(x, y, s, '#1f5fbf', 'RUFFLES', '#ffffff', '#0d3b80', '#f2c94c'),
 'RECORTE_pacote_marca_propria.png': lambda x, y, s: bag_svg(x, y, s, '#e6e6e0', 'MARCA', '#333333', '#bdbdb5', '#e0b040', 'PRÓPRIA'),
 'RECORTE_lata_pepsi.png': lambda x, y, s: can_svg(x, y, s),
 'RECORTE_logo_pepsico.png': lambda x, y, s: badge_svg(x, y, s * 1.3, 'PepsiCo', '#0d2a6b', '#ffffff', '#6ab7ff'),
 'RECORTE_logo_frito_lay.png': lambda x, y, s: badge_svg(x, y, s * 1.3, 'FRITO-LAY', '#b8121b', '#ffe36a', '#ffe36a'),
 'RECORTE_logo_elma_chips.png': lambda x, y, s: badge_svg(x, y, s * 1.3, 'ELMA CHIPS', '#c8102e', '#ffffff', '#ffd23f'),
 'RECORTE_doritos_antigo.png': lambda x, y, s: bag_svg(x, y, s, '#8a2b1a', 'DORITOS', '#ffe9c2', '#3b1f12', '#e0a040', 'DESDE 1966'),
}
SC.PROD.update(SD_PROD)

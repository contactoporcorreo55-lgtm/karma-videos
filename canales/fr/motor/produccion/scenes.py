# Biblioteca de escenas Ils l'ont cherché (FR). Fábricas genéricas tomadas del motor de Bem Feito y recoloreadas.
from bgs_fr import *
import mg
import json as _json
MAPS = _json.load(open(os.path.join(HERE, 'maps.json')))
R = random.Random(21)
# ------------------------------------------------------------------ plates de textura
def plate_tex(name, svg_body='', dark=1.0):
    base = texture(name).copy()
    if dark != 1.0: base = cv2.convertScaleAbs(base, alpha=dark)
    if svg_body:
        lay = svg_layer(svg_body)
        if lay: blend(base, lay['img'], lay['x'], lay['y'])
    return base

# ------------------------------------------------------------------ fábricas de planos
def L(svg, t_in=0.0, anim='fade', dur=0.35, t_out=None):
    return Layer(svg_layer(svg), t_in, anim, dur, t_out=t_out)

CAMS = [(1.0, 1.08, (.5, .5), (.52, .48)), (1.08, 1.0, (.48, .52), (.5, .5)), (1.04, 1.1, (.45, .5), (.55, .5)),
        (1.1, 1.04, (.56, .5), (.46, .5)), (1.0, 1.06, (.5, .55), (.5, .45)), (1.12, 1.18, (.5, .5), (.5, .5))]
_ci = [0]
def cam():
    _ci[0] += 1; return CAMS[_ci[0] % len(CAMS)]

_plates = {}
def P(key, fn, *a, amt=.33, blur=0, **k):
    kk = (key, a, tuple(sorted(k.items())), amt, blur)
    if kk not in _plates: _plates[kk] = plate_from_svg(fn(*a, **k), amt, blur)
    return _plates[kk]

from bgs_fr import BGS
def bgplate(name, blur=0):
    fn, kw = BGS[name]
    return P(name, fn, blur=blur, **kw)

def scene(t0, t1, bg, actors=(), svg=(), hud=None, camv=None, flash=False, blur=0, name=''):
    """Cena HUMANO: fundo + atores (Walker/Stander) + camadas SVG [(svg,t_in,anim)] + HUD."""
    lays = []
    for a in actors: lays.append(a)
    for item in svg:
        s, ti, an = (item + (0, 'pop'))[:3] if isinstance(item, tuple) else (item, 0, 'pop')
        lays.append(L(s, ti, an))
    return Shot(t0, t1, bgplate(bg, blur), lays, cam=camv or cam(), hud=hud, flash=flash, name=name)

def closeup(t0, t1, bg='resto', expr='focus', shirt=GREEN, neural=False, hud=None, svg=(), flash=False, look=0.0, name=''):
    plate = bgplate(bg, blur=24)
    lays = []
    neu = make_neural(14, 960, 560, 300, 180, 520) if neural else None
    cache = {}
    def f(img, lt, dur):
        bl = (lt % 2.7) < 0.12
        g = min(1.0, max(0, (lt - 0.2) / 1.4)) if neural else 0
        gi = int(g * 12)
        key = (bl, gi, round(look * min(1, lt / 1.0), 1))
        if key not in cache:
            body = bust(960, 600, 290, shirt, expr, blink=bl, look=key[2]) + (neural_svg(neu, gi / 12, 3.2, 6) if neural and gi else '')
            cache[key] = svg_layer(body)
        t = cache[key]; bob = 4 * math.sin(lt * 2)
        blend(img, t['img'], t['x'], t['y'] + bob)
    lays.append(Fn(f))
    for item in svg:
        s, ti, an = (item + (0, 'pop'))[:3] if isinstance(item, tuple) else (item, 0, 'pop')
        lays.append(L(s, ti, an))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .48)), hud=hud, flash=flash, name=name)

def paper(t0, t1, kicker, title, items=(), flash=True, name=''):
    body = (f'<text x="960" y="260" text-anchor="middle" font-family="League Gothic" font-size="150" fill="#0c1440">{kicker}</text>')
    plate = plate_tex('papel')
    lays = [L(body, 0.1, 'stamp', .3),
            L(f'<text x="960" y="370" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="700" font-size="84" fill="#ff3d7f">{title}</text>', .55, 'up', .4)]
    for s, ti in items: lays.append(L(s, ti, 'pop'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.07, (.5, .48), (.5, .5)), flash=flash, name=name)
    sh.screen.append(mg.Wipe((FRAMB, AZUL))); sh.screen.append(mg.DrawLine([(560, 400), (1360, 400)], FRAMB, .9, .4, 8))
    return sh

def film(t0, t1, big, sub='', tl='', tr='', flash=True, name=''):
    plate = plate_tex('filme')
    lays = [L(f'<text x="960" y="650" text-anchor="middle" font-family="League Gothic" font-size="{400 if len(big)<=8 else 300}" fill="#f4f1ff" filter="url(#glow)">{big}</text>', .15, 'stamp', .35)]
    if sub: lays.append(L(f'<text x="960" y="800" text-anchor="middle" font-family="Sora" font-weight="700" font-size="44" letter-spacing="10" fill="#c9d6ff">{sub}</text>', .6, 'up'))
    if tl: lays.append(L(f'<text x="150" y="140" font-family="Sora" font-weight="700" font-size="34" letter-spacing="3" fill="#eef2ff">▶ {tl}</text>', 0, 'fade'))
    if tr: lays.append(L(f'<text x="1770" y="140" text-anchor="end" font-family="Sora" font-weight="700" font-size="34" letter-spacing="3" fill="#eef2ff">{tr}</text>', 0, 'fade'))
    def glitch(img, lt, dur):
        if int(lt * 30) % 37 < 2:
            y = int((lt * 977) % 1100); img[y:y + 6] = np.roll(img[y:y + 6], 30, axis=1)
    lays.append(Fn(glitch))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)

ICONS = {
    'bar': '<path d="M54 20 H190 q8 22 26 18 q14 20 24 26 V256 q0 14 -14 14 H54 q-14 0 -14 -14 V34 q0 -14 14 -14 z"/><path d="M40 70h200M40 120h200M40 170h200M40 220h200M106 20v250M174 20v250"/>',
    'scale': '<path d="M140 30 V250 M60 250 H220 M40 80 H240"/><path d="M40 80 L10 160 H70 Z M240 80 L210 160 H270 Z"/>',
    'heart': '<path d="M140 250 C20 160 20 60 80 50 C115 44 135 70 140 90 C145 70 165 44 200 50 C260 60 260 160 140 250Z"/>',
    'tag': '<path d="M30 140 L140 30 H250 V140 L140 250 Z"/><circle cx="205" cy="75" r="16"/>',
    'law': '<path d="M60 250 H220 M80 250 V110 M120 250 V110 M160 250 V110 M200 250 V110 M50 110 H230 L140 40 Z"/>',
    'box': '<rect x="30" y="80" width="220" height="140" rx="10"/><path d="M30 120 H250 M90 150 h100"/>',
    'egg': '<path d="M140 30 C210 30 230 140 230 180 C230 230 190 260 140 260 C90 260 50 230 50 180 C50 140 70 30 140 30Z"/><path d="M55 170 H225"/>',
    'down': '<path d="M40 60 L120 150 L170 110 L250 220"/><path d="M200 220 H250 V170"/>',
    'up': '<path d="M40 230 L120 140 L170 180 L250 70"/><path d="M200 70 H250 V120"/>',
    'clock': '<circle cx="140" cy="140" r="110"/><path d="M140 70 V140 L190 170"/>',
    'euro': '<path d="M210 70 Q160 30 120 50 Q60 80 60 140 Q60 200 120 230 Q160 250 210 210"/><path d="M30 120 H170 M30 165 H160"/>',
    'burger': '<path d="M40 130 Q40 50 140 50 Q240 50 240 130 Z"/><path d="M30 160 H250 M40 195 H240 Q240 240 200 240 H80 Q40 240 40 195"/>',
    'eye': '<path d="M20 140 Q140 30 260 140 Q140 250 20 140 Z"/><circle cx="140" cy="140" r="40"/>',
    'cpu': '<rect x="70" y="70" width="140" height="140" rx="14"/><rect x="110" y="110" width="60" height="60"/><path d="M100 40v30M140 40v30M180 40v30M100 210v30M140 210v30M180 210v30M40 100h30M40 140h30M40 180h30M210 100h30M210 140h30M210 180h30"/>',
    'people': '<circle cx="95" cy="95" r="35"/><path d="M30 230 Q30 150 95 150 Q160 150 160 230"/><circle cx="190" cy="110" r="28"/><path d="M150 230 Q160 170 190 170 Q240 170 250 230"/>',
    'building': '<path d="M60 250 V60 H180 V250 M180 120 H240 V250 M30 250 H260"/><path d="M90 100h20M130 100h20M90 150h20M130 150h20M90 200h20M130 200h20"/>',
}
def neon(t0, t1, icon, l1, l2, col2=MENTA, flash=False, name=''):
    plate = plate_tex('mapa', dark=.6)
    ic = f'<g transform="translate(260,250) scale(2)" fill="none" stroke="#4f7dff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)">{ICONS[icon]}</g>'
    lays = [L(ic, .05, 'wipe', .7),
            L(f'<text x="900" y="430" font-family="Playfair Display" font-style="italic" font-weight="700" font-size="{min(104, int(960/(max(1,len(l1))*0.47)))}" fill="#ffffff">{l1}</text>', .35, 'up', .4),
            L(f'<text x="900" y="580" font-family="Playfair Display" font-style="italic" font-weight="700" font-size="{min(104, int(960/(max(1,len(l2))*0.47)))}" fill="{col2}">{l2}</text>', .9, 'up', .4)]
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.52, .5)), flash=flash, name=name)

def datacard(t0, t1, kicker, big, label, source, bigcol=CORAL, flash=False, name=''):
    plate = plate_tex('mapa')
    panel = (f'<rect x="560" y="210" width="800" height="640" rx="26" fill="#060a20cc" stroke="#4f7dff" stroke-width="3" filter="url(#glow)"/>')
    lays = [L(panel, 0, 'fade', .3),
            L(f'<g><rect x="{960-len(kicker)*11-30}" y="250" width="{len(kicker)*22+60}" height="56" rx="14" fill="#0a0f33" stroke="#4f7dff" stroke-width="3"/><text x="960" y="289" text-anchor="middle" font-family="Sora" font-weight="700" font-size="26" letter-spacing="3" fill="#f4f1ff">{kicker}</text></g>', .1, 'pop'),
            mg.Counter(big, 960, 478, 220 if len(big) <= 6 else 160, bigcol, .35, .9, world=True),
            mg.Burst(960, 478, bigcol, 1.2, 260, world=True),
            L(f'<text x="960" y="650" text-anchor="middle" font-family="Sora" font-weight="700" font-size="38" letter-spacing="2" fill="#f4f1ff">{label}</text>', .7, 'up'),
            L(f'<g><rect x="660" y="700" width="600" height="80" rx="14" fill="#3a0a1caa" stroke="#ff3d7f" stroke-width="3"/><text x="960" y="752" text-anchor="middle" font-family="Sora" font-weight="700" font-size="26" letter-spacing="1" fill="#ffd9dc">{source}</text></g>', 1.0, 'up')]
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)

def bars(t0, t1, title, data, source='', unit='', flash=False, name='', grow=1.2):
    """data: [(label, value, color)] barras isométricas que crescem."""
    plate = plate_tex('mapa')
    lays = [L(f'<rect x="200" y="150" width="1520" height="760" rx="26" fill="#060a20cc" stroke="#4f7dff" stroke-width="3" filter="url(#glow)"/>', 0, 'fade'),
            L(f'<text x="960" y="240" text-anchor="middle" font-family="Sora" font-weight="800" font-size="46" letter-spacing="6" fill="#f4f1ff">{title}</text>', .1, 'up')]
    if source: lays.append(L(f'<text x="960" y="880" text-anchor="middle" font-family="Sora" font-weight="700" font-size="26" fill="#ff8fb6">{source}</text>', 1.0, 'up'))
    n = len(data); mx = max(d[1] for d in data)
    span = 1200; bw = span / n * .55; gap = span / n
    tiles = {}
    def f(img, lt, dur):
        for i, dd in enumerate(data):
            lab, v, c = dd[:3]; vtxt = dd[3] if len(dd) > 3 else f'{v}{unit}'
            p = eob((lt - .3 - i * .25) / grow * 1.0)
            if lt < .3 + i * .25: continue
            h = 400 * v / mx * max(0, min(1.08, p))
            x = (360 + i * gap) * 1.1; yb = 790 * 1.1; hh = h * 1.1; w = bw * 1.1; d = 26 * 1.1
            col = np.array(hexrgb(c)[::-1], dtype=np.float32)
            front = tuple(int(v_) for v_ in col * .8); top = tuple(int(min(255, v_ * 1.15 + 20)) for v_ in col); side = tuple(int(v_) for v_ in col * .55)
            cv2.rectangle(img, (int(x), int(yb - hh)), (int(x + w), int(yb)), front, -1)
            cv2.fillPoly(img, [np.int32([[x + w, yb - hh], [x + w + d, yb - hh - d * .6], [x + w + d, yb - d * .6], [x + w, yb]])], side, lineType=cv2.LINE_AA)
            cv2.fillPoly(img, [np.int32([[x, yb - hh], [x + d, yb - hh - d * .6], [x + w + d, yb - hh - d * .6], [x + w, yb - hh]])], top, lineType=cv2.LINE_AA)
            k = (lab, 'l'); kv = (vtxt, 'v')
            if k not in tiles: tiles[k] = text_tile(lab, 'sgb', 34, '#c9d6ff')
            if kv not in tiles: tiles[kv] = text_tile(vtxt, 'anton', 64, '#f4f1ff')
            lt_, vt_ = tiles[k], tiles[kv]
            blend(img, lt_, x + w / 2 - lt_.shape[1] / 2, yb + 18)
            if p > .6: blend(img, vt_, x + w / 2 - vt_.shape[1] / 2 + d / 2, yb - hh - d - vt_.shape[0] - 6, ease((p - .6) / .4))
    lays.append(Fn(f))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.04, (.5, .5), (.5, .5)), flash=flash, name=name)

def linechart(t0, t1, title, pts, labels, source='', col=CORAL, flash=False, name='', marks=()):
    """pts: valores normalizados 0..1; labels: rótulos x; marks: [(idx, texto)]."""
    plate = plate_tex('mapa')
    lays = [L('<rect x="200" y="150" width="1520" height="760" rx="26" fill="#060a20cc" stroke="#4f7dff" stroke-width="3" filter="url(#glow)"/>', 0, 'fade'),
            L(f'<text x="960" y="240" text-anchor="middle" font-family="Sora" font-weight="800" font-size="46" letter-spacing="6" fill="#f4f1ff">{title}</text>', .1, 'up'),
            L('<path d="M300,800 H1640 M300,300 V800" stroke="#8fb0ff" stroke-opacity=".4" stroke-width="3"/>' + ''.join(f'<text x="{300+i*1340/(len(labels)-1)}" y="850" text-anchor="middle" font-family="Sora" font-weight="700" font-size="28" fill="#c9d6ff">{l}</text>' for i, l in enumerate(labels)), .1, 'fade')]
    if source: lays.append(L(f'<text x="960" y="895" text-anchor="middle" font-family="Sora" font-weight="700" font-size="24" fill="#ff8fb6">{source}</text>', 1.2, 'up'))
    P_ = [((300 + i * 1340 / (len(pts) - 1)) * 1.1, (800 - 460 * v) * 1.1) for i, v in enumerate(pts)]
    c = tuple(int(x) for x in hexrgb(col)[::-1])
    mt = {i: text_tile(t, 'mont', 34, '#f4f1ff', 2, var='ExtraBold') for i, t in marks}
    def f(img, lt, dur):
        p = ease((lt - .4) / max(1.0, dur * .55)); tot = len(P_) - 1; upto = p * tot
        pts_ = [P_[0]]
        for i in range(1, len(P_)):
            if i <= upto: pts_.append(P_[i])
            else:
                fr = upto - (i - 1)
                if fr > 0: pts_.append((lerp(P_[i - 1][0], P_[i][0], fr), lerp(P_[i - 1][1], P_[i][1], fr)))
                break
        arr = np.int32(pts_)
        if len(arr) > 1:
            cv2.polylines(img, [arr], False, tuple(min(255, int(v * .6)) for v in c), 22, cv2.LINE_AA)
            cv2.polylines(img, [arr], False, c, 9, cv2.LINE_AA)
        hx, hy = pts_[-1]; cv2.circle(img, (int(hx), int(hy)), 14, (240, 255, 240), -1, cv2.LINE_AA)
        for i, t in mt.items():
            if i <= upto: blend(img, t, P_[i][0] - t.shape[1] / 2, P_[i][1] - t.shape[0] - 30, ease((upto - i) * 3))
    lays.append(Fn(f))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)

def stage_cards(t0, t1, left, right, title='', kicker='', flash=False, name='', mascot=None, sub=''):
    """left/right: (label, big, small, color)"""
    plate = bgplate('stage')
    def card(x, d, ti):
        lab, big, small, c = d; bc = {'g': '#26d07c', 'b': '#4f7dff', 'v': '#7b5cff', 'y': '#ffe14d'}.get(c, '#ff3d7f')
        fill = {'g': '#062a1ecc', 'b': '#0a1236cc', 'v': '#150c3acc', 'y': '#2a2408cc'}.get(c, '#2a0a18cc')
        return L(f'<g><rect x="{x}" y="300" width="460" height="330" rx="22" fill="{fill}" stroke="{bc}" stroke-width="3" filter="url(#glow2)"/>'
                 f'<text x="{x+230}" y="370" text-anchor="middle" font-family="Sora" font-weight="700" font-size="28" letter-spacing="3" fill="{bc}">{lab}</text>'
                 f'<text x="{x+230}" y="510" text-anchor="middle" font-family="League Gothic" font-size="118" fill="#f4f1ff">{big}</text>'
                 f'<text x="{x+230}" y="580" text-anchor="middle" font-family="Sora" font-weight="700" font-size="24" letter-spacing="2" fill="#c9d6ff">{small}</text></g>', ti, 'pop')
    lays = []
    if title: lays.append(L(f'<text x="960" y="170" text-anchor="middle" font-family="League Gothic" font-size="92" fill="#ffffff" filter="url(#glow2)">{title}</text>', 0, 'stamp'))
    if kicker: lays.append(L(f'<text x="960" y="240" text-anchor="middle" font-family="Sora" font-weight="700" font-size="26" letter-spacing="6" fill="#aabeff">{kicker}</text>', .3, 'fade'))
    lays += [card(150, left, .4), card(1310, right, 1.0)]
    lays += [mg.Burst(380, 465, {'g': VERDE, 'b': AZUL, 'v': VIOLETA, 'y': LIMON}.get(left[3], FRAMB), .5, 280, world=True),
             mg.Burst(1540, 465, {'g': VERDE, 'b': AZUL, 'v': VIOLETA, 'y': LIMON}.get(right[3], FRAMB), 1.1, 280, world=True)]
    if mascot is not False:
        lays.append(Fn(mascot_fn(mascot or 'smug')))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.04, (.5, .5), (.5, .5)), flash=flash, name=name)
    if sub: sh.screen.append(Layer({'img': text_tile(sub, 'sgb', 34, '#f4f1ff'), 'x': 0, 'y': 0}, 0, 'fade', world=False))
    return sh

class _Dark:
    def __init__(self, a=.72): self.a = a
    def draw(self, img, lt, d):
        a = ease(lt / .35) * self.a; cv2.addWeighted(np.zeros_like(img), a, img, 1 - a, 0, dst=img)
def title_card(t0, t1, text, bg='street', flash=False, name=''):
    words = text.replace('\n', ' ').split(' ')
    sh = Shot(t0, t1, bgplate(bg, blur=20), [], cam=(1.06, 1.0, (.5, .5), (.5, .5)), flash=flash, name=name)
    sh.screen += [_Dark(), mg.Wipe(), mg.KText(' '.join(words), 540, 170, '#ffffff', .25, .11, hl=(len(words) - 1,), maxw=1500, glow=6, underline=True), mg.Sweep(.9, .8)]
    return sh

def real_slot(t0, t1, num, fname, desc, overlay=None, name=''):
    """Marcador do material do editor + overlay de texto (que também sai como MOV com alfa)."""
    base = np.zeros((WH, WW, 3), np.uint8); base[:] = (40, 16, 10)
    cv2.rectangle(base, (60, 60), (WW - 60, WH - 60), (255, 125, 79), 3, cv2.LINE_AA)
    t1_ = text_tile(f'MATERIAL DEL EDITOR  {num}', 'mont', 52, '#8fb0ff', 4, var='ExtraBold')
    t2_ = text_tile(fname, 'sgb', 40, '#f4f1ff')
    blend(base, t1_, WW / 2 - t1_.shape[1] / 2, 200); blend(base, t2_, WW / 2 - t2_.shape[1] / 2, 300)
    words = desc.split(); lines = []; cur = ''
    for w_ in words:
        if len(cur) + len(w_) > 58: lines.append(cur); cur = w_
        else: cur = (cur + ' ' + w_).strip()
    lines.append(cur)
    for i, ln in enumerate(lines[:4]):
        t = text_tile(ln, 'sg', 34, '#aabeff'); blend(base, t, WW / 2 - t.shape[1] / 2, 400 + i * 52)
    sh = Shot(t0, t1, base, [], cam=(1.0, 1.0, (.5, .5), (.5, .5)), name=name or f'real{num}')
    sh.real = (num, fname)
    if overlay: sh.screen += overlay
    return sh

# ------------------------------------------------------------------ overlays (screen space) para material real
def ov_text(txt, y=540, size=190, col='#ffffff', t_in=.1, anim='stamp', font_='anton', glow=0, shadow=14):
    t = text_tile(txt, font_, size, col, 2, glow=glow, shadow=shadow)
    return Layer({'img': t, 'x': 960 - t.shape[1] / 2, 'y': y - t.shape[0] / 2}, t_in, anim, .35, world=False)
def ov_sticker(txt, x, y, bg=LIMA, col='#04050d', t_in=.6, rot=-6, size=58):
    t = text_tile(txt, 'pm', size, col)
    h, w = t.shape[:2]; pad = 22
    card = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.uint8)
    cv2.rectangle(card, (0, 0), (card.shape[1] - 1, card.shape[0] - 1), tuple(hexrgb(bg)[::-1]) + (255,), -1)
    blend(card, t, pad, pad)
    card[..., 3] = np.where(card[..., 3] > 0, 255, 0).astype(np.uint8)
    sh = np.zeros((card.shape[0] + 12, card.shape[1] + 12, 4), np.uint8); sh[12:, 12:, 3] = 90; blend(sh, card, 0, 0)
    sh[..., 3] = np.maximum(sh[..., 3], 0)
    M = cv2.getRotationMatrix2D((sh.shape[1] / 2, sh.shape[0] / 2), -rot, 1.0)
    big = int(max(sh.shape[:2]) * 1.3)
    M[0, 2] += (big - sh.shape[1]) / 2; M[1, 2] += (big - sh.shape[0]) / 2
    rot_ = cv2.warpAffine(sh, M, (big, big), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    return Layer({'img': rot_, 'x': x - big / 2, 'y': y - big / 2}, t_in, 'pop', .35, world=False)
_icache = {}
def ov_icon(kind, x, y, t_in=.4, size=190):
    k = (kind, size)
    if k not in _icache:
        s = size
        if kind == 'x': body = f'<circle cx="0" cy="0" r="{s*0.42}" fill="none" stroke="#fff" stroke-width="{s*0.07}"/><path d="M{-s*.2},{-s*.2} L{s*.2},{s*.2} M{s*.2},{-s*.2} L{-s*.2},{s*.2}" stroke="#ff3d7f" stroke-width="{s*0.09}" stroke-linecap="round"/>'
        elif kind == 'check': body = f'<circle cx="0" cy="0" r="{s*0.42}" fill="none" stroke="#fff" stroke-width="{s*0.07}"/><path d="M{-s*.2},0 L{-s*.05},{s*.15} L{s*.22},{-s*.17}" stroke="#4f7dff" stroke-width="{s*0.09}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == 'arrow': body = f'<path d="M{-s*.6},0 H{s*.45}" stroke="#fff" stroke-width="{s*0.07}" stroke-linecap="round"/><path d="M{s*.2},{-s*.25} L{s*.5},0 L{s*.2},{s*.25}" stroke="#fff" stroke-width="{s*0.07}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == 'q': body = f'<text x="0" y="{s*.35}" text-anchor="middle" font-family="League Gothic" font-size="{s}" fill="#ffe14d">?</text>'
        elif kind == 'circle': body = f'<ellipse cx="0" cy="0" rx="{s*.9}" ry="{s*.55}" fill="none" stroke="#ffe14d" stroke-width="{s*0.05}" stroke-dasharray="1 0"/>'
        else: body = ''
        g = f'<g transform="translate(960,540)" filter="url(#glow)">{body}</g>'
        _icache[k] = svg_layer(g)
    t = _icache[k]
    tile = {'img': t['img'], 'x': x - t['img'].shape[1] / 2, 'y': y - t['img'].shape[0] / 2}
    return Layer(tile, t_in, 'pop', .35, world=False)
def ov_lower(title, sub, t_in=.2):
    class _L:
        world = False
        def draw(self, fr, lt, dur): draw_hud(fr, {'lower': (title, sub, t_in)}, lt)
    return _L()

# ------------------------------------------------------------------ botões
def btn_layer(kind, t_in):
    if kind == 'sub':
        body = ('<g transform="translate(960,860)"><rect x="-300" y="-66" width="600" height="132" rx="66" fill="#ff3d7f"/>'
                '<text x="40" y="22" text-anchor="middle" font-family="Sora" font-weight="800" font-size="56" letter-spacing="4" fill="#fff">S\'ABONNER</text>'
                '<path d="M-250,-26 l50,26 l-50,26z" fill="#fff"/></g>')
    else:
        body = ('<g transform="translate(960,860)"><rect x="-320" y="-66" width="660" height="132" rx="66" fill="#0a0f33" stroke="#4f7dff" stroke-width="5"/>'
                '<text x="60" y="20" text-anchor="middle" font-family="Sora" font-weight="800" font-size="50" letter-spacing="3" fill="#8fb0ff">COMMENTER</text>'
                '<path d="M-280,-34 h80 a12,12 0 0 1 12,12 v40 a12,12 0 0 1 -12,12 h-50 l-20,18 v-18 h-10 a12,12 0 0 1 -12,-12 v-40 a12,12 0 0 1 12,-12z" fill="#8fb0ff"/></g>')
    lay = svg_layer(body)
    lay['x'] = lay['x'] / 1.1; lay['y'] = lay['y'] / 1.1
    lay['img'] = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    return Layer(lay, t_in, 'pop', .4, world=False)

# ---- etiqueta do tipo de plano (para o mapa de tempos) ----
def _kind(fn, k):
    def g(*a, **kw):
        sh = fn(*a, **kw); sh.kind = k; return sh
    return g
KIND_ES = {'scene': 'Animación HUMANO (personajes)', 'closeup': 'Primer plano del personaje', 'paper': 'Capítulo en papel', 'film': 'Película/VHS con número',
           'neon': 'Ícono neón + frase', 'datacard': 'Dato con fuente', 'bars': 'Gráfica de barras', 'linechart': 'Gráfica de línea',
           'stage_cards': 'Escenario con tarjetas', 'title_card': 'Título en pantalla', 'real_slot': 'MATERIAL DEL EDITOR'}
for _n in KIND_ES:
    globals()[_n] = _kind(globals()[_n], _n)

# ======================= estilo do editor: fundos crema / negro / cuadrícula com recortes =======================
def bg_grid():
    o = '<rect width="1920" height="1080" fill="#04050d"/><rect width="1920" height="560" fill="#0a0f33"/>'
    o += '<circle cx="960" cy="560" r="420" fill="url(#neon)" opacity=".6"/>'
    for i in range(-14, 15):
        o += f'<line x1="{960+i*40}" y1="560" x2="{960+i*260}" y2="1080" stroke="#4f7dff" stroke-opacity=".55" stroke-width="2"/>'
    y = 560; d = 8
    while y < 1080:
        o += f'<line x1="0" y1="{y:.0f}" x2="1920" y2="{y:.0f}" stroke="#4f7dff" stroke-opacity=".5" stroke-width="2"/>'; y += d; d *= 1.32
    o += '<line x1="0" y1="560" x2="1920" y2="560" stroke="#8fb0ff" stroke-width="3" filter="url(#glow)"/>'
    o += ''.join(f'<circle cx="{R.uniform(0,1920):.0f}" cy="{R.uniform(0,520):.0f}" r="{R.uniform(1,2.2):.1f}" fill="#eef2ff" opacity="{R.uniform(.3,.8):.2f}"/>' for _ in range(90))
    return o
BGS['grid'] = (bg_grid, {})

def board(t0, t1, bg='papel', title='', kicker='', slots=(), texts=(), stickers=(), flash=False, name=''):
    """Composição tipo editor: fundo (papel/mapa/grid/stage) + recortes PNG do editor (placeholders) + números/texto.
    slots: [(x, y, w, h, arquivo, t_in)] ; texts: [(svg, t_in, anim)] ; stickers: [(txt, x, y, t_in)] (coords 1920x1080)"""
    if bg in ('papel', 'mapa', 'filme', 'noir', 'grille'): plate = plate_tex(bg, dark=.8 if bg == 'mapa' else 1.0)
    else: plate = bgplate(bg)
    ink = '#0c1440' if bg == 'papel' else '#ffffff'
    lays = []
    if title: lays.append(L(f'<text x="960" y="{170 if kicker else 190}" text-anchor="middle" font-family="League Gothic" font-size="96" fill="{ink}">{title}</text>', .05, 'stamp', .3))
    if kicker: lays.append(L(f'<text x="960" y="245" text-anchor="middle" font-family="Sora" font-weight="700" font-size="30" letter-spacing="6" fill="{"#ff3d7f" if bg=="papel" else "#8fb0ff"}">{kicker}</text>', .3, 'fade'))
    for (x, y, w, h, fname, ti) in slots:
        sh = ('rgba(0,0,0,.25)')
        lays.append(L(f'<g><rect x="{x+10}" y="{y+14}" width="{w}" height="{h}" rx="10" fill="#000" opacity=".22"/>'
                      f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{"#fbf6e8" if bg=="papel" else "#0a0f33"}" stroke="{"#9a8f78" if bg=="papel" else "#8fb0ff"}" stroke-width="4" stroke-dasharray="18 12"/>'
                      f'<text x="{x+w/2}" y="{y+h/2-10}" text-anchor="middle" font-family="Sora" font-weight="700" font-size="26" fill="{"#7a6f58" if bg=="papel" else "#8fb0ff"}">RECORTE PNG DEL EDITOR</text>'
                      f'<text x="{x+w/2}" y="{y+h/2+30}" text-anchor="middle" font-family="Sora" font-weight="700" font-size="24" fill="{"#7a6f58" if bg=="papel" else "#c9d6ff"}">{fname}</text></g>', ti, 'pop'))
    for s, ti, an in texts: lays.append(L(s, ti, an))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)
    for (txt, x, y, ti) in stickers: sh.screen.append(ov_sticker(txt, x, y, t_in=ti))
    sh.kind = 'board'; sh.cuts = [sl[4] for sl in slots]
    return sh
KIND_ES['board'] = 'Fondo del editor con recortes (crema/negro/cuadrícula)'

def ov_hud(**h):
    class _H:
        world = False
        def draw(self, fr, lt, dur): draw_hud(fr, h, lt)
    return _H()
def bigtxt(x, y, txt, size=200, col='#0c1440', font_='League Gothic'):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{font_}" font-size="{size}" fill="{col}">{txt}</text>'


# ======================= mapas FR =======================
def frmap(t0, t1, pins=(), label='', flash=False, name='', hud=None, zoom=(1.0, 1.1), focus=(.62, .5)):
    """pins: [(clave_ciudad, texto, color, t_in)]"""
    plate = plate_tex('mapa', dark=.75)
    lays = [L(f'<g fill="#0a0f33" stroke="#1d2660" stroke-width="2">' + f'<path d="{MAPS["fr_neighbors"]}"/></g>', 0, 'fade'),
            L(f'<path d="{MAPS["france"]}" fill="#13204a" stroke="#4f7dff" stroke-width="4" filter="url(#glow2)"/>', .1, 'fade', .5)]
    if label: lays.append(L(f'<text x="420" y="300" text-anchor="middle" font-family="League Gothic" font-size="120" fill="#f4f1ff">{label}</text>', .3, 'up'))
    for k, txt, col, ti in pins:
        x, y = MAPS['fr_cities'][k]
        lays.append(L(f'<g><circle cx="{x}" cy="{y}" r="14" fill="{col}" filter="url(#glow)"/><circle cx="{x}" cy="{y}" r="40" fill="none" stroke="{col}" stroke-width="4"/>'
                      f'<text x="{x+56}" y="{y+16}" font-family="Sora" font-weight="800" font-size="44" fill="#f4f1ff">{txt}</text></g>', ti, 'pop'))
    return Shot(t0, t1, plate, lays, cam=(zoom[0], zoom[1], (.5, .5), focus), flash=flash, name=name, hud=hud)

def usmap(t0, t1, states=(), pins=(), label='', flash=False, name='', hud=None):
    """states: [(nombre, color, t_in)] ; pins: [(clave, texto, t_in)]"""
    plate = plate_tex('mapa', dark=.75)
    base = ''.join(f'<path d="{d}" fill="#101a44" stroke="#2a3a80" stroke-width="2"/>' for d in MAPS['us'].values())
    lays = [L(base, 0, 'fade', .5)]
    for st, col, ti in states:
        lays.append(L(f'<path d="{MAPS["us"][st]}" fill="{col}" stroke="#ffffff" stroke-width="3" filter="url(#glow2)"/>', ti, 'fade', .4))
    for k, txt, ti in pins:
        x, y = MAPS['us_pts'][k]
        dx = -1 if x > 1200 else 1
        lays.append(L(f'<g><circle cx="{x}" cy="{y}" r="14" fill="#ffe14d" filter="url(#glow)"/><path d="M{x},{y} L{x+dx*80},{y-90} H{x+dx*420}" stroke="#ffe14d" stroke-width="4" fill="none"/>'
                      f'<text x="{x+dx*96}" y="{y-106}" text-anchor="{"end" if dx<0 else "start"}" font-family="Sora" font-weight="800" font-size="42" fill="#f4f1ff">{txt}</text></g>', ti, 'pop'))
    if label: lays.append(L(f'<text x="960" y="120" text-anchor="middle" font-family="League Gothic" font-size="100" fill="#f4f1ff">{label}</text>', .2, 'up'))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.08, (.5, .5), (.5, .5)), flash=flash, name=name, hud=hud)

def worldmap(t0, t1, hl=(), label='', flash=False, name='', hud=None, cam_=(1.0, 1.06, (.5, .5), (.5, .5))):
    """hl: [(iso_num, color, t_in, texto, clave_punto, (dx, dy))]"""
    plate = plate_tex('mapa', dark=.75)
    base = ''.join(f'<path d="{d}" fill="#0f1844" stroke="#22307a" stroke-width="1.2"/>' for d in MAPS['world'].values())
    lays = [L(base, 0, 'fade', .5)]
    for item in hl:
        iso, col, ti, txt, pt = item[:5]; off = item[5] if len(item) > 5 else (0, -120)
        lays.append(L(f'<path d="{MAPS["world"][iso]}" fill="{col}" stroke="#fff" stroke-width="2" filter="url(#glow2)"/>', ti, 'fade', .4))
        if txt:
            x, y = MAPS['world_pts'][pt]; bx, by = x + off[0], y + off[1]; bw = len(txt) * 24 + 40
            lays.append(L(f'<g><path d="M{x},{y} L{bx+bw/2},{by+30}" stroke="{col}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="7" fill="{col}"/><rect x="{bx}" y="{by}" width="{bw}" height="60" rx="12" fill="#070a1c" stroke="{col}" stroke-width="3"/><text x="{bx+bw/2}" y="{by+42}" text-anchor="middle" font-family="Sora" font-weight="800" font-size="32" fill="#f4f1ff">{txt}</text></g>', ti + .2, 'pop'))
    if label: lays.append(L(f'<text x="960" y="1000" text-anchor="middle" font-family="League Gothic" font-size="90" fill="#f4f1ff">{label}</text>', .3, 'up'))
    return Shot(t0, t1, plate, lays, cam=cam_, flash=flash, name=name, hud=hud)

for _n, _k in (('frmap', 'Mapa de Francia'), ('usmap', 'Mapa de EE. UU.'), ('worldmap', 'Mapa del mundo')):
    KIND_ES[_n] = _k; globals()[_n] = _kind(globals()[_n], _n)
KIND_ES['neon'] = 'Ícono neón + frase'; KIND_ES['film'] = 'Película vieja con número'

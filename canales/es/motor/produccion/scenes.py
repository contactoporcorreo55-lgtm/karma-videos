# Biblioteca de cenas Bem Feito (fundos, objetos e fábricas de planos)
from engine import *
import json as _json, re
MAPS = _json.load(open(os.path.join(HERE, 'maps_es.json')))
R = random.Random(21)

# ------------------------------------------------------------------ objetos SVG
def ybox(x, y, s=1, op=1):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><rect x="0" y="0" width="120" height="70" rx="6" fill="#f2c230"/>'
            f'<rect x="0" y="0" width="120" height="12" fill="#ffd95a"/><rect x="18" y="24" width="84" height="28" rx="4" fill="#6b3a1e"/>'
            f'<circle cx="40" cy="38" r="8" fill="#a0612f"/><circle cx="60" cy="38" r="8" fill="#a0612f"/><circle cx="80" cy="38" r="8" fill="#a0612f"/></g>')
def bombom(x, y, s=1, col='#8a4a22', wrap='#f2c230'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46,-10 l-26,-18 l6,28 l-6,28 l26,-18z M46,-10 l26,-18 l-6,28 l6,28 l-26,-18z" fill="{wrap}"/>'
            f'<ellipse cx="0" cy="0" rx="48" ry="34" fill="{wrap}"/><ellipse cx="0" cy="0" rx="34" ry="24" fill="{col}" opacity=".9"/></g>')
def cacau_pod(x, y, s=1, rot=0, col='#d98b2b'):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="26" ry="52" fill="{col}"/>'
            f'<path d="M-10,-48 Q-14,0 -10,48 M10,-48 Q14,0 10,48 M0,-52 L0,52" stroke="#000" stroke-opacity=".18" stroke-width="3" fill="none"/></g>')
def egg(x, y, s=1, col='#7a3b8f', bow='#f2c230'):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-70 C40,-70 52,-10 52,20 C52,55 28,74 0,74 C-28,74 -52,55 -52,20 C-52,-10 -40,-70 0,-70z" fill="{col}"/>'
            f'<path d="M-52,10 L52,10" stroke="{bow}" stroke-width="10"/><circle cx="0" cy="10" r="10" fill="{bow}"/></g>')
def bubble(x, y, text, w=None, size=46, fill='#fff1e0', col='#141414', tail='left'):
    w = w or max(160, int(len(text) * size * 0.74) + 70); h = int(size * 1.9)
    tx = x + 40 if tail == 'left' else x + w - 40
    return (f'<g filter="url(#glow2)" opacity=".0"></g><g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{fill}"/>'
            f'<path d="M{tx},{y+h-2} l{18 if tail=="left" else -18},34 l12,-34z" fill="{fill}"/>'
            f'<text x="{x+w/2}" y="{y+h*0.66}" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="{size}" fill="{col}">{text}</text></g>')
def thought(x, y, text, size=42):
    w = max(200, int(len(text) * size * 0.74) + 90); h = int(size * 2.0)
    return (f'<g><ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="#fff1e0"/><circle cx="{x+40}" cy="{y+h+18}" r="14" fill="#fff1e0"/><circle cx="{x+18}" cy="{y+h+46}" r="8" fill="#fff1e0"/>'
            f'<text x="{x+w/2}" y="{y+h*0.64}" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="{size}" fill="#141414">{text}</text></g>')
def qmark(x, y, s=1, col='#ffcb2e'):
    return f'<text x="{x}" y="{y}" font-family="YLT Display" font-size="{int(140*s)}" fill="{col}" filter="url(#glow)">?</text>'
def sweat(x, y): return f'<path d="M{x},{y} q-14,26 0,38 q14,-12 0,-38z" fill="#9fe7ff" stroke="#141414" stroke-width="2"/>'
def tray(): return '<g><rect x="6" y="-176" width="58" height="10" rx="3" fill="#8a5a2e"/><circle cx="18" cy="-182" r="5" fill="#ff8fb8"/><circle cx="32" cy="-182" r="5" fill="#ffb3ba"/><circle cx="46" cy="-182" r="5" fill="#ffd95a"/></g>'
def held_box(s=0.42): return f'<g transform="translate(22,-190) scale({s})">' + ybox(0, 0, 1) + '</g>'
def tophat(): return '<rect x="-18" y="-262" width="44" height="12" rx="2" fill="#1a1a1a"/><rect x="-10" y="-296" width="28" height="36" rx="3" fill="#1a1a1a"/>'
def glasses(): return '<path d="M8,-226 h12 M22,-226 h10" stroke="#ff8a96" stroke-width="2.5"/>'
def tie(col='#ff3448'): return f'<path d="M2,-186 l4,0 l3,26 l-5,6 l-5,-6z" fill="{col}"/>'
def blindfold(): return '<rect x="-21" y="-232" width="50" height="9" rx="3" fill="#ffcb2e"/>'

from fondos_es import *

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
    if kk not in _plates:
        import fondos_es as _fe; _fe.R2.seed(str(kk))
        _plates[kk] = plate_from_svg(fn(*a, **k), amt, blur)
    return _plates[kk]

BGS = {'street': (bg_street, {}), 'street_rent': (bg_street, {'rent': True}), 'street_plain': (bg_street, {'store': False}), 'highway': (bg_highway, {}),
       'office': (bg_office, {'title': 'VENTAS', 'chart': (('', 5, '#1CB5A6'), ('', 4.2, '#ff8a96'), ('', 3.1, '#ff3448'), ('', 2, '#c4142a'))}), 'drive': (bg_drive, {}), 'kitchen': (bg_kitchen, {}), 'court': (bg_court, {}), 'home': (bg_home, {}),
       'china': (bg_china, {}), 'counter': (bg_counter, {}), 'stage': (bg_stage, {}), 'roof': (bg_roof, {}), 'roof_closed': (bg_roof, {'closed': True}), 'roof_night': (bg_roof, {'night': True}), 'dining': (bg_dining, {}), 'delivery': (bg_delivery, {})}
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

def closeup(t0, t1, bg='counter', expr='focus', shirt=GREEN, neural=False, hud=None, svg=(), flash=False, look=0.0, name=''):
    plate = bgplate(bg, blur=24)
    lays = []
    neu = make_neural(14, 960, 560, 300, 180, 520) if neural else None
    cache = {}
    def f(img, lt, dur):
        bl = (lt % 2.7) < 0.12
        g = min(1.0, max(0, (lt - 0.2) / 1.4)) if neural else 0
        gi = int(g * 36)
        key = (bl, gi, round(look * ease(min(1, lt / 1.0)) * 40) / 40)
        if key not in cache:
            body = bust(960, 600, 290, shirt, expr, blink=bl, look=key[2]) + (neural_svg(neu, gi / 36, 3.2, 6) if neural and gi else '')
            cache[key] = svg_layer(body)
        t = cache[key]; bob = 4 * math.sin(lt * 2)
        blend(img, t['img'], t['x'], t['y'] + bob)
    lays.append(Fn(f))
    for item in svg:
        s, ti, an = (item + (0, 'pop'))[:3] if isinstance(item, tuple) else (item, 0, 'pop')
        lays.append(L(s, ti, an))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .48)), hud=hud, flash=flash, name=name)

def paper(t0, t1, kicker, title, items=(), flash=True, name=''):
    body = (f'<text x="960" y="250" text-anchor="middle" font-family="YLT Display" font-size="96" fill="#141414">{kicker}</text>')
    plate = plate_tex('papel')
    lays = [L(body, 0.1, 'focus', .6),
            L(f'<text x="960" y="380" text-anchor="middle" font-family="YLT Display" font-size="110" fill="#c4142a">{title}</text>', .55, 'up', .4)]
    for s, ti in items: lays.append(L(s, ti, 'pop'))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.07, (.5, .48), (.5, .5)), flash=flash, name=name)

def film(t0, t1, big, sub='', tl='', tr='', flash=True, name=''):
    plate = plate_tex('filme')
    import mg as _mg
    lays = [_mg.Rays(960, 560, t_in=.1, amt=.22, col=(120, 150, 255), r=900), _rollnum(big, 960, 650, 400 if len(big) <= 8 else 300, '#fff1e0', .15)]
    if sub: lays.append(L(f'<text x="960" y="800" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="44" letter-spacing="10" fill="#e3c6bf">{sub}</text>', .6, 'up'))
    if tl: lays.append(L(f'<text x="150" y="140" font-family="Barlow Condensed" font-weight="700" font-size="34" letter-spacing="3" fill="#fff1e0">▶ {tl}</text>', 0, 'fade'))
    if tr: lays.append(L(f'<text x="1770" y="140" text-anchor="end" font-family="Barlow Condensed" font-weight="700" font-size="34" letter-spacing="3" fill="#fff1e0">{tr}</text>', 0, 'fade'))
    def glitch(img, lt, dur):
        if int(lt * 30) % 37 < 2:
            y = int((lt * 977) % 1100); img[y:y + 6] = np.roll(img[y:y + 6], 30, axis=1)
    lays.append(Fn(glitch))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)
    ex = Fn(lambda fr, lt, d: _mg.exit_blur(fr, lt, d), world=False); ex.exitb = True; sh.screen.append(ex); return sh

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
    'cacao': '<ellipse cx="140" cy="145" rx="70" ry="115"/><path d="M110 40 Q100 145 110 250 M170 40 Q180 145 170 250"/>',
}
def neon(t0, t1, icon, l1, l2, col2=MENTA, flash=False, name=''):
    plate = plate_tex('mapa', dark=.6)
    ic = f'<g transform="translate(260,250) scale(2)" fill="none" stroke="#ff3448" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)">{ICONS[icon]}</g>'
    lays = [__import__('mg').Rays(540, 530, t_in=.1, amt=.3, r=650), L(ic, .05, 'wipe', .7),
            L(f'<text x="900" y="430" font-family="YLT Display" font-size="{min(104, int(960/(max(1,len(l1))*0.47)))}" fill="#fff1e0">{l1}</text>', .35, 'up', .4),
            L(f'<text x="900" y="580" font-family="YLT Display" font-size="{min(104, int(960/(max(1,len(l2))*0.47)))}" fill="{col2}">{l2}</text>', .9, 'up', .4)]
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.52, .5)), flash=flash, name=name)

def _rollnum(big, x, ybase, size, col, t_in, dur=.9):
    """Número grande que cuenta desde 0 (motion graphics) y luego queda fijo; texto sin cifra entra con golpe."""
    import mg as _mg
    has = bool(_mg.NUM_RE.match(big)) and not re.search(r'\d{2}/\d{2}', big) and not big.startswith('AÑOS')
    kw = dict(glow=4, glowcol='#6a0a16' if col != '#fff1e0' else '#ff3448')
    def f(img, lt, d):
        if lt < t_in: return
        p = min(1.0, (lt - t_in) / dur)
        a = ease(min(1, (lt - t_in) / .15))
        if has:
            t, dx, dy, wc, hc = roll_tile(_mg.roll_text(big, p), big, 'anton', int(size * 1.1), col, 2, **kw)
            X, Y = x * 1.1 - wc / 2, ybase * 1.1 - hc * .82
            blend(img, t, X + dx, Y + dy, a)
        else:
            t = text_tile(big, 'anton', int(size * 1.1), col, 2, **kw)
            s = 1.35 - .35 * ease(min(1, (lt - t_in) / .3))
            blend(img, t, x * 1.1 - t.shape[1] * s / 2, ybase * 1.1 - t.shape[0] * .82 - t.shape[0] * (s - 1) / 2, a, s)
    fn = Fn(f); fn.roll = (t_in, dur, has); return fn

def datacard(t0, t1, kicker, big, label, source, bigcol=CORAL, flash=False, name=''):
    plate = plate_tex('mapa')
    panel = (f'<rect x="560" y="210" width="800" height="640" rx="26" fill="#14070acc" stroke="#ff3448" stroke-width="3" filter="url(#glow)"/>')
    lays = [L(panel, 0, 'fade', .3),
            L(f'<g><rect x="{960-len(kicker)*11-30}" y="250" width="{len(kicker)*22+60}" height="56" rx="14" fill="#1c080c" stroke="#ff3448" stroke-width="3"/><text x="960" y="289" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="26" letter-spacing="3" fill="#fff1e0">{kicker}</text></g>', .1, 'pop'),
            __import__('mg').Rays(960, 500, t_in=.3, amt=.32, r=700),
            _rollnum(big, 960, 560, 220 if len(big) <= 6 else 160, bigcol, .35),
            __import__('mg').HandCircle(960, 500, min(380, 60 + len(big) * 42), 120, t_in=1.45, seed=len(big)),
            L(f'<text x="960" y="650" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="{min(38, int((730 / max(1, len(label)) - 2) / .6))}" letter-spacing="2" fill="#fff1e0">{label}</text>', .7, 'up'),
            L(f'<g><rect x="{960-max(300,len(source)*8.6+34)}" y="700" width="{2*max(300,len(source)*8.6+34)}" height="80" rx="14" fill="#3c0a12aa" stroke="#ff3448" stroke-width="3"/><text x="960" y="752" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="26" letter-spacing="1" fill="#ffd9dc">{source}</text></g>', 1.0, 'up')]
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)

def bars(t0, t1, title, data, source='', unit='', flash=False, name='', grow=1.2):
    """data: [(label, value, color)] barras isométricas que crescem."""
    plate = plate_tex('mapa')
    lays = [L(f'<rect x="200" y="150" width="1520" height="760" rx="26" fill="#14070acc" stroke="#ff3448" stroke-width="3" filter="url(#glow)"/>', 0, 'fade'),
            L(f'<text x="960" y="240" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="46" letter-spacing="6" fill="#fff1e0">{title}</text>', .1, 'up')]
    if source: lays.append(L(f'<text x="960" y="880" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="26" fill="#ff9aa2">{source}</text>', 1.0, 'up'))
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
            if k not in tiles: tiles[k] = text_tile(lab, 'sgb', 36, '#ffcb2e')
            if kv not in tiles:
                sz = 70
                while sz > 30 and text_tile(vtxt, 'anton', sz, '#fff1e0').shape[1] > gap * 1.1 * .88: sz -= 4
                tiles[kv] = text_tile(vtxt, 'anton', sz, '#fff1e0')
            lt_, vt_ = tiles[k], tiles[kv]
            blend(img, lt_, x + w / 2 - lt_.shape[1] / 2, yb + 18)
            if p > .6: blend(img, vt_, x + w / 2 - vt_.shape[1] / 2 + d / 2, yb - hh - d - vt_.shape[0] - 6, ease((p - .6) / .4))
    lays.append(Fn(f))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.04, (.5, .5), (.5, .5)), flash=flash, name=name)

def linechart(t0, t1, title, pts, labels, source='', col=CORAL, flash=False, name='', marks=()):
    """pts: valores normalizados 0..1; labels: rótulos x; marks: [(idx, texto)]."""
    plate = plate_tex('mapa')
    lays = [L('<rect x="200" y="150" width="1520" height="760" rx="26" fill="#14070acc" stroke="#ff3448" stroke-width="3" filter="url(#glow)"/>', 0, 'fade'),
            L(f'<text x="960" y="240" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="46" letter-spacing="6" fill="#fff1e0">{title}</text>', .1, 'up'),
            L('<path d="M300,800 H1640 M300,300 V800" stroke="#ff8a96" stroke-opacity=".4" stroke-width="3"/>' + ''.join(f'<text x="{300+i*1340/(len(labels)-1)}" y="850" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="28" fill="#e3c6bf">{l}</text>' for i, l in enumerate(labels)), .1, 'fade')]
    if source: lays.append(L(f'<text x="960" y="895" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="24" fill="#ff9aa2">{source}</text>', 1.2, 'up'))
    P_ = [((300 + i * 1340 / (len(pts) - 1)) * 1.1, (800 - 460 * v) * 1.1) for i, v in enumerate(pts)]
    c = tuple(int(x) for x in hexrgb(col)[::-1])
    mt = {i: text_tile(t, 'sgb', 38, '#fff1e0', 2) for i, t in marks}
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
        lab, big, small, c = d; bc = '#1CB5A6' if c == 'g' else '#ff3448'
        fb = min(118, int(410 / (max(1, len(big)) * .47))); fs = min(24, int((420 / max(1, len(small)) - 2) / .6)); fl = min(28, int((420 / max(1, len(lab)) - 3) / .6))
        fill = '#06231fcc' if c == 'g' else '#2a0c10cc'
        return L(f'<g><rect x="{x}" y="300" width="460" height="330" rx="22" fill="{fill}" stroke="{bc}" stroke-width="3" filter="url(#glow2)"/>'
                 f'<text x="{x+230}" y="370" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="{fl}" letter-spacing="3" fill="{bc}">{lab}</text>'
                 f'<text x="{x+230}" y="{470 + fb * .34:.0f}" text-anchor="middle" font-family="YLT Display" font-size="{fb}" fill="#fff1e0">{big}</text>'
                 f'<text x="{x+230}" y="580" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="{fs}" letter-spacing="2" fill="#e3c6bf">{small}</text></g>', ti, 'pop')
    lays = []
    if title: lays.append(L(f'<text x="960" y="170" text-anchor="middle" font-family="YLT Display" font-size="92" fill="#fff1e0" filter="url(#glow2)">{title}</text>', 0, 'focus', .6))
    if kicker: lays.append(L(f'<text x="960" y="240" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="26" letter-spacing="6" fill="#e3c6bf">{kicker}</text>', .3, 'fade'))
    import mg as _mg
    lays += [card(150, left, .4), card(1310, right, 1.0), _mg.HandCircle(1540, 465, 290, 205, t_in=1.7, seed=int(t0))]
    if mascot is not False:
        lays.append(Stander(960, 960, 1.6, GREEN, face=mascot or 'sly', arm='down'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.04, (.5, .5), (.5, .5)), flash=flash, name=name)
    if sub: sh.screen.append(Layer({'img': text_tile(sub, 'sgb', 34, '#fff1e0'), 'x': 0, 'y': 0}, 0, 'fade', world=False))
    return sh

def title_card(t0, t1, text, bg='street_plain', flash=False, name=''):
    import mg as _mg
    sh = Shot(t0, t1, bgplate(bg, blur=20), [], cam=(1.04, 1.0, (.5, .5), (.5, .5)), hud={'title': (text, 0.05)}, flash=flash, name=name)
    ex = Fn(lambda fr, lt, d: _mg.exit_blur(fr, lt, d), world=False); ex.exitb = True; sh.screen.append(ex); return sh

def real_slot(t0, t1, num, fname, desc, overlay=None, name=''):
    """Marcador do material do editor + overlay de texto (que também sai como MOV com alfa)."""
    base = np.zeros((WH, WW, 3), np.uint8); base[:] = (28, 12, 22)
    cv2.rectangle(base, (60, 60), (WW - 60, WH - 60), (46, 203, 255), 4, cv2.LINE_AA)
    t1_ = text_tile(f'MATERIAL DEL EDITOR  {num}', 'mont', 52, '#ffb3ba', 4, var='ExtraBold')
    t2_ = text_tile(fname, 'sgb', 40, '#fff1e0')
    blend(base, t1_, WW / 2 - t1_.shape[1] / 2, 200); blend(base, t2_, WW / 2 - t2_.shape[1] / 2, 300)
    words = desc.split(); lines = []; cur = ''
    for w_ in words:
        if len(cur) + len(w_) > 58: lines.append(cur); cur = w_
        else: cur = (cur + ' ' + w_).strip()
    lines.append(cur)
    for i, ln in enumerate(lines[:4]):
        t = text_tile(ln, 'sg', 34, '#e3c6bf'); blend(base, t, WW / 2 - t.shape[1] / 2, 400 + i * 52)
    sh = Shot(t0, t1, base, [], cam=(1.0, 1.0, (.5, .5), (.5, .5)), name=name or f'real{num}')
    sh.real = (num, fname)
    if overlay: sh.screen += overlay
    return sh

# ------------------------------------------------------------------ overlays (screen space) para material real
def ov_text(txt, y=540, size=190, col='#fff1e0', t_in=.1, anim='focus', font_='anton', glow=0, shadow=14):
    t = text_tile(txt, font_, size, col, 2, glow=glow, shadow=shadow)
    return Layer({'img': t, 'x': 960 - t.shape[1] / 2, 'y': y - t.shape[0] / 2}, t_in, anim, .55 if anim.startswith('focus') else .35, world=False)
def ov_sticker(txt, x, y, bg=LIMA, col='#141414', t_in=.6, rot=-6, size=58):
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
        if kind == 'x': body = f'<circle cx="0" cy="0" r="{s*0.42}" fill="none" stroke="#fff" stroke-width="{s*0.07}"/><path d="M{-s*.2},{-s*.2} L{s*.2},{s*.2} M{s*.2},{-s*.2} L{-s*.2},{s*.2}" stroke="#ff3448" stroke-width="{s*0.09}" stroke-linecap="round"/>'
        elif kind == 'check': body = f'<circle cx="0" cy="0" r="{s*0.42}" fill="none" stroke="#fff" stroke-width="{s*0.07}"/><path d="M{-s*.2},0 L{-s*.05},{s*.15} L{s*.22},{-s*.17}" stroke="#ff3448" stroke-width="{s*0.09}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == 'arrow': body = f'<path d="M{-s*.6},0 H{s*.45}" stroke="#fff" stroke-width="{s*0.07}" stroke-linecap="round"/><path d="M{s*.2},{-s*.25} L{s*.5},0 L{s*.2},{s*.25}" stroke="#fff" stroke-width="{s*0.07}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        elif kind == 'q': body = f'<text x="0" y="{s*.35}" text-anchor="middle" font-family="YLT Display" font-size="{s}" fill="#ffcb2e">?</text>'
        elif kind == 'circle': body = f'<ellipse cx="0" cy="0" rx="{s*.9}" ry="{s*.55}" fill="none" stroke="#ffcb2e" stroke-width="{s*0.05}" stroke-dasharray="1 0"/>'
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
        body = ('<g transform="translate(960,860)"><rect x="-300" y="-66" width="600" height="132" rx="66" fill="#ff3448"/>'
                '<text x="40" y="22" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="56" letter-spacing="4" fill="#fff">SUSCRÍBETE</text>'
                '<path d="M-250,-26 l50,26 l-50,26z" fill="#fff"/></g>')
    else:
        body = ('<g transform="translate(960,860)"><rect x="-320" y="-66" width="660" height="132" rx="66" fill="#1c080c" stroke="#ff3448" stroke-width="5"/>'
                '<text x="60" y="20" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="50" letter-spacing="3" fill="#ffb3ba">COMENTA AQUÍ</text>'
                '<path d="M-280,-34 h80 a12,12 0 0 1 12,12 v40 a12,12 0 0 1 -12,12 h-50 l-20,18 v-18 h-10 a12,12 0 0 1 -12,-12 v-40 a12,12 0 0 1 12,-12z" fill="#ffb3ba"/></g>')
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
           'stage_cards': 'Escenario con tarjetas', 'usmap': 'Mapa de EE. UU.', 'chinamap': 'Mapa de China', 'mexmap': 'Mapa de México', 'worldmap': 'Mapamundi', 'prmap': 'Mapa de Puerto Rico', 'title_card': 'Título en pantalla', 'real_slot': 'MATERIAL DEL EDITOR'}
for _n in list(KIND_ES):
    if _n in globals(): globals()[_n] = _kind(globals()[_n], _n)

# ======================= estilo do editor: fundos crema / negro / cuadrícula com recortes =======================
def bg_grid():
    o = '<rect width="1920" height="1080" fill="#0e0507"/><rect width="1920" height="560" fill="#1c070c"/>'
    o += '<circle cx="960" cy="560" r="420" fill="url(#neon)" opacity=".6"/>'
    for i in range(-14, 15):
        o += f'<line x1="{960+i*40}" y1="560" x2="{960+i*260}" y2="1080" stroke="#ff3448" stroke-opacity=".55" stroke-width="2"/>'
    y = 560; d = 8
    while y < 1080:
        o += f'<line x1="0" y1="{y:.0f}" x2="1920" y2="{y:.0f}" stroke="#ff3448" stroke-opacity=".5" stroke-width="2"/>'; y += d; d *= 1.32
    o += '<line x1="0" y1="560" x2="1920" y2="560" stroke="#ffb3ba" stroke-width="3" filter="url(#glow)"/>'
    o += ''.join(f'<circle cx="{R.uniform(0,1920):.0f}" cy="{R.uniform(0,520):.0f}" r="{R.uniform(1,2.2):.1f}" fill="#fff1e0" opacity="{R.uniform(.3,.8):.2f}"/>' for _ in range(90))
    return o
BGS['grid'] = (bg_grid, {})

def board(t0, t1, bg='papel', title='', kicker='', slots=(), texts=(), stickers=(), flash=False, name=''):
    """Composição tipo editor: fundo (papel/mapa/grid/stage) + recortes PNG do editor (placeholders) + números/texto.
    slots: [(x, y, w, h, arquivo, t_in)] ; texts: [(svg, t_in, anim)] ; stickers: [(txt, x, y, t_in)] (coords 1920x1080)"""
    if bg in ('papel', 'mapa', 'filme'): plate = plate_tex(bg, dark=.55 if bg == 'mapa' else 1.0)
    else: plate = bgplate(bg)
    ink = '#141414' if bg == 'papel' else '#fff1e0'
    lays = []
    if title: lays.append(L(f'<text x="960" y="{170 if kicker else 190}" text-anchor="middle" font-family="YLT Display" font-size="96" fill="{ink}">{title}</text>', .05, 'focus', .6))
    if kicker: lays.append(L(f'<text x="960" y="245" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="30" letter-spacing="6" fill="{"#c4142a" if bg=="papel" else "#ffb3ba"}">{kicker}</text>', .3, 'fade'))
    for (x, y, w, h, fname, ti) in slots:
        sh = ('rgba(0,0,0,.25)')
        lays.append(L(f'<g><rect x="{x+10}" y="{y+14}" width="{w}" height="{h}" rx="10" fill="#000" opacity=".22"/>'
                      f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{"#fff8ee" if bg=="papel" else "#2a0a12"}" stroke="{"#b39a8a" if bg=="papel" else "#ff8a96"}" stroke-width="4" stroke-dasharray="18 12"/>'
                      f'<text x="{x+w/2}" y="{y+h/2-10}" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="26" fill="{"#7a5a52" if bg=="papel" else "#ffb3ba"}">RECORTE PNG DEL EDITOR</text>'
                      f'<text x="{x+w/2}" y="{y+h/2+30}" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="24" fill="{"#7a5a52" if bg=="papel" else "#e3c6bf"}">{fname}</text></g>', ti, 'pop'))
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
def bigtxt(x, y, txt, size=200, col='#141414', font_='YLT Display'):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{font_}" font-size="{size}" fill="{col}">{txt}</text>'


# ======================= mapas Ya Les Tocó =======================
def _pin(x, y, label, col='#ffcb2e', t=.6, dx=120, dy=-120, size=46):
    return L(f'<g><circle cx="{x}" cy="{y}" r="14" fill="{col}" filter="url(#glow)"/><circle cx="{x}" cy="{y}" r="40" fill="none" stroke="{col}" stroke-width="4"/>'
             f'<path d="M{x},{y} L{x+dx},{y+dy} H{x+dx+(380 if dx>0 else -380)}" stroke="{col}" stroke-width="4" fill="none"/>'
             f'<text x="{x+dx+(20 if dx>0 else -20)}" y="{y+dy-18}" text-anchor="{"start" if dx>0 else "end"}" font-family="Barlow Condensed" font-weight="700" font-size="{size}" fill="#fff1e0" letter-spacing="3">{label}</text></g>', t, 'pop')

def usmap(t0, t1, hi=(), pins=(), dots=0, dots_col='#ff3448', flash=False, name='', hud=None, cam_=None):
    """hi: estados resaltados [(nombre, color)]; pins: [(clave_o_xy, etiqueta, color)]; dots: puntitos (restaurantes) que aparecen."""
    plate = plate_tex('mapa', dark=.7)
    hs = dict(hi)
    body = ''.join(f'<path d="{s_["d"]}" fill="{hs.get(s_["name"], "#2a0f14")}" stroke="#5a1a26" stroke-width="1.5"/>' for s_ in MAPS['us_states'])
    lays = [L(body, 0, 'fade', .4)]
    if dots:
        rr = random.Random(5); pts = []
        allp = ' '.join(s_['d'] for s_ in MAPS['us_states'])
        import re as _re
        nums = [float(v) for v in _re.findall(r'-?\d+\.?\d*', allp)]
        xy = list(zip(nums[0::2], nums[1::2]))
        for i in range(dots):
            x, y = rr.choice(xy); pts.append((x + rr.uniform(-25, 25), y + rr.uniform(-25, 25)))
        def f(img, lt, dur, pts=pts):
            n = int(len(pts) * min(1, max(0, (lt - .3) / 1.2)))
            c = tuple(int(v) for v in hexrgb(dots_col)[::-1])
            for (x, y) in pts[:n]: cv2.circle(img, (int(x * 1.1), int(y * 1.1)), 5, c, -1, cv2.LINE_AA)
        lays.append(Fn(f))
    P_ = MAPS['us_pins']
    for i, (k, lab, col) in enumerate(pins):
        x, y = P_[k] if isinstance(k, str) else k
        lays.append(_pin(x, y, lab, col, t=.6 + .5 * i, dx=120 if i % 2 == 0 else -120, dy=-120 if i % 2 == 0 else 120))
        import mg as _mg; lays.append(_mg.PinPulse(x, y, .6 + .5 * i))
    return Shot(t0, t1, plate, lays, cam=cam_ or (1.0, 1.1, (.5, .5), (.52, .52)), flash=flash, name=name, hud=hud)

def chinamap(t0, t1, label='CHINA', dots=0, flash=False, name='', hud=None):
    plate = plate_tex('mapa', dark=.7)
    nb = ''.join(f'<path d="{d}" fill="#1a0a0d" stroke="#3a141c" stroke-width="2"/>' for d in MAPS['china_nb'])
    lays = [L(nb, 0, 'fade'), L(f'<path d="{MAPS["china"]}" fill="#3a0f18" stroke="#ff3448" stroke-width="4" filter="url(#glow2)"/>', .1, 'fade', .5)]
    if dots:
        rr = random.Random(8)
        import re as _re
        nums = [float(v) for v in _re.findall(r'-?\d+\.?\d*', MAPS['china'])]; xy = list(zip(nums[0::2], nums[1::2]))
        cx = sum(x for x, _ in xy) / len(xy); cy = sum(y for _, y in xy) / len(xy)
        pts = []
        while len(pts) < dots:
            x, y = rr.choice(xy); t = rr.uniform(.05, 1); pts.append((cx + (x - cx) * t + 60, cy + (y - cy) * t + 40))
        def f(img, lt, dur, pts=pts):
            n = int(len(pts) * min(1, max(0, (lt - .4) / max(1.0, dur * .6))))
            for (x, y) in pts[:n]: cv2.circle(img, (int(x * 1.1), int(y * 1.1)), 4, (46, 203, 255), -1, cv2.LINE_AA)
        lays.append(Fn(f))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.12, (.5, .5), (.55, .55)), flash=flash, name=name, hud=hud)

def mexmap(t0, t1, pins=(), flash=False, name='', hud=None):
    plate = plate_tex('mapa', dark=.7)
    nb = ''.join(f'<path d="{d}" fill="#1a0a0d" stroke="#3a141c" stroke-width="2"/>' for d in MAPS['mexico_nb'])
    lays = [L(nb, 0, 'fade'), L(f'<path d="{MAPS["mexico"]}" fill="#3a0f18" stroke="#ff3448" stroke-width="4" filter="url(#glow2)"/>', .1, 'fade', .5)]
    for k, lab, col in pins:
        x, y = MAPS['mx_pins'][k]; lays.append(_pin(x, y, lab, col, dx=140 if x < 1100 else -140))
        import mg as _mg; lays.append(_mg.PinPulse(x, y))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.15, (.5, .5), (.5, .45)), flash=flash, name=name, hud=hud)

def prmap(t0, t1, flash=False, name='', hud=None, closed=True):
    plate = plate_tex('mapa', dark=.6)
    lays = [L(f'<path d="{MAPS["puertorico"]}" fill="#3a0f18" stroke="#ff3448" stroke-width="5" filter="url(#glow2)"/>', 0, 'fade', .5),
            L('<text x="960" y="250" text-anchor="middle" font-family="YLT Display" font-size="110" fill="#fff1e0">PUERTO RICO</text>', .2, 'focus', .6)]
    if closed:
        lays.append(L('<g transform="rotate(-8 960 860)"><rect x="680" y="800" width="560" height="120" fill="#ff3448"/><text x="960" y="885" text-anchor="middle" font-family="YLT Display" font-size="86" fill="#fff1e0">CERRADO</text></g>', .9, 'stamp'))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.08, (.5, .5), (.5, .5)), flash=flash, name=name, hud=hud)

def worldmap(t0, t1, hi=(), pins=(), flash=False, name='', hud=None):
    plate = plate_tex('mapa', dark=.45)
    hs = dict(hi)
    body = ''.join(f'<path d="{c["d"]}" fill="{hs.get(c["n"], "#2a0f14")}" stroke="#4a1622" stroke-width="1"/>' for c in MAPS['world'] if c['d'])
    lays = [L(body, 0, 'fade', .4)]
    import mg as _mg
    pts = []
    for i, (k, lab, col) in enumerate(pins):
        x, y = MAPS['world_pins'][k]; pts.append((x, y))
        lays.append(_pin(x, y, lab, col, t=.5 + .45 * i, dx=100 if x < 1200 else -100, dy=-90, size=40)); lays.append(_mg.PinPulse(x, y, .5 + .45 * i))
    if len(pts) > 1: lays.append(_mg.Route(pts, t_in=.6 + .45 * len(pts), dur=1.1))
    return Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .5)), flash=flash, name=name, hud=hud)

def mascot_scene(t0, t1, title='', kicker='', expr='smug', left=None, right=None, flash=False, name=''):
    """Escenario con la mascota Tocó (flecha) que rebota; tarjetas opcionales."""
    sh = stage_cards(t0, t1, left, right, title, kicker, flash=flash, name=name, mascot=False) if left else Shot(t0, t1, bgplate('stage'), [], cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, name=name)
    if not left and title:
        sh.layers.append(L(f'<text x="960" y="200" text-anchor="middle" font-family="YLT Display" font-size="110" fill="#fff1e0" filter="url(#glow2)">{title}</text>', 0, 'focus', .6))
        if kicker: sh.layers.append(L(f'<text x="960" y="265" text-anchor="middle" font-family="IBM Plex Mono" font-weight="600" font-size="28" letter-spacing="5" fill="#e3c6bf">{kicker}</text>', .3, 'fade'))
    import mg as _mg
    sh.layers.append(_mg.Rays(960, 700, t_in=.15, amt=.3))
    mas = svg_layer(arrow_mascot(860, 760, 1.15, expr))
    sh.layers.append(Layer(mas, .25, 'popbob', .45, drift=(0, 0)))
    sh.kind = 'mascot'
    return sh
KIND_ES['mascot'] = 'Escenario con la mascota Tocó'
for _n in ('usmap', 'chinamap', 'mexmap', 'prmap', 'worldmap'):
    globals()[_n] = _kind(globals()[_n], _n)

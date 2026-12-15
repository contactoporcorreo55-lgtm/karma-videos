# Cenas extras para Doritos (e reutilizáveis): corredor de salgadinhos, restaurante anos 60, cozinha anos 50, Wall Street, mapas EUA/Europa.
from scenes import *
AMAR = '#FFD23F'; TURQ = '#14B8A6'; VIOL = '#8B5CF6'

def chip(x, y, s=1, rot=0, col='#f0a23a'):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0,-60 Q8,-58 62,40 Q60,50 -60,46 Q-64,40 0,-60z" fill="{col}" stroke="#c26a1c" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="-14" cy="10" r="5" fill="#d9752a"/><circle cx="18" cy="24" r="4" fill="#d9752a"/><circle cx="4" cy="-18" r="4" fill="#d9752a"/></g>')
def bag(x, y, s=1, col='#e8452c', band='#1b1b1b', tri=True, op=1):
    zz = ''.join(f'L{-70+i*14},{-100 + (6 if i % 2 else 0)} ' for i in range(11))
    zb = ''.join(f'L{70-i*14},{100 - (6 if i % 2 else 0)} ' for i in range(11))
    t = f'<path d="M0,-30 L34,30 L-34,30z" fill="#f0a23a" stroke="#fff3" stroke-width="3"/>' if tri else ''
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><path d="M-70,-100 {zz} L70,-100 Q80,0 70,100 {zb} L-70,100 Q-80,0 -70,-100z" fill="{col}"/>'
            f'<rect x="-70" y="-62" width="140" height="26" fill="{band}" opacity=".8"/>{t}</g>')
def pricetag(x, y, s=1, price='R$ 21,99', sub='2x SEM JUROS', col='#ffffff', ink='#111'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-230" y="-120" width="460" height="240" rx="16" fill="{col}" stroke="#c9c9c9" stroke-width="4"/>'
            f'<rect x="-230" y="-120" width="460" height="56" rx="16" fill="#ffcf2e"/><text x="0" y="-80" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#111">SALGADINHO</text>'
            f'<text x="0" y="34" text-anchor="middle" font-family="Anton" font-size="110" fill="{ink}">{price}</text>'
            f'<text x="0" y="96" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#e8452c">{sub}</text></g>')
def phone(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-130" y="-250" width="260" height="500" rx="34" fill="#0c0f0e" stroke="#2c3a34" stroke-width="8"/>'
            f'<rect x="-112" y="-222" width="224" height="444" rx="14" fill="#13201c"/></g>')
def pen(x, y, s=1, rot=-20, col='#6ab7ff'):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-26" y="-180" width="52" height="300" rx="20" fill="#eef4f2"/><rect x="-26" y="-60" width="52" height="70" fill="{col}"/>'
            f'<rect x="-14" y="120" width="28" height="40" rx="6" fill="#b9c7c2"/><rect x="-20" y="-210" width="40" height="40" rx="8" fill="{col}"/></g>')
def cart(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="#cfeee0" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M-160,-120 h50 l40,190 h200 l40,-140 h-260"/><circle cx="-50" cy="110" r="18"/><circle cx="110" cy="110" r="18"/></g>')

def bg_aisle(sign='SALGADINHOS', fill=1.0, people=True):
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="0" width="1920" height="60" fill="#050b0a"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += f'<rect x="700" y="70" width="520" height="70" rx="10" fill="#0b1513" stroke="#FFD23F" stroke-width="4" filter="url(#glow)"/><text x="960" y="122" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#ffe680" letter-spacing="8">{sign}</text>'
    cols = ['#e8452c', '#f0a23a', '#2b6cb0', '#1f9e6e', '#7a3b8f', '#d4a017', '#c0392b']
    for r, y in enumerate((260, 430, 600)):
        o += f'<rect x="0" y="{y+92}" width="1920" height="14" fill="#2b4a3f"/>'
        for x in range(50, 1920, 118):
            if R.random() < fill: o += bag(x, y, .5, R.choice(cols), op=.85)
    o += ''.join(lamp(x, 0, 120) for x in (330, 1590))
    if people:
        for i, (x, f) in enumerate([(180, False), (1760, True)]):
            o += '<g filter="url(#blur3)">' + person(x, 905, 0.85, GREYS[i % 3], face="neutral", hood=False, rim=False, dim=0.3, flip=f) + '</g>'
    return o + f'<rect x="0" y="620" width="1920" height="200" fill="url(#haze)" opacity=".5"/>{parts(60,.45)}'

def bg_restaurant():
    o = '<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1500" cy="560" r="500" fill="url(#sun)"/>'
    o += '<g opacity=".5"><circle cx="300" cy="420" r="200" fill="none" stroke="#2a4a40" stroke-width="10"/>' + ''.join(f'<line x1="300" y1="420" x2="{300+200*math.cos(a/6*math.pi):.0f}" y2="{420+200*math.sin(a/6*math.pi):.0f}" stroke="#2a4a40" stroke-width="5"/>' for a in range(12)) + '</g>'
    o += '<rect x="620" y="360" width="900" height="300" fill="#d9c9a0" opacity=".85"/><path d="M600,360 L1070,250 L1540,360z" fill="#8a3a2a"/>'
    o += ''.join(f'<path d="M{680+i*170},660 v-150 a60,60 0 0 1 120,0 v150z" fill="#3a2418"/>' for i in range(5))
    o += '<rect x="820" y="282" width="500" height="64" rx="10" fill="#0b1513" stroke="#FFD23F" stroke-width="4" filter="url(#glow)"/><text x="1070" y="327" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="36" fill="#ffe680" letter-spacing="6">CASA DE FRITOS</text>'
    o += ''.join(f'<circle cx="{620+i*30}" cy="{372+8*math.sin(i*.7)}" r="6" fill="{["#FFD23F","#FF4F5E","#3DFFB0","#8B5CF6"][i%4]}" filter="url(#glow)"/>' for i in range(31))
    o += '<path d="M220,660 v-120 M200,600 h40 M260,590 v-40" stroke="#1d4a3a" stroke-width="26" stroke-linecap="round"/>'
    o += '<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="660" width="1920" height="420" fill="url(#ground)"/>'
    return o + parts(60, .45)

def bg_kitchen():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="720" width="1920" height="360" fill="url(#floor)"/>'
    o += '<rect x="1240" y="170" width="380" height="320" rx="8" fill="#0a1a2a"/><rect x="1258" y="188" width="344" height="284" fill="#102838"/><path d="M1430,188 v284 M1258,330 h344" stroke="#0a1a2a" stroke-width="10"/>'
    o += '<rect x="200" y="430" width="420" height="330" rx="14" fill="#e8e2d0"/><rect x="240" y="520" width="340" height="200" rx="10" fill="#2a2a2a"/><rect x="260" y="540" width="300" height="160" rx="8" fill="#ff8a3a" opacity=".55" filter="url(#glow)"/>'
    o += ''.join(f'<circle cx="{260+i*100}" cy="470" r="22" fill="#2a2a2a"/>' for i in range(4))
    o += '<rect x="760" y="740" width="640" height="22" rx="8" fill="#6a4a2e"/><path d="M800,762 v130 M1360,762 v130" stroke="#3a2418" stroke-width="16"/>'
    o += '<rect x="860" y="700" width="200" height="40" rx="6" fill="#b9b9b9"/>' + ''.join(chip(880 + i * 34, 712, .22, i * 30) for i in range(6))
    o += '<text x="1430" y="530" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#9dffd0" letter-spacing="6">CURITIBA</text>'
    o += lamp(960, 0, 90) + parts(40, .35)
    return o

def bg_wallst():
    o = '<rect width="1920" height="1080" fill="url(#nsky)"/>'
    x = -20
    while x < 1960:
        w = R.randint(110, 200); h = R.randint(300, 760)
        o += f'<rect x="{x}" y="{800-h}" width="{w}" height="{h}" fill="#10261f"/>'
        for wy in range(800 - h + 20, 790, 30):
            for wx in range(x + 14, x + w - 14, 24):
                if R.random() < .35: o += f'<rect x="{wx}" y="{wy}" width="10" height="14" fill="#f4f0b0" opacity="{R.uniform(.3,.8):.2f}"/>'
        x += w + R.randint(4, 20)
    o += '<rect x="0" y="800" width="1920" height="280" fill="url(#ground)"/>'
    o += '<rect x="0" y="830" width="1920" height="70" fill="#050b0a"/>' + ''.join(f'<text x="{40+i*380}" y="878" font-family="Montserrat" font-weight="800" font-size="34" fill="{"#3DFFB0" if i%2 else "#FF4F5E"}">{t}</text>' for i, t in enumerate(['PEP ▼ 2,1%', 'FUNDO ▲ 4 BI', 'PEP ▼ 0,8%', 'S&amp;P ▲ 0,4%', 'PEP ▲ 1,2%']))
    return o + parts(50, .4)

def bg_court_eu():
    return bg_aisle('PRODUTOS RETIRADOS', fill=.35, people=False)

BGS.update({'aisle_shelf': (bg_aisle, {'sign': 'A PRATELEIRA', 'fill': 0, 'people': False}), 'aisle': (bg_aisle, {}), 'aisle_low': (bg_aisle, {'fill': .4}), 'rest': (bg_restaurant, {}), 'kitchen': (bg_kitchen, {}), 'wallst': (bg_wallst, {}), 'aisle_empty': (bg_court_eu, {})})

def usmap(t0, t1, label='', sub='', flash=False, pins=()):
    plate = plate_tex('mapa', dark=.65)
    lays = [L(f'<path d="{MAPS["us"]}" fill="#13453a" stroke="#3dffb0" stroke-width="4" filter="url(#glow2)"/>', 0.05, 'fade', .5)]
    if label: lays.append(L(f'<g><rect x="660" y="880" width="600" height="90" rx="14" fill="#06201a" stroke="#FFD23F" stroke-width="3"/><text x="960" y="940" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="46" fill="#ffe680">{label}</text></g>', .5, 'up'))
    for i, (x, y, t) in enumerate(pins):
        lays.append(L(f'<g><circle cx="{x}" cy="{y}" r="14" fill="#FFD23F" filter="url(#glow)"/><text x="{x+24}" y="{y+12}" font-family="Montserrat" font-weight="800" font-size="34" fill="#f2fff8">{t}</text></g>', .6 + i * .35, 'pop'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.1, (.5, .5), (.5, .48)), flash=flash, hud={'corner': (sub, .2)} if sub else None)
    sh.kind = 'brmap'; return sh

def eumap(t0, t1, flash=False):
    plate = plate_tex('mapa', dark=.65)
    hit = ('250', '380', '056', '724')
    body = ''.join(f'<path d="{c["d"]}" fill="{"#5a1420" if c["id"] in hit else "#0f2f26"}" stroke="{"#FF4F5E" if c["id"] in hit else "#2a5a4a"}" stroke-width="3"/>' for c in MAPS['eu'])
    lays = [L(body, 0, 'fade', .5)]
    for i, (k, lab) in enumerate((('fr', 'FRANÇA'), ('it', 'ITÁLIA'), ('be', 'BÉLGICA'), ('es', 'ESPANHA'))):
        x, y = MAPS[k]
        lays.append(L(f'<g><circle cx="{x}" cy="{y}" r="13" fill="#FF4F5E" filter="url(#glow)"/><text x="{x}" y="{y-26}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#ffd9dc">{lab}</text></g>', .3 + i * .4, 'pop'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.12, (.5, .5), (.47, .55)), flash=flash, hud={'corner': ('JANEIRO 2024 · CARREFOUR', .2)})
    sh.kind = 'brmap'; return sh

def counter_card(t0, t1, n0, n1, fmt, cap, kicker='', col='#FFD23F', bg='filme', dur=1.6, flash=False):
    plate = plate_tex(bg, dark=.6 if bg == 'mapa' else 1.0)
    ink = '#1f2a25' if bg == 'papel' else '#eafff3'
    if bg == 'papel' and col in ('#FFD23F', '#3DFFB0'): col = '#c0392b' if col == '#FFD23F' else '#0b6b47'
    def big(lt):
        v = lerp(n0, n1, ease(max(0, lt - .2) / dur))
        return fmt(v) if callable(fmt) else fmt.format(int(round(v)))
    capt = text_tile(cap, 'mont', 40, ink, 8, var='ExtraBold')
    kt = text_tile(kicker, 'sgb', 30, '#0b6b47' if bg == 'papel' else '#9dffd0', 6) if kicker else None
    def f(img, lt, dur_):
        a = ease(lt / .3); pop = eob(lt / .4)
        t = text_tile(big(lt), 'anton', 300, col, 2, glow=0 if bg == 'papel' else 18, shadow=12)
        s_ = .85 + .15 * pop
        t2 = cv2.resize(t, None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR)
        cx, cy = img.shape[1] / 2, img.shape[0] / 2
        blend(img, t2, cx - t2.shape[1] / 2, cy - t2.shape[0] / 2 - 40, a)
        blend(img, capt, cx - capt.shape[1] / 2, cy + t.shape[0] / 2 + 10, ease((lt - .3) / .4))
        if kt is not None: blend(img, kt, cx - kt.shape[1] / 2, cy - t.shape[0] / 2 - 110, ease((lt - .1) / .4))
    sh = Shot(t0, t1, plate, [Fn(f)], cam=(1.0, 1.06, (.5, .5), (.5, .5)), flash=flash)
    sh.kind = 'datacard'; sh.hud = {'counter_sfx': (None, None, .2)}; return sh

def timeline(t0, t1, items, title='', flash=False):
    """items: [(ano, texto, cor)]"""
    plate = plate_tex('mapa', dark=.6)
    n = len(items); x0, x1 = (560, 1360) if len(items) == 2 else (360, 1560)
    lays = []
    if title: lays.append(L(f'<text x="960" y="230" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="46" letter-spacing="6" fill="#effff7">{title}</text>', 0, 'up'))
    lays.append(L(f'<path d="M{x0},560 H{x1}" stroke="#3dffb0" stroke-width="6" filter="url(#glow2)"/>', .1, 'wipe', 1.0))
    for i, (yr, txt, c) in enumerate(items):
        x = x0 + (x1 - x0) * i / max(1, n - 1); up = i % 2 == 0
        lays.append(L(f'<g><circle cx="{x}" cy="560" r="16" fill="{c}" filter="url(#glow)"/><text x="{x}" y="{500 if up else 650}" text-anchor="middle" font-family="Anton" font-size="96" fill="{c}">{yr}</text>'
                      f'<text x="{x}" y="{410 if up else 730}" text-anchor="middle" font-family="Space Grotesk Light" font-weight="700" font-size="40" fill="#effff7">{txt}</text></g>', .3 + i * .45, 'pop'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.05, (.48, .5), (.52, .5)), flash=flash); sh.kind = 'linechart'; return sh

def shelfshare(t0, t1, flash=False):
    """Prateleira cuja fatia Frito-Lay vai sendo trocada por marca própria e Takis."""
    plate = plate_from_svg(bg_aisle('A PRATELEIRA', fill=0, people=False)) if False else bgplate('aisle_shelf')
    tl = {k: text_tile(k, 'mont', 34, '#ffffff', 2, var='ExtraBold', shadow=6) for k in ('FRITO-LAY', 'MARCA PRÓPRIA', 'TAKIS')}
    def f(img, lt, dur):
        p = ease((lt - .8) / max(1.0, dur * .6))
        for r, y in enumerate((260, 430, 600)):
            n = 16
            for i in range(n):
                frac = i / n
                if frac < 1 - .45 * p: c = (44, 69, 232)          # BGR laranja/vermelho Frito-Lay
                elif frac < 1 - .2 * p: c = (180, 180, 60)         # marca própria (turquesa)
                else: c = (60, 40, 200)                            # Takis (roxo/vermelho)
                x = int((50 + i * 118) * 1.1); yy = int((y - 60) * 1.1)
                cv2.rectangle(img, (x, yy), (x + 100, yy + 120), c, -1)
        blend(img, tl['FRITO-LAY'], 200, 900)
        if p > .3: blend(img, tl['MARCA PRÓPRIA'], 1150, 900, ease((p - .3) * 3))
        if p > .6: blend(img, tl['TAKIS'], 1800, 900, ease((p - .6) * 3))
    sh = Shot(t0, t1, plate, [Fn(f)], cam=(1.0, 1.05, (.5, .5), (.5, .5)), flash=flash, hud={'corner': ('UÓLMART · MAIS DE 1 ANO AVISANDO', .2)})
    sh.kind = 'bars'; return sh

def ov_tag(price, sub, x=1450, y=330, t_in=.4):
    lay = svg_layer(pricetag(960, 540, .9, price, sub))
    lay['x'] = lay['x'] / 1.1; lay['y'] = lay['y'] / 1.1
    lay['img'] = cv2.resize(lay['img'], None, fx=1 / 1.1, fy=1 / 1.1, interpolation=cv2.INTER_AREA)
    lay['x'] += x - 960; lay['y'] += y - 540
    return Layer(lay, t_in, 'pop', .35, world=False)

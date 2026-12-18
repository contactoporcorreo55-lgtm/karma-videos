# Adereços e composições do Polishop (desenhos próprios, sem logos reais)
from mgkit import *

def tv_svg(x, y, s=1.0, screen='#1a3d35', content=''):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-190" width="520" height="380" rx="40" fill="#2a2420" stroke="#5a4a3a" stroke-width="8"/>'
            f'<rect x="-225" y="-160" width="380" height="300" rx="30" fill="{screen}"/>'
            f'<circle cx="200" cy="-90" r="22" fill="#6a5a4a"/><circle cx="200" cy="-20" r="22" fill="#6a5a4a"/>'
            f'<rect x="180" y="40" width="40" height="90" rx="6" fill="#3a3028"/><path d="M-120,190 L-160,250 M120,190 L160,250" stroke="#2a2420" stroke-width="12"/>'
            f'<path d="M-60,-190 L-120,-280 M40,-190 L110,-280" stroke="#8a8a8a" stroke-width="6"/>'
            f'<g transform="translate(-35,-10)">{content}</g></g>')
def tv_ad(price='12x R$ 99,90', phone='0800 000 0000'):
    return (f'<rect x="-175" y="-140" width="350" height="70" fill="#FFD23F"/><text x="0" y="-92" text-anchor="middle" font-family="Anton" font-size="46" fill="#111">LIGUE JÁ!</text>'
            f'<text x="0" y="-10" text-anchor="middle" font-family="Anton" font-size="58" fill="#ffffff">{price}</text>'
            f'<rect x="-175" y="40" width="350" height="70" fill="#FF4F5E"/><text x="0" y="88" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#fff">{phone}</text>')
def grill_svg(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-220,40 L220,40 L190,120 L-190,120 Z" fill="#2b2b2b"/>'
            f'<path d="M-230,30 Q0,-150 230,30 Z" fill="#3a3a3a" stroke="#5a5a5a" stroke-width="6"/>'
            + ''.join(f'<path d="M{-150+i*50},20 L{-130+i*50},-40" stroke="#e05a2a" stroke-width="8" stroke-linecap="round"/>' for i in range(7))
            + '<path d="M180,110 Q200,160 160,180" stroke="#f2c94c" stroke-width="10" fill="none"/><circle cx="160" cy="190" r="9" fill="#f2c94c"/></g>')
def pan_svg(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="220" ry="70" fill="#1d1d1d" stroke="#6a6a6a" stroke-width="8"/>'
            f'<ellipse cx="0" cy="-6" rx="180" ry="48" fill="#2c2c2c"/><rect x="210" y="-16" width="230" height="34" rx="16" fill="#3a2a20"/>'
            f'<ellipse cx="-30" cy="-10" rx="60" ry="20" fill="#f6e7b0"/><ellipse cx="-30" cy="-12" rx="22" ry="10" fill="#f2b31b"/></g>')
def airfryer_svg(x, y, s=1.0, col='#1f1f1f', label=''):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-150,-200 Q-170,-230 -120,-240 L120,-240 Q170,-230 150,-200 L170,180 Q170,210 140,210 L-140,210 Q-170,210 -170,180 Z" fill="{col}" stroke="#555" stroke-width="6"/>'
            f'<rect x="-90" y="-210" width="180" height="70" rx="16" fill="#0b0b0b"/><text x="0" y="-162" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#3DFFB0">200°</text>'
            f'<rect x="-150" y="-40" width="300" height="220" rx="24" fill="#2b2b2b" stroke="#666" stroke-width="5"/><rect x="-60" y="40" width="120" height="30" rx="14" fill="#555"/>'
            + (f'<text x="0" y="150" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#ddd">{label}</text>' if label else '') + '</g>')
def store_svg(x, y, s=1.0, name='POLISHOP', lit=True, closed=False):
    glow = 'filter="url(#glow)"' if lit else ''
    o = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-330" y="-220" width="660" height="440" fill="#121a18" stroke="#2f4a42" stroke-width="6"/>'
         f'<rect x="-330" y="-220" width="660" height="80" fill="#0b2a2e"/><text x="0" y="-162" text-anchor="middle" font-family="Anton" font-size="62" fill="{"#E6FF3C" if lit else "#556"}" {glow}>{name}</text>'
         f'<rect x="-300" y="-120" width="270" height="320" fill="#1d3a33" opacity=".85"/><rect x="30" y="-120" width="270" height="320" fill="#1d3a33" opacity=".85"/>'
         f'<rect x="-270" y="-90" width="210" height="120" rx="8" fill="{"#14B8A6" if lit else "#223"}" opacity=".8"/><rect x="60" y="-90" width="210" height="120" rx="8" fill="{"#8B5CF6" if lit else "#223"}" opacity=".8"/>'
         + (airfryer_svg(-165, 120, .28) + pan_svg(165, 140, .35) + grill_svg(-165, 40, .0001) if lit else ''))
    if closed:
        o += ''.join(f'<rect x="-330" y="{-130+i*30}" width="660" height="18" fill="#3a3a3a"/>' for i in range(12))
        o += '<g transform="rotate(-8)"><rect x="-200" y="-40" width="400" height="90" fill="#FF4F5E"/><text y="25" text-anchor="middle" font-family="Anton" font-size="64" fill="#fff">FECHADA</text></g>'
    return o + '</g>'
def mall_svg(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-420" y="-200" width="840" height="400" fill="#1a2422" stroke="#3a5a52" stroke-width="6"/>'
            f'<path d="M-460,-200 L0,-320 L460,-200 Z" fill="#24332f"/><text x="0" y="-220" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="56" fill="#9dffd0" letter-spacing="12">SHOPPING</text>'
            + ''.join(f'<rect x="{-390+i*130}" y="-150" width="110" height="140" fill="#2f4a42"/><rect x="{-390+i*130}" y="10" width="110" height="160" fill="#2f4a42"/>' for i in range(6))
            + '</g>')
def phone_price(x, y, s=1.0, a='R$ 1.899', b='−R$ 700'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-280" width="300" height="560" rx="40" fill="#0c0f0e" stroke="#3a4a44" stroke-width="8"/>'
            f'<rect x="-130" y="-250" width="260" height="500" rx="20" fill="#eef4f2"/>'
            f'<text x="0" y="-180" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="22" fill="#333">COMPARAR PREÇO</text>'
            f'<rect x="-110" y="-140" width="220" height="140" rx="12" fill="#fff" stroke="#ccc"/><text x="0" y="-90" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="24" fill="#555">LOJA DO SHOPPING</text>'
            f'<text x="0" y="-35" text-anchor="middle" font-family="Anton" font-size="52" fill="#c0392b">{a}</text>'
            f'<rect x="-110" y="20" width="220" height="140" rx="12" fill="#fff" stroke="#2FD690" stroke-width="4"/><text x="0" y="70" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="24" fill="#555">OUTRO SITE</text>'
            f'<text x="0" y="125" text-anchor="middle" font-family="Anton" font-size="52" fill="#0b6b47">{b}</text></g>')
def coin_stack(x, y, s=1.0, n=6, col='#FFD23F'):
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<ellipse cx="0" cy="{-i*22}" rx="70" ry="22" fill="{col}" stroke="#a07a10" stroke-width="4"/>' for i in range(n)) + '</g>'
def gavel_svg(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-30)"><rect x="-40" y="-150" width="80" height="140" rx="14" fill="#7a4a2a" stroke="#3a2010" stroke-width="5"/>'
            f'<rect x="-14" y="-20" width="28" height="200" rx="10" fill="#8a5a3a"/></g>'
            f'<rect x="{x-120*s}" y="{y+150*s}" width="{240*s}" height="{40*s}" rx="10" fill="#5a3a20"/>')
def chair_svg(x, y, s=1.0, empty=True):
    o = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-200" width="180" height="200" rx="30" fill="#1d1d1d" stroke="#3DFFB0" stroke-width="5"/>'
         f'<rect x="-110" y="0" width="220" height="50" rx="16" fill="#262626"/><rect x="-10" y="50" width="20" height="120" fill="#444"/><ellipse cx="0" cy="180" rx="100" ry="18" fill="#333"/></g>')
    return o
def calendar_svg(x, y, s=1.0, txt='2026'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-130" y="-120" width="260" height="250" rx="20" fill="#f3f0e6"/><rect x="-130" y="-120" width="260" height="70" rx="20" fill="#FF4F5E"/>'
            f'<text x="0" y="60" text-anchor="middle" font-family="Anton" font-size="90" fill="#1f2a25">{txt}</text></g>')

def side_cards(t0, t1, title, left, right, center='bust', kicker='', bg='stage'):
    """composição dopamínica: título com brilho + reflector, personagem ou objeto central, cartões laterais (como YOUTUBER 1 / YOUTUBER 2)"""
    plate = bgplate(bg) if bg in BGS else plate_tex(bg)
    def card(x, k, big, sub, col, t_in):
        return L(f'<g transform="translate({x},430)"><rect x="-190" y="-110" width="380" height="220" rx="16" fill="#06140f" fill-opacity=".9" stroke="{col}" stroke-width="6"/>'
                 f'<text y="-60" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="24" letter-spacing="5" fill="{col}">{k}</text>'
                 f'<text y="20" text-anchor="middle" font-family="Anton" font-size="{78 if len(big) < 9 else 54}" fill="#ffffff">{big}</text>'
                 f'<text y="72" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="24" fill="#cfe9dc">{sub}</text></g>', t_in, 'pop', .35)
    lays = [fn_spot(960, 0), L(glowtxt(960, 140, title, 74, AMAR_), .05, 'up', .4)]
    if kicker: lays.append(L(f'<text x="960" y="196" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="26" letter-spacing="8" fill="#9dffd0">{kicker}</text>', .2, 'up'))
    if isinstance(center, str) and center.startswith('<'): lays.append(L(center, .25, 'pop', .4))
    lays += [card(380, *left, .6), card(1540, *right, 1.3)]
    if center != 'bust': lays.append(L('<text x="960" y="450" text-anchor="middle" font-family="Anton" font-size="70" fill="#FFD23F">↔</text>', 1.0, 'pop'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.06, (.5, .5), (.5, .5))); sh.kind = 'scene'; sh.nosplit = (t1 - t0) < 6
    if center == 'bust':
        cb = closeup(t0, t1, 'stage', 'focus'); sh.plate = cb.plate; sh.layers = cb.layers + lays
    return sh

def prop_scene(t0, t1, title, svg, kicker='', bg='stage', sticker=None, tcol=AMAR_):
    """objeto desenhado grande sob reflector + título + sticker"""
    plate = bgplate(bg) if bg in BGS else plate_tex(bg, dark=.6 if bg == 'mapa' else 1.0)
    lays = [fn_spot(960, 0), L(sparkle(960, 600, 360, AMAR_, 18), .3, 'pop', .5), L(svg, .1, 'up', .45), L(glowtxt(960, 150, title, 80, tcol), .05, 'up', .4)]
    if kicker: lays.append(L(f'<text x="960" y="210" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="28" letter-spacing="8" fill="#9dffd0">{kicker}</text>', .25, 'up'))
    sh = Shot(t0, t1, plate, lays, cam=(1.0, 1.07, (.5, .5), (.5, .52))); sh.kind = 'scene'; sh.nosplit = (t1 - t0) < 6
    if sticker: sh.screen.append(ov_sticker(sticker, 1480, 880, t_in=.9, rot=-4, size=44))
    return sh

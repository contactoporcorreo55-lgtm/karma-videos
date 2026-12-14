import math, random, io, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

# ---- motor do formato HUMANO 2.0, recolorido para Bem Feito (verde) ----
src = open('rig_base.py').read()
recolor = [
    ('LEG="#16152a"; HEAD="#0b0a14"; RIM="#ffb27a"; GOLD="#ffc36b"', 'LEG="#0f1d1c"; HEAD="#060c0b"; RIM="#7dffc4"; GOLD="#d8ff5a"'),
    # céu de entardecer verde
    ('<stop offset="0" stop-color="#241d3a"/><stop offset=".38" stop-color="#5e4473"/><stop offset=".55" stop-color="#b06d82"/><stop offset=".64" stop-color="#eea06a"/>',
     '<stop offset="0" stop-color="#0a1c1d"/><stop offset=".38" stop-color="#16443d"/><stop offset=".55" stop-color="#3f8a6e"/><stop offset=".64" stop-color="#e3d98c"/>'),
    ('<stop offset="0" stop-color="#120f24"/><stop offset=".6" stop-color="#33244a"/><stop offset="1" stop-color="#5a3552"/>',
     '<stop offset="0" stop-color="#06100f"/><stop offset=".6" stop-color="#112e2a"/><stop offset="1" stop-color="#1f4a3d"/>'),
    ('<stop offset="0" stop-color="#6a4a52"/><stop offset=".35" stop-color="#47333f"/><stop offset="1" stop-color="#211a29"/>',
     '<stop offset="0" stop-color="#3c5a4c"/><stop offset=".35" stop-color="#25392f"/><stop offset="1" stop-color="#0e1a16"/>'),
    ('<stop offset="0" stop-color="#160f1c"/><stop offset=".7" stop-color="#3a2432"/><stop offset="1" stop-color="#4a2e38"/>',
     '<stop offset="0" stop-color="#081211"/><stop offset=".7" stop-color="#173430"/><stop offset="1" stop-color="#1f4239"/>'),
    ('<stop offset="0" stop-color="#4a2e36"/><stop offset="1" stop-color="#170f18"/>',
     '<stop offset="0" stop-color="#244236"/><stop offset="1" stop-color="#091210"/>'),
    ('<stop offset="0" stop-color="#fff6dc"/><stop offset=".12" stop-color="#ffe2a8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffb070" stop-opacity=".45"/><stop offset="1" stop-color="#ff9060" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#fbffe8"/><stop offset=".12" stop-color="#eaffc0" stop-opacity=".95"/><stop offset=".35" stop-color="#b8f0a0" stop-opacity=".45"/><stop offset="1" stop-color="#7fd9a0" stop-opacity="0"/>'),
    ('<stop offset="0" stop-color="#ffe0a8" stop-opacity=".55"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#e8ffd8" stop-opacity=".55"/><stop offset="1" stop-color="#8fffc8" stop-opacity="0"/>'),
    ('<stop offset="0" stop-color="#ff6fa3" stop-opacity=".5"/><stop offset="1" stop-color="#ff6fa3" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#3dffb0" stop-opacity=".45"/><stop offset="1" stop-color="#3dffb0" stop-opacity="0"/>'),
    ('stop-color="#ffc58a" stop-opacity="0"/><stop offset=".5" stop-color="#ffc58a" stop-opacity=".33"/><stop offset="1" stop-color="#ffc58a"',
     'stop-color="#c8ffd8" stop-opacity="0"/><stop offset=".5" stop-color="#c8ffd8" stop-opacity=".28"/><stop offset="1" stop-color="#c8ffd8"'),
    ('<stop offset="0" stop-color="#ffe0a8" stop-opacity=".22"/><stop offset="1" stop-color="#ffe0a8" stop-opacity="0"/>',
     '<stop offset="0" stop-color="#eaffd8" stop-opacity=".22"/><stop offset="1" stop-color="#eaffd8" stop-opacity="0"/>'),
    ('stroke="#f0a35e" stroke-width="2.2"', 'stroke="#7dffc4" stroke-width="2.2"'),
    ('stroke="#ffe2b0"', 'stroke="#d8ffe8"'), ('fill="#fff1d6"', 'fill="#eafff3"'), ('fill="#fff6e6"', 'fill="#f2fff8"'),
    ('fill="#ffe7c4"', 'fill="#e2ffe9"'), ('fill="#ffe7b8" filter', 'fill="#eaffdc" filter'), ('fill="#2a1e1a"', 'fill="#14201c"'),
]
for a, b in recolor:
    assert a in src, a[:60]
    src = src.replace(a, b)
exec(src)
FD = ''
MONT = glob.glob('/usr/share/fonts/**/Montserrat[[]wght[]].ttf', recursive=True)[0]
def fnt(name, sz):
    f = ImageFont.truetype(MONT, sz); f.set_variation_by_name(name); return f
hud_src = open('hud_base.py').read()
hud_src = hud_src[hud_src.index('F_BIG='):]
hud_src = hud_src.replace('F_CAP=fnt("Bold",22) if glob.glob(FD+"Montserrat-Bold.ttf") else fnt("ExtraBold",22)', 'F_CAP=fnt("Bold",22)')
hud_src = hud_src.replace('glowcol=(255,170,80,255)', 'glowcol=(150,255,120,255)').replace('(255,195,107,int(255*a))', '(125,255,196,int(255*a))').replace('(255,195,107,230)', '(125,255,196,235)').replace('glowcol=(255,220,190,200)', 'glowcol=(190,255,220,200)')
exec(hud_src)
exec(open('fin_base.py').read())

BR = random.Random(9)
GREEN = "#2fd690"; CORAL = "#ff4f5e"
CROSS = lambda x, y, s: f'<g transform="translate({x},{y}) scale({s})" filter="url(#glow)"><rect x="-22" y="-60" width="44" height="120" rx="6" fill="#3dffb0"/><rect x="-60" y="-22" width="120" height="44" rx="6" fill="#3dffb0"/></g>'

def ybox(x, y, s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="120" height="70" rx="6" fill="#f2c230"/><rect x="0" y="0" width="120" height="12" fill="#ffd95a"/><rect x="18" y="24" width="84" height="28" rx="4" fill="#6b3a1e"/><circle cx="40" cy="38" r="8" fill="#a0612f"/><circle cx="60" cy="38" r="8" fill="#a0612f"/><circle cx="80" cy="38" r="8" fill="#a0612f"/></g>'

def bg_street_br():
    crowd = ''; cols = ['#2c3a37', '#34413c', '#26332f', '#3a4842']
    for i, x in enumerate([90, 230, 1380, 1520, 1700, 1840]):
        crowd += person(x, 830 + BR.randint(-6, 6), 0.62, cols[i % 4], face="neutral", hood=False, rim=False, dim=0.25, flip=BR.random() < .5)
    bld = ''; x = -20
    while x < 1960:
        w = BR.randint(80, 160); h = BR.randint(90, 240)
        bld += f'<rect x="{x}" y="{640-h}" width="{w}" height="{h}" fill="#1d3a33"/>'
        for wy in range(640 - h + 16, 630, 26):
            for wx in range(x + 12, x + w - 12, 22):
                if BR.random() < .3: bld += f'<rect x="{wx}" y="{wy}" width="9" height="11" fill="#f4f0b0" opacity="{BR.uniform(.3,.75):.2f}"/>'
        x += w + BR.randint(0, 10)
    # fachada da farmácia
    ph = '<rect x="620" y="420" width="700" height="370" fill="#13241f"/><rect x="600" y="400" width="740" height="50" fill="#0c1a17"/>'
    ph += '<rect x="680" y="470" width="580" height="320" fill="#d9ffe9" opacity=".22" filter="url(#glow)"/><rect x="700" y="490" width="540" height="300" fill="#e8fff1" opacity=".18"/>'
    ph += ''.join(ybox(720 + i * 130, 700 - r * 76, 1) for r in range(2) for i in range(4))
    ph += '<text x="1000" y="438" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#9dffd0" letter-spacing="10" filter="url(#glow)">FARMÁCIA</text>'
    ph += CROSS(1380, 360, .8) + '<circle cx="1380" cy="360" r="260" fill="url(#neon)"/>'
    return f'''<rect width="1920" height="1080" fill="url(#sky)"/><circle cx="420" cy="590" r="500" fill="url(#sun)"/>
<g filter="url(#blur40)" opacity=".5"><ellipse cx="420" cy="170" rx="420" ry="34" fill="#5d9a86"/><ellipse cx="1350" cy="120" rx="520" ry="30" fill="#4f8a78"/></g>
{bld}{ph}<rect x="0" y="560" width="1920" height="160" fill="url(#haze)"/><rect x="0" y="790" width="1920" height="290" fill="url(#ground)"/>
<rect x="0" y="782" width="1920" height="10" fill="#0e1a16" opacity=".6"/>{street_lamps()}<g filter="url(#blur3)">{crowd}</g>
<path d="M0,990 L1920,990" stroke="#d8ffe8" stroke-opacity=".12" stroke-width="4" stroke-dasharray="80 60"/>{parts(60)}'''

def shelves():
    o = ''
    for r, y in enumerate((150, 300, 450)):
        o += f'<rect x="0" y="{y+90}" width="1920" height="14" fill="#2b4a3f"/>'
        for x in range(20, 1920, 96):
            c = BR.choice(['#f2c230', '#f2c230', '#5fb3a1', '#d9e7d2', '#e8705f'])
            o += f'<rect x="{x}" y="{y+18}" width="78" height="72" rx="5" fill="{c}" opacity=".55"/>'
    return o

def bg_pharm(people=True, blur_people=True):
    o = f'<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="0" width="1920" height="60" fill="#050b0a"/>{shelves()}<rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += ''.join(lamp(x, 0, 120) for x in (330, 960, 1590))
    # mesa de presentes de Natal
    o += '<rect x="1240" y="770" width="560" height="18" rx="6" fill="#3dffb0" opacity=".9"/><rect x="1260" y="786" width="520" height="140" fill="#1a2b26"/>'
    o += ''.join(ybox(1270 + i * 125 + r * 62, 700 - r * 72, 1) for r in range(3) for i in range(4 - r))
    o += '<g transform="translate(1530 470)"><rect x="-110" y="-34" width="220" height="68" rx="10" fill="#0b1513" stroke="#ff4f5e" stroke-width="4"/><text x="0" y="16" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#ff7a85">R$ 22,99</text></g>'
    if people:
        cols = ['#2c3a37', '#34413c', '#26332f']
        for i, (x, f) in enumerate([(160, False), (360, True), (1880, True)]):
            o += '<g filter="url(#blur3)">' + person(x, 905, 0.85, cols[i % 3], face="neutral", hood=False, rim=False, dim=0.3, flip=f) + '</g>'
    o += f'<rect x="0" y="600" width="1920" height="200" fill="url(#haze)" opacity=".5"/>{parts(70,.45)}'
    return o

def frame(bg_svg, fg_svg, hudf, blur=0, name='x'):
    bg = post_bg(rsvg(wrap(bg_svg)), blur=blur)
    can = bg.convert("RGBA")
    if fg_svg: can.alpha_composite(rsvg(wrap(fg_svg)))
    fr = can.resize((W, H), Image.BICUBIC)
    hudf(fr)
    Image.fromarray(finish(fr)).save(name, quality=92)

# 1. rua: o protagonista caminha até a farmácia
frame(bg_street_br(),
      f'<ellipse cx="700" cy="905" rx="70" ry="10" fill="#000" opacity=".35"/>' + person(700, 900, 1.3, GREEN, phase=1.1, arm="swing", face="smile"),
      lambda fr: (hud_lower(fr, "VILA VELHA, ES", "DEZEMBRO · 21:10", 1.0), hud_corner(fr, "NATAL 2026", 1)), name='h1.jpg')

# 2. farmácia: segura a caixa amarela
box_hand = ybox(806, 606, .85)
frame(bg_pharm(),
      f'<ellipse cx="780" cy="905" rx="80" ry="12" fill="#000" opacity=".35"/>' + person(780, 900, 1.5, GREEN, arm="hold", face="neutral") + box_hand,
      lambda fr: hud_counter(fr, "250 g", "O PESO DA CAIXA HOJE", 1, cy=150), name='h2.jpg')

# 3. primeiro plano com linhas neurais
NEU = make_neural(14, 960, 560, 300, 180, 520)
frame(bg_pharm(people=False), bust(960, 600, 290, GREEN, "focus") + neural_svg(NEU, 1.0, 3.2, 6),
      lambda fr: hud_counter(fr, "500 g", "ANOS 80 E 90", 1, cy=140), blur=24, name='h3.jpg')

# 4. diretoria: executivos (coral) e o gráfico encolhendo
def bg_room():
    o = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="700" width="1920" height="380" fill="url(#floor)"/>'
    o += '<rect x="560" y="150" width="800" height="420" rx="14" fill="#0b1513" stroke="#3dffb0" stroke-width="5" filter="url(#glow)"/>'
    for i, (h, c) in enumerate([(300, '#2fd690'), (240, '#2fd690'), (180, '#2fd690'), (150, '#ff4f5e')]):
        o += f'<rect x="{650+i*170}" y="{520-h}" width="110" height="{h}" rx="6" fill="{c}" opacity=".9"/><text x="{705+i*170}" y="{505-h}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#eafff3">{[500,400,300,250][i]} g</text>'
    o += lamp(960, 0, 60, cone=True)
    o += '<rect x="420" y="760" width="1080" height="26" rx="10" fill="#1d332c"/><path d="M480,786 L480,900 M1440,786 L1440,900" stroke="#0a1412" stroke-width="14"/>'
    o += parts(50, .4)
    return o
fg4 = ''.join(person(x, 900, 1.15, CORAL if i != 2 else '#a83945', face=f, flip=fl, arm="down") for i, (x, f, fl) in enumerate([(560, 'sly', False), (760, 'neutral', False), (1180, 'sly', True), (1370, 'neutral', True)]))
frame(bg_room(), fg4, lambda fr: (hud_lower(fr, "A DIRETORIA", "QUEM DECIDE O PESO", 1.0), hud_corner(fr, "ERRO Nº 1", 1)), name='h4.jpg')
print('ok')

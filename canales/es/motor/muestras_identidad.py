# Cuadros de muestra de la identidad Ya Les Tocó (con el contenido del video de KFC)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ylt import *

OUT = os.path.join(HERE, '..', 'muestras'); os.makedirs(OUT, exist_ok=True)

def store(x=620):
    return (f'<rect x="{x}" y="430" width="640" height="360" fill="#121733"/><rect x="{x-20}" y="410" width="680" height="46" fill="#0a0e22"/>'
            f'<rect x="{x+40}" y="480" width="560" height="310" fill="#0d1230"/>'
            f'<rect x="{x+40}" y="480" width="560" height="310" fill="#9fc4ff" opacity=".07"/>'
            f'<rect x="{x+120}" y="300" width="400" height="90" rx="10" fill="#1a0a14" stroke="{ROJO}" stroke-width="6" filter="url(#glow)" opacity=".55"/>'
            f'<text x="{x+320}" y="362" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="58" fill="#ff7a88" opacity=".5" letter-spacing="8">POLLO FRITO</text>'
            f'<g transform="rotate(-6 {x+320} 620)"><rect x="{x+150}" y="580" width="340" height="86" fill="{CREMA}"/><text x="{x+320}" y="640" text-anchor="middle" font-family="Archivo Black" font-size="52" fill="{ROJO2}">SE RENTA</text></g>')

def f1():
    body = bg_street().replace('CASINO', 'MOTEL') + store() + person(560, 905, 1.18, AZUL, phase=1.1, arm='swing', face='neutral')
    im = finish(svg2pil(body)).convert('RGBA')
    counter(im, 960, 200, '$73 MDD', 'DEUDA · 84 RESTAURANTES KFC', size=130)
    hud_lower(im, 'TEXAS, EE. UU.', '16 NOV 2026 · BANCARROTA')
    hud_corner(im, 'CAPÍTULO 01')
    return im

def f2():
    bg = svg2pil(bg_interior()).filter(ImageFilter.GaussianBlur(22))
    lines = make_neural(9, 960, 600, 250, 220, 520)
    top = svg2pil(bust(960, 640, 250, AZUL, 'focus') + neural_svg(lines, 1.0, 3, 6))
    bg.alpha_composite(top); im = finish(bg).convert('RGBA')
    counter(im, 960, 230, '−4.6 %', 'VENTAS KFC EN EE. UU. · 2025', size=170)
    hud_corner(im, 'MIENTRAS EL POLLO CRECÍA +5.3 %')
    return im

def card(im, box, kicker, big, cap, col, fill):
    d = ImageDraw.Draw(im, 'RGBA'); x0, y0, x1, y1 = box
    glow = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(glow).rounded_rectangle(box, 22, outline=hexrgb(col) + (255,), width=8)
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle(box, 22, fill=fill, outline=col, width=3)
    cx = (x0 + x1) // 2
    text(im, (cx, y0 + 70), kicker, F('barlow', 34), fill=col, anchor='ms', spacing=6)
    text(im, (cx, y0 + 215), big, F('archivo', 130, 900, 66), fill=TXT, anchor='ms')
    text(im, (cx, y0 + 270), cap, F('mono', 22), fill='#b9c3e6', anchor='ms', spacing=2)

def f3():
    body = f'<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="760" width="1920" height="320" fill="url(#floor)"/>' + lamp(420, 0, 120) + lamp(1500, 0, 120) + parts(60, .4)
    body += arrow_mascot(900, 760, 1.0, 'smug')
    im = finish(svg2pil(body)).convert('RGBA')
    card(im, (170, 300, 670, 640), 'CHICK-FIL-A', '$7.7 M', 'POR RESTAURANTE · AÑO', VERDE, (8, 30, 22, 220))
    card(im, (1250, 300, 1750, 640), 'KFC', '$1.3 M', 'POR RESTAURANTE · AÑO', ROJO, (40, 8, 16, 220))
    text(im, (960, 170), 'SEIS VECES MÁS', F('archivo', 104, 900, 62), fill=TXT, anchor='ms', glow=14, glowcol='#ff8a96')
    text(im, (960, 222), 'ABRIENDO SOLO SEIS DÍAS A LA SEMANA', F('barlow_s', 30), fill='#c9d3f5', anchor='ms', spacing=6)
    subbar(im, 'Cada Chik-fil-A vende casi seis veces lo que vende un KFC.', 'seis veces')
    return im

def f4():
    im = graph_paper()
    d = ImageDraw.Draw(im)
    text(im, (960, 200), 'ERROR NÚMERO UNO:', F('archivo', 92, 900, 62), fill=TINTA, anchor='ms')
    text(im, (960, 305), 'LA CUBETA SE QUEDÓ GRANDE', F('archivo', 92, 900, 62), fill=ROJO2, anchor='ms')
    # recorte del editor con cinta
    card_ = Image.new('RGBA', (560, 340), (255, 250, 240, 255)); cd = ImageDraw.Draw(card_)
    cd.rectangle([0, 0, 559, 339], outline=(150, 150, 150), width=3)
    text(card_, (280, 150), 'RECORTE PNG', F('brush', 50), fill=TINTA, anchor='ms')
    text(card_, (280, 210), 'cubeta KFC (kit de prensa)', F('brush', 38), fill='#555555', anchor='ms')
    sh = Image.new('RGBA', (600, 380), (0, 0, 0, 0)); sh.paste((0, 0, 0, 90), (20, 20, 580, 360)); sh = sh.filter(ImageFilter.GaussianBlur(12))
    c2 = sh.copy(); c2.alpha_composite(card_, (10, 10)); c2 = c2.rotate(4, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(c2, (230, 430))
    tape = Image.new('RGBA', (170, 46), (255, 225, 140, 170)).rotate(-12, expand=True); im.alpha_composite(tape, (420, 418))
    over = svg2pil(arrow_mascot(1350, 650, 0.95, 'shock').replace('filter="url(#glow)"', ''))
    im.alpha_composite(over)
    text(im, (1480, 930), '¡ya no cabe en la mesa!', F('brush', 58), fill=ROJO2, anchor='ms')
    return finish(im, grain=7, vig=.3, bloom=0).convert('RGBA')

def f5():
    im = Image.new('RGBA', (1920, 1080), (6, 7, 12, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 70, 1920, 140], fill=(16, 18, 30, 255))
    tick = '  WINGSTOP +382 ▲    CHICK-FIL-A +178 ▲    RAISING CANE\'S +92 ▲    KFC −146 ▼    POPEYES ▲  '
    x = -120
    for part in tick.split('    '):
        col = ROJO if '▼' in part else VERDE
        fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',30); text(im, (x, 118), part, fnt, fill=col, anchor='ls'); x += ImageDraw.Draw(im).textlength(part, font=fnt) + 90
    text(im, (960, 640), '−146', F('archivo', 420, 900, 62), fill=ROJO, anchor='ms', glow=12, glowcol=ROJO)
    over = svg2pil('<polygon points="1520,420 1640,420 1640,560 1700,560 1580,680 1460,560 1520,560" fill="#ff3448" filter="url(#glow)"/>')
    im.alpha_composite(over)
    text(im, (960, 760), 'RESTAURANTES KFC MENOS EN 2025', F('barlow', 52), fill=TXT, anchor='ms', spacing=8)
    text(im, (960, 815), 'LA ÚNICA DE LAS CINCO GRANDES QUE SE ENCOGIÓ', F('mono', 26), fill='#9aa3c4', anchor='ms', spacing=3)
    text(im, (960, 1010), 'FUENTE: QSR MAGAZINE, 2026', F('mono', 20), fill='#6c7394', anchor='ms', spacing=3)
    return finish(im, grain=12, vig=.5, bloom=.35).convert('RGBA')

def f6():
    g = np.zeros((1080, 1920, 3), np.uint8)
    for i, c in enumerate([(60, 40, 120), (40, 70, 160), (90, 140, 200), (40, 40, 80)]):
        cv2.circle(g, (300 + i * 450, 500 + (i % 2) * 200), 420, c, -1)
    g = cv2.GaussianBlur(g, (0, 0), 80)
    im = Image.fromarray(g).convert('RGBA')
    text(im, (40, 50), 'AQUÍ VA LA TOMA REAL DEL EDITOR (ej.: cubeta KFC en una mesa familiar, fondo desenfocado)', F('mono', 22), fill='#dfe6ff', anchor='ls')
    text(im, (960, 640), '$399', F('archivo', 330, 900, 66), fill=TXT, anchor='ms', shadow=18)
    text(im, (960, 745), 'PESOS · 12 PIEZAS · PURÉ · ENSALADA · BÍSQUETS', F('barlow', 50), fill=TXT, anchor='ms', spacing=5, shadow=8)
    st = Image.new('RGBA', (420, 120), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); sd.rounded_rectangle([0, 0, 419, 119], 14, fill=ROJO)
    text(st, (210, 82), '¿todavía vale?', F('brush', 64), fill='#ffffff', anchor='ms')
    im.alpha_composite(st.rotate(7, expand=True, resample=Image.BICUBIC), (1380, 190))
    over = svg2pil(f'<g filter="url(#glow)"><circle cx="330" cy="300" r="80" fill="none" stroke="#fff" stroke-width="12"/><path d="M290,300 l30,32 l55,-64" stroke="{VERDE}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
                   f'<path d="M1500,900 Q1620,860 1720,900" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" filter="url(#glow)"/><path d="M1690,872 L1724,902 L1684,920" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" filter="url(#glow)"/>')
    im.alpha_composite(over)
    return finish(im, grain=6, vig=.25, bloom=.2).convert('RGBA')

labels = ['1 · CALLE CON PERSONAJE (HUMANO 2.0 en noche roja)', '2 · PRIMER PLANO + LÍNEAS NEURONALES + CONTADOR', '3 · ESCENARIO CON REFLECTORES + MASCOTA "TOCÓ"',
          '4 · CAPÍTULO EN PAPEL CUADRICULADO (el del logo)', '5 · FONDO NEGRO TIPO PIZARRA DE BOLSA', '6 · TOMA REAL DEL EDITOR + TEXTO GIGANTE + STICKER']
frames = [f() for f in (f1, f2, f3, f4, f5, f6)]
for i, fr in enumerate(frames): fr.convert('RGB').save(f'{OUT}/ylt_{i+1}.jpg', quality=90)
sheet = Image.new('RGB', (1920, 1620))
for i, fr in enumerate(frames):
    t = fr.convert('RGB').resize((960, 540), Image.LANCZOS)
    tl = t.convert('RGBA'); dd = ImageDraw.Draw(tl, 'RGBA'); f = F('mono', 15)
    w = dd.textlength(labels[i], font=f); dd.rectangle([10, 510, 22 + w, 534], fill=(0, 0, 0, 170)); dd.text((16, 528), labels[i], font=f, fill='white', anchor='ls')
    sheet.paste(tl.convert('RGB'), ((i % 2) * 960, (i // 2) * 540))
sheet.save(f'{OUT}/identidad_ya_les_toco.jpg', quality=88)
print('ok')

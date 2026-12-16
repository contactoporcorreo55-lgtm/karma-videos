# Hoja de identidad de Se Lo Buscaron: renderiza 8 escenas de muestra y la hoja completa.
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slb import *
M = os.path.join(HERE, '..', 'muestras'); os.makedirs(M, exist_ok=True)
MAPS = json.load(open(os.path.join(HERE, '..', '..', 'es', 'motor', 'produccion', 'maps_es.json')))

def save(im, n): finish(im).save(f'{M}/slb_{n}.jpg', quality=92); print('escena', n)

# 1 · Calle de noche
def esc1():
    im = svg2pil(bg_street() + ejecutivo(1350, 905, 1.7, face='sly', flip=True) + prota(760, 905, 1.7, phase=1.1, arm='swing', face='smile'))
    hud_lower(im, 'CIUDAD DE MÉXICO', '2026 · SUCURSAL CERRADA')
    hud_corner(im, 'PISTA 01 · LA CALLE')
    counter(im, 1580, 262, '−312', 'SUCURSALES MENOS', MAGENTA, 160)
    save(im, 1)

# 2 · Primer plano con la lupa
def esc2():
    lines = make_neural(14, 960, 520, 250, 260, 620)
    body = f'<rect width="1920" height="1080" fill="url(#nsky)"/>{rays_svg(960, 520, 22, 1300, "#a646ff", .10, 8)}{parts(70)}'
    body += neural_svg(lines, 1.0) + bust(960, 520, 230, PROTA, 'focus')
    body += (f'<path d="M{960-232},{520-60} Q{960-230},{520-262} 960,{520-262} Q{960+232},{520-262} {960+234},{520-56} Z" fill="{AMBAR}"/>'
             f'<path d="M{960+200},{520-70} Q{960+330},{520-80} {960+380},{520-40} Q{960+300},{520-26} {960+200},{520-40}Z" fill="#e09a18"/>')
    body += lupe(1430, 330, .9, 'focus', look=-.6, ang=-25)
    im = svg2pil(body)
    text(im, (960, 960), '¿QUIÉN SE LO BUSCÓ?', F('display', 96), fill=TXT, anchor='ms', glow=10, glowcol=VIOLETA, spacing=3)
    d = ImageDraw.Draw(im); d.line([(690, 985), (1230, 985)], fill=AMBAR, width=7)
    save(im, 2)

# 3 · Sala de interrogatorio: un solo foco colgante + mascota Lupe
def esc3():
    body = '<rect width="1920" height="1080" fill="url(#wall)"/><rect x="0" y="760" width="1920" height="320" fill="url(#floor)"/>'
    body += ''
    body += lamp(1080, 0, 150, True, 1080)
    body += '<rect x="560" y="760" width="800" height="26" rx="6" fill="#2a1a48"/><rect x="560" y="784" width="800" height="14" fill="#140c26"/><path d="M620,798 L620,960 M1300,798 L1300,960" stroke="#0c0818" stroke-width="16"/>'
    body += lupe(1080, 600, .95, 'smug', ang=-12) + parts(60, .45)
    im = svg2pil(body); d = ImageDraw.Draw(im, 'RGBA')
    for (x, col, top, big, cap) in [(170, AQUA, 'LA COMPETENCIA', '+18 %', 'VENTAS 2025'), (1450, MAGENTA, 'LA MARCA', '−9 %', 'VENTAS 2025')]:
        d.rounded_rectangle([x, 380, x + 300, 600], 18, fill=(17, 11, 34, 235), outline=col, width=4)
        text(im, (x + 150, 425), top, F('ui', 22), fill=col, anchor='ms', spacing=4)
        text(im, (x + 150, 530), big, F('display', 104), fill=TXT, anchor='ms', glow=6, glowcol=col)
        text(im, (x + 150, 575), cap, F('mono', 20), fill=LILA, anchor='ms', spacing=2)
    text(im, (170, 150), 'LA PRIMERA PISTA', F('display', 92), fill=TXT, anchor='ls', glow=10, glowcol=VIOLETA, spacing=4)
    text(im, (174, 200), 'NADIE QUISO VERLA A TIEMPO', F('ui', 26), fill=LILA, anchor='ls', spacing=8)
    save(im, 3)

# 4 · Capítulo en carpeta de expediente
def esc4():
    im = Image.new('RGBA', (1920, 1080), hexrgb('#120c22') + (255,))
    pap = manila(1760, 980); mask = Image.new('L', (1760, 980), 0); md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 60, 1760, 980], 18, fill=255); md.rounded_rectangle([80, 0, 520, 90], 18, fill=255)
    im.paste(pap, (80, 60), mask)
    d = ImageDraw.Draw(im, 'RGBA')
    text(im, (200, 128), 'EXPEDIENTE N.º 07', F('mono', 30), fill=TINTA, anchor='ls', spacing=3)
    text(im, (170, 380), 'PISTA NÚMERO UNO:', F('display', 150), fill=TINTA, anchor='ls', spacing=2)
    text(im, (170, 530), 'EL MENÚ QUE NADIE PIDIÓ', F('display', 128), fill=MAGENTA, anchor='ls', spacing=2)
    d.line([(172, 556), (1240, 556)], fill=TINTA, width=6)
    # foto-ilustración sujeta con clip
    ph = svg2pil(f'<rect width="1920" height="1080" fill="#1b1232"/>{rays_svg(960, 560, 16, 1200, "#a646ff", .25)}'
                 f'<rect x="760" y="420" width="400" height="300" rx="20" fill="#f5eeff"/><rect x="760" y="420" width="400" height="80" rx="20" fill="{MAGENTA}"/>'
                 f'<circle cx="960" cy="610" r="70" fill="{AMBAR}"/><path d="M905,610 l110,0" stroke="#e09a18" stroke-width="10"/>')
    ph = ph.resize((460, 260)); fr = Image.new('RGBA', (490, 330), (250, 246, 238, 255)); fr.paste(ph, (15, 15))
    fr = fr.rotate(4, expand=True, resample=Image.BICUBIC); im.alpha_composite(fr, (1300, 600))
    d.rounded_rectangle([1490, 585, 1530, 660], 12, outline='#9a9aa8', width=7)
    # sello
    st = Image.new('RGBA', (620, 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([10, 10, 610, 190], 16, outline=MAGENTA, width=12)
    sd.text((310, 132), 'CASO ABIERTO', font=F('display', 120), fill=MAGENTA, anchor='ms')
    a = np.array(st); n = np.random.default_rng(2).random(a.shape[:2]); a[..., 3] = (a[..., 3] * np.where(n < .12, .35, .92)).astype(np.uint8)
    st = Image.fromarray(a).rotate(-9, expand=True, resample=Image.BICUBIC); im.alpha_composite(st, (180, 640))
    text(im, (640, 985), '¡y aun así lo lanzaron!', F('mano', 54), fill=VIOLETA2, anchor='ls')
    save(im, 4)

# 5 · Panel isométrico (continuidad con las infografías del canal anterior)
def esc5():
    im = grid_bg()
    body = '<rect x="250" y="200" width="1420" height="700" rx="26" fill="#120b24" fill-opacity=".85" stroke="#a646ff" stroke-width="4"/>'
    body += '<rect x="262" y="212" width="1396" height="676" rx="20" fill="none" stroke="#5b2bb5" stroke-width="2"/>'
    body += '<polygon points="380,760 1040,760 1180,680 520,680" fill="#1e1440" stroke="#5b2bb5" stroke-width="3"/>'
    for i, (h, c) in enumerate([(120, VIOLETA2), (190, VIOLETA2), (260, VIOLETA), (330, AMBAR)]):
        top = '#c48bff' if c != AMBAR else '#ffd27a'; right = '#3e1c84' if c != AMBAR else '#c98710'
        body += iso_bar(470 + i * 140, 745, 90, h, top, c, right)
    body += '<path d="M1110,520 C1200,470 1240,470 1320,500" stroke="#ff2d95" stroke-width="5" fill="none" stroke-dasharray="14 10"/><polygon points="1320,500 1300,488 1304,510" fill="#ff2d95"/>'
    body += '<rect x="1330" y="380" width="280" height="260" rx="18" fill="#160e2c" stroke="#ff2d95" stroke-width="4"/>'
    im.alpha_composite(svg2pil(body))
    text(im, (1470, 470), 'PRECIO', F('ui', 24), fill=MAGENTA, anchor='ms', spacing=5)
    text(im, (1470, 575), '×4', F('display', 120), fill=TXT, anchor='ms', glow=6, glowcol=MAGENTA)
    text(im, (1470, 615), 'EN DIEZ AÑOS', F('mono', 20), fill=LILA, anchor='ms', spacing=2)
    pill(im, 960, 260, 'PISTA 02 · EL PRECIO', VIOLETA)
    pill(im, 960, 850, 'CADA AÑO, UN POCO MÁS CARO', MAGENTA, size=28)
    fuente(im, 'FUENTE: EJEMPLO DE MUESTRA, 2026')
    save(im, 5)

# 6 · Cifra gigante con rayos de luz + círculo a mano
def esc6():
    body = f'<rect width="1920" height="1080" fill="{NOCHE}"/><radialGradient id="c6"><stop offset="0" stop-color="#5b2bb5" stop-opacity=".7"/><stop offset="1" stop-color="#0b0716" stop-opacity="0"/></radialGradient><circle cx="960" cy="520" r="720" fill="url(#c6)"/>'
    body += rays_svg(960, 500, 20, 1400, '#c48bff', .14, 4) + parts(80, .5)
    body += '<path d="M560,470 C520,330 820,280 1080,300 C1380,320 1440,520 1250,620 C1050,700 700,690 580,560 C540,500 590,420 690,380" stroke="#ff2d95" stroke-width="12" fill="none" stroke-linecap="round" filter="url(#glow2)"/>'
    im = svg2pil(body)
    text(im, (960, 590), '$1,200', F('display', 300), fill=AMBAR, anchor='ms', glow=14, glowcol=AMBAR)
    text(im, (960, 690), 'MILLONES DE DÓLARES EN DEUDA', F('ui', 40), fill=TXT, anchor='ms', spacing=6)
    text(im, (1380, 300), 'ojo aquí', F('mano', 60), fill=MAGENTA, anchor='ls')
    fuente(im, 'FUENTE: EJEMPLO DE MUESTRA, 2026')
    save(im, 6)

# 7 · Mapa de México con pin que late y ruta punteada
def esc7():
    nb = ''.join(f'<path d="{p}" fill="#140c26" stroke="#2a1a48" stroke-width="2"/>' for p in MAPS['mexico_nb'])
    pins = MAPS['mx_pins']; a, b = pins['nuevo_leon'], pins['cdmx']
    body = f'<rect width="1920" height="1080" fill="{NOCHE}"/>{nb}'
    body += f'<path d="{MAPS["mexico"]}" fill="#a646ff" fill-opacity=".18" stroke="#a646ff" stroke-width="10" opacity=".55" filter="url(#glow)"/>'
    body += f'<path d="{MAPS["mexico"]}" fill="#1e1238" stroke="#c48bff" stroke-width="3.5"/>'
    body += f'<path d="M{a[0]},{a[1]} Q{a[0]+200},{(a[1]+b[1])/2} {b[0]},{b[1]}" stroke="{AMBAR}" stroke-width="6" fill="none" stroke-dasharray="4 16" stroke-linecap="round"/>'
    for (px, py), r in ((a, 1), (b, 1.3)):
        body += (f'<circle cx="{px}" cy="{py}" r="{46*r}" fill="none" stroke="{AMBAR}" stroke-width="3" opacity=".35"/>'
                 f'<circle cx="{px}" cy="{py}" r="{28*r}" fill="none" stroke="{AMBAR}" stroke-width="4" opacity=".7"/>'
                 f'<circle cx="{px}" cy="{py}" r="{12*r}" fill="{AMBAR}" filter="url(#glow2)"/>')
    im = svg2pil(body)
    text(im, (b[0] + 60, b[1] + 14), 'CDMX', F('display', 64), fill=TXT, anchor='ls', glow=6, glowcol=VIOLETA)
    text(im, (a[0] + 50, a[1] - 10), 'MONTERREY', F('display', 54), fill=TXT, anchor='ls')
    hud_lower(im, 'MÉXICO', 'DONDE TODO EMPEZÓ')
    hud_corner(im, 'PISTA 03 · EL MAPA')
    save(im, 7)

# 8 · Personajes
def esc8():
    body = f'<rect width="1920" height="1080" fill="url(#nsky)"/><rect y="880" width="1920" height="200" fill="url(#ground)"/>{parts(40)}'
    body += prota(260, 900, 2.3, face='smile') + ejecutivo(620, 900, 2.3) + person(940, 900, 2.0, GRISES[1], face='neutral', hood=False, rim=False, dim=.25)
    body += lupe(1260, 470, .85, 'smug', ang=-14) + lupe(1620, 470, .85, 'shock', ang=10) + lupe(1260, 860, .55, 'wink', ang=-6) + lupe(1620, 860, .55, 'focus', ang=6)
    im = svg2pil(body)
    for x, t in ((260, 'PROTAGONISTA'), (620, 'EJECUTIVO'), (940, 'EXTRA')):
        text(im, (x, 960), t, F('ui', 26), fill=LILA, anchor='ms', spacing=4)
    text(im, (1440, 200), 'LUPE', F('display', 90), fill=AMBAR, anchor='ms', glow=8, glowcol=AMBAR, spacing=4)
    save(im, 8)

if __name__ == '__main__':
    only = sys.argv[1:] or [str(i) for i in range(1, 9)]
    for n in only: globals()[f'esc{n}']()

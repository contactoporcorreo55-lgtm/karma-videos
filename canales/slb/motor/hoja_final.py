import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slb import *
M = os.path.join(HERE, '..', 'muestras')
Wd, Ht = 1800, 3060
im = Image.new('RGBA', (Wd, Ht), hexrgb(NOCHE) + (255,)); d = ImageDraw.Draw(im)
im.alpha_composite(svg2pil(rays_svg(1500, -80, 18, 1300, '#a646ff', .10, 6) + lupe(1560, 190, .62, 'smug', ang=-16), Wd, 420), (0, 0))
text(im, (70, 160), 'SE LO BUSCARON', F('display', 150), fill=TXT, anchor='ls', glow=12, glowcol=VIOLETA, spacing=2)
d.line([(74, 188), (860, 188)], fill=AMBAR, width=8)
text(im, (74, 245), 'Propuesta de identidad · ultravioleta principal + ámbar de la lupa + magenta del karma', F('ui_s', 32), fill=LILA, anchor='ls')
def sec(y, t):
    d.rectangle([70, y - 36, 79, y + 2], fill=VIOLETA); text(im, (100, y), t, F('display', 54), fill=TXT, anchor='ls', spacing=3)
sec(350, '1 · PALETA')
for i, (hx, lab) in enumerate(PALETA):
    x = 70 + (i % 6) * 280; y = 390 + (i // 6) * 215
    d.rounded_rectangle([x, y, x + 250, y + 120], 14, fill=hx, outline='#3a2a5a', width=2)
    if hx == VIOLETA: d.rounded_rectangle([x - 6, y - 6, x + 256, y + 126], 18, outline=TXT, width=4)
    text(im, (x, y + 160), hx, F('mono', 26), fill=TXT, anchor='ls')
    text(im, (x, y + 194), lab, F('ui_s', 24), fill=LILA, anchor='ls')
sec(900, '2 · TIPOGRAFÍA')
text(im, (70, 1060), 'SE LO BUSCARON', F('display', 150), fill=TXT, anchor='ls')
text(im, (1130, 990), 'Big Shoulders Display Black:', F('ui_s', 28), fill=LILA, anchor='ls')
text(im, (1130, 1028), 'títulos, cifras gigantes, capítulos', F('ui_s', 28), fill=LILA, anchor='ls')
text(im, (70, 1150), 'CIUDAD DE MÉXICO · PISTA 02', F('ui', 56), fill=VIOLETA, anchor='ls', spacing=3)
text(im, (1130, 1135), 'Manrope: HUD, etiquetas, tarjetas', F('ui_s', 28), fill=LILA, anchor='ls')
text(im, (70, 1230), 'FUENTE: REUTERS, 2026 · −9 %', F('mono', 44), fill=AMBAR, anchor='ls', spacing=1)
text(im, (1130, 1218), 'JetBrains Mono: datos, fuentes, expediente', F('ui_s', 28), fill=LILA, anchor='ls')
text(im, (70, 1325), '¡y aun así lo lanzaron!', F('mano', 74), fill=MAGENTA, anchor='ls')
text(im, (1130, 1305), 'Kalam: notas a mano y círculos', F('ui_s', 28), fill=LILA, anchor='ls')
sec(1440, '3 · ESCENAS DEL FORMATO')
caps = ['Calle de noche · protagonista con gorra', 'Primer plano + lupa + líneas', 'Sala de interrogatorio + Lupe',
        'Capítulo en carpeta de expediente', 'Panel isométrico con fuente', 'Cifra con rayos + círculo a mano',
        'Mapa con pines que laten', 'Personajes y mascota Lupe']
for i in range(8):
    fr = Image.open(f'{M}/slb_{i+1}.jpg').resize((540, 304), Image.LANCZOS)
    x = 70 + (i % 3) * 570; y = 1480 + (i // 3) * 385
    im.paste(fr, (x, y)); d.rectangle([x, y, x + 540, y + 304], outline='#3a2a5a', width=2)
    text(im, (x, y + 342), caps[i], F('ui_s', 26), fill=TXT, anchor='ls')
x = 70 + 2 * 570; y = 1480 + 2 * 385
d.rounded_rectangle([x, y, x + 540, y + 304], 12, fill=CARBON, outline='#3a2a5a', width=2)
text(im, (x + 30, y + 52), 'SONIDO (todo sintetizado)', F('ui', 26), fill=AMBAR, anchor='ls', spacing=2)
for j, t in enumerate(['Barrido de lupa en los cortes', 'Obturador de "foto de evidencia"', 'Sello de goma en sellos y capítulos',
                       'Tic de reloj en contadores', 'Bajo 808 en las revelaciones', 'Remate: 4 notas "se-lo-bus-ca-ron"']):
    text(im, (x + 30, y + 100 + j * 36), '·  ' + t, F('ui_s', 24), fill=TXT, anchor='ls')
text(im, (70, 2690), 'Distinta a los otros canales: Ya Les Tocó rojo · Selbst Schuld naranja y dorado · Bem Feito verde ·', F('ui_s', 30), fill=LILA, anchor='ls')
text(im, (70, 2732), "Ils l'ont cherché azul eléctrico. Aquí manda el ultravioleta, con lupa ámbar y expedientes manila.", F('ui_s', 30), fill=LILA, anchor='ls')
im = im.crop((0, 0, Wd, 2790))
im.convert('RGB').save(f'{M}/Se_Lo_Buscaron_Estilo.jpg', quality=90); print('ok')

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ylt import *
M = os.path.join(HERE, '..', 'muestras')
Wd, Ht = 1800, 2740
im = Image.new('RGBA', (Wd, Ht), hexrgb('#0d0607') + (255,))
d = ImageDraw.Draw(im)
text(im, (70, 140), 'YA LES TOCÓ', F('archivo', 130, 900, 62), fill=TXT, anchor='ls', glow=10, glowcol='#ff8a96')
text(im, (74, 195), 'Identidad visual del canal en español · rojo principal + paleta de apoyo', F('barlow_s', 38), fill='#e3c6bf', anchor='ls')
def sec(y, t):
    d.rectangle([70, y - 34, 78, y + 2], fill=ROJO); text(im, (96, y), t, F('barlow', 46), fill=TXT, anchor='ls', spacing=2)
sec(300, '1 · PALETA')
for i, (hx, lab) in enumerate(PALETA):
    x = 70 + (i % 6) * 280; y = 340 + (i // 6) * 210
    d.rounded_rectangle([x, y, x + 250, y + 120], 14, fill=hx, outline='#3a2a2c', width=2)
    if hx == '#FF3448': d.rounded_rectangle([x - 5, y - 5, x + 255, y + 125], 18, outline=TXT, width=4)
    text(im, (x, y + 158), hx, F('mono', 26), fill=TXT, anchor='ls')
    text(im, (x, y + 190), lab, F('barlow_s', 26), fill='#e3c6bf', anchor='ls')
sec(840, '2 · TIPOGRAFÍA')
text(im, (70, 1000), 'YA LES TOCÓ', F('archivo', 150, 900, 62), fill=TXT, anchor='ls')
text(im, (1100, 930), 'Archivo Black condensada (familia del logo):', F('barlow_s', 30), fill='#e3c6bf', anchor='ls')
text(im, (1100, 970), 'títulos, cifras gigantes, capítulos y texto sobre tomas', F('barlow_s', 30), fill='#e3c6bf', anchor='ls')
text(im, (70, 1110), 'TEXAS, EE. UU. · POR RESTAURANTE', F('barlow', 62), fill=ROJO, anchor='ls', spacing=4)
text(im, (1100, 1090), 'Barlow Condensed: etiquetas, HUD, subtítulos', F('barlow_s', 30), fill='#e3c6bf', anchor='ls')
text(im, (70, 1190), 'FUENTE: QSR MAGAZINE · KFC −146', F('mono', 46), fill=MOST, anchor='ls', spacing=2)
text(im, (1100, 1175), 'IBM Plex Mono: datos, fuentes, pizarra de bolsa', F('barlow_s', 30), fill='#e3c6bf', anchor='ls')
text(im, (70, 1285), '¡ya no cabe en la mesa!', F('brush', 76), fill=ROJO, anchor='ls')
text(im, (1100, 1265), 'Caveat Brush: notas a mano y stickers', F('barlow_s', 30), fill='#e3c6bf', anchor='ls')
sec(1400, '3 · ESCENAS DEL FORMATO')
caps = ['Calle de noche con el protagonista', 'Primer plano + líneas neuronales', 'Escenario con reflectores + mascota Tocó',
        'Capítulo en papel cuadriculado', 'Fondo negro tipo pizarra de bolsa', 'Texto gigante sobre toma real', 'Bloques 3D: turquesa vs rojo']
for i in range(7):
    fr = Image.open(f'{M}/ylt_{i+1}.jpg').resize((540, 304), Image.LANCZOS)
    x = 70 + (i % 3) * 570; y = 1440 + (i // 3) * 390
    im.paste(fr, (x, y)); d.rectangle([x, y, x + 540, y + 304], outline='#3a2a2c', width=2)
    text(im, (x, y + 345), caps[i], F('barlow_s', 30), fill=TXT, anchor='ls')
# personajes
x = 70 + 1 * 570; y = 1440 + 2 * 390
d.rounded_rectangle([x, y, x + 1110, y + 304], 10, fill='#2a0a12')
chars = svg2pil('<rect width="1920" height="1080" fill="none"/>' + person(130, 300, 1.15, AZUL, face='smile') + person(300, 300, 1.15, EJEC, face='sly') + arrow_mascot(640, 170, .6, 'smug'))
chars = chars.crop((0, 0, 1000, 320)).resize((950, 304))
im.alpha_composite(chars, (x + 40, y))
text(im, (x, y + 345), 'Protagonista crema · ejecutivo de negro · mascota Tocó', F('barlow_s', 30), fill=TXT, anchor='ls')
text(im, (70, 2690), 'Distinto a los otros canales: alemán naranja y dorado · portugués verde · francés azul eléctrico y frambuesa.', F('barlow_s', 32), fill='#e3c6bf', anchor='ls')
im.convert('RGB').save(f'{M}/Ya_Les_Toco_Estilo.jpg', quality=90)
print('ok')

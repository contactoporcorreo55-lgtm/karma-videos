# Entrega v2: UNA pista de overlays (V3), mapa de tiempos, lista de material con instrucciones exactas y guía .srt.
import os, sys
from shotlist import build, REAL
import anchors
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'motor', 'produccion'))
import entrega as E
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
VID = "Ils l'ont cherché - Doritos - ANIMACION COMPLETA.mp4"; OV = "Ils l'ont cherché - Doritos - OVERLAYS PISTA UNICA.mov"
shots = build()
import json
_W = [w for seg in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'whisper.json'))) for w in seg['w']]
def said(a, b): return ' '.join(w[2] for w in _W if a - .01 <= w[0] < b).replace(" '", "'")
T = lambda s: f"{s} — Ils l'ont cherché · Doritos · {E.tc(shots[-1].t1)} · 30 fps · 1920x1080"
E.timing_map(shots, said, f'{OUT}/mapa_de_tiempos.csv', T('MAPA DE TIEMPOS'), VID, OV)
n = E.material_list(shots, said, REAL, f'{OUT}/lista_material.csv', T('LISTA DE MATERIAL PARA EL EDITOR'))
E.guide_srt(shots, REAL, f'{OUT}/GUIA tomas del editor - Doritos.srt', OV)
print('tomas', n)
if '--no-ov' not in sys.argv: print(E.overlay_track(shots, OUT, OV))

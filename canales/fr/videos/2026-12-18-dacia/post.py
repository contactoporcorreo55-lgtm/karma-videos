# Entrega v2: UNA pista de overlays (V3), mapa de tiempos, lista de material con instrucciones exactas y guía .srt.
import os, sys
from shotlist import build, REAL
import anchors
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'motor', 'produccion'))
import entrega as E
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
VID = "Ils l'ont cherché - Dacia - ANIMACION COMPLETA.mp4"; OV = "Ils l'ont cherché - Dacia - OVERLAYS PISTA UNICA.mov"
shots = build()
T = lambda s: f"{s} — Ils l'ont cherché · Dacia · {E.tc(shots[-1].t1)} · 30 fps · 1920x1080"
E.timing_map(shots, anchors.said, f'{OUT}/mapa_de_tiempos.csv', T('MAPA DE TIEMPOS'), VID, OV)
n = E.material_list(shots, anchors.said, REAL, f'{OUT}/lista_material.csv', T('LISTA DE MATERIAL PARA EL EDITOR'))
E.guide_srt(shots, REAL, f'{OUT}/GUIA tomas del editor - Dacia.srt', OV)
print('tomas', n)
if '--no-ov' not in sys.argv: print(E.overlay_track(shots, OUT, OV))

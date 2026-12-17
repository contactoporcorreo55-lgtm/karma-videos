#!/bin/bash
# Doritos (formato v2): tiempos -> render por tramos -> audio -> mezcla -> pista única de overlays + mapa + lista + srt.
set -e
OUT=$1; NARR=$2; cd "$(dirname "$0")"; mkdir -p "$OUT"
python3 align.py
bash render_chunks.sh "$OUT"
python3 audio.py "$OUT"
ffmpeg -v error -y -i "$NARR" -ar 48000 -ac 2 "$OUT/narracion.wav"
ffmpeg -v error -y -i "$OUT/narracion.wav" -i "$OUT/efectos_sfx.wav" -i "$OUT/musica.wav" -filter_complex "[0]volume=1.0[n];[1]volume=0.55[s];[2]volume=0.5[m];[n][s][m]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -ar 48000 "$OUT/mezcla.wav"
ffmpeg -v error -y -i "$OUT/video_sin_audio.mp4" -i "$OUT/mezcla.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$OUT/Ils l'ont cherché - Doritos - ANIMACION COMPLETA.mp4"
python3 post.py "$OUT"
echo LISTO

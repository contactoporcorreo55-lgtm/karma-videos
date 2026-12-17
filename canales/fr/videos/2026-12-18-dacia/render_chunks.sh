#!/bin/bash
# Render por tramos de 120 s (2 en paralelo). Reanudable: los tramos terminados no se repiten.
OUT=$1; cd "$(dirname "$0")"; mkdir -p "$OUT/chunks"
END=$(python3 -c "from shotlist import build; print(build()[-1].t1)")
N=$(python3 -c "import math; print(math.ceil($END/120))")
seq 0 $((N-1)) | xargs -P 2 -I{} bash -c '
  i={}; f=$(printf "%s/chunks/c%02d.mp4" "'"$OUT"'" $i)
  [ -s "$f" ] && exit 0
  a=$((i*120)); b=$(python3 -c "print(min(($i+1)*120, '"$END"'))")
  python3 render.py $a $b "$f.tmp.mp4" > "$f.log" 2>&1 && mv "$f.tmp.mp4" "$f"'
ls "$OUT"/chunks/c*.mp4 | sort | sed "s|^|file |" > "$OUT/chunks/list.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$OUT/chunks/list.txt" -c copy "$OUT/video_sin_audio.mp4"
echo RENDER_OK

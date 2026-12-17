#!/bin/bash
# uso: chunks.sh i0 i1  (renderiza trozos de 70 s; salta los que ya están completos)
cd /home/claude/dor_w
for i in $(seq $1 $2); do
  a=$(python3 -c "print($i*70)"); b=$(python3 -c "print(min(1123,($i+1)*70))")
  f=out/ch/c$(printf %02d $i).mp4
  if ffprobe -v error -show_entries format=duration -of csv=p=0 $f >/dev/null 2>&1; then continue; fi
  python3 render.py $a $b $f.tmp.mp4 && mv $f.tmp.mp4 $f
done

#!/bin/bash
# uso: seg.sh i j  -> renderiza segmentos i y j (140 s cada uno) en paralelo
cd "$(dirname "$0")"
END=1133.79
for k in "$@"; do
  a=$(python3 -c "print($k*142)"); b=$(python3 -c "print(min(($k+1)*142,$END))")
  ( python3 render.py $a $b out/seg_$k.tmp.mp4 > out/seg_$k.log 2>&1 && mv out/seg_$k.tmp.mp4 out/seg_$k.mp4 ) &
done
wait
ls -la out/seg_*.mp4

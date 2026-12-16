#!/bin/bash
# uso: render_all.sh A B  -> renderiza [A,B) en tramos de 60 s (out/kavak2/seg_<inicio>.mp4)
cd "$(dirname "$0")"; A=$1; B=$2
for ((t=A; t<B; t+=60)); do
  e=$((t+60)); [ $e -gt $B ] && e=$B
  f=out/kavak2/seg_$(printf %05d $t).mp4
  [ -s "$f" ] && continue
  RANGE="$t $e" SL=shotlist_kavak python3 render.py $t $e "$f.tmp.mp4" && mv "$f.tmp.mp4" "$f"
done
echo FIN $A $B

#!/bin/bash
# uso: mezcla.sh "salida.mp4" DUR  -> une segmentos, mezcla narración+música (ducking)+efectos y normaliza a -14 LUFS
set -e; cd "$(dirname "$0")/out/crumbl"; OUT="$1"; DUR="$2"
ls seg_*.mp4 | sort -V | sed "s/.*/file '&'/" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy video.mp4
ffmpeg -v error -y -i ../../narracion_crumbl.wav -i musica.wav -i efectos.wav -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][sc];[1:a]volume=0.55[m];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=40:release=450:makeup=1[md];[2:a]volume=0.7[fx];[v][md][fx]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur=$DUR,atrim=0:$DUR[mix]" -map "[mix]" -c:a pcm_s16le mix_raw.wav
M=$(ffmpeg -v info -y -i mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$M" | grep "\"$1\"" | grep -o '[-0-9.]*' | head -1; }
ffmpeg -v error -y -i mix_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -c:a pcm_s16le mix.wav
ffmpeg -v error -y -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -maxrate 2400k -bufsize 4800k -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest "$OUT"
ffmpeg -v info -i "$OUT" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1

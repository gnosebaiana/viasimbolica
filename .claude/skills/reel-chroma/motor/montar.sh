#!/bin/bash
# Junta os trechos com o áudio em -14 LUFS. Uso: bash montar.sh saida.mp4
set -e
v/bin/python -c "import edit;open('out/l.txt','w').write(''.join(f\"file 's{s.i:02d}.mp4'\n\" for s in edit.segs))"
LN=$(ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json -f null - 2>&1 | grep -E 'input_i|input_tp|input_lra|input_thresh|target_offset' | tr -d ' ",\t'); eval $(echo "$LN" | sed 's/:/=/')
ffmpeg -v error -y -f concat -safe 0 -i out/l.txt -i mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9:measured_I=$input_i:measured_TP=$input_tp:measured_LRA=$input_lra:measured_thresh=$input_thresh:offset=$target_offset:linear=true" -c:v libx264 -preset fast -crf 20 -maxrate 12M -bufsize 18M -pix_fmt yuv420p -profile:v high -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$1"

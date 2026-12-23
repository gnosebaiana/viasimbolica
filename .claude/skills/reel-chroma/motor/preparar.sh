#!/bin/bash
# Uso: bash preparar.sh <pasta da skill identidade-via-simbolica> <video.mp4>
# Baixa as pinturas (domínio público, Web Gallery of Art), gera as fontes e instala o que falta.
set -e
IDV="$1"; ln -sf "$(realpath "$2")" src.mp4; mkdir -p art out
python3 -m venv v; v/bin/pip -q install numpy opencv-python-headless pillow scipy soundfile mido fonttools brotli sherpa-onnx
for p in b/bruegel/pieter_e/05/20dulle b/bruegel/pieter_e/05/21dulle b/bruegel/pieter_e/05/22dulle b/bruegel/pieter_e/06/01babel \
  e/eyck_van/jan/09ghent/1open3/l2soldi1 e/eyck_van/jan/09ghent/1open3/l2soldi2 e/eyck_van/jan/09ghent/1open3/l3adora4 \
  e/eyck_van/jan/09ghent/1open1/u4god1 e/eyck_van/jan/21paele/21paele1 t/toeput/1spring1 t/toeput/2summer t/toeput/5betwee1 d/david/1/cambyse12; do
  curl -sSf "https://www.wga.hu/art/$p.jpg" -o "art/$(echo $p | tr / _).jpg"
done
v/bin/python - "$IDV/assets/fontes" <<'P'
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as i
for n,o,w in(('Chillax-Variable','chi',600),('Satoshi-Variable','sat',800)):
    f=TTFont(f'{sys.argv[1]}/{n}.woff2');f=i(f,{'wght':w});f.flavor=None;f.save(o+'.ttf')
P
# trilha: precisa do fluidsynth e do banco de sons FluidR3
command -v fluidsynth >/dev/null || (apt-get update -q; apt-get install -y -q fluidsynth fluid-soundfont-gm) >/dev/null

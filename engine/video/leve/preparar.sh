#!/bin/bash
export VIDEO_FPS=24
cd /home/claude/otahstudio-midia/engine/video
for t in "$@"; do
  J=/home/claude/video/teste-$t/job; mkdir -p $J
  [ -f $J/01_analise.json ] || { rm -f $J/proxy.mp4; python3 analisar.py /home/claude/video/teste-$t/bruto.mov $J --transcricao /home/claude/video/teste-$t/palavras.json > $J/analise.log 2>&1; } || { echo "$t ERRO analisar"; continue; }
  [ -f $J/base_cor.mp4 ] || { python3 cor.py diagnostico $J > $J/cor.log 2>&1 && python3 cor.py aplicar $J >> $J/cor.log 2>&1; } || { echo "$t ERRO cor"; continue; }
  rm -f $J/proxy.mp4 /home/claude/video/teste-$t/bruto.mov
  echo "$t pronto"
done

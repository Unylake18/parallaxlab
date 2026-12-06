#!/bin/bash
# fila de render 540p15 (um lote por vez): bash fila.sh PA PB1 ...
cd /k/PycharmProjects/manim-fisica
for L in "$@"; do
  PYTHONIOENCODING=utf-8 uv run python videos_longos/yt_0088_energia_potencia_intensidade/render_lote.py $L > videos_longos/yt_0088_energia_potencia_intensidade/rl_$L.txt 2>&1
  echo "$L $(tail -1 videos_longos/yt_0088_energia_potencia_intensidade/rl_$L.txt)" >> videos_longos/yt_0088_energia_potencia_intensidade/fila_log.txt
done

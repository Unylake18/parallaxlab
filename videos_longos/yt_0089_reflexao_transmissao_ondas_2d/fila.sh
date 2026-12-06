#!/bin/bash
# fila de render 540p15 (um lote por vez): bash fila.sh PA PB1 ...
cd /k/PycharmProjects/manim-fisica
for L in "$@"; do
  RODADA=v2 timeout 6000 uv run --no-sync python videos_longos/yt_0089_reflexao_transmissao_ondas_2d/render_lote.py $L > videos_longos/yt_0089_reflexao_transmissao_ondas_2d/rl_$L.txt 2>&1
  echo "$L $(tail -1 videos_longos/yt_0089_reflexao_transmissao_ondas_2d/rl_$L.txt)" >> videos_longos/yt_0089_reflexao_transmissao_ondas_2d/fila_log.txt
done
echo FIM >> videos_longos/yt_0089_reflexao_transmissao_ondas_2d/fila_log.txt

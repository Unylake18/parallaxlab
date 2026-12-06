#!/bin/bash
cd /k/PycharmProjects/manim-fisica/videos_longos/yt_0089_reflexao_transmissao_ondas_2d
export RODADA=${RODADA:-final}
for grupo in "PH PA PB1 PT1" "PB2 PB3 PT5 PS"; do
  for L in $grupo; do ( timeout 3000 uv run --no-sync python render_lote.py $L --seco > rl_seco_$L.txt 2>&1 ) & done
  wait
done
echo FIMSECO > fim_seco.txt

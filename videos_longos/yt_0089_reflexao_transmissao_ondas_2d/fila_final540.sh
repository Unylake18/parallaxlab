#!/bin/bash
# render final 540p com voz: duas filas em paralelo (RODADA=final)
cd /k/PycharmProjects/manim-fisica/videos_longos/yt_0089_reflexao_transmissao_ondas_2d
export RODADA=final
( for L in PB2; do timeout 6000 uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1; echo "$L $(tail -1 rl_$L.txt)" >> fila_final_log.txt; done ) &
( for L in PH PA PB1 PT1 PB3 PT5 PS; do timeout 6000 uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1; echo "$L $(tail -1 rl_$L.txt)" >> fila_final_log.txt; done ) &
wait
echo FIMFINAL540 >> fila_final_log.txt

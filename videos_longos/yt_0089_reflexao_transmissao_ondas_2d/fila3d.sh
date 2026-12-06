#!/bin/bash
# 3D: passada seca → quadros Three.js → render real (bash fila3d.sh PT1 PT5); RODADA=final
cd /k/PycharmProjects/manim-fisica/videos_longos/yt_0089_reflexao_transmissao_ondas_2d
export RODADA=final PYTHONIOENCODING=utf-8
for L in "$@"; do
  timeout 1500 uv run --no-sync python render_lote.py $L --seco > rl_$L.txt 2>&1
  timeout 900 uv run --no-sync python gerar3d.py $L >> log_gerar3d.txt 2>&1
  timeout 3000 uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1
  echo "$L $(tail -1 rl_$L.txt)" >> fila_final_log.txt
done
echo FIM3D3 >> fila_final_log.txt

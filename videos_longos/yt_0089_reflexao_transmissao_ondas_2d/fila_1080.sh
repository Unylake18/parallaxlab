#!/bin/bash
# 1080p30 nativo: duas filas em paralelo (RODADA=final). Lotes 3D: seco → quadros Three.js 1920×1080 → real.
cd /k/PycharmProjects/manim-fisica/videos_longos/yt_0089_reflexao_transmissao_ondas_2d
export RODADA=final PYTHONIOENCODING=utf-8
um() {
  L=$1
  case $L in
    PT1|PT5)
      timeout 3000 uv run --no-sync python render_lote1080.py $L --seco > rl1080_$L.txt 2>&1
      timeout 1500 uv run --no-sync python gerar3d.py $L --1080 --tudo >> log_gerar3d_1080.txt 2>&1 ;;
  esac
  timeout 9000 uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1
  echo "$L $(tail -1 rl1080_$L.txt)" >> fila_1080_log.txt
}
( um PB2 ) &
( for L in PH PA PB1 PT1 PB3 PT5 PS; do um $L; done ) &
wait
echo FIM1080 >> fila_1080_log.txt

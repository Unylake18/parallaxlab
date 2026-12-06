#!/bin/bash
cd /k/PycharmProjects/manim-fisica/videos_longos/yt_0089_reflexao_transmissao_ondas_2d
export RODADA=final PYTHONIOENCODING=utf-8
timeout 1500 uv run --no-sync python render_lote.py PT5 --seco > rl_seco_PT5.txt 2>&1
timeout 900 uv run --no-sync python gerar3d.py PT5 >> log_gerar3d.txt 2>&1
timeout 3000 uv run --no-sync python render_lote.py PT5 > rl_PT5.txt 2>&1
timeout 3000 uv run --no-sync python render_lote1080.py PT5 --seco > rl1080_PT5.txt 2>&1
timeout 1500 uv run --no-sync python gerar3d.py PT5 --1080 --tudo >> log_gerar3d_1080.txt 2>&1
timeout 9000 uv run --no-sync python render_lote1080.py PT5 > rl1080_PT5.txt 2>&1
echo FIMREFAZ > fim_refaz.txt

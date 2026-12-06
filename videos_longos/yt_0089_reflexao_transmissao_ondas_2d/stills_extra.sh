#!/bin/bash
cd /k/PycharmProjects/manim-fisica/videos_longos/yt_0089_reflexao_transmissao_ondas_2d
export RODADA=final PYTHONIOENCODING=utf-8
# instantes extras (portão 17): B3-4 zoom e mini-cartão, B2-4 caneta do agrupamento, S1 em construção
uv run --no-sync python still.py PB3 165.0 "x17_B3-4_zoom" > /dev/null 2>&1
uv run --no-sync python still.py PB3 180.0 "x17_B3-4_linha5" > /dev/null 2>&1
uv run --no-sync python still.py PB3 190.0 "x17_B3-4_cartao" > /dev/null 2>&1
uv run --no-sync python still.py PB2 228.6 "x17_B2-4_agrupamento" > /dev/null 2>&1
uv run --no-sync python still.py PS 20.0 "x17_S1_meio" > /dev/null 2>&1
uv run --no-sync python still.py PS 30.0 "x17_S1_fim" > /dev/null 2>&1
echo FIMEXTRA > fim_extra.txt

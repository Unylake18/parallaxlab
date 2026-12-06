#!/bin/bash
# seco (sem render) de um lote com a voz real: confere atrasos de gatilho, estouro e deriva
L=$1
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=final MEDIA_DIR="$PWD/media_$L" SO_AUDITORIA=1
uv run --no-sync python -m manim -r 960,540 --fps 15 --progress_bar none --dry_run --disable_caching cena.py $L > log_seco_voz_$L.txt 2>&1
echo "$L fim" >> log_seco_voz_$L.txt

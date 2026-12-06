#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=final SO_AUDITORIA=1 PYTHONUNBUFFERED=1
for L in "$@"; do
  ( MEDIA_DIR="$PWD/media_$L" timeout 900 uv run --no-sync python -m manim -r 960,540 --fps 15 --progress_bar none --dry_run --disable_caching cena.py $L > log_seco_$L.txt 2>&1; echo "$L exit=$?" ) &
done
wait

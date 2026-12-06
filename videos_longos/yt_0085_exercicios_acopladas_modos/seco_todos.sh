#!/bin/bash
cd "$(dirname "$0")"
for L in "$@"; do
  MEDIA_DIR=$PWD/media_$L RODADA=v3 SO_AUDITORIA=1 PYTHONIOENCODING=utf-8 timeout 3000 "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" -m manim -r 960,540 --fps 15 --progress_bar none --dry_run --disable_caching cena.py $L > log_seco_$L.txt 2>&1
  echo "$L exit=$?" >> seco_todos.log
done
echo FIM >> seco_todos.log

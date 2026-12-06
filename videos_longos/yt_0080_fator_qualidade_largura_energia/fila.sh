#!/bin/bash
# yt_0080 · fila sequencial de lotes de preview. Uso: ./fila.sh LOTE...
cd "$(dirname "$0")"
for L in "$@"; do
  PYTHONIOENCODING=utf-8 timeout 3600 "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" render_lote.py $L > rl_$L.txt 2>&1
  echo "$L exit=$? $(tail -1 rl_$L.txt | head -c 200)"
done

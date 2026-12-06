#!/bin/bash
# yt_0079 · fila 1080p30 com repetição (até 3 tentativas por lote; MemoryError por concorrência de outra sessão). ./fila1080r.sh LOTE…
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8
for L in "$@"; do
  for k in 1 2 3; do
    echo "[fila] $L tentativa $k início $(date +%H:%M:%S)"
    "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" render_lote1080.py $L
    if [ -f "media1080_$L/videos/cena/1080p30/$L.mp4" ] && ! grep -aq "Traceback" "log1080_$L.txt"; then echo "[fila] $L OK $(date +%H:%M:%S)"; break; fi
    echo "[fila] $L falhou ($k) $(date +%H:%M:%S)"; sleep 60
  done
done
echo "[fila] FIM $*"

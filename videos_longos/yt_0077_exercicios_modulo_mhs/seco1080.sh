#!/bin/bash
# yt_0077 final: só as passadas secas 1080p30 (estados/<L>.json + pedidos 3D + log de gatilhos). uso: ./seco1080.sh LOTE…
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 FPS_RENDER=30 RODADA=final PYTHONUNBUFFERED=1
for C in "$@"; do
  mkdir -p "media1080_$C/Tex"; cp -n media_*/Tex/*.svg "media1080_$C/Tex/" 2>/dev/null || true
  SO_AUDITORIA=1 MEDIA_DIR="$PWD/media1080_$C" timeout 7200 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --dry_run --disable_caching cena.py $C > "log1080_seco_$C.txt" 2>&1
  echo "[seco] $C $(grep -c '^\[estouro\]' log1080_seco_$C.txt) estouros; atraso máx $(grep -o 'atraso [+-][0-9.]*s' log1080_seco_$C.txt | sort -t' ' -k2 -g | tail -1)"
done

#!/bin/bash
# yt_0073 · quadro parado 1920×1080 nativo de um lote no instante t (s do lote). uso: ./still.sh LOTE t [nome]
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 RODADA=${RODADA:-v3}
C=$1; T=$2; N=${3:-${C}_$T}
mkdir -p renders/still_${RODADA} "media_still_$N/Tex"
cp -n media_*/Tex/*.svg "media_still_$N/Tex/" 2>/dev/null || true
STILL=$T MEDIA_DIR="$PWD/media_still_$N" timeout 1800 "$PY" -m manim -r 1920,1080 --fps 15 --progress_bar none --disable_caching -s cena.py $C > "renders/still_${RODADA}/log_$N.txt" 2>&1
f=$(ls media_still_$N/images/cena/*.png 2>/dev/null | head -1); [ -n "$f" ] && cp "$f" "renders/still_${RODADA}/$N.png" && rm -rf media_still_$N
echo "$N $( [ -f renders/still_${RODADA}/$N.png ] && echo ok || tail -3 renders/still_${RODADA}/log_$N.txt)"

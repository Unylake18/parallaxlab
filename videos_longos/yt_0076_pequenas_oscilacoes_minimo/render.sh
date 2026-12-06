#!/bin/bash
# yt_0076 · preview 960×540 / 15 fps por lote: passada seca (auditoria + pedidos 3D) → r76.js → passada real. uso: ./render.sh LOTE
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 RODADA=${RODADA:-v2} PYTHONUNBUFFERED=1
C=$1; shift
mkdir -p "media_$C/Tex"
cp -n media_*/Tex/*.svg "media_$C/Tex/" 2>/dev/null || true
T0=$(date +%s)
SO_AUDITORIA=1 MEDIA_DIR="$PWD/media_$C" timeout 3600 "$PY" -m manim -r 960,540 --fps 15 --progress_bar none --dry_run --disable_caching cena.py $C > "log_seco_$C.txt" 2>&1
T1=$(date +%s)
"$PY" ped3d.py $C 960x540 > "log3d_$C.txt" 2>&1
T2=$(date +%s)
MEDIA_DIR="$PWD/media_$C" timeout 5400 "$PY" -m manim -r 960,540 --fps 15 --progress_bar none --disable_caching "$@" cena.py $C > "log_$C.txt" 2>&1
T3=$(date +%s)
echo "[render] $C seco $((T1 - T0))s · 3d $((T2 - T1))s · manim $((T3 - T2))s · total $((T3 - T0))s" >> "log_$C.txt"
tail -3 "log_$C.txt"

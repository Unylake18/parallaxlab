#!/bin/bash
# yt_0077 final: render 1920×1080 @ 30 fps de um lote (CRF 14 pelo template/qualidade.py): passada seca → r77.js 1920×1080 → passada real.
# uso: ./render1080.sh LOTE   Saída: media1080_<L>/videos/cena/1080p30/<L>.mp4 e log1080_<L>.txt
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 FPS_RENDER=30 RODADA=final PYTHONUNBUFFERED=1
C=$1
mkdir -p "media1080_$C/Tex"
cp -n media_*/Tex/*.svg "media1080_$C/Tex/" 2>/dev/null || true
T0=$(date +%s)
SO_AUDITORIA=1 MEDIA_DIR="$PWD/media1080_$C" timeout 7200 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --dry_run --disable_caching cena.py $C > "log1080_seco_$C.txt" 2>&1
T1=$(date +%s)
"$PY" ped3d.py $C 1920x1080 > "log1080_3d_$C.txt" 2>&1
T2=$(date +%s)
MEDIA_DIR="$PWD/media1080_$C" timeout 21600 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --disable_caching cena.py $C > "log1080_$C.txt" 2>&1
T3=$(date +%s)
echo "[render1080] $C seco $((T1 - T0))s · 3d $((T2 - T1))s · manim $((T3 - T2))s · total $((T3 - T0))s" >> "log1080_$C.txt"
tail -2 "log1080_$C.txt"

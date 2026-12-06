#!/bin/bash
# yt_0081 · só a passada seca (auditoria) de um lote. Uso: ./seco.sh LOTE
cd "$(dirname "$0")"
L=$1
mkdir -p media_$L/Tex
cp -n media_*/Tex/*.svg media_$L/Tex/ 2>/dev/null
PYTHONIOENCODING=utf-8 PYTHONUNBUFFERED=1 SO_AUDITORIA=1 MEDIA_DIR="$(pwd)/media_$L" timeout 3000 \
  "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" -m manim -r 960,540 --fps 15 --progress_bar none --dry_run --disable_caching cena.py $L > log_seco_$L.txt 2>&1
echo "$L exit=$?"; grep -E "^\[(flash-total|fadein-total|borda-total|sobreposicao-total|tempo|deriva|3d)\]|Error|Traceback" log_seco_$L.txt | head -12

#!/bin/bash
# yt_0073 · passada seca com Q-SOBRE de um lote (sem quadros). uso: ./seco.sh LOTE
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 RODADA=${RODADA:-v3} PYTHONUNBUFFERED=1
C=$1; shift
mkdir -p "media_$C/Tex"
cp -n media_*/Tex/*.svg "media_$C/Tex/" 2>/dev/null || true
QA_SOBRE=1 SO_AUDITORIA=1 MEDIA_DIR="$PWD/media_$C" timeout 1800 "$PY" -m manim -r 960,540 --fps 15 --progress_bar none --dry_run --disable_caching cena.py $C > "log_sobre_$C.txt" 2>&1
grep -E "Traceback|Error|error:|gatilho-sem|estouro|\[flash\]|AVISO|deriva|tempo\] total|mhs\]" "log_sobre_$C.txt" | head -40

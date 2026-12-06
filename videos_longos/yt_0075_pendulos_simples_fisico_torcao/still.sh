#!/bin/bash
# yt_0075 · quadro parado 1920×1080 nativo de um lote no instante t (s do lote), com a camada 3D em 1080p.
# uso: ./still.sh LOTE t [nome]. 1ª passada registra o spec 3D do quadro; o r75.js renderiza; 2ª passada grava o still.
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 RODADA=${RODADA:-v1}
C=$1; T=$2; N=${3:-${C}_$T}
mkdir -p renders/still "media_still_$N/Tex"
cp -n media_*/Tex/*.svg "media_still_$N/Tex/" 2>/dev/null || true
for passo in 1 2; do
  PED_TAG="still_$N" STILL=$T MEDIA_DIR="$PWD/media_still_$N" timeout 1800 "$PY" -m manim -r 1920,1080 --fps 15 --progress_bar none --disable_caching -s cena.py $C > "renders/still/log_$N.txt" 2>&1
  if [ $passo = 1 ]; then "$PY" ped3d.py "still_$N" 1920x1080 > "renders/still/log3d_$N.txt" 2>&1; fi
  grep -q '"objs"' "threejs/ped/still_${N}_1920x1080.json" 2>/dev/null || break
done
f=$(ls media_still_$N/images/cena/*.png 2>/dev/null | head -1); [ -n "$f" ] && cp "$f" "renders/still/$N.png" && rm -rf "media_still_$N"
echo "$N $( [ -f renders/still/$N.png ] && echo ok || tail -3 renders/still/log_$N.txt)"

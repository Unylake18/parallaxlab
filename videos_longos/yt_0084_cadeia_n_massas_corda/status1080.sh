#!/bin/bash
cd "$(dirname "$0")"
for L in PH PA PB1 PB2 PB3 PB4 PS; do
  r=$(grep -a "^\[render\]" rl1080_$L.txt 2>/dev/null | tail -n1 | cut -c1-70)
  e=$(grep -ac "ERRO" rl1080_$L.txt 2>/dev/null)
  mp=$([ -f media1080_$L/videos/cena/1080p30/$L.mp4 ] && echo mp4 || echo -)
  echo "$L $mp erro=$e $r"
done
date +%H:%M

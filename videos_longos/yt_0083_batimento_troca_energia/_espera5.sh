#!/bin/bash
cd "K:/PycharmProjects/manim-fisica/videos_longos/yt_0083_batimento_troca_energia"
for i in $(seq 1 900); do
  ok=0
  for l in PB1 PB2 PB3 PB4 PH PA PS; do
    if tr '\r' '\n' < rl1080_$l.txt 2>/dev/null | grep -qE '^\[render\]|ERRO'; then ok=$((ok+1)); fi
  done
  if [ $ok -ge 7 ]; then break; fi
  sleep 30
done
for l in PB1 PB2 PB3 PB4 PH PA PS; do echo "$l: $(tr '\r' '\n' < rl1080_$l.txt | grep -E '^\[render\]|ERRO' | tail -1 | cut -c1-120)"; done
echo "540 PB1: $(tr '\r' '\n' < rl_PB1.txt | grep -E '^\[render\]|ERRO' | tail -1)"

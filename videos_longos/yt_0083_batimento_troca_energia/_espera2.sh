#!/bin/bash
cd "K:/PycharmProjects/manim-fisica/videos_longos/yt_0083_batimento_troca_energia"
for i in $(seq 1 300); do
  ok=0
  for l in PA PB1 PB2 PB4; do
    if tr '\r' '\n' < rl_$l.txt 2>/dev/null | grep -qE '^\[render\]|ERRO'; then ok=$((ok+1)); fi
  done
  if tr '\r' '\n' < rl_PB3seco.txt 2>/dev/null | grep -qE '^\[seco\]|ERRO'; then ok=$((ok+1)); fi
  if [ $ok -ge 5 ]; then break; fi
  sleep 15
done
for l in PA PB1 PB2 PB4; do echo "$l: $(tr '\r' '\n' < rl_$l.txt | grep -E '^\[render\]|ERRO' | tail -1 | cut -c1-120)"; done
echo "PB3seco: $(tr '\r' '\n' < rl_PB3seco.txt | grep -E '^\[seco\]|ERRO' | tail -1)"

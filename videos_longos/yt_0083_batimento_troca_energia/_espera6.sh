#!/bin/bash
cd "K:/PycharmProjects/manim-fisica/videos_longos/yt_0083_batimento_troca_energia"
for i in $(seq 1 900); do
  a=$(tr '\r' '\n' < rl1080_PB1.txt 2>/dev/null | grep -cE '^\[render\]|ERRO')
  b=$(tr '\r' '\n' < rl_PB1.txt 2>/dev/null | grep -cE '^\[render\]|ERRO')
  if [ "$a" -ge 1 ] && [ "$b" -ge 1 ]; then break; fi
  sleep 30
done
echo "1080 PB1: $(tr '\r' '\n' < rl1080_PB1.txt | grep -E '^\[render\]|ERRO' | tail -1)"
echo "540 PB1: $(tr '\r' '\n' < rl_PB1.txt | grep -E '^\[render\]|ERRO' | tail -1)"

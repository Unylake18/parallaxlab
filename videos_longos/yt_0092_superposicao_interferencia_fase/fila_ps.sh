#!/bin/bash
# PS: seca → quadros Three.js → render real
cd "$(dirname "$0")"
timeout 7000 uv run --no-sync python render_lote.py PS --seco > rl_PSf.txt 2>&1
uv run --no-sync python gerar3d.py PS >> rl_PSf.txt 2>&1
timeout 7000 uv run --no-sync python render_lote.py PS --real >> rl_PSf.txt 2>&1

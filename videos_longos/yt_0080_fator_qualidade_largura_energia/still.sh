#!/bin/bash
# yt_0080 · still nativo 1920×1080 no instante t (s do lote). Uso: ./still.sh LOTE t [nome]
cd "$(dirname "$0")"
"K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" still.py "$@"

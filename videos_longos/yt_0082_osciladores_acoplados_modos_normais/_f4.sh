export RODADA=v2 PYTHONIOENCODING=utf-8
printf "PB3\nPB4\nPB2\nPB1\nPA\nPS\nPH\n" | xargs -P 3 -I{} sh -c 'uv run python render_lote.py {} > _real_{}.txt 2>&1'
echo FIM > _f4.fim

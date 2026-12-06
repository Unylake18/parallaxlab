"""yt_0085 · mede a largura das linhas da coluna (marcação «C|tex» / ‹TEXTO›) antes do render.
Uso: python larg.py arquivo.txt  (uma linha da coluna por linha do arquivo; '#'=moldura, '~'=recuo, '✓ '/'⚠ '=ícone)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x85 import COLX, XMAX, Lm  # noqa: E402

for ln in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if not ln.strip() or ln.startswith("//"):
        continue
    mk = ln.lstrip("%&#")
    x0 = COLX
    if mk.startswith("~"):
        mk = mk[1:]
        x0 += 0.42
    if mk.startswith(("✓ ", "⚠ ")):
        mk = mk[2:]
        x0 += 0.42
    try:
        m = Lm(mk)
        d = x0 + m.width
        print(f"{'ESTOURA' if d > XMAX + 0.005 else 'ok     '} {d:6.2f}  {ln[:90]}")
    except Exception as e:
        print(f"ERRO    {e!s:.80}  {ln[:90]}")

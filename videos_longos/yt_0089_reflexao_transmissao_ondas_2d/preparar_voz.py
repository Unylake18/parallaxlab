"""yt_0089 · prepara o texto de gravação a partir da narração v3 (gatilhos em negrito ficam só em referencia/).
Saída: narracao_tags.md (seção "## Texto corrido (para gravação)": tags [ ] mantidas, sem **, um parágrafo por linha de fala) e estatística de palavras.
Uso: uv run --no-sync python preparar_voz.py"""
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FONTE = AQUI / "referencia" / "final" / "referencia/fisica2_24t4_narracao_v3.md"


def paragrafos():
    pars = []
    for ln in FONTE.read_text(encoding="utf-8").splitlines():
        if not ln.strip().startswith("["):          # só os parágrafos de fala (começam pela tag emocional)
            continue
        pars.append(re.sub(r"\s+", " ", ln.replace("**", "")).strip())
    return pars


if __name__ == "__main__":
    pars = paragrafos()
    corpo = "\n\n".join(pars)
    (AQUI / "narracao_tags.md").write_text(
        "# Narração yt_0089 (v3) · texto para gravação\n\nTags de emoção do ElevenLabs v4; gatilhos em negrito ficam só em referencia/.\n\n"
        "## Texto corrido (para gravação)\n\n" + corpo + "\n", encoding="utf-8")
    palavras = len(re.findall(r"\w+", re.sub(r"\[[^\]]*\]", "", corpo)))
    print(f"{len(pars)} parágrafos; {palavras} palavras; estimativa a 3 p/s = {palavras / 3 / 60:.2f} min; limite +15 % = {palavras / 3 * 1.15 / 60:.2f} min")

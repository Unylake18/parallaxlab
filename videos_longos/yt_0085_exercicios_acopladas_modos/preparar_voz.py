"""yt_0085 · prepara o texto de gravação a partir da narração v1.2 (gatilhos em negrito ficam só em referencia/).
Saída: narracao_tags.md (seção "## Texto corrido (para gravação)": tags [ ] mantidas, sem **, um parágrafo por linha de fala, só o texto das 25 seções)
e estatística de palavras. Uso: python preparar_voz.py"""
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FONTE = AQUI / "referencia" / "fisica2_23e1_narracao_v1_2.md"


def paragrafos():
    pars, em_secao = [], False
    for ln in FONTE.read_text(encoding="utf-8").split("\n---\n")[0].splitlines():
        if ln.startswith("## "):
            em_secao = True
            continue
        if not em_secao or not ln.strip() or ln.startswith("#") or ln.startswith(">"):
            continue
        pars.append(re.sub(r"\s+", " ", ln.replace("**", "")).strip())
    return pars


if __name__ == "__main__":
    pars = paragrafos()
    corpo = "\n\n".join(pars)
    (AQUI / "narracao_tags.md").write_text(
        "# Narração yt_0085 (v1.2) · texto para gravação\n\nTags de emoção do ElevenLabs v4; gatilhos em negrito ficam só em referencia/.\n\n"
        "## Texto corrido (para gravação)\n\n" + corpo + "\n", encoding="utf-8")
    palavras = len(re.findall(r"\w+", re.sub(r"\[[^\]]*\]", "", corpo)))
    tags = sorted(set(re.findall(r"\[[^\]]*\]", corpo)))
    print(f"{len(pars)} parágrafos; {palavras} palavras; estimativa a 3 p/s = {palavras / 3 / 60:.2f} min; limite +15 % = {palavras / 3 * 1.15 / 60:.2f} min")
    print("tags:", tags)

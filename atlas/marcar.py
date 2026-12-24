"""Marcação automática no Atlas publicado: do vídeo entregue ao documento do banco da página.

A página publicada lê as situações na coleção `status` do próprio banco e recalcula na hora feitos, custo e a
ordem de Prioridade. Este script não acessa a rede: descobre a posição do vídeo no plano e guarda a gravação numa
fila local; quem grava é o Claude Code, com a ferramenta de banco do Artifact (ver atlas/LEIA-ME.md).

Uso, na raiz do repositório:
    uv run python atlas/marcar.py yt_0286        # põe na fila como entregue e mostra o que gravar
    uv run python atlas/marcar.py                # mostra o que ainda está na fila
    uv run python atlas/marcar.py --ok yt_0286   # tira da fila, depois de gravado e conferido na página

O videos/entregar.py chama enfileirar() no fim de cada entrega. Curtos (vid_NNNN) não têm posição no plano e não
entram na fila.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys

import atlas

FILA = Path(__file__).resolve().parent / "fila_marcacoes.json"
ARTIFACT = "https://claude.ai/artifact/TFdJzpBzZSEbuvUeHUng2j"
SLUG = "d498651b-7c3e-444d-a75f-ffe69982d458"


def posicao(yt: str, plans: dict) -> tuple[str, str] | None:
    """(slot, título) do vídeo no plano: pelo vídeo já ligado ao item ou pelo número reservado em `yts`."""
    reservado = None
    for dk, plano in plans.items():
        for disp, p in plano.items():
            nt, extras, yts = len(p["t"]), p.get("x") or [], p.get("yts") or []
            for i in range(nt + p["e"]):
                teoria = i < nt
                item = p["t"][i] if teoria else (extras[i - nt] if i - nt < len(extras) else "Integrador do módulo")
                if isinstance(item, dict) and "r" in item:
                    continue
                titulo = item["t"] if isinstance(item, dict) else item
                achado = f"{dk}|{disp}|{'T' if teoria else 'E'}{i + 1 if teoria else i - nt + 1}", titulo
                if isinstance(item, dict) and item.get("ok") == yt:
                    return achado
                if i < len(yts) and yts[i] == yt:
                    reservado = achado
    return reservado


def operacao(yt: str, plans: dict) -> dict | None:
    """Gravação para a coleção `status`, no mesmo formato do botão "Marcar vídeos" da página."""
    pos = posicao(yt, plans)
    if not pos:
        return None
    slot, titulo = pos
    agora = datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    return {"op": "merge", "path": "status/" + re.sub(r"[^A-Za-z0-9_-]", "_", slot),
            "data": {"slot": slot, "s": "entregue", "id": yt, "t": titulo, "at": agora}}


def ler_fila() -> dict:
    return json.loads(FILA.read_text(encoding="utf-8")) if FILA.exists() else {}


def gravar_fila(fila: dict) -> None:
    FILA.write_text(json.dumps(fila, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def enfileirar(yt: str) -> bool:
    op = operacao(yt, atlas.carregar()[1])
    if not op:
        return False
    fila = ler_fila()
    fila[yt] = op
    gravar_fila(fila)
    return True


def instrucoes() -> str:
    fila = ler_fila()
    if not fila:
        return "ATLAS: nada pendente para marcar na página publicada."
    return "\n".join([
        f"ATLAS: FALTA MARCAR NA PÁGINA PUBLICADA ({len(fila)}). A entrega só termina depois deste passo.",
        f"Artifact: {ARTIFACT} (slug {SLUG}; público) · coleção: status",
        "Grave cada operação abaixo com a ferramenta de banco do Artifact (se o documento já existir, leia antes e",
        "informe a versão dele; se já estiver como entregue, não grave). Não republique a página. Releia para conferir",
        "e rode: uv run python atlas/marcar.py --ok " + " ".join(fila),
        json.dumps(list(fila.values()), ensure_ascii=False, indent=1)])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("videos", nargs="*", help="yt_NNNN")
    ap.add_argument("--ok", action="store_true", help="tira os vídeos da fila (já gravados na página)")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if a.ok:
        gravar_fila({k: v for k, v in ler_fila().items() if k not in a.videos})
    else:
        for yt in a.videos:
            if not enfileirar(yt):
                print(f"{yt}: sem posição no plano do atlas; nada a marcar")
    print(instrucoes())


if __name__ == "__main__":
    main()

"""Atlas Parallax Lab: carrega os dados de atlas/dados, valida e gera a página.

Uso:
    uv run python atlas/atlas.py                 # valida e gera docs/mapa_interativo/mapa_parallax_lab.html
    uv run python atlas/atlas.py --validar       # só valida
    uv run python atlas/atlas.py --igual ARQ     # gera e confere que o resultado é byte a byte igual a ARQ

Erros de validação interrompem o build; avisos só são listados.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


RAIZ = Path(__file__).resolve().parent
DADOS = RAIZ / "dados"
PAGINA = RAIZ / "pagina"
SAIDA_PADRAO = RAIZ.parent / "docs" / "mapa_interativo" / "mapa_parallax_lab.html"

STATUS_VIDEO = {"entregue", "producao"}
FORMATOS = {"longo", "curto"}
# IDs internos de módulo: "4.10", "EM 7.2", "MA 1.1"...
RE_ID = re.compile(r"\b(?:(?:EM|MA|MQ|FE|FM|FC|MS|GA|PE) )?\d+\.\d+\b")


def _ler(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def carregar() -> tuple[dict, dict]:
    """Devolve (DATA, PLANS) na mesma forma e ordem que a página usa."""
    ordem = _ler(DADOS / "ordem.json")
    arquivos = {k: _ler(DADOS / "disciplinas" / f"{k}.json") for k in ordem["disciplinas"]}
    extras = sorted(p.stem for p in (DADOS / "disciplinas").glob("*.json") if p.stem not in arquivos)
    if extras:
        sys.exit(f"ERRO: disciplinas fora de dados/ordem.json: {extras}")
    data = {"discs": [arquivos[k]["disciplina"] for k in ordem["disciplinas"]],
            "vids": _ler(DADOS / "videos.json")}
    plans = {k: arquivos[k]["plano"] for k in ordem["planos"]}
    return data, plans


def validar(data: dict, plans: dict) -> tuple[list[str], list[str]]:
    erros: list[str] = []
    avisos: list[str] = []
    mods = {}
    for d in data["discs"]:
        k = d["key"]
        if k != d.get("key") or not d.get("name"):
            erros.append(f"disciplina {k}: sem nome")
        for m in d["mods"]:
            if m["id"] in mods:
                erros.append(f"módulo {m['id']} repetido ({mods[m['id']][0]} e {k})")
            mods[m["id"]] = (k, m)
        disps = Counter(m["disp"] for m in d["mods"])
        erros += [f"{k}: número de exibição {x} repetido" for x, c in disps.items() if c > 1]
        for b in d.get("blocks") or []:
            for i in b.get("ids", []):
                if i not in mods or mods[i][0] != k:
                    erros.append(f"{k}: bloco '{b['name']}' cita módulo {i} que não é da disciplina")

    # pré-requisitos: referência a módulo inexistente, a si mesmo e ciclos
    grafo = defaultdict(set)
    for mid, (k, m) in mods.items():
        txt = (m.get("f") or {}).get("Pré-requisitos", "")
        for ref in RE_ID.findall(txt):
            if ref == mid:
                erros.append(f"módulo {mid} ({k} {m['disp']}) é pré-requisito de si mesmo")
            elif ref not in mods:
                avisos.append(f"módulo {mid} ({k} {m['disp']}): pré-requisito {ref} não existe")
            else:
                grafo[mid].add(ref)
    cor = {}

    def dfs(u, pilha):
        cor[u] = 1
        for v in grafo[u]:
            if cor.get(v) == 1:
                ciclo = pilha[pilha.index(v):] + [v]
                # o texto é livre ("a demonstração vem em 8.15"), então ciclo é aviso
                avisos.append("ciclo de pré-requisitos: " + " → ".join(ciclo))
            elif v not in cor:
                dfs(v, pilha + [v])
        cor[u] = 2

    for u in list(grafo):
        if u not in cor:
            dfs(u, [u])

    # vídeos
    vids = {}
    for v in data["vids"]:
        if v["id"] in vids:
            erros.append(f"vídeo {v['id']} repetido")
        vids[v["id"]] = v
        if v["m"] not in mods:
            erros.append(f"vídeo {v['id']}: módulo {v['m']} não existe")
            continue
        if v["s"] not in STATUS_VIDEO:
            erros.append(f"vídeo {v['id']}: situação '{v['s']}' inválida")
        if v["k"] not in FORMATOS:
            erros.append(f"vídeo {v['id']}: formato '{v['k']}' inválido")
        topicos = mods[v["m"]][1]["topics"]
        codigos = {c for t in topicos for c in re.findall(r"\((\d+(?:\.\d+)+)\)", t)}
        for c in v.get("c") or []:
            ok = c == "all" or c in codigos or (re.fullmatch(r"#\d+", c) and int(c[1:]) < len(topicos))
            if not ok:
                avisos.append(f"vídeo {v['id']}: tópico {c} não está no módulo {v['m']} (não marca nada)")

    # planos
    por_disp = {(mods[i][0], m["disp"]): m for i, (_, m) in mods.items()}
    for k, plano in plans.items():
        for disp, p in plano.items():
            if (k, disp) not in por_disp:
                erros.append(f"plano {k} {disp}: módulo não existe")
            for it in p["t"]:
                if isinstance(it, dict) and it.get("ok") and it["ok"] not in vids:
                    erros.append(f"plano {k} {disp}: '{it['t']}' marcado com {it['ok']}, que não está em videos.json")
                if isinstance(it, dict) and "r" in it:
                    alvo = mods.get(it.get("u"))
                    if not alvo:
                        erros.append(f"plano {k} {disp}: reaproveita módulo {it.get('u')} inexistente")
                        continue
                    dk, am = alvo
                    rdisp, _, rt = it["r"].rpartition("-")
                    ap = plans.get(dk, {}).get(rdisp)
                    if rdisp != am["disp"] or not ap or not re.fullmatch(r"T\d+", rt) or int(rt[1:]) > len(ap["t"]):
                        erros.append(f"plano {k} {disp}: reaproveitamento {it['r']} não encontrado em {dk}")
        for disp in {m["disp"] for (dk, _), m in por_disp.items() if dk == k} - set(plano):
            avisos.append(f"plano {k}: módulo {disp} sem plano de vídeos")
    for k in {d["key"] for d in data["discs"]} - set(plans):
        avisos.append(f"disciplina {k} sem plano de vídeos")
    return erros, avisos


def _json(o) -> str:
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")


def gerar(data: dict, plans: dict) -> str:
    js = (PAGINA / "app.js").read_text(encoding="utf-8")
    js = js.replace("__DATA__", _json(data), 1).replace("__PLANS__", _json(plans), 1)
    html = (PAGINA / "estrutura.html").read_text(encoding="utf-8")
    css = (PAGINA / "estilo.css").read_text(encoding="utf-8")
    return html.replace("__CSS__", css, 1).replace("__JS__", js, 1)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--validar", action="store_true", help="só valida, não gera")
    ap.add_argument("--saida", type=Path, default=SAIDA_PADRAO)
    ap.add_argument("--igual", type=Path, help="confere que a página gerada é igual a este arquivo")
    a = ap.parse_args()

    data, plans = carregar()
    erros, avisos = validar(data, plans)
    for x in avisos:
        print("aviso:", x)
    for x in erros:
        print("ERRO:", x)
    print(f"{len(data['discs'])} disciplinas · {sum(len(d['mods']) for d in data['discs'])} módulos · "
          f"{len(data['vids'])} vídeos · {len(erros)} erros · {len(avisos)} avisos")
    if erros:
        sys.exit(1)
    if a.validar:
        return
    html = gerar(data, plans)
    if a.igual:
        ref = a.igual.read_text(encoding="utf-8")
        if html != ref:
            i = next((i for i, (x, y) in enumerate(zip(html, ref)) if x != y), min(len(html), len(ref)))
            sys.exit(f"DIFERENTE de {a.igual} a partir do caractere {i}: {html[i:i+80]!r} × {ref[i:i+80]!r}")
        print(f"igual a {a.igual}")
    a.saida.parent.mkdir(parents=True, exist_ok=True)
    a.saida.write_text(html, encoding="utf-8")
    print("gerado:", a.saida)


if __name__ == "__main__":
    main()

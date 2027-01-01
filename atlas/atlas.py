"""Atlas Parallax Lab: carrega os dados de atlas/dados, valida e gera a página.

Uso:
    uv run python atlas/atlas.py                 # valida e gera docs/mapa_interativo/mapa_parallax_lab.html
    uv run python atlas/atlas.py --validar       # só valida
    uv run python atlas/atlas.py --igual ARQ     # gera e confere que o resultado é byte a byte igual a ARQ
    uv run python atlas/atlas.py --emitir-ids    # dá atlas_id aos vídeos planejados novos e grava os JSON
    uv run python atlas/atlas.py --incorporar    # aplica dados/marcacoes_banco.json aos dados-base e esvazia o arquivo

Status calculado do repositório (sempre, salvo --sem-repo): cada pasta videos_longos/yt_* ou videos/vid_* com
ficha.md conta como "em produção"; está "entregue" se a ficha diz `situacao: entregue [AAAA-MM-DD]` (ou publicado) ou se a
pasta está em videos/entregas_registro.json. `publicado: AAAA-MM-DD https://youtu.be/...` marca o vídeo no ar.
Um curto com `divulga: yt_NNNN` fica ligado ao longo. `fase:` (pauta, roteiro, preview, voz, final) mostra em
que etapa está um vídeo em produção. Com `atlas_id:` a ficha liga o vídeo ao plano (e o cria no
atlas se ainda não existir). O repositório só faz a situação avançar; para voltar, edite dados/videos.json.

IDs estáveis (atlas_id): cada vídeo planejado de teoria tem "a" (ex.: "C3-3.11-T1") e cada plano tem "ea"
com os IDs dos exercícios (ex.: ["C3-3.11-E1"]). Um ID nunca muda nem é reaproveitado: vídeo novo no meio
de um módulo recebe o próximo número livre; vídeo removido vai para dados/ids_retirados.json.

Erros de validação interrompem o build; avisos só são listados.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


RAIZ = Path(__file__).resolve().parent
DADOS = RAIZ / "dados"
PAGINA = RAIZ / "pagina"
SAIDA_PADRAO = RAIZ.parent / "docs" / "mapa_interativo" / "mapa_parallax_lab.html"

STATUS_VIDEO = {"entregue", "producao"}
FORMATOS = {"longo", "curto"}
# IDs internos de módulo: "4.10", "EM 7.2", "MA 1.1"...
# o Eletromagnetismo usa um módulo por capítulo do Griffiths: "EM 2"
RE_ID = re.compile(r"\bEM \d+\b(?!\.\d)|\b(?:(?:EM|MA|MQ|FE|FM1|FM2|FM3|GT|FC|MS|GA|PE|TM|RG|CO|FL|PA|NU|ES|A2|VC|CN|ET|DN|E2) )?\d+\.\d+\b")
# Prefixo do atlas_id por disciplina interna.
PREFIXO = {"d4": "F1", "d5": "F2", "d6": "F3", "d7": "F4", "em": "EM", "d8": "C1", "d9": "C2", "d10": "C3",
           "d11": "C4", "d13": "AL", "d14": "EDO", "d15": "EDP", "ma": "MA", "mq": "MQ", "fe": "FE",
           "fm1": "FM1", "fm2": "FM2", "fm3": "FM3", "gt": "GT", "fc": "FC", "ms": "MS", "ga": "GA", "pe": "PE", "tm": "TM", "rg": "RG", "co": "CO",
           "fl": "FL", "pa": "PA", "nu": "NU", "es": "ES", "a2": "A2", "vc": "VC", "cn": "CN", "et": "ET", "dn": "DN", "e2": "E2"}
RE_AID = re.compile(r"^([A-Z0-9]+)-([A-Z]?[0-9.]+|[A-C])-([TE])(\d+)$")
NOME_SERIE = {"d4": "Física I", "d5": "Física II", "d6": "Física III", "d7": "Física IV", "em": "Eletromagnetismo",
              "d8": "Cálculo I", "d9": "Cálculo II", "d10": "Cálculo III", "d11": "Cálculo IV",
              "d13": "Álgebra Linear", "d14": "EDO", "d15": "EDP"}
FICHAS = [RAIZ.parent / "videos_longos", RAIZ.parent / "videos"]
RE_FICHA_AID = re.compile(r"atlas_id\**\s*:\**\s*`?([A-Za-z0-9.\-]+)`?")
REGISTRO = RAIZ.parent / "videos" / "entregas_registro.json"
GRAU = {"producao": 1, "entregue": 2}
FASES = ["pauta", "roteiro", "preview", "voz", "final"]
FASE_SINONIMOS = {"proposta": "pauta", "briefing": "pauta", "narracao": "voz", "narração": "voz", "render": "final",
                  "entrega": "final", "1080p": "final"}


def _fase(txt: str | None) -> str | None:
    if not txt:
        return None
    w = txt.lower().split()[0].strip("`*.,;")
    return w if w in FASES else FASE_SINONIMOS.get(w)


def _campo(txt: str, nome: str) -> str | None:
    """Valor de um campo de ficha em qualquer estilo: `nome: x`, `- nome: x`, `- **nome:** `x``."""
    m = re.search(rf"^[ \t]*[-*]?[ \t]*\**{nome}\**[ \t]*:\**[ \t]*(.+?)[ \t]*$", txt, re.M)
    return m.group(1).strip().strip("`").strip() if m else None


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


def _gravar(p: Path, o) -> None:
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def gravar(data: dict, plans: dict) -> None:
    """Grava DATA e PLANS de volta nos JSON de atlas/dados (a ordem não muda)."""
    for d in data["discs"]:
        o = {"disciplina": d}
        if d["key"] in plans:
            o["plano"] = plans[d["key"]]
        _gravar(DADOS / "disciplinas" / f"{d['key']}.json", o)
    _gravar(DADOS / "videos.json", data["vids"])


def _retirados() -> set[str]:
    p = DADOS / "ids_retirados.json"
    return set(_ler(p)) if p.exists() else set()


def emitir_ids(data: dict, plans: dict) -> list[str]:
    """Dá atlas_id a todo vídeo planejado que ainda não tem. Devolve os IDs criados."""
    usados = _retirados() | {it["a"] for pl in plans.values() for p in pl.values() for it in p["t"]
                             if isinstance(it, dict) and it.get("a")}
    usados |= {a for pl in plans.values() for p in pl.values() for a in p.get("ea", [])}
    novos = []
    for k, plano in plans.items():
        for disp, p in plano.items():
            base = f"{PREFIXO[k]}-{disp}"
            def prox(letra):
                n = 1 + max([int(m.group(4)) for a in usados if (m := RE_AID.match(a))
                             and f"{m.group(1)}-{m.group(2)}" == base and m.group(3) == letra] or [0])
                return f"{base}-{letra}{n}"
            virgem = not any(isinstance(it, dict) and it.get("a") for it in p["t"])
            for i, it in enumerate(p["t"]):
                if isinstance(it, str):
                    it = p["t"][i] = {"t": it}
                if "r" in it or it.get("a"):
                    continue
                # primeira emissão: número = posição no plano (igual à chave das marcações da página)
                cand = f"{base}-T{i + 1}"
                it["a"] = cand if virgem and cand not in usados else prox("T")
                usados.add(it["a"]); novos.append(it["a"])
            ea = p.setdefault("ea", [])
            while len(ea) < p["e"]:
                a = prox("E")
                ea.append(a); usados.add(a); novos.append(a)
    # vídeos longos ligados a um item do plano herdam o atlas_id do item
    liga = {}
    for k, plano in plans.items():
        for disp, p in plano.items():
            for it in p["t"]:
                if isinstance(it, dict) and it.get("ok") and it.get("a"):
                    liga[it["ok"]] = it["a"]
            for i, x in enumerate(p.get("x") or []):
                if isinstance(x, dict) and x.get("ok") and i < len(p.get("ea", [])):
                    liga[x["ok"]] = p["ea"][i]
    for v in data["vids"]:
        if v["id"] in liga and v.get("a") != liga[v["id"]]:
            v["a"] = liga[v["id"]]
    return novos


def _norm(x) -> str:
    x = unicodedata.normalize("NFD", str(x).lower())
    return "".join(c for c in x if not unicodedata.combining(c))


def _nk(x) -> str:
    return _norm(re.sub(r"[;.\s]+$", "", re.sub(r"[`*]", "", str(x))).strip())


def _melhor_topico(tt: list[str], z: str) -> int:
    """Índice do tópico que melhor casa com a descrição z (ambos normalizados): igual > z começa com o tópico
    (ou com uma de suas cláusulas separadas por ';') > o tópico começa com z. Empate: o mais específico, depois o primeiro."""
    best, bi = None, -1
    for i, t in enumerate(tt):
        for c in [t] + [x.strip() for x in t.split(";") if x.strip()]:
            if c == z: k = (3, len(c))
            elif z.startswith(c): k = (2, len(c))
            elif c.startswith(z): k = (1, len(z))
            else: continue
            if best is None or k > best:
                best, bi = k, i
    return bi


def _topic_idx(mod: dict, dl: list) -> list[str]:
    tt = [_nk(t) for t in mod["topics"]]
    out = []
    for d in dl:
        i = _melhor_topico(tt, _nk(d))
        if i >= 0 and f"#{i}" not in out:
            out.append(f"#{i}")
    return out


def incorporar(data: dict, plans: dict, marcas: list[dict]) -> list[str]:
    """Aplica as marcações do botão "Marcar vídeos" aos dados-base, como a página faz (applyOV em app.js)."""
    log, drop = [], set()
    discs = {d["key"]: d for d in data["discs"]}
    for o in marcas:
        dk, disp, sl = o["slot"].split("|")
        pl = plans.get(dk, {}).get(disp)
        mod = next((m for m in discs[dk]["mods"] if m["disp"] == disp), None) if dk in discs else None
        if not pl or not mod:
            log.append(f"ignorada {o['slot']}: módulo sem plano"); continue
        is_t, n = sl[0] == "T", int(sl[1:]) - 1
        if is_t:
            if n >= len(pl["t"]) or "r" in pl["t"][n]:
                log.append(f"ignorada {o['slot']}: item inexistente"); continue
            item = pl["t"][n]
        else:
            if n >= pl["e"]:
                log.append(f"ignorada {o['slot']}: exercício inexistente"); continue
            x = pl.setdefault("x", ["Integrador do módulo"] * pl["e"])
            while len(x) <= n:
                x.append("Integrador do módulo")
            if isinstance(x[n], str):
                x[n] = {"t": f"Exercícios integradores do módulo {disp}" if x[n] == "Integrador do módulo" else x[n]}
            item = x[n]
        prev = item.get("ok")
        if o["s"] == "sem":
            if prev:
                drop.add(prev)
            item.pop("ok", None); log.append(f"{o['slot']}: sem vídeo"); continue
        yi = n if is_t else len(pl["t"]) + n
        yts, ea = pl.get("yts") or [], pl.get("ea") or []
        vid = ((o.get("id") or "").strip() or prev or (yts[yi] if yi < len(yts) else "")
               or item.get("a") or (ea[n] if not is_t and n < len(ea) else "") or f"novo_{dk}_{disp}-{sl}")
        item["ok"] = vid
        v = next((v for v in data["vids"] if v["id"] == vid), None)
        if not v and prev:
            v = next((v for v in data["vids"] if v["id"] == prev), None)
            if v:
                v["id"] = vid
        if v:
            v["s"] = o["s"]
            if o.get("id") and v.get("n") == "ID provisório":
                v["n"] = ""  # ID digitado pelo Kaio = confirmado
        else:
            v = {"id": vid, "t": item["t"], "m": mod["id"], "s": o["s"], "n": "",
                 "serie": NOME_SERIE.get(dk, ""), "k": "longo",
                 "c": _topic_idx(mod, item.get("d") or []) if is_t else []}
            data["vids"].append(v)
        if o["s"] == "entregue" and not v.get("d") and o.get("at"):
            v["d"] = str(o["at"])[:10]
        if o.get("url") and o["s"] == "entregue":
            v["pub"] = {"d": (v.get("pub") or {}).get("d") or str(o.get("at", ""))[:10], "url": o["url"]}
        log.append(f"{o['slot']}: {vid} {o['s']}" + (f" no ar {o['url']}" if o.get("url") else ""))
    data["vids"] = [v for v in data["vids"] if v["id"] not in drop]
    return log


def unidades_repo() -> list[dict]:
    """Uma entrada por pasta de vídeo do repositório (videos_longos/yt_*, videos/vid_*) com ficha.md."""
    reg = _ler(REGISTRO) if REGISTRO.exists() else {}
    out = []
    for raiz in FICHAS:
        for f in sorted(raiz.glob("*/ficha.md")):
            m = re.match(r"((?:yt|vid)_\d{4})", f.parent.name)
            if not m:
                continue
            txt = f.read_text(encoding="utf-8")
            sit_txt = (_campo(txt, "situacao") or "").lower()
            sit = sit_txt.split()[0] if sit_txt else ""
            data_ent = re.search(r"\d{4}-\d{2}-\d{2}", sit_txt)
            pub = _campo(txt, "publicado")
            u = {"id": m.group(1), "pasta": f.parent.name, "ficha": f, "a": _campo(txt, "atlas_id"),
                 "divulga": _campo(txt, "divulga"), "pub": None, "d": data_ent.group(0) if data_ent else None,
                 "fase": _fase(_campo(txt, "fase")),
                 "s": "entregue" if sit in ("entregue", "publicado") or f.parent.name in reg else "producao",
                 "fonte": f"ficha (situacao: {sit})" if sit else "registro de entregas" if f.parent.name in reg else "pasta no repo"}
            if pub or sit == "publicado":
                d = re.search(r"\d{4}-\d{2}-\d{2}", pub or "")
                url = re.search(r"https://\S+", pub or "")
                u["pub"] = {"d": d.group(0) if d else "", "url": url.group(0) if url else ""}
                u["s"] = "entregue"
            out.append(u)
    return out


def aplicar_repo(data: dict, plans: dict, unidades: list[dict]) -> tuple[list[str], list[str]]:
    """Status calculado do repositório por cima dos dados-base. Só avança (nunca rebaixa) a situação."""
    log, erros = [], []
    vids = {v["id"]: v for v in data["vids"]}
    itens = {}  # atlas_id -> (disciplina, disp, item, setter)
    mods = {(d["key"], m["disp"]): m for d in data["discs"] for m in d["mods"]}
    for k, plano in plans.items():
        for disp, p in plano.items():
            for it in p["t"]:
                if isinstance(it, dict) and it.get("a"):
                    itens[it["a"]] = (k, disp, it)
            for i, a in enumerate(p.get("ea", [])):
                itens[a] = (k, disp, (p, i))  # exercício: só vira item de "x" se uma ficha o ligar
    for u in unidades:
        v = vids.get(u["id"])
        if u["a"]:
            if u["a"] not in itens:
                continue  # o validador acusa
            k, disp, it = itens[u["a"]]
            if isinstance(it, tuple):
                p, i = it
                x = (p.get("x") or [])
                ok_atual = x[i].get("ok") if i < len(x) and isinstance(x[i], dict) else None
                if ok_atual == u["id"]:
                    it = x[i]
                else:
                    x = p.setdefault("x", [])
                    while len(x) <= i:
                        x.append("Integrador do módulo")
                    if isinstance(x[i], str):
                        x[i] = {"t": f"Exercícios integradores do módulo {disp}" if x[i] == "Integrador do módulo" else x[i]}
                    it = x[i]
            if it.get("ok") and it["ok"] != u["id"] and it["ok"] in vids:
                erros.append(f"{u['pasta']}: atlas_id {u['a']} já está ligado a {it['ok']}")
                continue
            if it.get("ok") != u["id"]:
                it["ok"] = u["id"]
            if not v:
                mod = mods[(k, disp)]
                v = {"id": u["id"], "a": u["a"], "t": it["t"], "m": mod["id"], "s": u["s"], "n": "",
                     "serie": NOME_SERIE.get(k, ""), "k": "longo",
                     "c": _topic_idx(mod, it.get("d") or []) if "-T" in u["a"] else []}
                data["vids"].append(v); vids[u["id"]] = v
                log.append(f"{u['id']} ({u['a']}): novo, {u['s']} ({u['fonte']})")
            v["a"] = u["a"]
        if not v:
            continue
        if GRAU.get(u["s"], 0) > GRAU.get(v["s"], 0):
            log.append(f"{u['id']}: {v['s']} → {u['s']} ({u['fonte']})")
            v["s"] = u["s"]
        if v["s"] == "producao" and u.get("fase") and v.get("fase") != u["fase"]:
            v["fase"] = u["fase"]
            log.append(f"{u['id']}: fase {u['fase']}")
        elif v["s"] == "entregue":
            v.pop("fase", None)
        if u.get("d") and v["s"] == "entregue" and (not v.get("d") or v.get("da")):
            v["d"] = u["d"]
            v.pop("da", None)
        if u["pub"] and v.get("pub") != u["pub"]:
            v["pub"] = u["pub"]
            log.append(f"{u['id']}: no ar {u['pub']['d']} {u['pub']['url']}".rstrip())
        if u["divulga"] and v.get("k") == "curto":
            alvo = re.match(r"(yt_\d{4})", u["divulga"])
            if alvo and v.get("dv") != alvo.group(1):
                v["dv"] = alvo.group(1)
                log.append(f"{u['id']}: curto de divulgação de {alvo.group(1)}")
    return log, erros


def fichas_aid() -> dict[str, tuple[str, Path]]:
    """atlas_id declarado nas fichas, por id do vídeo (yt_NNNN / vid_NNNN)."""
    out = {}
    for raiz in FICHAS:
        for f in sorted(raiz.glob("*/ficha.md")):
            m = re.match(r"((?:yt|vid)_\d{4})", f.parent.name)
            a = RE_FICHA_AID.search(f.read_text(encoding="utf-8"))
            if m and a:
                out[m.group(1)] = (a.group(1), f)
    return out


def tabela_ids(data: dict, plans: dict) -> str:
    """atlas/IDS.md: módulos (código do atlas × ID interno) e vídeos longos (yt_NNNN × atlas_id)."""
    L = ["# IDs do atlas (gerado por atlas.py; não editar)", "",
         "Código de módulo = prefixo da disciplina + número exibido. atlas_id = módulo + T (teoria) ou E (exercícios) + nº.",
         "", "## Vídeos longos", "", "| Vídeo | atlas_id | Situação | Título |", "| --- | --- | --- | --- |"]
    for v in sorted(data["vids"], key=lambda v: v["id"]):
        if v["k"] == "longo":
            sit = f"no ar {v['pub'].get('d', '')}".strip() if v.get("pub") else v["s"]
            if v.get("fase"):
                sit += f" ({v['fase']})"
            L.append(f"| {v['id']} | {v.get('a', '')} | {sit} | {v['t']} |")
    L += ["", "## Módulos", "", "| Código | ID interno | Módulo |", "| --- | --- | --- |"]
    for d in data["discs"]:
        for m in d["mods"]:
            L.append(f"| {PREFIXO[d['key']]}-{m['disp']} | {m['id']} | {m['name']} |")
    return "\n".join(L) + "\n"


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
    yts_vistos: dict[str, str] = {}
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
        for disp, pl in plano.items():
            if pl.get("eps") and len(pl.get("yts") or []) != len(pl["eps"]):
                erros.append(f"plano {k} {disp}: yts deve ter um yt_NNNN para cada EP")
            for y in pl.get("yts") or []:
                if not y:  # vídeo reaproveitado de outro curso: sem EP. nem yt próprios
                    continue
                if y in yts_vistos:
                    erros.append(f"{y} repetido: {yts_vistos[y]} e {k} {disp}")
                yts_vistos[y] = f"{k} {disp}"
            if pl.get("eps") and len(pl["eps"]) != len(pl["t"]) + pl.get("e", 0):
                erros.append(f"plano {k} {disp}: eps tem {len(pl['eps'])} números para {len(pl['t']) + pl.get('e', 0)} vídeos")
        for disp in {m["disp"] for (dk, _), m in por_disp.items() if dk == k} - set(plano):
            avisos.append(f"plano {k}: módulo {disp} sem plano de vídeos")
    for k in {d["key"] for d in data["discs"]} - set(plans):
        avisos.append(f"disciplina {k} sem plano de vídeos")

    # atlas_id
    aids: dict[str, str] = {}
    retirados = _retirados()
    def registra(a, onde):
        if a in aids:
            erros.append(f"atlas_id {a} repetido ({aids[a]} e {onde})")
        if a in retirados:
            erros.append(f"atlas_id {a} ({onde}) está em ids_retirados.json")
        m = RE_AID.match(a)
        if not m:
            erros.append(f"atlas_id {a} ({onde}) fora do formato")
        aids[a] = onde
    faltam = 0
    for k, plano in plans.items():
        for disp, p in plano.items():
            for it in p["t"]:
                if isinstance(it, dict) and "r" in it:
                    continue
                if isinstance(it, str) or not it.get("a"):
                    faltam += 1
                else:
                    registra(it["a"], f"{k} {disp}")
            ea = p.get("ea")
            if ea is None or len(ea) != p["e"]:
                faltam += 1
            for a in ea or []:
                registra(a, f"{k} {disp} exercícios")
            for x in p.get("x") or []:
                if isinstance(x, dict) and x.get("ok") and x["ok"] not in vids:
                    erros.append(f"plano {k} {disp}: exercício marcado com {x['ok']}, que não está em videos.json")
    if faltam:
        erros.append(f"{faltam} vídeos planejados sem atlas_id: rode atlas.py --emitir-ids")
    for v in data["vids"]:
        if v.get("a") and v["a"] not in aids:
            erros.append(f"vídeo {v['id']}: atlas_id {v['a']} não existe no plano")
        if v["k"] == "longo" and not v.get("a"):
            avisos.append(f"longo {v['id']} sem atlas_id (não ligado a item do plano)")
    curtos_de = {v.get("dv") for v in data["vids"] if v.get("dv")}
    for v in data["vids"]:
        pub = v.get("pub")
        if pub and pub.get("url") and not pub["url"].startswith("https://"):
            erros.append(f"vídeo {v['id']}: link de publicação não começa com https://")
        if pub and v["k"] == "longo" and v["id"] not in curtos_de:
            avisos.append(f"longo {v['id']} está no ar sem curto de divulgação")
        if v.get("fase") and v["fase"] not in FASES:
            erros.append(f"vídeo {v['id']}: fase '{v['fase']}' inválida ({', '.join(FASES)})")
        if v.get("d") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v["d"]):
            erros.append(f"vídeo {v['id']}: data de entrega '{v['d']}' fora do formato AAAA-MM-DD")
        if v.get("dv") and v["dv"] not in vids:
            erros.append(f"curto {v['id']}: divulga {v['dv']}, que não está no atlas")
    for vid, (a, f) in fichas_aid().items():
        v = vids.get(vid)
        if a not in aids:
            erros.append(f"ficha {f.parent.name}: atlas_id {a} não existe no plano")
        elif v and v.get("a") and v["a"] != a:
            erros.append(f"ficha {f.parent.name}: atlas_id {a}, mas o atlas liga {vid} a {v['a']}")
    return erros, avisos


def _json(o) -> str:
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")


def prioridade(data: dict) -> dict:
    """Notas da seção Prioridade (dados/prioridade.json); Feitos e Custo a página calcula."""
    p = DADOS / "prioridade.json"
    if not p.exists():
        return {}
    o = _ler(p)
    chaves = {d["key"] for d in data["discs"]}
    fora = sorted(set(o.get("notas", {})) - chaves) + sorted(
        k for r in o.get("rotacao", []) for k in r["keys"] if k not in chaves)
    if fora:
        sys.exit(f"ERRO: prioridade.json cita disciplinas inexistentes: {fora}")
    if abs(sum(c[2] for c in o["criterios"]) - 100) > 1e-9:
        sys.exit("ERRO: os pesos de prioridade.json não somam 100")
    return o


def calendario(data: dict) -> dict:
    """Grade de postagem (dados/calendario.json); a página distribui os episódios pelas datas."""
    p = DADOS / "calendario.json"
    if not p.exists():
        return {}
    o = _ler(p)
    chaves = {d["key"] for d in data["discs"]}
    usadas = {v["k"] for vs in o["grade"].values() for v in vs} | {k for k in o.get("excecoes", {}).values() if k}
    fora = sorted((usadas | set(o["postados"])) - chaves)
    if fora:
        sys.exit(f"ERRO: calendario.json cita disciplinas inexistentes: {fora}")
    if set(o["grade"]) - set("0123456"):
        sys.exit("ERRO: calendario.json usa dia da semana fora de 0 (domingo) a 6 (sábado)")
    return o


def gerar(data: dict, plans: dict) -> str:
    js = (PAGINA / "app.js").read_text(encoding="utf-8")
    js = js.replace("__DATA__", _json(data), 1).replace("__PLANS__", _json(plans), 1)
    js = js.replace("__PRIO__", _json(prioridade(data)), 1)
    js = js.replace("__CAL__", _json(calendario(data)), 1)
    html = (PAGINA / "estrutura.html").read_text(encoding="utf-8")
    css = (PAGINA / "estilo.css").read_text(encoding="utf-8")
    logo = (PAGINA / "logo.b64").read_text(encoding="utf-8").strip()
    return html.replace("__CSS__", css, 1).replace("__JS__", js, 1).replace("__LOGO__", logo, 1)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--validar", action="store_true", help="só valida, não gera")
    ap.add_argument("--saida", type=Path, default=SAIDA_PADRAO)
    ap.add_argument("--igual", type=Path, help="confere que a página gerada é igual a este arquivo")
    ap.add_argument("--sem-repo", action="store_true", help="não aplica o status calculado das fichas e entregas")
    ap.add_argument("--emitir-ids", action="store_true", help="dá atlas_id aos vídeos planejados que não têm")
    ap.add_argument("--incorporar", action="store_true",
                    help="aplica dados/marcacoes_banco.json aos dados-base e esvazia a lista")
    a = ap.parse_args()

    data, plans = carregar()
    if a.incorporar:
        p = DADOS / "marcacoes_banco.json"
        mb = _ler(p)
        for x in incorporar(data, plans, mb["marcacoes"]):
            print("marcação", x)
        mb["marcacoes"] = []
        _gravar(p, mb)
    if a.emitir_ids or a.incorporar:
        novos = emitir_ids(data, plans)
        print(f"{len(novos)} atlas_id novos")
        gravar(data, plans)
    if not a.sem_repo:
        log, erros_repo = aplicar_repo(data, plans, unidades_repo())
        for x in log:
            print("repo:", x)
    else:
        erros_repo = []
    erros, avisos = validar(data, plans)
    erros = erros_repo + erros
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
    (RAIZ / "IDS.md").write_text(tabela_ids(data, plans), encoding="utf-8")
    a.saida.parent.mkdir(parents=True, exist_ok=True)
    a.saida.write_text(html, encoding="utf-8")
    print("gerado:", a.saida)


if __name__ == "__main__":
    main()

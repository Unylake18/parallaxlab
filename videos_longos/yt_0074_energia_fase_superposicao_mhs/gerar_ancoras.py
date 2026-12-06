"""yt_0074 · âncoras a partir de referencia/fisica2_21t2_narracao_v1_1.md (modo estimado, sem voz: 0,15 + palavras/3 + 0,35 s).
Saídas: ancoras.json (relógio das cenas) e duracoes_estimadas.json (tempo de cada gatilho em negrito)."""
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
NARR = AQUI / "narracao_final.md"
VEL, LEAD0, RESP = 3.0, 0.15, 0.35


def ancoras():
    """[(aid, [gatilhos em negrito], [parágrafos])] na ordem da narração."""
    out, aid, pars = [], None, []
    for ln in NARR.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^### (\S+) ·", ln)
        if re.match(r"^\*\d", ln) or ln.startswith("|"):
            continue
        if m:
            if aid:
                out.append((aid, pars))
            aid, pars = m.group(1), []
            continue
        if aid and ln.strip() and not ln.startswith("_") and not ln.startswith("#"):
            pars.append(ln.strip())
    if aid:
        out.append((aid, pars))
    return [(a, re.findall(r"\*\*(.+?)\*\*", " ".join(p)), [x.replace("**", "") for x in p]) for a, p in out]


def acha_frase(pal, fr, k0=0):
    alvo = re.findall(r"\w+", fr.lower())
    return next((i for i in range(k0, len(pal)) if pal[i:i + len(alvo)] == alvo), None)


if __name__ == "__main__":
    out, ordem, ini, gats = {}, [], 0.0, {}
    for aid, frases, pars in ancoras():
        fala = re.sub(r"\[[^\]]*\]", "", " ".join(pars))
        pal = re.findall(r"\w+", fala.lower())
        n = len(pal)
        d = round(LEAD0 + n / VEL + RESP, 2)
        tw = [round(LEAD0 + k / VEL, 3) for k in range(n)]
        g, k0 = [], 0
        for fr in frases:
            k = acha_frase(pal, fr, k0)
            g.append((fr, k))
            k0 = (k + 1) if k is not None else k0
        out[aid] = {"palavras": n, "ini": round(ini, 4), "fim": round(ini + d, 4), "dur": d, "fala": " ".join(pal), "t": tw,
                    "gatilhos": [[fr, k] for fr, k in g]}
        gats[aid] = g
        ordem.append(aid)
        ini += d
    fonte = "estimado (0,15 + palavras/3 + 0,35)"
    (AQUI / "ancoras.json").write_text(json.dumps({"ordem": ordem, "fonte": fonte, "ancoras": out}, ensure_ascii=False, indent=1), encoding="utf-8")
    (AQUI / "duracoes_estimadas.json").write_text(json.dumps(
        {"fonte": "narração v1.1; " + fonte, "total_s": round(out[ordem[-1]]["fim"], 2),
         "ancoras": {a: {"palavras": out[a]["palavras"], "ini": out[a]["ini"], "fim": out[a]["fim"], "dur": out[a]["dur"],
                         "gatilhos": [[f, (None if k is None else round(out[a]["ini"] + out[a]["t"][k], 3))] for f, k in gats[a]]} for a in ordem}},
        ensure_ascii=False, indent=1), encoding="utf-8")
    sem = [(a, f) for a in ordem for f, k in gats[a] if k is None]
    for a, f in sem:
        print(f"[gatilho-sem-frase] {a}: {f!r}")
    print(f"{sum(v['palavras'] for v in out.values())} palavras; {len(ordem)} âncoras; total {out[ordem[-1]]['fim']:.2f} s; "
          f"gatilhos {sum(len(g) for g in gats.values())} (sem frase {len(sem)})")

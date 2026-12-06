"""yt_0073 · âncoras a partir de referencia/fisica2_21t1_narracao_v1_2.md (modo estimado, sem voz: 0,15 + palavras/3 + 0,35 s).
Saídas: ancoras.json (relógio das cenas) e duracoes_estimadas.json (tempo de cada gatilho em negrito)."""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
NARR = AQUI / "narracao_final.md"          # final: narração v1.5 (cópia intocada do handoff final)
VEL, LEAD0, RESP = 3.0, 0.15, 0.35


def ancoras():
    """[(aid, [gatilhos em negrito], [parágrafos])] na ordem da narração."""
    out, aid, pars = [], None, []
    for ln in NARR.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\S+) ·", ln)
        if m:
            if aid:
                out.append((aid, pars))
            aid, pars = m.group(1), []
            continue
        if aid and ln.strip() and not ln.startswith("_") and not ln.startswith("#"):
            pars.append(ln.strip())
    if aid:
        out.append((aid, pars))
    res = []
    for a, p in out:
        j = " ".join(p)
        tg = sorted([(m.start(), "coluna", m.group(1)) for m in re.finditer(r"\*\*(.+?)\*\*", j)] +
                    [(m.start(), "palco", m.group(1)) for m in re.finditer(r"\{\{(.+?)\}\}", j)])
        res.append((a, [t for _, k, t in tg if k == "coluna"], [x.replace("**", "").replace("{{", "").replace("}}", "") for x in p], tg))
    return res


def acha_frase(pal, fr, k0=0):
    alvo = re.findall(r"\w+", fr.lower())
    return next((i for i in range(k0, len(pal)) if pal[i:i + len(alvo)] == alvo), None)


if __name__ == "__main__":
    out, ordem, ini, gats = {}, [], 0.0, {}
    for aid, frases, pars, tg in ancoras():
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
        pal_ = []
        k0p = 0
        for _, tipo, fr in tg:
            k = acha_frase(pal, fr, k0p)
            pal_.append([tipo, fr, k])
            k0p = (k + 1) if k is not None else k0p
        out[aid] = {"palcos": pal_, "palavras": n, "ini": round(ini, 4), "fim": round(ini + d, 4), "dur": d, "fala": " ".join(pal), "t": tw,
                    "gatilhos": [[fr, k] for fr, k in g]}
        gats[aid] = g
        ordem.append(aid)
        ini += d
    fonte = "estimado (0,15 + palavras/3 + 0,35)"
    # final: tempo real da voz (audio/narracao_final.wav + alinhamento_palavras.json), contínuo, sem silêncio inserido (do yt_0071)
    ALI = AQUI / "alinhamento_palavras.json"
    WAV = AQUI / "audio" / "narracao_final.wav"
    if ALI.is_file() and WAV.is_file() and "--estimado" not in sys.argv:
        import wave
        CAUDA = 1.0
        with wave.open(str(WAV)) as w:
            fim_wav = w.getnframes() / w.getframerate()
        toks = [(tk, p_["start"]) for p_ in json.loads(ALI.read_text(encoding="utf-8")) for tk in re.findall(r"\w+", p_["word"].lower())]
        k = 0
        for aid in ordem:
            a = out[aid]
            n = len(a["fala"].split())
            seg = toks[k:k + n]
            assert [x for x, _ in seg] == a["fala"].split(), f"{aid}: alinhamento fora do texto"
            a["_s0"] = seg[0][1]
            a["_ts"] = [s_ for _, s_ in seg]
            a["nominal"] = a["dur"]
            k += n
        assert k == len(toks), (k, len(toks))
        for i, aid in enumerate(ordem):
            out[aid]["ini"] = 0.0 if i == 0 else round(out[aid]["_s0"] - LEAD0, 3)
        for i, aid in enumerate(ordem):
            a = out[aid]
            a["fim"] = round(out[ordem[i + 1]]["ini"], 3) if i + 1 < len(ordem) else round(fim_wav + CAUDA, 3)
            a["dur"] = round(a["fim"] - a["ini"], 3)
            a["t"] = [round(s_ - a["ini"], 3) for s_ in a.pop("_ts")]
            a.pop("_s0")
        fonte = "voz real audio/narracao_final.wav (alinhamento forçado)"
        print("voz real:", round(fim_wav, 2), "s;", " ".join(f"{a}={out[a]['dur']:.1f}/{out[a]['nominal']:.1f}" for a in ordem))
    (AQUI / "ancoras.json").write_text(json.dumps({"ordem": ordem, "fonte": fonte, "ancoras": out}, ensure_ascii=False, indent=1), encoding="utf-8")
    (AQUI / "duracoes_estimadas.json").write_text(json.dumps(
        {"fonte": "narração v1.2; " + fonte, "total_s": round(out[ordem[-1]]["fim"], 2),
         "ancoras": {a: {"palavras": out[a]["palavras"], "ini": out[a]["ini"], "fim": out[a]["fim"], "dur": out[a]["dur"],
                         "gatilhos": [[f, (None if k is None else round(out[a]["ini"] + out[a]["t"][k], 3))] for f, k in gats[a]]} for a in ordem}},
        ensure_ascii=False, indent=1), encoding="utf-8")
    sem = [(a, f) for a in ordem for f, k in gats[a] if k is None] + [(a, f) for a in ordem for t, f, k in out[a]["palcos"] if k is None]
    print("palco:", sum(1 for a in ordem for t, f, k in out[a]["palcos"] if t == "palco"))
    for a, f in sem:
        print(f"[gatilho-sem-frase] {a}: {f!r}")
    print(f"{sum(v['palavras'] for v in out.values())} palavras; {len(ordem)} âncoras; total {out[ordem[-1]]['fim']:.2f} s; "
          f"gatilhos {sum(len(g) for g in gats.values())} (sem frase {len(sem)})")

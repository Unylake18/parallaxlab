r"""yt_0088 (copiado do yt_0082) · âncoras a partir da voz real (alinhamento forçado do ElevenLabs em alinhamento_palavras.json).
Fala = narracao_final.md v1.2 (seções "## AID ·"). Cada palavra (\w+) recebe o início da palavra falada; a âncora começa no meio do silêncio entre a
última palavra da anterior e a primeira dela (a 1ª começa em 0) e termina onde começa a seguinte (a última termina no fim do WAV).
Saídas: ancoras.json (relógio das cenas; mesmo formato do modo estimado) e duracoes_voz.json."""
import difflib
import os
import json
import re
import wave
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def ancoras():
    out, aid, pars = [], None, []
    for ln in (AQUI / "referencia" / "final" / "referencia/fisica2_24t3_narracao_v3.md").read_text(encoding="utf-8").split(chr(10) + "---" + chr(10))[0].splitlines():
        m = re.match(r"^## (\S+) ·", ln)
        if m:
            if aid:
                out.append((aid, pars))
            aid, pars = m.group(1), []
            continue
        if aid and ln.strip() and not ln.startswith("#"):
            pars.append(ln.strip())
    if aid:
        out.append((aid, pars))
    return [(a, re.findall(r"\*\*(.+?)\*\*", " ".join(p)), [x.replace("**", "") for x in p]) for a, p in out]


if __name__ == "__main__":
    pal = json.loads((AQUI / "alinhamento_palavras.json").read_text(encoding="utf-8"))
    with wave.open(str(AQUI / "audio" / os.environ.get("WAV", "narracao_v3.wav"))) as w:
        DUR = w.getnframes() / w.getframerate()
    tv = []
    for p in pal:
        toks = re.findall(r"\w+", p["word"].lower())
        for i, t in enumerate(toks):
            a = p["start"] + (p["end"] - p["start"]) * i / max(1, len(toks))
            b = p["start"] + (p["end"] - p["start"]) * (i + 1) / max(1, len(toks))
            tv.append((t, a, b))
    falas = []
    for aid, frases, pars in ancoras():
        fala = re.sub(r"\[[^\]]*\]", "", " ".join(pars))
        falas.append((aid, frases, re.findall(r"\w+", fala.lower())))
    seq = [w for _, _, ws in falas for w in ws]
    sm = difflib.SequenceMatcher(a=seq, b=[t for t, _, _ in tv], autojunk=False)
    mapa = {}
    for bl in sm.get_matching_blocks():
        for k in range(bl.size):
            mapa[bl.a + k] = bl.b + k
    falt = [i for i in range(len(seq)) if i not in mapa]
    ini_t, fim_t = [None] * len(seq), [None] * len(seq)
    for i in range(len(seq)):
        if i in mapa:
            ini_t[i], fim_t[i] = tv[mapa[i]][1], tv[mapa[i]][2]
    for i in falt:
        a = next((j for j in range(i - 1, -1, -1) if ini_t[j] is not None), None)
        b = next((j for j in range(i + 1, len(seq)) if ini_t[j] is not None), None)
        ta = fim_t[a] if a is not None else 0.0
        tb = ini_t[b] if b is not None else DUR
        ini_t[i] = fim_t[i] = (ta + tb) / 2
    out, ordem, k0, inis = {}, [], 0, []
    for aid, frases, ws in falas:
        inis.append((k0, k0 + len(ws)))
        k0 += len(ws)
    bord = []
    for j, (a, b) in enumerate(inis):
        bord.append(0.0 if j == 0 else round((fim_t[inis[j - 1][1] - 1] + ini_t[a]) / 2, 4))
    bord.append(round(DUR, 4))
    gats = {}
    for j, ((aid, frases, ws), (a, b)) in enumerate(zip(falas, inis)):
        ini, fim = bord[j], bord[j + 1]
        tw = [round(ini_t[i] - ini, 4) for i in range(a, b)]
        g, kk = [], 0
        for fr in frases:
            alvo = re.findall(r"\w+", fr.lower())
            k = next((i for i in range(kk, len(ws)) if ws[i:i + len(alvo)] == alvo), None)
            g.append([fr, k])
            kk = (k + 1) if k is not None else kk
        out[aid] = {"palavras": len(ws), "ini": ini, "fim": fim, "dur": round(fim - ini, 4), "fala": " ".join(ws), "t": tw, "gatilhos": g}
        gats[aid] = [[fr, None if k is None else round(ini + tw[k], 3)] for fr, k in g]
        ordem.append(aid)
    fonte = "voz real (alinhamento forçado ElevenLabs, narracao_v3.wav)"
    (AQUI / os.environ.get("SAIDA", "ancoras.json")).write_text(json.dumps({"ordem": ordem, "fonte": fonte, "ancoras": out}, ensure_ascii=False, indent=1), encoding="utf-8")
    (AQUI / "duracoes_voz.json").write_text(json.dumps({"fonte": fonte, "total_s": round(DUR, 3), "ancoras": {a: {"ini": out[a]["ini"], "fim": out[a]["fim"],
                                                       "gatilhos": gats[a]} for a in ordem}}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(seq)} palavras da narração; {len(tv)} da voz; sem par: {len(falt)}; WAV {DUR:.2f} s")
    print(f"gatilhos: {sum(len(v) for v in gats.values())}, sem frase: {sum(1 for v in gats.values() for _, t in v if t is None)}")
    for a in ordem:
        print(f"  {a:5s} {out[a]['ini']:8.2f} → {out[a]['fim']:8.2f}  ({out[a]['dur']:6.2f} s)")

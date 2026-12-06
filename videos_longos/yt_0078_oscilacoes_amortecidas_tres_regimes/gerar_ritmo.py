"""yt_0078 · v3 · gera ritmo_gatilhos.json: id 'ANCORA.i' → palavras, dur (palavras/3,0 s), t_pena, pesos.
dur do gatilho i = palavras entre o gatilho i e o gatilho i+1 (o último vai até o fim da fala da âncora) ÷ 3,0.
t_pena = clamp(0,65·dur, 0,8 s, 7,0 s). Na fase de voz, rode de novo com a duração REAL (--real arquivo.json
{ "ANCORA.i": dur_s }) e refaça o vídeo sem mexer na cena."""
import json
import sys
from pathlib import Path

U = Path(__file__).resolve().parent
PAL_S = 3.0


def main():
    raiz = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
    anc = raiz["ancoras"]
    voz_real = "voz real" in raiz.get("fonte", "")
    real = {}
    if "--real" in sys.argv:
        real = json.loads(Path(sys.argv[sys.argv.index("--real") + 1]).read_text(encoding="utf-8"))
    out = {}
    for aid, a in anc.items():
        n_tot = len(a["fala"].split())
        idx = [g[1] for g in a["gatilhos"]]
        for i, k in enumerate(idx):
            fim = idx[i + 1] if i + 1 < len(idx) else n_tot
            pal = max(1, fim - k)
            if voz_real:   # duração REAL do gatilho: do início da palavra k ao início do gatilho seguinte (ou fim da âncora)
                fim_t = a["t"][idx[i + 1]] if i + 1 < len(idx) else a["dur"]
                dur_real = max(0.5, fim_t - a["t"][k])
            else:
                dur_real = pal / PAL_S
            dur = real.get(f"{aid}.{i}", dur_real)
            tp = min(7.0, max(0.8, 0.65 * dur))
            out[f"{aid}.{i}"] = {"palavras": pal, "dur": round(dur, 3), "t_pena": round(tp, 3), "pesos": []}
    (U / "ritmo_gatilhos.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(out), "gatilhos")


if __name__ == "__main__":
    main()

"""yt_0079 final (copiado do yt_0074 ← yt_0072 ← do yt_0052 ← yt_0032; handoff final §3.2: téta→θ, fi→φ, mi zero→μ₀, gama (dois, linha)→γ (γ₂, γ′), ômega→Ω, R três/dois→ℝ³/ℝ², Cálculo três→III): legenda.srt (pt-BR) a partir do alinhamento forçado da voz real (alinhamento_palavras.json; sem as tags [ ]).
Blocos de até 2 linhas × 42 caracteres, 2 a 5 s, quebra preferida em fim de frase e depois em vírgula. Tempo do WAV = tempo do vídeo (a voz começa no quadro 0).
uso: python gerar_srt.py  → legenda.srt e o resumo (blocos, faixa de duração, maior linha)."""
import json
import re
from pathlib import Path

U = Path(__file__).resolve().parent
W = json.loads((U / "alinhamento_palavras.json").read_text(encoding="utf-8"))
L, MAXC, DMIN, DMAX = 42, 84, 2.0, 5.0
# formas faladas → escritas na legenda (handoff final §6): "Cálculo três/um" → III/I; "cá" → k; "éfe"/"gê" → f/g; "érre, ésse" → (r, s);
# "eme" minúsculo/maiúsculo → m/M; "alfa" → α; "xis"/"ípsilon" → x/y. Duas palavras que viram uma ficam com o tempo das duas.
# yt_0052 (handoff final §6): "éfe" → f, "bê" → B, "bê um/dois" → B₁/B₂, "erre" → R, "teta" → θ, "pi" → π, o "é" de Euler → e,
# "Cálculo um" → Cálculo I; xis/ípsilon → x/y como nos outros vídeos da série.
TROCA = {"phi": "φ", "gama": "γ", "ômega": "ω", "delta": "δ", "téta": "θ", "pi": "π", "alfa": "α", "beta": "β"}   # yt_0074: grandezas da tela


def _limpa(w):
    m = re.fullmatch(r"(\W*)(\w+)(\W*)", w)
    return m.groups() if m else ("", w, "")


W2 = []
for i, w in enumerate(W):
    if w.get("skip"):
        continue
    pre, core, pos = _limpa(w["word"])
    low = core.lower()
    if W2 and W2[-1]["word"].rstrip(",.").endswith("Cálculo") and low in ("três", "um"):
        W2[-1] = dict(W2[-1], word=W2[-1]["word"] + " " + ("III" if low == "três" else "I") + pos, end=w["end"])
        continue
    nxt = _limpa(W[i + 1]["word"])[1].lower() if i + 1 < len(W) else ""
    if low == "eme" and nxt.startswith(("maiúscul", "minúscul")):
        W2.append(dict(w, word=pre + ("M" if nxt.startswith("maiúscul") else "m") + pos))
        continue
    if low == "érre" and nxt == "ésse":
        W2.append(dict(w, word=pre + "(r, s)" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "bê" and nxt in ("um", "dois"):
        W2.append(dict(w, word=pre + ("B₁" if nxt == "um" else "B₂") + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low in ("x", "y", "z") and nxt == "barra":                   # "x barra" → x̄, "y barra" → ȳ, "z barra" → z̄
        W2.append(dict(w, word=pre + low + "̄" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    nxt2 = _limpa(W[i + 2]["word"])[1].lower() if i + 2 < len(W) else ""
    nxt3 = _limpa(W[i + 3]["word"])[1].lower() if i + 3 < len(W) else ""
    # yt_0052 (handoff final §3.2): "r s, téta s" → (rₛ, θₛ); "H de s, t" → H(s, t); "R dois/três/n" → ℝ²/ℝ³/ℝⁿ; "gama zero/s/linha" → γ₀/γₛ/γ′
    if low == "r" and nxt == "s" and nxt2 == "téta" and nxt3 == "s" and not pos:
        W2.append(dict(w, word=pre + "(rₛ, θₛ)" + _limpa(W[i + 3]["word"])[2], end=W[i + 3]["end"]))
        for k_ in (1, 2, 3):
            W[i + k_] = dict(W[i + k_], skip=True)
        continue
    if low in ("r", "téta") and nxt == "s" and not pos:                      # "r s" → rₛ, "téta s" → θₛ (quando não vêm juntos)
        W2.append(dict(w, word=pre + ("rₛ" if low == "r" else "θₛ") + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if core == "H" and nxt == "de" and nxt2 == "s" and nxt3 == "t":
        W2.append(dict(w, word=pre + "H(s, t)" + _limpa(W[i + 3]["word"])[2], end=W[i + 3]["end"]))
        for k_ in (1, 2, 3):
            W[i + k_] = dict(W[i + k_], skip=True)
        continue
    if core == "R" and nxt in ("dois", "três", "n") and not pos:
        W2.append(dict(w, word=pre + {"dois": "ℝ²", "três": "ℝ³", "n": "ℝⁿ"}[nxt] + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    # yt_0062: "gama maiúsculo" → Γ (e "linha" → ′), "delta u/v" → Δu/Δv; sigma → σ e fi → φ pelo TROCA
    if low == "gama" and nxt.startswith("maiúscul"):
        if nxt2 == "linha" and not _limpa(W[i + 1]["word"])[2]:
            W2.append(dict(w, word=pre + "Γ′" + _limpa(W[i + 2]["word"])[2], end=W[i + 2]["end"]))
            W[i + 1], W[i + 2] = dict(W[i + 1], skip=True), dict(W[i + 2], skip=True)
        else:
            W2.append(dict(w, word=pre + "Γ" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
            W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "delta" and nxt in ("u", "v") and not pos:
        W2.append(dict(w, word=pre + "Δ" + nxt + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "gama" and nxt in ("zero", "s") and not pos:
        W2.append(dict(w, word=pre + "γ" + {"zero": "₀", "s": "ₛ"}[nxt] + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    # yt_0052 final §4.6: gama um/dois/três/quatro (linha) → γ₁…γ₄ (′), gama i → γᵢ, h linha → h′, C um → C¹, módulo de t → |t|, P dx mais Q dy → +
    IDX = {"um": "₁", "dois": "₂", "três": "₃", "quatro": "₄", "i": "ᵢ"}
    if low == "gama" and nxt in IDX and not _limpa(W[i]["word"])[2]:
        if nxt2 == "linha" and not _limpa(W[i + 1]["word"])[2]:
            W2.append(dict(w, word=pre + "γ" + IDX[nxt] + "′" + _limpa(W[i + 2]["word"])[2], end=W[i + 2]["end"]))
            W[i + 1], W[i + 2] = dict(W[i + 1], skip=True), dict(W[i + 2], skip=True)
        else:
            W2.append(dict(w, word=pre + "γ" + IDX[nxt] + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
            W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "h" and nxt == "linha" and not pos:
        W2.append(dict(w, word=pre + "h′" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if core == "C" and nxt == "um" and not pos:
        W2.append(dict(w, word=pre + "C¹" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "módulo" and nxt == "de" and nxt2 == "t" and not pos and not _limpa(W[i + 1]["word"])[2]:
        W2.append(dict(w, word=pre + "|t|" + _limpa(W[i + 2]["word"])[2], end=W[i + 2]["end"]))
        W[i + 1], W[i + 2] = dict(W[i + 1], skip=True), dict(W[i + 2], skip=True)
        continue
    if low == "mais" and W2 and W2[-1]["word"] == "dx" and _limpa(W[i + 1]["word"])[1] == "Q":
        W2.append(dict(w, word="+"))
        continue
    if low == "gama" and nxt == "linha":                            # "gama linha" → γ′
        W2.append(dict(w, word=pre + "γ′" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "delta" and nxt == "gama":                            # "delta gama i" → Δγᵢ ; "delta gama" → Δγ
        if nxt2 == "i":
            W2.append(dict(w, word=pre + "Δγᵢ" + _limpa(W[i + 2]["word"])[2], end=W[i + 2]["end"]))
            W[i + 1], W[i + 2] = dict(W[i + 1], skip=True), dict(W[i + 2], skip=True)
        else:
            W2.append(dict(w, word=pre + "Δγ" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
            W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "delta" and nxt == "t" and nxt2 == "i":               # "delta t i" → Δtᵢ
        W2.append(dict(w, word=pre + "Δtᵢ" + _limpa(W[i + 2]["word"])[2], end=W[i + 2]["end"]))
        W[i + 1], W[i + 2] = dict(W[i + 1], skip=True), dict(W[i + 2], skip=True)
        continue
    if low == "d" and nxt in ("x", "y", "z", "t", "u") and not pos:  # "d x" → dx, "d y" → dy, "d z" → dz, "d t" → dt, "d u" → du
        W2.append(dict(w, word=pre + "d" + nxt + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "delta" and nxt == "z":                               # "delta z" → Δz
        W2.append(dict(w, word=pre + "Δz" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    # yt_0052 final §4.6: rô zero → ρ₀, rô → ρ, d l → dℓ, d tau → dτ, tau → τ, delta l (i) → Δℓ(ᵢ), delta m (i) → Δm(ᵢ), t barra i → t̄ᵢ
    if low == "rô" and nxt == "zero" and not pos:
        W2.append(dict(w, word=pre + "ρ₀" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "rô":
        W2.append(dict(w, word=pre + "ρ" + pos))
        continue
    if low == "d" and nxt in ("l", "tau") and not pos:
        W2.append(dict(w, word=pre + "d" + ("ℓ" if nxt == "l" else "τ") + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "delta" and nxt in ("l", "m") and not pos:
        sim = "ℓ" if nxt == "l" else "m"
        if nxt2 == "i" and not _limpa(W[i + 1]["word"])[2]:
            W2.append(dict(w, word=pre + "Δ" + sim + "ᵢ" + _limpa(W[i + 2]["word"])[2], end=W[i + 2]["end"]))
            W[i + 1], W[i + 2] = dict(W[i + 1], skip=True), dict(W[i + 2], skip=True)
        else:
            W2.append(dict(w, word=pre + "Δ" + sim + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
            W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "t" and nxt == "barra" and nxt2 == "i" and not pos and not _limpa(W[i + 1]["word"])[2]:
        W2.append(dict(w, word=pre + "t̄ᵢ" + _limpa(W[i + 2]["word"])[2], end=W[i + 2]["end"]))
        W[i + 1], W[i + 2] = dict(W[i + 1], skip=True), dict(W[i + 2], skip=True)
        continue
    if low == "tau":
        W2.append(dict(w, word=pre + "τ" + pos))
        continue
    # yt_0052 final §4.6: nabla fi → ∇φ; d fi → dφ; d gama → dγ; C dois → C²; fi → φ
    if low == "nabla" and nxt == "fi" and not pos:
        W2.append(dict(w, word=pre + "∇φ" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "d" and nxt in ("fi", "gama") and not pos:
        W2.append(dict(w, word=pre + "d" + ("φ" if nxt == "fi" else "γ") + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if core == "C" and nxt == "dois" and not pos:
        W2.append(dict(w, word=pre + "C²" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    # yt_0052 final §3.2: "fi A linha" → φ_A′; "fi O"/"fi antigo" ficam φ; "A linha" → A′; "E p" → E_p; "ln dois" → ln 2; "gama linha" → γ′
    if low == "fi" and nxt == "a" and nxt2 == "linha" and not pos and not _limpa(W[i + 1]["word"])[2]:
        W2.append(dict(w, word=pre + "φ_A′" + _limpa(W[i + 2]["word"])[2], end=W[i + 2]["end"]))
        W[i + 1], W[i + 2] = dict(W[i + 1], skip=True), dict(W[i + 2], skip=True)
        continue
    if core == "A" and nxt == "linha" and not pos:
        W2.append(dict(w, word=pre + "A′" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if core == "E" and nxt == "p" and not pos:
        W2.append(dict(w, word=pre + "E_p" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "ln" and nxt == "dois" and not pos:
        W2.append(dict(w, word=pre + "ln 2" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "gama" and nxt == "linha" and not pos:
        W2.append(dict(w, word=pre + "γ′" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "fi":
        W2.append(dict(w, word=pre + "φ" + pos))
        continue
    if low == "mi" and nxt == "zero" and not pos:                  # "mi zero" → μ₀
        W2.append(dict(w, word=pre + "μ₀" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low in TROCA:
        W2.append(dict(w, word=pre + TROCA[low] + pos))
        continue
    W2.append(w)
W = W2


def duas_linhas(t):
    if len(t) <= L:
        return [t]
    p = t.split()
    melhor = None
    for i in range(1, len(p)):
        a, b = " ".join(p[:i]), " ".join(p[i:])
        if len(a) <= L and len(b) <= L:
            c = abs(len(a) - len(b)) - (6 if a[-1] in ",.:;?!…" else 0)
            if melhor is None or c < melhor[0]:
                melhor = (c, [a, b])
    return melhor[1] if melhor else None


blocos, cur = [], []
for i, w in enumerate(W):
    if cur:
        txt = " ".join(x["word"] for x in cur + [w])
        dur = w["end"] - cur[0]["start"]
        ultimo = cur[-1]["word"]
        d0 = cur[-1]["end"] - cur[0]["start"]
        fecha = (len(txt) > MAXC or duas_linhas(txt) is None or dur > DMAX
                 or (ultimo[-1] in ".?!…" and d0 >= DMIN)
                 or (ultimo[-1] in ",:;" and d0 >= DMIN and len(" ".join(x["word"] for x in cur)) > 45))
        if fecha:
            blocos.append(cur)
            cur = []
    cur.append(w)
blocos.append(cur)

srt, durs, maior = [], [], 0
for k, b in enumerate(blocos):
    ini = b[0]["start"]
    prox = blocos[k + 1][0]["start"] if k + 1 < len(blocos) else max(b[-1]["end"] + 1.0, ini + DMIN + 0.1)
    fim = min(prox - 0.04, max(b[-1]["end"] + 0.25, ini + DMIN))
    linhas = duas_linhas(" ".join(x["word"] for x in b))
    maior = max(maior, *map(len, linhas))
    durs.append(fim - ini)
    ts = lambda s: (lambda m: f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}")(int(round(s * 1000)))
    srt.append(f"{k + 1}\n{ts(ini)} --> {ts(fim)}\n" + "\n".join(linhas) + "\n")
(U / "legenda.srt").write_text("\n".join(srt), encoding="utf-8")
fora = [i + 1 for i, d in enumerate(durs) if d < DMIN - 0.01 or d > DMAX + 0.3]
print(f"{len(blocos)} blocos; duração {min(durs):.2f}–{max(durs):.2f} s; maior linha {maior}; fora de 2–5 s: {fora}")

# yt_0062: "Δ t" → "Δt", "Δ S" → "ΔS", "ε zero" → "ε₀" (pós-processamento do texto; tempos intactos)
import re as _re62
_s = (U / "legenda.srt").read_text(encoding="utf-8")
_s = _re62.sub(r"Δ ([A-Za-z])\b", r"Δ\1", _s)
_s = _re62.sub(r"ε zero", "ε₀", _s)
_s = _re62.sub(r"Δ\n([A-Za-z])([,.;:?!]?) ?", r"Δ\1\2\n", _s)
_s = _s.replace("ΔS i j", "ΔSᵢⱼ")
(U / "legenda.srt").write_text(_s, encoding="utf-8")

# yt_0072: "ρ zero" → ρ₀, "ρ g" → ρ_g, "B dois" → B₂, "ε₀" quebrado entre linhas; tempos intactos
_s = (U / "legenda.srt").read_text(encoding="utf-8")
_s = _re62.sub(r"ρ zero", "ρ₀", _s)
_s = _re62.sub(r"ρ g\b", "ρ_g", _s)
_s = _re62.sub(r"\bB dois\b", "B₂", _s)
_s = _re62.sub(r"ε\nzero", "ε₀\n", _s)
_s = _re62.sub(r"ρ\nzero", "ρ₀\n", _s)
(U / "legenda.srt").write_text(_s, encoding="utf-8")

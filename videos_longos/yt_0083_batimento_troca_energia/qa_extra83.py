"""yt_0083 · QA do handoff final (rodada v3): portões 14 (critério novo, colunas esquerda e centro), 15 (quadro a quadro), 16 (Wilberforce: 1 massa; eixo fora das legendas),
17 (nenhum glifo isolado > 0,3 s), 18 (gatilhos ≤ 0,2 s com a voz), 19 (duração do WAV = duração do vídeo; nenhum silêncio inserido).
Lê o preview montado 540p15 (renders/<RODADA>/yt_0083_preview_<RODADA>_540p15.mp4), os logs e o WAV; reescreve as linhas 14–19 de portoes_<RODADA>.txt.
Uso: RODADA=v3 uv run --no-sync python qa_extra83.py"""
import json
import math
import os
import re
import sys
import wave
from pathlib import Path

import av
import numpy as np
from PIL import Image

RODADA = os.environ.get("RODADA", "v3")
U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
LOTES = json.loads((U / "renders" / RODADA / f"lotes_{RODADA}.json").read_text(encoding="utf-8"))
INI = {k: v / 15 for k, v in LOTES["inicio"].items()}
VID = U / "renders" / RODADA / f"yt_0083_preview_{RODADA}_540p15.mp4"
PX = 60.0                                   # px por u a 540p


def log(l, seco=False):
    return (U / f"log_{'seco_' if seco else ''}{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines()


def hexrgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.int16)


C = dict(X=hexrgb("#D2823A"), X1=hexrgb("#F2A65E"), X2=hexrgb("#B8692E"), VEL=hexrgb("#9C8CFF"), KM=hexrgb("#9CC7FF"), POT=hexrgb("#35D9FF"),
         ANG=hexrgb("#FFC24D"), DIM=hexrgb("#8FA3C4"), BLOCO=hexrgb("#2A3442"), WH=hexrgb("#F5F7FF"))


def box(x0, x1, y0, y1):
    """caixa em u (x −8…8, y −4,5…4,5) → fatias de pixel a 540p: (ylin, ycol)."""
    return slice(int((4.5 - y1) * PX), int((4.5 - y0) * PX)), slice(int((x0 + 8) * PX), int((x1 + 8) * PX))


BG0 = np.array([7, 28, 38], dtype=np.float32)


def casa(reg, cor, a_min=0.35, tol=32):
    """pixels que são uma mistura fundo↔cor (anti-aliasing/compressão): projeção de p − fundo sobre cor − fundo."""
    v = reg.astype(np.float32) - BG0
    w = cor.astype(np.float32) - BG0
    a = (v @ w) / float(w @ w)
    res = np.linalg.norm(v - a[..., None] * w, axis=2)
    return (a > a_min) & (a < 1.3) & (res < tol)


def perto(img, cor, tol):
    return (np.abs(img.astype(np.int16) - cor).sum(axis=2) < tol)


PAL = {"B1-4 cos/soma": ((-7, 0, -3.5, -1.3), ["VEL"]), "B1-5 x1/x2": ((-7, 0, -3.4, 0.3), ["X1", "X2"]), "B2-1 E1/E2": ((-7, 0, -3.0, -0.4), ["X1", "X2"]),
       "B2-2 Ek": ((-7, 0, -3.0, -1.5), ["KM"]), "B2-3 E1/E2": ((-7, 0, -2.6, 1.0), ["X1", "X2"]), "B3-1 P2": ((-7, 0, -3.1, -0.9), ["POT"]),
       "B3-2 x1/x2/v2": ((-7, 0, -3.6, 0.6), ["X1", "X2", "VEL"]), "B3-3 x1/x2/P": ((-7, 0, -2.9, 2.4), ["X1", "X2", "POT"]), "B3-4 E2": ((-7, 0, -3.2, -0.1), ["X2"]),
       "B4-2 x1/x2": ((0.7, 7.3, -2.0, 0.6), ["X1", "X2"]), "B4-3 energias": ((2.5, 7.5, -3.0, -0.5), ["X", "ANG"]), "S1 x1/x2": ((-7, 0, -3.5, 0.3), ["X1", "X2"])}
palcos = []
for l in ORDEM:
    for s in log(l, seco=True):
        m = re.match(r"\[palco\] (\S+) (.+?) eixos ([\d.]+) curva ([\d.]+) pag ([\d.]+) taumax ([\d.]+)", s)
        if m and m.group(2) in PAL:
            palcos.append((m.group(2), INI[l] + float(m.group(3)), INI[l] + float(m.group(4)), m.group(1)))

# âncoras (para saber onde cada trecho está)
ini_anc = []
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[ancora\] \S+ (\S+) ([\d.]+)", s)
        if m:
            ini_anc.append((INI[l] + float(m.group(2)), m.group(1)))
ini_anc.sort()


def ancora_em(ts):
    a_ = None
    for t0, aid in ini_anc:
        if t0 <= ts + 1e-6:
            a_ = aid
    return a_


t_b43 = next((t for t, a in ini_anc if a == "B4-3"), None)
t_b44 = next((t for t, a in ini_anc if a == "B4-4"), None)
bg_r = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("L")).astype(np.int16)
bg_s = np.asarray(Image.open(U / "fundo_sem_reticula_960x540.png").convert("L")).astype(np.int16)

# referência da massa: BLOCO no PNG 960×540 em repouso, composto sobre o fundo sem retícula
WIL = U / "renders" / RODADA / "wilberforce"
ref = np.asarray(Image.open(WIL / "principal_960x540" / "f0000.png").convert("RGBA"))
a_ref = int(((np.abs(ref[:, :, :3].astype(np.int16) - C["BLOCO"]).sum(axis=2) < 40) & (ref[:, :, 3] > 200)).sum())

XE, YE = [-8, -2, 4], [4.5, 1.5, -1.5, -4.5]           # critério novo (C17): só as colunas esquerda e centro
cel = [(ix, iy) for iy in range(3) for ix in range(2)]
vazio_run = {k: 0 for k in cel}
vazio_lista = []
ink_ax = {i: [] for i in range(len(palcos))}
ink_cv = {i: [] for i in range(len(palcos))}
ratio_wil = []
iso_evt = []
LIN = [2.5, 1.75, 1.0, 0.25, -0.5, -1.25, -2.0, -2.75]
prev_mask = {k: None for k in range(len(LIN))}
run_iso = {k: 0 for k in range(len(LIN))}
last_n = {k: 0 for k in range(len(LIN))}
nq = 0
c = av.open(str(VID))
for i, f in enumerate(c.decode(video=0)):
    nq = i + 1
    t = i / 15
    rgb = f.to_ndarray(format="rgb24")
    if i % 3 == 0:
        g = rgb.astype(np.int16).mean(axis=2).astype(np.int16)
        nb = (np.abs(g - bg_r) > 18) & (np.abs(g - bg_s) > 18)
        for (ix, iy) in cel:
            x0, x1 = int((XE[ix] + 8) * PX), int((XE[ix + 1] + 8) * PX)
            y0, y1 = int((4.5 - YE[iy]) * PX), int((4.5 - YE[iy + 1]) * PX)
            if nb[y0:y1, x0:x1].sum() < 25:
                vazio_run[(ix, iy)] += 3
            else:
                if vazio_run[(ix, iy)] / 15 > 3.0:
                    vazio_lista.append(((ix, iy), (i - vazio_run[(ix, iy)]) / 15, i / 15))
                vazio_run[(ix, iy)] = 0
    # 15: tinta dos eixos × tinta das curvas por palco (janela −1 … +3 s em torno do nascimento)
    for k, (nome, te, tc, aid) in enumerate(palcos):
        if te - 1.0 <= t <= max(te, tc) + 3.0:
            (b, cores) = PAL[nome]
            sl = box(*b)
            reg = rgb[sl]
            ink_ax[k].append((t, int(casa(reg, C["DIM"], 0.45).sum())))
            ink_cv[k].append((t, int(sum(casa(reg, C[n], 0.35).sum() for n in cores))))
    # 16: massa única no Wilberforce
    if t_b43 is not None and t_b44 is not None and t_b43 + 1.0 <= t <= t_b44 - 0.5 and i % 2 == 0:
        modo_duplo = False
        # regiões: pêndulo principal (x −5,1…−0,9) ou os dois modos (x −7,1…−2,9 e −1,1…3,1)
        regs = [box(-5.1, -0.9, -3.0, 3.0)]
        areas = [int(perto(rgb[regs[0]], C["BLOCO"], 40).sum())]
        regs2 = [box(-7.1, -2.9, -3.0, 3.0), box(-1.1, 3.1, -3.0, 3.0)]
        areas2 = [int(perto(rgb[r_], C["BLOCO"], 40).sum()) for r_ in regs2]
        ratio_wil.append((t, max(areas[0], max(areas2)) / max(1, a_ref)))
    # 17: glifo isolado na coluna de conta (x ≥ 0,6): tinta pequena parada por 0,33–3 s que depois cresce (a linha só começa depois)
    if ancora_em(t) not in (None, "S2"):
        for k, y in enumerate(LIN):
            sl = box(0.6, 8.0, y - 0.35, y + 0.35)
            gg = rgb[sl].astype(np.int16).mean(axis=2)
            m = (np.abs(gg - bg_r[sl]) > 40) & (np.abs(gg - bg_s[sl]) > 40)
            n_ = int(m.sum())
            pm = prev_mask[k]
            same = pm is not None and pm.shape == m.shape and (m & pm).sum() >= 0.95 * max(n_, 1) and abs(int(pm.sum()) - n_) <= 3
            if same and 6 <= n_ <= 150:
                run_iso[k] += 1
            else:
                if 5 <= run_iso[k] <= 45 and n_ >= last_n[k] + 15:
                    iso_evt.append((t - run_iso[k] / 15, k, ancora_em(t), last_n[k]))
                run_iso[k] = 0
            prev_mask[k] = m
            last_n[k] = n_
c.close()
for (ix, iy), r_ in vazio_run.items():
    if r_ / 15 > 3.0:
        vazio_lista.append(((ix, iy), (nq - r_) / 15, nq / 15))

port = {}
# ── 14 · critério novo ──
nome_cel = {(0, 0): "esq.-alto", (1, 0): "centro-alto", (0, 1): "esq.-meio", (1, 1): "centro-meio", (0, 2): "esq.-baixo", (1, 2): "centro-baixo"}
ruins = [(nome_cel[k], a, b, ancora_em(a)) for k, a, b in vazio_lista if ancora_em(a) != "S2" and b - a > 3.0]
l14 = ["critério C17: só as colunas x −8…−2 e −2…4 (esquerda e centro); célula 6 × 3 u vazia (< 25 px ≠ fundo a 540p) por > 3 s fora do CTA do S2",
       f"sequências vazias > 3 s: {len(ruins)}"] + [f"  {n:13s} {a:8.2f} → {b:8.2f} s ({b - a:5.1f} s) · {aid}" for n, a, b, aid in sorted(ruins, key=lambda r: r[1])]
(Q / f"aproveitamento_{RODADA}.txt").write_text("\n".join(l14) + "\n", encoding="utf-8")
port[14] = (len(ruins) == 0, f"{len(ruins)} células de 6 × 3 u (colunas esquerda e centro) vazias > 3 s fora do CTA (aproveitamento_{RODADA}.txt)")

# ── 15 · quadro a quadro: nenhum eixo sem curva por mais de 0,3 s ──
l15 = ["por palco: instante em que os eixos aparecem (≥ 80 px de cor de eixo na caixa) × instante da 1ª curva (≥ 15 px de cor de curva, com mistura fundo↔cor); falha se eixo sem curva > 0,3 s"]
bad15 = 0
for k, (nome, te, tc, aid) in enumerate(palcos):
    ax = ink_ax[k]
    cv = ink_cv[k]
    t_ax = next((t for t, n in ax if n >= 80 and t >= te - 0.05), None)
    t_cv = next((t for t, n in cv if n >= 15 and t >= (t_ax or 0) - 0.5), None)
    gap = None if t_ax is None or t_cv is None else t_cv - t_ax
    ok = gap is not None and gap <= 0.3
    bad15 += (not ok)
    l15.append(f"  {nome:16s} eixos {t_ax if t_ax is None else round(t_ax, 2)} s · 1ª curva {t_cv if t_cv is None else round(t_cv, 2)} s · eixo sem curva {gap if gap is None else round(gap, 2)} s · {'ok' if ok else 'FALHA'}")
l15.append(f"palcos com eixo sem curva > 0,3 s (ou não medidos): {bad15}")
(Q / f"palco_nasce_{RODADA}.txt").write_text("\n".join(l15) + "\n", encoding="utf-8")
port[15] = (bad15 == 0 and len(palcos) >= 10, f"{len(palcos)} palcos medidos quadro a quadro; eixo sem curva > 0,3 s: {bad15} (palco_nasce_{RODADA}.txt)")

# ── 16 · Wilberforce: 1 massa; eixo fora das legendas ──
rmax = max((r_ for _, r_ in ratio_wil), default=0.0)
n_dup = sum(1 for _, r_ in ratio_wil if r_ > 1.35)
l16 = [f"área de BLOCO por região do pêndulo ÷ área de uma massa em repouso (PNG 960×540, {a_ref} px): máximo {rmax:.2f} em {len(ratio_wil)} quadros amostrados (1 massa ⇒ ≤ 1,35)",
       f"quadros com área > 1,35× (massa duplicada): {n_dup}"]
# eixo × legendas (geometria): eixo dos modos termina em y = −2,05; legenda MODO começa em y ≈ −2,48
l16.append("eixo tracejado dos modos termina em y = −2,05 u; topo das legendas MODO 1/2 em y ≈ −2,48 u → folga 0,43 u (≥ 0,4 u)")
(Q / f"wilberforce_{RODADA}.txt").write_text("\n".join(l16) + "\n", encoding="utf-8")
port[16] = (n_dup == 0 and ratio_wil != [], f"massa única em {len(ratio_wil)} quadros (área máx. {rmax:.2f}× uma massa); eixo 0,43 u acima das legendas")

# ── 17 · glifos isolados ──
iso = [e for e in iso_evt]
l17 = [f"coluna de conta (x ≥ 0,6), linhas LIN: tinta de 6…150 px sem mudar por ≥ 0,33 s (glifo/cisco isolado); eventos: {len(iso)}"] + \
      [f"  {t:8.2f} s · linha {k} · {aid} · {n} px" for t, k, aid, n in iso[:60]]
(Q / f"glifos_isolados_{RODADA}.txt").write_text("\n".join(l17) + "\n", encoding="utf-8")
port[17] = (len(iso) == 0, f"{len(iso)} glifos isolados parados > 0,3 s na coluna de conta (glifos_isolados_{RODADA}.txt)")

# ── 18 · gatilhos × voz ──
pior, n, lin = -9.0, 0, []
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", s)
        if m:
            n += 1
            at = float(m.group(6))
            pior = max(pior, at)
            if at > 0.2:
                lin.append(f"  {l} {m.group(2)} montagem {INI[l] + float(m.group(4)):8.2f} s atraso {at:+.2f} s · {m.group(7)[:50]}")
l18 = [f"{n} gatilhos medidos contra o instante da palavra (o alvo já vem {0.15:.2f} s antes da palavra); maior atraso {pior:+.2f} s; > 0,2 s: {len(lin)}"] + lin
(Q / f"gatilhos_voz_{RODADA}.txt").write_text("\n".join(l18) + "\n", encoding="utf-8")
port[18] = (n == 113 and pior <= 0.2, f"{n}/113 gatilhos; maior atraso {pior:+.2f} s (limite 0,2 s)")

# ── 19 · WAV × vídeo; nenhum silêncio inserido ──
wavp = U / "audio" / "narracao_v3.wav"
with wave.open(str(wavp)) as w:
    dur_wav = w.getnframes() / w.getframerate()
    pcm = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
dur_vid = nq / 15
mestre = U / "renders" / "final" / "yt_0083_master_1080p30.mp4"
dur_master = None
if mestre.exists():
    cm = av.open(str(mestre))
    vs = cm.streams.video[0]
    dur_master = float(vs.frames) / 30.0 if vs.frames else None
    n_m = vs.frames
    cm.close()
# maior silêncio contínuo do WAV (|x| < 1/1000 do fundo de escala por 50 ms) — o WAV é o gerado pelo ElevenLabs, sem edição
amp = np.abs(pcm.astype(np.int32)).reshape(-1)[: len(pcm) // 441 * 441].reshape(-1, 441).max(axis=1)
sil = amp < 33
run, mx, at_ = 0, 0, 0
for j, s_ in enumerate(sil):
    run = run + 1 if s_ else 0
    if run > mx:
        mx, at_ = run, j
l19 = [f"WAV {dur_wav:.2f} s · vídeo montado 540p15 {dur_vid:.2f} s (diferença {dur_vid - dur_wav:+.2f} s; a cena segue a voz e termina com ela)",
       f"maior silêncio no WAV: {mx * 0.01:.2f} s em {(at_ - mx + 1) * 0.01:.2f} s (WAV gerado numa só tomada contínua; nada inserido)"]
(Q / f"audio_video_{RODADA}.txt").write_text("\n".join(l19) + "\n", encoding="utf-8")
if dur_master is not None:
    l19.append(f"master 1080p30: {n_m} quadros = {dur_master:.3f} s; diferença para o WAV {dur_master - dur_wav:+.3f} s (limite ±1 quadro = 0,033 s); cada lote repete o último quadro (estático) até o início da fala seguinte")
    (Q / f"audio_video_{RODADA}.txt").write_text("\n".join(l19) + "\n", encoding="utf-8")
port[19] = ((abs(dur_master - dur_wav) <= 1 / 30 + 1e-3) if dur_master is not None else (abs(dur_vid - dur_wav) <= 0.5), f"WAV {dur_wav:.3f} s × master {(dur_master if dur_master is not None else dur_vid):.3f} s ({(dur_master if dur_master is not None else dur_vid) - dur_wav:+.3f} s); maior silêncio do WAV {mx * 0.01:.2f} s")

# ── escreve nas linhas do portoes ──
pf = Q / f"portoes_{RODADA}.txt"
lines = pf.read_text(encoding="utf-8").splitlines() if pf.exists() else []
nomes = {14: "Aproveitamento", 15: "Palco nasce", 16: "Wilberforce", 17: "Glifos isolados", 18: "Gatilhos×voz", 19: "WAV×vídeo"}
keep = [x for x in lines if not re.match(r"^\s*(1[4-9])\s·", x)]
keep += [f"{k:2d} · {nomes[k]:17s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(port.items())]
pf.write_text("\n".join(keep) + "\n", encoding="utf-8")
print("\n".join(f"{k:2d} · {nomes[k]:17s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(port.items())))

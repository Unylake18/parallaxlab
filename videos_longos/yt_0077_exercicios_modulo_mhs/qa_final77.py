r"""yt_0077 · QA final do fechamento (handoff final §5): sobre o master 1080p30 e os logs reais 1080p (log1080_<L>.txt).
- gatilhos em negrito: 202, na ordem, atraso ≤ 0,2 s (contra a voz real); FLASH POR QUADRO = 0 em todos os lotes;
- master: duração = voz ± 0,1 s; crf=14.0; palco vazio > 0,5 s (Q-VAZIO); tinta abaixo de y = −3,6 u; tinta encostada na borda do quadro;
- áudio do master: pico (clipping) e silêncio > 1,2 s; sem índices/debug no código das cenas.
Saída: renders/final/qa/qa_final.txt"""
import glob
import json
import re
import wave
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
Q = U / "renders/final/qa"
Q.mkdir(parents=True, exist_ok=True)
MASTER = U / "renders/yt_0077_master_final_1080p30.mp4"
ORDEM = ["PH", "PA", *[f"PE{i}" for i in range(1, 13)], "PS"]
res, lin = {}, []

# ── gatilhos e FLASH (logs reais) ────────────────────────────────────────────────────────────────────────────────
DUR = json.loads((U / "duracoes_voz.json").read_text(encoding="utf-8"))
esperados = [f for a in DUR["ancoras"] for f, _ in DUR["ancoras"][a]["gatilhos"]]
vistos, atr, flash = [], [], {}
for L in ORDEM:
    tx = (U / f"log1080_{L}.txt").read_text(encoding="utf-8", errors="replace").splitlines()
    for ln in tx:
        if ln.startswith("[gatilho-b]"):
            vistos.append(ln.split(None, 4)[4] if len(ln.split(None, 4)) > 4 else "")
        m = re.match(r"\[gatilho\].*atraso ([+-][\d.]+)s", ln)
        if m:
            atr.append(float(m.group(1)))
        m = re.match(r"\[flash-total\] \S+ (\d+)", ln)
        if m:
            flash[L] = int(m.group(1))
ordem_ok = [v.strip() for v in vistos] == [e.strip() for e in esperados][:len(vistos)]
res["gatilhos"] = (len(vistos) == len(esperados) == 202 and max(map(abs, atr)) <= 0.2,
                   f"{len(vistos)}/{len(esperados)} em negrito, na ordem: {ordem_ok}; atraso de todos os gatilhos (negrito + auxiliares, {len(atr)}) entre {min(atr):+.2f} e {max(atr):+.2f} s")
res["FLASH"] = (all(v == 0 for v in flash.values()) and len(flash) == 15, f"FLASH POR QUADRO por lote: {flash}")
deb = [p for p in glob.glob(str(U / "sec_*.py")) if re.search(r"show_indices\s*=\s*True|indexx_labels|bounding_box", Path(p).read_text(encoding="utf-8"))]
res["debug"] = (not deb, f"show_indices/indexx_labels/bounding_box ligados nas cenas: {len(deb)}")

# ── master: vídeo ────────────────────────────────────────────────────────────────────────────────────────────────
F1 = np.asarray(Image.open(U.parents[1] / "assets/fisica2/fundo_fisica2_960x540.png").convert("L")).astype(np.int16)
F2 = np.asarray(Image.open(U / "fundo_sem_reticula_960x540.png").convert("L")).astype(np.int16)
Y0 = int(270 - 3.45 * 60)
YB = int(270 + 3.6 * 60)                                   # y = −3,6 u em 540p
c = av.open(str(MASTER))
v = c.streams.video[0]
d = b"".join(bytes(p) for _, p in zip(range(4), c.demux(v)))
crf = re.search(rb"crf=([0-9.]+)", d).group(1).decode()
c.close()
c = av.open(str(MASTER))
v = c.streams.video[0]
v.thread_type = "AUTO"
vaz, abaixo, borda, nq = [], [], [], 0
for i, fr in enumerate(c.decode(v)):
    nq += 1
    if i % 2:
        continue
    a = np.asarray(fr.to_image().convert("L").resize((960, 540), Image.BILINEAR)).astype(np.int16)
    dd = np.minimum(np.abs(a - F1), np.abs(a - F2))
    m = dd > 40
    p = m[Y0:].copy()
    p[:int(0.9 * 60), int(960 - 2.5 * 60):] = False
    vaz.append(int(p.sum()) < 400)
    nb = int(m[YB + 2:].sum())
    if nb > 30:
        abaixo.append((round(i / 30, 2), nb))
    nbd = int(m[:, :2].sum() + m[:, -2:].sum() + m[-2:, :].sum())
    if nbd > 20:
        borda.append((round(i / 30, 2), nbd))
c.close()
dur_v = nq / 30
trechos, ini = [], None
for k, x in enumerate(vaz + [False]):
    if x and ini is None:
        ini = k
    if not x and ini is not None:
        if (k - ini) / 15 > 0.5:
            trechos.append((round(ini / 15, 2), round(k / 15, 2)))
        ini = None
res["crf"] = (crf == "14.0", f"crf={crf} no stream do master")
res["Q-VAZIO"] = (not trechos, f"trechos com palco vazio > 0,5 s: {len(trechos)} {trechos[:5]}")
res["abaixo −3,6 u"] = (not abaixo, f"quadros com tinta abaixo de y = −3,6 u: {len(abaixo)} {abaixo[:5]}")
res["borda"] = (not borda, f"quadros com tinta encostada na borda do enquadramento: {len(borda)} {borda[:5]}")

# ── master: áudio ────────────────────────────────────────────────────────────────────────────────────────────────
c = av.open(str(MASTER))
ac = c.streams.audio[0]
amos = np.concatenate([f.to_ndarray().mean(0) if f.to_ndarray().ndim > 1 else f.to_ndarray() for f in c.decode(ac)]).astype(np.float64)
sr = ac.rate
c.close()
dur_a = len(amos) / sr
pico = float(np.abs(amos).max())
jan = int(sr * 0.05)
e = np.sqrt((amos[:len(amos) // jan * jan].reshape(-1, jan) ** 2).mean(1))
sil, run = [], 0
for k, x in enumerate(e < 300 / 32768):
    run = run + 1 if x else 0
    if run * 0.05 > 1.2 and (k + 1 == len(e) or e[k + 1] >= 300 / 32768):
        sil.append((round((k - run) * 0.05, 1), round(run * 0.05, 2)))
with wave.open(str(U / "audio/narracao_final.wav")) as w:
    dur_wav = w.getnframes() / w.getframerate()
res["duração"] = (abs(dur_v - dur_wav) <= 0.1 and abs(dur_a - dur_wav) <= 0.1,
                  f"vídeo {dur_v:.3f} s ({nq} quadros), áudio do master {dur_a:.3f} s, voz {dur_wav:.3f} s")
res["áudio"] = (pico < 0.999 and not sil, f"pico {pico:.3f} (clipping: {pico >= 0.999}); silêncios > 1,2 s: {sil}")

cab = [f"{'PASSOU' if ok else 'VER   '} · {k:14s} · {t}" for k, (ok, t) in res.items()]
(Q / "qa_final.txt").write_text("\n".join(cab) + "\n", encoding="utf-8")
print("\n".join(cab))

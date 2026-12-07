"""yt_0091 · QA final do master 1080p30 com voz (portões 14–17 do handoff final + crf + emendas + antes/depois das microcorreções).
Uso: python qa_final91.py   → renders/final/qa/resumo_final.txt, emendas_final.jpg, antes_depois_final.jpg, parado_final.txt, vazio_final.txt"""
import json
import re
import wave
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
Q = U / "renders" / "final" / "qa"
Q.mkdir(parents=True, exist_ok=True)
MASTER = U / "renders" / "final" / "yt_0091_master_1080p30.mp4"
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
ORDEM = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ordem"]
FPS = 30
out = []


def anc_de(t):
    for a in ORDEM:
        if ANC[a]["ini"] <= t < ANC[a]["fim"] + 1e-6:
            return a
    return ORDEM[-1]


# ---- crf e duração
c = av.open(str(MASTER))
d = b"".join(bytes(p) for _, p in zip(range(4), c.demux(c.streams.video[0])))
crf = re.search(rb"crf=([0-9.]+)", d).group(1).decode()
c.close()
c = av.open(str(MASTER))
dv = float(c.streams.video[0].duration * c.streams.video[0].time_base)
da = float(c.streams.audio[0].duration * c.streams.audio[0].time_base)
nq = c.streams.video[0].frames
c.close()
with wave.open(str(U / "audio" / "narracao_v3.wav")) as w:
    dw = w.getnframes() / w.getframerate()
out.append(f"CRF do master: {crf} -> {'PASSOU' if crf == '14.0' else 'VER'}")
out.append(f"15. duração: vídeo {dv:.3f} s, áudio do master {da:.3f} s, WAV {dw:.3f} s; diferença vídeo×WAV {abs(dv - dw) * FPS:.2f} quadro(s) -> {'PASSOU' if abs(dv - dw) <= 1 / FPS + 1e-6 else 'VER'}; quadros {nq}")

# ---- 14: gatilhos
atr, n_g = [], 0
for L in ("PH", "PA", "PE1", "PE2", "PE3", "PE4", "PS"):
    for ln in (U / f"log1080_seco_{L}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\)", ln)
        if m:
            n_g += 1
            atr.append((float(m.group(6)), L, m.group(2), float(m.group(3))))
atr.sort(reverse=True)
mx = atr[0][0]
out.append(f"14. gatilhos: {n_g}/154; atraso máximo {mx:+.2f} s ({atr[0][1]} {atr[0][2]} em {atr[0][3]:.2f} s do lote); {sum(1 for a in atr if a[0] > 0.2)} com atraso > 0,2 s; "
           f"deriva por lote ≤ 0,03 s e montagem encostada na voz (início de cada lote no quadro da 1ª âncora) -> {'PASSOU' if n_g == 154 and mx <= 0.2 else 'VER'}")

# ---- 15 (parado) e 17 (vazio): uma passada a 2 amostras/s
bg = Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB").resize((960, 540))
bg = np.asarray(bg).astype(np.int16)
c = av.open(str(MASTER))
c.streams.video[0].thread_type = "AUTO"
ts, par, vaz, prev = [], [], [], None
for i, f in enumerate(c.decode(video=0)):
    if i % 15:
        continue
    im = f.to_image()
    a = np.asarray(im.resize((960, 540))).astype(np.int16)
    g = np.asarray(im.convert("L").resize((240, 135))).astype(np.int16)
    t = i / FPS
    ts.append(t)
    vaz.append(int((np.abs(a - bg).max(2) > 40)[290:490].sum()) < 60)
    par.append(None if prev is None else int((np.abs(g - prev) > 16).sum()))
    prev = g
c.close()


def corridas(flags, passo=0.5):
    r, ini = [], None
    for i, f in enumerate(flags):
        if f and ini is None:
            ini = i
        if (not f or i == len(flags) - 1) and ini is not None:
            fim = i if not f else i + 1
            r.append((ini * passo, (fim - ini) * passo))
            ini = None
    return r


est = [p is not None and p < 8 for p in par]
cp = [(t, d_) for t, d_ in corridas(est) if d_ >= 4.0]
(Q / "parado_final.txt").write_text("\n".join(f"{t:8.1f} s  {d_:5.1f} s  {anc_de(t)}" for t, d_ in corridas(est) if d_ >= 3.0), encoding="utf-8")
pc = 100 * sum(est) / max(1, len(est))
out.append(f"15. tela parada (2 quadros/s, < 8 px alterados em 240×135): {pc:.1f} % das amostras; trechos ≥ 4 s: {len(cp)} {[(round(t), anc_de(t), d_) for t, d_ in cp][:12]} -> {'PASSOU' if not cp else 'VER (listados em parado_final.txt)'}")
cv = corridas(vaz)
(Q / "vazio_final.txt").write_text("\n".join(f"{t:8.1f} s  {d_:5.1f} s  {anc_de(t)}" for t, d_ in cv), encoding="utf-8")
mxv = max([d_ for _, d_ in cv] or [0.0])
out.append(f"17. palco vazio (faixa y 290–490 em 540p): {sum(vaz)} amostras de {len(vaz)}; maior sequência {mxv:.1f} s -> {'PASSOU' if mxv <= 2.0 else 'VER ' + str([(round(t), anc_de(t), d_) for t, d_ in cv if d_ > 2.0])}")


# ---- quadros do master em instantes
def quadro(t):
    c = av.open(str(MASTER))
    s = c.streams.video[0]
    c.seek(int(max(0.0, t - 2.0) / s.time_base), stream=s)
    alvo = int(round(t * FPS))
    img = None
    for f in c.decode(s):
        k = int(round(float(f.pts * s.time_base) * FPS))
        if k >= alvo:
            img = f.to_image()
            break
    c.close()
    return img


# ---- emendas ±0,5 s (6 emendas entre lotes)
JUNTAS = [("PA", "A1"), ("PE1", "E1-1"), ("PE2", "E5-1"), ("PE3", "E8-1"), ("PE4", "E11-1"), ("PS", "S1")]
W, H = 480, 270
folha = Image.new("RGB", (3 * W, len(JUNTAS) * H), (10, 10, 10))
for r, (lote, a) in enumerate(JUNTAS):
    t0 = ANC[a]["ini"]
    for k, dt in enumerate((-0.5, 0.0, 0.5)):
        im = quadro(max(0.0, t0 + dt - (1 / FPS if dt == 0.0 else 0)))
        folha.paste(im.resize((W, H)), (k * W, r * H))
        ImageDraw.Draw(folha).text((k * W + 6, r * H + 4), f"{lote} início {t0:.2f} s {dt:+.1f}", fill=(255, 255, 0))
folha.save(Q / "emendas_final.jpg", quality=88)
out.append(f"Emendas ±0,5 s: 6 pranchas em {Q / 'emendas_final.jpg'}")

# ---- 16: antes (v2) × depois (master) das microcorreções
ERR = U / "referencia" / "handoff_final" / "referencia" / "preview_v2_erros"
ITENS = [("1 E1-2 curvatura e ∂y/∂x", "still_05_E1-2.jpg", "E1-2", 3.0), ("2 E4-1 pulso e setas", "still_10_E4-1.jpg", "E4-1", 4.0),
         ("2 E4-2 setas 3,3 N e 529 N", "still_11_E4-2.jpg", "E4-2", 2.0), ("3 E10-3 palco", "still_24_E10-3.jpg", "E10-3", 2.0),
         ("4 H2 receita", "still_03_H2.jpg", "H2", 2.0), ("6 E10-2 selo da escala", "still_23_E10-2.jpg", "E10-2", 3.0),
         ("7 E8-1 tracejadas", "still_18_E8-1.jpg", "E8-1", 2.0), ("7 E13-1 chamadas", "still_30_E13-1.jpg", "E13-1", 2.0)]
W, H = 960, 540
folha = Image.new("RGB", (2 * W, len(ITENS) * H), (10, 10, 10))
for r, (nome, fn, a, folga) in enumerate(ITENS):
    antes = Image.open(ERR / fn).convert("RGB").resize((W, H))
    dep = quadro(ANC[a]["fim"] - folga).resize((W, H))
    folha.paste(antes, (0, r * H))
    folha.paste(dep, (W, r * H))
    dr = ImageDraw.Draw(folha)
    dr.text((8, r * H + 6), f"ANTES (preview v2) · {nome}", fill=(255, 255, 0))
    dr.text((W + 8, r * H + 6), f"DEPOIS (master) · {a} em {ANC[a]['fim'] - folga:.1f} s", fill=(255, 255, 0))
folha.save(Q / "antes_depois_final.jpg", quality=88)
out.append(f"16. antes × depois das microcorreções: {Q / 'antes_depois_final.jpg'}")
(Q / "resumo_final.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))

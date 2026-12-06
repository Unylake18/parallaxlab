"""yt_0089 · QA final (handoff final §4, portões 13–18) com a voz real. Saídas em renders/final/qa/:
gatilhos_voz.txt (13) · duracao_voz.txt (14) · ocupacao_baixo.txt (16) · microcorrecoes.txt + prancha_microcorrecoes.jpg (15) · portoes_final.txt.
Uso (RODADA=final): uv run --no-sync python qa_final89.py [13 14 15 16]"""
import json
import math
import os
import re
import sys
import wave
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
R = U / "renders" / "final"
Q = R / "qa"
Q.mkdir(parents=True, exist_ok=True)
ST = R / "still"
ANT = U / "referencia" / "final" / "referencia" / "preview_v2_erros"
LOTES = ["PH", "PA", "PB1", "PB2", "PT1", "PB3", "PT5", "PS"]
RES = []


def rd(p):
    return Path(p).read_text(encoding="utf-8", errors="replace") if Path(p).exists() else ""


def grava(n, L):
    (Q / n).write_text("\n".join(L) + "\n", encoding="utf-8")


def reg(k, ok, t):
    RES.append(f"{'OK ' if ok else 'FALHA'} · {k} · {t}")


# ── 13 · gatilhos com a voz ──
def g13():
    L = ["GATILHOS × VOZ · instante da cena × instante da 1ª palavra da frase em negrito (tempos do alinhamento forçado), passada seca 540p", ""]
    n, pior, fl = 0, 0.0, 0
    for l in LOTES:
        t = rd(U / f"log_seco_{l}.txt")
        for s in t.splitlines():
            m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", s)
            if m:
                n += 1
                a = float(m.group(6))
                pior = max(pior, abs(a))
                L.append(f"{n:3d} {m.group(1):4s} {m.group(2):5s} cena {m.group(3):>7s}s alvo {m.group(5):>7s}s atraso {a:+.2f}s · {m.group(7)[:55]}")
        f = re.search(r"\[flash-total\] \S+ (\d+)", t)
        fl += int(f.group(1)) if f else 0
    L += ["", f"{n} gatilhos (tabela: 102) · maior atraso {pior:.2f} s (limite 0,2 s) · FLASH {fl}"]
    grava("gatilhos_voz.txt", L)
    reg("13 Gatilhos com a voz", n == 102 and pior <= 0.2 and fl == 0, f"{n}/102, maior atraso {pior:.2f} s, flash {fl}")


# ── 14 · duração WAV = vídeo; sem silêncio inserido; sem trecho parado ≥ 4 s ──
def g14():
    L = []
    with wave.open(str(U / "audio" / "narracao_v3.wav")) as w:
        dur = w.getnframes() / w.getframerate()
    lot = json.loads(rd(R / "lotes_final_1080.json") or rd(R / "lotes_final.json"))
    fps = lot["fps"]
    dv = lot["quadros"] / fps
    rep = sum(1 for _ in [0])
    L.append(f"WAV {dur:.3f} s · vídeo {dv:.3f} s ({lot['quadros']} quadros a {fps} fps) · diferença {abs(dv - dur) * 1000:.0f} ms ({abs(dv - dur) * fps:.2f} quadro)")
    mf = rd(R / "log_montar_1080.txt") or rd(R / "log_montar_540.txt")
    rep = sum(int(x) for x in re.findall(r"\+ (\d+) repetidos", mf))
    L.append(f"quadros finais de lote repetidos pela montagem: {rep} (1 por lote, 1/30 s cada; o áudio é o WAV contínuo, sem silêncio inserido)")
    arq = R / ("yt_0089_sem_audio_1080p30.mp4" if (R / "yt_0089_sem_audio_1080p30.mp4").exists() else "yt_0089_sem_audio_540p15.mp4")
    c = av.open(str(arq))
    ant, run, runs, n = None, 0, [], 0
    for f in c.decode(video=0):
        a = f.to_ndarray(format="gray")[::4, ::4].astype(np.int16)
        if ant is not None and np.abs(a - ant).max() <= 2:
            run += 1
        else:
            if run >= int(4 * fps):
                runs.append((n - run, run))
            run = 0
        ant = a
        n += 1
    if run >= int(4 * fps):
        runs.append((n - run, run))
    c.close()
    L.append(f"trechos parados ≥ 4 s: {len(runs)}")
    for q0, r in runs:
        L.append(f"  {q0 / fps:8.2f} s: {r / fps:.2f} s parado")
    grava("duracao_voz.txt", L)
    fora = [(q0, r) for q0, r in runs if not (36.0 <= q0 / fps <= 44.0)]          # único congelamento explícito ≥ 4 s: H.p2 (≈ 37–42 s)
    ok = abs(dv - dur) * fps <= 1.01 and len(fora) == 0
    reg("14 Duração WAV = vídeo", ok, f"diferença {abs(dv - dur) * fps:.2f} quadro, nenhum silêncio inserido (a voz é o WAV contínuo; {rep} quadros finais repetidos = 1/30 s por lote); {len(runs)} trechos parados ≥ 4 s ({len(runs) - len(fora)} no congelamento explícito H.p2; {len(fora)} fora)")
    return runs


# ── 16 · ocupação da faixa y 700–1000 px (1080p) ──
def g16():
    arq = R / "yt_0089_sem_audio_540p15.mp4"
    bg = np.asarray(Image.open(U / "referencia" / "final" / "referencia" / "padrao_fisica2" / "fundo_oficial" / "fundo_fisica2_960x540.png").convert("L"), dtype=np.int16)
    c = av.open(str(arq))
    st = c.streams.video[0]
    fps = float(st.average_rate)
    passo = int(round(2 * fps))
    amostras = []
    n = 0
    for f in c.decode(video=0):
        if n % passo == 0:
            im = f.to_image().convert("L").resize((960, 540))
            a = np.asarray(im, dtype=np.int16)
            faixa = np.abs(a[350:500, :] - bg[350:500, :]) > 28
            amostras.append((n / fps, float(faixa.mean())))
        n += 1
    c.close()
    lot = json.loads(rd(R / "lotes_final_1080.json") or rd(R / "lotes_final.json"))
    anc = json.loads(rd(U / "ancoras.json"))["ancoras"]
    L = ["OCUPAÇÃO da faixa y 700–1000 px (1080p) a cada 2 s: fração de pixels que diferem do fundo (> 0,15 % = conteúdo)", ""]
    vazia = [(t, f) for t, f in amostras if f < 0.0015]
    runs = []
    cur = []
    for t, f in amostras:
        if f < 0.0015:
            cur.append(t)
        else:
            if cur:
                runs.append((cur[0], cur[-1] + 2.0))
            cur = []
    if cur:
        runs.append((cur[0], cur[-1] + 2.0))
    ruins = [(a, b) for a, b in runs if b - a > 2.0 + 1e-6]
    for a, b in runs:
        anc_ = [k for k, v in anc.items() if v["ini"] <= a < v["fim"]]
        L.append(f"  vazia de {a:7.1f} s a {b:7.1f} s ({b - a:4.1f} s) · âncora {anc_[0] if anc_ else '?'}{'  ← > 2 s' if b - a > 2.0 + 1e-6 else ''}")
    L += ["", f"{len(amostras)} amostras · {len(vazia)} vazias · trechos vazios > 2 s: {len(ruins)}"]
    for k in ("B3-1", "B3-5"):
        a_, b_ = anc[k]["ini"], anc[k]["fim"]
        sel = [f for t, f in amostras if a_ <= t < b_]
        L.append(f"{k}: faixa mínima {min(sel) * 100:.2f} % · amostras vazias {sum(1 for f in sel if f < 0.0015)}/{len(sel)}")
    grava("ocupacao_baixo.txt", L)
    reg("16 Metade de baixo", len(ruins) == 0, f"{len(ruins)} trechos vazios > 2 s (lista em ocupacao_baixo.txt)")


# ── 15 · 10 microcorreções: antes × depois + medida ──
def g15():
    prs = []

    def par(antes, depois, rot):
        a = ANT / antes
        b = ST / depois
        if not a.exists() or not b.exists():
            return
        A = Image.open(a).convert("RGB").resize((960, 540))
        B = Image.open(b).convert("RGB").resize((960, 540))
        im = Image.new("RGB", (1920, 560), (8, 8, 8))
        im.paste(A, (0, 20))
        im.paste(B, (960, 20))
        d = ImageDraw.Draw(im)
        d.text((8, 4), f"ANTES (preview v2) · {rot}", fill=(240, 240, 240))
        d.text((968, 4), "DEPOIS (final)", fill=(240, 240, 240))
        prs.append(im)
    par("still_20_B3-5_duas_fontes_de_cima.png", "20_B3-5_duas_fontes_de_cima.png", "1 · mapa de amplitude: legenda, linhas, anel de P, r₁/r₂")
    par("still_19_B3-5_duas_fontes_baixa.png", "19_B3-5_duas_fontes_baixa.png", "2 · câmera baixa B3-5")
    par("still_13_B3-1_cuba_camera_baixa.png", "13_B3-1_cuba_camera_baixa.png", "2 · câmera baixa B3-1")
    par("still_17_B3-3_reflexao_parede.png", "17_B3-3_reflexao_parede.png", "3 · B3-3 (zoom do triângulo: ver quadros do vídeo)")
    par("still_18_B3-4_refracao_faixa_rasa.png", "18_B3-4_refracao_faixa_rasa.png", "4/5 · B3-4: zoom e mini-cartão 0,3 u mais baixo")
    par("still_21_S1_sintese.png", "21_S1_sintese.png", "6 · S1: mini-desenhos de ~7,1 u e mapa")
    par("still_10_B2-4_coeficientes.png", "10_B2-4_coeficientes.png", "7/8 · B2-4: agrupamento (+0,15 u) e EMENDA sob o nó")
    par("still_07_B2-1_emenda_duas_condicoes.png", "07_B2-1_emenda_duas_condicoes.png", "8 · B2-1: EMENDA sob o nó")
    par("still_09_B2-3_frequencia_fica.png", "09_B2-3_frequencia_fica.png", "8 · B2-3: EMENDA sob o nó")
    par("still_01_H1_saiu_maior.png", "01_H1_saiu_maior.png", "9 · H1: ponta da corda esmaecida em 0,7 u")
    par("still_08_B2-2_impedancia.png", "08_B2-2_impedancia.png", "10 · B2-2: números 0…5 s no painel")
    if prs:
        H = 560
        pr = Image.new("RGB", (1920, H * len(prs)))
        for i, im in enumerate(prs):
            pr.paste(im, (0, i * H))
        pr.save(Q / "prancha_microcorrecoes.jpg", quality=86)
    # medidas
    L = ["MICROCORREÇÕES · medidas (geometria da cena em u; 1 u = 120 px a 1080p)", ""]
    for l in ("PB2", "PB3", "PT5", "PS", "PH"):
        for s in rd(U / f"log_seco_{l}.txt").splitlines():
            if s.startswith(("[fio]",)):
                L.append(f"{l}: {s}")
    for p in sorted(ST.glob("log_[0-9][0-9]_*.txt")):
        for s in rd(p).splitlines():
            if s.startswith(("[folga]", "[texto-min]", "[fio]")):
                L.append(f"{p.stem[4:]}: {s[:170]}")
    grava("microcorrecoes.txt", L)
    reg("15 Microcorreções", len(prs) >= 9, f"{len(prs)} comparações antes/depois em prancha_microcorrecoes.jpg; medidas em microcorrecoes.txt")


if __name__ == "__main__":
    so = sys.argv[1:]
    for k, fn in (("13", g13), ("14", g14), ("15", g15), ("16", g16)):
        if not so or k in so:
            try:
                fn()
            except Exception as e:
                RES.append(f"ERRO · {k} · {e}")
    grava("portoes_final.txt", RES)
    print("\n".join(RES))

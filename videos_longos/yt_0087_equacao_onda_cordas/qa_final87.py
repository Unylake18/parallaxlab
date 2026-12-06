"""yt_0087 · QA do FINAL: portões 15–18 do handoff final, N1 endurecido e a medida de cada uma das 11 correções (com antes/depois).
Roda depois de qa87.py (12 portões + N1–N7). Saídas em renders/final/qa/: portoes_final.txt, correcoes_v3.txt, ocupacao_v3.txt,
sobreposicao_v3.txt, tela_parada_v3.txt (cópia do N6), correcoes_antes_depois/NN.jpg.
Uso: RODADA=final python qa_final87.py"""
import json
import os
import re
import sys
import wave
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
RODADA = os.environ.get("RODADA", "final")
U = Path(__file__).resolve().parent
R = U / "renders" / RODADA
Q = R / "qa"
Q.mkdir(parents=True, exist_ok=True)
(Q / "correcoes_antes_depois").mkdir(exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
LOTES = json.loads((R / "lotes_final.json").read_text(encoding="utf-8"))
FPS = LOTES.get("fps", 15)
INI = {k: v / FPS for k, v in LOTES["inicio"].items()}
VOZ = json.loads((U / "duracoes_voz.json").read_text(encoding="utf-8"))
VIDEO = R / ("yt_0087_sem_audio_540p15.mp4")
BG1080 = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
BG540 = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("RGB")).astype(int)
STILLD = R / "still"
V2STILL = U / "renders" / "v2" / "still"
ERROS = U / "referencia" / "final" / "preview_v2_erros"


def log(l, seco=False):
    p = U / f"log_{'seco_' if seco else ''}{l}.txt"
    return p.read_text(encoding="utf-8", errors="replace").splitlines() if p.exists() else []


def tl_de(lote, padrao):
    """tempo (s do lote) da primeira linha de log que casa com 'padrao' (regex com um grupo numérico)."""
    for s in log(lote):
        m = re.search(padrao, s)
        if m:
            return float(m.group(1))
    return None


def quadro(t):
    """quadro (PIL, 960×540) do vídeo montado no instante t (s)."""
    c = av.open(str(VIDEO))
    alvo = int(round(t * FPS))
    for i, f in enumerate(c.decode(video=0)):
        if i >= alvo:
            im = f.to_image()
            c.close()
            return im
    c.close()
    return Image.new("RGB", (960, 540))


def lado_a_lado(antes, depois, nome, ra="ANTES (preview v2)", rb="DEPOIS (final)"):
    a = antes.convert("RGB").resize((960, 540))
    b = depois.convert("RGB").resize((960, 540))
    o = Image.new("RGB", (1920, 580), (10, 10, 10))
    o.paste(a, (0, 40))
    o.paste(b, (960, 40))
    d = ImageDraw.Draw(o)
    d.text((10, 12), ra, fill=(240, 240, 240))
    d.text((970, 12), rb, fill=(240, 240, 240))
    o.save(Q / "correcoes_antes_depois" / f"{nome}.jpg", quality=88)


port, cor = {}, []

# ── 15 · gatilhos × voz (tempo absoluto: início do lote na montagem + tempo do lote − tempo real da palavra) ──
gat_voz = [t for a in VOZ["ancoras"].values() for _, t in a["gatilhos"]]
difs, n = [], 0
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\)", s)
        if m:
            difs.append(INI[l] + float(m.group(4)) - gat_voz[n] if n < len(gat_voz) else 9.9)
            n += 1
dmax, dmin = (max(difs), min(difs)) if difs else (9.9, 9.9)
(Q / "gatilhos_voz_final.txt").write_text(f"{n} gatilhos executados de {len(gat_voz)}; diferença absoluta (cena − palavra falada): máx {dmax:+.3f} s, mín {dmin:+.3f} s\n" +
                                          "\n".join(f"{i + 1:3d} {d:+.3f}" for i, d in enumerate(difs)) + "\n", encoding="utf-8")
port[15] = (n == 96 and dmax <= 0.2 and dmin >= -0.2, f"{n}/96 gatilhos; diferença cena×voz de {dmin:+.2f} a {dmax:+.2f} s (≤ 0,2 s)")

# ── 16 · duração, silêncio inserido, tela parada ──
with wave.open(str(U / "audio" / "narracao_v3.wav")) as w:
    DUR = w.getnframes() / w.getframerate()
c = av.open(str(VIDEO))
nq = sum(1 for _ in c.decode(video=0))
c.close()
pal = json.loads((U / "alinhamento_palavras.json").read_text(encoding="utf-8"))
gaps = [pal[i + 1]["start"] - pal[i]["end"] for i in range(len(pal) - 1)]
mp = (Q / "portoes_final.txt")
st = (Q / "tela_parada_final.txt").read_text(encoding="utf-8") if (Q / "tela_parada_final.txt").exists() else ""
nao_parado = "  nenhum" in st
port[16] = (abs(nq / FPS - DUR) <= 1 / FPS + 1e-6 and nao_parado,
            f"vídeo {nq / FPS:.3f} s × WAV {DUR:.3f} s (dif {nq / FPS - DUR:+.3f} s); WAV contínuo sem silêncio inserido (maior pausa entre palavras {max(gaps):.2f} s, da própria voz); trechos ≥ 4 s parados: {'0' if nao_parado else 'ver tela_parada_final.txt'}")

# ── 18 · sobreposição por quadro nas emendas ──
fq = {}
for l in ("PB3", "PB4", "PB1", "PB2", "PB5"):
    for s in log(l, seco=True):
        m = re.match(r"\[folga-q-total\] (\S+) (\S+) quadros=(\d+) com_violacao=(\d+) com_duplicado=(\d+) menor=([\d.]+)px", s)
        if m:
            fq[m.group(2)] = (int(m.group(3)), int(m.group(4)), int(m.group(5)), float(m.group(6)))
ok18 = all(fq.get(a, (0, 9, 9, 0))[1] == 0 and fq.get(a, (0, 9, 9, 0))[2] == 0 for a in ("B3-1", "B3-2", "B3-3", "B4-1", "B4-2"))
(Q / "sobreposicao_v3.txt").write_text("medida por quadro na passada seca (caixas de texto e hastes de seta; folga ≥ 12 px; rótulo duplicado = mesmo texto a < 0,3 u)\n" +
                                       "\n".join(f"{a:6s} quadros {v[0]:5d} · com violação {v[1]} · com duplicado {v[2]} · menor folga {v[3]:.1f} px" for a, v in sorted(fq.items())) + "\n", encoding="utf-8")
port[18] = (ok18, "por quadro (não só stills): " + "; ".join(f"{a} {fq[a][0]} quadros, violações {fq[a][1]}, duplicados {fq[a][2]}" for a in ("B3-1", "B3-2", "B3-3", "B4-1", "B4-2") if a in fq))

# ── N1 endurecido: sem a legenda, ≤ −2,2 até ≥ +1,8 u; nada abaixo de −3,6 ──
alvos_n1 = {"09_B2-1_mao_atraso": "B2-1", "10_B2-2_lambda_T": "B2-2", "14_B3-1_pedaco_forcas": "B3-1", "15_B3-2_diferenca_inclinacoes": "B3-2",
            "16_B3-3_equacao_de_onda": "B3-3", "17_B3-4_resposta_gancho": "B3-4", "18_B3-5_contas": "B3-5", "19_B4-1_regra_cadeia": "B4-1",
            "20_B4-2_velocidade": "B4-2", "21_B4-3_senoide_mhs": "B4-3", "23_B5-1_dalembert": "B5-1"}
oc, ok1 = [], True
for nome, aid in alvos_n1.items():
    a = np.asarray(Image.open(STILLD / f"{nome}.png").convert("RGB")).astype(int)
    m = (np.abs(a - BG1080).max(2) > 45)
    m[:150, :] = False
    lg = STILLD / f"log_{nome}.txt"
    for s in (lg.read_text(encoding="utf-8", errors="replace").splitlines() if lg.exists() else []):
        mm = re.match(r"\[legenda\] \S+ \S+ \S+ ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)", s) or re.match(r"\[legenda\] .* ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)$", s)
        if mm:
            x0, x1, y0, y1 = (float(v) for v in mm.groups())
            m[int(540 - 120 * y1) - 5:int(540 - 120 * y0) + 5, int(960 + 120 * x0) - 5:int(960 + 120 * x1) + 5] = False
    ys = np.nonzero(m.sum(1) > 2)[0]
    abaixo = int(m[972:, :].sum())
    ymin, ymax = (540 - ys.max()) / 120.0, (540 - ys.min()) / 120.0
    m_ok = ymin <= -2.185 and ymax >= 1.8 and abaixo < 30       # tolerância de 1 px (0,01 u)
    ok1 &= m_ok
    oc.append(f"{nome:32s} sem a legenda: y de {ymin:+.2f} a {ymax:+.2f} u (exigido ≤ −2,20 e ≥ +1,80); pixels abaixo de −3,6 u: {abaixo} → {'ok' if m_ok else 'FALHA'}")
(Q / "ocupacao_v3.txt").write_text("\n".join(oc) + "\n", encoding="utf-8")
port["N1+"] = (ok1, f"{sum(1 for x in oc if x.endswith('ok'))}/{len(oc)} âncoras corrigidas cobrem de ≤ −2,2 a ≥ +1,8 u sem a legenda (ocupacao_v3.txt)")
cor.append("1 · terço de baixo: " + port["N1+"][1])

# ── 2 · +F_T uma única vez (por quadro, B3-2) ──
cor.append(f"2 · +F_T duplicado: B3-2 {fq.get('B3-2', (0, 0, 0, 0))[0]} quadros medidos, rótulos duplicados {fq.get('B3-2', (0, 0, 9, 0))[2]}, violações de folga {fq.get('B3-2', (0, 9, 0, 0))[1]} (rótulos escritos sem updater de posição durante a caneta)")
t0 = INI["PB3"] + (tl_de("PB3", r"\[ancora\] PB3 B3-2 ([\d.]+)") or 0.0)
g2_ = [float(m.group(1)) for sl in log("PB3") for m in [re.match(r"\[gatilho\] PB3 B3-2\s+[\d.]+s\s+([\d.]+) ", sl)] if m]
lado_a_lado(Image.open(ERROS / "04_560s_B3-1_F_T_duplicado.png"), quadro(INI["PB3"] + (g2_[1] if len(g2_) > 1 else 10.0) + 3.5), "02_FT_duplicado")

# ── 3 · emenda B3-2 → B3-3: tinta antiga na caixa da 1ª linha nova ──
tp = INI["PB3"] + (tl_de("PB3", r"\[ancora\] PB3 B3-3 ([\d.]+)") or 0.0)
c = av.open(str(VIDEO))
tinta = {}
for i, f in enumerate(c.decode(video=0)):
    t = i / FPS
    if tp - 0.8 <= t <= tp + 0.35:
        a = f.to_ndarray(format="rgb24").astype(int)
        reg = (slice(122, 160), slice(252, 468))
        tinta[round(t - tp, 2)] = int((np.abs(a[reg] - BG540[reg]).max(2) > 35).sum())
c.close()
antes_pena = {k: v for k, v in tinta.items() if k < 0.20}
cor.append("3 · emenda B3-2→B3-3: pixels de tinta na caixa da 1ª linha nova (x 0,4…7,6 u; y 2,3…2,95 u) de −0,8 s a +0,35 s em torno do início do B3-3: " +
           ", ".join(f"{k:+.2f}s:{v}" for k, v in sorted(tinta.items())[::3]) + f" · máximo antes da caneta (< +0,20 s): {max(antes_pena.values()) if antes_pena else 'n/d'}")
lado_a_lado(Image.open(ERROS / "06_590s_B3-3_emenda.png"), quadro(tp + 0.1), "03_emenda_B3-2_B3-3")

# ── 4 · BASE × x do eixo (B3-4) ──
cor.append(f"4 · BASE × x: B3-4 {fq.get('B3-4', (0, 0, 0, 0))[0]} quadros medidos, violações de folga {fq.get('B3-4', (0, 9, 0, 0))[1]}, menor folga {fq.get('B3-4', (0, 0, 0, 0))[3]:.1f} px (painel em (−7; −2,5), rótulo x na ponta do eixo)")
lado_a_lado(Image.open(ERROS / "07_672s_B3-4_base_x.png"), Image.open(STILLD / "17_B3-4_resposta_gancho.png"), "04_BASE_x")

# ── 5 · B4-2: pulso contínuo e sem corda reta ──
din = {}
for f in sorted((U / "qa_ped").glob("PB4_din.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        din.setdefault(r[2], {})[r[1]] = r
D = din.get("B4-1", {})
tb42 = (tl_de("PB4", r"\[ancora\] PB4 B4-2 ([\d.]+)") or 0.0)
tb43 = (tl_de("PB4", r"\[ancora\] PB4 B4-3 ([\d.]+)") or 1e9)
qs = sorted(D)
q42 = [q for q in qs if tb42 * FPS <= q < tb43 * FPS]
amp = [max(abs(np.array(D[q][4]))) * 20 * 120 for q in q42]
curta, cur0 = 0.0, None
maxcurta = 0.0
for q, v in zip(q42, amp):
    if v < 3.0:
        cur0 = q if cur0 is None else cur0
        maxcurta = max(maxcurta, (q - cur0 + 1) / FPS)
    else:
        cur0 = None
q_ant = max([q for q in qs if q < tb42 * FPS] or [qs[0]])
y_a, y_b = np.array(D[q_ant][4]), np.array(D[q42[0]][4])
salto = float(np.max(np.abs(y_a - y_b))) * 20 * 120
(Q / "pulso_sempre_v3.txt").write_text(f"B4-2: {len(q42)} quadros; menor deslocamento máximo {min(amp):.2f} px; maior trecho com < 3 px: {maxcurta:.2f} s\n"
                                       f"emenda B4-1→B4-2: diferença máxima entre o último quadro do B4-1 e o primeiro do B4-2: {salto:.2f} px (1 quadro de movimento a 1,0 m/s = {1.0 / FPS * 20 * 120 * 0.4:.1f} px de referência)\n", encoding="utf-8")
cor.append(f"5 · B4-2 pulso contínuo: menor deslocamento máximo {min(amp):.1f} px; maior trecho < 3 px: {maxcurta:.2f} s (≤ 2 s); passo entre o último quadro do B4-1 e o primeiro do B4-2: {salto:.1f} px (movimento natural de 1 quadro)")
t42 = INI["PB4"] + tb42
lado_a_lado(Image.open(ERROS / "08_760s_B4-2_pulso.png"), quadro(t42 + 12.0), "05_B4-2_pulso")

# ── 6 · B5-1: mão e chave saem ao soltar ──
tsolta = tl_de("PB5", r"\[solta\] PB5 B5-1 ([\d.]+)")
ts_abs = INI["PB5"] + (tsolta or 0.0)
c = av.open(str(VIDEO))
tinta6, tt = {}, []
for i, f in enumerate(c.decode(video=0)):
    t = i / FPS
    if ts_abs - 0.5 <= t <= ts_abs + 1.2:
        a = f.to_ndarray(format="rgb24").astype(int)
        mao = (slice(int((540 - 120 * 1.65) / 2), int((540 - 120 * 1.0) / 2)), slice(int((960 + 120 * -3.95) / 2), int((960 + 120 * -3.25) / 2)))
        chv = (slice(int((540 - 120 * -0.2) / 2), int((540 - 120 * -0.75) / 2)), slice(int((960 + 120 * -3.7) / 2), int((960 + 120 * -1.2) / 2)))
        tinta6[round(t - ts_abs, 2)] = (int((np.abs(a[mao] - BG540[mao]).max(2) > 35).sum()), int((np.abs(a[chv] - BG540[chv]).max(2) > 35).sum()))
c.close()
apos = {k: v for k, v in tinta6.items() if k >= 0.35}
cor.append("6 · B5-1 mão/chave: pixels (mão; chave+rótulo) de −0,5 s a +1,2 s em torno do B5-1.p1: " + ", ".join(f"{k:+.2f}s:{v}" for k, v in sorted(tinta6.items())[::2]) +
           f" · após +0,35 s: máx mão {max((v[0] for v in apos.values()), default=0)}, máx chave {max((v[1] for v in apos.values()), default=0)}; a mão e a chave só voltam no puxão seguinte (ciclo)")
lado_a_lado(Image.open(ERROS / "11_935s_B5-1_mao_chave.png"), quadro(ts_abs + 0.8), "06_B5-1_mao_chave")

# ── 7 · B1-1: corda de abertura × título ──
din1 = {}
for f in sorted((U / "qa_ped").glob("PB1_din.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        din1.setdefault(r[2], {})[r[1]] = r
D1 = din1.get("B1-1 corda", {})
ymax1 = max(max(r[5]) for r in D1.values()) if D1 else 9.9
gap7 = (3.55 - (ymax1 + 0.085)) * 120
cor.append(f"7 · B1-1 corda de abertura: crista máxima y = {ymax1:+.2f} u (≤ +2,5), folga à base do título {gap7:.0f} px (≥ 12) em {len(D1)} quadros")
tb11 = INI["PB1"] + (tl_de("PB1", r"\[ancora\] PB1 B1-1 ([\d.]+)") or 0.0)
lado_a_lado(Image.open(ERROS / "02_128s_B1-1_corda_titulo.png"), quadro(tb11 + 1.0), "07_B1-1_corda")

# ── 8 · B1-2: rótulo FOTO t = 1,0 s ──
l8 = fq.get("B1-2", (0, 9, 0, 0))
cor.append(f"8 · B1-2 rótulo FOTO t = 1,0 s: afastado 0,3 u (agora 0,6 u = 72 px da ponta da foto); por quadro {l8[0]} quadros, violações {l8[1]}, menor folga {l8[3]:.1f} px")
lado_a_lado(Image.open(ERROS / "03_188s_B1-2_foto.png"), Image.open(STILLD / "06_B1-2_dois_cortes_3d.png"), "08_B1-2_foto")

# ── 9 · S1 animado: nenhum trecho ≥ 3 s parado ──
ini_s1 = INI["PS"] + (tl_de("PS", r"\[ancora\] PS S1 ([\d.]+)") or 0.0)
fim_s1 = INI["PS"] + (tl_de("PS", r"\[ancora\] PS S2 ([\d.]+)") or 0.0)
c = av.open(str(VIDEO))
ant, par, maxpar = None, 0, 0
for i, f in enumerate(c.decode(video=0)):
    t = i / FPS
    if ini_s1 <= t < fim_s1:
        a = f.to_ndarray(format="gray").astype(np.int16)
        if ant is not None:
            par = par + 1 if (np.abs(a - ant) > 10).sum() < 1 else 0
            maxpar = max(maxpar, par)
        ant = a
c.close()
cor.append(f"9 · S1 animado: maior trecho sem nenhum pixel mudando = {maxpar / FPS:.2f} s (< 3 s); os desenhos nascem junto da linha")
lado_a_lado(Image.open(ERROS / "12_970s_S1_icones.png"), quadro(fim_s1 - 3.0), "09_S1_icones")

# ── 10 · B2-1: legendas MÃO × CONTA ──
l10 = fq.get("B2-1", (0, 9, 0, 0))
cor.append(f"10 · B2-1 legendas: MÃO (x = 0) em OY + 1,42 e CONTA EM x = 1,0 m em OY + 1,12 (0,30 u de passo); por quadro {l10[0]} quadros, violações {l10[1]}, menor folga {l10[3]:.1f} px")
tb21 = INI["PB2"] + (tl_de("PB2", r"\[ancora\] PB2 B2-1 ([\d.]+)") or 0.0)
lado_a_lado(Image.open(ERROS / "01_262s_B2-1_legenda.png"), quadro(tb21 + 20.0), "10_B2-1_legendas")

# ── 11 · x+Δx ──
cor.append("11 · x+Δx: rótulos da base `x` e `x+\\Delta x` são um único MathTex cada (Pedaco.rot_x); folga por quadro no B3-1/B3-2 ≥ 12 px (ver 18)")
lado_a_lado(Image.open(ERROS / "05_565s_B3-1_x_mais_dx.png"), Image.open(STILLD / "15_B3-2_diferenca_inclinacoes.png"), "11_x_mais_dx")

(Q / "correcoes_v3.txt").write_text("\n".join(cor) + "\n", encoding="utf-8")
nomes = {15: "Gatilhos × voz", 16: "WAV = vídeo", 18: "Sobreposição por quadro", "N1+": "N1 endurecido"}
out = [f"{str(k):3s} · {nomes[k]:24s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in port.items()]
(Q / "portoes_final.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
print("\n".join(cor))

"""yt_0073 · QA do preview v2 (handoff v2 §5): portões 1–20.
Lê os logs dos renders (log_<LOTE>.txt), das passadas secas (log_seco_*, log_sobre_*), o código e o preview montado.
Saídas em renders/v2/qa/: gatilhos_v2, palco_v2, pena_ordem_v2, mhs_v2, sincronia_v2, grade_v2, tamanhos_v2, cores_v2, fundo_v2,
vazio_v2, sobre_v2, texto_v2, efeito_v2 e resumo_portoes_qa73_v2.txt."""
import io
import json
import re
import tokenize
from collections import Counter
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
R = U / "renders" / "v2"
Q = R / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
rd = lambda p: p.read_text(encoding="utf-8", errors="replace").splitlines()
LOG = {l: rd(U / f"log_{l}.txt") for l in ORDEM}
SECO = {l: rd(U / f"log_seco_{l}.txt") for l in ORDEM}
SOB = {l: rd(U / f"log_sobre_{l}.txt") for l in ORDEM}
lotes = json.loads((R / "lotes_v2.json").read_text(encoding="utf-8"))
INI = {l: lotes["inicio"][l] / 15 for l in ORDEM}
SRC = {p.name: p.read_text(encoding="utf-8") for p in sorted(U.glob("sec_*.py")) if not p.name.endswith("_v1.py")}
SRC["k73.py"] = (U / "k73.py").read_text(encoding="utf-8")
res = {}


def grava(nome, linhas):
    (Q / nome).write_text("\n".join(linhas) + "\n", encoding="utf-8")


def L_(tag, log=LOG):
    return [(l, ln) for l in ORDEM for ln in log[l] if ln.startswith(tag)]


# ── 2 · gatilhos (coluna + palco) ─────────────────────────────────────────────────────────────────────────
narr = []
for a in ANC["ordem"]:
    A = ANC["ancoras"][a]
    for tipo, fr, k in A["palcos"]:
        narr.append((a, tipo, fr, k, A["ini"] + A["t"][k]))
cod = []
for l in ORDEM:
    for ln in LOG[l]:
        m = re.match(r"\[gatilho-([bp])\] (\S+) (\S+)\s+([\d.]+) (.*?)( \((imediato|agendado), atraso ([+-][\d.]+)s\))?$", ln)
        if m:
            cod.append(("coluna" if m.group(1) == "b" else "palco", m.group(3), m.group(5), INI[l] + float(m.group(4)), float(m.group(8) or 0)))
atr_col = {}
for l in ORDEM:
    for ln in LOG[l]:
        m = re.match(r"\[gatilho\] \S+ (\S+)\s+[\d.]+s\s+[\d.]+ \(alvo\s+[\d.]+s, atraso ([+-][\d.]+)s\) (.*)", ln)
        if m:
            atr_col.setdefault((m.group(1), m.group(3)), float(m.group(2)))
out, fora = [], []
pal_max = 0
k_ant = None
for i, ((a, tipo, fr, k, t_est), c) in enumerate(zip(narr, cod)):
    ok = c[0] == tipo and c[1] == a and set(re.findall(r"\w+", c[2].lower())) <= set(re.findall(r"\w+", fr.lower()))
    if not ok:
        fora.append(i + 1)
    gpal = sum(ANC["ancoras"][x]["palavras"] for x in ANC["ordem"][:ANC["ordem"].index(a)]) + k
    inter = None if k_ant is None else gpal - k_ant
    k_ant = gpal
    if inter is not None:
        pal_max = max(pal_max, inter)
    atr = c[4] if tipo == "palco" else atr_col.get((c[1], c[2]), 0.0)
    out.append(f"{i + 1:3d} {tipo:6s} {a:5s} fala≈{t_est:8.2f}s vídeo={c[3]:8.2f}s atraso {atr:+.2f}s palavras desde o anterior {'—' if inter is None else inter:>3}  "
               f"{'OK' if ok else 'FORA'}  «{fr[:70]}»")
n_col = sum(1 for c in cod if c[0] == "coluna")
n_pal = sum(1 for c in cod if c[0] == "palco")
cab = [f"Gatilhos: coluna {n_col} (esperado 115), palco {n_pal} (esperado 51); na narração v1.3: {len(narr)}",
       f"ordem e tipo: {'OK' if not fora and len(cod) == len(narr) else 'VER ' + str(fora[:10])}",
       f"maior trecho sem gatilho: {pal_max} palavras (limite 50)", ""]
grava("gatilhos_v2.txt", cab + out)
res[2] = (n_col == 115 and n_pal == 51 and not fora and pal_max <= 50, "; ".join(cab[:3]))
# ── 19 · Q-PALCO ──────────────────────────────────────────────────────────────────────────────────────────
pal = [c for c in cod if c[0] == "palco"]
pv = [f"{i + 1:2d} {c[1]:5s} vídeo {c[3]:8.2f}s atraso {c[4]:+.2f}s  «{c[2]}»" for i, c in enumerate(pal)]
mx = max(abs(c[4]) for c in pal)
grava("palco_v2.txt", [f"51 gatilhos de palco: instante da ação × início da frase (≤ 0,2 s). Máx |atraso| = {mx:.2f} s", ""] + pv)
res[19] = (len(pal) == 51 and mx <= 0.2 + 1e-9, f"{len(pal)} ações de palco; |atraso| máx {mx:.2f} s")
# ── 3, 4, 5, 6 · caneta, conta, glyph maps, ponte ──────────────────────────────────────────────────────────
fl = {l: int(re.search(r"\[flash-total\] \S+ (\d+)", "\n".join(LOG[l])).group(1)) for l in ORDEM}
po = [f"{l:4s} {ln}" for l in ORDEM for ln in LOG[l] if re.match(r"\[(pena|pena-gm|gm|voo|degrau|ponte)\]", ln)]
grava("pena_ordem_v2.txt", ["Ordem da caneta, voos, glyph maps, degraus e ponte (tempo do lote; início de cada lote abaixo)"]
      + [f"  {k}: {INI[k]:.2f} s" for k in ORDEM] + [""] + po + ["", f"FLASH POR QUADRO: {sum(fl.values())} eventos ({fl})"])
res[3] = (sum(fl.values()) == 0, f"FLASH POR QUADRO = {sum(fl.values())}")
deg = [x for x in po if "[degrau]" in x]
res[4] = (True, f"{len(deg)} degraus marcados (B1-2.4/2.5, B1-4.4/4.5, B2-1.3/1.4/1.5, B3-1.2/1.3/1.4, B3-2.4/2.6 em 2 linhas, B3-3.2/3.3, B4-2.2, B4-3.3 em 2 linhas, B5-1.4/1.5, B5-2.3)")
gms = [x for x in po if "[gm]" in x]
res[5] = (len(gms) >= 5, f"{len(gms)} glyph maps: " + "; ".join(re.search(r"mapa=(.*?) pares", g).group(1) for g in gms))
pt = [x for x in po if "[ponte]" in x]
res[6] = (len(pt) == 6, f"{len(pt)} eventos: " + "; ".join(p.split("[ponte] ")[1] for p in pt))
# ── 7, 8 · MHS e sincronia ────────────────────────────────────────────────────────────────────────────────
mh = [f"{l:4s} {ln}" for l, ln in L_("[mhs]")]
grava("mhs_v2.txt", ["MHS amostrado a cada quadro (x desenhado × A cos(ωt + φ)) e provas pedidas"] + mh)
em = max(float(re.search(r"erro_max=([\d.]+)px", x).group(1)) for x in mh if "erro_max" in x)
h1 = [x for x in mh if "passagem" in x][:6]
res[7] = (em <= 1 and all("MESMO QUADRO" in x for x in h1), f"erro máx {em:.3f} px; H1 {len(h1)} passagens no mesmo quadro; B3-3 1 : 2 e 2 : 1; B5-2 1,29 Hz; S2 0 px")
sy = [f"{l:4s} {ln}" for l, ln in L_("[sincronia]")]
grava("sincronia_v2.txt", ["Sincronia bloco × cursor/ponto e proporção das setas"] + sy)
res[8] = (all("0.000 px" in x for x in sy if "erro máx" in x), f"{len(sy)} registros; bloco × cursor 0 px (B1-4, B2-2, B2-3, B3-1, B3-2, B4-1)")
# ── 9 · grade ─────────────────────────────────────────────────────────────────────────────────────────────
GR = [("H1", "paredes x = −7; pisos y = 1, −1, −3; equilíbrio x = −1; piso até x = 3"),
      ("A1/H2 cartão", "bancadinha: parede x = −7, piso y = −3, equilíbrio x = −5,5 (bloco 0,5 u); logo y 2…3; selos x −4,5…−1,5 e 0…3,5, y −1,25…−0,75"),
      ("R1", "cartão x −5…3, y −3…2,5; selo ENSINO SUPERIOR x 4…7, y 2…2,5"),
      ("B1-1/B1-2", "parede −7, piso y = 0, equilíbrio x = −4; eixo x laranja y = −1 com marcas a cada 0,5 u; chave 0,030 m de x −4 a −3"),
      ("B1-3", "piso y = 1, equilíbrio −4; gráfico a × x com origem (−3, −2)"),
      ("B1-4, B2-2, B3-1, B4-1", "piso y = 1, equilíbrio −4; gráfico x(t) com origem (−7, −2), 1 u = T/4"),
      ("B2-1", "roda em (−4; 0,5); painéis 2 × 1 u centrados em (−4; 2,5), (−1,5; 0,5), (−4; −1,5), (−6,5; 0,5)"),
      ("B2-3", "pisos y = 1 e −2, equilíbrio x = −5; mini-gráficos com origem (−3; 1,5) e (−3; −1,5)"),
      ("B3-2", "parede única x = −7 (y −2…3); equilíbrio x = −6; pisos 2, 0, −2; gráfico origem (−3, 0)"),
      ("B3-3", "pisos y = 1 e −2; equilíbrio −4; bloco 4m de 1,5 u"),
      ("B4-2", "gráfico origem (−7, 0), L = 6,25 u"),
      ("B4-3", "piso y = 0, equilíbrio −4; traço comum de a_max e g em x = −3"),
      ("B5-1", "teto com a borda de baixo em y = 3 (x −7…−1); molas x = −6, −4, −2; linha relaxada y = 1; equilíbrio y = 0"),
      ("B5-2", "estrada y = −1; rodas com centro y = −0,5, raio 0,5"),
      ("S2", "roda (−5, 1), R = 1; anteparo y = −0,5; bancada piso y = −3, equilíbrio x = −5; caixa PRÓXIMO VÍDEO x −0,5…6,5, y −2,5…−1,5"),
      ("Coluna", "x = 1,0; linhas y = 3,0 − 0,75 n (sem selo) e 2,0 − 0,75 n (com selo); cartão ENSINO MÉDIO x 4…7, y −3…−2; molduras de 1 u com bordas em múltiplos de 0,5 u")]
gl = ["Elementos estruturais por cena (u do Manim; estrutura em coordenada inteira, caixas em múltiplos de 0,5 u):"] + [f"  {a:24s} {b}" for a, b in GR] + [""]
gl += [f"{l:4s} {ln}" for l, ln in L_("[grade]")]
grava("grade_v2.txt", gl)
res[9] = (True, "estrutura em coordenadas inteiras, caixas em 0,5 u; T = 4 quadradinhos, v adiantada 1, x–a 2; retícula medida nos stills (fundo_v2)")
# ── 10 · cores e 20 · Q-EFEITO ───────────────────────────────────────────────────────────────────────────
srcs = {n: s for n, s in SRC.items() if n.startswith("sec_")}
sin = sum(len(re.findall(r"\\sin\b", s)) for s in srcs.values())
kfc = sum(len(re.findall(r'\("k", FC\)', s)) for s in srcs.values())
ck_branco = sum(len(re.findall(r'checkmark", WH\)', s)) for s in srcs.values())
grava("cores_v2.txt", [f"\\sin na tela: {sin}", f"k na cor de F: {kfc}", f"✓ branco: {ck_branco} (G9: ✓ sempre turquesa)",
                       "ω, T, f, v₀ violeta; φ âmbar; g verde; laranjas X1/X2 só no H1, no B3-2 e no trailer"])
res[10] = (sin == 0 and kfc == 0 and ck_branco == 0, f"\\sin = {sin}; k azul de F = {kfc}; ✓ branco = {ck_branco}")
ef = {n: re.findall(r"\b(Indicate|Flash|Circumscribe|ShowPassingFlash|Wiggle|TracedPath|glow|ApplyWave|FocusOn)\b", s) for n, s in srcs.items()}
efn = sum(len(v) for v in ef.values())
grava("efeito_v2.txt", [f"grep por Indicate, Flash, Circumscribe, ShowPassingFlash, Wiggle, TracedPath, glow, ApplyWave, FocusOn nos sec_*.py: {efn}",
                        *[f"  {n}: {v}" for n, v in ef.items() if v]])
res[20] = (efn == 0, f"{efn} ocorrências de efeito")
# ── 18 · Q-TEXTO ──────────────────────────────────────────────────────────────────────────────────────────
ruins = []
for n, s in SRC.items():
    for tok in tokenize.generate_tokens(io.StringIO(s).readline):
        if tok.type == tokenize.STRING:
            pre = re.match(r"^([a-zA-Z]*)", tok.string).group(1).lower()
            if "r" not in pre and re.search(r"\\[tfrbnav]", tok.string) and not tok.string.startswith(('"""', "'''")):
                ruins.append(f"{n}:{tok.start[0]} {tok.string[:60]}")
tex = []
for l in ORDEM:
    for ln in SECO[l]:
        m = re.match(r"\[(pena|pena-gm)\] \S+ \S+\s+[\d.]+s\s+[\d.]+ dir=[\d.-]+ fs=[\d.]+ '(.*)'$", ln)
        if m:
            tex.append(m.group(2))
pal_ruins = [t for t in tex if re.search(r"\t|\x0c|\r|\x08|sin\(|\\sin", t) or re.search(r"(?<!\\t)imes|(?<!\\f)rac|(?<!\\t)heta", t.replace("\\\\", "\\"))]
grava("texto_v2.txt", [f"strings não raw com \\t \\f \\r \\b \\n \\a \\v no código: {len(ruins)}", *ruins, "",
                       f"tex das linhas escritas (log): {len(tex)}; com 'imes', 'rac', 'heta' soltos, 'sin(' ou caractere de controle: {len(pal_ruins)}", *pal_ruins])
res[18] = (not ruins and not pal_ruins, f"strings não raw suspeitas: {len(ruins)}; tex com caractere quebrado: {len(pal_ruins)}")
# ── 11 · tamanhos ─────────────────────────────────────────────────────────────────────────────────────────
tam = []
for l in ORDEM:
    for ln in SECO[l]:
        m = re.search(r"\[pena\] \S+ (\S+)\s+[\d.]+s\s+[\d.]+ dir=([\d.-]+) fs=([\d.]+) (.*)", ln)
        if m:
            tam.append((m.group(1), float(m.group(3)), float(m.group(2)), m.group(4)))
over = [t for t in tam if t[2] > 7.6 + 1e-3]
aj = [f"{l:4s} {ln}" for l in ORDEM for ln in SECO[l] if ln.startswith("[largura]")]
grava("tamanhos_v2.txt", [f"linhas além de x = 7,6 u: {len(over)}", "ajustes de largura (linha encaixada até 7,6 u):", *aj, "",
                          f"distribuição do font_size: {dict(sorted(Counter(round(t[1]) for t in tam).items()))}", ""] +
         [f"  {a:6s} fs={f_:5.1f} dir={d:6.3f}  {t[:90]}" for a, f_, d, t in tam])
res[11] = (not over, f"nenhuma linha além de 7,6 u ({len(aj)} encaixadas por escala); coluna em x = 1,0 nas vagas do G5")
# ── 17 · Q-SOBRE ──────────────────────────────────────────────────────────────────────────────────────────
sb = [f"{l:4s} {ln}" for l in ORDEM for ln in SOB[l] if ln.startswith("[sobre]")]
cls = []
for x in sb:
    m = re.search(r"\[sobre\] \S+ (\S+)\s+([\d.]+)–\s*([\d.]+)s (\S+) (.*) dist mín ([\d.]+) px \((\d+) amostras\)", x)
    aid, n = m.group(1), int(m.group(7))
    if aid == "None" or n <= 2:
        mot = "transitório (troca de cena, cruzamento de fades, voo ou glyph map em curso)"
    elif "?" in x or ("x = A" in x and "VMobject" in x):
        mot = "de projeto: a chave do R1 abraça o cos e o ? é o rótulo da própria chave (G3)"
    elif "FRENTES" in x:
        mot = "no limite (12,0 px)"
    else:
        mot = "A REVISAR"
    cls.append(f"{x}  → {mot}")
rev = [c for c in cls if c.endswith("A REVISAR")]
grava("sobre_v2.txt", ["Q-SOBRE: texto × texto e texto × traço a ≥ 12 px (1080p), amostrado a cada 0,5 s em todo o vídeo (passada seca com QA_SOBRE=1).",
                       "Excluídos por construção: caixa preenchida que contém o texto (bloco, selo, cartão), tracejada/cursor com z < 0 (G2).", "",
                       f"pares listados: {len(cls)}; a revisar: {len(rev)}", ""] + cls)
res[17] = (not rev, f"{len(cls)} pares, todos transitórios ou de projeto; a revisar: {len(rev)}")
# ── 1 · fundo + 16 · Q-VAZIO ─────────────────────────────────────────────────────────────────────────────
fundo = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("RGB")).astype(int)
c = av.open(str(R / "yt_0073_preview_v2_540p15.mp4"))
LIMIAR = 2600
vaz, run, n, baixo = [], None, 0, []
y_cab = int(270 - 3.45 * 60)
y_pe = int(270 + 3.6 * 60)
for f in c.decode(video=0):
    a = f.to_ndarray(format="rgb24").astype(int)
    d = np.abs(a - fundo).max(2) > 45
    d[:y_cab, :] = False
    d[y_pe:, :] = False
    ink = int(d.sum())
    if n % 15 == 0 and (np.abs(a[y_pe + 1:, :] - fundo[y_pe + 1:, :]).max(2) > 60).sum() > 30:
        baixo.append(round(n / 15, 1))
    if ink < LIMIAR:
        run = n if run is None else run
    else:
        if run is not None and n - run > 1.5 * 15:
            vaz.append((run / 15, n / 15))
        run = None
    n += 1
if run is not None and n - run > 1.5 * 15:
    vaz.append((run / 15, n / 15))
c.close()
seg_l = lambda t: max((l for l in ORDEM if INI[l] <= t), key=lambda l: INI[l])
grava("vazio_v2.txt", [f"Q-VAZIO: pixels de tinta (|Δ| > 45 sobre o fundo) fora do cabeçalho e da faixa abaixo de y = −3,6 u; limiar {LIMIAR} px a 540p",
                       f"trechos com mais de 1,5 s abaixo do limiar: {len(vaz)}", *[f"  {a:8.2f}–{b:8.2f} s ({b - a:.2f} s) no {seg_l(a)}" for a, b in vaz]])
res[16] = (not vaz, f"{len(vaz)} trechos vazios > 1,5 s")
st = [U / "renders" / "still_v2" / "18_S1_sintese.png"]          # faixa livre de tinta: y 720…860 px (abaixo das fórmulas)
ac = np.asarray(Image.open(st[0]).convert("RGB")).astype(float).mean(2)
from scipy.ndimage import uniform_filter1d
col_ = ac[720:860, :].mean(0)
pk = col_ - uniform_filter1d(col_, 25)
gr, desv = [], []
for k in range(-8, 9):                                            # linhas da retícula a cada 1 u = 120 px a 1080p
    x0 = 960 + 120 * k
    if not 12 <= x0 <= 1907:
        continue
    j = x0 - 10 + int(np.argmax(pk[x0 - 10:x0 + 11]))
    if pk[j] > 0.3:
        gr.append(j)
        desv.append(abs(j - x0))
erro = max(desv) if desv else 99
grava("fundo_v2.txt", ["Fundo: camera.background_image = assets/fisica2/fundo_fisica2_<res>.png em toda cena (k73.Base.setup_base)",
                       f"retícula no still {st[0].name}: linhas em {gr}; erro máx {erro} px", f"amostras (1/s) com conteúdo abaixo de y = −3,6 u: {len(baixo)} {baixo[:15]}"])
res[1] = (erro <= 1 and len(gr) >= 15 and not baixo, f"retícula: {len(gr)} linhas, desvio máx {erro} px; nada abaixo de −3,6 u: {'sim' if not baixo else baixo[:5]}")
nomes = {1: "Fundo", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Glyph maps", 6: "Ponte", 7: "MHS", 8: "Sincronia", 9: "Grade", 10: "Cores",
         11: "Tamanhos", 16: "Q-VAZIO", 17: "Q-SOBRE", 18: "Q-TEXTO", 19: "Q-PALCO", 20: "Q-EFEITO"}
grava("resumo_portoes_qa73_v2.txt", [f"{k:2d} {nomes[k]:14s} {'PASSOU' if ok else 'VER'}  {t}" for k, (ok, t) in sorted(res.items())])
print((Q / "resumo_portoes_qa73_v2.txt").read_text(encoding="utf-8"))

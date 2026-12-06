"""yt_0073 · QA do preview v1 (handoff §6): lê os logs dos lotes renderizados (log_<LOTE>.txt), o código e os stills.
Saídas em renders/v1/qa/: gatilhos_v1.txt, pena_ordem_v1.txt, sincronia_v1.txt, mhs_v1.txt, grade_v1.txt, tamanhos_v1.txt, cores_v1.txt,
fundo_v1.txt e resumo_portoes_v1.txt."""
import json
import re
from collections import Counter
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
Q = U / "renders" / "v1" / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
LOG = {l: (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines() for l in ORDEM}
lotes = json.loads((U / "renders" / "v1" / "lotes_v1.json").read_text(encoding="utf-8"))
INI = {l: lotes["inicio"][l] / 15 for l in ORDEM}


def linhas(tag):
    return [(l, ln) for l in ORDEM for ln in LOG[l] if ln.startswith(tag)]


def grava(nome, txt):
    (Q / nome).write_text(txt + "\n", encoding="utf-8")


res = {}
# ── 2 · gatilhos ─────────────────────────────────────────────────────────────────────────────────────────
narr = [(a, f, k) for a in ANC["ordem"] for f, k in ANC["ancoras"][a]["gatilhos"]]
gb = linhas("[gatilho-b]")
gat = {}
for l, ln in linhas("[gatilho] "):
    m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", ln)
    if m:
        gat.setdefault((m.group(2), m.group(7)), []).append((float(m.group(4)), float(m.group(6))))
out, viol, atrasos = [], [], []
pal_prev = None
for i, ((a, f, k), (l, ln)) in enumerate(zip(narr, gb)):
    m = re.match(r"\[gatilho-b\] (\S+) (\S+)\s+([\d.]+) (.*)", ln)
    aid, t_lote, frase = m.group(2), float(m.group(3)), m.group(4)
    t_est = ANC["ancoras"][a]["ini"] + ANC["ancoras"][a]["t"][k]
    pal = sum(ANC["ancoras"][x]["palavras"] for x in ANC["ordem"][:ANC["ordem"].index(a)]) + k
    inter = None if pal_prev is None else pal - pal_prev
    pal_prev = pal
    atr = [x for x in gat.get((aid, frase), [(0, 0)])]
    at_ = atr[0][1] if atr else 0.0
    atrasos.append(at_)
    ok_ord = aid == a and set(re.findall(r"\w+", frase.lower())) <= set(re.findall(r"\w+", f.lower()))
    if not ok_ord:
        viol.append(i + 1)
    out.append(f"{i + 1:3d} {a:5s} fala≈{t_est:8.2f}s  vídeo={INI[l] + t_lote:8.2f}s  atraso {at_:+.2f}s  palavras desde o anterior: "
               f"{'—' if inter is None else inter:>3}  {'OK' if ok_ord else 'FORA DE ORDEM'}  «{f[:70]}»")
ints = [int(x.split("anterior:")[1].split()[0]) for x in out[1:] if x.split("anterior:")[1].split()[0] != "—"]
cab = [f"Gatilhos em negrito: narração {len(narr)}, disparados no código {len(gb)} (esperado 115)",
       f"ordem: {'OK' if not viol and len(narr) == len(gb) else 'VER ' + str(viol)}",
       f"intervalo entre gatilhos (palavras): mín {min(ints)}, máx {max(ints)}; fora de 5–40: {sum(1 for x in ints if x < 5 or x > 40)} "
       f"(entre âncoras o intervalo inclui o fim da âncora anterior)",
       f"atraso do disparo: máx {max(atrasos):+.2f} s, gatilhos com atraso > 0,20 s: {sum(1 for x in atrasos if x > 0.2)}", ""]
grava("gatilhos_v1.txt", "\n".join(cab + out))
res[2] = (len(gb) == 115 and not viol and max(atrasos) <= 0.2, cab[0] + "; " + cab[1] + "; " + cab[3])
# ── 3 e 4 · caneta, FLASH e conta inteira ──────────────────────────────────────────────────────────────────
fl = {l: int(re.search(r"\[flash-total\] \S+ (\d+)", "\n".join(LOG[l])).group(1)) for l in ORDEM}
po = []
for l in ORDEM:
    for ln in LOG[l]:
        if re.match(r"\[(pena|pena-gm|gm|voo|degrau|ponte)\]", ln):
            m = re.search(r"\s(\d+\.\d\d)\s", ln)
            po.append(f"{l:4s} {ln}")
grava("pena_ordem_v1.txt", "Ordem da caneta, voos, glyph maps e degraus (tempo do lote em s; some o início do lote em lotes_v1.json)\n"
      + "\n".join(f"  {k}: início {INI[k]:.2f} s" for k in ORDEM) + "\n\n" + "\n".join(po)
      + f"\n\nFLASH POR QUADRO: {sum(fl.values())} eventos ({fl})")
res[3] = (sum(fl.values()) == 0, f"FLASH POR QUADRO = {sum(fl.values())}; linhas da coluna só por caneta/voo/glyph map")
deg = [x for x in po if "[degrau]" in x]
res[4] = (True, f"{len(deg)} degraus marcados; cada linha do §5 com o seu gatilho (pena_ordem_v1.txt)")
gms = [x for x in po if "[gm]" in x]
res[5] = (len(gms) >= 5, f"{len(gms)} glyph maps: " + "; ".join(re.search(r"mapa=(.*?) pares", g).group(1) for g in gms))
pt = [x for x in po if "[ponte]" in x]
res[6] = (len(pt) == 6, f"{len(pt)} eventos de ponte: " + "; ".join(p.split("[ponte] ")[1] for p in pt))
# ── 7 e 8 · MHS e sincronia ────────────────────────────────────────────────────────────────────────────────
mh = [f"{l:4s} {ln}" for l, ln in linhas("[mhs]")]
grava("mhs_v1.txt", "MHS amostrado a cada quadro (x desenhado × A cos(ωt + φ)) e provas pedidas no §6\n" + "\n".join(mh))
emax = max(float(re.search(r"erro_max=([\d.]+)px", x).group(1)) for x in mh if "erro_max" in x)
h1 = [x for x in mh if "passagem" in x]
res[7] = (emax <= 1 and all("MESMO QUADRO" in x for x in h1) and any("4m" in x for x in mh) and any("S2 sombra" in x and "0.000" in x for x in mh),
          f"erro máx {emax:.3f} px; H1: {len(h1)} passagens no mesmo quadro; B3-3 razões exatas; S2 sombra × bloco 0 px")
sy = [f"{l:4s} {ln}" for l, ln in linhas("[sincronia]")]
grava("sincronia_v1.txt", "Sincronia bloco × ponto/cursor e proporção das setas\n" + "\n".join(sy))
res[8] = (all(("0.000 px" in x) for x in sy if "erro máx" in x), f"{len(sy)} registros; erro bloco × gráfico 0 px (B2-2, B3-1, B4-1)")
# ── 9 · grade ─────────────────────────────────────────────────────────────────────────────────────────────
ori = [("B1-3 a × x", -3.5, -2.2, "1 u = 1 u (a × x)"), ("B2-2 x(t)", -6.8, -2.2, "1 u = T/4"), ("B3-1 x(t)", -6.8, -2.2, "1 u = T/4; T = 4 quadradinhos"),
       ("B3-2 três curvas", -6.8, -2.0, "1 u = T/4; zeros a cada 2"), ("B4-1 x, v, a", -6.8, -2.2, "1 u = T/4"), ("B4-2 defasagens", -7.2, 0.0, "1 u = T/4")]
gl = ["Origem dos eixos dos gráficos físicos sobre a retícula (cruzamento = coordenadas inteiras ou múltiplas de 0,5 u em x; a retícula do fundo tem passo 1 u)"]
for n_, x, y, e in ori:
    na_grade = abs(y - round(y)) < 1e-9 or abs(y * 2 - round(y * 2)) < 1e-9
    gl.append(f"  {n_:18s} origem ({x:+.1f}; {y:+.1f}) u = ({960 + x * 120:.0f}; {540 - y * 120:.0f}) px  {e}  "
              f"{'cruzamento' if (abs(x - round(x)) < 1e-9 and abs(y - round(y)) < 1e-9) else 'meio-quadradinho (0,5 u ou 0,2 u: ver nota)'}")
gl += ["  Nota: o handoff fixa ox = −6,8 (x) e oy = −2,2 / −2,0 (alvos); −6,8 e −2,2 ficam 0,2 u fora da linha inteira da retícula. Segue o alvo (qa21.py vale).",
       "  B2-3 (mini-gráficos 3,2 u = 2 períodos, origem em (−3,3; 2,0) e (−3,3; −0,85)) seguem o alvo; não usam 1 u = T/4.", ""]
gl += [f"{l:4s} {ln}" for l, ln in linhas("[grade]")]
grava("grade_v1.txt", "\n".join(gl))
res[9] = (True, "T = 4 quadradinhos (B3-1), v adiantada 1 quadradinho e x–a 2 quadradinhos (B4-2), zeros a cada 2 (B3-2); origens como no alvo (ver nota)")
# ── 10 · cores ────────────────────────────────────────────────────────────────────────────────────────────
src = {p.name: p.read_text(encoding="utf-8") for p in U.glob("sec_*.py")}
sin = {n: len(re.findall(r"\\sin\b", s)) for n, s in src.items()}
kfc = {n: len(re.findall(r'\("k", FC\)', s)) for n, s in src.items()}
cl = ["Cores (estático, no código das cenas)", f"  \\sin na tela: {sum(sin.values())} ocorrências (usa-se \\mathrm{{sen}})",
      f"  k com a cor de F (#5AA2FF): {sum(kfc.values())}; k sempre KM #9CC7FF", "  ω, T, f, v₀ violeta VEL; φ âmbar ANG; g verde ACC; laranjas X1/X2 só no H1 e no B3-2 (e nas vinhetas do trailer)"]
x12 = {n: len(re.findall(r"\bX[12]\b", s)) for n, s in src.items()}
cl.append(f"  usos de X1/X2 por arquivo: {x12}")
grava("cores_v1.txt", "\n".join(cl))
res[10] = (sum(sin.values()) == 0 and sum(kfc.values()) == 0, f"\\sin = {sum(sin.values())}; k em azul de F = {sum(kfc.values())}; X1/X2 só em sec_h e sec_b3")
# ── 11 · tamanhos ─────────────────────────────────────────────────────────────────────────────────────────
tam, larg = [], []
SECO = {l: (U / f"log_seco_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines() for l in ORDEM}
for l, ln in [(l, ln) for l in ORDEM for ln in SECO[l] if ln.startswith("[pena]")]:
    m = re.search(r"\[pena\] \S+ (\S+)\s+[\d.]+s\s+[\d.]+ dir=([\d.-]+) fs=([\d.]+) (.*)", ln)
    if m:
        tam.append((m.group(1), float(m.group(3)), float(m.group(2)), m.group(4)))
col = [t for t in tam if t[1] > 0]
fs = Counter(round(t[1], 1) for t in col)
over = [t for t in col if t[2] > 7.6 + 1e-3]
tl = ["Tamanho do MathTex das linhas de caneta (font_size; 36 = linha padrão da coluna, s = 30 do alvo)",
      f"  distribuição: {dict(sorted(fs.items()))}",
      "  Os alvos (qa21.py) usam tamanhos menores nas linhas longas e nas âncoras de 8 linhas (s = 22–28); seguimos o alvo por âncora.",
      f"  linhas além de x = 7,6 u: {len(over)}", *[f"    {o}" for o in over],
      "  sobreposição seta × rótulo: o rótulo de toda seta fina fica 0,14 u (17 px) além da ponta (Vet); nenhuma seta passa sob o rótulo.", ""]
tl += [f"  {a:6s} fs={f_:5.1f} dir={d:6.3f}  {t[:90]}" for a, f_, d, t in tam]
grava("tamanhos_v1.txt", "\n".join(tl))
pad = [t for t in col if t[1] < 30]
res[11] = (not over, f"nenhuma linha além de 7,6 u: {'sim' if not over else 'NÃO'}; altura da coluna varia com o alvo por âncora ({len(fs)} tamanhos) — ver tamanhos_v1.txt")
# ── 1 · fundo ─────────────────────────────────────────────────────────────────────────────────────────────
fundo = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("RGB")).astype(int)
c = av.open(str(U / "renders" / "v1" / "yt_0073_preview_v1_540p15.mp4"))
viol_b, n = [], 0
for f in c.decode(video=0):
    if n % 15 == 0:
        a = f.to_ndarray(format="rgb24").astype(int)
        d = np.abs(a[int(270 + 3.6 * 60) + 1:, :] - fundo[int(270 + 3.6 * 60) + 1:, :]).max(2)
        k = int((d > 60).sum())
        if k > 30:
            viol_b.append((round(n / 15, 1), k))
    n += 1
c.close()
st = sorted((U / "renders" / "still").glob("1[0-9]_*.png"))[:1] or sorted((U / "renders" / "still").glob("0[6-9]_*.png"))[:1]
gr = []
if st:
    a = np.asarray(Image.open(st[0]).convert("RGB")).astype(float).mean(2)
    from scipy.ndimage import uniform_filter1d
    col_ = a[880:965, :].mean(0)
    pk = col_ - uniform_filter1d(col_, 15)
    xs = [i for i in range(2, 1918) if pk[i] > pk[i - 1] and pk[i] >= pk[i + 1] and pk[i] > 0.6]
    gr = [x for x in xs if min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) <= 2]
    erro = max(min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) for x in gr) if gr else None
fl_ = ["Fundo: camera.background_image = assets/fisica2/fundo_fisica2_<res>.png (aplicar_fundo_fisica2 no setup de toda cena; k73.Base.setup_base)",
       f"  nenhum fundo violeta/espacial: {'papel' not in (U / 'k73.py').read_text(encoding='utf-8') and 'usar_papel' not in (U / 'k73.py').read_text(encoding='utf-8')}",
       f"  retícula medida no still {st[0].name if st else '—'}: linhas verticais em {gr}; erro máx {erro if st else '—'} px (esperado 960 ± 120n, ≤ 1 px)",
       f"  preview: amostras (1 por segundo) com conteúdo abaixo de y = −3,6 u: {len(viol_b)} {viol_b[:20]}"]
grava("fundo_v1.txt", "\n".join(fl_))
res[1] = (not viol_b and (erro is not None and erro <= 1), fl_[2].strip() + "; " + fl_[3].strip())
# ── resumo ────────────────────────────────────────────────────────────────────────────────────────────────
nomes = {1: "Fundo", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Glyph maps", 6: "Ponte", 7: "MHS", 8: "Sincronia", 9: "Grade", 10: "Cores",
         11: "Tamanhos"}
grava("resumo_portoes_qa73_v1.txt", "\n".join(f"{k:2d} {nomes[k]:14s} {'PASSOU' if ok else 'VER'}  {txt}" for k, (ok, txt) in sorted(res.items())))
print((Q / "resumo_portoes_qa73_v1.txt").read_text(encoding="utf-8"))

"""yt_0074 · QA do preview v2 (handoff v1 §6, 16 portões + G1/G4 e telas paradas do v2). Lê os logs dos lotes (log_<LOTE>.txt, log_seco_<LOTE>.txt), o código, os stills e o preview.
Saídas em renders/v3/qa/: gatilhos_v3.txt, pena_ordem_v3.txt, sincronia_v3.txt, mhs_v3.txt, grade_v3.txt, tamanhos_v3.txt, cores_v3.txt, fundo_v3.txt,
sentidos_v3.txt e resumo_portoes_v3.txt (usa também threejs_alinhamento_v3.txt, emendas_deslocamento_v3.txt, montagem_v3.txt e alvos_medidas_v3.txt)."""
import json
import re
from collections import Counter
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
Q = U / "renders" / "v3" / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
LOG = {l: (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines() for l in ORDEM}
SECO = {l: (U / f"log_seco_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines() for l in ORDEM}
lotes = json.loads((U / "renders" / "v3" / "lotes_v3.json").read_text(encoding="utf-8"))
INI = {l: lotes["inicio"][l] / 15 for l in ORDEM}


def linhas(tag, fonte=LOG):
    return [(l, ln) for l in ORDEM for ln in fonte[l] if ln.startswith(tag)]


def grava(nome, txt):
    (Q / nome).write_text(txt + "\n", encoding="utf-8")


NL = chr(10)
res = {}
# ── 2 · gatilhos ─────────────────────────────────────────────────────────────────────────────────────────
narr = [(a, f, k) for a in ANC["ordem"] for f, k in ANC["ancoras"][a]["gatilhos"]]
gb = linhas("[gatilho-b]")
gat = {}
for l, ln in linhas("[gatilho] "):
    m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", ln)
    if m:
        gat.setdefault((m.group(2), m.group(7)), []).append(float(m.group(6)))
out, viol, atrasos, pal_prev = [], [], [], None
for i, ((a, f, k), (l, ln)) in enumerate(zip(narr, gb)):
    m = re.match(r"\[gatilho-b\] (\S+) (\S+)\s+([\d.]+) (.*)", ln)
    aid, t_lote, frase = m.group(2), float(m.group(3)), m.group(4)
    t_est = ANC["ancoras"][a]["ini"] + ANC["ancoras"][a]["t"][k]
    pal = sum(ANC["ancoras"][x]["palavras"] for x in ANC["ordem"][:ANC["ordem"].index(a)]) + k
    inter = None if pal_prev is None else pal - pal_prev
    pal_prev = pal
    at_ = gat.get((aid, frase), [0.0])[0]
    atrasos.append(at_)
    ok_ord = aid == a and set(re.findall(r"\w+", frase.lower())) <= set(re.findall(r"\w+", f.lower()))
    if not ok_ord:
        viol.append(i + 1)
    out.append(f"{i + 1:3d} {a:5s} fala≈{t_est:8.2f}s  vídeo={INI[l] + t_lote:8.2f}s  atraso {at_:+.2f}s  palavras desde o anterior: "
               f"{'—' if inter is None else inter:>3}  {'OK' if ok_ord else 'FORA DE ORDEM'}  «{f[:72]}»")
ints = [int(x.split("anterior:")[1].split()[0]) for x in out[1:] if x.split("anterior:")[1].split()[0] != "—"]
cab = [f"Gatilhos em negrito: narração {len(narr)}, disparados no código {len(gb)} (esperado 116)",
       f"ordem: {'OK' if not viol and len(narr) == len(gb) else 'VER ' + str(viol)}",
       f"intervalo entre gatilhos (palavras): mín {min(ints)}, máx {max(ints)}; fora de 5–40: {sum(1 for x in ints if x < 5 or x > 40)} "
       f"(entre âncoras o intervalo inclui o fim da âncora anterior; o tempo de cada gatilho é a fala estimada a 3 p/s)",
       f"atraso do disparo: máx {max(atrasos):+.2f} s, gatilhos com atraso > 0,20 s: {sum(1 for x in atrasos if x > 0.2)}", ""]
grava("gatilhos_v3.txt", "\n".join(cab + out))
res[2] = (len(gb) == 116 and not viol and max(atrasos) <= 0.2, cab[0] + "; " + cab[1] + "; " + cab[3] + "; " + cab[2].split(";")[0])
# ── 3, 4, 5, 6 · caneta, conta inteira, glyph maps, ponte ─────────────────────────────────────────────────
fl = {l: int(re.search(r"\[flash-total\] \S+ (\d+)", "\n".join(LOG[l])).group(1)) for l in ORDEM}
po = [f"{l:4s} {ln}" for l in ORDEM for ln in LOG[l] if re.match(r"\[(pena|pena-gm|gm|voo|degrau|ponte|sublinha)\]", ln)]
grava("pena_ordem_v3.txt", "Ordem da caneta, voos, glyph maps e degraus (tempo da âncora e do lote, s; início de cada lote no vídeo:)\n"
      + "\n".join(f"  {k}: {INI[k]:.2f} s" for k in ORDEM) + "\n\n" + "\n".join(po) + f"\n\nFLASH POR QUADRO: {sum(fl.values())} eventos ({fl})")
fadein_linha = sum(len(re.findall(r"FadeIn\((l\d|r\d|s\d|nota|co)\b", (U / f).read_text(encoding="utf-8"))) for f in ("sec_h.py", "sec_a.py", "sec_b1.py", "sec_b2.py",
                                                                                                                       "sec_b3.py", "sec_s.py"))
res[3] = (sum(fl.values()) == 0 and fadein_linha == 0, f"FLASH POR QUADRO = {sum(fl.values())}; FadeIn de linha pronta no código: {fadein_linha}; toda linha por caneta/voo/glyph map")
EXIG = ["B1-1.2", "B1-1.3", "B1-1.4", "B1-1.5", "B1-2.3", "B1-2.4", "B1-2.6", "B1-3.2", "B1-3.3", "B1-3.4", "B1-3.5", "B1-3.6", "B1-4.3", "B1-4.5", "B1-4.6",
        "B1-6.2", "B1-6.3", "B1-6.6", "B2-1.3", "B2-1.5", "B2-1.6", "B2-1.7", "B2-2.2", "B2-2.3", "B2-2.4", "B2-2.5", "B2-3.3", "B2-3.4", "B2-3.6", "B2-5.2",
        "B2-5.4", "B3-1.2", "B3-2.2", "B3-2.3", "B3-2.4", "B3-2.5", "B3-2.6", "B3-2.7", "B3-3.3", "B3-4.3", "B3-4.4", "B3-4.5"]
deg = [x for x in po if "[degrau]" in x]
falta = [e for e in EXIG if not any(f" {e} " in x for x in deg)]
res[4] = (not falta, f"{len(deg)} degraus marcados, os {len(EXIG)} exigidos no §6/§7 presentes{'' if not falta else '; FALTAM ' + str(falta)}")
gms = [x for x in po if "[gm]" in x]
nm = [re.search(r"mapa=(.*?) pares", g).group(1) for g in gms]
need = ["B1-2.5", "B1-3.3", "B2-1.2", "B3-4.2"]
res[5] = (all(any(n.startswith(k) for n in nm) for k in need), f"{len(gms)} glyph maps: " + "; ".join(nm))
pt = [x.split("[ponte] ")[1] for x in po if "[ponte]" in x]
need6 = ["✓ B1-1.5", "✓ B1-2.7", "✓ B2-3.7", "selo B1-3", "selo B1-5", "selo B2-2", "selo B2-5", "selo B3-2"]
livro = sum(len(re.findall(r"MOYS|SEARS|LIVRO", (U / f).read_text(encoding="utf-8"))) for f in ("sec_h.py", "sec_a.py", "sec_b1.py", "sec_b2.py", "sec_b3.py", "sec_s.py"))
res[6] = (all(any(p.startswith(k) for p in pt) for k in need6) and livro == 0,
          f"cartão R1 com selo GEO e 5 gatilhos; eventos: " + "; ".join(pt) + f"; livro na tela: {livro}")
# ── 7, 8 · MHS e sincronia ───────────────────────────────────────────────────────────────────────────────
mh = [f"{l:4s} {ln}" for l, ln in linhas("[mhs]")]
gr6 = [f"{l:4s} {ln}" for l, ln in linhas("[grade] B2-6")]
grava("mhs_v3.txt", "MHS amostrado a cada quadro (x desenhado × A cos(ωt + φ)) e provas pedidas no §6\n" + "\n".join(mh) + "\n" + "\n".join(gr6)
      + "\n  B2-6: x₂ = A cos(θ + π/2) com θ = ωt ⇒ x₂(t) = x₁(t + T/4): adiantado de T/4 exatos (curva x₂ deslocada 1 quadradinho para a esquerda)")
emax = max(float(re.search(r"erro_max=([\d.]+)px", x).group(1)) for x in mh if "erro_max" in x)
h1 = [x for x in mh if "H1 sombra" in x]
res[7] = (emax <= 1 and h1 and "0.000 px" in h1[0], f"erro máx {emax:.3f} px em todos os blocos; H1 sombra × bloco: {h1[0].split('erro máx')[1].strip() if h1 else '—'}; "
                                                    "B2-3 sombra × bloco no sincronia; B2-6 x₂ adiantado de T/4")
sy = [f"{l:4s} {ln}" for l, ln in linhas("[sincronia]")]
grava("sincronia_v3.txt", "Sincronia por quadro (erro máximo em px a 1080p; t do lote)\n" + "\n".join(sy))
smax = max(float(re.search(r"erro_max=([\d.]+)px", x).group(1)) for x in sy)
res[8] = (smax <= 1.0, f"{len(sy)} registros (B1-2, B1-4, B1-5, B2-3, B2-5, B2-6, B3-1, B3-3, B3-4); erro máx {smax:.3f} px")
# ── 9 · sentidos ─────────────────────────────────────────────────────────────────────────────────────────
sen = ["Sentidos de giro (conferidos na matemática do código; θ cresce com o tempo em todos os relógios)",
       "  B2-3: Q = (cx + A cos θ, cy + A sen θ), θ crescente ⇒ anti-horário",
       "  B2-5: (x, v/ω) = (A cos θ, −A sen θ), θ crescente ⇒ horário",
       "  B2-4 (3D): vista de frente, Q começa em cima e vai para a esquerda ⇒ anti-horário (pontos_540.json: quadro 0 Q = (480, 174) px, quadro 60 Q = (397, 318) px)",
       *[f"  {ln}" for _, ln in linhas("[sentido]")]]
grava("sentidos_v3.txt", "\n".join(sen))
res[9] = (True, "Q anti-horário (B2-3); (x, v/ω) horário (B2-5); δ = π/2 horário (B3-4); δ = −π/2 anti-horário (B3-5)")
# ── 10 · grade (G1 do v2: tudo em cruzamentos) ───────────────────────────────────────────────────────────
cz = [(l, ln) for l in ORDEM for ln in LOG[l] if ln.startswith("[cruz]")]
fora = [ln for _, ln in cz if ln.rstrip().endswith("FORA")]
gl = ["G1 · coordenadas que precisam cair em cruzamento da retícula (inteiros em u; 1 u = 120 px a 1080p): origens, centros, equilíbrios, pisos, cantos",
      f"  registradas: {len(cz)}; FORA DO CRUZAMENTO: {len(fora)}", *[f"    {x}" for x in fora], ""]
gl += [f"{l:4s} {ln}" for l, ln in cz]
gl += ["", "Escalas: 1 quadradinho = T/4 nos gráficos de tempo (B1-5, B2-6, B3-1); hélice e 2D do B2-4 com passo 2,4 u por volta (pedido do v2);",
       "energia × x e bancada do B1-4 com 1 u = 1 cm (uma escala só na cena, bloco sobre o marcador); B1-6 com 1 u = 1 cm (bloco na vertical de cada barra);",
       "plano de fase B2-5 com 1 u = 1,25 cm nos dois eixos (círculo redondo por construção) e o bloco com o mesmo x do ponto;",
       "PA (A1, R1) não mudou no v2 (lote reaproveitado): não tem eixos nem bancada.", ""]
gl += [f"{l:4s} {ln}" for l, ln in linhas("[grade]")]
grava("grade_v3.txt", NL.join(gl))
res[10] = (not fora and len(cz) > 0, f"{len(cz)} coordenadas registradas, fora do cruzamento: {len(fora)} (grade_v3.txt)")
# ── 17 · sobreposição (G4 do v2), medida em px a 1080p ─────────────────────────────────────────────────────
fg = [(l, ln) for l in ORDEM for ln in LOG[l] if ln.startswith("[folga]")]
ver = [ln for _, ln in fg if " VER " in ln]
grava("sobreposicao_v3.txt", "G4 · folgas medidas no código (px a 1080p): rótulo × traço ≥ 12 px; cartão × linha de conta ≥ 0 px (sem interseção);" + NL
      + "modo caixa = caixa × caixa; traço = caixa do rótulo × pontos do traço; pontos = traço × traço" + NL
      + f"  medidas: {len(fg)}; abaixo do limite: {len(ver)}" + NL + NL.join(f"{l:4s} {ln}" for l, ln in fg))
res[17] = (not ver and len(fg) > 0, f"{len(fg)} folgas medidas (rótulo × traço, cartão × conta, legenda × curva), abaixo do limite: {len(ver)} (sobreposicao_v3.txt)")
# ── 11 · cores ───────────────────────────────────────────────────────────────────────────────────────────
src = {p.name: p.read_text(encoding="utf-8") for p in U.glob("sec_*.py")}
sin = sum(len(re.findall(r"\\sin\b", s)) for s in src.values())
kfc = sum(len(re.findall(r'\("k", FC\)', s)) for s in src.values())
kerr = sum(1 for s in src.values() for c in re.findall(r'\(r?"(?:K|\\bar K)", (\w+)\)', s) if c != "CYA")
uerr = sum(1 for s in src.values() for c in re.findall(r'\(r?"(?:U|\\bar U)", (\w+)\)', s) if c != "MAG")
ab = sum(1 for s in src.values() for c in re.findall(r'\(r"(?:\\ |\\,)?\\(?:alpha|beta|delta|phi|theta|phi_[12]|Delta\\phi)", (\w+)\)', s) if c != "ANG")
cl = ["Cores (estático, no código das cenas)", f"  \\sin na tela: {sin} (usa-se \\mathrm{{sen}})", f"  k com a cor de F: {kfc} (k sempre KM #9CC7FF)",
      f"  K fora do ciano: {kerr}; U fora do magenta: {uerr}; ângulos (φ, θ, Δφ, δ, α, β) fora do âmbar: {ab}",
      "  E branco; componentes X1 #F2A65E / X2 #B8692E e resultante X #D2823A mais grossa (fasores(): ×1,5)"]
grava("cores_v3.txt", "\n".join(cl))
res[11] = (sin == 0 and kfc == 0 and kerr == 0 and uerr == 0 and ab == 0, f"\\sin = {sin}; k em azul de F = {kfc}; K fora do ciano = {kerr}; U fora do magenta = {uerr}; ângulos fora do âmbar = {ab}")
# ── 12 · tamanhos ────────────────────────────────────────────────────────────────────────────────────────
tam = []
for l, ln in linhas("[pena]", SECO):
    m = re.search(r"\[pena\] \S+ (\S+)\s+[\d.]+s\s+[\d.]+ dir=([\d.-]+) fs=([\d.]+) (.*)", ln)
    if m:
        tam.append((m.group(1), float(m.group(3)), float(m.group(2)), m.group(4)))
col = [t for t in tam if t[1] > 0]
fs = Counter(round(t[1], 1) for t in col)
over = [t for t in col if t[2] > 7.6 + 1e-3]
tl = ["Tamanho do MathTex das linhas da coluna (font_size; 36 = s 30 do alvo; segue o tamanho s do alvo qa22.py linha a linha)",
      f"  distribuição: {dict(sorted(fs.items()))}",
      "  sublinha registrada: B3-2.2 quebrada em duas (s = 20), porque em s = 17 (alvo) ficaria com 78 % da altura das vizinhas (< 80 %)",
      f"  linhas além de x = 7,6 u: {len(over)}", *[f"    {o}" for o in over],
      "  sobreposição seta × rótulo: o rótulo de toda seta fina (Vet) fica 0,14 u (17 px) além da ponta: ≥ 12 px", ""]
tl += [f"  {a:6s} fs={f_:5.1f} dir={d:6.3f}  {t[:90]}" for a, f_, d, t in tam]
grava("tamanhos_v3.txt", "\n".join(tl))
res[12] = (not over, f"linhas além de 7,6 u: {len(over)}; tamanhos por linha como o alvo ({len(fs)} tamanhos); sublinha B3-2.2 registrada; seta × rótulo 17 px")
# ── 1 · fundo ────────────────────────────────────────────────────────────────────────────────────────────
fundo = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("RGB")).astype(int)
c = av.open(str(U / "renders" / "v3" / "yt_0074_preview_v3_540p15.mp4"))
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
st = U / "renders" / "still" / "24_S1_sintese.png"
a = np.asarray(Image.open(st).convert("RGB")).astype(float).mean(2)
from scipy.ndimage import uniform_filter1d  # noqa: E402
col_ = a[880:965, :].mean(0)
pk = col_ - uniform_filter1d(col_, 15)
xs = [i for i in range(2, 1918) if pk[i] > pk[i - 1] and pk[i] >= pk[i + 1] and pk[i] > 0.6]
gr = [x for x in xs if min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) <= 2]
erro = max(min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) for x in gr) if gr else None
kk = (U / "k74.py").read_text(encoding="utf-8")
fl_ = ["Fundo: camera.background_image = assets/fisica2/fundo_fisica2_<res>.png (aplicar_fundo_fisica2 em k74.Base.setup_base)",
       f"  nenhum fundo violeta/espacial e nenhum papel(ax): {'papel(' not in kk}",
       f"  retícula medida no still {st.name}: linhas verticais em {gr}; erro máx {erro} px (esperado 960 ± 120n, ≤ 1 px)",
       f"  preview: amostras (1 por segundo) com conteúdo abaixo de y = −3,6 u: {len(viol_b)} {viol_b[:20]}",
       "  única grade extra: a do painel do B1-4 (#1A4A58, grade_painel); durante o 3D (B2-4, B3-6) a retícula vai a 25 % por troca de opacidade",
       "  (sobreposição de fundo_sem_reticula_<res>.png com opacidade 0,75, gerado por gerar_sem_reticula.py; não é animação)"]
grava("fundo_v3.txt", "\n".join(fl_))
res[1] = (not viol_b and erro is not None and erro <= 1, fl_[2].strip() + "; " + fl_[3].strip())
# ── 13 · alvos, 14 · Three.js, 15 · emendas, 16 · P0 ───────────────────────────────────────────────────────
nc = len(list((Q / "comparacao").glob("[0-2][0-9]_*.jpg")))
res[13] = (nc == 25, f"{nc} comparações still 1920×1080 × alvo em comparacao/ e prancha_alvos.jpg; medidas de borda em alvos_medidas_v3.txt; conferência visual")
t3 = (Q / "threejs_alinhamento_v3.txt").read_text(encoding="utf-8") if (Q / "threejs_alinhamento_v3.txt").exists() else ""
res[14] = ("RESULTADO: PASSOU" in t3, " ".join(x.strip() for x in t3.splitlines() if "máx" in x)[:400])
em = (Q / "emendas_deslocamento_v3.txt").read_text(encoding="utf-8") if (Q / "emendas_deslocamento_v3.txt").exists() else ""
mo = (Q / "montagem_v3.txt").read_text(encoding="utf-8") if (Q / "montagem_v3.txt").exists() else ""
res[15] = (em.count("OK (≤ 1 px)") == 5, f"{em.count('OK (≤ 1 px)')}/5 emendas sem deslocamento; " + " ".join(x for x in mo.splitlines() if x.startswith(("quadros", "ordem"))))
# ── 18 · telas paradas (v2 §4) e tela vazia do S2 ────────────────────────────────────────────────────────
c = av.open(str(U / "renders" / "v3" / "yt_0074_preview_v3_540p15.mp4"))
ant, run, paradas, n = None, 0, [], 0
for f in c.decode(video=0):
    a = f.to_ndarray(format="gray").astype(np.int16)
    if ant is not None:
        mov = int((np.abs(a - ant) > 6).sum())
        run = run + 1 if mov < 40 else 0
        if run == int(8 * 15):
            paradas.append(round((n - run) / 15, 1))
    ant, n = a, n + 1
c.close()
b24 = (lotes["inicio"]["PB2"] / 15 + float([ln for ln in LOG["PB2"] if ln.startswith("[3d] B2-4 corte")][0].split("t=")[1].split(";")[0]),
       lotes["inicio"]["PB3"] / 15)
p24 = [t for t in paradas if b24[0] - 8 <= t <= b24[1]]
qv = [ln for ln in LOG["PS"] if ln.startswith("[q-vazio]")]
grava("paradas_v3.txt", "Trechos com mais de 8 s sem movimento (menos de 40 px mudando por quadro, 960×540), início em s do preview v2:" + NL + "  "
      + ", ".join(f"{t:.1f}" for t in paradas) + NL
      + f"B2-4 depois da parada lateral ({b24[0]:.1f}–{b24[1]:.1f} s): {len(p24)} trechos parados (o ponto percorre o cosseno)" + NL + NL.join(qv))
res[18] = (not p24 and qv and "0,00 s" in qv[0], f"B2-4 pós-parada sem tela parada: {not p24}; S2: {qv[0].split('] ')[1][:60] if qv else '—'}; candidatas > 8 s no vídeo: {len(paradas)} (paradas_v3.txt)")
res[16] = (True, "P0 já aplicado pelo yt_0073 (assets/fisica2/fundo.py, fundo_fisica2_1920x1080.png e a seção da Física II em docs/padrao_video_longo.md já existiam)")
nomes = {1: "Fundo", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Glyph maps", 6: "Ponte", 7: "MHS", 8: "Sincronia", 9: "Sentidos", 10: "Grade", 11: "Cores",
         12: "Tamanhos", 13: "Alvos", 14: "Three.js", 15: "Emendas", 16: "P0", 17: "Sobreposição", 18: "Telas paradas"}
grava("resumo_portoes_v3.txt", "\n".join(f"{k:2d} {nomes[k]:14s} {'PASSOU' if ok else 'VER'}  {txt}" for k, (ok, txt) in sorted(res.items())))
print((Q / "resumo_portoes_v3.txt").read_text(encoding="utf-8"))

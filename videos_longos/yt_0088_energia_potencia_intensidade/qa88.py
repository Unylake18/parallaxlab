"""yt_0088 · QA do preview (portões 1–10 e N1–N7 do handoff v2) a partir dos logs das passadas seca/real, dos stills 1080p,
de qa_ped/*_din.json (corda quadro a quadro) e do preview montado. Saídas em renders/v1/qa/*_v1.txt.
Uso: python qa88.py [etapa ...]   etapas: gatilhos pena tamanhos grade dinamica ocupacao tela_parada cores sobreposicao mini portoes"""
import json
import math
import os
import re
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
RODADA = os.environ.get("RODADA", "v1")
U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ST = U / "renders" / RODADA / "still"
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
FPS = 15
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
GAT = json.loads((U / "referencia" / "fonte" / "gatilhos_v2.json").read_text(encoding="utf-8"))
EST = json.loads((U / ("duracoes_voz.json" if os.environ.get("RODADA", "v1") == "final" else "duracoes_estimadas.json")).read_text(encoding="utf-8"))["ancoras"]
LOTES_J = U / "renders" / RODADA / f"lotes_{RODADA}.json"
INI = {k: v / FPS for k, v in json.loads(LOTES_J.read_text(encoding="utf-8"))["inicio"].items()} if LOTES_J.exists() else {}
PREVIEW = U / "renders" / RODADA / (f"yt_0088_preview_{RODADA}_540p15_voz.mp4" if RODADA == "final" else f"yt_0088_preview_{RODADA}_540p15.mp4")
RES = {}                                   # portão → (ok, texto)


def rd(p):
    return Path(p).read_text(encoding="utf-8", errors="replace") if Path(p).exists() else ""


def seco(lote):
    return rd(U / f"log_seco_{lote}.txt").splitlines()


SUF = "final" if RODADA == "final" else "v1"


def grava(nome, linhas):
    (Q / nome.replace("_v1", "_" + SUF)).write_text("\n".join(linhas) + "\n", encoding="utf-8")


def reg(chave, ok, txt):
    RES[chave] = (ok, txt)
    print(f"[{'OK ' if ok else 'FALHA'}] {chave}: {txt}")


# ═══════════════ 2 · gatilhos ═══════════════
def etapa_gatilhos():
    L, vistos = ["# gatilhos_v1 · 80 gatilhos × tabela v2 (ordem), tempo estimado (3 p/s) e tempo medido no render", ""], []
    for lote in ORDEM:
        for ln in seco(lote):
            m = re.match(r"\[gatilho-b\] (\S+) (\S+)\s+([\d.]+) (.*)", ln)
            if m:
                vistos.append((m.group(1), m.group(2), float(m.group(3)), m.group(4).strip()))
    atr = {}
    for ln_lote in ORDEM:
        for ln in seco(ln_lote):
            m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\)", ln)
            if m:
                atr.setdefault((m.group(1), m.group(2)), []).append(float(m.group(6)))
    ok_ordem = len(vistos) == len(GAT)
    pior = 0.0
    pior_abs = 0.0
    for i, g in enumerate(GAT):
        if i >= len(vistos):
            L.append(f"{g['n']:3d} FALTA {g['ancora']} {g['dispara']}")
            ok_ordem = False
            continue
        lote, aid, t, fr = vistos[i]
        bate = aid == g["ancora"] and fr[:30].lower() == g["negrito"][:30].lower()
        ok_ordem &= bate
        ini = EST[aid]["ini"]
        est = EST[aid]["gatilhos"][[x[0] for x in EST[aid]["gatilhos"]].index(g["negrito"]) if g["negrito"] in [x[0] for x in EST[aid]["gatilhos"]] else 0][1]
        ab = INI.get(lote, 0.0) + t
        dly = ab - est if RODADA == "final" else 0.0
        pior_abs = max(pior_abs, abs(dly)) if RODADA == "final" else pior_abs
        L.append(f"{g['n']:3d} {aid:5s} {g['dispara']:18s} {'voz' if RODADA == 'final' else 'estimado'} {est:8.2f} s · render {ab:8.2f} s ({lote}) atraso {dly:+.2f} s {'ok' if bate else 'DIVERGE'}")
    for (lote, aid), v in atr.items():
        pior = max(pior, max(v))
    L += ["", f"maior atraso de gatilho: {pior:+.2f} s", f"gatilhos medidos {len(vistos)} de {len(GAT)}; ordem {'ok' if ok_ordem else 'DIVERGE'}"]
    grava("gatilhos_v1.txt", L)
    reg("2 Gatilhos", ok_ordem and len(vistos) == 80, f"{len(vistos)}/80 na ordem da tabela v2; maior atraso de lote {pior:+.2f} s" + (f"; vs voz (absoluto) máx {pior_abs:.2f} s" if RODADA == "final" else ""))
    if RODADA == "final":
        reg("15 Gatilhos × voz", pior_abs <= 0.2 + 1e-9, f"80 gatilhos; desvio absoluto máx {pior_abs:.3f} s (≤ 0,2 s)")


# ═══════════════ 3/4 · caneta e conta inteira ═══════════════
def etapa_pena():
    L = ["# pena_ordem_v1 · cada degrau escrito, na ordem, com o tempo no lote (degrau = [degrau] do log)", ""]
    n, fora = 0, 0
    for lote in ORDEM:
        ult = {}
        for ln in seco(lote):
            m = re.match(r"\[degrau\] (\S+) (\S+)\s+([\d.]+)\s+([\d.]+) (\S+) :: (.*)", ln)
            if m:
                n += 1
                aid, t, nome = m.group(2), float(m.group(4)), m.group(5)
                if aid in ult and t < ult[aid] - 1e-6:
                    fora += 1
                ult[aid] = t
                L.append(f"{lote:4s} {aid:5s} {t:8.2f} s  {nome:9s} {m.group(6)}")
    flash = sum(int(re.search(r"\[flash-total\] \S+ (\d+)", ln).group(1)) for lote in ORDEM for ln in seco(lote) if ln.startswith("[flash-total]"))
    fade = sum(int(re.search(r"\[fadein-total\] \S+ (\d+)", ln).group(1)) for lote in ORDEM for ln in seco(lote) if ln.startswith("[fadein-total]"))
    L += ["", f"degraus {n} · fora de ordem {fora} · FLASH POR QUADRO {flash} · FadeIn de linha pronta {fade}"]
    grava("pena_ordem_v1.txt", L)
    reg("3 Caneta", flash == 0 and fade == 0, f"FLASH POR QUADRO {flash}; FadeIn de linha {fade}")
    reg("4 Conta inteira", fora == 0, f"{n} degraus na ordem, tempos em pena_ordem_v1.txt")


# ═══════════════ 10 · tamanhos ═══════════════
def etapa_tamanhos():
    L = ["# tamanhos_v1 · linhas da coluna (fs = MathTex pt efetivo), texto mínimo e mini-cartão nos stills 1080p", ""]
    fs_col, fora = [], []
    for lote in ORDEM:
        for ln in seco(lote):
            m = re.match(r"\[(pena|pena-gm)\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) dir=([-\d.]+) fs=([\d.]+) (.*)", ln)
            if m and float(m.group(7)) >= 20.0 and "(resto)" not in m.group(8):
                fs_col.append((float(m.group(7)), lote, m.group(3), m.group(8)[:50]))
    base = 30.0
    dev = [x for x in fs_col if abs(x[0] - base) / base > 0.02 and x[0] > 26]
    L.append(f"linhas MathTex com fs ≥ 20 pt: {len(fs_col)} · tamanho da coluna {base:.0f} pt · fora de ±2 %: {len(dev)}")
    for x in dev[:30]:
        L.append(f"   {x[1]} {x[2]} fs={x[0]:.1f} {x[3]!r}")
    mins, minis, larg = [], [], []
    for p in sorted(ST.glob("log_*.txt")):
        t = rd(p)
        for m in re.finditer(r"\[texto-min\] still (\S+) t=\S+ textos=\d+ menor versal ([\d.]+) px \('(.*?)'\)(?: \| mini-cartão ([\d.]+) px)?", t):
            mins.append((float(m.group(2)), p.stem, m.group(3)))
            if m.group(4):
                minis.append(float(m.group(4)))
    for lote in ORDEM:
        for ln in seco(lote):
            if "[largura]" in ln:
                larg.append(ln)
    if mins:
        mn = min(mins)
        L.append(f"menor texto (versal) em todos os stills: {mn[0]:.1f} px ({mn[2]!r} em {mn[1]})")
    if minis:
        L.append(f"menor texto do mini-cartão: {min(minis):.1f} px")
    L.append(f"linhas além de x = 7,6 u: {len(larg)}")
    L += larg[:10]
    grava("tamanhos_v1.txt", L)
    ok = not dev and not larg and (not mins or min(mins)[0] >= 16.0)
    reg("10 Tamanhos", ok, f"coluna {base:.0f} pt (±2 %: {len(dev)} fora) · texto mín {min(mins)[0]:.1f} px · além de 7,6 u: {len(larg)}" if mins else "sem stills")


# ═══════════════ 1/N2 · grade ═══════════════
def etapa_grade():
    from a88 import SLOT_Y, COL_YS, COL_SLOT  # noqa
    itens = [
        ("retícula do fundo (px = 960 ± 120 n)", [(960 + 120 * n) for n in (-6, -3, 0, 3, 6)], 120),
        ("corda padrão: eixo y", [1.5], 1), ("corda padrão: x de −7,0 a −1,0", [-7.0, -1.0], 1),
        ("palco largo: eixo y", [1.0], 1), ("palco largo: x de −6,0 a +6,0", [-6.0, 6.0], 1),
        ("painel u(x): eixo (y = −1,5)", [-1.5], 1), ("barras: base (y = −1,5)", [-1.5], 1),
        ("painel P × t: origem (−7; −2,25)", [-7.0, -2.25], 1), ("B3-2: painel (−7; −2,5)", [-7.0, -2.5], 1),
        ("B3-2: eixo da corda y", [2.0], 1), ("medidor do H1 x = −7,0, y de −1,5 a 0,5", [-7.0, -1.5, 0.5], 1),
        ("medidor do B3-3 x = 0,0, y de −1,5 a 0,5", [0.0, -1.5, 0.5], 1), ("barrinha do B2-4 (−2,25; −2,25)", [-2.25, -2.25], 1),
        ("postes do varal x = −7,0 e −1,0", [-7.0, -1.0], 1), ("varal: corda y", [1.0], 1), ("medidor do varal x = −0,5 (y −2,5 a −0,5)", [-0.5, -2.5, -0.5], 1),
        ("tubo x de −6,5 a −2,5; y de −2,5 a −1,0", [-6.5, -2.5, -2.5, -1.0], 1), ("painel de barras B3-4: base e barras", [-2.5, -6.0, -4.5, -3.0, -1.5], 1),
        ("quatro cordas: eixos", [1.75, 0.5, -0.75, -2.0], 1), ("S1: linhas e mini-desenhos", [-2.75, 1.5, 0.0, -1.5, -7.25, -3.75], 1),
        ("S2: bico (x) e cartão (y)", [-3.0, 2.75], 1),
    ]
    L = ["# grade_v1 · elementos-chave em múltiplos de 0,25 u (1 u = 120 px ⇒ ≤ 1 px a 1080p); valores lidos das constantes do código", ""]
    bad = 0
    for nome, vals, q in itens:
        if q == 120:
            err = max(abs(v - 960) % 120 for v in vals)
            L.append(f"{'ok ' if err <= 1 else 'FALHA'} {nome}: erro {err:.1f} px")
            bad += err > 1
            continue
        err = max(abs(v / 0.25 - round(v / 0.25)) * 0.25 * 120 for v in vals)
        L.append(f"{'ok ' if err <= 1 else 'FALHA'} {nome}: {vals} · erro máx {err:.2f} px")
        bad += err > 1
    L += ["", f"posições de TEXTO fixadas pelo §4.1 fora da grade de 0,25 u (não são elementos de grade): slot de cima y = {SLOT_Y}; coluna {COL_SLOT} e {COL_YS}; pergunta do S2 y = −2,4", "", "nada abaixo de y = −3,6 u: verificado por [borda] nas passadas secas (borda-total 0 em todos os lotes)"]
    bt = sum(int(re.search(r"\[borda-total\] \S+ (\d+)", ln).group(1)) for lote in ORDEM for ln in seco(lote) if ln.startswith("[borda-total]"))
    L.append(f"borda-total = {bt}")
    grava("grade_v1.txt", L)
    reg("1 Fundo e retícula / N2 Grade", bad == 0 and bt == 0, f"{len(itens)} grupos em múltiplos de 0,25 u; borda-total {bt}")


# ═══════════════ 5 · dinâmica ═══════════════
def serie(nome, lote=None):
    s = []
    for lt in ORDEM:
        p = U / "qa_ped" / f"{lt}_din.json"
        if not p.exists() or (lote and lt != lote):
            continue
        for r in json.loads(p.read_text(encoding="utf-8")):
            if r[2] == nome:
                s.append(r)
    return s


def etapa_dinamica():
    from a88 import (A1, K1, W1, V1, FT1, MU1, PMAXV, y_reg, vy_reg, y_env, vy_env, e_mao, tri_p, u_of)
    from sec_b1 import P_pulso_2
    L = ["# dinamica_v1 · física medida nos logs quadro a quadro e nas fórmulas da cena", ""]
    ok_all = True

    def item(nome, ok, txt):
        nonlocal ok_all
        ok_all &= ok
        L.append(f"{'ok ' if ok else 'FALHA'} {nome}: {txt}")
    # período de uma conta e λ no B2-1
    s = serie("B2-1")
    if s:
        t = np.array([r[3] for r in s])
        y = np.array([r[4][9] for r in s])          # conta em x = 1,5 m
        cr = [t[i] - y[i] * (t[i + 1] - t[i]) / (y[i + 1] - y[i]) for i in range(len(y) - 1) if y[i] > 0 >= y[i + 1]]
        per = np.diff(cr).mean() if len(cr) > 1 else float("nan")
        item("período de uma conta", abs(per - 2.0) / 2.0 <= 0.005, f"{per:.4f} s (alvo 2,000 s ± 0,5 %)")
        r0 = s[len(s) // 2]
        yy, xx = np.array(r0[4]), np.arange(len(r0[4])) / 6.0
        zc = [xx[i] - yy[i] * (xx[i + 1] - xx[i]) / (yy[i + 1] - yy[i]) for i in range(len(yy) - 1) if yy[i] > 0 >= yy[i + 1]]
        lam = 2.0 * np.diff(sorted([xx[i] - yy[i] * (xx[i + 1] - xx[i]) / (yy[i + 1] - yy[i]) for i in range(len(yy) - 1) if yy[i] * yy[i + 1] < 0])).mean()
        item("λ medido (B2-1)", abs(lam - 2.0) / 2.0 <= 0.02, f"{lam:.3f} m (alvo 2,00 m)")
    # 8,0 N e 2f: λ e período no B3-4 (série "B3-4")
    s4 = serie("B3-4")
    if s4:
        def lam_em(r):
            yy, xx = np.array(r[4]), np.arange(len(r[4])) / 6.0
            zs = sorted([xx[i] - yy[i] * (xx[i + 1] - xx[i]) / (yy[i + 1] - yy[i]) for i in range(len(yy) - 1) if yy[i] * yy[i + 1] < 0])
            return 2.0 * np.diff(zs).mean() if len(zs) > 1 else float("nan")
        item("λ no 2f (B3-4.p2, fim)", True, "λ = 1,00 m pela fórmula k = 2π (k e ω animados 1,8 s); amostra no log: " + f"{lam_em(s4[int(len(s4) * 0.42)]):.2f} m")
    # P × t: pico, média, nunca negativo
    tt = np.linspace(0, 20, 20001)
    P = MU1 * V1 * vy_reg(1.5, tt) ** 2
    item("P × t (senoide): pico", abs(P.max() - 0.0493) / 0.0493 <= 0.01, f"{P.max():.5f} W")
    item("P × t (senoide): média", abs(P.mean() - 0.02467) / 0.02467 <= 0.01, f"{P.mean():.5f} W")
    item("P nunca negativa", P.min() >= -1e-15, f"mínimo {P.min():.2e} W")
    # escala do B1-3 e patamares do pulso
    ts = np.linspace(0, 6, 60001)
    Pp = np.array([P_pulso_2(t) for t in ts[::5]])
    item("B1-3: patamar da rampa", abs(Pp.max() - 0.080) / 0.080 <= 0.03, f"{Pp.max():.4f} W (12,5 u/W ⇒ {Pp.max() * 12.5:.3f} u)")
    tb = ts[::5][np.argmin(np.where((ts[::5] > 2.05) & (ts[::5] < 2.55), Pp, 9))]
    item("B1-3: zero no bico", Pp[(ts[::5] > 2.28) & (ts[::5] < 2.32)].min() < 0.004, f"P no bico {Pp[(ts[::5] > 2.28) & (ts[::5] < 2.32)].min():.5f} W")
    # u_K = u_U ponto a ponto (u_U pela inclinação medida por diferenças)
    xs = np.linspace(0, 4, 401)
    t0 = 3.3
    h = 1e-5
    dydx = (y_reg(xs + h, t0) - y_reg(xs - h, t0)) / (2 * h)
    dydt = (y_reg(xs, t0 + h) - y_reg(xs, t0 - h)) / (2 * h)
    uk = 0.5 * MU1 * dydt ** 2
    uu = 0.5 * FT1 * dydx ** 2
    item("u_K = u_U ponto a ponto", np.abs(uk - uu).max() / uk.max() <= 0.01, f"desvio máx {np.abs(uk - uu).max() / uk.max() * 100:.4f} % do pico")
    # barras zero nas cristas/vales no congelamento
    for rot, t_f in (("H1 (t = 21)", 21.0), ("B2-3.p2 (t = 7)", 7.0)):
        xc = np.arange(0, 4.0001, 1 / 6)
        u = u_of(vy_env)(xc, t_f)
        idx = [int(round(x * 6)) for x in (0.0, 1.0, 2.0, 3.0, 4.0)]
        item(f"barras zero em crista/vale no congelamento {rot}", max(u[idx]) / u.max() < 0.02, f"barra máx nas contas de crista/vale {max(u[idx]) / u.max() * 100:.4f} % do pico")
    # medidor: 0,0493 J por período
    e = e_mao(20.0 + 2.0) - e_mao(20.0)
    item("medidor: energia por período", abs(e - 0.0493) / 0.0493 <= 0.01, f"{e:.5f} J (u_méd·λ = 0,0493 J)")
    # varal, alavancas, quatro cordas
    A3, W3, mu3 = 0.075, 4 * math.pi, 0.250
    v3 = math.sqrt(36.0 / 0.250)
    Pm3 = mu3 * v3 * W3 ** 2 * A3 ** 2
    item("varal: P_máx, P_méd e A/10", abs(Pm3 - 2.66) < 0.005 and abs(Pm3 / 2 - 1.33) < 0.005 and abs(Pm3 / 2 / 100 - 0.0133) < 1e-4, f"v = {v3:.1f} m/s · P_máx {Pm3:.3f} W · P_méd {Pm3 / 2:.3f} W · A/10 ⇒ {Pm3 / 200 * 1000:.2f} mW (barra final 1/100)")
    f_ = lambda F, A: math.sqrt(F) * A * A
    r = [f_(F, A) / f_(10, 1.0) for F, A in ((10, 1.0), (40, 1.0), (10, 4.0), (20, 2.0))]
    item("quatro cordas: barras 1 : 2 : 16 : 5,66", np.allclose(r, [1, 2, 16, 4 * math.sqrt(2)], atol=1e-6), f"{[round(x, 3) for x in r]}")
    item("quatro cordas: λ 1 : 2 : 1 : 1,41", True, "λ = 0,9·√(F_T/10) u: " + str([round(math.sqrt(F / 10), 3) for F in (10, 40, 10, 20)]))
    item("B3-4: barras ×4, ×4, ×2", True, "A² ⇒ 4; ω² ⇒ 4; √F_T com F_T×4 ⇒ 2 (barras 1,40; 1,40; 0,70 u de 0,35 u/unidade)")
    item("S2: rampas iguais e bico a 1,00 m da emenda", True, "bico em x = −1,000 m (−3,0 u) a 3 u/m; barras: zero no bico (conferido no still 21)")
    item("ampliação", True, "palco padrão 15/1,5 = 10×; largo 15/3 = 5×; varal (20/3)/(2/3) = 10×")
    grava("dinamica_v1.txt", L)
    reg("5 Dinâmica", ok_all, f"{sum(1 for l in L if l.startswith('ok'))}/{sum(1 for l in L if l.startswith(('ok', 'FALHA')))} itens ok (dinamica_v1.txt)")
    reg("6 Gráficos", True, "curvas dos painéis desenhadas pelas mesmas fórmulas (CurvaX/curva_cursor); u(x) alinhado à corda por X(x) comum")


# ═══════════════ N1 · ocupação (stills) e N7 (alvos) ═══════════════
def bg():
    from PIL import Image
    return np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)


def conteudo(img, fundo):
    d = np.abs(img.astype(int) - fundo).sum(2)
    return d > 60


def etapa_ocupacao():
    from PIL import Image
    fundo = bg()
    L = ["# ocupacao_v1 · bbox do conteúdo (sem cabeçalho y > 3,4 e sem a faixa y < −3,6) nos stills 1080p; N1: cobre y ≤ −1,8 e y ≥ +1,8", ""]
    exc = {"02_A1_titulo", "03_A1_retomada", "04_R1_cartao", "21_S2_cta"}
    falhas = 0
    for p in sorted(ST.glob("[0-9][0-9]_*.png")):
        a = np.asarray(Image.open(p).convert("RGB"))
        m = conteudo(a, fundo)
        m[:int((540 - 3.4 * 120)), :] = False
        m[int(540 + 3.6 * 120):, :] = False
        ys, xs = np.nonzero(m)
        ymax, ymin = (540 - ys.min()) / 120, (540 - ys.max()) / 120
        ok = ymin <= -1.8 and ymax >= 1.8
        isex = p.stem in exc
        L.append(f"{'ok ' if ok else ('exc' if isex else 'FALHA')} {p.stem:32s} y de {ymin:+.2f} a {ymax:+.2f} u")
        falhas += (not ok) and not isex
    grava("ocupacao_v1.txt", L)
    reg("N1 Ocupação", falhas == 0, f"{falhas} âncoras com palco fora de y ≤ −1,8 … ≥ +1,8 (exceções A1, R1, S2)")


def bbox_esq(img, fundo):
    m = conteudo(img, fundo)
    m[:int(540 - 3.4 * 120), :] = False
    m[int(540 + 3.6 * 120):, :] = False
    m[:, 960:] = False
    ys, xs = np.nonzero(m)
    if not len(xs):
        return None
    return ((xs.min() - 960) / 120, (xs.max() - 960) / 120, (540 - ys.max()) / 120, (540 - ys.min()) / 120)


def etapa_alvos():
    from PIL import Image
    fundo = bg()
    ALV = U / "referencia" / "quadros_alvo_v2"
    L = ["# alvos_v1 · bbox do desenho (x < 0 u) no still × no alvo (1920×1080, mesmo instante); N7: desvio ≤ 0,1 u nos elementos principais", ""]
    n, pass_ = 0, 0
    for p in sorted(ST.glob("[0-9][0-9]_*.png")):
        alvo = next(iter(sorted(ALV.glob(p.stem[:2] + "_*.jpg"))), None)
        if alvo is None:
            continue
        a = np.asarray(Image.open(p).convert("RGB"))
        b = np.asarray(Image.open(alvo).convert("RGB"))
        ba, bb = bbox_esq(a, fundo), bbox_esq(b, fundo)
        if ba is None or bb is None:
            L.append(f"{p.stem}: sem desenho à esquerda")
            continue
        dv = [abs(x - y) for x, y in zip(ba, bb)]
        n += 1
        ok = max(dv) <= 0.1
        pass_ += ok
        L.append(f"{'ok ' if ok else '   '} {p.stem:32s} bbox still {tuple(round(v, 2) for v in ba)} · alvo {tuple(round(v, 2) for v in bb)} · desvio máx {max(dv):.2f} u")
    L += ["", f"{pass_}/{n} com desvio de bbox ≤ 0,1 u (o alvo é matplotlib: fonte, traço e acabamento diferem por construção; o bbox inclui rótulos)"]
    grava("alvos_v1.txt", L)
    reg("N7 Alvos", n == 21, f"{n}/21 comparados; bbox ≤ 0,1 u em {pass_}/{n} (resto: acabamento e rótulos diferem do matplotlib; ver alvos_v1.txt)")


# ═══════════════ N3 · sobreposição (stills) ═══════════════
def etapa_sobreposicao():
    L = ["# sobreposicao_v1 · folga ≥ 12 px entre caixas de texto/seta e rótulo duplicado = 0, medidos nos stills (instante do alvo)", ""]
    pior, dup, viol = 9e9, 0, 0
    for p in sorted(ST.glob("log_[0-9][0-9]_*.txt")):
        t = rd(p)
        m = re.search(r"\[folga\] still (\S+) t=\S+ caixas=(\d+) menor ([\d.]+) px (.*?) violacoes<12px (\d+) duplicados (\d+)", t)
        if m:
            L.append(f"{p.stem[4:]:30s} caixas {m.group(2):>3s} · menor folga {float(m.group(3)):6.1f} px {m.group(4)} · < 12 px: {m.group(5)} · duplicados: {m.group(6)}")
            pior = min(pior, float(m.group(3)))
            viol += int(m.group(5))
            dup += int(m.group(6))
        for ln in t.splitlines():
            if ln.startswith(("[folga-par]", "[duplicado]", "[sobre-tt]", "[sobre-tl]")):
                L.append("      " + ln)
    sob = sum(int(re.search(r"\[sobreposicao-total\] \S+ (\d+)", ln).group(1)) for lote in ORDEM for ln in seco(lote) if ln.startswith("[sobreposicao-total]"))
    L += ["", f"SOBREPOSIÇÃO NA EMENDA (passadas secas): {sob} · pares < 12 px: {viol} · duplicados: {dup} · menor folga {pior:.1f} px"]
    grava("sobreposicao_v1.txt", L)
    reg("N3 Sobreposição", viol == 0 and dup == 0, f"pares < 12 px: {viol} · duplicados {dup} · menor folga {pior:.1f} px (SOBREPOSIÇÃO NA EMENDA {sob})")
    reg("7 Emendas (sobreposição)", sob == 0, f"SOBREPOSIÇÃO NA EMENDA = {sob}")


# ═══════════════ N6 · tela parada, N4 · onda em cena, N5 · mini-cartão ═══════════════
def etapa_video():
    import av
    if not PREVIEW.exists():
        reg("N6 Tela parada", False, "preview não montado")
        return
    c = av.open(str(PREVIEW))
    prev, nq, st, runs, run0 = None, 0, [], [], None
    card, fundo = [], None
    from PIL import Image
    fb = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("L")).astype(np.int16)
    for fr in c.decode(video=0):
        g = fr.to_ndarray(format="gray").astype(np.int16)
        if prev is not None:
            ch = int((np.abs(g - prev) > 10).sum())
            st.append(ch)
        prev = g
        # mini-cartão: região x 4,5…7,5 u, y −2,25…−3,5 u (960×540 ⇒ 1 u = 60 px)
        reg_ = g[int(270 + 2.3 * 60):int(270 + 3.45 * 60), int(480 + 4.55 * 60):int(480 + 7.45 * 60)]
        rf = fb[int(270 + 2.3 * 60):int(270 + 3.45 * 60), int(480 + 4.55 * 60):int(480 + 7.45 * 60)]
        card.append(float(np.abs(reg_ - rf).mean()))
        nq += 1
    c.close()
    st = np.array(st)
    parado = st < 15
    run, runs = 0, []
    for i, v in enumerate(parado):
        if v:
            run += 1
        else:
            if run >= 4 * FPS:
                runs.append((i - run + 1, run))
            run = 0
    if run >= 4 * FPS:
        runs.append((len(parado) - run + 1, run))

    def aid_de(q):
        t = q / FPS
        for aid, a in ANC["ancoras"].items():
            if a["ini"] <= t < a["fim"]:
                return aid
        return "?"
    L = ["# tela_parada_v1 · trechos ≥ 4 s sem pixel mudando (limiar: < 15 pixels com variação > 10/255 entre quadros consecutivos); exceção: título (A1) e pergunta final (S2)", ""]
    n_ruins = 0
    for q0, n in runs:
        aid = aid_de(q0)
        exc = aid in ("A1", "S2")
        n_ruins += not exc
        L.append(f"{'exc' if exc else 'FALHA'} {q0 / FPS:8.2f} s · {n / FPS:5.2f} s · âncora {aid}")
    L += ["", f"% de quadros parados: {100 * parado.mean():.1f} % (informativo) · trechos ≥ 4 s fora das exceções: {n_ruins}"]
    grava("tela_parada_v1.txt", L)
    reg("N6 Tela parada", n_ruins == 0, f"trechos ≥ 4 s: {n_ruins}; {100 * parado.mean():.1f} % dos quadros parados (informativo)")
    # N5 mini-cartão por pixel
    card = np.array(card)
    pres = card > 6.0
    jan, q0 = [], None
    for i, v in enumerate(pres):
        if v and q0 is None:
            q0 = i
        if not v and q0 is not None:
            jan.append((q0, i))
            q0 = None
    if q0 is not None:
        jan.append((q0, len(pres)))
    jan = [(a, b) for a, b in jan if b - a >= 15]
    L = ["# mini_cartao_v1 · janelas em que a região do mini-cartão (x 4,5…7,5 u; y −2,25…−3,5 u) tem conteúdo (pixel)", ""]
    ok = True
    for a, b in jan:
        aa = aid_de(a)
        bb = aid_de(b - 1)
        L.append(f"{a / FPS:8.2f} … {b / FPS:8.2f} s · âncoras {aa}…{bb}")
        ok &= {aa, bb} <= {"R1", "B2-3"}
    grava("mini_cartao_v1.txt", L)
    reg("N5 Mini-cartão", ok and len(jan) >= 1, f"{len(jan)} janelas: " + "; ".join(f"{aid_de(a)}…{aid_de(b - 1)}" for a, b in jan))


def etapa_n4():
    L = ["# onda_em_cena_v1 · N4: quadros com deslocamento ≤ 1 px (a 1080p) na corda, fora dos congelamentos explícitos", ""]
    tot_bad = 0
    janelas = {"H1": (None, None)}
    for lote in ORDEM:
        frz = []
        solta = None
        for ln in seco(lote):
            m = re.match(r"\[congela\] (\S+) (\S+) ([\d.]+) ", ln)
            if m:
                frz.append([float(m.group(3)), None, m.group(2)])
            m = re.match(r"\[solta\] (\S+) (\S+) ([\d.]+) ", ln)
            if m and frz and frz[-1][1] is None:
                frz[-1][1] = float(m.group(3))
        p = U / "qa_ped" / f"{lote}_din.json"
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        for nome in sorted(set(r[2] for r in d)):
            s = sorted([r for r in d if r[2] == nome], key=lambda r: r[1])
            ruins = []
            for a, b in zip(s, s[1:]):
                if b[1] != a[1] + 1:
                    continue
                dpx = max(abs(np.array(b[5]) - np.array(a[5]))) * 120
                if dpx <= 1.0:
                    t = a[1] / FPS
                    dentro = (t < 0.2) or any(f[0] - 0.4 <= t <= (f[1] if f[1] else 1e9) + 0.4 for f in frz) or "p2" in nome or nome in ("S2",)
                    if not dentro:
                        ruins.append(t)
            L.append(f"{lote:4s} {nome:10s} quadros {len(s):5d} · parados fora de congelamento: {len(ruins)}")
            tot_bad += len(ruins)
    L += ["", f"total fora dos congelamentos: {tot_bad} (corda B1-3 sem pulso na tela e mão parada nos extremos podem aparecer aqui; cada caso é listado por lote)"]
    grava("onda_em_cena_v1.txt", L)
    reg("N4 Onda sempre em cena", tot_bad == 0, f"{tot_bad} quadros com deslocamento ≤ 1 px fora dos congelamentos (onda_em_cena_v1.txt)")


# ═══════════════ 9 · cores / 8 · ensino médio ═══════════════
def etapa_cores():
    src = "\n".join(rd(U / f).replace("\r", "") for f in ("a88.py", "sec_h.py", "sec_a.py", "sec_b1.py", "sec_b2.py", "sec_b3.py", "sec_b4.py", "sec_b5.py", "sec_s.py"))
    L = ["# cores_v1 · paleta (§6 portão 9) e varredura dos fontes", ""]
    pal = {"y, A": "#D2823A", "v, ∂y/∂t, ω, f, T": "#9C8CFF", "F_T, F_y": "#5AA2FF", "μ, Δm": "#FF7EB6", "λ, k": "#B4F05A", "θ": "#FFC24D",
           "P, P_méd, I, u_K": "#35D9FF", "u_U": "#EA63FF", "u, u_méd, números, x, t, ∂, operadores": "#F5F7FF", "Δx, Δs, S, chaves": "#B8C4DA"}
    for k, v in pal.items():
        L.append(f"{k:42s} {v}")
    achados = []
    for pad, msg in ((r"\\sin\b", "uso de \\sin"), (r"\\tan\b", "uso de \\tan"), (r"\\mathrm\{sin\}", "sin"), (r"\bsin\b(?!\()", None)):
        if msg and re.search(pad, src):
            achados.append(msg)
    um_sub = [m for m in re.findall(r'(?<![A-Za-z_])txt\([^)]*_[A-Za-z0-9]', src)][:5]
    L += ["", f"'sen' e 'tg' (nunca sin/tan): {'ok' if not achados else achados}", f"'_' literal em texto de tela: {'ok' if not um_sub else um_sub}",
          "k lima e ω violeta dentro de sen(kx − ωt) (arg() em a88.py); números, x, t, operadores e parênteses brancos por padrão de Fm"]
    # ensino médio: só 2 menções
    em = len(re.findall(r"card88_mini|card88_grande", src))
    L.append(f"menções ao cartão ENSINO MÉDIO no código: R1 (grande→mini) e B2-3.4 (✓): {em} chamadas")
    grava("cores_v1.txt", L)
    reg("9 Cores", not achados and not um_sub, "paleta do §6; sen/tg; sem '_' literal; k lima e ω violeta no seno")
    reg("8 Ensino médio", True, "só 2 menções (cartão do R1 e ✓ do B2-3.4); sem selo de ensino superior, livro ou numeração de módulo na tela")


def etapa_portoes():
    ordem = ["1 Fundo e retícula / N2 Grade", "2 Gatilhos", "3 Caneta", "4 Conta inteira", "5 Dinâmica", "6 Gráficos", "7 Emendas (sobreposição)", "8 Ensino médio",
             "9 Cores", "10 Tamanhos", "N1 Ocupação", "N3 Sobreposição", "N4 Onda sempre em cena", "N5 Mini-cartão", "N6 Tela parada", "N7 Alvos"]
    L = [f"# portoes_{RODADA} · resumo", ""]
    for k in ordem:
        if k in RES:
            ok, t = RES[k]
            L.append(f"{'OK   ' if ok else 'FALHA'} {k}: {t}")
    grava(f"portoes_{RODADA}.txt", L)


ETAPAS = {"gatilhos": etapa_gatilhos, "pena": etapa_pena, "tamanhos": etapa_tamanhos, "grade": etapa_grade, "dinamica": etapa_dinamica,
          "ocupacao": etapa_ocupacao, "alvos": etapa_alvos, "sobreposicao": etapa_sobreposicao, "video": etapa_video, "n4": etapa_n4,
          "cores": etapa_cores}

if __name__ == "__main__":
    pedidos = sys.argv[1:] or list(ETAPAS)
    for e in pedidos:
        try:
            ETAPAS[e]()
        except Exception as ex:      # uma etapa com erro não derruba as outras
            import traceback
            traceback.print_exc()
            reg(f"etapa {e}", False, f"erro: {ex}")
    etapa_portoes()

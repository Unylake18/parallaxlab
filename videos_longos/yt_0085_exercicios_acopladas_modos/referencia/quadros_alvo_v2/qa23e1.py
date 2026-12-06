"""Quadros-alvo v1 do yt_0085 · FÍSICA II · EP. 13 · Exercícios do módulo: oscilações acopladas e modos normais.
Amostra em matplotlib (posição, tamanho, cor) em unidades do Manim (1 u = 120 px, origem no centro).
Aparatos desenhados em 2D aqui; no vídeo vão na camada Three.js ortográfica (mesmas posições). Curvas pelas fórmulas da verificação (118/118).
Uso: python3 qa23e1.py <pasta_saida> [prefixo ...]"""
import sys
from pathlib import Path
from scipy.integrate import solve_ivp
exec(open(Path(__file__).resolve().parent / "base23e1.py").read())
LIMA = "#B4F05A"; CONTA = "#2A3442"; GRADE = "#1A4A58"; AMB = "#FFC24D"
CORES = {"w": WH, "x": X, "1": X1, "2": X2, "v": VEL, "a": ACC, "f": FC, "k": KM, "m": MAS,
         "t": ANG, "g": GEO, "l": LIMA, "q": TURQ, "d": DIM}


def P(s):
    """mini-sintaxe: 'c:tex § c:tex'; c = chave de cor; tex começando com @ = palavra (Space Grotesk)."""
    out = []
    for tok in s.split("§"):
        tok = tok.strip()
        if not tok: continue
        c, tx = tok.split(":", 1)
        if tx.endswith("\\"): tx += " "
        out.append((tx, CORES[c]))
    return out


def coluna(ax, linhas, x=COLX, size=25, y0=0, ok=(), warn=(), mold=()):
    for i, s in enumerate(linhas):
        if s is None: continue
        y = LIN[i + y0]; xx = x
        if i in ok: T(ax, x, y, "✓", TURQ, size=size * .85); xx = x + .45
        if i in warn: T(ax, x, y, "⚠", AMB, size=size * .85); xx = x + .45
        x0, w = M(ax, xx, y - .12, P(s), size=size)
        if i in mold: moldura(ax, xx - .12, y - .36, xx + w + .12, y + .36)


def dados(ax, s, s2=None, x0=-7.2, x1=-0.6):
    h = .9 if s2 is None else 1.25; y1 = -2.6; y0 = y1 - h
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, h, boxstyle="round,pad=0,rounding_size=.08", fc=PANEL, ec=GEO, lw=1.0, alpha=.88, zorder=6))
    T(ax, x0 + .15, y1 - .16, "DADOS", GEO, size=10, z=7)
    M(ax, x0 + .2, y1 - .55, P(s), size=19, z=7)
    if s2: M(ax, x0 + .2, y1 - .98, P(s2), size=19, z=7)


def bloco(ax, xc, piso, s=.8, rot="m", cor=MAS):
    ax.add_patch(FancyBboxPatch((xc - s / 2, piso), s, s, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=cor, lw=2.2, zorder=5))
    if rot: M(ax, xc, piso + s / 2 - .1, [(rot, MAS)], size=18, ha="center", z=7)


def parede(ax, x, piso, h=1.3, lado=-1):
    ax.add_patch(Rectangle((x if lado > 0 else x - .16, piso), .16, h, color=STEEL, zorder=3))


def pendulos(ax, px, ytop, L, dx, mola_cor=KM, mola_lw=2.2, rot_k="\\kappa", r=.2, ls=None, teto=True, amp=.12):
    """px: x dos pivôs; L: comprimentos (u); dx: deslocamentos horizontais das bolinhas (u)."""
    if teto:
        ax.plot([min(px) - .8, max(px) + .8], [ytop, ytop], color=STEEL, lw=2.4, zorder=3)
        for xx in np.arange(min(px) - .8, max(px) + .8, .25):
            ax.plot([xx, xx + .15], [ytop, ytop + .15], color=STEEL, lw=1.2, zorder=3)
    bs = []
    for x0, L_, d in zip(px, L, dx):
        th = np.arcsin(np.clip(d / L_, -1, 1)); bx, by = x0 + L_ * np.sin(th), ytop - L_ * np.cos(th)
        ax.plot([x0, x0], [ytop, ytop - L_], color=WH, lw=1, ls=(0, (4, 4)), alpha=.35, zorder=2)
        ax.plot([x0, bx], [ytop, by], color=GEO, lw=1.8, zorder=3)
        ax.add_patch(Circle((bx, by), r, fc=BLOCO, ec=MAS, lw=2.0, zorder=5)); bs.append((bx, by))
    (x1_, y1_), (x2_, y2_) = bs
    yy = (y1_ + y2_) / 2
    mola(ax, x1_ + r, x2_ - r, yy, n=8, amp=amp, cor=mola_cor, lw=mola_lw)
    if rot_k: M(ax, (x1_ + x2_) / 2, yy + .3, [(rot_k, KM)], size=20, ha="center")
    return bs


def eixo_t(ax, ox, oy, L, h, roty, rot="t"):
    eixos(ax, ox, oy, L, h=h, rot=rot, roty=roty)


def plano(ax, ox, oy, half, angs=(45, -45), cores=(TURQ, TURQ), lbl=True, traj=None, pt=None, arco_t=None):
    ax.add_patch(Rectangle((ox - half, oy - half), 2 * half, 2 * half, fc=PANEL, ec=GRADE, lw=1, alpha=.7, zorder=2))
    for i in range(-int(half * 2), int(half * 2) + 1):
        v = i / 2
        if abs(v) < half:
            ax.plot([ox + v] * 2, [oy - half, oy + half], color=GRADE, lw=.7, zorder=2)
            ax.plot([ox - half, ox + half], [oy + v] * 2, color=GRADE, lw=.7, zorder=2)
    seta(ax, ox - half, oy, 2 * half + .2, 0, DIM, lw=1.4, hw=.15, hl=.3); seta(ax, ox, oy - half, 0, 2 * half + .2, DIM, lw=1.4, hw=.15, hl=.3)
    if lbl:
        M(ax, ox + half + .35, oy - .12, [("x_1", X1)], size=18); M(ax, ox + .1, oy + half + .3, [("x_2", X2)], size=18)
    for a, c in zip(angs, cores):
        r_ = half * 1.05; ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a))
        ax.plot([ox - r_ * ca, ox + r_ * ca], [oy - r_ * sa, oy + r_ * sa], color=c, lw=1.6, alpha=.9, zorder=3)
    if traj is not None:
        ax.plot(ox + traj[0], oy + traj[1], color=X, lw=1.4, alpha=.85, zorder=4)
    if pt is not None:
        ax.add_patch(Circle((ox + pt[0], oy + pt[1]), .07, color=WH, zorder=6))
    if arco_t:
        a0, a1 = arco_t; ax.add_patch(Arc((ox, oy), 1.0, 1.0, theta1=a0, theta2=a1, color=ANG, lw=1.6, zorder=5))
        M(ax, ox + .7 * np.cos(np.radians((a0 + a1) / 2)) + .1, oy + .7 * np.sin(np.radians((a0 + a1) / 2)) - .1, [("\\theta", ANG)], size=17)


def molecula(ax, xs, y, rs, rots, molas=True, cores_b=None, sinais=None, size=18):
    for i in range(len(xs) - 1):
        if molas: mola(ax, xs[i] + rs[i], xs[i + 1] - rs[i + 1], y, n=6, amp=.09, lw=2.0)
    for i, (x_, r_, t_) in enumerate(zip(xs, rs, rots)):
        ax.add_patch(Circle((x_, y), r_, fc=BLOCO, ec=(cores_b[i] if cores_b else MAS), lw=2.2, zorder=5))
        if t_: T(ax, x_, y, t_, WH, size=size * r_ / .3, ha="center", z=7)
        if sinais: T(ax, x_, y + r_ + .2, sinais[i], WH, size=15, ha="center", z=7)


def ir(ax, x0, x1, y, amp=.2, lam=.9, cor=LIMA, lw=2.2, alpha=1):
    xx = np.linspace(x0, x1, 600); ax.plot(xx, y + amp * np.sin(2 * np.pi * (xx - x0) / lam), color=cor, lw=lw, alpha=alpha, zorder=4)


def suportes(ax, x0, x1, y, h=.9):
    for xx, sg in ((x0, -1), (x1, 1)):
        ax.add_patch(Rectangle((xx if sg > 0 else xx - .16, y - h), .16, 2 * h, color=STEEL, zorder=3))


def corda(ax, ys, x0=-7.0, x1=-1.0, y=1.5, r=.13, sup=True, lw=2.0, amp_lbl=True, destaque=None):
    N = len(ys); xs = np.linspace(x0, x1, N + 2); yy = np.r_[0, ys, 0] + y
    if sup: suportes(ax, x0, x1, y, h=.9 if r >= .1 else .4)
    ax.plot([x0, x1], [y, y], color=WH, lw=1.0, ls=(0, (4, 4)), alpha=.35, zorder=2)
    ax.plot(xs, yy, color=STEEL, lw=lw, zorder=4)
    if destaque is not None:
        j = destaque; ax.plot(xs[j:j + 2], yy[j:j + 2], color=TURQ, lw=3.2, zorder=4)
        ax.plot([(xs[j] + xs[j + 1]) / 2] * 2, [y - .45, y + .45], color=GEO, lw=1, ls=(0, (3, 3)), zorder=3)
    rr = r if N < 20 else max(.045, r * 12 / N)
    for xx, y_ in zip(xs[1:-1], yy[1:-1]):
        ax.add_patch(Circle((xx, y_), rr, fc=CONTA, ec=MAS, lw=1.8 if N < 20 else 1.0, zorder=5))
    if amp_lbl and sup: T(ax, (x0 + x1) / 2, y + 1.05, "ALTURA AMPLIADA 3×", GEO, size=11, ha="center", bold=False, alpha=.8)
    return xs[1:-1], yy[1:-1]


def bancada3(ax, x1=0.0, x2=0.0, piso=1.2, ox=-7.2, L=6.6, s=.75, kap_fino=False):
    """bancada parede–k–m–κ–m–k–parede; x1, x2 em u (deslocamentos desenhados)."""
    ax.plot([ox, ox + L], [piso, piso], color=STEEL, lw=2.2, zorder=3)
    parede(ax, ox, piso, lado=-1); parede(ax, ox + L, piso, lado=1)
    e1, e2 = ox + L / 3, ox + 2 * L / 3; b1, b2 = e1 + x1, e2 + x2; yc = piso + s / 2
    mola(ax, ox, b1 - s / 2, yc, n=8, amp=.12); mola(ax, b2 + s / 2, ox + L, yc, n=8, amp=.12)
    mola(ax, b1 + s / 2, b2 - s / 2, yc, n=8, amp=.12, cor=KM, lw=1.3 if kap_fino else 2.4)
    for b in (b1, b2): bloco(ax, b, piso, s)
    for e in (e1, e2): ax.plot([e] * 2, [piso - .2, piso + s + .25], color=WH, lw=1, ls=(0, (4, 4)), alpha=.6, zorder=2)
    M(ax, (ox + b1 - s / 2) / 2, yc + .35, [("k", KM)], size=19, ha="center")
    M(ax, (b1 + b2) / 2, yc + .35, [("\\kappa", KM)], size=19, ha="center")
    M(ax, (b2 + s / 2 + ox + L) / 2, yc + .35, [("k", KM)], size=19, ha="center")
    return b1, b2


def barra(ax, x, y0, h, cor=WH, w=.35, rot=None, z=5):
    ax.add_patch(Rectangle((x - w / 2, y0), w, h, fc=cor, alpha=.85, zorder=z))
    if rot: T(ax, x, y0 - .22, rot, GEO, size=12, ha="center")


W = "\\omega"
# ═══════════════ 01 H1 ═══════════════
fig, ax = tela(None)
T(ax, 0, 3.05, "POR QUE O CO₂ SEGURA O INFRAVERMELHO E O N₂ NÃO?", WH, size=26, ha="center")
molecula(ax, [-5.0, -4.0], .3, [.3, .3], ["N", "N"]); T(ax, -4.5, -.5, "N₂", WH, size=22, ha="center")
molecula(ax, [-.5, .5], .3, [.3, .3], ["O", "O"]); T(ax, 0, -.5, "O₂", WH, size=22, ha="center")
molecula(ax, [3.1, 4.5 + .25, 5.9], .3, [.3, .24, .3], ["O", "C", "O"]); T(ax, 4.5, -.5, "CO₂", WH, size=22, ha="center")
seta(ax, 4.75, .85, .5, 0, X, lw=2); seta(ax, 3.1, .85, -.35, 0, X, lw=2); seta(ax, 5.9, .85, -.35, 0, X, lw=2)
ir(ax, -7.6, 7.6, -1.6, amp=.22, lam=1.0)
ir(ax, 6.2, 7.6, -1.6, amp=.12, lam=1.0, cor=WH, alpha=0)  # (a onda depois do CO₂ é mais baixa: ver handoff)
T(ax, -6.9, -1.15, "INFRAVERMELHO  λ ≈ 4 μm", LIMA, size=14)
T(ax, 0, -2.6, "SÓ O CO₂ RESPONDE", WH, size=24, ha="center")
T(ax, 6.6, .3, "AMPLITUDE\nAMPLIADA", GEO, size=10, bold=False)
salvar(fig, "01_H1_pergunta.jpg")

# ═══════════════ 02 A1 ═══════════════
fig, ax = tela(None)
ax.imshow(np.asarray(LOGO), extent=(-2.0, 2.0, 2.2, 2.2 + 4.0 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, 1.55, "FÍSICA II · EP. 13", TURQ, size=20, ha="center")
T(ax, 0, .9, "EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS", WH, size=30, ha="center")
T(ax, -6.6, .1, "NESTE VÍDEO:", GEO, size=16)
et = [["DOIS CARRINHOS", "LER A SOLUÇÃO", "O EMPURRÃO", "A TROCA", "OS DESAFINADOS"],
      ["A RAZÃO ÁUREA", "AS 4 CONTAS", "O PIANO", "O PÊNDULO PARADO", "O CO₂"]]
for r_, fila in enumerate(et):
    for c_, e in enumerate(fila):
        x_ = -5.6 + 2.8 * c_; y_ = -.55 - .75 * r_
        ax.add_patch(FancyBboxPatch((x_ - 1.3, y_ - .27), 2.6, .54, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.2, zorder=6))
        T(ax, x_, y_, e, WH, size=15, ha="center", z=7)
for i, (e, ok_) in enumerate((("MHS", True), ("AMORTECIDAS E FORÇADAS", True), ("ACOPLADAS", False))):
    x_ = -5.0 + 3.6 * i
    ax.add_patch(FancyBboxPatch((x_ - 1.6, -2.75), 3.2, .5, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=TURQ if ok_ else WH, lw=1.4, zorder=6))
    T(ax, x_, -2.5, ("✓ " if ok_ else "") + e, TURQ if ok_ else WH, size=14, ha="center", z=7)
seta(ax, 3.9, -2.5, .9, 0, GEO, lw=1.6, hw=.18, hl=.35)
T(ax, 6.2, -2.5, "ONDAS MECÂNICAS", GEO, size=14, ha="center", alpha=.6)
salvar(fig, "02_A1_titulo.jpg")

# ═══════════════ 03 H2 ═══════════════
fig, ax = tela("A RECEITA")
ax.add_patch(FancyBboxPatch((-6.6, -2.8), 13.2, 5.4, boxstyle="round,pad=0,rounding_size=.15", fc=PANEL, ec=GEO, lw=1.2, alpha=.95, zorder=5))
tt = np.linspace(0, 2.6, 300)
ax.plot(-6.0 + tt, 1.3 + .55 * np.sin(2.2 * tt), color=X, lw=2.6, zorder=6)
t0 = 1.43; y0_ = 1.3 + .55 * np.sin(2.2 * t0); sl = .55 * 2.2 * np.cos(2.2 * t0)
ax.plot([-6.0 + t0 - .45, -6.0 + t0 + .45], [y0_ - .45 * sl, y0_ + .45 * sl], color=VEL, lw=2, zorder=7)
M(ax, -4.6, 2.05, P("x:\\dot{x} § w:= § w:dx/dt"), size=26, z=7); T(ax, -4.6, 1.55, "UM PONTO: VELOCIDADE", VEL, size=13, z=7)
ax.plot(.2 + tt, 1.3 + .55 * np.sin(2.2 * tt), color=X, lw=2.6, zorder=6)
ax.add_patch(Arc((.2 + 2.14, 1.3 - .55 + .35), .7, .7, theta1=200, theta2=340, color=ACC, lw=2, zorder=7))
M(ax, 3.0, 2.05, P("x:\\ddot{x} § w:= § w:d^2x/dt^2"), size=26, z=7); T(ax, 3.0, 1.55, "DOIS PONTOS: ACELERAÇÃO", ACC, size=13, z=7)
rec = ["ESCREVA AS EQUAÇÕES: UMA POR MASSA", "ACHE OS MODOS: SOMA E DIFERENÇA, OU O DETERMINANTE",
       "MONTE A SOLUÇÃO: SOMA DOS MODOS + CONDIÇÕES INICIAIS", "CONFERE: SUBSTITUI, CASO-LIMITE, PLAUSIBILIDADE"]
for i, r_ in enumerate(rec):
    y_ = .45 - .75 * i
    ax.add_patch(Circle((-5.8, y_), .24, fc="#081A22", ec=TURQ, lw=1.8, zorder=7)); T(ax, -5.8, y_, str(i + 1), TURQ, size=15, ha="center", z=8)
    T(ax, -5.3, y_, r_, WH, size=21, z=7)
salvar(fig, "03_H2_receita.jpg")

# ═══════════════ 04 E1 ═══════════════
fig, ax = tela("EXERCÍCIO 1 · DOIS CARRINHOS E UMA MOLA")
p1 = 1.4; ax.plot([-7.2, -0.6], [p1, p1], color=STEEL, lw=2.2); parede(ax, -7.2, p1)
mola(ax, -7.2, -4.4, p1 + .35, n=9, amp=.12); bloco(ax, -4.0, p1)
p2 = -.6; ax.plot([-7.2, -0.6], [p2, p2], color=STEEL, lw=2.2)
bloco(ax, -5.6, p2); bloco(ax, -2.2, p2); mola(ax, -5.2, -2.6, p2 + .35, n=10, amp=.12, cor=KM)
ax.add_patch(Circle((-3.9, p2 + .35), .07, color=WH, zorder=6))
seta(ax, -5.6, p2 + 1.2, -.6, 0, X, lw=2); seta(ax, -2.2, p2 + 1.2, .6, 0, X, lw=2)
seta(ax, -3.9, p2 - .45, 1.0, 0, VEL, lw=2.2); M(ax, -2.7, p2 - .58, P("v:v_{CM}"), size=17)
M(ax, -5.8, p1 + 1.2, P("k:k"), size=19, ha="center"); M(ax, -3.9, p2 + .75, P("k:k"), size=19, ha="center")
dados(ax, "m:m § w:=0{,}50\\ \\mathrm{kg} § g:@(CADA)   § k:k § w:=8{,}0\\ \\mathrm{N/m} § g:@  TRILHO SEM ATRITO")
coluna(ax, ["g:@PAREDE: § m:m § x:\\ddot{x} § w:= § k:-k § x:x § w:\\Rightarrow § v:\\omega § w:=\\sqrt{8{,}0/0{,}50}=4{,}0\\ \\mathrm{rad/s}",
            "v:T § w:=2\\pi/4{,}0=1{,}57\\ \\mathrm{s}",
            "m:m § 1:\\ddot{x}_1 § w:= § k:+k § w:( § 2:x_2 § w:- § 1:x_1 § w:)\\ ;\\ § m:m § 2:\\ddot{x}_2 § w:= § k:-k § w:( § 2:x_2 § w:- § 1:x_1 § w:)",
            "g:@SOMA: § m:m § w:( § 1:\\ddot{x}_1 § w:+ § 2:\\ddot{x}_2 § w:)=0 § g:@ CENTRO DE MASSA NÃO ACELERA",
            "x:u § w:= § 2:x_2 § w:- § 1:x_1 § w:\\ \\Rightarrow\\ § x:\\ddot{u} § w:= § w:-(2 § k:k § w:/ § m:m § w:) § x:u",
            "v:\\omega § w:=\\sqrt{32}=5{,}66\\ \\mathrm{rad/s}\\ \\Rightarrow\\ § v:T § w:=1{,}11\\ \\mathrm{s}",
            "v:T § w:_{par}/ § v:T § w:_{parede}=0{,}707=1/\\sqrt{2} § g:@  DOIS MODOS: ω = 0 E 5,66"], size=22, ok=(6,), mold=(5,))
salvar(fig, "04_E1_carrinhos.jpg")

# ═══════════════ 05 E2-1 ═══════════════
fig, ax = tela("EXERCÍCIO 2 · LER A SOLUÇÃO")
bancada3(ax, x1=.75, x2=.25, piso=1.3)
tt = np.linspace(0, 2 * np.pi / 4, 400); X1t = (2 * np.cos(4 * tt) + np.cos(8 * tt)) / 3 * 1.1; X2t = (2 * np.cos(4 * tt) - np.cos(8 * tt)) / 3 * 1.1
plano(ax, -5.0, -1.0, 1.25, traj=(X1t, X2t), pt=(1.1, 1.1 / 3))
seta(ax, -5.0, -1.0, 2 / 3 * 1.1, 2 / 3 * 1.1, TURQ, lw=1.8, hw=.12, hl=.25); seta(ax, -5.0 + 2 / 3 * 1.1, -1.0 + 2 / 3 * 1.1, 1.1 / 3, -1.1 / 3, AMB, lw=1.8, hw=.12, hl=.25)
T(ax, -3.3, -.1, "EM FASE 2 cm", TURQ, size=12); T(ax, -3.3, -.45, "OPOSIÇÃO 1 cm", AMB, size=12)
dados(ax, "1:x_1 § w:=2\\cos 4t+\\cos 8t \\quad § 2:x_2 § w:=2\\cos 4t-\\cos 8t", "g:@(cm; t em s) · § m:m § w:=0{,}50\\ \\mathrm{kg} § g:@ · ACHE: INÍCIO, § k:k § g:@, § k:\\kappa")
coluna(ax, ["w:t=0: § 1:x_1(0) § w:=2+1=3\\ \\mathrm{cm}\\ ;\\ § 2:x_2(0) § w:=2-1=1\\ \\mathrm{cm}",
            "v:\\dot{x}_1 § w:=dx_1/dt=-8\\mathrm{sen}\\, 4t-8\\mathrm{sen}\\, 8t\\ \\Rightarrow\\ § v:\\dot{x}_1(0) § w:=0",
            "a:\\ddot{x}_1 § w:=-32\\cos 4t-64\\cos 8t",
            "g:@“2 cos 4t” IGUAL NOS DOIS: EM FASE, § v:\\omega_1 § w:=4{,}0\\ \\mathrm{rad/s}",
            "g:@“cos 8t” COM SINAL TROCADO: OPOSIÇÃO, § v:\\omega_2 § w:=8{,}0\\ \\mathrm{rad/s}",
            "k:k § w:= § m:m § v:\\omega_1^2 § w:=0{,}50\\cdot 16=8{,}0\\ \\mathrm{N/m}",
            "w:0{,}50\\cdot 64=8{,}0+2 § k:\\kappa § w:\\ \\Rightarrow\\ § k:\\kappa § w:=(32-8{,}0)/2=12\\ \\mathrm{N/m}",
            "g:@SUBSTITUI: § w:(-16+16)\\cos 4t+(-32+8+24)\\cos 8t=0"],
       size=21, ok=(7,), mold=(5, 6))
salvar(fig, "05_E2-1_ler.jpg")

# ═══════════════ 06 E2-2 ═══════════════
fig, ax = tela("EXERCÍCIO 2 · A ENERGIA DE CADA MODO")
bancada3(ax, x1=.75, x2=.25, piso=1.4)
for k_, (lbl, d1, d2, h) in enumerate((("EM FASE: 2 cm, 2 cm", .3, .3, 1.0), ("EM OPOSIÇÃO: 1 cm, −1 cm", .15, -.15, 1.0))):
    ox = -7.2 + 3.5 * k_
    bancada3(ax, x1=d1, x2=d2, piso=-1.3, ox=ox, L=3.0, s=.45)
    T(ax, ox + 1.5, -.2, lbl, GEO, size=12, ha="center")
    barra(ax, ox + 1.5, -2.2, .4, rot="3,2 mJ")
dados(ax, "w:@NO INÍCIO TUDO PARADO: A ENERGIA ESTÁ NAS TRÊS MOLAS")
coluna(ax, ["g:@t = 0: § w:E=\\frac{1}{2} § k:k § 1:x_1^2 § w:+\\frac{1}{2} § k:k § 2:x_2^2 § w:+\\frac{1}{2} § k:\\kappa § w:( § 1:x_1 § w:- § 2:x_2 § w:)^2",
            "w:E=\\frac{1}{2}8(0{,}03)^2+\\frac{1}{2}8(0{,}01)^2+\\frac{1}{2}12(0{,}02)^2=3{,}6+0{,}4+2{,}4=6{,}4\\ \\mathrm{mJ}",
            "g:@SÓ EM FASE (2 ; 2 cm): § w:2\\cdot\\frac{1}{2}8(0{,}02)^2+0=3{,}2\\ \\mathrm{mJ}",
            "g:@SÓ OPOSIÇÃO (1 ; −1 cm): § w:2\\cdot\\frac{1}{2}8(0{,}01)^2+\\frac{1}{2}12(0{,}02)^2=0{,}8+2{,}4=3{,}2\\ \\mathrm{mJ}",
            "w:3{,}2+3{,}2=6{,}4\\ \\mathrm{mJ} § g:@  CADA MODO GUARDA A SUA ENERGIA",
            "v:\\omega_2 § w:/ § v:\\omega_1 § w:=2\\ \\Rightarrow § g:@ TUDO SE REPETE A CADA § w:2\\pi/4{,}0=1{,}57\\ \\mathrm{s}"],
       size=21, ok=(5,), mold=(4,))
salvar(fig, "06_E2-2_energia.jpg")

# ═══════════════ 07 E3-1 ═══════════════
fig, ax = tela("EXERCÍCIO 3 · O EMPURRÃO")
bancada3(ax, x1=0, x2=0, piso=1.3)
seta(ax, 1.4 - 7.2 + 4.4 + .4, 2.4, .8, 0, VEL, lw=2.4); M(ax, -1.45, 2.5, P("v:v"), size=20)
eixos(ax, -7.0, -1.4, 6.0, h=.9, rot="t", roty=(("x", X),))
tt = np.linspace(0, 6.0, 600); w1, w2 = 2.0, 4.0
ax.plot(-7.0 + tt, -1.4 + .8 * (np.sin(w1 * tt) / w1 - np.sin(w2 * tt) / w2) * 1.6, color=X1, lw=2.4)
ax.plot(-7.0 + tt, -1.4 + .8 * (np.sin(w1 * tt) / w1 + np.sin(w2 * tt) / w2) * 1.6, color=X2, lw=2.4)
M(ax, -.9, -.6, P("1:x_1"), size=17); M(ax, -.9, -1.0, P("2:x_2"), size=17)
dados(ax, "g:@MASSAS § m:m § g:@ · MOLAS § k:k § g:@ E § k:\\kappa § g:@ · EM t = 0: NO EQUILÍBRIO, BLOCO 2 COM § v:v")
coluna(ax, ["1:x_1(0) § w:= § 2:x_2(0) § w:=0\\ ;\\ § v:\\dot{x}_1(0) § w:=0\\ ;\\ § v:\\dot{x}_2(0) § w:= § v:v",
            "1:q_1 § w:=( § 1:x_1 § w:+ § 2:x_2 § w:)/2\\ ;\\ § 2:q_2 § w:=( § 1:x_1 § w:- § 2:x_2 § w:)/2\\ \\Rightarrow\\ § 1:\\ddot{q}_1 § w:=- § v:\\omega_1^2 § 1:q_1",
            "v:\\dot{q}_1(0) § w:=(0+ § v:v § w:)/2= § v:v § w:/2\\ ;\\ § v:\\dot{q}_2(0) § w:=- § v:v § w:/2",
            "1:q_1 § w:=( § v:v § w:/2 § v:\\omega_1 § w:)\\mathrm{sen}\\, § v:\\omega_1 § w:t\\ ;\\ § 2:q_2 § w:=-( § v:v § w:/2 § v:\\omega_2 § w:)\\mathrm{sen}\\, § v:\\omega_2 § w:t",
            "1:x_1 § w:= § 1:q_1 § w:+ § 2:q_2 § w:=( § v:v § w:/2)[\\mathrm{sen}\\, § v:\\omega_1 § w:t/ § v:\\omega_1 § w:-\\mathrm{sen}\\, § v:\\omega_2 § w:t/ § v:\\omega_2 § w:]",
            "2:x_2 § w:= § 1:q_1 § w:- § 2:q_2 § w:=( § v:v § w:/2)[\\mathrm{sen}\\, § v:\\omega_1 § w:t/ § v:\\omega_1 § w:+\\mathrm{sen}\\, § v:\\omega_2 § w:t/ § v:\\omega_2 § w:]",
            "v:\\dot{x}_1(0) § w:=( § v:v § w:/2)(1-1)=0\\ ;\\ § v:\\dot{x}_2(0) § w:=( § v:v § w:/2)(1+1)= § v:v"],
       size=21, ok=(6,), mold=(4, 5))
salvar(fig, "07_E3-1_empurrao.jpg")

# ═══════════════ 08 E3-2 ═══════════════
fig, ax = tela("EXERCÍCIO 3 · O EMPURRÃO NOS PÊNDULOS")
bs = pendulos(ax, [-5.2, -2.6], 3.0, [2.2, 2.2], [0, .25])
seta(ax, bs[1][0] + .25, bs[1][1], .7, 0, VEL, lw=2.2); M(ax, bs[1][0] + 1.05, bs[1][1] - .1, P("v:v"), size=18)
M(ax, -5.5, 2.0, P("g:l"), size=18)
eixos(ax, -7.0, -1.5, 6.0, h=.8, rot="t", roty=(("x", X),))
tt = np.linspace(0, 6.0, 800)
ax.plot(-7.0 + tt, -1.5 + .55 * (1.13 * np.sin(3.2 * tt) - .34 * np.sin(10.7 * tt)), color=X1, lw=2.2)
ax.plot(-7.0 + tt, -1.5 + .55 * (1.13 * np.sin(3.2 * tt) + .34 * np.sin(10.7 * tt)), color=X2, lw=2.2)
dados(ax, "m:m § w:=250\\ \\mathrm{g} § g:@ · § g:l § w:=0{,}50\\ \\mathrm{m} § g:@ · § k:\\kappa § w:=25\\ \\mathrm{N/m} § g:@ · § v:v § w:=10\\ \\mathrm{cm/s} § g:@ NO 2")
coluna(ax, ["g:@PÊNDULO: § m:m § x:\\ddot{x} § w:=-( § m:m § a:g § w:/ § g:l § w:) § x:x § g:@  A GRAVIDADE É A MOLA DA PAREDE",
            "k:k_g § w:= § m:m § a:g § w:/ § g:l § w:=0{,}25\\cdot 9{,}8/0{,}50=4{,}9\\ \\mathrm{N/m}",
            "v:\\omega_1^2 § w:= § a:g § w:/ § g:l § w:=19{,}6\\ \\Rightarrow\\ § v:\\omega_1 § w:=4{,}43\\ \\mathrm{rad/s}",
            "v:\\omega_2^2 § w:=19{,}6+2\\cdot 25/0{,}25=219{,}6\\ \\Rightarrow\\ § v:\\omega_2 § w:=14{,}8\\ \\mathrm{rad/s}",
            "v:v § w:/2 § v:\\omega_1 § w:=1{,}13\\ \\mathrm{cm}\\ ;\\ § v:v § w:/2 § v:\\omega_2 § w:=0{,}34\\ \\mathrm{cm}",
            "1:x_1 § w:=1{,}13\\mathrm{sen}\\, 4{,}43t-0{,}34\\mathrm{sen}\\, 14{,}8t\\ \\ (\\mathrm{cm})",
            "2:x_2 § w:=1{,}13\\mathrm{sen}\\, 4{,}43t+0{,}34\\mathrm{sen}\\, 14{,}8t\\ \\ (\\mathrm{cm})",
            "w:(1{,}13+0{,}34)/50=0{,}029\\ \\mathrm{rad}\\approx 1{,}7^\\circ § g:@  ÂNGULO PEQUENO"],
       size=21, ok=(7,), mold=(5, 6))
salvar(fig, "08_E3-2_pendulos.jpg")

# ═══════════════ 09 E4-1 ═══════════════
fig, ax = tela("EXERCÍCIO 4 · A TROCA: SOMA VIRA PRODUTO")
pendulos(ax, [-5.2, -2.6], 3.0, [2.0, 2.0], [.5, .05], mola_lw=1.2, amp=.08)
w1, w2 = 4.427, 4.604; dw = w2 - w1; wm = (w1 + w2) / 2; sc = 6.0 / 40
tt = np.linspace(0, 40, 4000)
for oy, f_, c_, lb in ((-.75, lambda t: np.cos(dw * t / 2) * np.cos(wm * t), X1, "x_1"), (-2.0, lambda t: np.sin(dw * t / 2) * np.sin(wm * t), X2, "x_2")):
    eixos(ax, -7.0, oy, 6.1, h=.5, rot=None, roty=((lb, c_),))
    ax.plot(-7.0 + tt * sc, oy + .45 * f_(tt), color=c_, lw=1.0)
    env = np.abs(np.cos(dw * tt / 2)) if lb == "x_1" else np.abs(np.sin(dw * tt / 2))
    ax.plot(-7.0 + tt * sc, oy + .45 * env, color=c_, lw=1.6, ls=(0, (4, 3)))
dados(ax, "m:m § w:=250\\ \\mathrm{g} § g:@ · § g:l § w:=0{,}50\\ \\mathrm{m} § g:@ · § k:\\kappa § w:=0{,}20\\ \\mathrm{N/m}", "1:x_1(0) § w:=5\\ \\mathrm{cm} § g:@, § 2:x_2(0) § w:=0 § g:@ · SOLTOS DO REPOUSO")
coluna(ax, ["1:q_1(0) § w:= § 2:q_2(0) § w:=2{,}5\\ \\mathrm{cm} § g:@ PARADOS ⇒ COSSENO",
            "v:\\omega_1 § w:=\\sqrt{19{,}6}=4{,}43\\ ;\\ § v:\\omega_2 § w:=\\sqrt{19{,}6+2\\cdot 0{,}20/0{,}25}=\\sqrt{21{,}2}=4{,}60",
            "1:x_1 § w:=2{,}5(\\cos § v:\\omega_1 § w:t+\\cos § v:\\omega_2 § w:t)\\ ;\\ § 2:x_2 § w:=2{,}5(\\cos § v:\\omega_1 § w:t-\\cos § v:\\omega_2 § w:t)",
            "w:\\cos a+\\cos b=2\\cos\\frac{a+b}{2}\\cos\\frac{a-b}{2}",
            "1:x_1 § w:=5\\cos( § v:\\Delta\\omega § w:t/2)\\cos § v:\\bar{\\omega} § w:t\\ ;\\ § 2:x_2 § w:=5\\mathrm{sen}\\,( § v:\\Delta\\omega § w:t/2)\\mathrm{sen}\\, § v:\\bar{\\omega} § w:t",
            "v:\\bar{\\omega} § w:=4{,}52\\ \\mathrm{rad/s}\\ ;\\ § v:\\Delta\\omega § w:= § v:\\omega_2 § w:- § v:\\omega_1 § w:=0{,}177\\ \\mathrm{rad/s}",
            "w:t=0: § 1:x_1 § w:=5\\cdot 1\\cdot 1=5\\ \\mathrm{cm}\\ ;\\ § 2:x_2 § w:=5\\cdot 0=0"],
       size=21, ok=(6,), mold=(4,))
salvar(fig, "09_E4-1_soma_produto.jpg")

# ═══════════════ 10 E4-2 ═══════════════
fig, ax = tela("EXERCÍCIO 4 · QUANTO TEMPO E PARA ONDE VAI A ENERGIA")
pendulos(ax, [-5.2, -2.6], 3.0, [2.0, 2.0], [.05, .5], mola_lw=1.2, amp=.08)
for oy, f_, c_, lb in ((.0, lambda t: np.cos(dw * t / 2) * np.cos(wm * t), X1, "x_1"), (-1.3, lambda t: np.sin(dw * t / 2) * np.sin(wm * t), X2, "x_2")):
    eixos(ax, -7.0, oy, 4.6, h=.5, rot=None, roty=((lb, c_),))
    ax.plot(-7.0 + tt * 4.5 / 40, oy + .45 * f_(tt), color=c_, lw=.9)
chave_h(ax, -7.0, -7.0 + np.pi / dw * 4.5 / 40, -2.0, VEL, lbl_parts=P("v:\\pi/\\Delta\\omega"), cima=False, size=17)
for i, (lb, f_) in enumerate((("E₁", lambda t: np.cos(dw * t / 2) ** 2), ("E₂", lambda t: np.sin(dw * t / 2) ** 2))):
    barra(ax, -1.7 + .6 * i, -2.1, 1.8 * f_(12.0), rot=lb)
ax.plot([-2.1, -.8], [-.3, -.3], color=GEO, lw=1, ls=(0, (3, 3))); T(ax, -.75, -.3, "E", GEO, size=12)
dados(ax, "w:E_1+E_2\\approx 6{,}1\\ \\mathrm{mJ} § g:@  SEMPRE A MESMA SOMA")
coluna(ax, ["1:x_1 § g:@ PARA QUANDO § w:\\cos( § v:\\Delta\\omega § w:t/2)=0\\ \\Rightarrow\\ t=\\pi/ § v:\\Delta\\omega",
            "w:t=\\pi/0{,}177=17{,}7\\ \\mathrm{s}",
            "g:@UM BALANÇO: § w:2\\pi/ § v:\\bar{\\omega} § w:=1{,}39\\ \\mathrm{s}\\ \\Rightarrow\\ 17{,}7/1{,}39\\approx 13 § g:@ BALANÇOS",
            "w:E_1\\approx E\\cos^2( § v:\\Delta\\omega § w:t/2)\\ ;\\ E_2\\approx E\\mathrm{sen}^2\\,( § v:\\Delta\\omega § w:t/2)\\ ;\\ E=\\frac{1}{2} § k:k_g § x:A^2 § w:=6{,}1\\ \\mathrm{mJ}",
            "v:\\omega_2 § w:= § v:\\omega_1 § w:<R § w:1+2 § k:\\kappa § w:/ § m:m § v:\\omega_1^2 § w:R> § w:\\approx § v:\\omega_1 § w:(1+ § k:\\kappa § w:/ § m:m § v:\\omega_1^2 § w:)",
            "v:\\Delta\\omega § w:\\approx( § k:\\kappa § w:/ § m:m § w:)/ § v:\\omega_1 § w:=0{,}8/4{,}43=0{,}181\\ \\mathrm{rad/s}",
            "g:@ATALHO ERRA 2 % · IDA E VOLTA: § w:2\\pi/ § v:\\Delta\\omega § w:=35{,}5\\ \\mathrm{s}",
            "g:@BATIMENTO: § v:f § w:= § v:f_2 § w:- § v:f_1 § w:=1/35{,}5=0{,}028\\ \\mathrm{Hz}"],
       size=21, ok=(6,), mold=(1,))
salvar(fig, "10_E4-2_energia.jpg")

# ═══════════════ 11 E5-1 ═══════════════
fig, ax = tela("EXERCÍCIO 5 · OS DESAFINADOS: MODOS TORTOS")
pendulos(ax, [-5.2, -2.6], 3.0, [1.7, 1.85], [.35, 0], mola_lw=1.2, amp=.08)
ax.plot([-2.0, -2.0], [3.0 - 1.7, 3.0 - 1.85], color=GEO, lw=1.4); T(ax, -1.9, 1.15, "+4,4 cm", GEO, size=12)
plano(ax, -4.6, -1.15, 1.25, angs=(67.5, -22.5), cores=(TURQ, AMB), arco_t=(-22.5, 0))
for a in (45, -45):
    ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); ax.plot([-4.6 - 1.2 * ca, -4.6 + 1.2 * ca], [-1.15 - 1.2 * sa, -1.15 + 1.2 * sa], color=GEO, lw=1, ls=(0, (3, 3)), alpha=.6)
T(ax, -4.0, .25, "LENTO", TURQ, size=12); T(ax, -3.15, -1.7, "RÁPIDO", AMB, size=12)
dados(ax, "g:l_1 § w:=50{,}0\\ \\mathrm{cm} § g:@ · § g:l_2 § w:=54{,}4\\ \\mathrm{cm} § g:@ · § m:m § w:=250\\ \\mathrm{g} § g:@ · § k:\\kappa § w:=0{,}20\\ \\mathrm{N/m}", "w:c= § k:\\kappa § w:/ § m:m § w:=0{,}20/0{,}25=0{,}8\\ \\mathrm{s^{-2}}", x0=-7.2, x1=-.4)
coluna(ax, ["1:\\ddot{x}_1 § w:=-( § a:g § w:/ § g:l_1 § w:+c) § 1:x_1 § w:+c § 2:x_2 § w:\\ ;\\ § 2:\\ddot{x}_2 § w:=-( § a:g § w:/ § g:l_2 § w:+c) § 2:x_2 § w:+c § 1:x_1",
            "v:\\Omega_1^2 § w:= § a:g § w:/ § g:l_1 § w:+c=19{,}6+0{,}8=20{,}4\\ ;\\ § v:\\Omega_2^2 § w:=9{,}8/0{,}544+0{,}8=18{,}8\\ \\mathrm{s^{-2}}",
            "w:( § v:\\Omega_1^2 § w:- § v:\\omega^2 § w:) § 1:A_1 § w:-c § 2:A_2 § w:=0\\ ;\\ -c § 1:A_1 § w:+( § v:\\Omega_2^2 § w:- § v:\\omega^2 § w:) § 2:A_2 § w:=0",
            "w:\\det=( § v:\\Omega_1^2 § w:- § v:\\omega^2 § w:)( § v:\\Omega_2^2 § w:- § v:\\omega^2 § w:)-c^2=0",
            "v:\\omega^2 § w:=19{,}6\\pm\\sqrt{0{,}64+0{,}64}=19{,}6\\pm 1{,}13\\ \\Rightarrow\\ § v:\\omega § w:=4{,}30\\ \\mathrm{e}\\ 4{,}55\\ \\mathrm{rad/s}",
            "w:\\mathrm{tg}\\,2 § t:\\theta § w:=2c/\\Delta=1{,}6/1{,}6=1\\ \\Rightarrow\\ § t:\\theta § w:=22{,}5^\\circ",
            "w:\\Delta=0 § g:@ (IGUAIS) ⇒ § t:\\theta § w:=45^\\circ § g:@  VOLTAM AS DIAGONAIS"],
       size=21, ok=(6,), mold=(4,))
salvar(fig, "11_E5-1_modos_tortos.jpg")

# ═══════════════ 12 E5-2 ═══════════════
fig, ax = tela("EXERCÍCIO 5 · OS DESAFINADOS: SÓ METADE PASSA")
O1n, O2n, cc = 20.4, 18.8, .8
sol = solve_ivp(lambda t, y: [y[2], y[3], -O1n * y[0] + cc * y[1], -O2n * y[1] + cc * y[0]], [0, 40], [1, 0, 0, 0], max_step=.01, dense_output=True)
ts = np.linspace(0, 40, 6000); Y = sol.sol(ts)
plano(ax, -5.2, .9, 1.25, angs=(67.5, -22.5), cores=(TURQ, AMB), traj=(1.1 * Y[0], 1.1 * Y[1]), pt=(1.1, 0))
th = np.radians(22.5)
seta(ax, -5.2, .9, 1.1 * np.cos(th) ** 2, -1.1 * np.cos(th) * np.sin(th), AMB, lw=1.8, hw=.12, hl=.25)
seta(ax, -5.2, .9, 1.1 * np.sin(th) ** 2, 1.1 * np.sin(th) * np.cos(th), TURQ, lw=1.8, hw=.12, hl=.25)
eixos(ax, -7.0, -1.4, 6.1, h=.8, rot="t", roty=(("x_2", X2),))
ax.plot(-7.0 + ts * 6.0 / 40, -1.4 + .75 * Y[1], color=X2, lw=1.0)
ax.plot([-7.0, -1.0], [-1.4 + .75 * .707] * 2, color=X2, lw=1.4, ls=(0, (4, 3))); T(ax, -.95, -1.4 + .53, "0,71 A", X2, size=12)
ax.plot([-7.0, -1.0], [-.65] * 2, color=GEO, lw=1, ls=(0, (3, 3)), alpha=.7); T(ax, -.95, -.65, "A", GEO, size=12)
dados(ax, "g:@MESMOS DADOS · PARTIDA § 1:x_1 § w:=A § g:@, § 2:x_2 § w:=0 § g:@ · § t:\\theta § w:=22{,}5^\\circ")
coluna(ax, ["w:(A;0)=A\\cos § t:\\theta § w:(\\cos § t:\\theta § w:;-\\mathrm{sen}\\, § t:\\theta § w:)+A\\mathrm{sen}\\, § t:\\theta § w:(\\mathrm{sen}\\, § t:\\theta § w:;\\cos § t:\\theta § w:)",
            "2:x_2 § w:=A\\mathrm{sen}\\, § t:\\theta § w:\\cos § t:\\theta § w:(\\cos § v:\\omega_L § w:t-\\cos § v:\\omega_R § w:t)=\\frac{A}{2}\\mathrm{sen}\\, 2 § t:\\theta § w:(\\cdots)",
            "g:@MÁXIMO: § w:(A/2)\\mathrm{sen}\\, 2 § t:\\theta § w:\\cdot 2=A\\mathrm{sen}\\, 45^\\circ=0{,}71\\,A",
            "g:@ENERGIA ∝ AMPLITUDE² ⇒ § w:(0{,}71)^2=0{,}50 § g:@  SÓ METADE PASSA",
            "g:@FRAÇÃO = § w:\\mathrm{sen}^2\\, 2 § t:\\theta § w:=4c^2/(\\Delta^2+4c^2)\\ ;\\ \\Delta=2c\\Rightarrow 4c^2/8c^2=1/2",
            "g:@SIMULAÇÃO: 50 % · MEIA TROCA EM § w:\\pi/(4{,}55-4{,}30)=12{,}3\\ \\mathrm{s}"],
       size=21, ok=(5,), warn=(3,), mold=(3,))
salvar(fig, "12_E5-2_metade.jpg")

# ═══════════════ 13 E6-1 ═══════════════
fig, ax = tela("EXERCÍCIO 6 · DUAS MASSAS PENDURADAS")
ax.plot([-5.0, -3.0], [3.0, 3.0], color=STEEL, lw=2.4)
for xx in np.arange(-5.0, -3.0, .25): ax.plot([xx, xx + .15], [3.0, 3.15], color=STEEL, lw=1.2)
# v2: L0 = 1,0 u; mola de cima (segura as duas) esticada 2,0 u; a de baixo 1,5 u; blocos 0,5 u: arestas em múltiplos de 0,5
mola(ax, 3.0, 1.0, -4.0, n=8, amp=.13, vertical=True); bloco(ax, -4.0, .5, .5, rot="m")
mola(ax, .5, -1.0, -4.0, n=8, amp=.13, vertical=True); bloco(ax, -4.0, -1.5, .5, rot="m")
M(ax, -3.5, 2.0, P("k:k"), size=19); M(ax, -3.5, -.25, P("k:k"), size=19)
for yy, lb, c_ in ((1.0, "z_1", X1), (-1.0, "z_2", X2)):
    ax.plot([-3.75, -3.0], [yy, yy], color=GEO, lw=1, ls=(0, (3, 3))); seta(ax, -3.2, yy, 0, -.6, c_, lw=2, hw=.15, hl=.3); M(ax, -2.95, yy - .55, P(("1" if lb == "z_1" else "2") + ":" + lb), size=17)
dados(ax, "m:m § w:=0{,}50\\ \\mathrm{kg} § g:@ · § k:k § w:=8{,}0\\ \\mathrm{N/m} § g:@ (CADA) · z PARA BAIXO · § w:K= § k:k § w:/ § m:m § w:=16\\ \\mathrm{s^{-2}}")
coluna(ax, ["m:m § 1:\\ddot{z}_1 § w:=- § k:k § 1:z_1 § w:- § k:k § w:( § 1:z_1 § w:- § 2:z_2 § w:)=-2 § k:k § 1:z_1 § w:+ § k:k § 2:z_2",
            "m:m § 2:\\ddot{z}_2 § w:=- § k:k § w:( § 2:z_2 § w:- § 1:z_1 § w:)= § k:k § 1:z_1 § w:- § k:k § 2:z_2 § g:@   (O PESO SAI)",
            "x:q § w:=\\alpha § 1:z_1 § w:+\\beta § 2:z_2 § w:\\Rightarrow § a:\\ddot{q} § w:=K[(-2\\alpha+\\beta) § 1:z_1 § w:+(\\alpha-\\beta) § 2:z_2 § w:]",
            "g:@QUERO MHS: § a:\\ddot{q} § w:=- § v:\\omega^2 § x:q § w:=- § v:\\omega^2 § w:(\\alpha § 1:z_1 § w:+\\beta § 2:z_2 § w:)",
            "w:-2\\alpha+\\beta=-s\\,\\alpha\\ ;\\ \\alpha-\\beta=-s\\,\\beta\\ ,\\quad s= § v:\\omega^2 § w:/K",
            "w:\\beta=(2-s)\\alpha\\Rightarrow\\alpha=(1-s)(2-s)\\alpha\\Rightarrow s^2-3s+1=0"],
       size=21, mold=(5,))
salvar(fig, "13_E6-1_penduradas.jpg")

# ═══════════════ 14 E6-2 ═══════════════
fig, ax = tela("EXERCÍCIO 6 · A RAZÃO ÁUREA")
for xc, lbl, d1, d2 in ((-5.0, "LENTO", .3, .3 * 1.618), (-2.0, "RÁPIDO", .45, -.45 / 1.618)):
    ax.plot([xc - 1.0, xc + 1.0], [3.0, 3.0], color=STEEL, lw=2.4)
    y1 = 1.0 - d1; y2 = -1.0 - d2          # topos dos blocos: 1,0 e -1,0 no equilíbrio (inteiros)
    mola(ax, 3.0, y1, xc, n=7, amp=.12, vertical=True); bloco(ax, xc, y1 - .5, .5, rot=None)
    mola(ax, y1 - .5, y2, xc, n=7, amp=.12, vertical=True); bloco(ax, xc, y2 - .5, .5, rot=None)
    ax.plot([xc + .3, xc + .7], [1.0] * 2, color=GEO, lw=1, ls=(0, (3, 3))); ax.plot([xc + .3, xc + .7], [-1.0] * 2, color=GEO, lw=1, ls=(0, (3, 3)))
    seta(ax, xc + .5, 1.0, 0, -d1, X1, lw=2, hw=.12, hl=.25); seta(ax, xc + .5, -1.0, 0, -d2, X2, lw=2, hw=.12, hl=.25)
    T(ax, xc, -2.35, lbl, TURQ if lbl == "LENTO" else AMB, size=14, ha="center")
    T(ax, xc + .95, 1.0 - d1 / 2 - .1, "1", WH, size=16)
    T(ax, xc + .95, -1.0 - d2 / 2 - .1, "Φ" if lbl == "LENTO" else "−1/Φ", WH, size=16)
dados(ax, "w:\\Phi=(1+\\sqrt{5})/2=1{,}618 § g:@ (RAZÃO ÁUREA) · § w:\\Phi^2=\\Phi+1")
coluna(ax, ["w:s=(3\\mp\\sqrt{5})/2=0{,}382\\ \\mathrm{ou}\\ 2{,}618",
            "w:0{,}382=1/\\Phi^2\\ ;\\ 2{,}618=\\Phi^2",
            "v:\\omega § w:=\\sqrt{sK}:\\ § v:\\omega_1 § w:=4/\\Phi=2{,}47\\ ;\\ § v:\\omega_2 § w:=4\\Phi=6{,}47\\ \\mathrm{rad/s}",
            "g:@LENTO: § w:\\beta/\\alpha=2-0{,}382=\\Phi § g:@ ⇒ FORMA § w:(1;\\Phi) § g:@: EM FASE",
            "g:@RÁPIDO: § w:\\beta/\\alpha=2-2{,}618=-1/\\Phi § g:@ ⇒ FORMA § w:(1;-1/\\Phi) § g:@: EM OPOSIÇÃO",
            "k:\\left[2\\ \\ -1\\ ;\\ -1\\ \\ 1\\right] § w:(1;\\Phi)=(2-\\Phi;\\Phi-1)=\\frac{1}{\\Phi^2}(1;\\Phi) § g:@  SÓ ESCALA (NÃO GIRA)",
            "w:(1;\\Phi)\\cdot(1;-1/\\Phi)=1-1=0 § g:@  MODOS PERPENDICULARES"],
       size=21, ok=(6,), mold=(2,))
salvar(fig, "14_E6-2_razao_aurea.jpg")

# ═══════════════ 15 E7-1 ═══════════════
fig, ax = tela("EXERCÍCIO 7 · O DESAFIO DAS 4 CONTAS")
selo(ax, -3.5, 3.0, "E COM 4 CONTAS? QUAL É O ω DO MODO MAIS GRAVE?", TURQ, size=13)
PHI = 1.618034
corda(ax, .45 * np.array([.4, -.2, .7, .3]), x0=-6.0, x1=-1.0, y=2.0)
seta(ax, -6.0, 2.0, -.6, 0, FC, lw=2.4, hw=.14, hl=.26); seta(ax, -1.0, 2.0, .6, 0, FC, lw=2.4, hw=.14, hl=.26); M(ax, -6.45, 1.65, P("f:F_T"), size=17); M(ax, -.55, 1.65, P("f:F_T"), size=17)
xs_ = np.linspace(-6, -1, 6); chave_h(ax, xs_[0], xs_[1], .75, GEO, lbl_parts=P("g:a"), cima=False, size=16)
dados(ax, "g:L § w:=1{,}0\\ \\mathrm{m} § g:@ · § f:F_T § w:=2{,}0\\ \\mathrm{N} § g:@ · § m:\\mu § w:=2{,}0\\ \\mathrm{kg/m} § g:@ · N = 4 CONTAS")
coluna(ax, ["g:a § w:=L/(N+1)=0{,}20\\ \\mathrm{m}\\ ;\\ § m:m § w:= § m:\\mu § g:a § w:=0{,}40\\ \\mathrm{kg}",
            "v:\\omega_0^2 § w:= § f:F_T § w:/( § m:m § g:a § w:)=2{,}0/(0{,}40\\cdot 0{,}20)=25\\Rightarrow § v:\\omega_0 § w:=5{,}0\\ \\mathrm{rad/s}",
            "x:\\ddot{y}_j § w:= § v:\\omega_0^2 § w:( § x:y_{j-1} § w:-2 § x:y_j § w:+ § x:y_{j+1} § w:)\\ ;\\ § x:y_0 § w:= § x:y_5 § w:=0",
            "x:y_j § w:= § x:A_j § w:\\cos § v:\\omega § w:t\\Rightarrow c § x:A_j § w:- § x:A_{j-1} § w:- § x:A_{j+1} § w:=0,\\ c=2- § v:\\omega^2 § w:/ § v:\\omega_0^2",
            "w:\\det\\left[c\\ -1\\ 0\\ 0\\ ;\\ -1\\ c\\ -1\\ 0\\ ;\\ 0\\ -1\\ c\\ -1\\ ;\\ 0\\ 0\\ -1\\ c\\right]=0",
            "w:D_4=cD_3-D_2\\ ;\\ D_1=c\\ ;\\ D_2=c^2-1\\ ;\\ D_3=cD_2-D_1=c^3-2c",
            "w:D_4=c(c^3-2c)-(c^2-1)=c^4-3c^2+1=0"],
       size=21, mold=(6,))
salvar(fig, "15_E7-1_det4.jpg")

# ═══════════════ 16 E7-2 ═══════════════
fig, ax = tela("EXERCÍCIO 7 · 3,09 RAD/S E O ESPELHO")
wsn = [10 * np.sin(n * np.pi / 10) for n in range(1, 5)]
for i, n in enumerate(range(1, 5)):
    y_ = 2.5 - 1.5 * i; ys = .4 * np.sin(np.arange(1, 5) * n * np.pi / 5)
    corda(ax, ys, x0=-7.0, x1=-2.0, y=y_, r=.09, amp_lbl=False, destaque=2 if n in (1, 3) else None)
    if True:
        pass
    T(ax, -1.75, y_ + .05, f"n = {n}", GEO, size=12); M(ax, -1.0, y_ - .05, P(f"v:{wsn[i]:.2f}".replace(".", "{,}")), size=17)
# mini penduradas
for yy0, rl, cl in ((2.5, "E6 LENTO", TURQ), (-.5, "E6 RÁPIDO", AMB)):
    # mini penduradas v2: teto em yy0+1,0; molas 0,5 e 0,5; blocos 0,25; cabem entre as linhas
    ax.plot([-.25, .25], [yy0 + .5, yy0 + .5], color=STEEL, lw=1.6)
    mola(ax, yy0 + .5, yy0 + .0, 0.0, n=4, amp=.07, vertical=True, lw=1.6); ax.add_patch(Rectangle((-.125, yy0 - .25), .25, .25, fc=BLOCO, ec=MAS, lw=1.6, zorder=5))
    mola(ax, yy0 - .25, yy0 - .75, 0.0, n=4, amp=.07, vertical=True, lw=1.6); ax.add_patch(Rectangle((-.125, yy0 - 1.0), .25, .25, fc=BLOCO, ec=MAS, lw=1.6, zorder=5))
    T(ax, 0.0, yy0 - 1.25, rl, cl, size=11, ha="center")
dados(ax, "g:@ω EM rad/s · § w:\\Phi=1{,}618 § g:@ · O MEIO RETO (TURQUESA) = PONTA SOLTA")
coluna(ax, ["w:c^2=(3\\pm\\sqrt{5})/2=\\Phi^2\\ \\mathrm{ou}\\ 1/\\Phi^2\\Rightarrow c=\\pm\\Phi,\\ \\pm 1/\\Phi",
            "v:\\omega^2 § w:= § v:\\omega_0^2 § w:(2-c)\\ ; § g:@ MAIS GRAVE: c = Φ ⇒ § w:2-\\Phi=0{,}382=1/\\Phi^2",
            "v:\\omega_1 § w:= § v:\\omega_0 § w:/\\Phi=5{,}0/1{,}618=3{,}09\\ \\mathrm{rad/s}",
            "g:@OS QUATRO ( § w:10\\,\\mathrm{sen}\\,n\\pi/10 § g:@): § v:3{,}09\\ ;\\ 5{,}88\\ ;\\ 8{,}09\\ ;\\ 9{,}51\\ \\mathrm{rad/s}",
            "g:@MODO 1: § x:A_2 § w:=c § x:A_1 § w:=\\Phi § x:A_1 § w:\\Rightarrow(1;\\Phi;\\Phi;1)",
            "g:@MODOS 1 E 3: MEIO RETO = PONTA SOLTA ⇒ § v:\\omega_3 § w:/ § v:\\omega_1 § w:=8{,}09/3{,}09=\\Phi^2",
            "g:@A MESMA RAZÃO DO EXERCÍCIO 6: § w:4\\Phi/(4/\\Phi)=\\Phi^2"],
       size=21, ok=(5,), mold=(2,))
salvar(fig, "16_E7-2_espelho.jpg")

# ═══════════════ 17 E8-1 ═══════════════
fig, ax = tela("EXERCÍCIO 8 · A CORDA DO PIANO")
for xx in (-7.0, -1.0): ax.add_patch(Polygon([[xx - .25, .55], [xx + .25, .55], [xx, 1.0]], closed=True, color=STEEL, zorder=3))
xx = np.linspace(-7, -1, 300); ax.plot(xx, 1.0 + .35 * np.sin(np.pi * (xx + 7) / 6), color=STEEL, lw=2.2, zorder=4)
ax.plot(xx, 1.0 - .35 * np.sin(np.pi * (xx + 7) / 6), color=STEEL, lw=1, alpha=.4, zorder=4)
seta(ax, -1.0, 1.0, .7, 0, FC, lw=2.2); M(ax, -.2, .9, P("f:F_T"), size=17)
chave_h(ax, -7, -1, 1.65, GEO, lbl_parts=P("g:0{,}400\\ \\mathrm{m}"), size=16)
ox = -7.0; oy = -1.6; ax.plot([ox, ox + 6], [oy, oy], color=DIM, lw=1.4)
for n in range(1, 25): ax.plot([ox + 6 * n * 408.2 / 10000] * 2, [oy, oy + .35], color=VEL, lw=1.6)
ax.plot([ox + 6] * 2, [oy - .1, oy + .6], color=AMB, lw=1.4, ls=(0, (3, 3))); T(ax, ox + 6, oy + .8, "10 kHz", AMB, size=12, ha="center")
T(ax, ox, oy - .3, "0", DIM, size=11, ha="center"); T(ax, ox + 3, oy - .3, "5 kHz", DIM, size=11, ha="center")
dados(ax, "f:F_T § w:=800\\ \\mathrm{N} § g:@ · § g:L § w:=0{,}400\\ \\mathrm{m} § g:@ · § m:m § w:=3{,}00\\ \\mathrm{g} § g:@ · OUVIDO ATÉ 10 kHz")
coluna(ax, ["m:\\mu § w:= § m:m § w:/ § g:L § w:=3{,}00\\ \\mathrm{g}/0{,}400\\ \\mathrm{m}=7{,}50\\ \\mathrm{g/m}=0{,}00750\\ \\mathrm{kg/m}",
            "v:v § w:= § w:<R § f:F_T § w:/ § m:\\mu § w:R> § w:=\\sqrt{800/0{,}00750}=\\sqrt{106\\,667}=327\\ \\mathrm{m/s}",
            "v:f_1 § w:= § v:v § w:/2 § g:L § w:=327/(2\\cdot 0{,}400)=408\\ \\mathrm{Hz}",
            "v:f_n § w:=n § v:f_1 § w:\\leq 10\\,000\\ \\mathrm{Hz}\\Rightarrow n\\leq 10\\,000/408=24{,}5\\Rightarrow n=24",
            "g:@23 HARMÔNICOS ACIMA DO FUNDAMENTAL",
            "g:@LIMITE DA CADEIA: § v:\\omega_n § w:=2 § v:\\omega_0 § w:\\mathrm{sen}\\,\\frac{n\\pi}{2(N+1)}\\ \\to\\ n\\pi § v:v § w:/ § g:L"],
       size=21, ok=(5,), mold=(2, 4))
salvar(fig, "17_E8-1_piano.jpg")

# ═══════════════ 18 E8-2 ═══════════════
fig, ax = tela("EXERCÍCIO 8 · QUANTAS CONTAS FAZEM ESSE FIO?")
corda(ax, .35 * np.sin(np.arange(1, 7) * np.pi / 7), y=1.6, amp_lbl=False)
T(ax, -4.0, 2.65, "N = 6: A NOTA CERTA", GEO, size=13, ha="center")
ox, oy = -7.0, -2.5; sx = 6.0 / 200; sy = 2.0 / 3
for i in range(1, 4): ax.plot([ox, ox + 6], [oy + i * sy] * 2, color=GRADE, lw=.8)
for i in range(1, 5): ax.plot([ox + i * 50 * sx] * 2, [oy, oy + 2], color=GRADE, lw=.8)
eixos(ax, ox, oy, 6.1, h=2.1, rot="N", roty=(("@ERRO", WH),), baixo=False)
for v_ in (1, 2, 3): T(ax, ox - .1, oy + v_ * sy, f"{v_} %", DIM, size=11, ha="right", bold=False)
for v_ in (50, 100, 150, 200): T(ax, ox + v_ * sx, oy - .25, str(v_), DIM, size=11, ha="center", bold=False)
ax.plot([ox, ox + 6], [oy + sy] * 2, color=AMB, lw=1.4, ls=(0, (4, 3)))
NN = np.arange(1, 201)
for n_, c_ in ((1, X1), (24, X2)):
    u = n_ * np.pi / (2 * (NN + 1)); e = 100 * (1 - np.sin(u) / u); ok_ = e <= 3
    ax.plot(ox + NN[ok_] * sx, oy + e[ok_] * sy, color=c_, lw=2.4)
ax.add_patch(Circle((ox + 6 * sx, oy + .84 * sy), .07, color=TURQ, zorder=6)); T(ax, ox + .35, oy + 1.05, "N = 6", TURQ, size=12)
ax.add_patch(Circle((ox + 153 * sx, oy + .996 * sy), .07, color=TURQ, zorder=6)); T(ax, ox + 153 * sx, oy + 1.05, "N = 153", TURQ, size=12, ha="center")
T(ax, ox + 1.1, oy + 1.75, "n = 1", X1, size=12); T(ax, ox + 3.4, oy + 1.75, "n = 24", X2, size=12)
coluna(ax, ["g:@CADEIA: § v:\\omega_n § w:=2 § v:\\omega_0 § w:\\mathrm{sen}\\, u\\ ; § g:@ CORDA: § w:2 § v:\\omega_0 § w:u\\ ;\\ u=n\\pi/2(N+1)",
            "g:@ERRO = § w:1-\\mathrm{sen}\\, u/u\\ ;\\ \\mathrm{sen}\\, u\\approx u-u^3/6\\Rightarrow\\approx u^2/6=n^2\\pi^2/24(N+1)^2",
            "w:n=1:\\ (N+1)^2>\\pi^2/0{,}24\\Rightarrow N+1>6{,}41\\Rightarrow N=6",
            "g:@CONFERE: § w:N=6\\Rightarrow 0{,}84\\ \\%\\ ;\\ N=5\\Rightarrow 1{,}14\\ \\%",
            "w:n=24:\\ N+1>24\\cdot 6{,}41=154\\Rightarrow N=153",
            "g:@FIO REAL: § w:0{,}400\\ \\mathrm{m}\\div 0{,}25\\ \\mathrm{nm}\\approx 1{,}6\\cdot 10^9 § g:@ ÁTOMOS"],
       size=21, ok=(5,), mold=(4,))
salvar(fig, "18_E8-2_quantas_contas.jpg")

# ═══════════════ 19 E9-1 ═══════════════
fig, ax = tela("EXERCÍCIO 9 · PÊNDULOS FORÇADOS")
bs = pendulos(ax, [-5.2, -2.6], 3.0, [1.8, 1.8], [0, 0])
seta(ax, bs[1][0] + .3, bs[1][1], .8, 0, FC, lw=2.4, hw=.16, hl=.3); M(ax, bs[1][0] + 1.2, bs[1][1] - .1, P("f:F_0 § w:\\cos § v:\\omega § w:t"), size=17)
ox, oy = -7.0, -2.15; sx = 6.0 / 20
eixos(ax, ox, oy, 6.1, h=2.0, rot="\\omega", roty=(("|A|", X),), baixo=False)
w1q, w2q = np.sqrt(19.6), np.sqrt(219.6); ww = np.linspace(.05, 20, 4000)
A1 = np.abs(1.0 * 200 / ((19.6 - ww ** 2) * (219.6 - ww ** 2))) * 100; A2 = np.abs(1.0 * (239.2 - 2 * ww ** 2) / ((19.6 - ww ** 2) * (219.6 - ww ** 2))) * 100
for A_, c_ in ((A1, X1), (A2, X2)):
    yy = np.where(A_ < 6, A_, np.nan) * 1.9 / 6; ax.plot(ox + ww * sx, oy + yy, color=c_, lw=2.2)
for w_ in (w1q, w2q): ax.plot([ox + w_ * sx] * 2, [oy, oy + 2.0], color=VEL, lw=1.2, ls=(0, (4, 3)))
T(ax, ox + w1q * sx, oy - .28, "4,43", VEL, size=11, ha="center"); T(ax, ox + w2q * sx, oy - .28, "14,8", VEL, size=11, ha="center")
M(ax, ox + 6.4, oy + .9, P("1:|x_1|"), size=15); M(ax, ox + 6.4, oy + .45, P("2:|x_2|"), size=15)
coluna(ax, ["m:m § 1:\\ddot{x}_1 § w:=- § k:k_g § 1:x_1 § w:- § k:\\kappa § w:( § 1:x_1 § w:- § 2:x_2 § w:)",
            "m:m § 2:\\ddot{x}_2 § w:=- § k:k_g § 2:x_2 § w:- § k:\\kappa § w:( § 2:x_2 § w:- § 1:x_1 § w:)+ § f:F_0 § w:\\cos § v:\\omega § w:t § g:@  (SÓ NO 2)",
            "1:\\ddot{q}_1 § w:+ § v:\\omega_1^2 § 1:q_1 § w:= § f:F_0 § w:\\cos § v:\\omega § w:t/2 § m:m § w:\\ ;\\ § 2:\\ddot{q}_2 § w:+ § v:\\omega_2^2 § 2:q_2 § w:=- § f:F_0 § w:\\cos § v:\\omega § w:t/2 § m:m",
            "1:q_1 § w:= § f:F_0 § w:\\cos § v:\\omega § w:t/[2 § m:m § w:( § v:\\omega_1^2 § w:- § v:\\omega^2 § w:)]\\ ;\\ § 2:q_2 § w:=- § f:F_0 § w:\\cos § v:\\omega § w:t/[2 § m:m § w:( § v:\\omega_2^2 § w:- § v:\\omega^2 § w:)]",
            "1:x_1 § w:=( § f:F_0 § w:/2 § m:m § w:)( § v:\\omega_2^2 § w:- § v:\\omega_1^2 § w:)\\cos § v:\\omega § w:t\\,/\\,[( § v:\\omega_1^2 § w:- § v:\\omega^2 § w:)( § v:\\omega_2^2 § w:- § v:\\omega^2 § w:)]",
            "2:x_2 § w:=( § f:F_0 § w:/2 § m:m § w:)( § v:\\omega_1^2 § w:+ § v:\\omega_2^2 § w:-2 § v:\\omega^2 § w:)\\cos § v:\\omega § w:t\\,/\\,[( § v:\\omega_1^2 § w:- § v:\\omega^2 § w:)( § v:\\omega_2^2 § w:- § v:\\omega^2 § w:)]",
            "g:@DOIS PICOS: 4,43 E 14,8 rad/s · ω → 0: OS DOIS PARA O MESMO LADO"],
       size=20, ok=(6,), mold=(4, 5))
dados(ax, "m:m § w:=250\\ \\mathrm{g} § g:@ · § g:l § w:=0{,}50\\ \\mathrm{m} § g:@ · § k:\\kappa § w:=25\\ \\mathrm{N/m} § g:@ · § f:F_0 § w:=0{,}50\\ \\mathrm{N} § g:@  NO PÊNDULO 2")
salvar(fig, "19_E9-1_forcados.jpg")

# ═══════════════ 20 E9-2 ═══════════════
fig, ax = tela("EXERCÍCIO 9 · O PÊNDULO EMPURRADO QUE FICA PARADO")
bs = pendulos(ax, [-5.2, -2.6], 3.0, [1.8, 1.8], [-.4, 0])
seta(ax, bs[1][0] + .3, bs[1][1], .8, 0, FC, lw=2.4, hw=.16, hl=.3); M(ax, bs[1][0] + 1.2, bs[1][1] - .1, P("f:F"), size=17)
seta(ax, bs[1][0] - .1, bs[1][1] - .5, -.8, 0, FC, lw=2.4, hw=.16, hl=.3); M(ax, bs[1][0] - 1.0, bs[1][1] - .95, P("k:\\kappa § w:( § 1:x_1 § w:- § 2:x_2 § w:)"), size=15)
T(ax, bs[1][0] + .9, bs[1][1] - .55, "PARADO", TURQ, size=12, ha="center")
ox, oy = -7.0, -2.8; sx = 6.0 / 20
eixos(ax, ox, oy, 6.1, h=1.6, rot="\\omega", roty=(("|A|", X),), baixo=False)
for A_, c_ in ((A1, X1), (A2, X2)):
    yy = np.where(A_ < 6, A_, np.nan) * 1.5 / 6; ax.plot(ox + ww * sx, oy + yy, color=c_, lw=2.0)
ax.add_patch(Circle((ox + np.sqrt(119.6) * sx, oy), .08, color=TURQ, zorder=7)); T(ax, ox + np.sqrt(119.6) * sx, oy - .3, "10,9", TURQ, size=11, ha="center")
T(ax, -3.9, -3.45, "ABSORVEDOR DINÂMICO DE VIBRAÇÃO", GEO, size=12, ha="center")
coluna(ax, ["2:x_2 § w:=0\\ \\Leftrightarrow\\ § v:\\omega_1^2 § w:+ § v:\\omega_2^2 § w:-2 § v:\\omega^2 § w:=0\\Rightarrow § v:\\omega^2 § w:=(19{,}6+219{,}6)/2=119{,}6",
            "v:\\omega § w:=\\sqrt{119{,}6}=10{,}9\\ \\mathrm{rad/s} § g:@  O PÊNDULO EMPURRADO FICA PARADO",
            "1:x_1 § w:=(0{,}50/0{,}50)\\cdot 200/[(19{,}6-119{,}6)(219{,}6-119{,}6)]=-0{,}020\\ \\mathrm{m}",
            "1:x_1 § w:=-0{,}020\\cos § v:\\omega § w:t\\ \\mathrm{(m)} § g:@  O PÊNDULO 1 OSCILA EM OPOSIÇÃO À FORÇA",
            "g:@NO 2: § k:\\kappa § w:( § 1:x_1 § w:- § 2:x_2 § w:)=25(-0{,}020)\\cos § v:\\omega § w:t=-0{,}50\\cos § v:\\omega § w:t=- § f:F",
            "v:\\omega^2 § w:=119{,}6= § a:g § w:/ § g:l § w:+ § k:\\kappa § w:/ § m:m § g:@  PÊNDULO 1 SOZINHO, COM O 2 TRAVADO",
            "g:@UM OSCILADOR SINTONIZADO SEGURA O OUTRO: MÁQUINAS, PONTES, PRÉDIOS"],
       size=20, ok=(5,), mold=(1,))
salvar(fig, "20_E9-2_absorvedor.jpg")

# ═══════════════ 21 E10-1 ═══════════════
fig, ax = tela("EXERCÍCIO 10 · O CO₂: TRÊS MASSAS, DUAS LIGAÇÕES")
molecula(ax, [-6.0, -4.0, -2.0], 1.4, [.42, .34, .42], ["O", "C", "O"], size=20)
for xx, lb, c_ in ((-6.0, "x_1", X1), (-4.0, "x_2", X), (-2.0, "x_3", X2)):
    ax.plot([xx] * 2, [.6, .95], color=GEO, lw=1, ls=(0, (3, 3))); seta(ax, xx, .75, .6, 0, c_, lw=2, hw=.12, hl=.25); M(ax, xx + .7, .65, P("x:" + lb), size=16)
M(ax, -5.0, 1.95, P("k:k"), size=17, ha="center"); M(ax, -3.0, 1.95, P("k:k"), size=17, ha="center")
chave_h(ax, -6.0, -4.0, -.1, X, lbl_parts=P("x:u"), cima=False, size=17); chave_h(ax, -4.0, -2.0, -.1, X, lbl_parts=P("x:w"), cima=False, size=17)
dados(ax, "g:@OXIGÊNIO § m:M § w:=16\\ \\mathrm{u} § g:@ · CARBONO § m:m § w:=12\\ \\mathrm{u} § g:@ · LIGAÇÕES = MOLAS § k:k § g:@ · SÓ NA LINHA", x1=-.05)
coluna(ax, ["m:M § 1:\\ddot{x}_1 § w:= § k:k § w:( § x:x_2 § w:- § 1:x_1 § w:)\\ ;\\ § m:M § 2:\\ddot{x}_3 § w:= § k:k § w:( § x:x_2 § w:- § 2:x_3 § w:)",
            "m:m § x:\\ddot{x}_2 § w:= § k:k § w:( § 1:x_1 § w:- § x:x_2 § w:)+ § k:k § w:( § 2:x_3 § w:- § x:x_2 § w:)",
            "g:@SOMA: § m:M § 1:\\ddot{x}_1 § w:+ § m:m § x:\\ddot{x}_2 § w:+ § m:M § 2:\\ddot{x}_3 § w:=0 § g:@  CM NÃO ACELERA",
            "x:u § w:= § x:x_2 § w:- § 1:x_1 § w:\\ ;\\ § x:w § w:= § 2:x_3 § w:- § x:x_2 § g:@  (AS LIGAÇÕES)",
            "x:\\ddot{u} § w:=-( § k:k § w:/ § m:M § w:+ § k:k § w:/ § m:m § w:) § x:u § w:+( § k:k § w:/ § m:m § w:) § x:w",
            "x:\\ddot{w} § w:=-( § k:k § w:/ § m:M § w:+ § k:k § w:/ § m:m § w:) § x:w § w:+( § k:k § w:/ § m:m § w:) § x:u",
            "x:\\ddot{u}+\\ddot{w} § w:=-( § k:k § w:/ § m:M § w:)( § x:u+w § w:)\\Rightarrow § v:\\omega_1^2 § w:= § k:k § w:/ § m:M",
            "x:\\ddot{u}-\\ddot{w} § w:=-( § k:k § w:/ § m:M § w:+2 § k:k § w:/ § m:m § w:)( § x:u-w § w:)\\Rightarrow § v:\\omega_2^2 § w:= § k:k § w:/ § m:M § w:+2 § k:k § w:/ § m:m"],
       size=21, mold=(6, 7))
salvar(fig, "21_E10-1_co2_equacoes.jpg")

# ═══════════════ 22 E10-2 ═══════════════
fig, ax = tela("EXERCÍCIO 10 · A RAZÃO DAS FREQUÊNCIAS")
for i, (lb, d) in enumerate((("SIMÉTRICO", (-.35, 0, .35)), ("ASSIMÉTRICO", (.3, -.8, .3)), ("TRANSLAÇÃO  ω = 0", (.5, .5, .5)))):
    y_ = 1.5 - 1.5 * i; xs = np.array([-6.0, -4.5, -3.0])
    molecula(ax, xs, y_, [.3, .24, .3], ["O", "C", "O"], size=17)
    for xx, dd in zip(xs, d):
        if abs(dd) > .01: seta(ax, xx, y_ + .5, dd, 0, X, lw=1.8, hw=.12, hl=.22)
    T(ax, -4.5, y_ - .55, lb, GEO, size=12, ha="center")
T(ax, -4.9, .85, "8/3", X, size=12, ha="center")
ax.add_patch(FancyBboxPatch((-2.0, -3.5), 1.5, 3.0, boxstyle="round,pad=0,rounding_size=.08", fc=PANEL, ec=GEO, lw=1, zorder=6))
T(ax, -1.25, -.8, "MEDIDO (THz)", GEO, size=11, ha="center", z=7)
barra(ax, -1.65, -3.3, .9, cor=VEL, w=.3, z=7); barra(ax, -.85, -3.3, 1.575, cor=VEL, w=.3, z=7)
T(ax, -1.65, -2.25, "40,2", VEL, size=11, ha="center", z=7); T(ax, -.85, -1.5, "70,4", VEL, size=11, ha="center", z=7)
coluna(ax, ["g:@MODO 1 (u − w = 0): § x:u § w:= § x:w § g:@ ⇒ C PARADO, OS O EM OPOSIÇÃO: SIMÉTRICO",
            "g:@MODO 2 (u + w = 0): § x:u § w:=- § x:w § w:\\ \\Rightarrow\\ 2 § m:M § 1:x_1 § w:+ § m:m § x:x_2 § w:=0\\Rightarrow § x:x_2 § w:=-(8/3) § 1:x_1",
            "v:\\omega_2 § w:/ § v:\\omega_1 § w:= § w:<R § w:1+2 § m:M § w:/ § m:m § w:R> § w:=\\sqrt{1+2\\cdot 16/12}=\\sqrt{11/3}=1{,}91",
            "g:@MEDIDO: § w:70{,}4\\ \\mathrm{THz}\\,/\\,40{,}2\\ \\mathrm{THz}\\approx 1{,}75 § g:@ ⇒ O MODELO ERRA ≈ 9 %",
            "g:@TRÊS MASSAS, TRÊS MODOS: O TERCEIRO É § 1:x_1 § w:= § x:x_2 § w:= § 2:x_3 § w:,\\ § v:\\omega § w:=0",
            "v:\\omega_1 § w:=2\\pi § v:f_1 § w:\\Rightarrow § k:k § w:= § m:M § v:\\omega_1^2 § w:= § m:M § w:(2\\pi § v:f_1 § w:)^2\\approx 1{,}7\\ \\mathrm{kN/m} § g:@  UMA MOLA DURA"],
       size=20, ok=(5,), warn=(3,), mold=(2,))
salvar(fig, "22_E10-2_razao.jpg")

# ═══════════════ 23 E10-3 ═══════════════
fig, ax = tela("EXERCÍCIO 10 · POR QUE O CO₂ SEGURA O INFRAVERMELHO")
molecula(ax, [-6.6, -5.6], 2.0, [.28, .28], ["N", "N"]); T(ax, -6.1, 1.45, "N₂: SEM DIPOLO", GEO, size=12, ha="center")
molecula(ax, [-3.9, -2.9 + .0, -1.9], 2.0, [.28, .22, .28], ["O", "C", "O"], sinais=["−", "+", "−"]); T(ax, -2.9, 1.3, "SIMÉTRICO: NÃO", GEO, size=12, ha="center")
ax.add_patch(Circle((-2.9, 2.0 - .45), .06, color=TURQ, zorder=7))
xs = [-6.5, -5.2, -4.3]
molecula(ax, xs, .1, [.28, .22, .28], ["O", "C", "O"], sinais=["−", "+", "−"])
ax.add_patch(Circle((-5.4, .1 - .45), .06, color=TURQ, zorder=7)); seta(ax, -5.4, -.35, .2, 0, TURQ, lw=1.6, hw=.1, hl=.18)
T(ax, -5.4, -.75, "ASSIMÉTRICO: DIPOLO · 4,26 μm", TURQ, size=12, ha="center")
ax.plot([-3.2, -2.3, -1.4], [-.05, .3, -.05], color=STEEL, lw=2, zorder=4)
molecula(ax, [-3.2, -1.4], -.05, [.28, .28], ["O", "O"], molas=False, sinais=["−", "−"])
molecula(ax, [-2.3], .3, [.22], ["C"], molas=False, sinais=["+"])
seta(ax, -2.3, .85, 0, .3, X, lw=1.6, hw=.1, hl=.2); seta(ax, -3.2, -.45, 0, -.2, X, lw=1.4, hw=.08, hl=.15); seta(ax, -1.4, -.45, 0, -.2, X, lw=1.4, hw=.08, hl=.15)
T(ax, -2.3, -.75, "DOBRA · 15 μm", GEO, size=12, ha="center")
ir(ax, -7.6, -.5, -1.7, amp=.18, lam=.9)
coluna(ax, ["g:@N₂: DOIS ÁTOMOS IGUAIS, UM MODO: NENHUMA CARGA SE SEPARA",
            "g:@CO₂ SIMÉTRICO: O CENTRO DOS O FICA SOBRE O C: NENHUM DIPOLO OSCILA",
            "g:@CO₂ ASSIMÉTRICO: C (+) CONTRA OS O (−) ⇒ DIPOLO A § v:70{,}4\\ \\mathrm{THz}",
            "l:\\lambda § w:=c/ § v:f § w:=3{,}00\\cdot 10^8/(7{,}04\\cdot 10^{13})=4{,}26\\cdot 10^{-6}\\ \\mathrm{m}=4{,}26\\ \\mu\\mathrm{m}",
            "g:@E A DOBRA (TRANSVERSAL): § v:20{,}0\\ \\mathrm{THz} § w:\\Rightarrow § l:15\\ \\mu\\mathrm{m} § g:@: O CALOR DO CHÃO",
            "g:@LUZ E MOLÉCULA NO MESMO RITMO: RESSONÂNCIA, DE NOVO"],
       size=20, ok=(5,), mold=(3,))
salvar(fig, "23_E10-3_infravermelho.jpg")

# ═══════════════ 24 S1 ═══════════════
fig, ax = tela("SÍNTESE")
ax.add_patch(FancyBboxPatch((-6.6, -1.4), 13.2, 4.0, boxstyle="round,pad=0,rounding_size=.15", fc=PANEL, ec=GEO, lw=1.2, alpha=.95, zorder=5))
M(ax, -6.1, 2.0, P("x:\\dot{x} § w:= § w:dx/dt\\qquad § x:\\ddot{x} § w:=d^2x/dt^2"), size=22, z=7)
onde = ["EXERCÍCIOS 6 E 10", "EXERCÍCIOS 5, 6 E 7", "EXERCÍCIOS 3 E 4", "EXERCÍCIOS 5 E 10 (⚠)"]
for i, r_ in enumerate(rec):
    y_ = 1.2 - .7 * i
    ax.add_patch(Circle((-5.8, y_), .22, fc="#081A22", ec=TURQ, lw=1.8, zorder=7)); T(ax, -5.8, y_, str(i + 1), TURQ, size=14, ha="center", z=8)
    T(ax, -5.3, y_, r_, WH, size=18, z=7); T(ax, 6.3, y_, onde[i], TURQ, size=13, ha="right", z=7)
for i, e in enumerate(("MHS", "AMORTECIDAS E FORÇADAS", "ACOPLADAS")):
    x_ = -5.0 + 3.6 * i
    ax.add_patch(FancyBboxPatch((x_ - 1.6, -2.75), 3.2, .5, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=TURQ, lw=1.4, zorder=6))
    T(ax, x_, -2.5, "✓ " + e, TURQ, size=14, ha="center", z=7)
seta(ax, 3.9, -2.5, .9, 0, GEO, lw=1.6, hw=.18, hl=.35); T(ax, 6.2, -2.5, "ONDAS MECÂNICAS", WH, size=14, ha="center")
salvar(fig, "24_S1_sintese.jpg")

# ═══════════════ 25 S2 ═══════════════
fig, ax = tela(None)
T(ax, 0, 3.05, "PRÓXIMO MÓDULO · ONDAS MECÂNICAS", TURQ, size=18, ha="center")
N = 47; j = np.arange(1, N + 1); xj = j / (N + 1)
pulso = .9 * np.exp(-((xj - .3) / .05) ** 2)
corda(ax, pulso, x0=-6.5, x1=6.5, y=1.0, r=.13, amp_lbl=False)
seta(ax, -1.9, 2.2, 1.2, 0, VEL, lw=2.2)
T(ax, 0, -1.0, "QUAL EXERCÍCIO FOI O MAIS DIFÍCIL?", WH, size=30, ha="center")
T(ax, 0, -1.7, "CONTA NOS COMENTÁRIOS", GEO, size=16, ha="center")
ax.imshow(np.asarray(LOGO), extent=(-1.6, 1.6, -3.1, -3.1 + 3.2 * LOGO.height / LOGO.width), zorder=6)
T(ax, 0, -3.4, "INSCREVA-SE", GEO, size=13, ha="center")
salvar(fig, "25_S2_cta.jpg")

if FALTA: print("FALTA three:", FALTA)

"""Quadros-alvo v2 · EP. 18 · Dispersão e velocidade de grupo (yt_0090).
Rodar: python qa26.py <pasta_saida> [prefixos...]   (precisa de numpy, matplotlib, pillow e do repo em /home/user/parallaxlab)
Amostras em matplotlib para fixar composição, cores e estado final de cada beat; o Manim desenha com a caneta e as fontes de sempre.
Movimento da cadeia: evolução EXATA pelos modos (mesma receita do cadeia_modos.py do handoff)."""
import sys
sys.argv = sys.argv if len(sys.argv) > 1 else [sys.argv[0], "out"]
from base26 import *

LIMA = "#B4F05A"; CIA = "#35D9FF"; MAG = "#EA63FF"; AGUA = "#0E3E4C"
FT, A_ESP, M_CONTA = 2.0, 0.10, 0.20
W0 = np.sqrt(FT / (M_CONTA * A_ESP)); V = W0 * A_ESP; G = 9.8
AMP = 0.05; AMPL = 4.0                                   # 5 cm reais, desenho ampliado 4×

# ── física ─────────────────────────────────────────────────────
def w_cadeia(k): return 2 * W0 * np.abs(np.sin(k * A_ESP / 2))      # v2: sem sign(k)
def w_lisa(k): return V * k
def w_agua(k): return np.sqrt(G * np.abs(k))

def pacote(t, lam, sig, x0, rel="cadeia", dx=A_ESP, L=60.0, amp=AMP):
    """y(x,t) e |ψ| num domínio periódico longo; pacote só com k>0 (vai para +x)."""
    n = int(round(L / dx)); xs = -20.0 + np.arange(n) * dx      # v2: x_min = −20 m (sem serrilhado de borda), igual ao cadeia_modos.py
    k0 = 2 * np.pi / lam
    psi0 = amp * np.exp(-(xs - x0) ** 2 / (2 * sig ** 2)) * np.exp(1j * k0 * xs)
    kk = 2 * np.pi * np.fft.fftfreq(n, d=dx)
    om = {"cadeia": w_cadeia, "lisa": w_lisa, "agua": w_agua}[rel](kk)
    C = np.fft.fft(psi0); ps = np.fft.ifft(C * np.exp(-1j * om * t))
    psd = np.fft.ifft(-1j * om * C * np.exp(-1j * om * t))
    return xs, np.real(ps), np.abs(ps), np.real(psd)

def crista(xs, y, xref):
    i = [q for q in range(1, len(y) - 1) if y[q] > y[q - 1] and y[q] >= y[q + 1] and y[q] > 0]
    xq = []
    for q in i:
        d = .5 * (y[q - 1] - y[q + 1]) / (y[q - 1] - 2 * y[q] + y[q + 1]); xq.append(xs[q] + d * (xs[1] - xs[0]))
    xq = np.array(xq); return xq[np.argmin(abs(xq - xref))]

# ── palcos ─────────────────────────────────────────────────────
LARGO = dict(x0=-7.0, x1=7.0, y=0.6, metros=6.0, r=.07)
ESTREITO = dict(x0=-7.0, x1=-0.6, y=1.5, metros=3.0, r=.09)

def PXm(p, xm): return p["x0"] + (xm) * (p["x1"] - p["x0"]) / p["metros"]
def Yv(p, ym, y0=None): return (p["y"] if y0 is None else y0) + ym * AMPL * (p["x1"] - p["x0"]) / p["metros"]

def corda(ax, p, xs, y, y0=None, contas=True, lisa=False, cor_fio=STEEL, borda=MAS, z=4, lw=2.2, alpha=1):
    sel = (xs >= -1e-9) & (xs <= p["metros"] + 1e-9)
    xx = PXm(p, xs[sel]); yy = Yv(p, y[sel], y0)
    ax.plot(xx, yy, color=cor_fio, lw=lw, zorder=z, alpha=alpha, solid_joinstyle="round")
    if contas:
        for a_, b_ in zip(xx, yy):
            ax.add_patch(Circle((a_, b_), p["r"], fc=WH, ec=borda, lw=1.6 if not lisa else .8, zorder=z + .5, alpha=alpha))
    return xx, yy

def mao(ax, x, y, cor=GEO):
    ax.plot([x - .55, x - .12], [y - .02, y], color=cor, lw=2.4, zorder=6)
    ax.add_patch(Ellipse((x - .62, y), .26, .36, fc="#081A22", ec=cor, lw=1.8, zorder=6))

def ponto(ax, x, y, cor, r=.11, anel=False):
    ax.add_patch(Circle((x, y), r, fc=cor, ec="#081A22", lw=1.2, zorder=9))
    if anel: ax.add_patch(Circle((x, y), r * 2.4, fill=False, ec=cor, lw=1.4, zorder=9, alpha=.7))

def legenda_palco(ax, x=-7.6, y=-3.35, txt="VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 4×"):
    T(ax, x, y, txt, GEO, size=11, alpha=.85)

def envoltoria(ax, p, xs, env, y0=None, cor=X1):
    sel = (xs >= 0) & (xs <= p["metros"])
    ax.plot(PXm(p, xs[sel]), Yv(p, env[sel], y0), color=cor, lw=1.4, ls=(0, (5, 4)), zorder=3, alpha=.9)
    ax.plot(PXm(p, xs[sel]), Yv(p, -env[sel], y0), color=cor, lw=1.4, ls=(0, (5, 4)), zorder=3, alpha=.9)

def topo_pergunta(ax, txt, ok=False):
    T(ax, 0, 3.05, txt, WH, size=21, ha="center")
    if ok: T(ax, 0, 2.55, "✓", TURQ, size=26, ha="center")

def coluna(ax, linhas, y0=2.5, passo=.75, x=COLX, size=27):
    for i, parts in enumerate(linhas):
        if parts is None: continue
        M(ax, x, y0 - i * passo, parts, size=size)

def legenda_centro(ax, y, parts, size=26):
    M(ax, 0, y, parts, size=size, ha="center")

# painel ω × k
PX0, PY0, PL, PH = -7.0, -3.0, 6.0, 2.3      # v2: origem em cruzamento inteiro
def kx(k): return PX0 + k / 31.416 * PL
def wy(w): return PY0 + w / 20.0 * PH * .92

def painel(ax, x0=-7.0, y0=-3.0, esc=1.0, reta=True, teto=True, marcas=True, L=None):
    global PX0, PY0, PL, PH
    PX0, PY0, PL, PH = x0, y0, (L or 6.0 * esc), 2.3 * esc
    for i in range(1, 13):
        xx = PX0 + i * PL / 12
        ax.plot([xx, xx], [PY0, PY0 + PH], color="#1A4A58", lw=.8, zorder=1)
    for j in range(1, 6):
        yy = PY0 + j * PH / 5
        ax.plot([PX0, PX0 + PL], [yy, yy], color="#1A4A58", lw=.8, zorder=1)
    ax.plot([PX0, PX0 + PL + .2], [PY0, PY0], color=DIM, lw=1.6, zorder=3)
    ax.plot([PX0, PX0], [PY0, PY0 + PH + .15], color=DIM, lw=1.6, zorder=3)
    M(ax, PX0 + PL + .35, PY0 - .1, [("k", LIMA)], size=20 * esc ** .5)
    M(ax, PX0 + .1, PY0 + PH + .22, [(r"\omega", VEL)], size=20 * esc ** .5)
    kk = np.linspace(0, 31.416, 300)
    ax.plot(kx(kk), wy(w_cadeia(kk)), color=VEL, lw=3.2 * esc ** .5, zorder=4)
    if reta:
        kr = np.linspace(0, 23, 50); ax.plot(kx(kr), wy(V * kr), color=WH, lw=1.4, ls=(0, (5, 4)), zorder=3, alpha=.8)
    if teto:
        ax.plot([PX0, PX0 + PL], [wy(20)] * 2, color=WH, lw=1.0, ls=(0, (3, 3)), zorder=3, alpha=.6)
        M(ax, PX0 - .12, wy(20) - .1, [("20", WH)], size=15 * esc ** .5, ha="right")
    if marcas:
        for kv, lb in [(15.708, "15{,}7"), (31.416, "31{,}4")]:
            ax.plot([kx(kv)] * 2, [PY0 - .06, PY0 + .06], color=DIM, lw=1.4, zorder=3)
            M(ax, kx(kv), PY0 - .42, [(lb, WH)], size=14 * esc ** .5, ha="center")

def mini(ax, xis=False):
    """v2: mini-cartão ENSINO MÉDIO (R1 → fim do B1-4): x de 5,2 a 7,58, topo −2,35, base −3,59; texto ≥ 14 px."""
    e = .72; x, y = 5.2, -2.35; w, h = 3.3 * e, (0.62 + .55 * 2) * e
    ax.add_patch(FancyBboxPatch((x, y - h), w, h, boxstyle="round,pad=0,rounding_size=.1", fc="#0A1E28", ec=GEO, lw=1.4, zorder=7, alpha=.95))
    T(ax, x + .18, y - .2, "ENSINO MÉDIO", GEO, size=10.5, z=8)
    M(ax, x + .25, y - .75 * e - .1, [("v", VEL), ("=", WH), (r"\lambda", LIMA), ("f", VEL)], size=20 * e, z=8)
    M(ax, x + .25, y - 1.3 * e - .1, [("v", VEL), ("@ SÓ DO MEIO", WH)], size=20 * e, z=8)
    if xis: T(ax, x + w - .3, y - 1.3 * e, "✗", ANG, size=17, ha="center", z=9)

def check(ax, x=4.05):
    T(ax, x, 3.05, "✓", TURQ, size=24, ha="center")

# ══════════════════════════════════════════════════════════════
# 01 H1 · a crista foge do grupo
fig, ax = tela("A CRISTA E O GRUPO")
p = LARGO; t = 3.6
xs, y, env, _ = pacote(t, .40, .50, 0.4)
corda(ax, p, xs, y); mao(ax, PXm(p, 0), Yv(p, y[0]))
xg = xs[np.argmax(env)]; xc = crista(xs, y, xg + .25)
ponto(ax, PXm(p, xg), Yv(p, -env.max()) - .25, CIA)
ax.plot([PXm(p, xg)] * 2, [Yv(p, -env.max()) - .14, Yv(p, env.max()) + .12], color=CIA, lw=1, ls=(0, (2, 3)), zorder=3, alpha=.7)
ponto(ax, PXm(p, xc), Yv(p, np.interp(xc, xs, y)) + .22, ANG)
xn = crista(xs, y, xg - .55)
ax.add_patch(Circle((PXm(p, xn), Yv(p, np.interp(xn, xs, y)) + .22), .2, fill=False, ec=ANG, lw=1.2, alpha=.55, zorder=8))
topo_pergunta(ax, "A CRISTA FUGIU DO GRUPO. QUAL É A VELOCIDADE DA ONDA?")
T(ax, 0, -2.4, "A CRISTA ULTRAPASSA O GRUPO E SOME NA FRENTE", WH, size=20, ha="center")
legenda_palco(ax)
salvar(fig, "01_H1_crista_foge.jpg")

# 02 A1 título
fig, ax = tela(None)
lw_, lh_ = 4.2, 4.2 * LOGO.height / LOGO.width
ax.imshow(np.asarray(LOGO), extent=(-lw_ / 2, lw_ / 2, 1.55, 1.55 + lh_), zorder=6)
T(ax, 0, .95, "FÍSICA II · EP. 18", TURQ, size=20, ha="center")
T(ax, 0, .2, "DISPERSÃO E VELOCIDADE DE GRUPO", WH, size=40, ha="center")
T(ax, 0, -.65, "NESTE VÍDEO: QUANDO A CRISTA E A ONDA ANDAM COM VELOCIDADES DIFERENTES", DIM, size=17, ha="center")
salvar(fig, "02_A1_titulo.jpg")

# 03 A1 retomada
fig, ax = tela("O QUE A GENTE JÁ SABE")
p = dict(ESTREITO)
for lam, y0, xf in [(2.0, 2.2, .5), (0.5, .6, .125)]:
    xs = np.linspace(0, 3, 601); t = 1.3
    y = AMP * np.cos(2 * np.pi / lam * (xs - V * t))
    corda(ax, p, xs, y, y0=y0, contas=False, lisa=True)
    for xb in np.arange(0, 3.01, 1 / 6):
        ax.add_patch(Circle((PXm(p, xb), Yv(p, AMP * np.cos(2 * np.pi / lam * (xb - V * t)), y0)), .05, fc=WH, ec=GEO, lw=.6, zorder=5))
    ponto(ax, PXm(p, 1.3), Yv(p, AMP, y0) + .2, ANG, r=.09)
    M(ax, -7.2, y0 + .7, [(r"\lambda=%s" % ("2{,}0" if lam == 2 else "0{,}50"), LIMA), (r"\,\mathrm{m}", WH)], size=19)
ax.plot([PXm(p, 1.3)] * 2, [.2, 2.95], color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.7, zorder=3)
T(ax, -3.8, -.5, "AS CRISTAS ANDAM EMPARELHADAS", GEO, size=13, ha="center")
coluna(ax, [[("v", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), (r"\mu", MAS), ("R>", WH), ("=1{,}0\,\mathrm{m/s}", WH)],
            [("v_\\varphi", VEL), ("=", WH), (r"\omega", VEL), ("/", WH), ("k", LIMA), ("@  VELOCIDADE DE FASE", GEO)],
            [("@LISA: TODA SENOIDE ANDA A 1,0 m/s", WH)]], y0=1.75)
legenda_palco(ax, txt="VISTA DE CIMA · MESA LISA · CORDA LISA")
salvar(fig, "03_A1_retomada.jpg")

# 04 R1 cartão
fig, ax = tela("O QUE VEM PRONTO")
ax.add_patch(FancyBboxPatch((1.4, -1.0), 4.2, 2.6, boxstyle="round,pad=0,rounding_size=.12", fc="#0A1E28", ec=GEO, lw=1.6, zorder=6))
T(ax, 1.65, 1.3, "ENSINO MÉDIO", GEO, size=14, z=8)
M(ax, 3.5, .45, [("v", VEL), ("=", WH), (r"\lambda", LIMA), ("f", VEL)], size=36, ha="center", z=8)
M(ax, 3.5, -.55, [("v", VEL), ("@ SÓ DEPENDE DO MEIO", WH)], size=26, ha="center", z=8)
p = dict(ESTREITO); xs = np.linspace(0, 3, 601); y = AMP * np.cos(2 * np.pi / .8 * (xs - .4))
corda(ax, p, xs, y, contas=False, lisa=True)
T(ax, 3.5, -1.55, "E SE v DEPENDER DE λ?", GEO, size=15, ha="center")
salvar(fig, "04_R1_ensino_medio.jpg")

# 05 B1-1 · a corda de contas de verdade (lupa)
fig, ax = tela("A CORDA DE CONTAS DE VERDADE")
p = dict(ESTREITO); xs = np.arange(0, 3.0001, A_ESP)
y = AMP * 1.2 * np.sin(2 * np.pi * xs / 1.6) * np.exp(-((xs - 1.5) / 1.4) ** 2)
corda(ax, p, xs, y, lw=1.4)
chave_h(ax, PXm(p, .5), PXm(p, .6), max(Yv(p, y[5]), Yv(p, y[6])) + .22, GEO, lbl_parts=[("a=0{,}10\,\mathrm{m}", GEO)], size=16)
M(ax, PXm(p, 2.5), Yv(p, y[25]) - .55, [("m=0{,}20\,\mathrm{kg}", MAS)], size=17, ha="center")
cx, cy, R_ = -3.8, -1.35, 1.55
ax.add_patch(Circle((cx, cy), R_, fc="#06161E", ec=GEO, lw=1.4, zorder=6))
pts = [(-1.0, -.45), (0, .25), (1.0, -.05)]
P_ = [(cx + a_, cy + b_) for a_, b_ in pts]
ax.plot([p_[0] for p_ in P_], [p_[1] for p_ in P_], color=STEEL, lw=2.4, zorder=7)
for (a_, b_), lb in zip(P_, ["j-1", "j", "j+1"]):
    ax.add_patch(Circle((a_, b_), .12, fc=WH, ec=MAS, lw=1.8, zorder=8))
    M(ax, a_ + (.42 if lb == "j+1" else 0), b_ + (-.05 if lb == "j+1" else .22), [(lb, WH)], size=15, ha="center", z=8)
seta(ax, P_[1][0], P_[1][1], .55, -.3 * .55, FC, lw=2.2, z=9, hw=.18, hl=.32)
seta(ax, P_[1][0], P_[1][1], -.55, -.7 * .55, FC, lw=2.2, z=9, hw=.18, hl=.32)
ax.plot([P_[0][0], P_[1][0]], [P_[0][1]] * 2, color=GEO, lw=1, ls=(0, (3, 3)), zorder=7)
ax.plot([P_[1][0]] * 2, [P_[0][1], P_[1][1]], color=X, lw=1.8, zorder=7)
ax.plot([P_[1][0], P_[2][0]], [P_[1][1]] * 2, color=GEO, lw=1, ls=(0, (3, 3)), zorder=7)
ax.plot([P_[2][0]] * 2, [P_[1][1], P_[2][1]], color=X, lw=1.8, zorder=7)
M(ax, P_[1][0] - .08, P_[0][1] + .08, [("y_j-y_{j-1}", X)], size=12, ha="right", z=9)
M(ax, P_[2][0], P_[2][1] - .38, [("y_{j+1}-y_j", X)], size=12, ha="center", z=9)
M(ax, (P_[0][0] + P_[1][0]) / 2, P_[0][1] - .3, [("a", GEO)], size=15, ha="center", z=9)
M(ax, P_[1][0] + .38, P_[1][1] - .36, [("F_T", FC)], size=15, ha="center", z=9)
M(ax, P_[1][0] - .78, P_[1][1] - .08, [("F_T", FC)], size=15, ha="center", z=9)
coluna(ax, [[(r"\mu", MAS), ("=", WH), ("m", MAS), ("/", WH), ("a", GEO), ("=0{,}20/0{,}10=2{,}0\,\mathrm{kg/m}", WH)],
            [(r"\mathrm{sen}\,\theta\approx\mathrm{tg}\,\theta=", WH), ("@DESNÍVEL", X), ("/", WH), ("a", GEO)],
            [("F_y", FC), ("=", WH), ("F_T", FC), ("(y_{j+1}-y_j)", X), ("/", WH), ("a", GEO), ("-", WH), ("F_T", FC), ("(y_j-y_{j-1})", X), ("/", WH), ("a", GEO)],
            [("m", MAS), (r"\ddot y_j", ACC), ("=", WH), ("(F_T", FC), ("/", WH), ("a)", GEO), ("(y_{j+1}-2y_j+y_{j-1})", X)]], size=24)
moldura(ax, COLX - .15, .25 - .32, 7.65, .25 + .55)
legenda_palco(ax, txt="VISTA DE CIMA · MESA LISA · FIO LEVE, MASSA NAS CONTAS · AMPLIADO 4×")
mini(ax)
salvar(fig, "05_B1-1_conta_j.jpg")

# 06 B1-2 · tenta uma senoide
fig, ax = tela("UMA SENOIDE NA CADEIA")
p = dict(ESTREITO); xs = np.arange(0, 3.0001, A_ESP); k0 = 2 * np.pi / .4
y = AMP * np.cos(k0 * xs - 1.0)
corda(ax, p, xs, y)
for j in (14, 15, 16): ax.add_patch(Circle((PXm(p, xs[j]), Yv(p, y[j])), .2, fill=False, ec=GEO, lw=1, zorder=6))
M(ax, COLX, 3.15, [("m", MAS), (r"\ddot y_j", ACC), ("=", WH), ("(F_T", FC), ("/", WH), ("a)", GEO), ("(y_{j+1}-2y_j+y_{j-1})", X)], size=21)
moldura(ax, COLX - .12, 2.92, 6.9, 3.6)
L = [[("y_j", X), ("=", WH), ("A", X), (r"\cos(", WH), ("k", LIMA), ("x_j-", WH), (r"\omega", VEL), ("t)", WH)],
     [("y_{j\pm1}", X), ("=", WH), ("A", X), (r"\cos(", WH), ("k", LIMA), ("x_j\pm", WH), ("k", LIMA), ("a", GEO), ("-", WH), (r"\omega", VEL), ("t)", WH)],
     [("y_{j+1}+y_{j-1}", X), (r"=2\cos(", WH), ("k", LIMA), ("a", GEO), (r")\cdot", WH), ("y_j", X)],
     [(r"\ddot y_j", ACC), ("=-", WH), (r"\omega^2", VEL), ("y_j", X)],
     [("-m", MAS), (r"\omega^2", VEL), ("y_j", X), ("=", WH), ("(F_T", FC), ("/", WH), ("a)", GEO), (r"(2\cos ka-2)", WH), ("y_j", X)],
     [(r"\omega^2", VEL), ("=", WH), ("2F_T", FC), ("/", WH), ("(ma)", MAS), (r"\,(1-\cos ka)", WH)],
     [(r"1-\cos ka=2\,\mathrm{sen}^2(ka/2)", WH)],
     [(r"\omega", VEL), ("=2", WH), (r"\omega_0", VEL), (r"\,\mathrm{sen}(", WH), ("k", LIMA), ("a", GEO), ("/2)", WH)]]
for i, parts in enumerate(L): M(ax, COLX, 2.25 - i * .66, parts, size=22)
moldura(ax, COLX - .12, 2.25 - 7 * .66 - .27, 4.35, 2.25 - 7 * .66 + .45)
M(ax, COLX, 2.25 - 8 * .66, [(r"\omega_0", VEL), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("(m", MAS), ("a)", GEO), ("R>", WH), ("=", WH), ("<R", WH), ("2{,}0/0{,}020", WH), ("R>", WH), ("=10\,\mathrm{rad/s}", WH)], size=16.5)
M(ax, 4.55, 2.25 - 2 * .66 - .02, [(r"\leftarrow\ \cos(P+Q)+\cos(P-Q)=2\cos P\cos Q", WH)], size=13)
legenda_palco(ax, txt="λ = 0,40 m · QUATRO CONTAS POR CICLO")
mini(ax)
salvar(fig, "06_B1-2_senoide_cadeia.jpg")

# 07 B1-3 · relação de dispersão
fig, ax = tela("A RELAÇÃO DE DISPERSÃO")
p = dict(ESTREITO); xs = np.arange(0, 3.0001, A_ESP)
y = AMP * np.cos(np.pi * xs / A_ESP)
corda(ax, p, xs, y)
chave_h(ax, PXm(p, 1.0), PXm(p, 1.2), Yv(p, AMP) + .4, LIMA, lbl_parts=[(r"\lambda=2a=0{,}20\,\mathrm{m}", LIMA)], size=16)
painel(ax)
ax.plot([kx(31.416)], [wy(20)], "o", color=VEL, ms=7, zorder=6)
M(ax, kx(7.5), wy(17.5), [(r"\omega", VEL), ("=", WH), ("v", VEL), ("k", LIMA)], size=17)
M(ax, COLX, 3.15, [(r"\omega", VEL), ("=2", WH), (r"\omega_0", VEL), (r"\,\mathrm{sen}(", WH), ("k", LIMA), ("a", GEO), ("/2)", WH)], size=21)
moldura(ax, COLX - .12, 2.92, 4.0, 3.6)
mini(ax)
legenda_palco(ax, x=-7.6, y=-.1, txt="VISTA DE CIMA · MESA LISA · AMPLIADO 4×")
coluna(ax, [[(r"\omega(", VEL), ("k", LIMA), (")", VEL), ("@  RELAÇÃO DE DISPERSÃO", WH)],
            [("@CORDA LISA: ", WH), (r"\omega=", VEL), ("v", VEL), ("k", LIMA), ("@ (RETA)", WH)],
            [(r"\omega\leq2\omega_0=20\,\mathrm{rad/s}", VEL), (r",\ \ ", WH), (r"\lambda\geq2a=0{,}20\,\mathrm{m}", LIMA)],
            [("k", LIMA), ("a", GEO), (r"\ll1:\ \mathrm{sen}(ka/2)\approx ka/2", WH)],
            [(r"\omega\approx", VEL), (r"\omega_0", VEL), ("a", GEO), (r"\cdot", WH), ("k", LIMA)],
            [(r"\omega_0", VEL), ("a", GEO), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), ("(m", MAS), ("a)", GEO), ("R>", WH), (r"\cdot", WH), ("a", GEO), ("=", WH), ("<R", WH), ("F_T", FC), ("/", WH), (r"\mu", MAS), ("R>", WH), ("=", WH), ("v", VEL)],
            [(r"\lambda", LIMA), (r"\gg", WH), ("a", GEO), (":", WH), ("@  A CADEIA VIRA A CORDA LISA", TURQ)]], y0=2.0, passo=.7, size=23)
salvar(fig, "07_B1-3_relacao_dispersao.jpg")

# 08 B1-4 · velocidade de fase depende de λ
fig, ax = tela("A VELOCIDADE DE FASE DEPENDE DE λ")
p = dict(ESTREITO); t = 1.6; lam8 = .25; k8 = 2 * np.pi / lam8; w8 = w_cadeia(k8)
xs = np.arange(0, 3.0001, A_ESP); y = AMP * np.cos(k8 * xs - w8 * t)        # senoide infinita (não pacote), λ = 0,25 m
corda(ax, p, xs, y)
xcr = .6 + w8 / k8 * t                                                       # a crista que estava em 0,6 m em t = 0
xg_ = np.linspace(0, 3, 600); ax.plot(PXm(p, xg_), Yv(p, AMP * np.cos(k8 * xg_ - w8 * t)), color=GEO, lw=1.1, alpha=.35, zorder=3)   # senoide-guia
ponto(ax, PXm(p, xcr), Yv(p, AMP) + .22, ANG, r=.09)
ax.plot([PXm(p, .6 + V * t)] * 2, [p["y"] - .6, p["y"] + .75], color=WH, lw=1.3, ls=(0, (4, 4)), alpha=.8, zorder=3)
T(ax, PXm(p, .6 + V * t), p["y"] + .95, "CORDA LISA", WH, size=11, ha="center")
painel(ax)
ax.plot([kx(0), kx(k8)], [wy(0), wy(w8)], color=ANG, lw=2.0, zorder=5)
ax.plot([kx(k8)], [wy(w8)], "o", color=ANG, ms=7, zorder=6)
M(ax, COLX, 3.15, [(r"\omega", VEL), ("=2", WH), (r"\omega_0", VEL), (r"\,\mathrm{sen}(", WH), ("k", LIMA), ("a", GEO), ("/2)", WH)], size=21)
moldura(ax, COLX - .12, 2.92, 4.0, 3.6)
coluna(ax, [[("v_\\varphi", VEL), ("=", WH), (r"\omega", VEL), ("/", WH), ("k", LIMA), ("=", WH), ("2", WH), (r"\omega_0", VEL), (r"\,\mathrm{sen}(", WH), ("k", LIMA), ("a", GEO), ("/2)", WH), ("/", WH), ("k", LIMA)],
            [(r"\lambda=2{,}0\,\mathrm{m}", LIMA), (r"\ \rightarrow\ ", WH), ("v_\\varphi", VEL), (r"=3{,}13/3{,}14\approx0{,}996\,\mathrm{m/s}", WH)],
            [(r"\lambda=0{,}40\,\mathrm{m}", LIMA), (r"\ \rightarrow\ ", WH), ("v_\\varphi", VEL), (r"=14{,}1/15{,}7\approx0{,}90\,\mathrm{m/s}", WH)],
            [(r"\lambda=0{,}25\,\mathrm{m}", LIMA), (r"\ \rightarrow\ ", WH), ("v_\\varphi", VEL), (r"=19{,}0/25{,}1\approx0{,}76\,\mathrm{m/s}", WH)],
            [("v_\\varphi", VEL), ("@ DEPENDE DE ", WH), (r"\lambda", LIMA), ("@: DISPERSÃO", WH)]], y0=2.0, passo=.75, size=23)
moldura(ax, COLX - .15, 2.0 - 4 * .75 - .3, 5.6, 2.0 - 4 * .75 + .5)
mini(ax, xis=True)
salvar(fig, "08_B1-4_velocidade_fase.jpg")

# 09 B2-1 · duas ondas quase iguais
fig, ax = tela("DUAS ONDAS QUASE IGUAIS")
p = dict(ESTREITO); xs = np.arange(0, 3.2001, A_ESP / 2) * 0 + np.arange(0, 3.2001, A_ESP / 2)
xb = np.arange(0, 3.0001, A_ESP)
k1, k2 = 2 * np.pi / .38, 2 * np.pi / .42; xc0 = 0.5
f1 = lambda x: AMP / 2 * np.cos(k1 * (x - xc0)); f2 = lambda x: AMP / 2 * np.cos(k2 * (x - xc0))
for y0, f, cor, lb in [(3.0, f1, X1, ("y_1", X1)), (2.05, f2, X2, ("y_2", X2))]:
    corda(ax, p, xb, f(xb), y0=y0, cor_fio=cor, lw=1.6)
    M(ax, -7.65, y0 - .1, [lb], size=19)
yy0 = .6
corda(ax, p, xb, f1(xb) + f2(xb), y0=yy0, cor_fio=X, lw=2.2)
envl = AMP * np.abs(np.cos((k1 - k2) / 2 * (xs - xc0)))
envoltoria(ax, p, xs, envl, y0=yy0)
M(ax, -7.65, yy0 - .1, [("y", X)], size=19)
for xm, lb in ((0.5, "EM FASE"), (2.5, "EM OPOSIÇÃO")):
    ax.plot([PXm(p, xm)] * 2, [yy0 - .6, 3.4], color=GEO, lw=.9, ls=(0, (2, 3)), alpha=.7, zorder=2)
    T(ax, PXm(p, xm), -.35, lb, GEO, size=11, ha="center")
coluna(ax, [[("y_1", X1), ("=", WH), ("A", X), (r"\cos(", WH), ("k_1", LIMA), ("x-", WH), (r"\omega_1", VEL), ("t)", WH)],
            [("y_2", X2), ("=", WH), ("A", X), (r"\cos(", WH), ("k_2", LIMA), ("x-", WH), (r"\omega_2", VEL), ("t)", WH)],
            [(r"\cos P+\cos Q=2\cos\frac{P-Q}{2}\cos\frac{P+Q}{2}", WH)],
            [(r"\frac{P-Q}{2}=", WH), (r"\frac{\Delta k}{2}", LIMA), ("x-", WH), (r"\frac{\Delta\omega}{2}", VEL), ("t", WH)],
            [(r"\frac{P+Q}{2}=", WH), (r"\bar k", LIMA), ("x-", WH), (r"\bar\omega", VEL), ("t", WH)],
            None], y0=2.5, passo=.8, size=22)
yL = 2.5 - 5 * .8
_, w0_ = M(ax, COLX, yL, [("y", X), ("=", WH)], size=22)
xe = COLX + w0_ + .03; _, we = M(ax, xe, yL, [("2A", X1), (r"\cos(", X1), (r"\frac{\Delta k}{2}", LIMA), ("x-", X1), (r"\frac{\Delta\omega}{2}", VEL), ("t)", X1)], size=22)
xp = xe + we + .03; _, wp = M(ax, xp, yL, [(r"\cdot", WH), (r"\cos(", WH), (r"\bar k", LIMA), ("x-", WH), (r"\bar\omega", VEL), ("t)", WH)], size=22)
chave_h(ax, xe, xe + we, yL - .42, X1, lbl_parts=[("@ENVOLTÓRIA", X1)], cima=False, size=15)
chave_h(ax, xp + .22, xp + wp, yL - .42, X, lbl_parts=[("@PORTADORA", X)], cima=False, size=15)
salvar(fig, "09_B2-1_duas_ondas.jpg")

# 10 B2-2 · cascata de fotos: duas velocidades
fig, ax = tela("DUAS VELOCIDADES")
k1, k2 = 2 * np.pi / .38, 2 * np.pi / .42; w1, w2 = w_cadeia(k1), w_cadeia(k2)
kb, wb = (k1 + k2) / 2, (w1 + w2) / 2; vfb = wb / kb; vgb = (w1 - w2) / (k1 - k2)
ox, oy, W_, esc_y = -7.0, -3.0, 5.0, .28
dX, dY = .24, .58
xs = np.linspace(0, 3.2, 700); xb = np.arange(0, 3.2001, A_ESP)
cr_pts, gr_pts = [], []
for n_, t in enumerate(np.arange(0, 2.01, .4)):
    yb = AMP / 2 * (np.cos(k1 * (xb - .9) - w1 * t) + np.cos(k2 * (xb - .9) - w2 * t))
    X0 = ox + n_ * dX; Y0 = oy + n_ * dY
    xx = X0 + xb / 3.2 * W_; yy = Y0 + yb / AMP * esc_y
    ax.plot([X0, X0 + W_], [Y0, Y0], color="#1A4A58", lw=.8, zorder=2)
    ax.plot(xx, yy, color=X, lw=1.6, zorder=4)
    for a_, b_ in zip(xx, yy): ax.add_patch(Circle((a_, b_), .035, fc=WH, ec=MAS, lw=.5, zorder=5))
    M(ax, X0 + W_ + .12, Y0 - .08, [("t=%s\,\mathrm{s}" % f"{t:.1f}".replace(".", "{,}"), DIM)], size=12)
    xg = .9 + vgb * t; xcr = .9 + vfb * t
    ycr = AMP / 2 * (np.cos(k1 * (xcr - .9) - w1 * t) + np.cos(k2 * (xcr - .9) - w2 * t))
    gr_pts.append((X0 + xg / 3.2 * W_, Y0 + esc_y + .1)); cr_pts.append((X0 + xcr / 3.2 * W_, Y0 + ycr / AMP * esc_y + .1))
    ponto(ax, *gr_pts[-1], CIA, r=.07); ponto(ax, *cr_pts[-1], ANG, r=.07)
ax.plot(*zip(*gr_pts), color=CIA, lw=2.2, zorder=6); ax.plot(*zip(*cr_pts), color=ANG, lw=2.2, zorder=6)
T(ax, ox, -3.42, "FOTOS A CADA 0,4 s · LINHA ÂMBAR = UMA CRISTA · LINHA CIANO = O GRUPO", GEO, size=11)
coluna(ax, [[("@CRISTA: ", ANG), (r"\bar k", LIMA), ("x-", WH), (r"\bar\omega", VEL), ("t=", WH), ("@CONST.", WH), (r"\ \Rightarrow\ ", WH), ("v_\\varphi", VEL), ("=", WH), (r"\bar\omega", VEL), ("/", WH), (r"\bar k", LIMA)],
            [("@GRUPO: ", CIA), (r"\frac{\Delta k}{2}", LIMA), ("x-", WH), (r"\frac{\Delta\omega}{2}", VEL), ("t=", WH), ("@CONST.", WH), (r"\ \Rightarrow\ ", WH), ("v_g", VEL), ("=", WH), (r"\Delta\omega", VEL), ("/", WH), (r"\Delta k", LIMA)],
            [(r"\Delta k\rightarrow0:\ ", WH), ("v_g", VEL), ("=", WH), (r"d\omega", VEL), ("/", WH), ("dk", LIMA)],
            [(r"\lambda_1=0{,}38,\ \lambda_2=0{,}42\,\mathrm{m}:", LIMA)],
            [(r"\Delta\omega", VEL), ("/", WH), (r"\Delta k", LIMA), (r"=1{,}11/1{,}57\approx0{,}71\,\mathrm{m/s}", WH)]], y0=2.5, passo=.85, size=21)
moldura(ax, COLX - .15, 2.5 - 2 * .85 - .32, 4.3, 2.5 - 2 * .85 + .55)
salvar(fig, "10_B2-2_cascata_duas_velocidades.jpg")

# 11 B2-3 · secante × tangente
fig, ax = tela("SECANTE E TANGENTE")
painel(ax, x0=-7.0, y0=-3.0, esc=1.25, L=6.5)
k0 = 15.708; w0_ = w_cadeia(k0); vg0 = V * np.cos(k0 * A_ESP / 2); vf0 = w0_ / k0
ax.plot([kx(0), kx(k0 + 3)], [wy(0), wy(vf0 * (k0 + 3))], color=ANG, lw=2.4, zorder=5)
kt = np.array([k0 - 9, k0 + 9]); ax.plot(kx(kt), wy(w0_ + vg0 * (kt - k0)), color=CIA, lw=2.4, zorder=5)
ax.plot([kx(k0)], [wy(w0_)], "o", color=WH, ms=7, zorder=7)
ax.plot([kx(k0 - 5), kx(k0), kx(k0)], [wy(w0_ - 5 * vf0)] * 2 + [wy(w0_)], color=ANG, lw=1.2, zorder=5)
ax.plot([kx(k0), kx(k0 + 5), kx(k0 + 5)], [wy(w0_)] * 2 + [wy(w0_ + 5 * vg0)], color=CIA, lw=1.2, zorder=5)
M(ax, kx(9.5), wy(3.2), [("v_\\varphi", VEL), ("@ = INCLINAÇÃO", ANG)], size=17)
M(ax, kx(21.5), wy(12.0), [("v_g", VEL), ("@ = TANGENTE", CIA)], size=17)
M(ax, kx(23) + .12, wy(23) - .05, [("@CORDA LISA", WH)], size=14)
coluna(ax, [[("v_\\varphi", VEL), ("@ = INCLINAÇÃO DA RETA DA ORIGEM", ANG)],
            [("v_g", VEL), ("@ = INCLINAÇÃO DA TANGENTE", CIA)],
            None,
            [("@CORDA LISA: ", WH), (r"\omega=", VEL), ("v", VEL), ("k", LIMA), (r"\ \Rightarrow\ ", WH), ("v_\\varphi=v_g=v", VEL)]], y0=2.2, passo=.8, size=23)
salvar(fig, "11_B2-3_secante_tangente.jpg")

# 12 B3-1 · v_g na cadeia
fig, ax = tela("A VELOCIDADE DE GRUPO NA CADEIA")
M(ax, COLX, 3.1, [("v_\\varphi", VEL), ("=", WH), (r"\omega", VEL), ("/", WH), ("k", LIMA), (r"\qquad", WH), ("v_g", VEL), ("=", WH), (r"d\omega", VEL), ("/", WH), ("dk", LIMA)], size=23)
moldura(ax, COLX - .12, 2.85, 6.2, 3.6, cor=GEO)
p = dict(ESTREITO); xs = np.arange(0, 3.0001, A_ESP); y = AMP * np.cos(2 * np.pi / .4 * xs - .7)
corda(ax, p, xs, y)
painel(ax)
k0 = 15.708; ax.plot([kx(k0)], [wy(w_cadeia(k0))], "o", color=WH, ms=6, zorder=7)
kt = np.array([k0 - 8, k0 + 8]); ax.plot(kx(kt), wy(w_cadeia(k0) + V * np.cos(np.pi / 4) * (kt - k0)), color=CIA, lw=2, zorder=5)
tx, ty, s_ = -4.4, -.25, 1.05
ax.add_patch(Polygon([(tx, ty), (tx + s_, ty), (tx + s_, ty + s_)], closed=True, fill=False, ec=GEO, lw=1.6, zorder=6))
ax.add_patch(Arc((tx, ty), .7, .7, theta1=0, theta2=45, color=ANG, lw=1.4, zorder=6))
M(ax, tx + .45, ty + .1, [("45^\circ", ANG)], size=13)
M(ax, tx + s_ / 2, ty - .32, [(r"\frac{\sqrt{2}}{2}", WH)], size=15, ha="center")
M(ax, tx + s_ + .1, ty + s_ / 2 - .1, [(r"\frac{\sqrt{2}}{2}", WH)], size=15)
M(ax, tx + .36, ty + .6, [("1", WH)], size=15)
L = [[("v_g", VEL), ("=", WH), (r"\frac{d}{dk}[2\omega_0\,\mathrm{sen}(ka/2)]", WH), ("=", WH), (r"2\omega_0", VEL), (r"\cdot\cos(ka/2)\cdot", WH), (r"\frac{a}{2}", GEO)],
     [("v_g", VEL), ("=", WH), (r"\omega_0", VEL), ("a", GEO), (r"\cos(ka/2)=", WH), ("v", VEL), (r"\cos(ka/2)", WH)],
     [(r"\lambda=0{,}40\,\mathrm{m}:", LIMA), (r"\ ka/2=15{,}7\cdot0{,}10/2=\pi/4", WH)],
     [("v_g", VEL), (r"=1{,}0\cdot\cos(\pi/4)=\sqrt{2}/2\approx0{,}71\,\mathrm{m/s}", WH)],
     [("v_\\varphi", VEL), (r"=0{,}90\,\mathrm{m/s}\ >\ ", WH), ("v_g", VEL), (r"=0{,}71\,\mathrm{m/s}", WH)]]
for i, parts in enumerate(L): M(ax, COLX, 2.0 - i * .8, parts, size=22)
moldura(ax, COLX - .12, 2.0 - .8 - .3, 6.6, 2.0 - .8 + .5)
salvar(fig, "12_B3-1_vg_cadeia.jpg")

# 13 B3-2 · resposta do gancho
fig, ax = tela("A CRISTA ATRAVESSA O GRUPO")
p = LARGO; t = 4.2
xs, y, env, _ = pacote(t, .40, .50, 0.4)
corda(ax, p, xs, y); xg = xs[np.argmax(env)]; xc = crista(xs, y, xg + .3)
ponto(ax, PXm(p, xg), Yv(p, -env.max()) - .28, CIA); M(ax, PXm(p, xg), Yv(p, -env.max()) - .78, [("0{,}71\,\mathrm{m/s}", CIA)], size=17, ha="center")
ponto(ax, PXm(p, xc), Yv(p, np.interp(xc, xs, y)) + .25, ANG); M(ax, PXm(p, xc), Yv(p, AMP) + .72, [("0{,}90\,\mathrm{m/s}", ANG)], size=17, ha="center")
rx0, rx1 = PXm(p, xg - .9), PXm(p, xg + .9)
ax.plot([rx0, rx1], [-1.15, -1.15], color=GEO, lw=1.6, zorder=4)
for i in range(19): ax.plot([rx0 + i * (rx1 - rx0) / 18] * 2, [-1.15, -1.15 + (.14 if i % 3 == 0 else .07)], color=GEO, lw=1, zorder=4)
T(ax, (rx0 + rx1) / 2, -1.42, "RÉGUA QUE ANDA COM O GRUPO", GEO, size=11, ha="center")
topo_pergunta(ax, "A CRISTA FUGIU DO GRUPO. QUAL É A VELOCIDADE DA ONDA?"); check(ax)
M(ax, 0, -2.0, [("@CRISTA: ", ANG), ("v_\\varphi", VEL), (r"=0{,}90\,\mathrm{m/s}", WH), ("@   ·   GRUPO: ", CIA), ("v_g", VEL), (r"=0{,}71\,\mathrm{m/s}", WH)], size=24, ha="center")
M(ax, 0, -2.75, [("@DENTRO DO GRUPO: ", WH), ("0{,}90-0{,}71=0{,}19\,\mathrm{m/s}", WH), ("@   ·   NASCE ATRÁS, SOME NA FRENTE", WH)], size=21, ha="center")
legenda_palco(ax)
salvar(fig, "13_B3-2_resposta_gancho.jpg")

# 14 B3-3 · borda: grupo parado + acima do teto
fig, ax = tela("NO TETO, O GRUPO PARA")
p = dict(LARGO, y=1.6)
xs, y, env, _ = pacote(np.pi / 2, .20, .60, 3.0, L=60)      # t = π/2 s: cos(20t) = 1, contas no extremo
corda(ax, p, xs, y); xg = xs[np.argmax(env)]
ponto(ax, PXm(p, xg), Yv(p, -env.max()) - .28, CIA)
M(ax, PXm(p, xg) + .35, Yv(p, -env.max()) - .38, [("v_g=0", VEL)], size=17)
p2 = dict(LARGO, y=-.9); xb = np.arange(0, 6.0001, A_ESP)
r = np.exp(-np.arccosh((2 * np.pi * 4) ** 2 / (2 * W0 ** 2) - 1))
ye = AMP * (-1.0) ** np.arange(len(xb)) * r ** np.arange(len(xb))
corda(ax, p2, xb, ye); mao(ax, PXm(p2, 0), Yv(p2, ye[0]))
M(ax, -7.5, -1.85, [("@4,0 Hz > 3,18 Hz", GEO)], size=16)
painel(ax, x0=4.0, y0=-3.0, esc=.48, reta=False, marcas=False)
ax.plot([kx(26), kx(31.416)], [wy(20)] * 2, color=CIA, lw=2.4, zorder=6)
coluna(ax, [[(r"\lambda=2a:\ ", LIMA), ("v_g", VEL), ("=", WH), ("v", VEL), (r"\cos(\pi/2)=0", WH)],
            [("@TANGENTE DEITADA NO TETO: O GRUPO PARA", CIA)],
            [("@ACIMA DE ", WH), (r"2\omega_0", VEL), ("@: A CADEIA NÃO LEVA ONDA", WH)]], y0=-2.0, passo=.62, x=-2.6, size=19)
legenda_palco(ax)
salvar(fig, "14_B3-3_teto_filtro.jpg")

# 15 B4-1 · a energia anda com o grupo
fig, ax = tela("QUEM LEVA A ENERGIA")
p = LARGO; t = 3.0
xs, y, env, yd = pacote(t, .40, .50, 0.8)
corda(ax, p, xs, y); xg = xs[np.argmax(env)]; xc = crista(xs, y, xg + .25)
ponto(ax, PXm(p, xg), Yv(p, -env.max()) - .28, CIA); ponto(ax, PXm(p, xc), Yv(p, np.interp(xc, xs, y)) + .25, ANG)
K = .5 * M_CONTA * yd ** 2; dU = .5 * FT / A_ESP * (np.roll(y, -1) - y) ** 2; U = .5 * (dU + np.roll(dU, 1))
sel = (xs >= 0) & (xs <= 6); escE = 1.25 / (K + U)[sel].max()
for xm, kk_, uu_ in zip(xs[sel], K[sel], U[sel]):
    xx = PXm(p, xm)
    ax.plot([xx, xx], [-2.05, -2.05 + kk_ * escE], color=CIA, lw=4, solid_capstyle="butt", zorder=4)
    ax.plot([xx, xx], [-2.05 + kk_ * escE, -2.05 + (kk_ + uu_) * escE], color=MAG, lw=4, solid_capstyle="butt", zorder=4)
ax.plot([-7, 7], [-2.05, -2.05], color=GEO, lw=1, zorder=3)
Em = (np.abs(np.fft.ifft(np.fft.fft(y + 1j * yd / w_cadeia(2 * np.pi / .4)))) ** 2)
Em = .5 * M_CONTA * w_cadeia(2 * np.pi / .4) ** 2 * env ** 2
ax.plot(PXm(p, xs[sel]), -2.05 + Em[sel] * escE, color=CIA, lw=2.0, zorder=5, alpha=.95)
T(ax, PXm(p, xg) + 1.2, -1.0, "CONTORNO = MÉDIA NUM PERÍODO", CIA, size=11)
T(ax, -7.6, -1.8, "ENERGIA POR CONTA", GEO, size=12)
M(ax, -7.6, -1.3, [("K", CIA), ("@ CINÉTICA  ", GEO), ("U", MAG), ("@ DO FIO", GEO)], size=16)
legenda_centro(ax, -2.75, [("@A ENERGIA ANDA COM ", WH), ("v_g", VEL), ("@   ·   SINAL = GRUPO", WH)], size=24)
ax.add_patch(FancyBboxPatch((4.0, -3.55), 3.5, .62, boxstyle="round,pad=0,rounding_size=.08", fc="#0A1E28", ec=GEO, lw=1.2, zorder=7))
M(ax, 5.75, -3.33, [("@RAIO X NO VIDRO: ", WH), ("v_\\varphi", VEL), (">c", WH), ("@ · ", WH), ("v_g", VEL), ("<c", WH)], size=15, ha="center", z=8)
M(ax, .1, -3.3, [("v_\\varphi", VEL), ("@ PODE PASSAR DE ", WH), ("c", WH), ("@; O SINAL NÃO", WH)], size=21, ha="center")
salvar(fig, "15_B4-1_energia_grupo.jpg")

# 16 B4-2 · o grupo se espalha (palco extra-largo, 12 m, enquadramento fixo)
fig, ax = tela("POR QUE O NOME É DISPERSÃO")
pA = dict(x0=-7.0, x1=7.0, y=1.7, metros=12.0, r=.045); pB = dict(pA, y=-.7)
t = 8.0
AMPL = 8.0                                   # v2: amplitude real 5 cm (a mesma do vídeo), desenhada 8×
xs, y, env, _ = pacote(t, .40, .25, 1.0, L=60, amp=.05)
xsl, yl, envl, _ = pacote(t, .40, .25, 1.0, rel="lisa", dx=.02, L=60, amp=.05)
corda(ax, pA, xs, y, lw=1.4); envoltoria(ax, pA, xs, env)
corda(ax, pB, xsl, yl, lw=1.6, contas=False)          # corda lisa: fio contínuo + marcadores GEO pequenos
for xb in np.arange(0, 12.0001, .1):
    ax.add_patch(Circle((PXm(pB, xb), Yv(pB, np.interp(xb, xsl, yl))), .03, fc=WH, ec=GEO, lw=.5, zorder=5))
for pp, xx0 in ((pA, 1.0), (pB, 1.0)):
    ax.plot([PXm(pp, xx0)] * 2, [pp["y"] - .5, pp["y"] + .5], color=GEO, lw=1, ls=(0, (2, 3)), alpha=.6, zorder=2)
T(ax, -7.6, 2.75, "CADEIA · t = 8,0 s", GEO, size=13); T(ax, -7.6, .35, "CORDA LISA · t = 8,0 s", GEO, size=13)
T(ax, PXm(pA, 1.0), pA["y"] - .75, "SAÍDA", GEO, size=10, ha="center")
w2 = (env ** 2); xm = (xs * w2).sum() / w2.sum(); sg = np.sqrt((w2 * (xs - xm) ** 2).sum() / w2.sum())
chave_h(ax, PXm(pA, xm - 2 * sg), PXm(pA, xm + 2 * sg), 2.45, X1, lbl_parts=[("@MAIS LARGO E MAIS BAIXO", X1)], size=14)
legenda_centro(ax, -2.2, [("@CADA PEDAÇO DO GRUPO TEM SEU ", WH), ("v_g", VEL), ("@  ·  O GRUPO SE ESPALHA", WH)], size=23)
legenda_centro(ax, -2.85, [("@CORDA LISA: NÃO SE ESPALHA", WH)], size=21)
ax.add_patch(FancyBboxPatch((4.3, -3.6), 3.2, .62, boxstyle="round,pad=0,rounding_size=.08", fc="#0A1E28", ec=GEO, lw=1.2, zorder=7))
T(ax, 5.9, -3.29, "FIBRA ÓPTICA: O PULSO ALARGA", WH, size=12, ha="center", z=8)
legenda_palco(ax, txt="VISTA DE CIMA · 12 m DE CORDA · AMPLIADO 8×")
salvar(fig, "16_B4-2_grupo_espalha.jpg")
AMPL = 4.0

# 17 B5-1 · água profunda
fig, ax = tela("AS ONDAS DO LAGO")
pW = dict(x0=-7.0, x1=-0.6, y=1.0, metros=8.0, r=0)
xs, y, env, _ = pacote(2.0, 1.0, 1.2, 2.0, rel="agua", dx=.02, L=80, amp=.06)
sel = (xs >= 0) & (xs <= 8)
xx = PXm(pW, xs[sel]); yy = pW["y"] + y[sel] * 6
ax.fill_between(xx, yy, -2.6, color=AGUA, alpha=.6, zorder=2, lw=0)
ax.plot(xx, yy, color=X, lw=2.2, zorder=4)
xg = xs[np.argmax(env)]; xc = crista(xs, y, xg + .5)
ponto(ax, PXm(pW, xg), pW["y"] - env.max() * 6 - .3, CIA); ponto(ax, PXm(pW, xc), pW["y"] + np.interp(xc, xs, y) * 6 + .25, ANG)
T(ax, -6.9, -2.3, "ÁGUA PROFUNDA · CORTE DE LADO", GEO, size=12)
coluna(ax, [[("v_\\varphi", VEL), ("=", WH), ("<R", WH), ("g", ACC), (r"\lambda", LIMA), (r"/2\pi", WH), ("R>", WH), ("@  (DADA)", GEO)],
            [(r"\lambda", LIMA), (r"=2\pi/", WH), ("k", LIMA), (r"\ \Rightarrow\ ", WH), ("v_\\varphi", VEL), ("=", WH), ("<R", WH), ("g", ACC), ("/", WH), ("k", LIMA), ("R>", WH)],
            [(r"\omega", VEL), ("=", WH), ("k", LIMA), ("v_\\varphi", VEL), ("=", WH), ("k", LIMA), ("<R", WH), ("g", ACC), ("/", WH), ("k", LIMA), ("R>", WH), ("=", WH), ("<R", WH), ("g", ACC), ("k", LIMA), ("R>", WH)],
            [("v_g", VEL), ("=", WH), (r"d\omega", VEL), ("/", WH), ("dk", LIMA), ("=", WH), ("g", ACC), (r"/(2", WH), ("<R", WH), ("g", ACC), ("k", LIMA), ("R>", WH), (")", WH), (r"=\frac{1}{2}", WH), ("<R", WH), ("g", ACC), ("/", WH), ("k", LIMA), ("R>", WH)],
            [("v_g", VEL), (r"=\frac{1}{2}", WH), ("v_\\varphi", VEL)]], y0=2.5, passo=.9, size=24)
moldura(ax, COLX - .15, 2.5 - 4 * .9 - .3, 3.3, 2.5 - 4 * .9 + .6)
salvar(fig, "17_B5-1_agua_profunda.jpg")

# 18 B5-2 · a pedra no lago
fig, ax = tela("A PEDRA NO LAGO")
xs, y, env, _ = pacote(3.0, 1.0, 1.2, 2.0, rel="agua", dx=.02, L=80, amp=.06)
sel = (xs >= 0) & (xs <= 8); xx = PXm(pW, xs[sel]); yy = pW["y"] + y[sel] * 6
ax.fill_between(xx, yy, -2.6, color=AGUA, alpha=.6, zorder=2, lw=0); ax.plot(xx, yy, color=X, lw=2.2, zorder=4)
xg = xs[np.argmax(env)]; xc = crista(xs, y, xg + .9)
ponto(ax, PXm(pW, xg), pW["y"] - env.max() * 6 - .3, CIA); M(ax, PXm(pW, xg), pW["y"] - env.max() * 6 - .8, [("0{,}62\,\mathrm{m/s}", CIA)], size=16, ha="center")
ponto(ax, PXm(pW, xc), pW["y"] + np.interp(xc, xs, y) * 6 + .25, ANG); M(ax, PXm(pW, xc), pW["y"] + .95, [("1{,}25\,\mathrm{m/s}", ANG)], size=16, ha="center")
cx, cy = 4.3, -1.35
ax.add_patch(Circle((cx, cy), 1.55, fill=False, ec=CIA, lw=1.6, ls=(0, (5, 4)), zorder=4))
for rr, al in [(.85, .3), (1.05, .7), (1.25, 1.0), (1.45, .45)]:
    ax.add_patch(Circle((cx, cy), rr, fill=False, ec=X, lw=1.6, alpha=al, zorder=4))
ax.add_patch(Circle((cx, cy), .06, fc=GEO, zorder=5))
T(ax, cx, cy - 1.85, "VISTO DE CIMA", GEO, size=11, ha="center")
T(ax, -6.9, -2.3, "ÁGUA PROFUNDA · CORTE DE LADO", GEO, size=12)
coluna(ax, [[(r"\lambda=1{,}0\,\mathrm{m}:\ ", LIMA), ("v_\\varphi", VEL), ("=", WH), ("<R", WH), (r"9{,}8\cdot1{,}0/2\pi", WH), ("R>", WH), ("=1{,}25\,\mathrm{m/s}", WH)],
            [("v_g", VEL), (r"=1{,}25/2\approx0{,}62\,\mathrm{m/s}", WH)],
            [("@CRISTAS NASCEM DENTRO DO ANEL E SOMEM NA BORDA", WH)]], y0=2.5, passo=.8, size=21)
salvar(fig, "18_B5-2_pedra_lago.jpg")

# 19 S1 · síntese
fig, ax = tela("SÍNTESE")
p = dict(x0=-7.3, x1=-3.0, y=1.4, metros=3.0, r=.06)
xs, y, env, _ = pacote(2.4, .40, .40, .4, L=40)
corda(ax, p, xs, y); xg = xs[np.argmax(env)]; xc = crista(xs, y, xg + .2)
ponto(ax, PXm(p, xg), Yv(p, -env.max()) - .25, CIA, r=.08); ponto(ax, PXm(p, xc), Yv(p, np.interp(xc, xs, y)) + .22, ANG, r=.08)
painel(ax, x0=-7.0, y0=-3.0, esc=.75, marcas=False)
k0 = 15.708; ax.plot([kx(0), kx(k0)], [wy(0), wy(w_cadeia(k0))], color=ANG, lw=1.8, zorder=5)
kt = np.array([k0 - 7, k0 + 7]); ax.plot(kx(kt), wy(w_cadeia(k0) + V * np.cos(np.pi / 4) * (kt - k0)), color=CIA, lw=1.8, zorder=5)
topo_pergunta(ax, "A CRISTA FUGIU DO GRUPO. QUAL É A VELOCIDADE DA ONDA?", ok=False)
check(ax)
coluna(ax, [[("@CRISTA: ", ANG), ("v_\\varphi", VEL), ("=", WH), (r"\omega", VEL), ("/", WH), ("k", LIMA)],
            [("@GRUPO (ENERGIA, SINAL): ", CIA), ("v_g", VEL), ("=", WH), (r"d\omega", VEL), ("/", WH), ("dk", LIMA)],
            [("@CADEIA: ", WH), (r"\omega", VEL), ("=2", WH), (r"\omega_0", VEL), (r"\,\mathrm{sen}(", WH), ("k", LIMA), ("a", GEO), ("/2)", WH), (r"\ \cdot\ ", WH), ("v_g", VEL), ("=", WH), ("v", VEL), (r"\cos(", WH), ("k", LIMA), ("a", GEO), ("/2)", WH)],
            [("@CORDA LISA: ", WH), (r"\omega=", VEL), ("v", VEL), ("k", LIMA), (r"\ \Rightarrow\ ", WH), ("v_\\varphi=v_g", VEL)]], y0=1.9, passo=.95, x=-1.6, size=24)
salvar(fig, "19_S1_sintese.jpg")

# 20 S2 · CTA
fig, ax = tela("PRÓXIMO VÍDEO")
p = LARGO; xs, y, env, _ = pacote(4.0, .40, .50, .4)
corda(ax, p, xs, y)
T(ax, 0, 2.6, "PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO", TURQ, size=18, ha="center")
T(ax, 0, -1.4, "DESAFIO: CONTAS A CADA 5,0 cm.", WH, size=26, ha="center")
M(ax, 0, -2.25, [("@QUAL ", WH), (r"\lambda", LIMA), ("@ FAZ O GRUPO ANDAR COM METADE DE ", WH), ("v", VEL), ("@?", WH)], size=30, ha="center")
salvar(fig, "20_S2_cta.jpg")

if FALTA: print("faltam camadas 3D:", FALTA)

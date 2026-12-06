"""Quadros-alvo v2 do EP. 11 (v1 + auditoria: sen, cores por grandeza, sobreposições, barras mais baixas) · batimento como troca de energia (yt_0083).
Rodar:  python3 qa23t2_v2.py SAIDA [prefixos...]    (ex.: python3 qa23t2.py . 07 15)
1 u = 120 px, origem no centro. Bancada do EP. 10 (paredes −7 e 0, blocos −5 e −2, 1 u = 12 cm).
Os números vêm da solução exata x1 = A cos(Δωt/2) cos ω̄t, x2 = A sen(Δωt/2) sen ω̄t (verificação 3d/3e)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base23 import *

TP = 6.654   # passagem π/Δω
D = lambda x: x * UCM * 100   # metros → u da bancada (6 cm = 0,5 u)
OM1 = "\\omega_1"; OM2 = "\\omega_2"; OMB = "\\bar{\\omega}"; DOM = "\\Delta\\omega "; KAP = "\\kappa"


# ─────────────── 01 H1 · puxão ───────────────
fig, ax = tela(None)
T(ax, -3.5, 3.05, "PARA ONDE FOI O MOVIMENTO DO PRIMEIRO BLOCO?", WH, size=24, ha="center")
dupla(ax, 0.0, d1=0.5)
T(ax, -3.5, -.55, "MOLA DO MEIO FRACA", KM, size=13, ha="center")
barras(ax, 0.0, 1.0, 0.0)
seta(ax, -5, -1.05, .5, 0, X1, lw=2.4, hw=.22, hl=.4); M(ax, -4.35, -1.17, [("6\\,\\mathrm{cm}", X1)], size=20)
T(ax, 4.5, 2.0, "t = 0,0 s", VEL, size=24, ha="center")
T(ax, 3.5, -.8, "O BLOCO 1 VAI PARANDO, O BLOCO 2 VAI ACORDANDO", WH, size=19, ha="center")
salvar(fig, "01_H1_puxao.jpg")

# ─────────────── 02 H1 · passagem + pergunta ───────────────
fig, ax = tela(None)
T(ax, -3.5, 3.05, "COMO A ENERGIA PASSA INTEIRA PARA O VIZINHO E VOLTA?", WH, size=22, ha="center")
x1, x2 = xs(TP); f1, f2 = ens(TP)
dupla(ax, 0.0, d1=D(x1), d2=D(-0.06))
barras(ax, 0.0, f1, f2)
T(ax, -3.5, -.55, "MOLA DO MEIO FRACA", KM, size=13, ha="center")
T(ax, 4.5, 2.0, "t = 6,7 s", VEL, size=24, ha="center")
T(ax, 3.5, -.8, "EM 6,7 s: TUDO NO BLOCO 2", WH, size=22, ha="center")
T(ax, 3.5, -1.6, "EM 13,3 s: TUDO DE VOLTA NO BLOCO 1", DIM, size=17, ha="center")
salvar(fig, "02_H1_passagem.jpg")

# ─────────────── 03 A1 · título e retomada dos modos ───────────────
fig, ax = tela("BATIMENTO COMO TROCA DE ENERGIA")
T(ax, 0, 2.75, "FÍSICA II · EP. 11", TURQ, size=16, ha="center")
T(ax, 0, 2.2, "BATIMENTO COMO TROCA DE ENERGIA", WH, size=30, ha="center")
T(ax, 0, 1.6, "NESTE VÍDEO: DOIS JEITOS DE VER A MESMA TROCA", DIM, size=17, ha="center")
dupla(ax, -.6, d1=.5, d2=.5, ox=-.2, s=.55, rot=False)
dupla(ax, -.6, d1=.5, d2=-.5, ox=4.6, s=.55, rot=False)
for xx in (-2.95, -1.3): seta(ax, xx - .2, -.9, .45, 0, X, lw=2, hw=.15, hl=.3)
seta(ax, 1.85, -.9, .45, 0, X, lw=2, hw=.15, hl=.3); seta(ax, 3.75, -.9, -.45, 0, X, lw=2, hw=.15, hl=.3)
M(ax, -2.1, -1.75, [("@EM FASE · ", WH), (OM1, VEL), ("=", WH), ("<R", WH), ("k", KM), ("/", WH), ("m", MAS), ("R>", WH)], size=24, ha="center")
M(ax, 2.7, -1.75, [("@EM OPOSIÇÃO · ", WH), (OM2, VEL), ("=", WH), ("<R", WH), ("(", WH), ("k", KM), ("+2", WH), (KAP, KM), (")/", WH), ("m", MAS), ("R>", WH)], size=24, ha="center")
M(ax, -2.1, -2.45, [("4{,}00\\ \\mathrm{rad/s}", WH)], size=22, ha="center")
M(ax, 2.7, -2.45, [("4{,}47\\ \\mathrm{rad/s}", WH)], size=22, ha="center")
salvar(fig, "03_A1_titulo_modos.jpg")

# ─────────────── 04 R1 · ensino médio ───────────────
fig, ax = tela("COMO VOCÊ VIU NO ENSINO MÉDIO")
ax.add_patch(FancyBboxPatch((-4.6, -2.3), 9.2, 4.9, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.6, zorder=6, alpha=.96))
T(ax, -4.3, 2.25, "ENSINO MÉDIO", GEO, size=12, z=7); T(ax, 0, 1.75, "COMO VOCÊ VIU NO ENSINO MÉDIO", WH, size=22, ha="center", z=7)
for i, (txt, parts) in enumerate([("DOIS SONS DE FREQUÊNCIAS PRÓXIMAS", None), ("O VOLUME SOBE E DESCE: BATIMENTO", None), (None, [("f_{bat}", VEL), ("=", WH), ("f_2", VEL), ("-", WH), ("f_1", VEL)])]):
    y = .85 - 1.0 * i
    if txt: T(ax, -2.6, y, txt, WH, size=19, z=7)
    else: M(ax, -2.6, y - .12, parts, size=32, z=7)
# desenhinhos
diapasao(ax, -3.85, .5, h=.75); diapasao(ax, -3.4, .5, h=.75)
tt = np.linspace(0, 1, 300); ax.plot(-3.95 + .7 * tt, -.15 + .22 * np.cos(2 * np.pi * tt) * np.cos(40 * tt), color=X, lw=1.5, zorder=7)
T(ax, -3.65, -1.15, "=", GEO, size=24, ha="center", z=7)
selo(ax, 0, -1.85, "ENSINO SUPERIOR: QUEM BATE AQUI? E PARA ONDE VAI A ENERGIA?", TURQ, size=15)
salvar(fig, "04_R1_ensino_medio.jpg")

# ─────────────── 05 B1-1 · metade de cada modo ───────────────
fig, ax = tela("UMA PUXADA SÓ É METADE DE CADA MODO")
dupla(ax, 1.0, d1=.5)
seta(ax, -5, .65, .5, 0, X1, lw=2.2, hw=.2, hl=.35); M(ax, -4.4, .53, [("A", X)], size=20)
dupla(ax, -2.0, d1=.25, d2=.25, ox=-3.95, s=.48, rot=False)
T(ax, -3.85, -1.6, "+", WH, size=30, ha="center")
for ox_, d2_ in ((-3.95, .25), (0.0, -.25)):
    seta(ax, ox_ + .48 * -5, -1.42, .48 * .25 * 2.2, 0, X, lw=2.2, hw=.16, hl=.22)
    seta(ax, ox_ + .48 * -2, -1.42, .48 * d2_ * 2.2, 0, X, lw=2.2, hw=.16, hl=.22)
dupla(ax, -2.0, d1=.25, d2=-.25, ox=0.0, s=.48, rot=False, num=False)
T(ax, -5.6, -2.55, "EM FASE: 3 cm E 3 cm", X, size=14, ha="center"); T(ax, -1.65, -2.55, "OPOSIÇÃO: 3 cm E −3 cm", X, size=14, ha="center")
T(ax, -3.6, -3.15, "BLOCO 1: 3 + 3 = 6 cm     BLOCO 2: 3 − 3 = 0", WH, size=15, ha="center")
col(ax, 0, [("x_1(0)", X1), ("=", WH), ("A", X), (",\\ \\ ", WH), ("x_2(0)", X2), ("=0", WH)])
col(ax, 1, [("q_1", X), ("=", WH), ("(x_1", X1), ("+", WH), ("x_2)", X2), ("/2", WH), (",\\ \\ ", WH), ("q_2", X), ("=", WH), ("(x_1", X1), ("-", WH), ("x_2)", X2), ("/2", WH)])
col(ax, 2, [("q_1(0)", X), ("=", WH), ("(A", X), ("+0)/2=", WH), ("A/2", X)])
col(ax, 3, [("q_2(0)", X), ("=", WH), ("(A", X), ("-0)/2=", WH), ("A/2", X)])
salvar(fig, "05_B1-1_metade_cada_modo.jpg")

# ─────────────── 06 B1-2 · cada modo no seu ritmo ───────────────
fig, ax = tela("CADA MODO NO SEU RITMO")
dupla(ax, 1.4, d1=.25 * np.cos(W1n * 2.2), d2=.25 * np.cos(W1n * 2.2), ox=-3.0, s=.55, rot=False)
dupla(ax, -1.6, d1=.25 * np.cos(W2n * 2.2), d2=-.25 * np.cos(W2n * 2.2), ox=-3.0, s=.55, rot=False)
M(ax, -4.95, 2.65, [("@EM FASE · ", WH), (OM1, VEL)], size=19, ha="center"); M(ax, -4.95, -.35, [("@EM OPOSIÇÃO · ", WH), (OM2, VEL)], size=19, ha="center")
for yy, w in ((1.85, W1n), (-1.15, W2n)):
    ax.add_patch(Circle((-.6, yy), .32, fill=False, ec=GEO, lw=1.2, zorder=4)); a = w * 2.2
    ax.plot([-.6, -.6 + .32 * np.cos(a)], [yy, yy + .32 * np.sin(a)], color=ANG, lw=2, zorder=5); ax.add_patch(Circle((-.6 + .32 * np.cos(a), yy + .32 * np.sin(a)), .05, color=ANG, zorder=6))
col(ax, 0, [("q_1", X), ("=", WH), ("(A/2)", X)] + W("\\cos\\," + OM1 + "t,\\ \\ ") + [("q_2", X), ("=", WH), ("(A/2)", X)] + W("\\cos\\," + OM2 + "t"), size=26)
col(ax, 1, [("x_1", X1), ("=", WH), ("q_1", X), ("+", WH), ("q_2", X), ("=", WH), ("(A/2)", X)] + W("(\\cos\\," + OM1 + "t+\\cos\\," + OM2 + "t)"), size=26)
col(ax, 2, [("x_2", X2), ("=", WH), ("q_1", X), ("-", WH), ("q_2", X), ("=", WH), ("(A/2)", X)] + W("(\\cos\\," + OM1 + "t-\\cos\\," + OM2 + "t)"), size=26)
col(ax, 3, [("t=0:\\ ", WH), ("x_1", X1), ("=", WH), ("A", X), (",\\ ", WH), ("x_2", X2), ("=0", WH), ("@  ✓", TURQ)], size=26)
salvar(fig, "06_B1-2_cada_modo_seu_ritmo.jpg")

# ─────────────── 07 B1-3 · ponteiros opostos ───────────────
fig, ax = tela("OS DOIS MODOS SE DESENCONTRAM")
cx, cy, R = -4.0, -.3, 1.5
ax.add_patch(Circle((cx, cy), R, fill=False, ec=GEO, lw=1.3, ls=(0, (4, 4)), zorder=3))
a1 = W1n * TP; a2 = W2n * TP
for a, lb in ((a1, OM1), (a2, OM2)):
    seta(ax, cx, cy, R * np.cos(a), R * np.sin(a), X, lw=3, hw=.22, hl=.4)
    M(ax, cx + 1.25 * R * np.cos(a), cy + 1.25 * R * np.sin(a) - .1, [(lb, VEL)], size=22, ha="center")
ax.add_patch(Arc((cx, cy), .8, .8, theta1=np.degrees(a1 % (2 * np.pi)), theta2=np.degrees(a2 % (2 * np.pi)), color=ANG, lw=2, zorder=5))
selo(ax, cx, cy - R - 1.15, "MEIA VOLTA A MAIS", ANG, size=14)
T(ax, cx - 1.1, cy - R - .5, "VOLTAS: 4,24", WH, size=14, ha="center"); T(ax, cx + 1.1, cy - R - .5, "VOLTAS: 4,74", WH, size=14, ha="center")
ax.add_patch(Circle((-2.05, 1.75), .09, color=X1, zorder=6)); M(ax, -1.8, 1.63, [("@SOMA: ", X1), ("A_1", X), ("=0", WH)], size=20)
seta(ax, -2.05 - 1.5 * np.cos(a1) , -.3 - 1.5 * np.sin(a1), 3.0 * np.cos(a1), 3.0 * np.sin(a1), X2, lw=3.4, hw=.22, hl=.4)
M(ax, -1.8, -.42, [("@DIFERENÇA: ", X2), ("A_2", X), ("=", WH), ("A", X)], size=20)
T(ax, -1.8, -.95, "(COMPRIMENTOS)", DIM, size=12)
col(ax, 0, [(OM2, VEL), (">", WH), (OM1, VEL), ("@: O MODO EM OPOSIÇÃO VAI NA FRENTE", WH)], size=24)
col(ax, 1, [("(", WH), (OM2, VEL), ("-", WH), (OM1, VEL), (")\\,t=\\pi", WH)])
col(ax, 2, [("t=\\pi/(", WH), (OM2, VEL), ("-", WH), (OM1, VEL), (")", WH)])
col(ax, 3, [("A_1", X), ("=0,\\ \\ ", WH), ("A_2", X), ("=", WH), ("A", X)])
salvar(fig, "07_B1-3_ponteiros_opostos.jpg")

# ─────────────── 08 B1-4 · da soma ao produto ───────────────
fig, ax = tela("DA SOMA AO PRODUTO")
x0 = -7.3
M(ax, x0, 2.4, [(OMB, VEL), ("=(", WH), (OM1, VEL), ("+", WH), (OM2, VEL), (")/2,\\ \\ ", WH), (DOM, VEL), ("=", WH), (OM2, VEL), ("-", WH), (OM1, VEL)], size=28)
M(ax, x0, 1.55, [(OM1, VEL), ("=", WH), (OMB, VEL), ("-", WH), *W(DOM + "/2"), (",\\ \\ ", WH), (OM2, VEL), ("=", WH), (OMB, VEL), ("+", WH), *W(DOM + "/2")], size=28)
M(ax, x0, .7, [*W("\\cos(" + OMB + "t-" + DOM + "t/2)=\\cos\\," + OMB + "t\\,\\cos(" + DOM + "t/2)+\\mathrm{sen}\\," + OMB + "t\\,\\mathrm{sen}(" + DOM + "t/2)")], size=26)
M(ax, x0, -.05, [*W("\\cos(" + OMB + "t+" + DOM + "t/2)=\\cos\\," + OMB + "t\\,\\cos(" + DOM + "t/2)-\\mathrm{sen}\\," + OMB + "t\\,\\mathrm{sen}(" + DOM + "t/2)")], size=26)
M(ax, x0, -.85, [("@SOMA: ", WH), *W("2\\cos\\," + OMB + "t\\,\\cos(" + DOM + "t/2)"), ("@     DIFERENÇA: ", WH), *W("2\\mathrm{sen}\\," + OMB + "t\\,\\mathrm{sen}(" + DOM + "t/2)")], size=26)
M(ax, -3.2, -1.95, [("x_1", X1), ("=", WH), ("A", X), *W("\\cos(" + DOM + "t/2)"), *W("\\cos\\," + OMB + "t")], size=34, ha="center")
M(ax, 3.2, -1.95, [("x_2", X2), ("=", WH), ("A", X), *W("\\mathrm{sen}(" + DOM + "t/2)"), *W("\\mathrm{sen}\\," + OMB + "t")], size=34, ha="center")
moldura(ax, -6.4, -2.45, -0.0, -1.35, X1); moldura(ax, 0.1, -2.45, 6.4, -1.35, X2)
T(ax, 0, -3.0, "EXATO, PARA QUALQUER MOLA DO MEIO", DIM, size=16, ha="center")
salvar(fig, "08_B1-4_soma_produto.jpg")

# ─────────────── 09 B1-5 · leitura do produto ───────────────
fig, ax = tela("LENTO POR FORA, RÁPIDO POR DENTRO")
tn = 9.0
x1n, x2n = xs(tn)
dupla(ax, 1.0, d1=D(x1n), d2=D(x2n))
env_painel(ax, -.5, X1, tn, lambda t: AA * np.abs(np.cos(DW * t / 2)), lambda t: xs(t)[0], lbl=(("x_1", X1),), h=.9)
env_painel(ax, -2.5, X2, tn, lambda t: AA * np.abs(np.sin(DW * t / 2)), lambda t: xs(t)[1], lbl=(("x_2", X2),), h=.9)
for oy in (-.5, -2.5): ax.add_patch(Rectangle((-7 + TP * .5 - .06, oy - .85), .12, 1.7, color=ANG, alpha=.25, zorder=3))
ax.plot([-7 + tn * .5] * 2, [-3.45, .45], color=WH, lw=1, ls=(0, (2, 3)), alpha=.7, zorder=4)
ax.add_patch(Circle((-7 + tn * .5, -.5 + x1n * .75 / .06), .06, color=X1, zorder=6)); ax.add_patch(Circle((-7 + tn * .5, -2.5 + x2n * .75 / .06), .06, color=X2, zorder=6))
for c_, cc in ((-5 + D(x1n), X1), (-2 + D(x2n), X2)): ax.plot([c_, c_], [.88, 1.0], color=cc, lw=2.4, zorder=6)
col(ax, 0, [*W("\\cos\\," + OMB + "t,\\ \\mathrm{sen}\\," + OMB + "t"), ("@: O BALANÇO RÁPIDO", WH)], size=26)
col(ax, 1, [("A_1", X), ("=", WH), ("A", X), *W("\\cos(" + DOM + "t/2)"), ("@: AMPLITUDE LENTA DO 1", WH)], size=26)
col(ax, 2, [("A_2", X), ("=", WH), ("A", X), *W("\\mathrm{sen}(" + DOM + "t/2)"), ("@: AMPLITUDE LENTA DO 2", WH)], size=26)
col(ax, 3, [("@QUADRATURA: O MÁXIMO DE UM É O ZERO DO OUTRO", ANG)], size=24)
salvar(fig, "09_B1-5_lento_rapido.jpg")

# ─────────────── 10 B1-6 · números ───────────────
fig, ax = tela("QUANTO TEMPO DEMORA")
dupla(ax, 1.0, d1=D(xs(13.3)[0]), d2=D(xs(13.3)[1]))
env_painel(ax, -.6, X1, 13.9, lambda t: AA * np.abs(np.cos(DW * t / 2)), lambda t: xs(t)[0], lbl=None, h=.8)
env_painel(ax, -2.5, X2, 13.9, lambda t: AA * np.abs(np.sin(DW * t / 2)), lambda t: xs(t)[1], lbl=None, h=.8)
M(ax, -7.5, -.7, [("x_1", X1)], size=19, ha="center"); M(ax, -7.5, -2.6, [("x_2", X2)], size=19, ha="center")
chave_h(ax, -7, -7 + TP * .5 - .03, .35, VEL); T(ax, -7 + TP * .25, .56, "PASSAGEM", WH, size=12, ha="center")
chave_h(ax, -7 + TP * .5 + .03, -7 + 13.31 * .5, .35, VEL); T(ax, -3.0, .56, "E A VOLTA", WH, size=12, ha="center")
col(ax, 0, [(OM1, VEL), ("=4{,}00\\ \\mathrm{rad/s},\\ \\ ", WH), (OM2, VEL), ("=\\sqrt{20}\\approx 4{,}47\\ \\mathrm{rad/s}", WH)], size=26)
col(ax, 1, [(OMB, VEL), ("\\approx 4{,}24\\ \\mathrm{rad/s},\\ \\ ", WH), (DOM, VEL), ("\\approx 0{,}472\\ \\mathrm{rad/s}", WH)], size=26)
col(ax, 2, [("@PASSAGEM: ", WH), ("\\pi/", WH), (DOM, VEL), ("\\approx 6{,}65\\ \\mathrm{s}", WH)], size=28)
col(ax, 3, [("@IDA E VOLTA: ", WH), ("2\\pi/", WH), (DOM, VEL), ("\\approx 13{,}3\\ \\mathrm{s}", WH)], size=28)
col(ax, 4, [("@≈ 4,5 IDAS E VOLTAS POR PASSAGEM", WH)], size=24)
salvar(fig, "10_B1-6_numeros.jpg")

# ─────────────── 11 B2-1 · energia de cada bloco ───────────────
fig, ax = tela("A ENERGIA DE CADA BLOCO")
tn = 4.4; f1, f2 = ens(tn)
dupla(ax, 1.0, d1=D(xs(tn)[0]), d2=D(xs(tn)[1])); barras(ax, 1.0, f1, f2)
eixos(ax, -7, -3.0, 7.0, h=0, rot="t", roty=None); ax.plot([-7, -7], [-3.0, -0.45], color=DIM, lw=1.6)
t = np.linspace(0, tn, 800); e1, e2 = ens(t); H = 2.4
ax.fill_between(-7 + t * .5, -3.0, -3.0 + H * e1, color=X1, alpha=.35, zorder=3, lw=0)
ax.fill_between(-7 + t * .5, -3.0 + H * e1, -3.0 + H * (e1 + e2), color=X2, alpha=.35, zorder=3, lw=0)
ax.plot(-7 + t * .5, -3.0 + H * np.cos(DW * t / 2) ** 2 * 0 + H, color=WH, lw=2, zorder=4)
M(ax, -6.85, -.35, [("E", WH)], size=20); M(ax, -6.2, -2.2, [("E_1", X1)], size=18); M(ax, -4.9, -1.1, [("E_2", X2)], size=18)
col(ax, 0, [("@MHS: ", WH), ("E=\\frac{1}{2}", WH), ("m", MAS), ("\\omega^2", VEL), ("(\\mathrm{amplitude})^2", X)], size=28)
col(ax, 1, [("E_1", WH), ("\\approx\\frac{1}{2}", WH), ("m", MAS), *W(OMB + "^2"), ("A_1^2", X), ("=\\frac{1}{2}", WH), ("m", MAS), *W(OMB + "^2"), ("A^2", X), *W("\\cos^2(" + DOM + "t/2)")], size=24)
col(ax, 2, [("E_2", WH), ("\\approx\\frac{1}{2}", WH), ("m", MAS), *W(OMB + "^2"), ("A_2^2", X), ("=\\frac{1}{2}", WH), ("m", MAS), *W(OMB + "^2"), ("A^2", X), *W("\\mathrm{sen}^2(" + DOM + "t/2)")], size=24)
col(ax, 3, [("E_1+E_2", WH), ("\\approx\\frac{1}{2}", WH), ("m", MAS), *W(OMB + "^2"), ("A^2", X), ("(\\cos^2+\\mathrm{sen}^2)", WH), ("=\\frac{1}{2}", WH), ("m", MAS), *W(OMB + "^2"), ("A^2", X)], size=24)
salvar(fig, "11_B2-1_energia_cada_bloco.jpg")

# ─────────────── 12 B2-2 · mola do meio ───────────────
fig, ax = tela("E A MOLA DO MEIO?")
dupla(ax, 1.0, d1=.5); barras(ax, 1.0, (0.5 * kk * AA ** 2 + 0) / Etot, 0)
moldura(ax, -4.0, 1.05, -2.45, 1.9, KM)
x = -3.5; y0k = 1.0 + 1.05; Hk = 1.15; ax.add_patch(Rectangle((x - .14, y0k), .28, Hk, fill=False, ec=KM, lw=1.5, zorder=5)); ax.add_patch(Rectangle((x - .11, y0k + .03), .22, (Hk - .06) / 9, color=WH, zorder=5))
M(ax, x + .26, y0k + Hk - .25, [("E_\\kappa", WH)], size=18)
col(ax, 0, [("E=\\frac{1}{2}", WH), ("k", KM), ("A^2", X), ("+\\frac{1}{2}", WH), (KAP, KM), ("A^2", X), ("=\\frac{1}{2}(", WH), ("k", KM), ("+", WH), (KAP, KM), (")", WH), ("A^2", X), ("=16{,}2\\ \\mathrm{mJ}", WH)], size=24)
col(ax, 1, [("\\frac{1}{2}", WH), (KAP, KM), ("(x_1", X1), ("-", WH), ("x_2)^2", X2), ("=\\frac{1}{2}", WH), (KAP, KM), ("x_1^2", X1), ("+\\frac{1}{2}", WH), (KAP, KM), ("x_2^2", X2), ("-", WH), (KAP, KM), ("x_1", X1), ("x_2", X2)], size=24)
col(ax, 2, [("E_1+E_2-", WH), (KAP, KM), ("x_1", X1), ("x_2", X2), ("=E", WH)], size=28)
col(ax, 3, [("E_i=\\frac{1}{2}", WH), ("m", MAS), ("v_i^2", VEL), ("+\\frac{1}{2}(", WH), ("k", KM), ("+", WH), (KAP, KM), (")", WH), ("x_i^2", X)], size=24)
col(ax, 4, [("\\langle", WH), ("x_1", X1), ("x_2", X2), ("\\rangle=0", WH), ("@  (QUADRATURA)", ANG)], size=28)
T(ax, -3.5, -.6, "A MOLA DO MEIO GUARDA NO MÁXIMO 1/9 DE E (NO PUXÃO)", DIM, size=14, ha="center")
salvar(fig, "12_B2-2_mola_do_meio.jpg")

# ─────────────── 13 B2-3 · ritmo da troca ───────────────
fig, ax = tela("O RITMO DA TROCA")
O = (-7, -2.6); t = np.linspace(0, 27, 1500); e1, e2 = ens(t); H = 3.6; sx = .25
eixos(ax, O[0], O[1], 7.0, h=0, rot="t", roty=None); ax.plot([O[0]] * 2, [O[1], O[1] + H + .3], color=DIM, lw=1.6)
ax.plot(O[0] + t * sx, O[1] + H * e1, color=X1, lw=2.6, zorder=4); ax.plot(O[0] + t * sx, O[1] + H * e2, color=X2, lw=2.6, zorder=4)
ax.plot([O[0], O[0] + 27 * sx], [O[1] + H] * 2, color=WH, lw=1.2, ls=(0, (4, 4)), alpha=.7)
M(ax, O[0] + .1, O[1] + H + .45, [("E", WH)], size=20)
M(ax, O[0] + TP * sx, O[1] + .3, [("E_1", X1)], size=20, ha="center"); M(ax, O[0] + 13.31 * sx, O[1] + .3, [("E_2", X2)], size=20, ha="center")
chave_h(ax, O[0], O[0] + 13.31 * sx, O[1] + H + .15, VEL, lbl_parts=[("2\\pi/", WH), (DOM, VEL)], size=20)
cartao_em(ax, 4.3, 3.35, [[("f_{bat}", VEL), ("=", WH), ("f_2", VEL), ("-", WH), ("f_1", VEL)]], escala=.85, ok=0)
col(ax, 1, [*W("\\cos^2(" + DOM + "t/2)"), ("=\\frac{1}{2}(1+", WH), *W("\\cos\\," + DOM + "t"), (")", WH)], size=26)
col(ax, 2, [("@PERÍODO DA TROCA: ", WH), ("2\\pi/", WH), (DOM, VEL)], size=26)
col(ax, 3, [("f_{troca}", VEL), ("=", WH), (DOM, VEL), ("/2\\pi=", WH), ("f_2", VEL), ("-", WH), ("f_1", VEL)], size=28)
col(ax, 4, [("@BANCADA: ", WH), ("f_2", VEL), ("-", WH), ("f_1", VEL), ("\\approx 0{,}075\\ \\mathrm{Hz}", WH)], size=24)
col(ax, 5, [("@UMA TROCA A CADA 13,3 s", WH)], size=22)
salvar(fig, "13_B2-3_ritmo_troca.jpg")

# ─────────────── 14 B3-1 · mola do meio é motor ───────────────
fig, ax = tela("A MOLA DO MEIO É UM MOTOR")
tn = 2.3; a1_, a2_ = xs(tn); v1_, v2_ = vs(tn)
c1, c2 = dupla(ax, 1.0, d1=D(a1_), d2=D(a2_))
F2 = kap * (a1_ - a2_)
seta(ax, c2, .55, 1.0 * np.sign(F2), 0, FC, lw=2.6, hw=.2, hl=.35); M(ax, c2 + 1.15 * np.sign(F2), .43, [("F_2", FC)], size=20)
seta(ax, c2, 2.3, 1.0 * np.sign(v2_), 0, VEL, lw=2.6, hw=.2, hl=.35); M(ax, c2 + 1.15 * np.sign(v2_), 2.18, [("v_2", VEL)], size=20)
T(ax, -3.5, -.6, "O MOTOR DO BLOCO 2 É O BLOCO 1", DIM, size=16, ha="center")
col(ax, 0, [("F_2", FC), ("=", WH), (KAP, KM), ("(x_1", X1), ("-", WH), ("x_2)", X2)])
col(ax, 1, [("P", POT), ("=", WH), ("F", FC), ("v", VEL)])
col(ax, 2, [("P_2", POT), ("=", WH), ("F_2", FC), ("v_2", VEL), ("=", WH), (KAP, KM), ("x_1", X1), ("v_2", VEL), ("-", WH), (KAP, KM), ("x_2", X2), ("v_2", VEL)])
col(ax, 3, [(KAP, KM), ("x_2", X2), ("v_2", VEL), ("=d/dt\\,(\\frac{1}{2}", WH), (KAP, KM), ("x_2^2", X2), (")", WH)], size=26)
col(ax, 4, [("@SÓ ENCHE E ESVAZIA A MOLA", DIM)], size=22)
col(ax, 5, [("@COM O ", WH), ("E_i", WH), ("@ DE ANTES: ", WH), ("dE_2/dt=", WH), (KAP, KM), ("x_1", X1), ("v_2", VEL), ("@  (EXATO)", TURQ)], size=24)
salvar(fig, "14_B3-1_mola_motor.jpg")

# ─────────────── 15 B3-2 · 90 graus atrás ───────────────
fig, ax = tela("NOVENTA GRAUS ATRÁS")
O = (-7, -.6); sx = 1.0 / 0.5; t = np.linspace(0, 3.0, 900)
eixos(ax, *O, 6.2, h=1.1, rot="t", roty=None)
a1 = lambda t: np.cos(WB * t) * .9
a2 = lambda t: np.sin(WB * t) * np.sin(DW * t / 2) / np.sin(DW * 3 / 2) * .6
ax.plot(O[0] + t * sx, O[1] + a1(t), color=X1, lw=2.6, zorder=4); ax.plot(O[0] + t * sx, O[1] + a2(t), color=X2, lw=2.6, zorder=4)
O2 = (-7, -2.75); eixos(ax, *O2, 6.2, h=.8, rot="t", roty=(("v_2", VEL),))
vv = lambda t: np.cos(WB * t) * np.sin(DW * t / 2) / np.sin(DW * 3 / 2) * .6
ax.plot(O2[0] + t * sx, O2[1] + vv(t), color=VEL, lw=2.6, zorder=4)
for n in range(1, 3):
    tp = n * 2 * np.pi / WB
    if tp <= 3: ax.plot([O[0] + tp * sx] * 2, [O2[1] - .8, O[1] + 1.0], color=ANG, lw=1.3, alpha=.8, zorder=3)
tp = 2 * np.pi / WB; ax.annotate("", xy=(O[0] + (tp + np.pi / 2 / WB) * sx, O[1] + 1.05), xytext=(O[0] + tp * sx, O[1] + 1.05),
                                  arrowprops=dict(arrowstyle="-|>", color=ANG, lw=1.6))
T(ax, O[0] + (tp + .2) * sx, O[1] + 1.35, "90°", ANG, size=16, ha="center")
M(ax, -6.85, .55, [("x_1", X1), ("@ , ", WH), ("x_2", X2)], size=19)
dupla(ax, 2.0, d1=.4, d2=0, s=.5, ox=-3.4, rot=False, num=False)
seta(ax, -3.4 + .5 * -2, 2.55, .45, 0, FC, lw=2, hw=.15, hl=.3); seta(ax, -3.4 + .5 * -2, 2.9, .45, 0, VEL, lw=2, hw=.15, hl=.3)
T(ax, -3.35, 3.0, "F₂ E v₂ NO MESMO SENTIDO", DIM, size=12)
col(ax, 0, [("x_1", X1), *W("\\propto\\cos\\," + OMB + "t,\\ \\ "), ("x_2", X2), *W("\\propto\\mathrm{sen}\\," + OMB + "t=\\cos(" + OMB + "t-90^\\circ)")], size=24)
col(ax, 1, [("v_2", VEL), *W("\\propto\\cos\\," + OMB + "t"), ("@: EM FASE COM x₁", WH)], size=26)
col(ax, 2, [("\\langle", WH), (KAP, KM), ("x_1", X1), ("v_2", VEL), ("\\rangle=", WH), (KAP, KM), (OMB, VEL), ("A_1", X), ("A_2", X), ("\\langle\\cos^2\\rangle", WH)], size=26)
col(ax, 3, [("=\\frac{1}{2}", WH), (KAP, KM), (OMB, VEL), ("A_1", X), ("A_2", X), ("\\ >0", WH)], size=28)
col(ax, 4, [("@FORÇA EM FASE COM A VELOCIDADE: SÓ DEPOSITA", WH)], size=22)
salvar(fig, "15_B3-2_noventa_graus.jpg")

# ─────────────── 16 B3-3 · potência média vira ───────────────
fig, ax = tela("A FASE VIRA E A ENERGIA VOLTA")
t = np.linspace(0, 13.9, 1500)
for oy, cor, fe, fx in ((1.9, X1, lambda t: AA * np.cos(DW * t / 2), lambda t: xs(t)[0]), (.6, X2, lambda t: AA * np.sin(DW * t / 2), lambda t: xs(t)[1])):
    ax.plot([-7, 0], [oy, oy], color=DIM, lw=1.2)
    ax.plot(-7 + t * .5, oy + fx(t) * .45 / .06, color=cor, lw=1.8, zorder=4)
    for sg in (1, -1): ax.plot(-7 + t * .5, oy + sg * fe(t) * .45 / .06, color=cor, lw=1.1, ls=(0, (4, 3)), zorder=4)
M(ax, -7.45, 1.8, [("x_1", X1)], size=17); M(ax, -7.45, .5, [("x_2", X2)], size=17)
O = (-7, -1.6); eixos(ax, *O, 7.0, h=1.3, rot="t", roty=(("\\langle P\\rangle", POT),))
Pm = .25 * kap * WB * AA ** 2 * np.sin(DW * t); sP = 1.1 / Pm.max()
ax.plot(O[0] + t * .5, O[1] + Pm * sP, color=POT, lw=3, zorder=4)
ax.fill_between(O[0] + t * .5, O[1], O[1] + Pm * sP, color=POT, alpha=.15, lw=0)
ax.plot([-7 + TP * .5] * 2, [O[1] - 1.3, 2.4], color=ANG, lw=1.4, ls=(0, (4, 3)))
T(ax, -7 + TP * .25, -.1, "2 ATRÁS", ANG, size=14, ha="center"); T(ax, -7 + TP * .75, -.1, "1 ATRÁS", ANG, size=14, ha="center")
T(ax, -5.2, -1.15, "DO 1 PARA O 2", POT, size=13, ha="center"); T(ax, -1.8, -2.1, "DO 2 PARA O 1", POT, size=13, ha="center")
col(ax, 0, [("A_1", X), ("A_2", X), ("=", WH), ("A^2", X), *W("\\cos(" + DOM + "t/2)\\mathrm{sen}(" + DOM + "t/2)"), ("=\\frac{1}{2}", WH), ("A^2", X), *W("\\mathrm{sen}\\," + DOM + "t")], size=24)
col(ax, 1, [("\\langle P\\rangle", POT), ("\\approx\\frac{1}{4}", WH), (KAP, KM), (OMB, VEL), ("A^2", X), *W("\\mathrm{sen}\\," + DOM + "t")], size=28)
col(ax, 2, [("@DEPOIS DA PASSAGEM, ", WH), ("A_1<0", X), ("@: AGORA O 1 ESTÁ 90° ATRÁS", ANG)], size=22)
col(ax, 3, [("\\langle P\\rangle<0", POT), ("@: A ENERGIA VOLTA", WH)], size=26)
salvar(fig, "16_B3-3_fase_vira.jpg")

# ─────────────── 17 B3-4 · as duas leituras: Δω = κ/(m ω̄) ───────────────
fig, ax = tela("MOLA MAIS FRACA, TROCA MAIS LENTA")
for i, (kp, tps) in enumerate(((0.5, "12,9 s"), (1.0, "6,65 s"), (2.0, "3,49 s"))):
    y = 1.6 - 1.75 * i; dwk = np.sqrt((kk + 2 * kp) / mm) - np.sqrt(kk / mm); tq = 3.0
    dupla(ax, y, d1=.25 * np.cos(dwk * tq / 2), d2=.25 * np.sin(dwk * tq / 2), ox=-1.2, s=.55, rot=False, num=False, kw=1.5 * (kp / 1.0) ** .5)
    barras(ax, y, np.cos(dwk * tq / 2) ** 2, np.sin(dwk * tq / 2) ** 2, ox=-1.2, s=.55, lbl=False)
    T(ax, -5.2, y + 1.35, f"κ = {str(kp).replace('.', ',')} N/m", KM, size=14, ha="center"); T(ax, -.3, y + .25, tps, VEL, size=18, ha="center")
T(ax, -3.5, -2.55, "t = 3 s NAS TRÊS", DIM, size=12, ha="center")
col(ax, 0, [("E_2", WH), ("\\approx E\\,\\mathrm{sen}^2(", WH), (DOM, VEL), ("t/2)\\ \\Rightarrow\\ dE_2/dt=\\frac{1}{2}E\\,", WH), (DOM, VEL), ("\\mathrm{sen}\\,", WH), (DOM, VEL), ("t", WH)], size=24)
col(ax, 1, [("\\frac{1}{2}E\\,", WH), (DOM, VEL), ("=\\frac{1}{4}", WH), (KAP, KM), (OMB, VEL), ("A^2", X), (",\\ E\\approx\\frac{1}{2}", WH), ("m", MAS), (OMB + "^2", VEL), ("A^2", X), ("\\Rightarrow", WH), (DOM, VEL), ("\\approx", WH), (KAP, KM), ("/(", WH), ("m", MAS), (OMB, VEL), (")", WH)], size=24)
col(ax, 2, [*W(OM2 + "^2"), ("-", WH), *W(OM1 + "^2"), ("=(", WH), ("k", KM), ("+2", WH), (KAP, KM), (")/", WH), ("m", MAS), ("-", WH), ("k", KM), ("/", WH), ("m", MAS), ("=2", WH), (KAP, KM), ("/", WH), ("m", MAS)], size=24)
col(ax, 3, [("(", WH), (OM2, VEL), ("-", WH), (OM1, VEL), (")(", WH), (OM2, VEL), ("+", WH), (OM1, VEL), (")=2", WH), (KAP, KM), ("/", WH), ("m", MAS)], size=24)
col(ax, 4, [("\\Rightarrow\\ ", WH), (DOM, VEL), ("\\cdot 2", WH), (OMB, VEL), ("=2", WH), (KAP, KM), ("/", WH), ("m", MAS)], size=24)
M(ax, COLX + .2, LIN[5] - .1, [(DOM, VEL), ("=", WH), (KAP, KM), ("/(", WH), ("m", MAS), (OMB, VEL), (")", WH)], size=30); moldura(ax, COLX, LIN[5] - .36, COLX + 3.3, LIN[5] + .4)
T(ax, COLX + 3.55, LIN[5], "EXATO", TURQ, size=14)
col(ax, 6, [(KAP, KM), ("=1{,}0:\\ ", WH), (DOM, VEL), ("=1{,}0/(0{,}50\\cdot 4{,}24)\\approx 0{,}472\\ \\mathrm{rad/s}", WH), ("@ ✓", TURQ)], size=24)
col(ax, 7, [("@ACOPLAMENTO FRACO: ", WH), (DOM, VEL), ("\\ll", WH), (OMB, VEL), ("@ (AQUI ≈ 11 %)", WH)], size=24)
salvar(fig, "17_B3-4_mola_fraca_lenta.jpg")

# ─────────────── 18 B3-5 · desafinado ───────────────
fig, ax = tela("SÓ PASSA TUDO NO MESMO RITMO")
dupla(ax, 1.4, d1=.0, d2=.5, s=.8, ox=-.6, mlbl=("m_1", "m_2")); barras(ax, 1.4, 0.0, 1.0, ox=-.6, s=.8, lbl=False)
dupla(ax, -2.0, d1=.3, d2=.3, s=.8, ox=-.6, m2=1.2, mlbl=("m_1", "m_2")); barras(ax, -2.0, .46, .54, ox=-.6, s=.8, lbl=False)
x2b = -.6 + .8 * -2; ymx = -2.0 + .84 + (.92 - .06) * .54 + .03; ax.plot([x2b - .4, x2b + .4], [ymx] * 2, color=WH, lw=1.2, ls=(0, (4, 3)))
T(ax, x2b + .55, ymx, "54 %", WH, size=16)
T(ax, -3.4, .85, "0,50 kg E 0,50 kg", WH, size=14, ha="center"); T(ax, -3.4, -2.55, "0,50 kg E 0,60 kg", WH, size=14, ha="center")
T(ax, -3.4, -3.05, "SIMULAÇÃO", DIM, size=12, ha="center")
col(ax, 0, [("@BLOCO 1, ", WH), ("m_1", MAS), ("=0{,}50\\ \\mathrm{kg}:\\ ", WH), ("<R", WH), ("(", WH), ("k", KM), ("+", WH), (KAP, KM), (")/", WH), ("m_1", MAS), ("R>", WH), ("\\approx 4{,}24\\ \\mathrm{rad/s}", WH)], size=22)
col(ax, 1, [("@BLOCO 2, ", WH), ("m_2", MAS), ("=0{,}60\\ \\mathrm{kg}:\\ ", WH), ("<R", WH), ("(", WH), ("k", KM), ("+", WH), (KAP, KM), (")/", WH), ("m_2", MAS), ("R>", WH), ("\\approx 3{,}87\\ \\mathrm{rad/s}", WH)], size=22)
col(ax, 2, [("@PASSA NO MÁXIMO ≈ 54 %  (0,55 kg: ≈ 80 %)", WH)], size=22)
col(ax, 3, [("@TROCA COMPLETA EXIGE O MESMO RITMO", ANG)], size=22)
salvar(fig, "18_B3-5_mesmo_ritmo.jpg")

# ─────────────── 19 B4-1 · pêndulos ───────────────
fig, ax = tela("PÊNDULOS ACOPLADOS")
ax.plot([-6.0, -1.0], [3.0, 3.0], color=STEEL, lw=4, zorder=3)
L = 3.0; th1 = .12; th2 = 0.0
p1 = (-5 + L * np.sin(th1), 3 - L * np.cos(th1)); p2 = (-2 + L * np.sin(th2), 3 - L * np.cos(th2))
for (px, py), xp in ((p1, -5), (p2, -2)):
    ax.plot([xp, px], [3, py], color=GEO, lw=1.8, zorder=3); ax.add_patch(Circle((px, py), .28, fc=BLOCO, ec=MAS, lw=2.2, zorder=4))
    ax.plot([xp, xp], [3, -.3], color=WH, lw=1, ls=(0, (4, 4)), alpha=.5)
q1 = (-5 + 2.4 * np.sin(th1), 3 - 2.4 * np.cos(th1)); q2 = (-2, 3 - 2.4)
mola_h(ax, q1[0] + .05, q2[0], (q1[1] + q2[1]) / 2, n=14, amp=.08, cor=KM, lw=1.5)
M(ax, -3.5, .95, [(KAP, KM)], size=20, ha="center"); M(ax, -5.55, 1.6, [("\\ell", GEO)], size=22)
seta(ax, -5, -.55, L * np.sin(th1), 0, X1, lw=2.2, hw=.18, hl=.3); M(ax, -4.4, -.67, [("x_1", X1)], size=18)
seta(ax, -6.4, 2.0, 0, -.7, ACC, lw=2.2, hw=.18, hl=.3); M(ax, -6.3, 1.2, [("g", ACC)], size=20)
col(ax, 0, [("m", MAS), ("\\ddot{x}_1", X1), ("=-(", WH), ("m", MAS), ("g", ACC), ("/", WH), ("\\ell", GEO), (")", WH), ("x_1", X1), ("-", WH), (KAP, KM), ("(x_1", X1), ("-", WH), ("x_2)", X2)], size=26)
col(ax, 1, [("k", KM), ("\\rightarrow", WH), ("m", MAS), ("g", ACC), ("/", WH), ("\\ell", GEO)], size=28)
col(ax, 2, [(OM1, VEL), ("=", WH), ("<R", WH), ("g", ACC), ("/", WH), ("\\ell", GEO), ("R>", WH), (",\\ \\ ", WH), (OM2, VEL), ("=", WH), ("<R", WH), ("g", ACC), ("/", WH), ("\\ell", GEO), ("+2", WH), (KAP, KM), ("/", WH), ("m", MAS), ("R>", WH)], size=26)
col(ax, 3, [("@MESMA TROCA, MESMO ", WH), (DOM, VEL), ("=", WH), (KAP, KM), ("/(", WH), ("m", MAS), (OMB, VEL), (")", WH)], size=26)
salvar(fig, "19_B4-1_pendulos.jpg")

# ─────────────── 20 B4-2 · som × acoplados ───────────────
fig, ax = tela("O BATIMENTO DO SOM E O DA TROCA")
ax.plot([0, 0], [-2.5, 2.9], color=GEO, lw=1, alpha=.5)
T(ax, -4, 2.9, "SOM", WH, size=20, ha="center"); T(ax, 2.0, 2.9, "ACOPLADOS", WH, size=20, ha="center")
for xx, lb in ((-5.2, "439 Hz"), (-2.8, "441 Hz")):
    diapasao(ax, xx, 1.45, h=.8)
    T(ax, xx, 1.1, lb, WH, size=14, ha="center")
t = np.linspace(0, 1.5, 3000); y = np.cos(2 * np.pi * 1 * t) * np.cos(2 * np.pi * 14 * t)
ax.plot(-7.3 + t * 4.6, -.4 + .9 * y, color=X, lw=1.6); ax.plot(-7.3 + t * 4.6, -.4 + .9 * np.abs(np.cos(2 * np.pi * t)), color=X, lw=1, ls=(0, (4, 3)))
ax.plot(-7.3 + t * 4.6, -.4 - .9 * np.abs(np.cos(2 * np.pi * t)), color=X, lw=1, ls=(0, (4, 3)))
T(ax, -4, -1.65, "UMA CURVA: A SOMA", WH, size=15, ha="center")
dupla(ax, 1.0, d1=.3, d2=0, s=.45, ox=4.0, rot=False, num=False)
tt = np.linspace(0, 27, 3000)
ax.plot(.7 + tt * .25, -.0 + .55 * np.cos(DW * tt / 2) * np.cos(WB * tt), color=X1, lw=1.6)
ax.plot(.7 + tt * .25, -1.4 + .55 * np.sin(DW * tt / 2) * np.sin(WB * tt), color=X2, lw=1.6)
M(ax, .35, -.12, [("x_1", X1)], size=18, ha="center"); M(ax, .35, -1.52, [("x_2", X2)], size=18, ha="center")
T(ax, 4, -2.3, "DUAS CURVAS EM QUADRATURA", WH, size=15, ha="center")
cartao_em(ax, 4.3, 3.35, [[("@DOIS SONS PRÓXIMOS", WH)], [("@VOLUME SOBE E DESCE", WH)]], escala=.85, ok=[0, 1])
M(ax, -4, -2.4, [("f_2", VEL), ("-", WH), ("f_1", VEL), ("=2\\ \\mathrm{Hz}", WH)], size=22, ha="center")
M(ax, 0, -3.15, [("@NOS DOIS: ", WH), ("f_2", VEL), ("-", WH), ("f_1", VEL)], size=24, ha="center")
salvar(fig, "20_B4-2_som_x_acoplados.jpg")

# ─────────────── 21 B4-3 · Wilberforce (mock 2D do Three.js) ───────────────
fig, ax = tela("O PÊNDULO DE WILBERFORCE")
T(ax, -3.6, 3.05, "MOCK 2D · NO VÍDEO É THREE.JS", DIM, size=12, ha="center")
ax.plot([-5.0, -2.2], [2.75, 2.75], color=STEEL, lw=5)
z = np.linspace(0, 1, 800); hel = -3.6 + .35 * np.sin(2 * np.pi * 16 * z)
ax.plot(hel, 2.75 - 2.4 * z, color=STEEL, lw=1.8)
ax.add_patch(Rectangle((-3.95, -.15), .7, .5, fc=BLOCO, ec=MAS, lw=2.2, zorder=4))
ax.add_patch(Ellipse((-3.6, .35), .7, .18, fc=BLOCO, ec=MAS, lw=1.5, zorder=4))
ax.plot([-4.9, -2.3], [.12, .12], color=GEO, lw=2.4, zorder=5)
for xx in (-4.9, -2.3): ax.add_patch(Circle((xx, .12), .12, fc=GEO, zorder=6))
ax.add_patch(Arc((-3.6, .12), 2.9, .7, theta1=200, theta2=340, color=ANG, lw=1.8)); seta(ax, -2.35, -.12, .05, .06, ANG, lw=1.8, hw=.15, hl=.25)
for i, (nm, cor, f) in enumerate((("SOBE E DESCE", X, .3), ("GIRA", ANG, .7))):
    x = -1.3 + 1.0 * i; ax.add_patch(Rectangle((x - .17, -2.2), .34, 2.0, fill=False, ec=cor, lw=1.6)); ax.add_patch(Rectangle((x - .14, -2.17), .28, 1.94 * f, color=WH, alpha=.9))
    T(ax, x, -2.5, nm, cor, size=11, ha="center")
col(ax, 0, [("@SOBE E DESCE ↔ GIRA", WH)], size=26)
col(ax, 1, [("@AFINADO: O MESMO RITMO NOS DOIS MOVIMENTOS", WH)], size=22)
col(ax, 2, [("@MODOS: DUAS HÉLICES, UMA PARA CADA LADO", WH)], size=22)
salvar(fig, "21_B4-3_wilberforce_mock.jpg")

# ─────────────── 22 B4-4 · amortecedor de massa sintonizada ───────────────
fig, ax = tela("ONDE A TROCA É ÚTIL")
ax.add_patch(Polygon([[-5.0, -3.3], [-3.0, -3.3], [-3.25, 2.6], [-4.75, 2.6]], closed=True, fc="#1B3340", ec=GEO, lw=1.6, zorder=3))
ax.plot([-4.0, -4.0], [2.5, 1.5], color=GEO, lw=1.5, zorder=4); ax.add_patch(Circle((-4.0, 1.3), .25, fc=BLOCO, ec=MAS, lw=2, zorder=5))
for sg in (-1, 1):
    ax.plot([-4.0 + sg * .25, -4.0 + sg * .6], [1.3, 1.3], color=HEAT, lw=2, zorder=4); ax.add_patch(Rectangle((-4.0 + sg * .6 - (0 if sg > 0 else .1), 1.2), .1, .2, color=HEAT, zorder=4))
seta(ax, -6.6, 0.3, 1.0, 0, DIM, lw=1.6, hw=.15, hl=.3); T(ax, -6.4, .65, "VENTO", DIM, size=13)
for i, (nm, cor, f) in enumerate((("PRÉDIO", GEO, .35), ("MASSA", MAS, .45), ("CALOR", HEAT, .2))):
    x = -1.9 + .9 * i; ax.add_patch(Rectangle((x - .17, -2.2), .34, 2.0, fill=False, ec=cor, lw=1.6)); ax.add_patch(Rectangle((x - .14, -2.17), .28, 1.94 * f, color=WH if i < 2 else HEAT, alpha=.9))
    T(ax, x, -2.5, nm, cor, size=11, ha="center")
T(ax, -4.0, 2.95, "MESMO RITMO DO PRÉDIO", ANG, size=14, ha="center")
col(ax, 0, [("@MASSA AFINADA NO RITMO DO PRÉDIO", WH)], size=24)
col(ax, 1, [("@O PRÉDIO PASSA A ENERGIA PARA A MASSA", WH)], size=24)
col(ax, 2, [("@A MASSA QUEIMA A ENERGIA NOS AMORTECEDORES", WH)], size=22)
salvar(fig, "22_B4-4_massa_sintonizada.jpg")

# ─────────────── 23 S1 · síntese ───────────────
fig, ax = tela("SÍNTESE")
tn = 10.0; f1, f2 = ens(tn)
dupla(ax, 1.0, d1=D(xs(tn)[0]), d2=D(xs(tn)[1])); barras(ax, 1.0, f1, f2)
env_painel(ax, -.6, X1, 13.9, lambda t: AA * np.abs(np.cos(DW * t / 2)), lambda t: xs(t)[0], lbl=(("x_1", X1),), h=.8)
env_painel(ax, -2.6, X2, 13.9, lambda t: AA * np.abs(np.sin(DW * t / 2)), lambda t: xs(t)[1], lbl=(("x_2", X2),), h=.8)
col(ax, 0, [("x_1", X1), ("=", WH), ("A", X), *W("\\cos(" + DOM + "t/2)\\cos\\," + OMB + "t")], size=26)
col(ax, 1, [("x_2", X2), ("=", WH), ("A", X), *W("\\mathrm{sen}(" + DOM + "t/2)\\mathrm{sen}\\," + OMB + "t")], size=26)
col(ax, 3, [("E_1", WH), *W("\\approx E\\cos^2(" + DOM + "t/2),\\ \\ "), ("E_2", WH), *W("\\approx E\\mathrm{sen}^2(" + DOM + "t/2)")], size=24)
M(ax, COLX + .2, LIN[5] - .12, [(DOM, VEL), ("=", WH), (OM2, VEL), ("-", WH), (OM1, VEL), ("=", WH), (KAP, KM), ("/(", WH), ("m", MAS), (OMB, VEL), (")", WH)], size=32)
moldura(ax, COLX, LIN[5] - .45, COLX + 5.6, LIN[5] + .5)
salvar(fig, "23_S1_sintese.jpg")

# ─────────────── 24 S2 · prévia ───────────────
fig, ax = tela(None)
T(ax, 0, 2.6, "PRÓXIMO VÍDEO", TURQ, size=16, ha="center")
ax.add_patch(Rectangle((-6.3, -.3), .3, 1.4, color=STEEL)); ax.add_patch(Rectangle((6.0, -.3), .3, 1.4, color=STEEL)); ax.plot([-6, 6], [-.3, -.3], color=STEEL, lw=2)
xsB = np.linspace(-4.8, 4.8, 5); dd = [0, .25, .45, .2, 0]; gl = [.15, .5, .9, .4, .1]
prev = -6.0
for i, (xb, d, g) in enumerate(zip(xsB, dd, gl)):
    mola_h(ax, prev, xb + d - .35, .05, n=8, amp=.11, cor=STEEL, lw=2)
    ax.add_patch(FancyBboxPatch((xb + d - .35, -.3), .7, .7, boxstyle="round,pad=0,rounding_size=.05", fc=BLOCO, ec=MAS, lw=2.2, zorder=4))
    ax.add_patch(FancyBboxPatch((xb + d - .42, -.37), .84, .84, boxstyle="round,pad=0,rounding_size=.08", fill=False, ec=WH, lw=4, alpha=g * .7, zorder=3))
    prev = xb + d + .35
mola_h(ax, prev, 6.0, .05, n=8, amp=.11, cor=STEEL, lw=2)
T(ax, 0, -1.5, "E SE FOSSEM TRÊS MASSAS? E CEM?", WH, size=30, ha="center")
salvar(fig, "24_S2_previa.jpg")

# ─────────────── folha de contato ───────────────
if not SO:
    fs = sorted(p for p in OUT.glob("[0-9][0-9]_*.jpg"))
    th = [Image.open(p).resize((480, 270)) for p in fs]
    cols = 4; rows = (len(th) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 480 + (cols + 1) * 8, rows * 300 + 8), (8, 18, 24))
    from PIL import ImageDraw
    dr = ImageDraw.Draw(sheet)
    for i, (im, p) in enumerate(zip(th, fs)):
        x = 8 + (i % cols) * 488; y = 8 + (i // cols) * 300
        sheet.paste(im, (x, y)); dr.text((x + 4, y + 273), p.stem, fill=(200, 220, 230))
    sheet.save(OUT / "00_folha_contato_v2.jpg", quality=90); print("ok folha")

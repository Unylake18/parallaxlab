"""Quadros-alvo v3 do EP. 11 (rodada 2 do preview) · batimento como troca de energia (yt_0083). Só as cenas que MUDAM; o resto segue os alvos v2.
Rodar:  python3 qa23t2_v3.py SAIDA [prefixos...]     1 u = 120 px, origem no centro; tudo em cruzamentos inteiros ou meios-inteiros da retícula.
Lição do preview v1: o preview seguiu fielmente os alvos v2; o defeito era DO ALVO (metade da tela vazia, miniaturas pequenas, Wilberforce sem referência)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base23 import *

TP = 6.654
D = lambda x: x * UCM * 100
OM1 = "\\omega_1"; OM2 = "\\omega_2"; OMB = "\\bar{\\omega}"; DOM = "\\Delta\\omega "; KAP = "\\kappa"
S = 1.4; OXC = 3.5 * S      # bancada grande centrada: paredes em ±4,9 u (largura 9,8 u)


def mola_forte_fraca(ax, piso, d1, d2, forte):
    pass

# ── 01a H1 · puxão, mola do meio FORTE (1,4×, centrada) ──
for nome, meio, lab, cor in (("01a_H1_forte", "forte", "MOLA DO MEIO FORTE: OS DOIS BLOCOS VIRAM UM SÓ", GEO), ("01b_H1_fraca", "fraca", "TROCA A MOLA DO MEIO POR UMA FRACA", KM)):
    fig, ax = tela(None)
    T(ax, 0, 3.55, "PARA ONDE FOI O MOVIMENTO DO PRIMEIRO BLOCO?", WH, size=26, ha="center")
    dupla(ax, -.5, d1=.5, d2=(.5 if meio == "forte" else 0.0), ox=OXC, s=S, meio=meio, rot=True)
    barras(ax, -.5, 1.0, (1.0 if meio == "forte" else 0.0), ox=OXC, s=S)
    T(ax, 0, -1.55, lab, cor, size=20, ha="center")
    T(ax, 0, -2.5, "t = 0,0 s", VEL, size=26, ha="center")
    salvar(fig, nome + ".jpg")

# ── 02 H1 · passagem (mesma escala) ──
fig, ax = tela(None)
x1, x2 = xs(TP); f1, f2 = ens(TP)
T(ax, 0, 3.55, "COMO A ENERGIA PASSA INTEIRA PARA O VIZINHO E VOLTA?", WH, size=26, ha="center")
dupla(ax, -.5, d1=D(x1), d2=D(-0.06), ox=OXC, s=S); barras(ax, -.5, f1, f2, ox=OXC, s=S)
T(ax, 0, -1.55, "MOLA DO MEIO FRACA", KM, size=20, ha="center")
T(ax, 0, -2.5, "t = 6,7 s: TUDO NO BLOCO 2", VEL, size=26, ha="center")
salvar(fig, "02_H1_passagem.jpg")

# ── 03 A1 · título, duas bancadas a 0,8× (cada uma ≈ 5,6 u) ──
fig, ax = tela("BATIMENTO COMO TROCA DE ENERGIA")
T(ax, 0, 2.6, "FÍSICA II · EP. 11", TURQ, size=18, ha="center")
T(ax, 0, 1.95, "BATIMENTO COMO TROCA DE ENERGIA", WH, size=34, ha="center")
dupla(ax, -.4, d1=.5, d2=.5, ox=-1.8, s=.8, rot=True, num=False); dupla(ax, -.4, d1=.5, d2=-.5, ox=7.4, s=.8, rot=True, num=False)
T(ax, -4.6, -1.05, "OS DOIS JUNTOS: EM FASE", WH, size=22, ha="center"); T(ax, 4.6, -1.05, "UM CONTRA O OUTRO: OPOSIÇÃO", WH, size=22, ha="center")
M(ax, -4.6, -1.95, [(OM1, VEL), ("=", WH), ("<R", WH), ("k", KM), ("/", WH), ("m", MAS), ("R>", WH), ("=4{,}00\\ \\mathrm{rad/s}", WH)], size=28, ha="center")
M(ax, 4.6, -1.95, [(OM2, VEL), ("=", WH), ("<R", WH), ("(", WH), ("k", KM), ("+2", WH), (KAP, KM), (")/", WH), ("m", MAS), ("R>", WH), ("=4{,}47\\ \\mathrm{rad/s}", WH)], size=28, ha="center")
T(ax, 0, -3.0, "NESTE VÍDEO: DOIS JEITOS DE VER A MESMA TROCA", DIM, size=20, ha="center")
salvar(fig, "03_A1_titulo_modos.jpg")

# ── 04 R1 · ensino médio: ícones grandes, cartão compacto (8 × 4 u) ──
fig, ax = tela("COMO VOCÊ VIU NO ENSINO MÉDIO")
ax.add_patch(FancyBboxPatch((-4.5, -2.0), 9.0, 5.5 - 1.0, boxstyle="round,pad=0,rounding_size=.15", fc="#0A1E28", ec=GEO, lw=1.6, zorder=6, alpha=.96))
T(ax, -4.2, 2.1, "ENSINO MÉDIO", GEO, size=14, z=7)
linhas = [("DOIS SONS DE FREQUÊNCIAS PRÓXIMAS", None), ("O VOLUME SOBE E DESCE: BATIMENTO", None), (None, [("f_{bat}", VEL), ("=", WH), ("f_2", VEL), ("-", WH), ("f_1", VEL)])]
for i, (txt, parts) in enumerate(linhas):
    y = 1.1 - 1.0 * i
    if txt: T(ax, -2.4, y, txt, WH, size=22, z=7)
    else: M(ax, -2.4, y - .12, parts, size=36, z=7)
diapasao(ax, -3.9, .75, h=.95); diapasao(ax, -3.35, .75, h=.95)
tt = np.linspace(0, 1, 300); ax.plot(-3.95 + .9 * tt, -.3 + .3 * np.cos(2 * np.pi * tt) * np.cos(40 * tt), color=X, lw=1.8, zorder=7)
selo(ax, 0, -2.75, "ENSINO SUPERIOR: QUEM BATE AQUI? E PARA ONDE VAI A ENERGIA?", TURQ, size=20)
salvar(fig, "04_R1_ensino_medio.jpg")

# ── 14 B3-1 · mola do meio é motor: bancada em cima, P₂(t) embaixo, nascendo com o cursor ──
fig, ax = tela("A MOLA DO MEIO É UM MOTOR")
tn = 2.3; a1_, a2_ = xs(tn); v1_, v2_ = vs(tn)
c1, c2 = dupla(ax, 1.0, d1=D(a1_), d2=D(a2_))
F2 = kap * (a1_ - a2_)
seta(ax, c2, .55, 1.0 * np.sign(F2), 0, FC, lw=2.6, hw=.2, hl=.35); M(ax, c2 + 1.15 * np.sign(F2), .43, [("F_2", FC)], size=20)
seta(ax, c2, 2.3, 1.0 * np.sign(v2_), 0, VEL, lw=2.6, hw=.2, hl=.35); M(ax, c2 + 1.15 * np.sign(v2_), 2.18, [("v_2", VEL)], size=20)
eixos(ax, -7, -2.0, 7.0, h=1.0, rot="t", roty=(("P_2", POT),))
t = np.linspace(0, tn, 900); (x1t, x2t), (v1t, v2t) = xs(t), vs(t); P2 = kap * (x1t - x2t) * v2t
ax.plot(-7 + t * .5, -2.0 + P2 / 0.0167 * .9, color=POT, lw=2.6, zorder=5)
ax.plot([-7 + tn * .5] * 2, [-3.0, -1.0], color=WH, lw=1, ls=(0, (2, 3)), alpha=.7)
T(ax, -3.5, -3.45, "P₂ = F₂ v₂: POSITIVA = O BLOCO 1 ENTREGA ENERGIA AO BLOCO 2", DIM, size=14, ha="center")
col(ax, 0, [("F_2", FC), ("=", WH), (KAP, KM), ("(x_1", X1), ("-", WH), ("x_2)", X2)])
col(ax, 1, [("P", POT), ("=", WH), ("F", FC), ("v", VEL)])
col(ax, 2, [("P_2", POT), ("=", WH), ("F_2", FC), ("v_2", VEL), ("=", WH), (KAP, KM), ("x_1", X1), ("v_2", VEL), ("-", WH), (KAP, KM), ("x_2", X2), ("v_2", VEL)])
col(ax, 3, [(KAP, KM), ("x_2", X2), ("v_2", VEL), ("=d/dt\\,(\\frac{1}{2}", WH), (KAP, KM), ("x_2^2", X2), (")", WH)], size=26)
col(ax, 4, [("@SÓ ENCHE E ESVAZIA A MOLA", DIM)], size=22)
col(ax, 5, [("@COM O ", WH), ("E_i", WH), ("@ DE ANTES: ", WH), ("dE_2/dt=", WH), (KAP, KM), ("x_1", X1), ("v_2", VEL), ("@  (EXATO)", TURQ)], size=24)
salvar(fig, "14_B3-1_mola_motor.jpg")

# ── 17 B3-4 · palco da esquerda DESDE O 1º GATILHO: bancada + barras + E₂(t) com a tangente; as três molas entram em "Três molas do meio" ──
fig, ax = tela("MOLA MAIS FRACA, TROCA MAIS LENTA")
tn = 3.0; c1, c2 = dupla(ax, 1.0, d1=D(xs(tn)[0]), d2=D(xs(tn)[1])); barras(ax, 1.0, *ens(tn))
eixos(ax, -7, -3.2, 7.0, h=0, rot="t", roty=None); ax.plot([-7, -7], [-3.2, -.2], color=DIM, lw=1.6)
t = np.linspace(0, 13.3, 900); ax.plot(-7 + t * .5, -3.2 + 3.0 * np.sin(DW * t / 2) ** 2, color=X2, lw=2.8, zorder=5)
M(ax, -6.85, -.15, [("E_2", X2)], size=20)
t0 = 3.0; y0_ = -3.2 + 3.0 * np.sin(DW * t0 / 2) ** 2; sl = 3.0 * np.sin(DW * t0 / 2) * np.cos(DW * t0 / 2) * DW   # dE2/dt em u/s
ax.plot([-7 + (t0 - 1.6) * .5, -7 + (t0 + 1.6) * .5], [y0_ - sl * 1.6, y0_ + sl * 1.6], color=ANG, lw=2.2, zorder=6)
T(ax, -3.2, -3.65, "TANGENTE = dE₂/dt (A POTÊNCIA)", ANG, size=14, ha="center")
col(ax, 0, [("E_2", WH), ("\\approx E\\,\\mathrm{sen}^2(", WH), (DOM, VEL), ("t/2)\\ \\Rightarrow\\ dE_2/dt=\\frac{1}{2}E\\,", WH), (DOM, VEL), ("\\mathrm{sen}\\,", WH), (DOM, VEL), ("t", WH)], size=24)
col(ax, 1, [("\\frac{1}{2}E\\,", WH), (DOM, VEL), ("=\\frac{1}{4}", WH), (KAP, KM), (OMB, VEL), ("A^2", X), (",\\ E\\approx\\frac{1}{2}", WH), ("m", MAS), (OMB + "^2", VEL), ("A^2", X), ("\\Rightarrow", WH), (DOM, VEL), ("\\approx", WH), (KAP, KM), ("/(", WH), ("m", MAS), (OMB, VEL), (")", WH)], size=24)
col(ax, 2, [*W(OM2 + "^2"), ("-", WH), *W(OM1 + "^2"), ("=(", WH), ("k", KM), ("+2", WH), (KAP, KM), (")/", WH), ("m", MAS), ("-", WH), ("k", KM), ("/", WH), ("m", MAS), ("=2", WH), (KAP, KM), ("/", WH), ("m", MAS)], size=24)
col(ax, 3, [("(", WH), (OM2, VEL), ("-", WH), (OM1, VEL), (")(", WH), (OM2, VEL), ("+", WH), (OM1, VEL), (")=2", WH), (KAP, KM), ("/", WH), ("m", MAS)], size=24)
col(ax, 4, [("\\Rightarrow\\ ", WH), (DOM, VEL), ("\\cdot 2", WH), (OMB, VEL), ("=2", WH), (KAP, KM), ("/", WH), ("m", MAS)], size=24)
M(ax, COLX + .2, LIN[5] - .1, [(DOM, VEL), ("=", WH), (KAP, KM), ("/(", WH), ("m", MAS), (OMB, VEL), (")", WH)], size=30); moldura(ax, COLX, LIN[5] - .36, COLX + 3.3, LIN[5] + .4)
T(ax, COLX + 3.55, LIN[5], "EXATO", TURQ, size=14)
col(ax, 6, [(KAP, KM), ("=1{,}0:\\ ", WH), (DOM, VEL), ("=1{,}0/(0{,}50\\cdot 4{,}24)\\approx 0{,}472\\ \\mathrm{rad/s}", WH), ("@ ✓", TURQ)], size=24)
salvar(fig, "17_B3-4_mola_fraca_lenta.jpg")

# ── 19 B4-1 · pêndulos 1,5× (suporte em y = 3, ℓ = 4 u; bolas em x = −5 e −2) ──
fig, ax = tela("PÊNDULOS ACOPLADOS")
ax.plot([-6.5, -.5], [3.0, 3.0], color=STEEL, lw=5, zorder=3)
L = 4.0; th1 = .14; th2 = 0.0
p1 = (-5 + L * np.sin(th1), 3 - L * np.cos(th1)); p2 = (-2 + L * np.sin(th2), 3 - L * np.cos(th2))
for (px, py), xp in ((p1, -5), (p2, -2)):
    ax.plot([xp, px], [3, py], color=GEO, lw=2.2, zorder=3); ax.add_patch(Circle((px, py), .36, fc=BLOCO, ec=MAS, lw=2.6, zorder=4))
    ax.plot([xp, xp], [3, -1.4], color=WH, lw=1, ls=(0, (4, 4)), alpha=.5)
q1 = (-5 + 3.0 * np.sin(th1), 3 - 3.0 * np.cos(th1)); q2 = (-2, 0.0)
mola_h(ax, q1[0] + .05, q2[0], (q1[1] + q2[1]) / 2, n=14, amp=.1, cor=KM, lw=1.8)
M(ax, -3.5, .55, [(KAP, KM)], size=24, ha="center"); M(ax, -5.45, 1.5, [("\\ell", GEO)], size=26)
seta(ax, -5, -1.6, L * np.sin(th1), 0, X1, lw=2.4, hw=.2, hl=.32); M(ax, -4.3, -1.72, [("x_1", X1)], size=20)
seta(ax, -6.9, 2.5, 0, -1.0, ACC, lw=2.4, hw=.2, hl=.32); M(ax, -6.75, 1.5, [("g", ACC)], size=22)
col(ax, 0, [("m", MAS), ("\\ddot{x}_1", X1), ("=-(", WH), ("m", MAS), ("g", ACC), ("/", WH), ("\\ell", GEO), (")", WH), ("x_1", X1), ("-", WH), (KAP, KM), ("(x_1", X1), ("-", WH), ("x_2)", X2)], size=26)
col(ax, 1, [("k", KM), ("\\rightarrow", WH), ("m", MAS), ("g", ACC), ("/", WH), ("\\ell", GEO)], size=28)
col(ax, 2, [(OM1, VEL), ("=", WH), ("<R", WH), ("g", ACC), ("/", WH), ("\\ell", GEO), ("R>", WH), (",\\ \\ ", WH), (OM2, VEL), ("=", WH), ("<R", WH), ("g", ACC), ("/", WH), ("\\ell", GEO), ("+2", WH), (KAP, KM), ("/", WH), ("m", MAS), ("R>", WH)], size=26)
col(ax, 3, [("@MESMA TROCA, MESMO ", WH), (DOM, VEL), ("=", WH), (KAP, KM), ("/(", WH), ("m", MAS), (OMB, VEL), (")", WH)], size=26)
salvar(fig, "19_B4-1_pendulos.jpg")

# ── 21 B4-3 · Wilberforce (mock 2D do Three.js): ortográfica, tudo em cruzamentos inteiros, piso em y = −3 com marcas de 1 u, barras junto do objeto ──
def helice(ax, cx, ytop, ybot, r=.45, voltas=6, z=3):
    th = np.linspace(0, 2 * np.pi * voltas, 1200); y = ytop + (ybot - ytop) * th / th.max(); xx = cx + r * np.sin(th); fr = np.cos(th) > 0
    for m, a in ((~fr, .35), (fr, 1.0)):
        seg = np.where(m, y, np.nan); ax.plot(np.where(m, xx, np.nan), seg, color=STEEL, lw=2.4, alpha=a, zorder=z, solid_capstyle="round")

def massa(ax, cx, yc, ang=0.0, fase=True):
    ax.add_patch(Rectangle((cx - 1.0, yc - .25), 2.0, .5, fc=BLOCO, ec=MAS, lw=2.4, zorder=4))
    ax.add_patch(Ellipse((cx, yc + .25), 2.0, .5, fc=BLOCO, ec=MAS, lw=2.0, zorder=5))
    ax.add_patch(Ellipse((cx, yc + .25), 2.0, .5, fill=False, ec=MAS, lw=1.0, zorder=5, alpha=.6))
    c, s = np.cos(ang), np.sin(ang)
    ax.plot([cx - 2.0 * c, cx + 2.0 * c], [yc + .25 - .5 * s, yc + .25 + .5 * s], color=GEO, lw=3.0, zorder=6)
    ax.add_patch(Circle((cx + 2.0 * c, yc + .25 + .5 * s), .14, fc=ANG, ec=ANG, zorder=7))      # a ponta com marca de cor = a referência do giro
    ax.add_patch(Circle((cx - 2.0 * c, yc + .25 - .5 * s), .14, fc=GEO, ec=GEO, zorder=7))

for nome, ang, yc, lab in (("21a_B4-3_wilberforce_repouso", 0.0, 0.0, "EQUILÍBRIO: NA MARCA 0° E NA ALTURA 0"), ("21b_B4-3_wilberforce_gira", 2.2, -1.0, "DESCEU 1 u E GIROU 126°")):
    fig, ax = tela("O PÊNDULO DE WILBERFORCE")
    ax.plot([-5, -1], [3.0, 3.0], color=STEEL, lw=5, zorder=3)
    helice(ax, -3, 3.0, yc + .5)
    massa(ax, -3, yc, ang)
    ax.plot([-5.5, -.5], [-3.0, -3.0], color=DIM, lw=1.6, zorder=2)
    for xx in range(-5, 0): ax.plot([xx, xx], [-3.0, -3.12], color=DIM, lw=1.2)
    ax.plot([-3, -3], [-3.0, 3.0], color=WH, lw=1, ls=(0, (4, 4)), alpha=.45, zorder=2)                   # eixo do giro
    ax.plot([-1.0, -.4], [.25, .25], color=ANG, lw=1.4, ls=(0, (3, 3)), alpha=.8, zorder=2); T(ax, -.3, .25, "0°", ANG, size=14)  # referência fixa do ângulo
    ax.add_patch(Arc((-3, yc + .25), 4.4, 1.1, theta1=0, theta2=np.degrees(ang) if ang else 30, color=ANG, lw=2.0, zorder=7))
    for i, (nm, cor, f) in enumerate((("SOBE E DESCE", X, .25 if ang == 0 else .6), ("GIRA", ANG, .0 if ang == 0 else .7))):
        x = -7.0 + .9 * i; ax.add_patch(Rectangle((x - .2, -2.0), .4, 3.0, fill=False, ec=cor, lw=1.8)); ax.add_patch(Rectangle((x - .16, -1.96), .32, 2.92 * f, color=WH, alpha=.9))
        T(ax, x, -2.4, nm, cor, size=13, ha="center")
    T(ax, -3.0, -3.55, lab, WH, size=18, ha="center")
    col(ax, 0, [("@SOBE E DESCE ↔ GIRA", WH)], size=28)
    col(ax, 1, [("@AFINADO: O MESMO RITMO NOS DOIS MOVIMENTOS", WH)], size=22)
    col(ax, 2, [("@A ENERGIA VAI E VOLTA ENTRE OS DOIS", WH)], size=22)
    salvar(fig, nome + ".jpg")

# ── 21c · os dois modos puros lado a lado (hélices reais) ──
fig, ax = tela("O PÊNDULO DE WILBERFORCE")
for cx, yc, ang, tt in ((-5.0, -1.0, 0.0, "MODO 1: SÓ SOBE E DESCE"), (1.0, 0.0, 1.4, "MODO 2: SÓ GIRA")):
    ax.plot([cx - 2, cx + 2], [3.0, 3.0], color=STEEL, lw=5, zorder=3); helice(ax, cx, 3.0, yc + .5); massa(ax, cx, yc, ang)
    T(ax, cx, -2.4, tt, WH, size=20, ha="center")
seta(ax, -3.0, 0.5, 0, -1.0, FC, lw=2.4, hw=.2, hl=.32)
ax.add_patch(Arc((1.0, .25), 4.4, 1.1, theta1=0, theta2=80, color=ANG, lw=2.2, zorder=7))
T(ax, -2.0, -3.3, "OS DOIS MODOS TÊM FREQUÊNCIAS QUASE IGUAIS: DAÍ A TROCA", DIM, size=17, ha="center")
salvar(fig, "21c_B4-3_wilberforce_modos.jpg")

# ── folha de contato ──
if not SO:
    import glob
    fs = sorted(glob.glob(str(OUT / "[0-9]*.jpg"))); ims = [Image.open(f).convert("RGB").resize((640, 360)) for f in fs]
    cols = 3; rows = (len(ims) + cols - 1) // cols; sh = Image.new("RGB", (640 * cols, 360 * rows))
    for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 640, (i // cols) * 360))
    sh.save(OUT / "00_folha_contato_v3.jpg", quality=88)

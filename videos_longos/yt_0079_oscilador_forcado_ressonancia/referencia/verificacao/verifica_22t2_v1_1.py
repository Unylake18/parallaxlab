# Itens novos da v1.1 (refino): ω_pico = √(ω₀² − 2γ²), B3-5 com b = 0,7√(km), unidades, layout 1 u = 12 cm
import sympy as sp, numpy as np
ok = []
def chk(n, c): ok.append(bool(c)); print(n, "OK" if c else "FALHOU")
k, m, b, w = sp.symbols('k m b omega', positive=True)
w0 = sp.sqrt(k/m); g = b/(2*m)
chk("37 ω_pico: k/m − b²/2m² = ω₀² − 2γ²", sp.simplify(k/m - b**2/(2*m**2) - (w0**2 - 2*g**2)) == 0)
G = (k - m*w**2)**2 + b**2*w**2
chk("38 dg/dω = 2(k − mω²)(−2mω) + 2b²ω", sp.expand(sp.diff(G, w) - (2*(k - m*w**2)*(-2*m*w) + 2*b**2*w)) == 0)
# 39 B3-5 com b = 0,7√(km)
z = 0.35; r = np.linspace(0.6, 1.3, 70001)
A = 1/np.sqrt((1 - r**2)**2 + (2*z*r)**2); V = r*A
rp = r[A.argmax()]; rv = r[V.argmax()]
print(f"   r_pico = {rp:.4f}  A_max/D = {A.max():.4f}  A(ω0)/D = {1/(2*z):.4f}  A(0,6)/D = {A[0]:.4f}  A(1,2)/D = {A[np.searchsorted(r,1.2)]:.4f}  A(1,3)/D = {A[-1]:.4f}  pico de ωA em r = {rv:.4f}")
chk("39 b = 0,7√(km): pico de A em 0,869 ω₀ e de ωA em ω₀", abs(rp - np.sqrt(1 - 2*z**2)) < 1e-3 and abs(rv - 1) < 1e-3)
# 40 bancada: 6,299 × 6,325 e menos de meio por cento
W0 = np.sqrt(20/0.5); Wp = np.sqrt(40 - 0.40**2/(2*0.25))
print(f"   ω0 = {W0:.4f}  ω_pico = {Wp:.4f}  diferença relativa = {100*(W0-Wp)/W0:.3f} %")
chk("40 diferença relativa < 0,5 %", (W0 - Wp)/W0 < 0.005)
# 41 unidades das linhas da tela
chk("41 F0/2mω0 = 0,063 m/s e F0/bω0 = 0,158 m", abs(0.40/(2*0.5*W0) - 0.0632) < 5e-4 and abs(0.40/(0.40*W0) - 0.158) < 5e-4)
# 42 layout da bancada 1 u = 12 cm (pico 15,8 cm = 1,32 u; D = 0,17 u)
u = 0.12; Ap = 0.158/u; Dd = 0.02/u
sup_dir = -7.4 + Dd            # face direita do suporte no ponto mais à direita
bl_c, bl_w = -5.0, 0.8          # bloco
cil = (-3.0, 0.0); pist0 = -1.5
mola_min = (bl_c - bl_w/2 - Ap) - sup_dir
folga_cil = cil[0] - (bl_c + bl_w/2 + Ap)
pist = (pist0 - Ap, pist0 + Ap)
print(f"   pico {Ap:.2f} u, D {Dd:.2f} u, mola mínima {mola_min:.2f} u, folga bloco–cilindro {folga_cil:.2f} u, pistão {pist[0]:.2f}..{pist[1]:.2f} no cilindro {cil}")
chk("42 bancada 12 cm/u: sem colisão (mola ≥ 0,5 u, folgas ≥ 0,1 u) e tudo em x ≤ 0", mola_min >= 0.5 and folga_cil >= 0.25 and pist[0] - cil[0] >= 0.1 and cil[1] - pist[1] >= 0.1 and cil[1] <= 0.0)
# 43 a v1 (1 u = 4 cm) colidia
chk("43 v1 colidia: 15,8 cm = 3,95 u > folga de 3 u até o suporte", 0.158/0.04 > 3.0)
# 44 B5-1: desbalanceamento, resposta → patamar (r² fator) e não zero
rr = np.array([5.0, 10.0, 50.0]); R = rr**2/np.sqrt((1-rr**2)**2 + (0.2*rr)**2)
chk("44 massa girando: A → (m_r/M) r constante para ω ≫ ω₀", np.all(np.abs(R - 1) < 0.05))
print(f"{sum(ok)}/{len(ok)} OK")

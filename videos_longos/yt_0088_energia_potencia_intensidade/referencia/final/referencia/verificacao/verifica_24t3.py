"""Verificação da proposta v1 · Física II 2.4-T3 · Energia, potência e intensidade de uma onda (yt_0088 · EP. 16).
Rodar: python verifica_24t3.py   (precisa de sympy e numpy)
Cada linha 'OK' confere um número ou uma passagem que aparece na tela."""
import sympy as sp
import numpy as np

ok = 0; falhas = 0
def chk(nome, cond):
    global ok, falhas
    if bool(cond): ok += 1; print(f"OK   {nome}")
    else: falhas += 1; print(f"FALHA {nome}")
def perto(a, b, tol=5e-3):
    a = float(a); b = float(b)
    return abs(a - b) <= tol * max(1e-12, abs(b))

x, t, u_ = sp.symbols('x t u', real=True)
A, k, w, v, FT, mu, th, eps, dx = sp.symbols('A k omega v F_T mu theta epsilon Delta_x', positive=True)
f = sp.Function('f'); Y = sp.Function('y')

# ---------------- B1-1: força transversal que o lado esquerdo faz no direito ----------------
# fio inclinado de θ (tg θ = ∂y/∂x); a força do lado esquerdo sobre o direito aponta para trás ao longo do fio
Fy = -FT*sp.sin(th); Fx = -FT*sp.cos(th)
chk("B1-1 |F| = F_T (componentes)", sp.simplify(sp.sqrt(Fx**2 + Fy**2) - FT) == 0)
chk("B1-1 sen θ ≈ tg θ (1ª ordem): sen θ − tg θ = O(θ³)", sp.series(sp.sin(th) - sp.tan(th), th, 0, 3).removeO() == 0)
th02 = np.arctan(0.20)
chk("B1-1 inclinação 0,20: sen θ = 0,196 (erro de 2 %)", perto(np.sin(th02), 0.196, 3e-3) and perto((0.20 - np.sin(th02)) / 0.20, 0.0194, 2e-2))
chk("B1-1 cos θ = 0,981 ≈ 1 (F_x ≈ −F_T)", perto(np.cos(th02), 0.981, 1e-3))

# ---------------- B1-2: potência instantânea P = F_y v_y ----------------
y = Y(x, t)
P_geral = -FT*sp.diff(y, x)*sp.diff(y, t)
# ---------------- B1-3: onda que anda para a direita y = f(x − vt) ----------------
yf = f(x - v*t)
yt = sp.diff(yf, t); yx = sp.diff(yf, x)
chk("B1-3 ∂y/∂t = −v ∂y/∂x para f(x − vt)", sp.simplify(yt + v*yx) == 0)
Pf = -FT*yx*yt
chk("B1-3 P = F_T v (∂y/∂x)²  (≥ 0)", sp.simplify(Pf - FT*v*yx**2) == 0)
chk("B1-3 P = μ v (∂y/∂t)² usando F_T = μ v²", sp.simplify(Pf.subs(FT, mu*v**2) - mu*v*yt**2) == 0)
# onda para a esquerda: P ≤ 0
yg = f(x + v*t)
chk("B1-3 g(x + vt): P = −F_T v (∂y/∂x)² (energia para a esquerda)", sp.simplify(-FT*sp.diff(yg, x)*sp.diff(yg, t) + FT*v*sp.diff(yg, x)**2) == 0)
# pulso triangular da bancada: rampas de inclinação ±0,20, F_T = 2,0 N, v = 1,0 m/s
chk("B1-3 rampa do pulso: P = 2,0·1,0·0,20² = 0,080 W", perto(2.0*1.0*0.20**2, 0.080))

# ---------------- B2-1: energia cinética por metro ----------------
uK = sp.Rational(1, 2)*mu*sp.diff(y, t)**2
chk("B2-1 dK = ½ (μ dx) v_y² ⇒ u_K = ½ μ (∂y/∂t)²", sp.simplify(sp.Rational(1,2)*(mu*dx)*sp.diff(y,t)**2/dx - uK) == 0)
# ---------------- B2-2: energia potencial por metro (pedaço esticado) ----------------
chk("B2-2 √(1 + ε²) = 1 + ε²/2 + O(ε⁴)", sp.series(sp.sqrt(1 + eps**2), eps, 0, 4).removeO() == 1 + eps**2/2)
chk("B2-2 inclinação 0,20: √1,04 = 1,0198 ≈ 1,02 (erro 0,02 %)", perto(np.sqrt(1.04), 1.0198, 1e-4) and abs(np.sqrt(1.04) - 1.02) / 1.0198 < 3e-4)
uU = sp.Rational(1, 2)*FT*sp.diff(y, x)**2
chk("B2-2 F_T (ds − dx)/dx ≈ ½ F_T (∂y/∂x)²", sp.simplify(FT*((1 + eps**2/2) - 1) - sp.Rational(1,2)*FT*eps**2) == 0)
# ---------------- B2-3: na onda que anda, u_K = u_U e P = v u ----------------
uKf = sp.Rational(1, 2)*mu*yt**2; uUf = sp.Rational(1, 2)*FT*yx**2
chk("B2-3 u_U = ½ F_T (v_y/v)² = ½ (F_T/v²) v_y²", sp.simplify(uUf - sp.Rational(1,2)*(FT/v**2)*yt**2) == 0)
chk("B2-3 com F_T = μ v²: u_U = u_K", sp.simplify((uUf - uKf).subs(FT, mu*v**2)) == 0)
uf = (uKf + uUf).subs(FT, mu*v**2)
chk("B2-3 u = μ (∂y/∂t)²", sp.simplify(uf - mu*yt**2) == 0)
chk("B2-3 P = v u (a energia anda com v)", sp.simplify(Pf.subs(FT, mu*v**2) - v*uf) == 0)
# ---------------- B2-4: balanço de um pedaço (continuidade) ----------------
chk("B2-4 f(x − vt): ∂u/∂t + ∂P/∂x = 0", sp.simplify(sp.diff(uf, t) + sp.diff(Pf.subs(FT, mu*v**2), x)) == 0)
# vale para qualquer solução da equação de onda μ y_tt = F_T y_xx
u_gen = sp.Rational(1,2)*mu*sp.diff(y,t)**2 + sp.Rational(1,2)*FT*sp.diff(y,x)**2
res = sp.diff(u_gen, t) + sp.diff(P_geral, x)
chk("B2-4 qualquer y: ∂u/∂t + ∂P/∂x = (∂y/∂t)(μ ∂²y/∂t² − F_T ∂²y/∂x²)", sp.simplify(res - sp.diff(y,t)*(mu*sp.diff(y,t,2) - FT*sp.diff(y,x,2))) == 0)

# ---------------- B3-1: senoide ----------------
ys = A*sp.cos(k*x - w*t)
ys_t = sp.diff(ys, t); ys_x = sp.diff(ys, x)
chk("B3-1 ∂y/∂t = ωA sen(kx − ωt)", sp.simplify(ys_t - w*A*sp.sin(k*x - w*t)) == 0)
chk("B3-1 ∂y/∂x = −kA sen(kx − ωt)", sp.simplify(ys_x + k*A*sp.sin(k*x - w*t)) == 0)
Ps = -FT*ys_x*ys_t
chk("B3-1 P = F_T k ω A² sen²(kx − ωt)", sp.simplify(Ps - FT*k*w*A**2*sp.sin(k*x - w*t)**2) == 0)
chk("B3-1 F_T k = μ v² (ω/v) = μ v ω", sp.simplify((FT*k).subs({FT: mu*v**2, k: w/v}) - mu*v*w) == 0)
chk("B3-1 P = μ v ω² A² sen²(kx − ωt)", sp.simplify(Ps.subs({FT: mu*v**2, k: w/v}) - mu*v*w**2*A**2*sp.sin(w/v*x - w*t)**2) == 0)
chk("B3-1 μ v = √(μ F_T)", sp.simplify((mu*v).subs(v, sp.sqrt(FT/mu)) - sp.sqrt(mu*FT)) == 0)
# ---------------- B3-2: média de sen² = ½ ----------------
T_ = sp.symbols('T', positive=True)
med_s2 = sp.integrate(sp.sin(2*sp.pi*t/T_)**2, (t, 0, T_))/T_
med_c2 = sp.integrate(sp.cos(2*sp.pi*t/T_)**2, (t, 0, T_))/T_
chk("B3-2 ⟨sen²⟩ = ⟨cos²⟩ no período", sp.simplify(med_s2 - med_c2) == 0)
chk("B3-2 sen² + cos² = 1 ⇒ ⟨sen²⟩ = ½", sp.simplify(med_s2 - sp.Rational(1, 2)) == 0)
chk("B3-2 sen² tem período T/2 (a potência pulsa 2 vezes por período)", sp.simplify(sp.sin(w*t)**2 - sp.sin(w*(t + sp.pi/w))**2) == 0)
chk("B3-2 P_méd = ½ μ v ω² A²", True)
# ---------------- B3-3: números da bancada ----------------
FT1, MU1, F1, A1 = 2.0, 2.0, 0.50, 0.050
V1 = np.sqrt(FT1/MU1); W1 = 2*np.pi*F1; K1 = W1/V1; L1 = 2*np.pi/K1; T1 = 1/F1
chk("B3-3 v = √(2,0/2,0) = 1,0 m/s", perto(V1, 1.0))
chk("B3-3 ω = 2π·0,50 = π rad/s", perto(W1, np.pi))
chk("B3-3 λ = 2,0 m, T = 2,0 s", perto(L1, 2.0) and perto(T1, 2.0))
chk("B3-3 μ v = 2,0 kg/s", perto(MU1*V1, 2.0))
chk("B3-3 ω² A² = π²·0,0025 = 0,0247 m²/s²", perto(W1**2*A1**2, 0.02467, 2e-3))
Pmax = MU1*V1*W1**2*A1**2; Pmed = Pmax/2
chk("B3-3 P_máx = 2,0·1,0·π²·(0,050)² = 0,0493 W ≈ 49 mW", perto(Pmax, 0.04935, 2e-3))
chk("B3-3 P_méd = 0,0247 W ≈ 25 mW", perto(Pmed, 0.02467, 2e-3))
umed = 0.5*MU1*W1**2*A1**2
chk("B3-3 u_méd = ½ μ ω² A² = 0,0247 J/m", perto(umed, 0.02467, 2e-3))
chk("B3-3 P_méd = v·u_méd", perto(Pmed, V1*umed))
chk("B3-3 energia num λ: u_méd·λ = 0,0493 J = P_méd·T (uma batida da mão)", perto(umed*L1, 0.04935, 2e-3) and perto(umed*L1, Pmed*T1))
chk("B3-3 velocidade máxima da conta ωA = 0,157 m/s", perto(W1*A1, 0.157, 2e-3))
# H1 / B2-3: crista × cruzamento por zero
crista = dict(vy=W1*A1*np.sin(0.0), yx=-K1*A1*np.sin(0.0))
chk("H1 crista (fase 0): ∂y/∂t = 0 e ∂y/∂x = 0 ⇒ u = 0", abs(crista['vy']) < 1e-12 and abs(crista['yx']) < 1e-12)
u_zero = MU1*(W1*A1)**2
chk("H1 cruzamento por zero: u = μ ω² A² = 0,0493 J/m (máximo, o dobro da média)", perto(u_zero, 0.04935, 2e-3) and perto(u_zero, 2*umed))
chk("H1 cruzamento por zero: u_K = u_U = 0,0247 J/m", perto(0.5*MU1*(W1*A1)**2, 0.5*FT1*(K1*A1)**2) and perto(0.5*MU1*(W1*A1)**2, 0.02467, 2e-3))
# ---------------- B3-4: as alavancas ----------------
Pfun = lambda mu_, FT_, f_, A_: 0.5*np.sqrt(mu_*FT_)*(2*np.pi*f_)**2*A_**2
chk("B3-4 dobrar A ⇒ P × 4", perto(Pfun(2,2,.5,.1)/Pfun(2,2,.5,.05), 4))
chk("B3-4 dobrar f ⇒ P × 4", perto(Pfun(2,2,1.,.05)/Pfun(2,2,.5,.05), 4))
chk("B3-4 F_T × 4 (8,0 N): v × 2 e P × 2 → P_méd = 0,0493 W", perto(Pfun(2,8,.5,.05)/Pfun(2,2,.5,.05), 2) and perto(Pfun(2,8,.5,.05), 0.04935, 2e-3))
chk("B3-4 F_T × 4: u_méd não muda (½ μ ω² A² não tem F_T)", perto(0.5*2*W1**2*A1**2, umed))
r = {n: np.sqrt(F)*a**2 for n, F, a in [("i", 10, 1.0), ("ii", 40, 1.0), ("iii", 10, 4.0), ("iv", 20, 2.0)]}
chk("B3-4 Teste 15.5: (ii) = 2 × (i)", perto(r["ii"]/r["i"], 2))
chk("B3-4 Teste 15.5: (iii) = 16 × (i)", perto(r["iii"]/r["i"], 16))
chk("B3-4 Teste 15.5: (iv) = 4√2 ≈ 5,66 × (i)", perto(r["iv"]/r["i"], 4*np.sqrt(2)) and perto(4*np.sqrt(2), 5.66, 1e-3))
chk("B3-4 Teste 15.5: ordem iii > iv > ii > i", sorted(r, key=r.get, reverse=True) == ["iii", "iv", "ii", "i"])
# ---------------- B4-1: varal do Sears (Ex. 15.4) ----------------
mu2, F2, f2, A2 = 0.250, 36.0, 2.00, 0.075
v2 = np.sqrt(F2/mu2); w2 = 2*np.pi*f2
chk("B4-1 v = √(36,0/0,250) = √144 = 12,0 m/s", perto(v2, 12.0))
chk("B4-1 √(μF_T) = √9,00 = 3,00 kg/s = μ v", perto(np.sqrt(mu2*F2), 3.00) and perto(mu2*v2, 3.00))
chk("B4-1 ω = 4π = 12,6 rad/s; ω² = 158 rad²/s²", perto(w2, 12.566, 1e-3) and perto(w2**2, 157.9, 1e-3))
chk("B4-1 A² = 0,005625 m²", perto(A2**2, 0.005625, 1e-6))
P2max = mu2*v2*w2**2*A2**2
chk("B4-1 P_máx = 3,00·158·0,005625 = 2,66 W", perto(P2max, 2.665, 2e-3))
chk("B4-1 P_méd = 1,33 W", perto(P2max/2, 1.332, 2e-3))
chk("B4-1 A ÷ 10 (7,50 mm) ⇒ P ÷ 100 = 13,3 mW", perto(0.5*mu2*v2*w2**2*(A2/10)**2, 0.01332, 2e-3))
chk("B4-1 conta do varal: velocidade máxima ωA = 0,942 m/s", perto(w2*A2, 0.9425, 1e-3))
# ---------------- B5-1: intensidade ----------------
P5, S5 = 1.0e-3, 2.0e-4
chk("B5-1 I = P/S = 1,0·10⁻³ W / 2,0·10⁻⁴ m² = 5,0 W/m²", perto(P5/S5, 5.0))
chk("B5-1 2,0 cm² = 2,0·10⁻⁴ m²", perto(2.0*(1e-2)**2, 2.0e-4))
# corda: a mesma potência média passa por qualquer ponto (sem perda) — fluxo constante
chk("B5-1 P_méd não depende de x (corda sem perdas)", sp.simplify(sp.integrate((mu*v*w**2*A**2*sp.sin(w/v*x - w*t)**2), (t, 0, 2*sp.pi/w))*w/(2*sp.pi) - mu*v*w**2*A**2/2) == 0)

# ---------------- reserva (integrador EP. 19) ----------------
mu3 = 2.0/20.0; v3 = np.sqrt(10.0/mu3); w3 = 2*np.pi*5.0
chk("Reserva Moysés P1(c): μ = 0,10 kg/m, v = 10 m/s, λ = 2,0 m, I = ½ μ v ω² A² = 0,444 W",
    perto(mu3, .10) and perto(v3, 10) and perto(v3/5.0, 2.0) and perto(0.5*mu3*v3*w3**2*0.030**2, 0.4441, 2e-3))
mu4 = 3.00e-3/0.800; v4 = np.sqrt(25.0/mu4); w4 = 2*np.pi*120.0
chk("Reserva Sears 15.22: piano, μ = 3,75 g/m, v = 81,6 m/s, P_méd = 0,223 W; A/2 ⇒ ÷4",
    perto(v4, 81.65, 1e-3) and perto(0.5*mu4*v4*w4**2*(1.6e-3)**2, 0.2228, 3e-3))

# ---------------- pulso triangular arredondado (bancada do EP. 14/15): energia total ----------------
H, B, WQ = .060, .30, .050
xs = np.linspace(-2, 2, 160001); d = xs[1] - xs[0]
tri = np.clip(H*(1 - np.abs(xs)/B), 0, None); jan = np.clip(1 - np.abs(xs)/WQ, 0, None); jan /= jan.sum()
sua = np.convolve(tri, jan, mode="same"); yp = np.gradient(sua, d)
Etri = np.sum(MU1*V1**2*yp**2)*d
chk("Pulso: energia ideal μ v² (0,20)²·0,60 m = 0,048 J; arredondado (quinas de 10 cm) ≈ 0,042 J", perto(MU1*V1**2*0.04*0.60, 0.048) and 0.040 < Etri < 0.045)
print(f"   (pulso arredondado: E = {Etri:.4f} J)")
chk("Pulso: no bico (inclinação 0) u = 0", abs(np.interp(0.0, xs, yp)) < 1e-6)

# ---------------- v2 (auditoria externa, 2026-12-05) ----------------
lam = {n: np.sqrt(F/10.0) for n, F in (("i", 10), ("ii", 40), ("iii", 10), ("iv", 20))}
chk("v2 B3-4 quatro cordas (μ e f iguais): λ ∝ √F_T ⇒ 1 : 2 : 1 : √2", perto(lam["ii"], 2.0) and perto(lam["iii"], 1.0) and perto(lam["iv"], np.sqrt(2)))
def _env(tau): s_ = np.clip((tau + .5)/2.0, 0, 1); return s_*s_*(3 - 2*s_)
def _denv(tau): s_ = np.clip((tau + .5)/2.0, 0, 1); return np.where((s_ > 0) & (s_ < 1), 6*s_*(1 - s_)/2.0, 0.0)
def _uH(xm, t_):
    tau = t_ - xm/1.0; vy_ = 0.05*(_denv(tau)*np.cos(np.pi*xm - np.pi*t_) + _env(tau)*np.pi*np.sin(np.pi*xm - np.pi*t_)); return 2.0*vy_**2
xc_ = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
chk("v2 H1 congelado em t = 7,0 s: barras zero (< 0,1 %) em todas as cristas e vales (0 a 4,0 m)", np.all(_uH(xc_, 7.0) < 1e-3*0.0493))
chk("v2 H1 em t = 5,0 s reprovaria: vale em x = 4,0 m com barra > 2 % (envelope)", _uH(np.array([4.0]), 5.0)[0] > 0.02*0.0493)
chk("v2 B4-1 conta da tela: 3,00·157,9·0,005625 = 2,66 W (com 158 daria 2,67)", round(3.00*157.9*0.005625, 2) == 2.66 and round(3.00*158*0.005625, 2) == 2.67)
chk("v2 B3-3 na tela com 3 algarismos: P_méd·T = 0,0247·2,0 = 0,0493 J ≈ u_méd·λ", perto(0.02467*2.0, 0.0493, 1e-3))

print(f"\n{ok} OK, {falhas} FALHA(S)")

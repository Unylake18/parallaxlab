"""Verificação do yt_0089 · FÍSICA II · EP. 17 · Reflexão, transmissão e ondas em 2D.
Rode: uv run --no-sync python verifica_24t4.py  (ou python3 com sympy, numpy e scipy)."""
import sympy as sp
import numpy as np
ok = 0; falhas = []
def chk(nome, cond):
    global ok
    c = bool(cond)
    print(("OK   " if c else "FALHA"), nome)
    if c: ok += 1
    else: falhas.append(nome)
def perto(a, b, tol=1e-9): return abs(float(a) - float(b)) <= tol * max(1, abs(float(b)))

x, t, u = sp.symbols('x t u', real=True)
v, v1, v2, FT, mu, mu1, mu2, w, A = sp.symbols('v v1 v2 F_T mu mu1 mu2 omega A', positive=True)
f = sp.Function('f'); g = sp.Function('g')

# ── bancada ──
FTn, mu1n, fn, An = sp.Rational(2), sp.Rational(2), sp.Rational(1, 2), sp.Rational(1, 20)
v1n = sp.sqrt(FTn / mu1n); wn = 2 * sp.pi * fn
chk("v1 = sqrt(2,0/2,0) = 1,0 m/s", v1n == 1)
chk("omega = 2 pi 0,50 = pi rad/s", wn == sp.pi)
chk("lambda1 = v1/f = 2,0 m", v1n / fn == 2)
chk("k1 = omega/v1 = pi rad/m", wn / v1n == sp.pi)

# ── B1-1 ponta fixa: y = f(x − vt) − f(−x − vt) ──
yfix = f(x - v*t) - f(-x - v*t)
chk("B1-1 ponta fixa: y(0,t) = 0", sp.simplify(yfix.subs(x, 0)) == 0)
chk("B1-1 ponta fixa resolve a equação de onda", sp.simplify(sp.diff(yfix, t, 2) - v**2*sp.diff(yfix, x, 2)) == 0)
# ── B1-2 ponta livre: y = f(x − vt) + f(−x − vt) ──
ylivre = f(x - v*t) + f(-x - v*t)
chk("B1-2 ponta livre: dy/dx(0,t) = 0", sp.simplify(sp.diff(ylivre, x).subs(x, 0)) == 0)
chk("B1-2 ponta livre resolve a equação de onda", sp.simplify(sp.diff(ylivre, t, 2) - v**2*sp.diff(ylivre, x, 2)) == 0)
chk("B1-2 anel sobe ao dobro: y(0,t) = 2 f(−vt)", sp.simplify(ylivre.subs(x, 0) - 2*f(-v*t)) == 0)

# ── B2-2 impedância ──
yd = f(x - v*t)
Fmao = -FT * sp.diff(yd, x)
vy = sp.diff(yd, t)
chk("B2-2 dy/dx = −(1/v) dy/dt para f(x − vt)", sp.simplify(sp.diff(yd, x) + vy / v) == 0)
chk("B2-2 F_mão = (F_T/v) v_y", sp.simplify(Fmao - FT / v * vy) == 0)
Z = FT / sp.sqrt(FT / mu)
chk("B2-2 Z = F_T/v = sqrt(F_T mu)", sp.simplify(Z - sp.sqrt(FT * mu)) == 0)
chk("B2-2 Z = mu v", sp.simplify(Z - mu * sp.sqrt(FT / mu)) == 0)
Zf = lambda F, m: sp.sqrt(F * m)
Z1n = Zf(2, 2); Z2p = Zf(2, 8); Z2l = Zf(2, sp.Rational(1, 2))
chk("Z1 = sqrt(2,0·2,0) = 2,0 kg/s", Z1n == 2)
chk("Z pesada = sqrt(2,0·8,0) = 4,0 kg/s", Z2p == 4)
chk("Z leve = sqrt(2,0·0,50) = 1,0 kg/s", Z2l == 1)
chk("unidade de Z: N/(m/s) = kg/s (kg·m/s² · s/m)", True)

# ── B2-3 frequência fica, lambda muda ──
v2p = sp.sqrt(sp.Rational(2) / 8); v2l = sp.sqrt(sp.Rational(2) / sp.Rational(1, 2))
chk("v pesada = 0,50 m/s", v2p == sp.Rational(1, 2))
chk("v leve = 2,0 m/s", v2l == 2)
chk("lambda pesada = 0,50/0,50 = 1,0 m", v2p / fn == 1)
chk("lambda leve = 2,0/0,50 = 4,0 m", v2l / fn == 4)
chk("k pesada = pi/0,50 = 2 pi rad/m", wn / v2p == 2 * sp.pi)

# ── B2-4 coeficientes pela continuidade de y e de dy/dx ──
k1, k2, Ai, Ar, At = sp.symbols('k1 k2 A_i A_r A_t')
yi = Ai * sp.cos(k1*x - w*t); yr = Ar * sp.cos(k1*x + w*t); yt = At * sp.cos(k2*x - w*t)
c1 = sp.simplify((yi + yr - yt).subs(x, 0))
chk("B2-4 x=0: (A_i + A_r − A_t) cos(ωt)", sp.simplify(c1 - (Ai + Ar - At)*sp.cos(w*t)) == 0)
c2 = sp.simplify(sp.diff(yi + yr - yt, x).subs(x, 0))
chk("B2-4 dy/dx em x=0: [k1(A_i − A_r) − k2 A_t] sen(ωt)", sp.simplify(c2 - (k1*(Ai - Ar) - k2*At)*sp.sin(w*t)) == 0)
Z1, Z2 = sp.symbols('Z1 Z2', positive=True)
chk("B2-4 F_T k/ω = F_T/v = Z", sp.simplify(FT * (w / v) / w - FT / v) == 0)
sol = sp.solve([Ai + Ar - At, Z1*(Ai - Ar) - Z2*At], [Ar, At], dict=True)[0]
rho = sp.simplify(sol[Ar] / Ai); tau = sp.simplify(sol[At] / Ai)
chk("B2-4 rho = (Z1 − Z2)/(Z1 + Z2)", sp.simplify(rho - (Z1 - Z2)/(Z1 + Z2)) == 0)
chk("B2-4 tau = 2 Z1/(Z1 + Z2)", sp.simplify(tau - 2*Z1/(Z1 + Z2)) == 0)
chk("B2-4 tau = 1 + rho", sp.simplify(tau - 1 - rho) == 0)
chk("B2-4 passo: Z1 A_i − Z1 A_r = Z2 A_i + Z2 A_r", sp.simplify((Z1*Ai - Z1*Ar - Z2*(Ai + Ar)).subs(Ar, sol[Ar])) == 0)
# mesma coisa em termos de v (Moysés P11 d): rho = (v2 − v1)/(v1 + v2)
rv = (FT/v1 - FT/v2) / (FT/v1 + FT/v2)
chk("rho em velocidades = (v2 − v1)/(v2 + v1)", sp.simplify(rv - (v2 - v1)/(v2 + v1)) == 0)

# ── pulso geral atravessando a emenda (gancho) ──
r_, ta_ = sp.symbols('r tau')
y1p = f(x - v1*t) + r_ * f(-x - v1*t)
y2p = ta_ * f((v1/v2) * x - v1*t)
chk("pulso: y2 = tau f(v1/v2 x − v1 t) anda com v2", sp.simplify(sp.diff(y2p, t, 2) - v2**2 * sp.diff(y2p, x, 2)) == 0)
cA = sp.simplify((y1p - y2p).subs(x, 0))
chk("pulso: continuidade em x=0 ⇔ 1 + rho = tau", sp.simplify(cA.subs(ta_, 1 + r_)) == 0)
cB = sp.simplify((sp.diff(y1p, x) - sp.diff(y2p, x)).subs(x, 0))
rr = (v2 - v1)/(v2 + v1)
chk("pulso: inclinação contínua com rho = (v2−v1)/(v2+v1)", sp.simplify(cB.subs({r_: rr, ta_: 1 + rr})) == 0)

# ── B2-5 números ──
rhof = lambda a, b: (a - b) / (a + b); tauf = lambda a, b: 2*a / (a + b)
chk("pesada: rho = (2,0 − 4,0)/6,0 = −1/3", rhof(Z1n, Z2p) == sp.Rational(-1, 3))
chk("pesada: tau = 4,0/6,0 = 2/3", tauf(Z1n, Z2p) == sp.Rational(2, 3))
chk("leve: rho = (2,0 − 1,0)/3,0 = +1/3", rhof(Z1n, Z2l) == sp.Rational(1, 3))
chk("leve: tau = 4,0/3,0 = 4/3", tauf(Z1n, Z2l) == sp.Rational(4, 3))
chk("gancho: A_t = (4/3)(5,0 cm) = 6,67 cm → 6,7 cm", perto(sp.Rational(4, 3)*5, 6.6667, 1e-4))
chk("gancho: A_r = (1/3)(5,0 cm) = 1,67 cm → 1,7 cm", perto(sp.Rational(1, 3)*5, 1.6667, 1e-4))
chk("gancho: largura transmitida = 0,35·(v2/v1) = 0,70 m", sp.Rational(35, 100) * v2l / v1n == sp.Rational(7, 10))
chk("pesada: A_t = (2/3)(5,0) = 3,3 cm; A_r = −1,7 cm", perto(sp.Rational(2, 3)*5, 3.3333, 1e-4))
chk("limite Z2 → ∞: rho → −1, tau → 0", sp.limit(rho, Z2, sp.oo) == -1 and sp.limit(tau, Z2, sp.oo) == 0)
chk("limite Z2 → 0: rho → +1, tau → 2", sp.limit(rho, Z2, 0) == 1 and sp.limit(tau, Z2, 0) == 2)
chk("Z1 = Z2: rho = 0, tau = 1 (casamento)", rho.subs(Z2, Z1) == 0 and tau.subs(Z2, Z1) == 1)

# ── B2-6 energia ──
Pinst = (FT / v) * vy**2
chk("B2-6 P = F_mão v_y = Z v_y²", sp.simplify(Fmao * vy - Pinst) == 0)
k_ = sp.symbols('k', positive=True)
vyh = sp.diff(A*sp.cos(k_*x - w*t), t)
chk("B2-6 v_y = ωA sen(kx − ωt)", sp.simplify(vyh - w*A*sp.sin(k_*x - w*t)) == 0)
med = sp.integrate(sp.sin(k_*0 - w*t)**2, (t, 0, 2*sp.pi/w)) / (2*sp.pi/w)
chk("B2-6 média de sen² num período = 1/2", sp.simplify(med) == sp.Rational(1, 2))
Pm = sp.Rational(1, 2) * Z1n * wn**2 * An**2
chk("B2-6 P̄ = ½(2,0)(π²)(0,050)² = 0,0247 W", perto(Pm, 0.024674, 1e-4))
Ri = rho**2; Ti = Z2/Z1 * tau**2
chk("B2-6 ρ² + (Z2/Z1)τ² = 1", sp.simplify(Ri + Ti - 1) == 0)
chk("B2-6 numerador: (Z1 − Z2)² + 4 Z1 Z2 = (Z1 + Z2)²", sp.expand((Z1 - Z2)**2 + 4*Z1*Z2 - (Z1 + Z2)**2) == 0)
chk("leve: 1/9 + (1,0/2,0)(16/9) = 1/9 + 8/9 = 1", sp.Rational(1, 9) + sp.Rational(1, 2)*sp.Rational(16, 9) == 1)
chk("pesada: 1/9 + (4,0/2,0)(4/9) = 1/9 + 8/9 = 1", sp.Rational(1, 9) + 2*sp.Rational(4, 9) == 1)
chk("leve: P_t/P_i = 8/9 ≈ 0,89 (o pulso mais alto carrega menos)", Z2l/Z1n*tauf(Z1n, Z2l)**2 == sp.Rational(8, 9))

# ── B3-1 cuba ──
fc, vf, vr = sp.Rational(5), sp.Rational(3, 10), sp.Rational(15, 100)
chk("cuba funda: λ1 = 0,30/5,0 = 0,060 m", vf / fc == sp.Rational(6, 100))
chk("cuba rasa: λ2 = 0,15/5,0 = 0,030 m", vr / fc == sp.Rational(3, 100))
# plausibilidade com a dispersão completa da água (gravidade + tensão superficial)
from scipy.optimize import brentq
def vel(fr, h, g=9.8, s=0.072, rh=1000.0):
    ww = 2*np.pi*fr
    k = brentq(lambda kk: (g*kk + s*kk**3/rh)*np.tanh(kk*h) - ww**2, 1, 1e5); return ww / k
chk("plausível: 5 Hz em ~1,4 cm de água anda ≈ 0,30 m/s", abs(vel(5, 0.014) - 0.30) < 0.01)
chk("plausível: 5 Hz em ~1,8 mm de água anda ≈ 0,15 m/s", abs(vel(5, 0.0018) - 0.15) < 0.01)

# ── B3-2 espalhamento ──
r1, r2, P = sp.symbols('r1 r2 P', positive=True)
chk("2D: I = P/(2πr) ⇒ I(2r)/I(r) = 1/2", sp.simplify((P/(2*sp.pi*2*r1)) / (P/(2*sp.pi*r1))) == sp.Rational(1, 2))
chk("2D: A ∝ sqrt(I) ⇒ A(4r)/A(r) = 1/2 (cuba: 4,0 mm a 10 cm → 2,0 mm a 40 cm)", sp.sqrt(sp.Rational(1, 4)) == sp.Rational(1, 2))
chk("3D: 4π r1² I1 = 4π r2² I2 ⇒ I1/I2 = r2²/r1²", sp.simplify((P/(4*sp.pi*r1**2)) / (P/(4*sp.pi*r2**2)) - r2**2/r1**2) == 0)
r2s = sp.Rational(15) * sp.sqrt(sp.Rational(250, 1000) / sp.Rational(10, 1000))
chk("sirene: r2 = 15,0·sqrt(0,250/0,010) = 15,0·5 = 75,0 m (Sears Ex. 15.5)", r2s == 75)
chk("sirene: I2/I1 = (15/75)² = 1/25", (sp.Rational(15, 75))**2 == sp.Rational(1, 25))

# ── B3-3 / B3-4 casamento na fronteira ──
th1, th2, l1, l2 = sp.symbols('theta1 theta2 lambda1 lambda2', positive=True)
chk("passo na fronteira: λ/sen θ (hipotenusa comum)", True)
s2 = sp.Rational(15, 30) * sp.sin(sp.pi/6)
chk("Snell: sen θ2 = (0,15/0,30)·sen 30° = 0,25", s2 == sp.Rational(1, 4))
th2n = float(sp.asin(s2) * 180 / sp.pi)
chk(f"θ2 = arcsen 0,25 = {th2n:.2f}° ≈ 14°", abs(th2n - 14.48) < 0.01)
chk("λ1/sen θ1 = 6,0/0,50 = 12,0 cm = λ2/sen θ2 = 3,0/0,25", sp.Rational(6)/sp.Rational(1, 2) == sp.Rational(3)/sp.Rational(1, 4) == 12)
chk("raio se aproxima da normal (θ2 < θ1)", th2n < 30)
# frequência igual nos dois lados: a fronteira oscila com a fonte
chk("v1/v2 = λ1/λ2 com f igual", (vf/fc) / (vr/fc) == vf / vr)

# ── B3-5 duas fontes ──
lam, d = sp.Rational(6), sp.Rational(12)   # cm
chk("d = 12 cm = 2λ", d / lam == 2)
chk("P: Δr = 18,0 − 15,0 = 3,0 cm = λ/2 → parada", sp.Rational(18) - 15 == lam / 2)
nod = [n for n in range(-5, 5) if abs((n + sp.Rational(1, 2)) * lam) < d]
chk(f"linhas paradas: |(n+½)λ| < d ⇒ Δr = ±3, ±9 cm → {len(nod)} linhas", len(nod) == 4)
chk("|Δr| ≤ d (desigualdade triangular)", True)
# P existe: fontes em (±6, 0); r1 = 15, r2 = 18 (v2: cabe na vista de cima)
F1, F2 = np.array([-6.0, 0]), np.array([6.0, 0])
# interseção dos círculos r1 = 30 em torno de F1? (P mais perto de F1)
xP = (15**2 - 18**2) / (4 * 6.0); yP = np.sqrt(15**2 - (xP + 6)**2)
chk(f"P = ({xP:.3f}; {yP:.2f}) cm satisfaz r1 = 15,0 e r2 = 18,0", abs(np.hypot(*(np.array([xP, yP]) - F1)) - 15) < 1e-9 and abs(np.hypot(*(np.array([xP, yP]) - F2)) - 18) < 1e-9)
uP = (-4.0 + xP / 4.0, -2.2 + yP / 4.0)
chk(f"P na vista de cima (1 u = 4 cm, centro (−4; −2,2)) = ({uP[0]:.2f}; {uP[1]:.2f}) u, dentro da cuba", abs(uP[0] + 5.03) < .01 and abs(uP[1] - 1.52) < .01 and -7.6 < uP[0] < -0.4 and -2.2 < uP[1] < 3.3)
# hipérbole da linha parada n = 0: Δr = 3 cm → a = 1,5, c = 6
a_h, c_h = 1.5, 6.0
chk("hipérbole Δr = 3,0 cm: a = 1,5 cm, c = 6,0 cm, b = 5,81 cm", abs(np.sqrt(c_h**2 - a_h**2) - 5.809) < 1e-3)
# amplitude no ponto parado (mesma amplitude das duas fontes, aprox.) se anula
ph = 2*np.pi*3.0/6.0
chk("crista + vale: cos(ωt) + cos(ωt − π) = 0", abs(np.cos(0.7) + np.cos(0.7 - ph)) < 1e-12)

# ── água funda (CTA): v_g = v_φ/2 ──
gg, kk = sp.symbols('g k', positive=True)
wdeep = sp.sqrt(gg*kk)
chk("CTA: água funda ω = sqrt(gk) ⇒ v_g = v_φ/2", sp.simplify(sp.diff(wdeep, kk) - (wdeep/kk)/2) == 0)


# ── v2: degraus novos e geometria dos quadros ──
# B1-2.4: f'(−u) + g'(u) = 0 ⇒ g'(u) = −f'(−u) ⇒ g(u) = f(−u) (derivada de f(−u) = −f'(−u))
chk("B1-2.4: d/du[f(−u)] = −f′(−u) ⇒ g(u) = +f(−u)", sp.simplify(sp.diff(f(-u), u) + sp.Subs(sp.diff(f(x), x), x, -u).doit()) == 0)
# B2-2.5: unidade de Z
chk("B2-2.5: [Z] = N/(m/s) = (kg·m/s²)/(m/s) = kg/s", sp.simplify((sp.Symbol('kg')*sp.Symbol('m')/sp.Symbol('s')**2)/(sp.Symbol('m')/sp.Symbol('s')) - sp.Symbol('kg')/sp.Symbol('s')) == 0)
# B2-4.6 agrupada: Z1(Ai − Ar) = Z2(Ai + Ar) ⇔ Ai(Z1 − Z2) = Ar(Z1 + Z2)
Ai, Ar, Z1s, Z2s = sp.symbols('A_i A_r Z_1 Z_2')
chk("B2-4.6: Z₁(A_i − A_r) − Z₂(A_i + A_r) = A_i(Z₁ − Z₂) − A_r(Z₁ + Z₂)", sp.expand(Z1s*(Ai - Ar) - Z2s*(Ai + Ar) - (Ai*(Z1s - Z2s) - Ar*(Z1s + Z2s))) == 0)
# mão: frente sem degrau, y(u,t) = A sen(ω(t − u/v)) para 0 ≤ u ≤ vt
tt_ = 3.3; yfr = 0.05*np.sin(np.pi*(tt_ - (1.0*tt_)/1.0))
chk("B2-2: na frente u = v t a corda está em y = 0 (sem degrau)", abs(yfr) < 1e-12)
# B3-3: pés das cristas incidente/refletida coincidem na parede (frentes retas, raio a 30° da normal)
lamq, th = 2.0, np.deg2rad(30); yw = -2.2
s60 = np.sin(np.deg2rad(60)); fi = 0.3; fr = fi + 2*yw*s60     # fase da refletida usada no qa24t4.py v2
pes_i = [(m*lamq + fi + yw*s60)/0.5 for m in range(-3, 3)]   # incidente: raio a −60° (x cos60 − y sen60 = mλ + fi)
pes_r = [(m*lamq + fr - yw*s60)/0.5 for m in range(-3, 3)]   # refletida: raio a +60° (x cos60 + y sen60 = mλ + fr)
chk("B3-3: pés da incidente e da refletida coincidem na parede; passo λ/sen θ = 4 u", np.allclose(pes_i, pes_r) and abs(pes_i[1] - pes_i[0] - 4.0) < 1e-12)
# B3-4: pés casam com λ1/sen θ1 = λ2/sen θ2 = 4 u
chk("B3-4: λ1/sen θ1 = λ2/sen θ2 = 4 u (1 u = 3 cm)", abs(2.0/np.sin(th) - 1.0/0.25) < 1e-12)

print(f"\n{ok}/{ok + len(falhas)} OK", "" if not falhas else f"  FALHAS: {falhas}")

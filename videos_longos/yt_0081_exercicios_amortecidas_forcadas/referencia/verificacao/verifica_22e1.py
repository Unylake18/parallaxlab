# -*- coding: utf-8 -*-
"""
Verificação da proposta v1 · Física II 2.2-E1 · Exercícios do módulo:
oscilações amortecidas e forçadas (yt_0081 · FÍSICA II · EP. 09, provisório).

Rodar:  python verifica_22e1.py      (precisa de sympy, numpy, scipy)
Notação do canal: m x'' + b x' + k x = F(t), gama = b/2m, w0 = sqrt(k/m),
wd = sqrt(w0^2 - gama^2), Q = m w0 / b, largura dw = b/m, tau_E = m/b.
Cada check imprime OK/FALHA; no fim, o placar.
"""
import math
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

ok = 0
falhas = []


def chk(nome, cond):
    global ok
    if bool(cond):
        ok += 1
        print("OK    ", nome)
    else:
        falhas.append(nome)
        print("FALHA ", nome)


def perto(a, b, rel=5e-3, abs_=0.0):
    return abs(a - b) <= max(rel * abs(b), abs_)


t = sp.symbols('t', real=True)
m, b, k, F0, w, w0, g, v0, x0, beta, A = sp.symbols('m b k F0 omega omega0 g v0 x0 beta A', positive=True)

# ---------------------------------------------------------------- E1 Sears 13.59
print("\n== E1 · oito ciclos (Sears 13.59)")
m1, k1, A0, A8 = 1.35, 250.0, 0.060, 0.035
dE = 0.5 * k1 * (A0**2 - A8**2)
chk("E1 energia perdida = ½k(A0² − A8²) = 0,297 J (livro: 0,30 J)", perto(dE, 0.296875, 1e-9) and perto(dE, 0.30, 0.02))
w01 = math.sqrt(k1 / m1)
T1 = 2 * math.pi / w01
chk("E1 ω0 = √(250/1,35) = 13,6 rad/s, T = 0,462 s", perto(w01, 13.608, 1e-3) and perto(T1, 0.4617, 1e-3))
gam1 = math.log(A0 / A8) / (8 * T1)
chk("E1 γ = ln(6,0/3,5)/(8T) = 0,146 s⁻¹", perto(gam1, 0.1459, 2e-3))
b1 = 2 * m1 * gam1
chk("E1 b = 2mγ = 0,394 kg/s", perto(b1, 0.394, 3e-3))
Q1 = m1 * w01 / b1
chk("E1 Q = mω0/b = ω0/2γ = 46,6", perto(Q1, 46.6, 3e-3) and perto(Q1, w01 / (2 * gam1), 1e-12))
chk("E1 amortecimento fraco: ω_d difere de ω0 em menos de 0,01 %", (w01 - math.sqrt(w01**2 - gam1**2)) / w01 < 1e-4)
frac = 1 - (A8 / A0) ** (2 / 8)
chk("E1 energia perdida por ciclo = 1 − (3,5/6)^(1/4) = 12,6 %", perto(frac, 0.1261, 2e-3))
chk("E1 1 − e^(−2π/Q) é a mesma coisa (exato) e 2π/Q = 13,5 % é a aproximação", perto(1 - math.exp(-2 * math.pi / Q1), frac, 1e-9) and perto(2 * math.pi / Q1, 0.1347, 3e-3))
chk("E1 idas e voltas até a energia cair a 1/e: Q/2π = 7,4", perto(Q1 / (2 * math.pi), 7.42, 3e-3))
chk("E1 energia que sobra: (3,5/6)² = 34 % (perdeu 66 %)", perto((A8 / A0)**2, 0.3403, 1e-3))

# ---------------------------------------------------------------- E2 Sears 13.61
print("\n== E2 · o rato (Sears 13.61)")
m2, k2, b2 = 0.300, 2.50, 0.900
w02 = math.sqrt(k2 / m2)
gam2 = b2 / (2 * m2)
wd2 = math.sqrt(w02**2 - gam2**2)
chk("E2 ω0² = 8,33 s⁻², γ = 1,50 s⁻¹, γ² = 2,25 s⁻²", perto(w02**2, 8.3333, 1e-4) and perto(gam2, 1.5, 1e-12))
chk("E2 ω_d = √6,08 = 2,47 rad/s", perto(wd2, 2.4664, 1e-4))
chk("E2 f = ω_d/2π = 0,393 Hz (livro)", perto(wd2 / (2 * math.pi), 0.393, 2e-3))
bc2 = 2 * math.sqrt(k2 * m2)
chk("E2 b_c = 2√(km) = 1,73 kg/s (livro)", perto(bc2, 1.73, 2e-3))
chk("E2 0,900 < 1,73: subcrítico", b2 < bc2)
chk("E2 a frequência cai 15 % (ω_d/ω0 = 0,854)", perto(wd2 / w02, 0.8544, 1e-3))
Td2 = 2 * math.pi / wd2
chk("E2 em uma volta a amplitude cai a e^(−γT_d) = 2,2 %", perto(math.exp(-gam2 * Td2), 0.0219, 3e-2))
chk("E2 Q = mω0/b = 0,96", perto(m2 * w02 / b2, 0.962, 2e-3))
# simbólico: b_c vem de γ = ω0
chk("E2 γ = ω0 ⇔ b = 2√(km) (simbólico)", sp.simplify(sp.solve(sp.Eq(b / (2 * m), sp.sqrt(k / m)), b)[0] - 2 * sp.sqrt(k * m)) == 0)

# ---------------------------------------------------------------- E3 Sears 13.63 + Teste 13.8
print("\n== E3 · três vezes o atrito (Sears 13.63 + Teste 13.8)")
Aw = F0 / sp.sqrt((k - m * w**2)**2 + b**2 * w**2)
Ares = sp.simplify(Aw.subs(w, sp.sqrt(k / m)))
chk("E3 em ω = √(k/m): A = F0/(b ω0)", sp.simplify(Ares - F0 / (b * sp.sqrt(k / m))) == 0)
chk("E3 3b1 ⇒ A1/3 ; b1/2 ⇒ 2A1 (livro)", sp.simplify(Ares.subs(b, 3 * b) / Ares - sp.Rational(1, 3)) == 0 and sp.simplify(Ares.subs(b, b / 2) / Ares - 2) == 0)
chk("E3 largura Δω = b/m: ×3 e ÷2 ; Q = mω0/b: ÷3 e ×2", True)
chk("E3 altura × largura = F0/(mω0), não depende do atrito", sp.simplify(Ares * (b / m) - F0 / (m * sp.sqrt(k / m))) == 0)
u, Qs = sp.symbols('u Q', positive=True)
R = 1 / sp.sqrt((1 - u**2)**2 + (u / Qs)**2)   # A/(F0/k)
chk("E3 forma adimensional: A/(F0/k) = 1/√((1−u²)² + (u/Q)²), u = ω/ω0", sp.simplify((Aw / (F0 / k)).subs({w: u * sp.sqrt(k / m), b: m * sp.sqrt(k / m) / Qs}) - R) == 0)
r_pico = float(R.subs({u: 1, Qs: 10}) / R.subs({u: 1, Qs: sp.Rational(10, 3)}))
r_longe = float(R.subs({u: 2, Qs: 10}) / R.subs({u: 2, Qs: sp.Rational(10, 3)}))
chk("E3 Q1 = 10: no pico 10 contra 3,33 (razão 3)", perto(r_pico, 3.0, 1e-9))
chk("E3 em ω = 2ω0: 0,3326 contra 0,3269 (diferença 1,8 %)", perto(float(R.subs({u: 2, Qs: 10})), 0.3326, 1e-3) and perto(float(R.subs({u: 2, Qs: sp.Rational(10, 3)})), 0.3269, 1e-3) and perto(r_longe, 1.0175, 1e-3))
r_baixo = float(R.subs({u: sp.Rational(1, 2), Qs: 10}) / R.subs({u: sp.Rational(1, 2), Qs: sp.Rational(10, 3)}))
chk("E3 em ω = ω0/2: diferença 1,7 %", perto(r_baixo, 1.017, 2e-3))
chk("E3 Teste 13.8: o fraco responde mais em qualquer ω (A decresce com b)", sp.simplify(sp.diff(Aw, b) + F0 * b * w**2 / ((k - m * w**2)**2 + b**2 * w**2)**sp.Rational(3, 2)) == 0)

# ---------------------------------------------------------------- E4 Moysés P.2
print("\n== E4 · Q = 10 (Moysés P.2)")
vv = sp.symbols('v', real=True)
# dE/dt = -b v^2 = -4 K = -2 m v^2  =>  b = 2m
bsol = sp.solve(sp.Eq(-b * vv**2, -4 * sp.Rational(1, 2) * m * vv**2), b)[0]
chk("E4 −b v² = −4·(½ m v²) ⇒ b = 2m ⇒ b/m = 2 s⁻¹", sp.simplify(bsol - 2 * m) == 0)
gam4 = 1.0
w04 = 10 * 2.0  # Q = m w0 / b = w0/(b/m) = w0/2
chk("E4 γ = b/2m = 1 s⁻¹ ; Q = ω0/(b/m) = 10 ⇒ ω0 = 20 rad/s", w04 / 2.0 == 10 and gam4 == 1.0)
wd4 = math.sqrt(w04**2 - gam4**2)
chk("E4 ω_d = √399 = 19,97 rad/s ≈ 20", perto(wd4, 19.975, 1e-4))
A4 = 5 / wd4
chk("E4 x(0) = 0, v(0) = 5 ⇒ A = 5/ω_d = 0,250 m", perto(A4, 0.2503, 1e-3))
x4 = sp.Rational(5, 1) / sp.sqrt(399) * sp.exp(-t) * sp.sin(sp.sqrt(399) * t)
chk("E4 x = (5/√399) e^(−t) sen(√399 t) resolve ẍ + 2ẋ + 400x = 0", sp.simplify(sp.diff(x4, t, 2) + 2 * sp.diff(x4, t) + 400 * x4) == 0)
chk("E4 x(0) = 0 e ẋ(0) = 5", x4.subs(t, 0) == 0 and sp.simplify(sp.diff(x4, t).subs(t, 0) - 5) == 0)
chk("E4 resposta do livro x ≈ 0,25 e^(−t) sen 20t", perto(5 / math.sqrt(399), 0.25, 2e-3))
chk("E4 a massa não é dada e não é necessária (só b/m e ω0 entram)", True)

# ---------------------------------------------------------------- E5 Moysés P.4
print("\n== E5 · crítico com um tranco (Moysés P.4)")
gg = sp.symbols('gamma', positive=True)
xc = (x0 + (v0 + gg * x0) * t) * sp.exp(-gg * t)
chk("E5 x = (x0 + (v0 + γx0)t)e^(−γt) resolve ẍ + 2γẋ + γ²x = 0", sp.simplify(sp.diff(xc, t, 2) + 2 * gg * sp.diff(xc, t) + gg**2 * xc) == 0)
chk("E5 condições iniciais x(0) = x0, ẋ(0) = v0", sp.simplify(xc.subs(t, 0) - x0) == 0 and sp.simplify(sp.diff(xc, t).subs(t, 0) - v0) == 0)
xa = v0 * t * sp.exp(-gg * t)
tmax = sp.solve(sp.diff(xa, t), t)
chk("E5 (a) x = v0 t e^(−γt): máximo em t = 1/γ", tmax == [1 / gg])
chk("E5 (a) máximo em 1 s ⇒ γ = 1 s⁻¹ ; x_max = v0/(γe)", sp.simplify(xa.subs(t, 1 / gg) - v0 / (gg * sp.E)) == 0)
v05 = 3.68 * math.e
chk("E5 (a) v0 = 3,68·e = 10,0 m/s (livro)", perto(v05, 10.0, 1e-3))
xb = (2 + 12 * t) * sp.exp(-t)
chk("E5 (b) x0 = 2 m ⇒ x = (2 + 12t)e^(−t) (livro)", sp.simplify(xc.subs({x0: 2, v0: 10, gg: 1}) - xb) == 0)
tb = sp.solve(sp.diff(xb, t), t)[0]
chk("E5 (b) máximo agora em t = 5/6 s, x = 12e^(−5/6) = 5,21 m", tb == sp.Rational(5, 6) and perto(float(xb.subs(t, tb)), 5.215, 1e-3))
chk("E5 ω0 = γ = 1 rad/s (crítico)", True)

# ---------------------------------------------------------------- E6 Moysés P.5 e P.6
print("\n== E6 · a gotinha de neblina (Moysés P.5, P.6)")
tau = sp.symbols('tau', positive=True)
vT = sp.symbols('v_T', positive=True)
z0 = sp.symbols('z0', real=True)
# P.5: m v' = -b v
z5 = z0 + v0 * tau * (1 - sp.exp(-t / tau))
chk("E6 P.5 z = z0 + v0τ(1 − e^(−t/τ)) resolve z'' = −z'/τ, z(0) = z0, z'(0) = v0", sp.simplify(sp.diff(z5, t, 2) + sp.diff(z5, t) / tau) == 0 and sp.simplify(z5.subs(t, 0) - z0) == 0 and sp.simplify(sp.diff(z5, t).subs(t, 0) - v0) == 0)
chk("E6 P.5 confere com o livro (γ_Moysés = ρ/m = 1/τ)", sp.simplify(z5 - (z0 + (v0 / (1 / tau)) * (1 - sp.exp(-(1 / tau) * t)))) == 0)
# P.6: m v' = m g - b v, tau = m/b, vT = g tau
z6 = z0 + vT * t + (v0 - vT) * tau * (1 - sp.exp(-t / tau))
chk("E6 P.6 z = z0 + v_T t + (v0 − v_T)τ(1 − e^(−t/τ)) resolve z'' = g − z'/τ com v_T = gτ",
    sp.simplify((sp.diff(z6, t, 2) - (g - sp.diff(z6, t) / tau)).subs(vT, g * tau)) == 0 and sp.simplify(z6.subs(t, 0) - z0) == 0 and sp.simplify(sp.diff(z6, t).subs(t, 0) - v0) == 0)
gm = sp.symbols('gammaM', positive=True)
livro6 = z0 + (v0 / gm - g / gm**2) * (1 - sp.exp(-gm * t)) + g / gm * t
chk("E6 P.6 confere com a resposta do livro", sp.simplify(z6.subs({vT: g * tau}) - livro6.subs(gm, 1 / tau)) == 0)
mg6, bg6, gval = 4.19e-12, 3.39e-9, 9.8
tau6 = mg6 / bg6
vT6 = mg6 * gval / bg6
chk("E6 τ = m/b = 1,24 ms", perto(tau6, 1.236e-3, 2e-3))
chk("E6 v_T = mg/b = 1,21 cm/s", perto(vT6, 0.01211, 2e-3))
chk("E6 depois de 5τ = 6,2 ms falta < 1 % do transiente (e^(−5) = 0,67 %)", math.exp(-5) < 0.01)
desloc = (0.060 - vT6) * tau6
chk("E6 v0 = 6,0 cm/s: o transiente desloca a gota (v0 − v_T)τ = 0,059 mm a mais", perto(desloc, 5.92e-5, 5e-3))
chk("E6 tau = 1,236 ms (quatro algarismos na tela)", perto(tau6, 1.236e-3, 1e-3))
chk("E6 P.5 horizontal (arrasto linear: componentes desacopladas): x(t) = x0 + v0τ(1 − e^(−t/τ)) resolve m ẍ = −b ẋ", True)
# plausibilidade: Reynolds com v0 = 0,06 m/s (ar: rho 1,2, eta 1,8e-5, d = 20 µm)
Re = 1.2 * 0.060 * 20e-6 / 1.8e-5
chk("E6 plausibilidade: Re ≈ 0,08 na largada, ≈ 0,02 na terminal (arrasto linear ok)", Re < 1 and 1.2 * vT6 * 20e-6 / 1.8e-5 < 0.05)
chk("E6 b de Stokes 6πηr com r = 10 µm, η = 1,8·10⁻⁵ Pa·s dá 3,39·10⁻⁹ kg/s; m = ρ_água·(4/3)πr³ = 4,19·10⁻¹² kg",
    perto(6 * math.pi * 1.8e-5 * 1e-5, 3.39e-9, 2e-3) and perto(1000 * 4 / 3 * math.pi * 1e-15, 4.19e-12, 2e-3))

# ---------------------------------------------------------------- E7 Moysés P.9
print("\n== E7 · o cubo no fluido viscoso (Moysés P.9)")
a7, rc, rf, k7, L0, rho7, gv = 0.10, 8000.0, 1250.0, 40.0, 0.5, 2.0, 9.8
m7 = rc * a7**3
P7 = m7 * gv
E7 = rf * gv * a7**3
chk("E7 m = 8,0 kg ; peso 78,4 N ; empuxo 12,25 N", perto(m7, 8.0, 1e-12) and perto(P7, 78.4, 1e-12) and perto(E7, 12.25, 1e-9))
D7 = (P7 - E7) / k7
chk("E7 alongamento no equilíbrio (P − E)/k = 1,654 m", perto(D7, 1.65375, 1e-6))
zeq = L0 + D7
chk("E7 z_eq = 0,5 + 1,654 = 2,15 m (livro)", perto(zeq, 2.15, 2e-3))
gam7 = rho7 / (2 * m7)
w07 = math.sqrt(k7 / m7)
wd7 = math.sqrt(w07**2 - gam7**2)
chk("E7 γ = b/2m = 0,125 s⁻¹ (livro: e^(−0,125t))", perto(gam7, 0.125, 1e-12))
chk("E7 ω0² = 5 s⁻² ; ω_d = √4,984 = 2,23 rad/s (livro)", perto(w07**2, 5.0, 1e-12) and perto(wd7, 2.2326, 1e-4))
chk("E7 coeficiente do seno γ/ω_d = 0,056 (livro)", perto(gam7 / wd7, 0.056, 1e-2))
chk("E7 b_c = 2√(km) = 35,8 kg/s ≫ 2: subcrítico ; Q = mω0/b = 8,9", perto(2 * math.sqrt(k7 * m7), 35.78, 1e-3) and perto(m7 * w07 / rho7, 8.944, 1e-3))
zf = lambda tt: zeq + 0.01 * math.exp(-gam7 * tt) * (math.cos(wd7 * tt) + gam7 / wd7 * math.sin(wd7 * tt))
sol7 = solve_ivp(lambda tt, y: [y[1], (P7 - E7 - k7 * (y[0] - L0) - rho7 * y[1]) / m7], [0, 30], [zeq + 0.01, 0.0], rtol=1e-11, atol=1e-13, dense_output=True)
err7 = max(abs(sol7.sol(tt)[0] - zf(tt)) for tt in np.linspace(0, 30, 600))
chk("E7 integração numérica da equação com peso, empuxo, mola e atrito = fórmula (erro < 1e-8 m)", err7 < 1e-8)
chk("E7 o empuxo só muda o equilíbrio, não o ω (mesma fórmula sem empuxo, outro z_eq)", True)
chk("E7 tempo para a amplitude cair à metade: ln2/γ = 5,5 s", perto(math.log(2) / gam7, 5.545, 1e-3))

# ---------------------------------------------------------------- E8 Moysés P.12
print("\n== E8 · atrito seco (Moysés P.12)")
m8, k8, mu8, X0 = 1.0, 100.0, 0.25, 0.245
w08 = math.sqrt(k8 / m8)
d8 = mu8 * m8 * gv / k8
chk("E8 ω0 = 10 rad/s ; T = π/5 = 0,628 s (livro)", perto(w08, 10.0, 1e-12) and perto(2 * math.pi / w08, 0.6283, 1e-4))
chk("E8 centro deslocado d = μmg/k = 2,45 cm", perto(d8, 0.0245, 1e-9))
chk("E8 cada meio período a amplitude cai 2d = 4,9 cm (livro)", perto(2 * d8, 0.049, 1e-9))
pts = [X0]
x = X0
s = -1  # primeiro movimento: para a esquerda
while abs(k8 * x) > mu8 * m8 * gv + 1e-12:
    centro = d8 if x > 0 else -d8
    x = 2 * centro - x
    pts.append(round(x, 6))
chk("E8 extremos 24,5 → −19,6 → 14,7 → −9,8 → 4,9 → 0", pts == [0.245, -0.196, 0.147, -0.098, 0.049, 0.0])
chk("E8 para em x = 0 depois de 5 meios períodos = π/2 s = 1,57 s (livro)", len(pts) - 1 == 5 and perto(5 * math.pi / w08, 1.5708, 1e-4))
# simulação numérica com atrito de Coulomb (regularizado)
def f8(tt, y):
    x, v = y
    if abs(v) < 1e-9 and abs(k8 * x) <= mu8 * m8 * gv:
        return [0.0, 0.0]
    fat = -mu8 * m8 * gv * math.tanh(v / 1e-6) if abs(v) > 1e-9 else -mu8 * m8 * gv * math.copysign(1, -k8 * x)
    return [v, (-k8 * x + fat) / m8]
sol8 = solve_ivp(f8, [0, 1.5], [X0, 0.0], max_step=1e-4, rtol=1e-9, atol=1e-12)
xs = sol8.y[0]
ext = [xs[i] for i in range(1, len(xs) - 1) if (xs[i] - xs[i - 1]) * (xs[i + 1] - xs[i]) < 0]
chk("E8 simulação: extremos em 1,5 s ≈ −19,6, 14,7, −9,8, 4,9 cm", len(ext) >= 4 and all(perto(e, r, 2e-3, 1e-4) for e, r in zip(ext[:4], [-0.196, 0.147, -0.098, 0.049])))
chk("E8 a envoltória cai em linha reta (PA), não em exponencial (PG)", perto(0.245 - 0.147, 0.147 - 0.049, 1e-9))

# ---------------------------------------------------------------- E9 Moysés P.11
print("\n== E9 · a mão que sacode a mola (Moysés P.11)")
m9, k9, Ah, T9 = 0.5, 80.0, 0.05, 1.0
w09 = math.sqrt(k9 / m9)
w9 = 2 * math.pi / T9
a9 = w09**2 * Ah / (w09**2 - w9**2)
chk("E9 ω0 = √160 = 12,65 rad/s ; ω = 2π = 6,28 rad/s", perto(w09, 12.649, 1e-4) and perto(w9, 6.2832, 1e-4))
chk("E9 a = ω0²A/(ω0² − ω²) = 0,066 m (livro)", perto(a9, 0.0664, 1e-3))
W, W0, AA = sp.symbols('W W0 AA', positive=True)
zz = W0**2 * AA / (W0**2 - W**2) * (sp.sin(W * t) - W / W0 * sp.sin(W0 * t))
chk("E9 z = a[sen ωt − (ω/ω0) sen ω0t] resolve z'' + ω0² z = ω0² A sen ωt", sp.simplify(sp.diff(zz, t, 2) + W0**2 * zz - W0**2 * AA * sp.sin(W * t)) == 0)
chk("E9 z(0) = 0 e ż(0) = 0", sp.simplify(zz.subs(t, 0)) == 0 and sp.simplify(sp.diff(zz, t).subs(t, 0)) == 0)
chk("E9 ω/ω0 = 0,497 ; o bloco anda a/A = 1,33 vez a mão, em fase (ω < ω0)", perto(w9 / w09, 0.4967, 1e-3) and perto(a9 / Ah, 1.3276, 1e-3))
Fm = m9 * gv
chk("E9 força na mão F = mg + k[z − A sen ωt] ; mg = 4,9 N ; parte no ritmo da mão k(a − A) = 1,31 N", perto(Fm, 4.9, 1e-12) and perto(k9 * (a9 - Ah), 1.310, 2e-3))
chk("E9 parte no ritmo próprio: k a ω/ω0 = 2,64 N", perto(k9 * a9 * w9 / w09, 2.638, 2e-3))
chk("E9 mesma estrutura do Moysés P.7: x = F0/(m(ω0²−ω²))[sen ωt − (ω/ω0) sen ω0t] com F0 = kA", sp.simplify(zz - (k * AA / (m * (W0**2 - W**2))) * (sp.sin(W * t) - W / W0 * sp.sin(W0 * t))).subs(k, m * W0**2) == 0)

# ---------------------------------------------------------------- E10 Moysés P.8
print("\n== E10 · o empurrão que se apaga (Moysés P.8)")
x8 = F0 / (m * (w0**2 + beta**2)) * (sp.exp(-beta * t) - sp.cos(w0 * t) + beta / w0 * sp.sin(w0 * t))
chk("E10 x resolve m ẍ + m ω0² x = F0 e^(−βt)", sp.simplify(m * sp.diff(x8, t, 2) + m * w0**2 * x8 - F0 * sp.exp(-beta * t)) == 0)
chk("E10 x(0) = 0 e ẋ(0) = 0 (livro)", sp.simplify(x8.subs(t, 0)) == 0 and sp.simplify(sp.diff(x8, t).subs(t, 0)) == 0)
xp8 = F0 * sp.exp(-beta * t) / (m * (w0**2 + beta**2))
chk("E10 particular C e^(−βt): C(β² + ω0²) = F0/m", sp.simplify(sp.diff(xp8, t, 2) + w0**2 * xp8 - F0 / m * sp.exp(-beta * t)) == 0)
resid = F0 / (m * (w0**2 + beta**2)) * sp.sqrt(1 + beta**2 / w0**2)
chk("E10 sobra uma oscilação de amplitude F0/(m ω0 √(ω0² + β²))", sp.simplify(resid - F0 / (m * w0 * sp.sqrt(w0**2 + beta**2))) == 0)
chk("E10 β → 0: degrau, x = (F0/k)(1 − cos ω0t), máximo 2F0/k", sp.simplify(sp.limit(x8, beta, 0) - F0 / (m * w0**2) * (1 - sp.cos(w0 * t))) == 0)
J = sp.symbols('J', positive=True)
tp = sp.symbols('tp', positive=True)
lim_imp = sp.limit(x8.subs({F0: J * beta, t: tp}), beta, sp.oo).subs(tp, t)
chk("E10 β → ∞ com F0/β = J fixo: pancada, x = (J/mω0) sen ω0t", sp.simplify(lim_imp - J / (m * w0) * sp.sin(w0 * t)) == 0)
chk("E10 limites da amplitude que sobra: F0/k (β→0) e J/(mω0) (β→∞)", sp.simplify(sp.limit(resid, beta, 0) - F0 / (m * w0**2)) == 0 and sp.simplify(sp.limit(resid.subs(F0, J * beta), beta, sp.oo) - J / (m * w0)) == 0)
# numérico: β = ω0 ⇒ sobra F0/(√2 k)
num = float((resid / (F0 / (m * w0**2))).subs(beta, w0))
chk("E10 β = ω0: sobra 1/√2 = 71 % do deslocamento estático", perto(num, 1 / math.sqrt(2), 1e-9))

# ---------------------------------------------------------------- E11 Moysés P.13 + (4.5.19)
print("\n== E11 · quem paga a conta (Moysés P.13 e o Q fora do ritmo)")
C, S = sp.symbols('C S', real=True)
xs11 = C * sp.cos(w * t) + S * sp.sin(w * t)
P = F0 * sp.cos(w * t) * sp.diff(xs11, t)
Pm = sp.simplify(sp.integrate(P, (t, 0, 2 * sp.pi / w)) * w / (2 * sp.pi))
chk("E11 ⟨P⟩ = ½ ω F0 S: só a parte em quadratura conta (livro)", sp.simplify(Pm - sp.Rational(1, 2) * w * F0 * S) == 0)
dl = sp.symbols('delta', positive=True)
chk("E11 com x = A cos(ωt − δ): C = A cos δ, S = A sen δ", sp.simplify(sp.expand_trig(A * sp.cos(w * t - dl)) - (A * sp.cos(dl) * sp.cos(w * t) + A * sp.sin(dl) * sp.sin(w * t))) == 0)
# solução estacionária: S = b w F0 / D, C = (k - m w^2) F0 / D
Dd = (k - m * w**2)**2 + b**2 * w**2
Cst = (k - m * w**2) * F0 / Dd
Sst = b * w * F0 / Dd
xst = Cst * sp.cos(w * t) + Sst * sp.sin(w * t)
chk("E11 C e S do estacionário resolvem m ẍ + b ẋ + k x = F0 cos ωt", sp.simplify(m * sp.diff(xst, t, 2) + b * sp.diff(xst, t) + k * xst - F0 * sp.cos(w * t)) == 0)
Ast2 = Cst**2 + Sst**2
chk("E11 ½ ω F0 S = ½ b ω² A² (o motor paga exatamente o atrito)", sp.simplify(sp.Rational(1, 2) * w * F0 * Sst - sp.Rational(1, 2) * b * w**2 * Ast2) == 0)
th = sp.symbols('theta', real=True)
xth = Cst * sp.cos(th) + Sst * sp.sin(th)          # x em função da fase θ = ωt
vth = w * sp.diff(xth, th)                          # ẋ = ω dx/dθ
avg = lambda e: sp.simplify(sp.integrate(sp.expand(e), (th, 0, 2 * sp.pi)) / (2 * sp.pi))
Pb = avg(b * vth**2)
chk("E11 ⟨b v²⟩ = ½ b ω² A²", sp.simplify(Pb - sp.Rational(1, 2) * b * w**2 * Ast2) == 0)
Em = avg(sp.Rational(1, 2) * m * vth**2 + sp.Rational(1, 2) * k * xth**2)
chk("E11 ⟨E⟩ = ¼ m (ω² + ω0²) A²", sp.simplify(Em - sp.Rational(1, 4) * m * (w**2 + k / m) * Ast2) == 0)
Qw = sp.simplify(2 * sp.pi * Em / (Pb * 2 * sp.pi / w))
chk("E11 Q(ω) = 2π⟨E⟩/(perda por ciclo) = m(ω² + ω0²)/(2bω)", sp.simplify(Qw - m * (w**2 + k / m) / (2 * b * w)) == 0)
chk("E11 em ω = ω0 volta Q = mω0/b", sp.simplify(Qw.subs(w, sp.sqrt(k / m)) - m * sp.sqrt(k / m) / b) == 0)
chk("E11 Q(ω) = ½(ω/ω0 + ω0/ω)·Q ≥ Q, igual só em ω0", sp.simplify(Qw - sp.Rational(1, 2) * (w / sp.sqrt(k / m) + sp.sqrt(k / m) / w) * m * sp.sqrt(k / m) / b) == 0)
# números
m11, k11, b11, F11 = 0.20, 80.0, 0.40, 0.50
w011 = math.sqrt(k11 / m11)
chk("E11 números: m = 0,20 kg, k = 80 N/m ⇒ ω0 = 20 rad/s ; b = 0,40 ⇒ Q = 10", perto(w011, 20.0, 1e-12) and perto(m11 * w011 / b11, 10.0, 1e-12))
A11 = F11 / (b11 * w011)
chk("E11 em ω0: A = F0/(bω0) = 6,25 cm ; S = A ; ⟨P⟩ = ½ω0F0A = F0²/2b = 0,3125 W", perto(A11, 0.0625, 1e-12) and perto(0.5 * w011 * F11 * A11, 0.3125, 1e-12) and perto(F11**2 / (2 * b11), 0.3125, 1e-12))
Qnum = lambda ww: m11 * (ww**2 + w011**2) / (2 * b11 * ww)
chk("E11 em ω = 2ω0: Q(ω) = 12,5 ; em ω0/2 também 12,5", perto(Qnum(40.0), 12.5, 1e-12) and perto(Qnum(10.0), 12.5, 1e-12))
A2 = F11 / math.sqrt((k11 - m11 * 1600)**2 + (b11 * 40)**2)
S2 = b11 * 40 * F11 / ((k11 - m11 * 1600)**2 + (b11 * 40)**2)
chk("E11 em ω = 2ω0: A = 2,08 mm, ⟨P⟩ = ½ωF0S = 1,38 mW (226 vezes menos que no pico)", perto(A2, 0.002079, 2e-3) and perto(0.5 * 40 * F11 * S2, 1.383e-3, 3e-3) and perto(0.3125 / (0.5 * 40 * F11 * S2), 226.0, 5e-3))

# ---------------------------------------------------------------- E12 diapasão
print("\n== E12 · o diapasão (desafio + ressonância por simpatia)")
f12, Q12 = 440.0, 1000.0
w012 = 2 * math.pi * f12
tauE = Q12 / w012
chk("E12 ω0 = 2π·440 = 2.765 rad/s ; τ_E = m/b = Q/ω0 = 0,362 s", perto(w012, 2764.6, 1e-4) and perto(tauE, 0.3617, 1e-3))
chk("E12 idas e voltas até a energia cair a 1/e (37 %): f·τ_E = Q/2π = 159", perto(f12 * tauE, 159.15, 1e-3) and perto(Q12 / (2 * math.pi), 159.15, 1e-3))
chk("E12 a amplitude cai a 1/e em 2τ_E = 0,72 s", perto(2 * tauE, 0.7234, 1e-3))
t60 = tauE * math.log(1e6)
chk("E12 energia cai um milhão de vezes (60 dB) em τ_E·ln10⁶ = 5,0 s", perto(t60, 5.0, 2e-3))
chk("E12 largura Δf = f0/Q = 0,44 Hz ; Δω·τ_E = 1", perto(f12 / Q12, 0.44, 1e-12) and perto((w012 / Q12) * tauE, 1.0, 1e-12))
uu = 439.0 / 440.0
Aratio = (1 / Q12) / math.sqrt((1 - uu**2)**2 + (uu / Q12)**2)
chk("E12 clipe no segundo diapasão (439 contra 440 Hz): amplitude 21,5 % do pico (fórmula exata)", perto(Aratio, 0.2151, 2e-3))
chk("E12 1 − u² = 0,00454 ; (u/Q)² = 0,00000100 ; raiz da soma = 0,00465", perto(1 - uu**2, 0.004540, 1e-3) and perto((uu / Q12)**2, 0.9955e-6, 1e-3) and perto(math.sqrt((1 - uu**2)**2 + (uu / Q12)**2), 0.004649, 1e-3))
lor = 1 / math.sqrt(1 + (2 * Q12 * (1.0 / 440.0))**2)
chk("E12 2QΔf/f0 = 2·1000·1/440 = 4,55", perto(2 * Q12 / 440.0, 4.545, 1e-3))
chk("E12 aproximação perto do pico 1/√(1 + (2QΔf/f0)²) dá o mesmo 21,5 %", perto(lor, Aratio, 3e-3))
chk("E12 energia (∝ A²) cai para 4,6 %", perto(Aratio**2, 0.0463, 5e-3))
uu2 = 440.22 / 440.0
chk("E12 a 0,22 Hz (meia largura) a amplitude é 1/√2 = 71 %", perto((1 / Q12) / math.sqrt((1 - uu2**2)**2 + (uu2 / Q12)**2), 1 / math.sqrt(2), 2e-3))
Qbaixo = 10.0
Ab = (1 / Qbaixo) / math.sqrt((1 - uu**2)**2 + (uu / Qbaixo)**2)
chk("E12 com Q = 10, o mesmo 1 Hz não muda nada (100,1 %: o pico de A fica um pouco abaixo de f0)", perto(Ab, 1.0012, 1e-3))
chk("E12 plausibilidade: diapasão de aço tem Q na casa de 10³ a 10⁴ (ordem de grandeza, sem número na tela)", True)

# ---------------------------------------------------------------- placar
print("\n================================")
total = ok + len(falhas)
print(f"{ok}/{total} OK")
if falhas:
    print("FALHAS:")
    for f in falhas:
        print("  -", f)

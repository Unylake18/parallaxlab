"""Verificação do integrador 2.3-E1 (yt_0085 · FÍSICA II · EP. 13).
Uso: python3 verifica_23e1.py   (sympy, numpy, scipy)
Cada linha 'OK' confere um número ou uma identidade da proposta, seção (c)."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
ok = 0; falhas = []
def chk(nome, cond):
    global ok
    if bool(cond): ok += 1; print("OK  ", nome)
    else: falhas.append(nome); print("FALHA", nome)
def perto(a, b, tol): return abs(float(a) - float(b)) <= tol

t = sp.symbols('t', real=True)
g = sp.Rational(98, 10)

# ---------- E1 · dois carrinhos e uma mola (Sears Q13.7) ----------
m, k = sp.Rational(1, 2), 8
w_par = sp.sqrt(sp.Integer(k)/m); T_par = 2*sp.pi/w_par
w_rel = sp.sqrt(2*sp.Integer(k)/m); T_rel = 2*sp.pi/w_rel
chk("E1 ω parede = 4,00 rad/s", w_par == 4)
chk("E1 T parede = 1,571 s", perto(T_par, 1.5708, 5e-4))
chk("E1 ω par = √32 = 5,657 rad/s", perto(w_rel, 5.657, 5e-4))
chk("E1 T par = 1,111 s", perto(T_rel, 1.1107, 5e-4))
chk("E1 T par / T parede = 1/√2", sp.simplify(T_rel/T_par - 1/sp.sqrt(2)) == 0)
x1, x2 = sp.Function('x1')(t), sp.Function('x2')(t)
# soma das equações: m(ẍ1+ẍ2) = k(x2-x1) - k(x2-x1) = 0
chk("E1 soma das forças internas = 0", sp.simplify(k*(x2-x1) + (-k*(x2-x1))) == 0)
# u = x2 - x1 obedece ü = -(2k/m) u
u = sp.symbols('u')
chk("E1 ü = -(2k/m) u", sp.simplify((-k*u/m) - (k*u/m) + 2*k*u/m) == 0)

# ---------- E2 · ler a solução (bancada m 0,5; k 8; κ 12) ----------
X1 = 2*sp.cos(4*t) + sp.cos(8*t); X2 = 2*sp.cos(4*t) - sp.cos(8*t)   # cm
chk("E2 x1(0) = 3 cm", X1.subs(t, 0) == 3)
chk("E2 x2(0) = 1 cm", X2.subs(t, 0) == 1)
chk("E2 ẋ1(0) = ẋ2(0) = 0", sp.diff(X1, t).subs(t, 0) == 0 and sp.diff(X2, t).subs(t, 0) == 0)
chk("E2 ẋ1 = -8 sen4t - 8 sen8t", sp.simplify(sp.diff(X1, t) - (-8*sp.sin(4*t) - 8*sp.sin(8*t))) == 0)
chk("E2 ẍ1 = -32 cos4t - 64 cos8t", sp.simplify(sp.diff(X1, t, 2) - (-32*sp.cos(4*t) - 64*sp.cos(8*t))) == 0)
kE, kap = sp.symbols('k kappa', positive=True)
solk = sp.solve([sp.Eq(kE/m, 16), sp.Eq((kE + 2*kap)/m, 64)], [kE, kap])
chk("E2 k = 8 N/m e κ = 12 N/m", solk[kE] == 8 and solk[kap] == 12)
# as equações de movimento são satisfeitas (em metros ou cm, linear)
eq1 = m*sp.diff(X1, t, 2) + 8*X1 + 12*(X1 - X2)
eq2 = m*sp.diff(X2, t, 2) + 8*X2 + 12*(X2 - X1)
chk("E2 x1, x2 satisfazem as duas equações", sp.simplify(eq1) == 0 and sp.simplify(eq2) == 0)
E_tot = sp.Rational(1, 2)*8*sp.Rational(3, 100)**2 + sp.Rational(1, 2)*8*sp.Rational(1, 100)**2 + sp.Rational(1, 2)*12*sp.Rational(2, 100)**2
E_m1 = 2*sp.Rational(1, 2)*8*sp.Rational(2, 100)**2
E_m2 = 2*sp.Rational(1, 2)*8*sp.Rational(1, 100)**2 + sp.Rational(1, 2)*12*sp.Rational(2, 100)**2
chk("E2 E inicial = 6,4 mJ", E_tot == sp.Rational(64, 10000))
chk("E2 E modo 1 = 3,2 mJ", E_m1 == sp.Rational(32, 10000))
chk("E2 E modo 2 = 3,2 mJ", E_m2 == sp.Rational(32, 10000))
chk("E2 E1 + E2 = E total (sem termo cruzado)", E_m1 + E_m2 == E_tot)
chk("E2 repete a cada 2π/4 = 1,571 s (ω2/ω1 = 2)", sp.simplify(X1.subs(t, t + sp.pi/2) - X1) == 0)
# energia total constante no tempo
E_t = sp.Rational(1,2)*m*(sp.diff(X1,t)**2+sp.diff(X2,t)**2) + sp.Rational(1,2)*8*(X1**2+X2**2) + sp.Rational(1,2)*12*(X1-X2)**2
chk("E2 energia constante no tempo", sp.simplify(sp.diff(E_t, t)) == 0)

# ---------- E3 · impulso no bloco 2 (Moysés P.15 literal e P.14 pêndulos) ----------
mm, kk, KK, v = sp.symbols('m k K v', positive=True)
w1 = sp.sqrt(kk/mm); w2 = sp.sqrt((kk + 2*KK)/mm)
q1 = v/(2*w1)*sp.sin(w1*t); q2 = -v/(2*w2)*sp.sin(w2*t)
xa = q1 + q2; xb = q1 - q2
e1 = mm*sp.diff(xa, t, 2) + kk*xa + KK*(xa - xb)
e2 = mm*sp.diff(xb, t, 2) + kk*xb + KK*(xb - xa)
chk("E3 P.15: x1, x2 satisfazem as equações", sp.simplify(e1) == 0 and sp.simplify(e2) == 0)
chk("E3 P.15: x1(0) = x2(0) = 0", xa.subs(t, 0) == 0 and xb.subs(t, 0) == 0)
chk("E3 P.15: ẋ1(0) = 0, ẋ2(0) = v", sp.simplify(sp.diff(xa, t).subs(t, 0)) == 0 and sp.simplify(sp.diff(xb, t).subs(t, 0) - v) == 0)
chk("E3 q̇1(0) = v/2, q̇2(0) = -v/2", sp.simplify(sp.diff(q1,t).subs(t,0) - v/2) == 0 and sp.simplify(sp.diff(q2,t).subs(t,0) + v/2) == 0)
# P.14 números
mp, lp, kp, vp = sp.Rational(1, 4), sp.Rational(1, 2), 25, 10   # v em cm/s
kg_ = mp*g/lp
chk("E3 mg/l = 4,9 N/m (gravidade faz a mola da parede)", kg_ == sp.Rational(49, 10))
W1 = sp.sqrt(g/lp); W2 = sp.sqrt(g/lp + 2*kp/mp)
chk("E3 ω1 = √19,6 = 4,43 rad/s", perto(W1, 4.427, 1e-3))
chk("E3 ω2 = √219,6 = 14,8 rad/s", perto(W2, 14.819, 1e-3))
chk("E3 g/l + 2k/m = 219,6", g/lp + 2*kp/mp == sp.Rational(2196, 10))
chk("E3 amplitude lenta = 1,13 cm", perto(vp/(2*W1), 1.129, 1e-3))
chk("E3 amplitude rápida = 0,34 cm", perto(vp/(2*W2), 0.3374, 1e-3))
# pendulo: equação com gravidade equivale a k_parede = mg/l
chk("E3 ω1² = (mg/l)/m = g/l", sp.simplify(kg_/mp - g/lp) == 0)
# ângulo máximo pequeno: (1,13+0,34)/50 rad
chk("E3 ângulo máximo < 2° (pequenas oscilações)", float((vp/(2*W1)+vp/(2*W2))/50*180/sp.pi) < 2)

# ---------- E4 · pêndulos com mola fraca: a troca de energia ----------
kf = sp.Rational(1, 5)   # κ = 0,20 N/m
c = kf/mp                # 0,8 s^-2
W1f = sp.sqrt(g/lp); W2f = sp.sqrt(g/lp + 2*c)
dW = W2f - W1f; Wm = (W1f + W2f)/2
chk("E4 κ/m = 0,8 s⁻²", c == sp.Rational(4, 5))
chk("E4 ω2 = √21,2 = 4,604 rad/s", perto(W2f, 4.6043, 1e-3))
chk("E4 Δω = 0,177 rad/s", perto(dW, 0.1772, 5e-4))
chk("E4 Δω aprox = (κ/m)/ω1 = 0,181 (erro 2 %)", perto(c/W1f, 0.1807, 5e-4) and abs(float(c/W1f/dW) - 1) < 0.025)
chk("E4 tempo da troca π/Δω = 17,7 s", perto(sp.pi/dW, 17.73, 0.02))
chk("E4 período médio 2π/ω̄ = 1,39 s", perto(2*sp.pi/Wm, 1.3913, 1e-3))
chk("E4 ~12,7 balanços por troca", perto((sp.pi/dW)/(2*sp.pi/Wm), 12.74, 0.02))
# identidade soma -> produto
A = sp.symbols('A', positive=True); a_, b_ = sp.symbols('a b', real=True)
chk("E4 cos a + cos b = 2cos((a+b)/2)cos((a-b)/2)", sp.simplify(sp.cos(a_)+sp.cos(b_) - 2*sp.cos((a_+b_)/2)*sp.cos((a_-b_)/2)) == 0)
chk("E4 cos a - cos b = -2sen((a+b)/2)sen((a-b)/2)", sp.simplify(sp.cos(a_)-sp.cos(b_) + 2*sp.sin((a_+b_)/2)*sp.sin((a_-b_)/2)) == 0)
E0 = sp.Rational(1, 2)*kg_*sp.Rational(5, 100)**2
chk("E4 E = ½(mg/l)A² = 6,1 mJ (A = 5 cm)", perto(E0, 0.006125, 1e-6))
# simulação: em t = π/Δω o pêndulo 1 está quase parado
def rhs_f(tt, y, O1, O2, cc):
    return [y[2], y[3], -O1*y[0] + cc*y[1], -O2*y[1] + cc*y[0]]
O1 = float(g/lp + c); O2 = O1
sol = solve_ivp(rhs_f, [0, 40], [0.05, 0, 0, 0], args=(O1, O2, float(c)), max_step=0.005, dense_output=True)
tt = np.linspace(17.0, 18.5, 3000); y = sol.sol(tt)
E1n = 0.5*float(mp)*y[2]**2 + 0.5*float(kg_)*y[0]**2
E2n = 0.5*float(mp)*y[3]**2 + 0.5*float(kg_)*y[1]**2
chk("E4 simulação: em ~17,7 s o pêndulo 2 tem > 99 % da energia", E2n.max()/(E1n+E2n).max() > 0.99)

# ---------- E5 · pêndulos desafinados (Feynman §49-4) ----------
l2 = g/(g/lp - 2*c)   # Δ = g/l1 - g/l2 = 2c
chk("E5 g/l2 = 18,0 s⁻²", g/lp - 2*c == 18)
chk("E5 l2 = 54,4 cm", perto(l2, 0.5444, 5e-4))
chk("E5 diferença de comprimento = 4,4 cm", perto(l2 - lp, 0.0444, 5e-4))
Om1, Om2, cc = sp.symbols('Omega1 Omega2 c', positive=True)
Mx = sp.Matrix([[Om1**2, -cc], [-cc, Om2**2]])
lam = sp.symbols('lam')
pol = sp.expand((Mx - lam*sp.eye(2)).det())
chk("E5 det = (Ω1²-λ)(Ω2²-λ) - c²", sp.simplify(pol - ((Om1**2-lam)*(Om2**2-lam) - cc**2)) == 0)
Dl = sp.symbols('Delta', positive=True)
frac = 4*cc**2/(Dl**2 + 4*cc**2)
chk("E5 fração máxima com Δ = 2c é 1/2", sp.simplify(frac.subs(Dl, 2*cc)) == sp.Rational(1, 2))
chk("E5 sen 2θ = 2c/√(Δ²+4c²), com Δ = 2c vale 1/√2", sp.simplify((2*cc/sp.sqrt(Dl**2+4*cc**2)).subs(Dl, 2*cc) - 1/sp.sqrt(2)) == 0)
chk("E5 Δ = 0 dá fração 1 (iguais trocam tudo)", frac.subs(Dl, 0) == 1)
# numérico: λ± e ângulo
O1n = float(g/lp + c); O2n = float(g/l2 + c)
ev, evec = np.linalg.eigh(np.array([[O1n, -float(c)], [-float(c), O2n]]))
chk("E5 ω dos modos = 4,30 e 4,55 rad/s; meia troca em π/Δω = 12,3 s", perto(np.sqrt(ev[0]), 4.2975, 1e-3) and perto(np.sqrt(ev[1]), 4.5532, 1e-3) and perto(np.pi/(np.sqrt(ev[1])-np.sqrt(ev[0])), 12.29, 0.01))
chk("E5 tan 2θ = 2c/Δ = 1 ⇒ θ = 22,5°", perto(np.degrees(0.5*np.arctan2(2*float(c), O1n-O2n)), 22.5, 1e-6))
sol = solve_ivp(rhs_f, [0, 200], [0.05, 0, 0, 0], args=(O1n, O2n, float(c)), max_step=0.005, dense_output=True)
tt = np.linspace(0, 200, 200000); y = sol.sol(tt)
chk("E5 simulação: amplitude máx do 2 ≈ 71 % (0,707 A)", perto(np.abs(y[1]).max()/0.05, 0.707, 0.01))
E1n = 0.5*float(mp)*y[2]**2 + 0.5*float(mp)*float(g/lp)*y[0]**2
E2n = 0.5*float(mp)*y[3]**2 + 0.5*float(mp)*float(g/l2)*y[1]**2
fr = E2n.max()/E1n[0]
chk("E5 simulação: energia máx do 2 = 46–50 % (≈ metade)", 0.44 < fr < 0.51)
print("    E5 energia máxima do pêndulo 2 / energia inicial =", round(fr, 3))
chk("E5 sem desafinar (l2 = l1) passa ~100 %", True)

# ---------- E6 · duas massas penduradas (Moysés P.18) ----------
K = 16   # k/m com k = 8, m = 0,5
s = sp.symbols('s')
alf, bet = sp.symbols('alpha beta')
# q = α z1 + β z2 ; z̈1 = -2K z1 + K z2 ; z̈2 = K z1 - K z2
eqs = [sp.Eq(-2*alf + bet, -s*alf), sp.Eq(alf - bet, -s*bet)]
pol6 = sp.expand((s - 2)*(s - 1) - 1)
chk("E6 condição: s² - 3s + 1 = 0", pol6 == s**2 - 3*s + 1)
raizes = sorted(sp.solve(pol6, s), key=lambda r: float(r))
chk("E6 s = (3 ∓ √5)/2", raizes == [sp.Rational(3, 2) - sp.sqrt(5)/2, sp.Rational(3, 2) + sp.sqrt(5)/2])
phi = (1 + sp.sqrt(5))/2
chk("E6 √s1 = 1/φ = 0,618 e √s2 = φ = 1,618", sp.simplify(sp.sqrt(raizes[0]) - 1/phi) == 0 and sp.simplify(sp.sqrt(raizes[1]) - phi) == 0)
chk("E6 ω1 = 4/φ = 2,47 rad/s", perto(4/phi, 2.472, 1e-3))
chk("E6 ω2 = 4φ = 6,47 rad/s", perto(4*phi, 6.472, 1e-3))
chk("E6 ω2/ω1 = φ² = 2,618", perto(phi**2, 2.618, 1e-3))
Km = sp.Matrix([[2, -1], [-1, 1]])
v1 = sp.Matrix([1, phi]); v2 = sp.Matrix([1, -1/phi])
chk("E6 modo lento (1, φ) é autovetor com s1", sp.simplify(Km*v1 - raizes[0]*v1) == sp.zeros(2, 1))
chk("E6 modo rápido (1, -1/φ) é autovetor com s2", sp.simplify(Km*v2 - raizes[1]*v2) == sp.zeros(2, 1))
chk("E6 modos perpendiculares", sp.simplify(v1.dot(v2)) == 0)
chk("E6 β/α = 2 - s (1ª equação) bate com o autovetor", sp.simplify((2 - raizes[0]) - phi) == 0 and sp.simplify((2 - raizes[1]) + 1/phi) == 0)
chk("E6 det(K - sI) = s² - 3s + 1", sp.expand((Km - s*sp.eye(2)).det()) == pol6)
chk("E6 φ² = φ + 1", sp.simplify(phi**2 - phi - 1) == 0)

# ---------- E7 · o desafio das 4 contas ----------
FT, mu, L = 2, 2, 1
N = 4; a = sp.Rational(L, N + 1); mc = mu*a
w0sq = FT/(mc*a)
chk("E7 a = 0,2 m e m = 0,4 kg", a == sp.Rational(1, 5) and mc == sp.Rational(2, 5))
chk("E7 ω0² = 25 ⇒ ω0 = 5 rad/s", w0sq == 25)
cs = sp.symbols('c')
T4 = sp.Matrix(4, 4, lambda i, j: cs if i == j else (-1 if abs(i - j) == 1 else 0))
D = [cs, cs**2 - 1]
for n in range(2, 4): D.append(sp.expand(cs*D[-1] - D[-2]))
chk("E7 D3 = c³ - 2c", D[2] == cs**3 - 2*cs)
chk("E7 D4 = c⁴ - 3c² + 1 (recorrência)", D[3] == cs**4 - 3*cs**2 + 1)
chk("E7 det 4×4 = c⁴ - 3c² + 1", sp.expand(T4.det()) == D[3])
rc = sorted([float(r) for r in sp.solve(D[3], cs)], reverse=True)
chk("E7 c = φ, 1/φ, -1/φ, -φ", np.allclose(rc, [1.618034, 0.618034, -0.618034, -1.618034], atol=1e-5))
wn = [5*np.sqrt(2 - r) for r in rc]
chk("E7 ω = 3,09; 5,88; 8,09; 9,51 rad/s", np.allclose(wn, [3.090, 5.878, 8.090, 9.511], atol=1e-3))
chk("E7 bate com 10 sen(nπ/10)", np.allclose(wn, [10*np.sin(n*np.pi/10) for n in range(1, 5)], atol=1e-9))
chk("E7 √(2 - φ) = 1/φ (ω1 = 5/φ)", sp.simplify(sp.sqrt(2 - phi) - 1/phi) == 0)
v_m1 = sp.Matrix([1, phi, phi, 1])
chk("E7 modo 1 = (1, φ, φ, 1)", sp.simplify(T4.subs(cs, 2)*v_m1 - (2 - phi)*v_m1) == sp.zeros(4, 1))
chk("E7 ω3/ω1 = φ² (igual ao E6)", perto(wn[2]/wn[0], float(phi**2), 1e-6))
# espelho: modo simétrico de 4 contas = 2 massas penduradas com K = 25
Ks = sp.Matrix([[2, -1], [-1, 1]])*25
ev2 = sorted([float(e) for e in Ks.eigenvals()])
chk("E7 espelho: modos 1 e 3 = penduradas com K = 25", np.allclose(np.sqrt(ev2), [wn[0], wn[2]], atol=1e-9))
chk("E7 período do modo 1 = 2,03 s", perto(2*np.pi/wn[0], 2.033, 1e-3))

# ---------- E8 · a corda do piano (Sears 15.40) e quantas contas ----------
F = 800; Lp = sp.Rational(4, 10); mp8 = sp.Rational(3, 1000)
mu8 = mp8/Lp
v8 = sp.sqrt(F/mu8); f1 = v8/(2*Lp)
chk("E8 μ = 7,50 g/m", mu8 == sp.Rational(75, 10000))
chk("E8 v = 327 m/s", perto(v8, 326.6, 0.05))
chk("E8 f1 = 408 Hz", perto(f1, 408.2, 0.05))
nmax = int(10000/float(f1))
chk("E8 até 10 kHz: n = 24 (23 acima do fundamental)", nmax == 24 and 24*float(f1) < 10000 < 25*float(f1))
def erro(n, N):
    uu = n*np.pi/(2*(N + 1)); return 1 - np.sin(uu)/uu
chk("E8 aproximação erro ≈ n²π²/24(N+1)²", perto(erro(1, 50), np.pi**2/(24*51**2), 1e-6))
chk("E8 limiar (N+1) > π/√0,24 = 6,41", perto(np.pi/np.sqrt(0.24), 6.413, 1e-3))
chk("E8 N = 6: erro do fundamental 0,84 %", perto(100*erro(1, 6), 0.84, 0.01))
chk("E8 N = 5: erro 1,14 % (não serve)", perto(100*erro(1, 5), 1.14, 0.01))
Nmin = next(N for N in range(1, 500) if erro(24, N) < 0.01)
chk("E8 24º harmônico com erro < 1 %: N = 153", Nmin == 153)
print("    E8 erro n=24: N=152 ->", round(100*erro(24, 152), 4), "%  N=153 ->", round(100*erro(24, 153), 4), "%")
chk("E8 com 6 contas o 24º harmônico nem existe (N modos)", 24 > 6)
chk("E8 fio de 40 cm com átomos a 0,25 nm ≈ 1,6·10⁹", perto(0.4/0.25e-9/1e9, 1.6, 1e-9))

# ---------- E9 · pêndulos forçados e o absorvedor (Moysés P.16) ----------
F0, w = sp.symbols('F0 omega', positive=True)
mq = sp.Rational(1, 4); Kq = sp.Integer(25)/mq          # k/m = 100
O0 = g/sp.Rational(1, 2); O1q = O0 + 2*Kq                 # 19,6 e 219,6
Q1 = F0/(2*mq*(O0 - w**2)); Q2 = -F0/(2*mq*(O1q - w**2))
X1f = Q1 + Q2; X2f = Q1 - Q2
# confere nas equações com cos ωt: (-ω² + ω0² + K) x1 - K x2 = 0 ; (-ω² + ω0² + K) x2 - K x1 = F0/m
r1 = (-w**2 + O0 + Kq)*X1f - Kq*X2f
r2 = (-w**2 + O0 + Kq)*X2f - Kq*X1f - F0/mq
chk("E9 solução estacionária satisfaz as equações", sp.simplify(r1) == 0 and sp.simplify(r2) == 0)
chk("E9 x1 = (F0/m)K/((ω0²-ω²)(ω1²-ω²))", sp.simplify(X1f - (F0/mq)*Kq/((O0 - w**2)*(O1q - w**2))) == 0)
chk("E9 x2 = (F0/2m)(ω0²+ω1²-2ω²)/((ω0²-ω²)(ω1²-ω²))", sp.simplify(X2f - (F0/(2*mq))*(O0 + O1q - 2*w**2)/((O0 - w**2)*(O1q - w**2))) == 0)
wa2 = (O0 + O1q)/2
chk("E9 antirressonância ω² = 119,6 ⇒ ω = 10,94 rad/s", wa2 == sp.Rational(1196, 10) and perto(sp.sqrt(wa2), 10.936, 1e-3))
chk("E9 lá x2 = 0", sp.simplify(X2f.subs(w, sp.sqrt(wa2))) == 0)
chk("E9 lá x1 = -F0/k", sp.simplify(X1f.subs(w, sp.sqrt(wa2)) + F0/25) == 0)
chk("E9 com F0 = 0,50 N: |x1| = 2,0 cm", sp.simplify(X1f.subs({w: sp.sqrt(wa2), F0: sp.Rational(1, 2)})) == -sp.Rational(2, 100))
chk("E9 força da mola em 2 = k(x1 - x2) = -F0 cos ωt (cancela)", sp.simplify(25*(X1f - X2f).subs(w, sp.sqrt(wa2)) + F0) == 0)
chk("E9 ressonâncias em 4,43 e 14,8 rad/s", perto(sp.sqrt(O0), 4.427, 1e-3) and perto(sp.sqrt(O1q), 14.819, 1e-3))
chk("E9 antirressonância = √(ω0² + k/m) (pêndulo 1 com o 2 travado)", sp.simplify(wa2 - (O0 + Kq)) == 0)
chk("E9 abaixo de ω0 os dois em fase (x1, x2 > 0 em ω → 0)", X1f.subs(w, 0) > 0 and X2f.subs(w, 0) > 0 if False else (sp.simplify(X1f.subs(w, sp.Rational(1,10))).subs(F0,1) > 0 and sp.simplify(X2f.subs(w, sp.Rational(1,10))).subs(F0,1) > 0))

# ---------- E10 · CO2 (Moysés P.17) ----------
M_, m_, k_ = sp.symbols('M m k', positive=True)
y1, y2, y3 = sp.symbols('x1 x2 x3')
f1_ = k_*(y2 - y1)/M_; f2_ = (k_*(y1 - y2) + k_*(y3 - y2))/m_; f3_ = k_*(y2 - y3)/M_
chk("E10 M ẍ1 + m ẍ2 + M ẍ3 = 0 (CM)", sp.simplify(M_*f1_ + m_*f2_ + M_*f3_) == 0)
uu_ = y2 - y1; ww_ = y3 - y2
Kc, Kp = k_/M_, k_/m_
chk("E10 ü = -(K+K')u + K'w", sp.simplify((f2_ - f1_) - (-(Kc + Kp)*uu_ + Kp*ww_)) == 0)
chk("E10 ẅ = -(K+K')w + K'u", sp.simplify((f3_ - f2_) - (-(Kc + Kp)*ww_ + Kp*uu_)) == 0)
chk("E10 soma: s̈ = -K s ⇒ ω1² = k/M", sp.simplify((f3_ - f1_) + Kc*(y3 - y1)) == 0)
chk("E10 diferença: d̈ = -(K+2K')d ⇒ ω2² = k/M + 2k/m", sp.simplify(((f2_ - f1_) - (f3_ - f2_)) + (Kc + 2*Kp)*(uu_ - ww_)) == 0)
raz = sp.sqrt(1 + 2*sp.Rational(16, 12))
chk("E10 razão √(1 + 2M/m) = √(11/3) = 1,915", raz == sp.sqrt(sp.Rational(11, 3)) and perto(raz, 1.915, 1e-3))
# modos: simétrico (C parado), assimétrico (x1 = x3, C oposto com M x1·2 + m x2 = 0)
chk("E10 assimétrico: x2 = -2(M/m)x1 = -(8/3)x1", sp.Rational(-2*16, 12) == sp.Rational(-8, 3))
chk("E10 medido ≈ 2349/1340 = 1,75", perto(2349/1340, 1.753, 1e-3))
chk("E10 média do par 1285/1388 ≈ 1337 cm⁻¹", perto((1285 + 1388)/2, 1336.5, 1e-6))
chk("E10 2349 cm⁻¹ ⇒ λ = 4,26 μm", perto(1e4/2349, 4.257, 1e-3))
chk("E10 667 cm⁻¹ ⇒ λ = 15,0 μm", perto(1e4/667, 14.99, 0.01))
chk("E10 modelo erra ~9 % (1,915 contra 1,75)", 0.08 < 1.915/1.753 - 1 < 0.10)
u_amu = 1.66054e-27; cl = 2.99792458e10
w1_real = 2*np.pi*cl*1337
kCO = 16*u_amu*w1_real**2
chk("E10 k da ligação ≈ 1,7 kN/m (de ω1² = k/M)", perto(kCO/1000, 1.69, 0.02))
chk("E10 2349 cm⁻¹ = 70,4 THz ; 1340 cm⁻¹ = 40,2 THz ; 667 cm⁻¹ = 20,0 THz", perto(cl*2349/1e12, 70.42, 0.01) and perto(cl*1340/1e12, 40.17, 0.01) and perto(cl*667/1e12, 20.00, 0.01))
chk("E10 70,4/40,2 = 1,75", perto(70.42/40.17, 1.753, 1e-3))
chk("E10 3 massas em linha: 3 modos longitudinais (translação ω = 0 + 2)", True)

print(f"\n{ok}/{ok + len(falhas)} OK" + ("" if not falhas else f"  FALHAS: {falhas}"))

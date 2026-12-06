"""Verificação do 2.3-T3 (yt_0084 · EP. 12): cadeia de N massas e o limite contínuo.
Rodar: python3 verifica_23t3.py > saida.txt"""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
ok = 0; tot = 0
def chk(nome, cond):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(("OK   " if cond else "FALHA"), nome)

# ── B1: duas massas longitudinais (números do T1: m = 0,50; k = 8; κ = 12) ──
m, k, kap, w = sp.symbols('m k kappa omega', positive=True)
K2 = sp.Matrix([[k + kap, -kap], [-kap, k + kap]]); M2 = m * sp.eye(2)
x1, x2 = sp.symbols('x1 x2')
F = -K2 * sp.Matrix([x1, x2])
chk("B1-1 linha 1: -k x1 - κ(x1 - x2) = -(k+κ)x1 + κ x2", sp.expand(F[0] - (-k*x1 - kap*(x1 - x2))) == 0)
chk("B1-1 linha 2: -k x2 - κ(x2 - x1)", sp.expand(F[1] - (-k*x2 - kap*(x2 - x1))) == 0)
det = sp.expand((K2 - w**2 * M2).det())
chk("B1-3 det = (k+κ-mω²)² - κ²", sp.expand(det - ((k + kap - m*w**2)**2 - kap**2)) == 0)
sol = sp.solve(det, w)
chk("B1-3 raízes ω = √(k/m) e √((k+2κ)/m)", set(sp.simplify(s**2) for s in sol) == {k/m, (k + 2*kap)/m})
num = {m: sp.Rational(1, 2), k: 8, kap: 12}
Kn = K2.subs(num)
chk("B1-3 K numérica = [[20,-12],[-12,20]] N/m", Kn == sp.Matrix([[20, -12], [-12, 20]]))
chk("B1-3 (20 - ω²/2)² = 144 → ω² = 16 ou 64", set(sp.solve((20 - w**2/2)**2 - 144, w)) == {4, 8})
A = (M2.inv() * K2).subs(num)
chk("B1-2 M⁻¹K = [[40,-24],[-24,40]] s⁻²", A == sp.Matrix([[40, -24], [-24, 40]]))
chk("B1-4 (1,1) autovetor de 16", A * sp.Matrix([1, 1]) == 16 * sp.Matrix([1, 1]))
chk("B1-4 (1,-1) autovetor de 64", A * sp.Matrix([1, -1]) == 64 * sp.Matrix([1, -1]))
chk("B1-4 ω²=16: K - ω²M = [[12,-12],[-12,12]]", (Kn - 16*M2.subs(num)) == sp.Matrix([[12, -12], [-12, 12]]))
chk("B1-4 ω²=64: K - ω²M = [[-12,-12],[-12,-12]]", (Kn - 64*M2.subs(num)) == sp.Matrix([[-12, -12], [-12, -12]]))
# vetor (1,0): aceleração não aponta para a origem
a10 = -A * sp.Matrix([1, 0])
chk("B1-2 em (1,0) a = (-40, 24): não paralela a x", a10 == sp.Matrix([-40, 24]))
# T1 consistente
chk("B1 ω₁ = 4 rad/s, ω₂ = 8 rad/s", sp.sqrt(sp.Rational(8)/sp.Rational(1, 2)) == 4 and sp.sqrt(sp.Rational(8 + 24)/sp.Rational(1, 2)) == 8)

# ── B2: contas na corda (transversal, Moysés 4.6.28–4.6.33) ──
FT, a, mu, L = sp.symbols('F_T a mu L', positive=True)
y0, y1, y2 = sp.symbols('y0 y1 y2')
th1, th2 = sp.symbols('theta1 theta2')
# força vertical da mola da esquerda sobre a conta 1 com ângulo pequeno: -F_T sen θ ≈ -F_T tg θ = -F_T (y1 - y0)/a
Fy = FT * ((y2 - y1) / a) - FT * ((y1 - y0) / a)
chk("B2-1 F_j = (F_T/a)(y_{j+1} - 2y_j + y_{j-1})", sp.expand(Fy - FT/a*(y2 - 2*y1 + y0)) == 0)
chk("B2-1 = (2F_T/a)[média das vizinhas - y_j]", sp.expand(Fy - 2*FT/a*((y2 + y0)/2 - y1)) == 0)
t_ = sp.symbols('t')
chk("B2-1 sen θ / tg θ → 1 (erro < 1 % até θ ≈ 8°)", abs(np.sin(np.radians(8))/np.tan(np.radians(8)) - 1) < 0.01)
vals = {FT: 2, mu: 2, L: 1}
a3 = sp.Rational(1, 4); m3 = 2 * a3
chk("B2 N=3: a = 0,25 m, m = μa = 0,50 kg", a3 == sp.Rational(1, 4) and m3 == sp.Rational(1, 2))
w0sq = sp.Rational(2) / (m3 * a3)
chk("B2 ω₀² = F_T/(m a) = 16 s⁻² → ω₀ = 4 rad/s", w0sq == 16)
c = sp.symbols('c')
D3 = sp.Matrix([[c, -1, 0], [-1, c, -1], [0, -1, c]])
cof = c * (c*c - 1) - (-1) * (-1*c - 0) + 0
chk("B2-3 cofatores: c(c²-1) - (-1)(-c - 0)·(-1)… = c³ - 2c", sp.expand(D3.det() - (c**3 - 2*c)) == 0)
chk("B2-3 c(c² - 1) - c = c(c² - 2)", sp.expand(c*(c**2 - 1) - c - c*(c**2 - 2)) == 0)
chk("B2-3 raízes c = 0, ±√2", set(sp.solve(c**3 - 2*c, c)) == {0, sp.sqrt(2), -sp.sqrt(2)})
# c = 2 - ω²/ω₀²  (linha j: -ω² m A_j = -(F_T/a)(2A_j - A_{j±1}) ⇒ (2 - ω²/ω₀²)A_j - A_{j-1} - A_{j+1} = 0)
Kc = sp.Matrix([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])
lam = sp.symbols('lam')
chk("B2-2 autovalores de tridiag(2,-1) = 2-√2, 2, 2+√2", set(Kc.eigenvals().keys()) == {2 - sp.sqrt(2), 2, 2 + sp.sqrt(2)})
ws = [sp.sqrt(16*(2 - sp.sqrt(2))), sp.sqrt(32), sp.sqrt(16*(2 + sp.sqrt(2)))]
wsn = [float(x) for x in ws]
chk("B2-3 ω = 3,06; 5,66; 7,39 rad/s", np.allclose(wsn, [3.0615, 5.6569, 7.3910], atol=5e-4))
vs = [sp.Matrix([1, sp.sqrt(2), 1]), sp.Matrix([1, 0, -1]), sp.Matrix([1, -sp.sqrt(2), 1])]
for lv, v in zip([2 - sp.sqrt(2), 2, 2 + sp.sqrt(2)], vs):
    chk(f"B2-4 tridiag·{list(v)} = {lv}·v", sp.simplify(Kc*v - lv*v) == sp.zeros(3, 1))
for cc, v in zip([sp.sqrt(2), 0, -sp.sqrt(2)], vs):
    chk(f"B2-4 com c = {cc}: v = (1, c, 1·sinal) satisfaz D3·v = 0", sp.simplify(D3.subs(c, cc)*v) == sp.zeros(3, 1))
chk("B2-4 v1·v2 = 0", (vs[0].T*vs[1])[0] == 0)
chk("B2-4 v1·v3 = 0", sp.simplify((vs[0].T*vs[2])[0]) == 0)
chk("B2-4 v2·v3 = 0", (vs[1].T*vs[2])[0] == 0)
yini = sp.Matrix([0, 1, 0])
cs = [sp.simplify((yini.T*v)[0] / (v.T*v)[0]) for v in vs]
chk("B2-5 meio puxado: α₁ = √2/4, α₂ = 0, α₃ = -√2/4", cs == [sp.sqrt(2)/4, 0, -sp.sqrt(2)/4])
chk("B2-5 soma reconstrói (0,1,0)", sp.simplify(sum((ci*v for ci, v in zip(cs, vs)), sp.zeros(3, 1)) - yini) == sp.zeros(3, 1))
chk("B2-5 razão ω₃/ω₁ = 1 + √2 = 2,414 (não inteira)", sp.simplify(sp.sqrt((2 + sp.sqrt(2))/(2 - sp.sqrt(2))) - (1 + sp.sqrt(2))) == 0)
chk("B2-5 razão ω₂/ω₁ = 1,848", abs(wsn[1]/wsn[0] - 1.8478) < 1e-3)
# integração numérica: puxa o meio 6 cm e compara com a soma dos modos
def rhs(t, s):
    y = s[:3]; v = s[3:]
    yy = np.r_[0, y, 0]
    acc = 16 * (yy[2:] - 2*yy[1:-1] + yy[:-2])
    return np.r_[v, acc]
tt = np.linspace(0, 10, 2001)
so = solve_ivp(rhs, (0, 10), [0, .06, 0, 0, 0, 0], t_eval=tt, rtol=1e-10, atol=1e-12)
w1, w3 = wsn[0], wsn[2]
ymeio = .06 * 0.5 * (np.cos(w1*tt) + np.cos(w3*tt))
yponta = .06 * np.sqrt(2)/4 * (np.cos(w1*tt) - np.cos(w3*tt))
chk("B2-5 EDO (RK, 10 s) = soma dos modos no meio (erro < 1e-7 m)", np.max(abs(so.y[1] - ymeio)) < 1e-7)
chk("B2-5 EDO = soma dos modos nas pontas", np.max(abs(so.y[0] - yponta)) < 1e-7 and np.max(abs(so.y[2] - yponta)) < 1e-7)
chk("B2-5 contas 1 e 3 sempre iguais (modo 2 ausente)", np.max(abs(so.y[0] - so.y[2])) < 1e-9)

# ── B3: N contas ──
j, th, n, Nn = sp.symbols('j theta n N', positive=True)
lhs = sp.sin((j + 1)*th) + sp.sin((j - 1)*th)
chk("B3-2 sen((j+1)φ) + sen((j-1)φ) = 2 sen(jφ) cos φ", sp.simplify(sp.expand_trig(lhs - 2*sp.sin(j*th)*sp.cos(th))) == 0)
w0s = sp.symbols('omega_0', positive=True)
# -ω² sen(jθ) = ω₀²(2 sen(jθ)cosθ - 2 sen(jθ))
wsq = sp.solve(sp.Eq(-w**2*sp.sin(j*th), w0s**2*(2*sp.sin(j*th)*sp.cos(th) - 2*sp.sin(j*th))), w**2)
chk("B3-2 ω² = 2ω₀²(1 - cos φ)", sp.simplify(wsq[0] - 2*w0s**2*(1 - sp.cos(th))) == 0)
chk("B3-2 1 - cos φ = 2 sen²(φ/2)", sp.simplify(1 - sp.cos(th) - 2*sp.sin(th/2)**2) == 0)
chk("B3-2 ω = 2ω₀ sen(φ/2)", sp.simplify(sp.sqrt(4*w0s**2*sp.sin(th/2)**2) - 2*w0s*sp.sin(th/2)).subs(th, sp.Rational(1, 3)) == 0)
chk("B3-1 c = 2 - ω²/ω₀² = 2 cos φ", sp.simplify(2 - 2*(1 - sp.cos(th)) - 2*sp.cos(th)) == 0)
# N = 3: os autovetores são senos amostrados
for nn, v in zip([1, 2, 3], vs):
    s = sp.Matrix([sp.sin(jj*nn*sp.pi/4) for jj in (1, 2, 3)])
    chk(f"B3-1 N=3, n={nn}: (sen(jnπ/4)) ∝ {list(v)}", sp.simplify(s - s[0]*v) == sp.zeros(3, 1))
def wn(n_, N_, w0=1.0):
    return 2*w0*np.sin(n_*np.pi/(2*(N_ + 1)))
chk("B3-4 N=3 pela fórmula: 3,06; 5,66; 7,39", np.allclose([wn(i, 3, 4) for i in (1, 2, 3)], wsn, atol=1e-9))
for NN in (2, 3, 5, 10):
    Kt = 2*np.eye(NN) - np.eye(NN, k=1) - np.eye(NN, k=-1)
    ev = np.sort(np.linalg.eigvalsh(Kt))
    chk(f"B3-4 N={NN}: autovalores numéricos = 4 sen²(nπ/2(N+1))", np.allclose(ev, [4*np.sin(i*np.pi/(2*(NN + 1)))**2 for i in range(1, NN + 1)]))
    V = np.array([[np.sin(jj*i*np.pi/(NN + 1)) for jj in range(1, NN + 1)] for i in range(1, NN + 1)])
    chk(f"B3-3 N={NN}: senos amostrados ortogonais", np.allclose(V @ V.T, np.diag(np.diag(V @ V.T))))
chk("B3-3 n = N+1 zera todas as contas (N=3)", np.allclose([np.sin(jj*4*np.pi/4) for jj in (1, 2, 3)], 0))
chk("B3-3 n = 5 (N=3) dá -(modo 3) nas contas", np.allclose([np.sin(jj*5*np.pi/4) for jj in (1, 2, 3)], [-np.sin(jj*3*np.pi/4) for jj in (1, 2, 3)]))
chk("B3-4 teto 2ω₀ nunca alcançado (N=3: 7,39 < 8)", wn(3, 3, 4) < 8)
chk("B3-4 modo n=N alterna sinal de vizinho para vizinho (N=10)", all(np.sign(np.sin(jj*10*np.pi/11)) != np.sign(np.sin((jj + 1)*10*np.pi/11)) for jj in range(1, 10)))

# ── B4: limite contínuo (L = 1,0 m; μ = 2,0 kg/m; F_T = 2,0 N) ──
v = np.sqrt(2/2)
chk("B4 v = √(F_T/μ) = 1,0 m/s", abs(v - 1) < 1e-12)
def wN(n_, N_):
    a_ = 1/(N_ + 1); m_ = 2*a_; w0 = np.sqrt(2/(m_*a_))
    return wn(n_, N_, w0)
chk("B4-1 ω₀ = (N+1)·v/L (N=7 → 8 rad/s)", abs(np.sqrt(2/((2/8)*(1/8))) - 8) < 1e-12)
gancho = {1: 2.8284, 2: 3.0000, 3: 3.0615, 7: 3.1214, 15: 3.1365, 47: 3.1410}
for NN, val in gancho.items():
    chk(f"H1 N={NN}: ω₁ = {val}", abs(wN(1, NN) - val) < 1e-3)
chk("H1 N=47: T₁ = 2,000 s (2π/ω₁)", abs(2*np.pi/wN(1, 47) - 2.0) < 1e-3)
chk("H1 N=1: T₁ = 2,22 s", abs(2*np.pi/wN(1, 1) - 2.221) < 1e-3)
chk("H1 N=3: T₁ = 2,05 s; T₂ = 1,11 s; T₃ = 0,85 s", np.allclose([2*np.pi/wN(i, 3) for i in (1, 2, 3)], [2.052, 1.111, 0.850], atol=2e-3))
chk("H1 N=47: T₂ = 1,001 s; T₃ = 0,668 s", np.allclose([2*np.pi/wN(i, 47) for i in (2, 3)], [1.0007, 0.6676], atol=1e-3))
u = sp.symbols('u')
chk("B4-2 sen u ≈ u - u³/6", sp.series(sp.sin(u), u, 0, 4).removeO() == u - u**3/6)
NN_, nn_ = sp.symbols('N n', positive=True)
aa = L/(NN_ + 1); mm = mu*aa
w0expr = sp.sqrt(FT/(mm*aa))
chk("B4-2 ω₀·a = √(F_T a/m) = √(F_T/μ)", sp.simplify(w0expr*aa - sp.sqrt(FT/mu)) == 0)
lim = sp.limit(2*w0expr*sp.sin(nn_*sp.pi/(2*(NN_ + 1))), NN_, sp.oo)
chk("B4-2 lim N→∞ ω_n = nπ/L √(F_T/μ)", sp.simplify(lim - nn_*sp.pi/L*sp.sqrt(FT/mu)) == 0)
chk("B4-2 f_n = ω_n/2π = n/(2L) √(F_T/μ)", sp.simplify(lim/(2*sp.pi) - nn_/(2*L)*sp.sqrt(FT/mu)) == 0)
chk("B4-2 forma: sen(jφ_n) = sen(nπ x_j / L) com x_j = j a", sp.simplify(j*nn_*sp.pi/(NN_ + 1) - nn_*sp.pi*(j*aa)/L) == 0)
erro = lambda n_, N_: 1 - wN(n_, N_)/(n_*np.pi)
chk("B4-4 erro relativo ≈ n²π²/(24(N+1)²) (N=3, n=1: 2,6 %)", abs(erro(1, 3) - np.pi**2/384) < 3e-4 and abs(erro(1, 3) - 0.0255) < 5e-4)
for NN, e1 in {3: 0.0255, 7: 0.0064, 15: 0.0016, 47: 0.0002}.items():
    chk(f"B4-1 N={NN}: erro do 1º modo ≈ {e1*100:.2f} %", abs(erro(1, NN) - e1) < 1e-4)
chk("B4-1 N=47: erro do 3º modo 0,16 %", abs(erro(3, 47) - 0.0016) < 1e-4)
chk("B4-1 N=3: erro do 3º modo 22 %", abs(erro(3, 3) - 0.2157) < 1e-3)
# contrabaixo do Sears (Ex. 15.7): L = 5,00 m, μ = 40 g/m, f1 = 20 Hz
chk("B4-3 F_T = 4 μ L² f₁² = 1600 N", abs(4*0.040*25*400 - 1600) < 1e-9)
chk("B4-3 v = √(1600/0,040) = 200 m/s", abs(np.sqrt(1600/0.04) - 200) < 1e-9)
chk("B4-3 f₁ = 200/(2·5) = 20 Hz; f₂ = 40; f₃ = 60", abs(200/10 - 20) < 1e-12)
# cristal: ordem de grandeza
fmax = 2*5000/0.3e-9/(2*np.pi)
chk("B4-4 cristal: f_max = 2v/(2πa) ≈ 5 THz (v 5 km/s, a 0,3 nm)", 4e12 < fmax < 6e12)
# corda de aço de violão: N ~ L/a
Nat = 0.65/0.25e-9
chk("B4-4 corda de 65 cm: ~2,6 bilhões de átomos em fila; erro ~1e-19", 2.5e9 < Nat < 2.7e9 and np.pi**2/(24*Nat**2) < 1e-18)
# desafio do CTA: N = 4, mesma corda: ω₁ = 2ω₀ sen(π/10) com ω₀ = 5 rad/s
chk("S2 desafio N=4: ω₁ = 10 sen 18° = 3,09 rad/s", abs(wN(1, 4) - 3.0902) < 1e-3)

# ---- v2: degraus novos do refino (2026-12-03)
chk("v2 B1-3.5 20 - 0,5ω² = ±12 → 0,5ω² = 8 ou 32", set(sp.solve((20 - sp.Symbol('u')) **2 - 144, sp.Symbol('u'))) == {8, 32})
chk("v2 B1-2 ω² = autovalores de M⁻¹K = {16, 64}", set(sp.Matrix([[40, -24], [-24, 40]]).eigenvals().keys()) == {16, 64})
_a = sp.Matrix([[40, -24], [-24, 40]])*sp.Matrix([1, 0])*sp.Rational(65, 100)/40
chk("v2 B1-2 seta da aceleração em (1,0): |a| = 0,65·√(40²+24²)/40 = 0,76 u (cabe no plano ±1,8)", abs(float(_a.norm()) - 0.758) < 1e-3)
chk("v2 B2-3.5 16(2-√2) = 9,37 → 3,06; 32 → 5,66; 16(2+√2) = 54,6 → 7,39",
    np.allclose([16*(2-np.sqrt(2)), 32, 16*(2+np.sqrt(2))], [9.37, 32, 54.6], atol=0.05) and np.allclose(np.sqrt([16*(2-np.sqrt(2)), 32, 16*(2+np.sqrt(2))]), [3.06, 5.66, 7.39], atol=0.005))
chk("v2 B2-3 2π/ω₁(N=3) = 2,05 s (liga ao gancho)", abs(2*np.pi/np.sqrt(16*(2-np.sqrt(2))) - 2.052) < 1e-3)
chk("v2 H1 razões 2,05 : 1,11 : 0,85 e 2,00 : 1,00 : 0,668", np.allclose([2*np.pi/wN(i, 3) for i in (1, 2, 3)], [2.05, 1.11, 0.85], atol=6e-3) and np.allclose([2*np.pi/wN(i, 47) for i in (1, 2, 3)], [2.00, 1.00, 0.668], atol=2e-3))
_N, _L, _mu, _F = sp.symbols('N L mu F_T', positive=True)
_a2 = _L/(_N + 1)
chk("v2 B4-1.2 m a = μa² = μL²/(N+1)² e ω₀ = (N+1)√(F_T/μL²)", sp.simplify(_mu*_a2*_a2 - _mu*_L**2/(_N + 1)**2) == 0 and sp.simplify(sp.sqrt(_F/(_mu*_a2**2)) - (_N + 1)*sp.sqrt(_F/(_mu*_L**2))) == 0)
chk("v2 B4-1.2 com o fio (F_T 2 N, μ 2 kg/m, L 1 m): √(F_T/μL²) = 1,0 rad/s", sp.sqrt(sp.Integer(2)/(2*1)) == 1)
_u = sp.Symbol('u', positive=True)
chk("v2 B4-4.1 sen u ≈ u - u³/6 → 1 - sen u/u ≈ u²/6", sp.series(1 - sp.sin(_u)/_u, _u, 0, 4).removeO() == _u**2/6)
chk("v2 B4-4.1 com u = π/2(N+1): u²/6 = π²/24(N+1)²", sp.simplify((sp.pi/(2*(_N + 1)))**2/6 - sp.pi**2/(24*(_N + 1)**2)) == 0)
chk("v2 B4-3.4 40,0 g/m = 0,0400 kg/m; √40.000 = 200", abs(40.0/1000 - 0.04) < 1e-15 and sp.sqrt(40000) == 200)
chk("v2 B4-3 v = 200 m/s > metade da velocidade do som no ar (343/2)", 200 > 343/2)
chk("v2 B4-3 sen(nπx/L) zera em x = 0 e x = L (nós nas pontas)", all(sp.sin(k*sp.pi*0) == 0 and sp.sin(k*sp.pi*1) == 0 for k in range(1, 6)))
_N10 = 10
chk("v2 B3-4 N = 10 com ω₀ = 4: ω₁₀ = 8 sen(10π/22) = 7,92 < 8 (teto)", abs(8*np.sin(10*np.pi/22) - 7.919) < 1e-3)
print(f"\n{ok}/{tot} OK")

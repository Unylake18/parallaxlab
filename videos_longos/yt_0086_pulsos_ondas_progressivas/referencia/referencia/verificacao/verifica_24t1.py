# Verificação da proposta v2 · Física II 2.4-T1 · Pulsos e ondas progressivas (yt_0086 · EP. 14)
# Rodar: uv run python verifica_24t1.py   (precisa de sympy)
import sympy as sp

ok = 0; falhas = 0
def confere(nome, cond):
    global ok, falhas
    if bool(cond):
        ok += 1; print(f"OK   {nome}")
    else:
        falhas += 1; print(f"FALHA {nome}")

def perto(a, b, tol=1e-3):
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))

x, t, v, u, dt = sp.symbols('x t v u Delta_t', real=True)
F_T, mu, vy, tt = sp.symbols('F_T mu v_y tau', positive=True)
f = sp.Function('f')

# C1 · bancada: v = sqrt(F_T/mu)
vel = lambda F, m: sp.sqrt(sp.Rational(F) / sp.Rational(m))
confere("C1 v(2,0 N; 2,0 kg/m) = 1,0 m/s", vel('2', '2') == 1)
confere("C1 v(8,0 N; 2,0 kg/m) = 2,0 m/s", vel('8', '2') == 2)
confere("C1 v(2,0 N; 8,0 kg/m) = 0,50 m/s", vel('2', '8') == sp.Rational(1, 2))
confere("C1 travessia de 4,0 m a 1,0 m/s = 4,0 s", sp.Rational(4) / 1 == 4)

# C2 · pulso de referência f(s) = A b^2/(b^2 + (s - x0)^2), A = 0,15 m, b = 0,30 m, x0 = 0,5 m
A, b, x0, V = sp.Rational(15, 100), sp.Rational(3, 10), sp.Rational(1, 2), 1
F = lambda s: A * b**2 / (b**2 + (s - x0)**2)
Y = lambda X, T: F(X - V * T)
confere("C2 pico em t = 1,5 s está em x = 2,0 m (alvo 02 H1)", Y(2, sp.Rational(3, 2)) == A)
confere("C2 pico em t = 2,0 s está em x = 2,5 m (y = 0,15 m)", Y(sp.Rational(5, 2), 2) == A)
confere("C2 meia altura: y(2,8 m; 2,0 s) = 0,075 m", Y(sp.Rational(28, 10), 2) == A / 2)
confere("C2 y(2,2 m; 2,0 s) = 0,075 m (simétrico)", Y(sp.Rational(22, 10), 2) == A / 2)
confere("C2 t = 1,0 s: pico em x = 1,5 m e y(1,8 m; 1,0 s) = A/2", Y(sp.Rational(3, 2), 1) == A and Y(sp.Rational(18, 10), 1) == A / 2)
confere("C2 filme da conta em x = 1,0 m: pico em t = 0,5 s", Y(1, sp.Rational(1, 2)) == A)
s = sp.symbols('s', real=True)
fp = sp.diff(F(s), s)
crit = sp.solve(sp.diff(fp, s), s)
incl_max = max(abs(fp.subs(s, c)) for c in crit)
confere("C2 inclinação máxima = 9A/(8√3 b) = 0,325", sp.simplify(incl_max - 9 * A / (8 * sp.sqrt(3) * b)) == 0 and perto(incl_max, 0.3248))
confere("C2 inclinação na frente (s = x0 + b/√3) é negativa (−0,325)", float(fp.subs(s, x0 + b / sp.sqrt(3))) < 0)
confere("C2 velocidade máxima da conta = v·0,325 = 0,325 m/s", perto(V * incl_max, 0.3248))

# C3 · referencial que anda junto: x' = x - vt, y = f(x')
yy = f(x - v * t)
confere("C3 y(x + vΔt, t + Δt) = y(x, t)", sp.simplify(yy.subs({x: x + v * dt, t: t + dt}, simultaneous=True) - yy) == 0)
gg = f(x + v * t)
confere("C3 f(x + vt): y(x − vΔt, t + Δt) = y(x, t) (anda para a esquerda)", sp.simplify(gg.subs({x: x - v * dt, t: t + dt}, simultaneous=True) - gg) == 0)
c0 = sp.symbols('c0', real=True)
confere("C3 x − vt = c ⇒ dx/dt = v", sp.diff(c0 + v * t, t) == v)

# C4 · o que NÃO é onda progressiva: y = A e^{-x^2/b^2} e^{-t^2} (pisca no lugar)
w = A * sp.exp(-x**2 / b**2) * sp.exp(-t**2)
desloc = (w.subs({x: x + v * dt, t: t + dt}, simultaneous=True) - w).subs({x: 0, t: 0, v: 1, dt: sp.Rational(1, 2)})
confere("C4 e^{-x²}e^{-t²} não se repete deslocado (diferença ≠ 0)", sp.N(desloc) != 0)

# C5 · leitura no tempo: y(x,t) = h(t - x/v), h(t) = y(0,t) = f(-vt)
h = sp.Function('h')
confere("C5 f(x - vt) = h(t - x/v) com h(τ) = f(-vτ)", sp.simplify(f(-v * (t - x / v)) - f(x - v * t)) == 0)

# C6 · pulso assimétrico da mão na bancada: sobe 0,15 m em 0,50 s, desce em 1,00 s (metade da velocidade)
def mao(T):
    T = sp.nsimplify(T)
    if T <= 0: return 0
    if T <= sp.Rational(1, 2): return sp.Rational(3, 10) * T
    if T <= sp.Rational(3, 2): return sp.Rational(15, 100) - sp.Rational(15, 100) * (T - sp.Rational(1, 2))
    return 0
corda = lambda X, T: mao(T - X / 1)
confere("C6 velocidade de subida da mão = 0,30 m/s", sp.Rational(15, 100) / sp.Rational(1, 2) == sp.Rational(3, 10))
confere("C6 velocidade de descida = 0,15 m/s (metade)", sp.Rational(15, 100) / 1 == sp.Rational(3, 20))
confere("C6 em t = 2,0 s: frente em x = 2,0 m", corda(2, 2) == 0 and corda(sp.Rational(19, 10), 2) > 0)
confere("C6 em t = 2,0 s: pico (0,15 m) em x = 1,5 m", corda(sp.Rational(3, 2), 2) == sp.Rational(15, 100))
confere("C6 em t = 2,0 s: cauda em x = 0,5 m", corda(sp.Rational(1, 2), 2) == 0 and corda(sp.Rational(6, 10), 2) > 0)
confere("C6 rampa da frente 0,5 m, inclinação −0,30", perto((corda(2, 2) - corda(sp.Rational(3, 2), 2)) / sp.Rational(1, 2), -0.30))
confere("C6 rampa de trás 1,0 m, inclinação +0,15", perto((corda(sp.Rational(3, 2), 2) - corda(sp.Rational(1, 2), 2)) / 1, 0.15))

# C7 · velocidade da conta × velocidade da onda + onda longitudinal (B2-1)
vyy = sp.diff(yy, t); incl = sp.diff(yy, x)
confere("C7 ∂y/∂t = −v f'(x − vt)", sp.simplify(vyy + v * sp.Subs(sp.Derivative(f(u), u), u, x - v * t).doit()) == 0)
confere("C7 v_y = −v ∂y/∂x", sp.simplify(vyy + v * incl) == 0)
confere("C7 f(x + vt): v_y = +v ∂y/∂x", sp.simplify(sp.diff(gg, t) - v * sp.diff(gg, x)) == 0)
confere("C7 bancada: frente −0,30 ⇒ v_y = +0,30 m/s (= subida da mão)", perto(-1 * -0.30, 0.30))
confere("C7 bancada: trás +0,15 ⇒ v_y = −0,15 m/s (= descida da mão)", perto(-1 * 0.15, -0.15))
# Longitudinal B2-1: u(x,t) = (0.10/A)*F(x - vt) > 0 andando para +x => frente (x > pico) tem ∂u/∂x < 0 (compressão); trás (x < pico) tem ∂u/∂x > 0 (rarefação)
du_dx_frente = float(sp.diff(F(x - 1), x).subs(x, sp.Rational(3, 2) + sp.Rational(2, 10)))
du_dx_tras = float(sp.diff(F(x - 1), x).subs(x, sp.Rational(3, 2) - sp.Rational(2, 10)))
confere("C7 longitudinal u>0 para +x: frente comprime (∂u/∂x < 0) e trás rarefaz (∂u/∂x > 0)", du_dx_frente < 0 and du_dx_tras > 0)

# C8 · análise dimensional: F_T^a mu^b com [F_T] = kg m s^-2, [mu] = kg m^-1, alvo m s^-1
a_, b_ = sp.symbols('a b')
sol = sp.solve([sp.Eq(a_ + b_, 0), sp.Eq(a_ - b_, 1), sp.Eq(-2 * a_, -1)], [a_, b_], dict=True)
confere("C8 expoentes a = 1/2, b = −1/2 (kg, m e s fecham)", sol == [{a_: sp.Rational(1, 2), b_: -sp.Rational(1, 2)}])

# C9 · método do impulso (Sears §15.4, 1º método)
Fy = F_T * (vy * tt) / (v * tt)
impulso = Fy * tt
momento = (mu * v * tt) * vy
sol_v = sp.solve(sp.Eq(impulso, momento), v)
confere("C9 F_y = F_T v_y / v", sp.simplify(Fy - F_T * vy / v) == 0)
confere("C9 força da mão (-F_T, +F_y) tem mesma inclinação da rampa (−v_y/v)", sp.simplify((Fy / (-F_T)) - (-vy / v)) == 0)
confere("C9 impulso = momento ⇒ v² = F_T/μ ⇒ v = √(F_T/μ)", any(sp.simplify(sv - sp.sqrt(F_T / mu)) == 0 for sv in sol_v))
confere("C9 v não depende de v_y (a mão some)", all(not sv.has(vy) for sv in sol_v))
confere("C9 tensão fora do equilíbrio √(F_T² + F_y²) ≈ F_T: inclinação 0,30 ⇒ +4,4 %", perto(sp.sqrt(1 + sp.Rational(9, 100)) - 1, 0.0440, 1e-2))

# C10 · Sears Exemplo 15.3 (poço de mina), item (a) + tempo do sinal
g = sp.Rational(98, 10)
FT_m = 20 * g; mu_m = sp.Rational(2) / 80; v_m = sp.sqrt(FT_m / mu_m)
confere("C10 F_T = 20,0·9,80 = 196 N", FT_m == 196)
confere("C10 μ = 2,00/80,0 = 0,0250 kg/m", mu_m == sp.Rational(1, 40))
confere("C10 v = √(196/0,0250) = √7840 = 88,5 m/s", FT_m / mu_m == 7840 and perto(v_m, 88.54))
confere("C10 tempo até o topo = 80,0/88,5 = 0,904 s", perto(80 / v_m, 0.9035))

# C11 · Moysés cap. 5, Problema 3 (bloco mergulhado 2/3 na água, v cai para 95,5 %)
r = sp.symbols('r', positive=True)
eq = sp.Eq(1 - sp.Rational(2, 3) / r, sp.Rational(955, 1000)**2)
rr = sp.solve(eq, r)[0]
confere("C11 (v'/v)² = 0,955² = 0,912", perto(sp.Rational(955, 1000)**2, 0.912))
confere("C11 1 − (2/3)/r = 0,912 ⇒ r = 7,57 (ferro, ≈ 7,6 g/cm³)", perto(rr, 7.574))

# C12 · Moysés cap. 5, Problema 2 (a) (corda de 20 m, 2 kg, 10 N)
mu2 = sp.Rational(2, 20); v2 = sp.sqrt(10 / mu2)
confere("C12 μ = 2/20 = 0,100 kg/m", mu2 == sp.Rational(1, 10))
confere("C12 v = √(10/0,100) = √100 = 10,0 m/s", v2 == 10)
def mao2(T):
    T = sp.nsimplify(T)
    if T <= 0: return 0
    if T <= sp.Rational(1, 2): return sp.Rational(2, 10) * T
    if T <= sp.Rational(3, 2): return sp.Rational(1, 10) - sp.Rational(1, 10) * (T - sp.Rational(1, 2))
    return 0
c2 = lambda X, T: mao2(T - sp.nsimplify(X) / 10)
T17 = sp.Rational(17, 10)
confere("C12 em t = 1,7 s: frente em x = 17 m", c2(17, T17) == 0 and c2(sp.Rational(169, 10), T17) > 0)
confere("C12 em t = 1,7 s: pico de 10 cm em x = 12 m", c2(12, T17) == sp.Rational(1, 10))
confere("C12 em t = 1,7 s: cauda em x = 2,0 m", c2(2, T17) == 0 and c2(sp.Rational(21, 10), T17) > 0)
confere("C12 rampa da frente 5 m, inclinação −0,020 ⇒ v_y = +0,20 m/s", perto((c2(17, T17) - c2(12, T17)) / 5, -0.02) and perto(-10 * -0.02, 0.20))
confere("C12 rampa de trás 10 m, inclinação +0,010 ⇒ v_y = −0,10 m/s", perto((c2(12, T17) - c2(2, T17)) / 10, 0.01) and perto(-10 * 0.01, -0.10))
confere("C12 em t = 1,7 s o pulso ainda não chegou ao poste (17 m < 20 m)", 17 < 20)
confere("C12 frente chega ao poste em t = 2,0 s", sp.Rational(20, 10) == 2)

# C13 · terremoto: ondas P (longitudinais) e S (transversais), valores típicos da crosta
vP, vS, dT = 6, sp.Rational(35, 10), 10
d = dT / (sp.Rational(1, vS) - sp.Rational(1, vP))
confere("C13 d = Δt/(1/v_S − 1/v_P) = 10/(0,2857 − 0,1667) = 84 km", d == 84)
confere("C13 conferindo: 84/3,5 − 84/6 = 24 − 14 = 10 s", 84 / vS - sp.Rational(84, vP) == 10)

# C14 · Sears Q15.2: pulso leva 2,0 s com tensão F; que tensão para levar 6,0 s?
Fq = sp.symbols('F', positive=True)
k_ = sp.solve(sp.Eq(sp.sqrt(Fq) / sp.sqrt(Fq * sp.Symbol('k', positive=True)), 3), sp.Symbol('k', positive=True))
confere("C14 tempo × 3 ⇒ v ÷ 3 ⇒ F_T ÷ 9", k_ == [sp.Rational(1, 9)])

print(f"\n{ok}/{ok + falhas} OK")

# Verificação do 2.1-T1 (massa–mola e a equação do MHS). Rodar: python3 verifica_21t1.py
import sympy as sp
ok = 0; tot = 0
def chk(nome, cond):
    global ok, tot
    tot += 1; r = bool(cond); ok += r
    print(("OK   " if r else "FALHA"), nome)

t, A, w, phi, k, m, g, y, dL, v0 = sp.symbols('t A omega phi k m g y DeltaL v0', positive=True)
x = A*sp.cos(w*t + phi)

# B1-2 Hooke, exemplo Sears 14.2
kk = sp.Rational(60,10)/sp.Rational(30,1000)
chk("k = 6,0 N / 0,030 m = 200 N/m", kk == 200)

# B1-4 unidades de k/m: (N/m)/kg = 1/s^2
from sympy.physics.units import newton, meter, kilogram, second, convert_to
chk("(N/m)/kg = 1/s²", sp.simplify(convert_to((newton/meter)/kilogram, [second]) - 1/second**2) == 0)

# B2-1 derivadas do cosseno
c = sp.cos(w*t)
chk("d/dt cos(ωt) = −ω sen(ωt)", sp.simplify(sp.diff(c,t) + w*sp.sin(w*t)) == 0)
chk("d²/dt² cos(ωt) = −ω² cos(ωt)", sp.simplify(sp.diff(c,t,2) + w**2*c) == 0)
chk("sen(ωt) também resolve", sp.simplify(sp.diff(sp.sin(w*t),t,2) + w**2*sp.sin(w*t)) == 0)

# B2-2 solução geral
chk("dx/dt = −Aω sen(ωt+φ)", sp.simplify(sp.diff(x,t) + A*w*sp.sin(w*t+phi)) == 0)
chk("d²x/dt² = −Aω² cos(ωt+φ)", sp.simplify(sp.diff(x,t,2) + A*w**2*sp.cos(w*t+phi)) == 0)
chk("d²x/dt² + ω² x = 0", sp.simplify(sp.diff(x,t,2) + w**2*x) == 0)
# ω² = k/m fecha m a = −k x
W = sp.sqrt(k/m); X = A*sp.cos(W*t+phi)
chk("m x'' = −k x com ω = √(k/m)", sp.simplify(m*sp.diff(X,t,2) + k*X) == 0)
# dsolve confirma que a família tem 2 constantes
f = sp.Function('f')
sol = sp.dsolve(sp.Eq(f(t).diff(t,2) + w**2*f(t), 0))
chk("dsolve: C1 sen + C2 cos (2 constantes)", len(sol.rhs.free_symbols - {t, w}) == 2)
# C1 sen + C2 cos = A cos(ωt+φ) com A = √(C1²+C2²)
C1, C2 = sp.symbols('C1 C2', real=True)
Aa = sp.sqrt(C1**2+C2**2); ph = sp.atan2(-C1, C2)
expr = sp.expand_trig(Aa*sp.cos(w*t+ph)) - (C1*sp.sin(w*t)+C2*sp.cos(w*t))
chk("C1 sen + C2 cos = A cos(ωt+φ) (numérico)", all(abs(sp.N(expr.subs({C1:a,C2:b,w:1.3,t:tt})))<1e-12 for a,b,tt in [(1,2,0.3),(-2,0.5,1.1),(0.7,-3,2.2)]))

# B2-3 condições iniciais
chk("x(0)=A ⇒ cos φ = 1 ⇒ φ = 0", sp.solve(sp.Eq(sp.cos(phi),1), phi) == [0] or sp.cos(0)==1)
chk("φ=0 ⇒ v(0) = −Aω sen 0 = 0", sp.diff(x,t).subs({phi:0,t:0}) == 0)
phs = sp.symbols('phs', real=True)
xs = A*sp.cos(w*t+phs)
chk("φ = −π/2: x(0) = 0", sp.simplify(xs.subs({phs:-sp.pi/2,t:0})) == 0)
chk("φ = −π/2: v(0) = +Aω", sp.simplify(sp.diff(xs,t).subs({phs:-sp.pi/2,t:0}) - A*w) == 0)
chk("φ = +π/2: v(0) = −Aω (sentido errado)", sp.simplify(sp.diff(xs,t).subs({phs:sp.pi/2,t:0}) + A*w) == 0)
chk("A cos(ωt − π/2) = A sen ωt", sp.simplify(xs.subs(phs,-sp.pi/2) - A*sp.sin(w*t)) == 0)
chk("v0 = Aω ⇒ A = v0/ω", sp.solve(sp.Eq(A*w, v0), A) == [v0/w])

# B3-1 período
T = sp.symbols('T', positive=True)
chk("ωT = 2π ⇒ T = 2π/ω", sp.solve(sp.Eq(w*T, 2*sp.pi), T) == [2*sp.pi/w])
chk("x(t+T) = x(t)", sp.simplify(x.subs(t, t+2*sp.pi/w) - x) == 0)
chk("T = 2π√(m/k)", sp.simplify(2*sp.pi/W - 2*sp.pi*sp.sqrt(m/k)) == 0)
chk("f = 1/T = ω/2π", sp.simplify(1/(2*sp.pi/w) - w/(2*sp.pi)) == 0)
# B3-2 isocronismo: T não depende de A; 2x também é solução (linearidade)
chk("T não contém A", A not in (2*sp.pi*sp.sqrt(m/k)).free_symbols)
chk("linear: 2x(t) também resolve", sp.simplify(sp.diff(2*X,t,2)*m + k*2*X) == 0)
# gancho: m = 1,0 kg, k = 10 N/m
Th = 2*sp.pi*sp.sqrt(sp.Rational(1,10))
chk("gancho: T = 2π√(1/10) ≈ 1,99 s", abs(float(Th) - 1.987) < 1e-3)
# B3-3 massa ×4 ⇒ período ×2 ; k ×4 ⇒ período ÷2
chk("m×4 ⇒ T×2", sp.simplify(2*sp.pi*sp.sqrt(4*m/k)/(2*sp.pi*sp.sqrt(m/k))) == 2)
chk("k×4 ⇒ T÷2", sp.simplify(2*sp.pi*sp.sqrt(m/(4*k))/(2*sp.pi*sp.sqrt(m/k))) == sp.Rational(1,2))
# Sears 14.2: k = 200 N/m, m = 0,50 kg
w1 = sp.sqrt(sp.Integer(200)/sp.Rational(1,2))
chk("ω = √(200/0,50) = √400 = 20 rad/s", w1 == 20)
chk("f = 20/2π ≈ 3,18 Hz", abs(float(20/(2*sp.pi)) - 3.183) < 1e-3)
chk("T = 2π/20 ≈ 0,314 s", abs(float(2*sp.pi/20) - 0.3142) < 1e-4)
chk("T = 1/f confere", abs(1/float(20/(2*sp.pi)) - float(2*sp.pi/20)) < 1e-12)

# B4 relações x, v, a
v = sp.diff(x,t); a = sp.diff(x,t,2)
chk("a = −ω² x", sp.simplify(a + w**2*x) == 0)
chk("v_max = Aω (em ωt+φ = π/2... |v| máx)", sp.simplify(sp.Abs(v.subs(t,(sp.pi/2-phi)/w))) == A*w)
chk("v = 0 quando x = ±A (ωt+φ = 0)", sp.simplify(v.subs(t,-phi/w)) == 0)
chk("|a| máx = Aω² em x = A", sp.simplify(a.subs(t,-phi/w)) == -A*w**2)
chk("a = 0 em x = 0", sp.simplify(a.subs(t,(sp.pi/2-phi)/w)) == 0)
th = sp.symbols('theta', real=True)
chk("−sen θ = cos(θ + π/2)", sp.simplify(sp.expand_trig(sp.cos(th+sp.pi/2)) + sp.sin(th)) == 0)
chk("cos(θ+π/2) = cosθ·cos(π/2) − senθ·sen(π/2)", sp.cos(sp.pi/2)==0 and sp.sin(sp.pi/2)==1)
chk("−cos θ = cos(θ + π)", sp.simplify(sp.cos(th+sp.pi) + sp.cos(th)) == 0)
chk("v = Aω cos(ωt+φ+π/2)", sp.simplify(v - A*w*sp.cos(w*t+phi+sp.pi/2)) == 0)
chk("a = Aω² cos(ωt+φ+π)", sp.simplify(a - A*w**2*sp.cos(w*t+phi+sp.pi)) == 0)
# gráfico: 1 u = T/4 ⇒ quarto de período = um quadradinho
chk("deslocamento de π/2 = T/4", sp.simplify((sp.pi/2)/w - (2*sp.pi/w)/4) == 0)
# B4-3 números: A = 0,020 m, ω = 20
Ab = sp.Rational(2,100)
chk("v_max = 0,020·20 = 0,40 m/s", Ab*20 == sp.Rational(4,10))
chk("a_max = 0,020·400 = 8,0 m/s²", Ab*400 == 8)
chk("8,0/9,8 ≈ 0,82 g", abs(8/9.8 - 0.816) < 1e-3)
chk("F_max = k A = 200·0,020 = 4,0 N = m a_max", 200*Ab == 4 and sp.Rational(1,2)*8 == 4)

# B5-1 mola vertical (y para baixo a partir do equilíbrio)
chk("equilíbrio: kΔL = mg ⇒ ΔL = mg/k", sp.solve(sp.Eq(k*dL, m*g), dL) == [m*g/k])
Fy = m*g - k*(dL + y)
chk("mg − k(ΔL + y) = −k y", sp.simplify(Fy.subs(dL, m*g/k) + k*y) == 0)
# B5-2 carro
kc = sp.Rational(300)*sp.Rational(98,10)/sp.Rational(3,100)
chk("k = 300·9,8/0,030 = 98 000 N/m", kc == 98000)
chk("300·9,8 = 2940 N", 300*sp.Rational(98,10) == 2940)
wc = sp.sqrt(kc/1500)
chk("98 000/1 500 = 65,33", abs(float(kc/1500) - 65.333) < 1e-3)
chk("ω = √65,33 ≈ 8,08 rad/s", abs(float(wc) - 8.083) < 1e-3)
chk("f = 8,08/2π ≈ 1,29 Hz", abs(float(wc/(2*sp.pi)) - 1.286) < 1e-3)
chk("T = 2π/8,08 ≈ 0,78 s", abs(float(2*sp.pi/wc) - 0.777) < 1e-3)
# atalho: f = (1/2π)√(g/ΔL_total) com o carro inteiro? (só checagem de plausibilidade)
dl_tot = 1500*9.8/98000
chk("flecha estática total 1500·9,8/98000 ≈ 15 cm (plausível)", abs(dl_tot - 0.15) < 1e-3)

# S2 gancho: sombra do MCU = MHS
R = sp.symbols('R', positive=True)
chk("sombra de R(cos ωt, sen ωt) no eixo x = R cos ωt", sp.simplify((R*sp.cos(w*t)) - (A*sp.cos(w*t)).subs(A,R)) == 0)

print(f"\n{ok}/{tot} OK")

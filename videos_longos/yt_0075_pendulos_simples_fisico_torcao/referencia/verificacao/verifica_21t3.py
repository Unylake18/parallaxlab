# Verificação sympy/numérica · Física II 2.1-T3 · Pêndulos simples, físico e de torção
import sympy as sp, math
from scipy.integrate import solve_ivp
from scipy.special import ellipk
ok = 0; tot = 0
def chk(nome, cond):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(("OK   " if cond else "FALHA"), nome)

t = sp.symbols('t', real=True)
m, g, L, d, I, kap, th0, M, R = sp.symbols('m g L d I kappa theta0 M R', positive=True)
th = sp.Function('theta')(t)

# 1. Pêndulo simples: componente tangencial e Newton
s = L*th
eq = sp.Eq(m*sp.diff(s, t, 2), -m*g*sp.sin(th))
thpp = sp.solve(eq, sp.diff(th, t, 2))[0]
chk("theta'' = -(g/L) sen theta (massa cancela)", sp.simplify(thpp + g/L*sp.sin(th)) == 0)
chk("massa não aparece em theta''", m not in thpp.free_symbols)
# tração perpendicular à trajetória: velocidade tangente ⟂ direção do fio
x = L*sp.sin(th); y = -L*sp.cos(th)
vel = sp.Matrix([sp.diff(x, t), sp.diff(y, t)]); fio = sp.Matrix([-sp.sin(th), sp.cos(th)])
chk("tração ⟂ velocidade (não tem componente tangencial)", sp.simplify(vel.dot(fio)) == 0)

# 2. sen theta ≈ theta: Taylor e erros
ser = sp.series(sp.sin(t), t, 0, 6).removeO()
chk("sen θ = θ − θ³/6 + θ⁵/120", sp.simplify(ser - (t - t**3/6 + t**5/120)) == 0)
for graus, esperado in [(5, 0.13), (10, 0.51), (15, 1.15), (20, 2.06), (30, 4.72), (45, 11.07)]:
    r = math.radians(graus); erro = (r - math.sin(r))/math.sin(r)*100
    print(f"     {graus:>2}°: θ = {r:.4f} rad, sen θ = {math.sin(r):.4f}, erro = {erro:.2f} %")
    chk(f"erro em {graus}° ≈ {esperado} %", abs(erro - esperado) < 0.02)

# 3. Pequenos ângulos: MHS
w = sp.sqrt(g/L)
sol = th0*sp.cos(w*t)
chk("theta0 cos(√(g/L) t) resolve θ'' = −(g/L) θ", sp.simplify(sp.diff(sol, t, 2) + g/L*sol) == 0)
T0 = 2*sp.pi/w
chk("T = 2π√(L/g)", sp.simplify(T0 - 2*sp.pi*sp.sqrt(L/g)) == 0)
from sympy.physics.units import meter, second, convert_to
un = sp.sqrt(meter/(meter/second**2))
chk("[√(L/g)] = s", sp.simplify(un - second) == 0)

# 4. Números do pêndulo simples
gv = 9.80
Ls = gv*2.0**2/(4*math.pi**2)
print(f"     pêndulo de segundos (T = 2,0 s): L = {Ls:.4f} m")
chk("L do pêndulo de segundos ≈ 0,993 m", abs(Ls - 0.993) < 0.001)
T1m = 2*math.pi*math.sqrt(1.0/gv)
print(f"     L = 1,00 m: T = {T1m:.3f} s")
chk("L = 1,00 m ⇒ T ≈ 2,01 s", abs(T1m - 2.007) < 0.001)
chk("4× o comprimento ⇒ 2× o período", sp.simplify(T0.subs(L, 4*L)/T0 - 2) == 0)
# na Lua (g = 1,62): mesmo pêndulo de 1 m
TL = 2*math.pi*math.sqrt(1.0/1.62); print(f"     Lua: T = {TL:.2f} s"); chk("Lua ⇒ T ≈ 4,94 s", abs(TL-4.94) < 0.01)

# 5. Amplitude grande: período exato e série
def T_exato(a):  # T/T0 = 2K(k)/π, k = sen(a/2); scipy usa m = k²
    return 2*ellipk(math.sin(a/2)**2)/math.pi
for graus in [5, 10, 15, 30, 45, 60, 70, 90]:
    a = math.radians(graus); ex = T_exato(a)
    serie2 = 1 + a**2/16
    serie4 = 1 + a**2/16 + 11*a**4/3072
    print(f"     θ0 = {graus:>2}°: T/T0 exato = {ex:.5f}; série 1+θ²/16 = {serie2:.5f}; +11θ⁴/3072 = {serie4:.5f}")
# conferência numérica (integra a EDO completa): tempo de θ0 até −θ0 é meio período
def meio(a):
    ev = lambda tt, y: y[1]; ev.direction = 1
    s = solve_ivp(lambda tt, y: [y[1], -math.sin(y[0])], [1e-9, 50], [a, 0], events=ev, rtol=1e-11, atol=1e-12)
    return s.t_events[0][0]   # primeira vez que dθ/dt passa de − para +: θ = −a, meio período
for graus in [10, 70]:
    a = math.radians(graus)
    Tn = 2*meio(a)/(2*math.pi)
    chk(f"EDO completa confere T/T0 em {graus}° (num {Tn:.5f} × elíptica {T_exato(a):.5f})", abs(Tn - T_exato(a)) < 1e-6)
chk("10° ⇒ T só 0,19 % maior", abs(T_exato(math.radians(10)) - 1.0019) < 0.0001)
chk("70° ⇒ T ≈ 10 % maior", abs(T_exato(math.radians(70)) - 1.1) < 0.005)
# defasagem no gancho: 10° x 70°; oposição de fase após N oscilações do curto: N·(r−1) = 1/2
r = T_exato(math.radians(70))/T_exato(math.radians(10))
N = 0.5/(r-1); print(f"     razão 70°/10° = {r:.4f}; oposição de fase após ≈ {N:.1f} oscilações do de 10°")
chk("oposição de fase depois de ~5 oscilações", 4.5 < N < 5.5)
# série: coeficientes 1/16 e 11/3072 a partir da série de Sears em sen(θ0/2)
k = sp.symbols('k')
serie_sears = 1 + sp.Rational(1,4)*sp.sin(th0/2)**2 + sp.Rational(9,64)*sp.sin(th0/2)**4
exp = sp.series(serie_sears, th0, 0, 6).removeO()
chk("série em sen²(θ0/2) ⇒ 1 + θ0²/16 + 11θ0⁴/3072", sp.simplify(exp - (1 + th0**2/16 + sp.Rational(11,3072)*th0**4)) == 0)
chk("série 2 termos em 70°: erro < 1 %", abs((1+math.radians(70)**2/16) - T_exato(math.radians(70))) < 0.01)

# 6. Pêndulo físico
thpp_f = sp.solve(sp.Eq(I*sp.diff(th, t, 2), -m*g*d*sp.sin(th)), sp.diff(th, t, 2))[0]
chk("θ'' = −(m g d / I) sen θ", sp.simplify(thpp_f + m*g*d/I*sp.sin(th)) == 0)
Tf = 2*sp.pi*sp.sqrt(I/(m*g*d))
chk("pêndulo simples como caso: I = mL², d = L ⇒ 2π√(L/g)", sp.simplify(Tf.subs({I: m*L**2, d: L}) - 2*sp.pi*sp.sqrt(L/g)) == 0)
Lr = 1.00; Ir = sp.Rational(1,3)*m*L**2
Treg = sp.simplify(Tf.subs({I: Ir, d: L/2}))
chk("régua pela ponta: T = 2π√(2L/3g)", sp.simplify(Treg - 2*sp.pi*sp.sqrt(2*L/(3*g))) == 0)
Tr = 2*math.pi*math.sqrt(2*Lr/(3*gv)); print(f"     régua de 1,00 m: T = {Tr:.3f} s (pêndulo simples de 1 m: {T1m:.3f} s)")
chk("régua de 1 m ⇒ T ≈ 1,64 s", abs(Tr - 1.639) < 0.001)
chk("comprimento equivalente da régua = 2L/3 ≈ 0,667 m", sp.simplify(Ir/(m*L/2) - 2*L/3) == 0)
# Steiner e a régua: I_cm + m(L/2)² = mL²/3
chk("Steiner: mL²/12 + m(L/2)² = mL²/3", sp.simplify(m*L**2/12 + m*(L/2)**2 - m*L**2/3) == 0)
# T(d) com Steiner: mínimo em d = raio de giração
Icm, dd = sp.symbols('I_cm dd', positive=True)
Td2 = (Icm + m*dd**2)/(m*g*dd)
dmin = sp.solve(sp.diff(Td2, dd), dd)
chk("T(d) mínimo em d = √(I_cm/m)", dmin == [sp.sqrt(Icm/m)])
# régua: d ótimo = L/√12 ≈ 0,289 m; T min
dop = 1/math.sqrt(12); Tmin = 2*math.pi*math.sqrt((1/12 + dop**2)/(gv*dop))
print(f"     régua: d ótimo = {dop:.3f} m; T mínimo = {Tmin:.3f} s")
chk("régua: T mínimo ≈ 1,53 s em d ≈ 0,289 m", abs(Tmin - 1.525) < 0.002)
# perna humana ~ régua de 0,90 m pendurada no quadril
Lp = 0.90; Tp = 2*math.pi*math.sqrt(2*Lp/(3*gv)); print(f"     perna de 0,90 m: T = {Tp:.2f} s; passo (meio período) = {Tp/2:.2f} s")
chk("perna 0,90 m ⇒ T ≈ 1,55 s", abs(Tp - 1.554) < 0.002)

# 7. Pêndulo de torção
thpp_t = sp.solve(sp.Eq(I*sp.diff(th, t, 2), -kap*th), sp.diff(th, t, 2))[0]
chk("θ'' = −(κ/I) θ, sem aproximação de ângulo", sp.simplify(thpp_t + kap/I*th) == 0)
Tt = 2*sp.pi*sp.sqrt(I/kap)
chk("θ0 cos(√(κ/I) t) resolve", sp.simplify(sp.diff(th0*sp.cos(sp.sqrt(kap/I)*t), t, 2) + kap/I*th0*sp.cos(sp.sqrt(kap/I)*t)) == 0)
from sympy.physics.units import newton, kilogram
chk("[√(I/κ)] = s (κ em N·m/rad)", sp.simplify(convert_to(sp.sqrt(kilogram*meter**2/(newton*meter)), [kilogram, meter, second]) - second) == 0)
Md, Rd, Td = 2.0, 0.10, 2.0
Id = 0.5*Md*Rd**2; kv = 4*math.pi**2*Id/Td**2
print(f"     disco 2,0 kg, R = 0,10 m: I = {Id:.4f} kg·m²; T = 2,0 s ⇒ κ = {kv:.4f} N·m/rad")
chk("I do disco = 0,010 kg·m²", abs(Id - 0.010) < 1e-12)
chk("κ ≈ 0,0987 N·m/rad", abs(kv - 0.0987) < 0.0001)
# medir I desconhecido: mesmo fio, T2 = 3,0 s ⇒ I2 = I1 (T2/T1)²
I2 = Id*(3.0/2.0)**2; print(f"     corpo novo com T = 3,0 s: I = {I2:.4f} kg·m²")
chk("I2 = I1 (T2/T1)² = 0,0225 kg·m²", abs(I2 - 0.0225) < 1e-12)
chk("razão: I2/I1 = (T2/T1)² simbólico", sp.simplify((Tt.subs(I, 2*I)/Tt)**2 - 2) == 0)

# 8. Tabela-síntese: ω² = (restauração)/(inércia)
ks, ms = sp.symbols('k m_s', positive=True)
chk("síntese: mola k/m, simples g/L, físico mgd/I, torção κ/I", all([
    sp.simplify((2*sp.pi/sp.sqrt(ks/ms)) - 2*sp.pi*sp.sqrt(ms/ks)) == 0,
    sp.simplify(2*sp.pi/sp.sqrt(m*g*L/(m*L**2)) - 2*sp.pi*sp.sqrt(L/g)) == 0]))

# 9. Acréscimos após a conferência dos livros
from scipy.integrate import quad
# período exato pela integral da energia: T/2 = √(L/2g) ∫ dθ/√(cos θ − cos θ0)
for graus in [10, 70]:
    a = math.radians(graus)
    val, _ = quad(lambda x: 1/math.sqrt(math.cos(x) - math.cos(a)), -a, a, limit=200)
    Tint = 2*math.sqrt(1/2)*val/(2*math.pi)   # L/g = 1, dividido por T0 = 2π
    chk(f"integral da energia confere a elíptica em {graus}° ({Tint:.5f})", abs(Tint - T_exato(a)) < 1e-5)
# energia ⇒ velocidade angular
E_ = sp.Rational(1,2)*m*L**2*sp.Symbol('w')**2 + m*g*L*(1 - sp.cos(sp.Symbol('th'))) - m*g*L*(1 - sp.cos(th0))
wsol = sp.solve(E_, sp.Symbol('w'))
chk("dθ/dt = ±√((2g/L)(cos θ − cos θ0))", any(sp.simplify(w_**2 - 2*g/L*(sp.cos(sp.Symbol('th')) - sp.cos(th0))) == 0 for w_ in wsol))
# pequenos ângulos: cos θ − cos θ0 ≈ (θ0² − θ²)/2 e a integral do arco-seno dá π
x_ = sp.Symbol('x')
apr = sp.series(sp.cos(x_), x_, 0, 4).removeO() - sp.series(sp.cos(th0), th0, 0, 4).removeO()
chk("cos θ − cos θ0 ≈ ½(θ0² − θ²)", sp.simplify(apr - (th0**2 - x_**2)/2) == 0)
Iarc = sp.integrate(1/sp.sqrt(th0**2 - x_**2), (x_, -th0, th0))
chk("∫ dθ/√(θ0² − θ²) de −θ0 a θ0 = π", sp.simplify(Iarc - sp.pi) == 0)
chk("√(L/2g)·√2·π = π√(L/g) ⇒ T = 2π√(L/g)", sp.simplify(sp.sqrt(L/(2*g))*sp.sqrt(2)*sp.pi - sp.pi*sp.sqrt(L/g)) == 0)
# 1 % de correção perto de 22°
th1 = 4*math.sqrt(0.01); print(f"     1+θ0²/16 = 1,01 em θ0 = {th1:.2f} rad = {math.degrees(th1):.1f}°")
chk("correção de 1 % em θ0 ≈ 0,4 rad ≈ 23°", abs(math.degrees(th1) - 22.9) < 0.1)
chk("Sears: 15° dá menos de 0,5 %", T_exato(math.radians(15)) - 1 < 0.005)
chk("Sears: 0,1 rad ⇒ sen = 0,0998 (0,2 %)", abs(math.sin(0.1) - 0.0998) < 0.0001)
# tração no ponto mais baixo (radial): F_T − mg = m v²/L > 0
vb2 = 2*g*L*(1 - sp.cos(th0)); FT = m*g + m*vb2/L
chk("F_T no ponto mais baixo = mg(3 − 2cos θ0) > mg", sp.simplify(FT - m*g*(3 - 2*sp.cos(th0))) == 0)
# reciprocidade na régua: suspensa pelo centro de oscilação
Lr_ = sp.Rational(1); s_ = sp.Rational(1,2); l_eq = sp.Rational(2,3)
sc = l_eq - s_; Ic = sp.Rational(1,12) + sc**2
chk("régua: s_C = 1/6 m e I_C = M/9", sc == sp.Rational(1,6) and Ic == sp.Rational(1,9))
chk("régua pendurada em C: comprimento equivalente volta a 2/3 m (reciprocidade)", sp.simplify(Ic/sc - l_eq) == 0)
chk("raio de giração: k² = l·s (2/3 · 1/2 = 1/3)", l_eq*s_ == sp.Rational(1,3))
# T. rex (Sears, Ex. 13.10)
Tx = 2*math.pi*math.sqrt(2*3.1/(3*9.8)); vx = 4.0/Tx
print(f"     T. rex: T = {Tx:.2f} s; v = {vx:.2f} m/s = {vx*3.6:.1f} km/h")
chk("T. rex: T ≈ 2,9 s e v ≈ 1,4 m/s ≈ 5,0 km/h", abs(Tx-2.885)<0.002 and abs(vx-1.386)<0.002)
chk("barra × pêndulo simples de mesmo L: razão √(2/3) ≈ 0,816", abs(Tr/T1m - math.sqrt(2/3)) < 1e-9)
# tubo em U: ω² = 2g/l
z = sp.Function('z')(t); rho, S, l = sp.symbols('rho S l', positive=True)
zpp = sp.solve(sp.Eq(rho*S*l*sp.diff(z, t, 2), -rho*S*g*2*z), sp.diff(z, t, 2))[0]
chk("tubo em U: z'' = −(2g/l) z", sp.simplify(zpp + 2*g/l*z) == 0)
Tu = 2*math.pi*math.sqrt(0.50/(2*gv)); print(f"     tubo em U com 0,50 m de líquido: T = {Tu:.3f} s")
chk("0,50 m de coluna ⇒ T ≈ 1,00 s (pêndulo de 0,25 m)", abs(Tu - 1.0035) < 0.001)

print(f"\n{ok}/{tot} OK")

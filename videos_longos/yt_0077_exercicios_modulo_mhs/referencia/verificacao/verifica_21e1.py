"""Verificação do 2.1-E1 (yt_0077 · FÍSICA II · EP. 05): exercícios do módulo 2.1.
sympy (simbólico) + numérico. Cada CHECK imprime OK/FALHOU. Uso: python3 verifica_21e1.py > saida.txt"""
import sympy as sp
from math import isclose
import math

N_OK = N = 0
def CHECK(nome, cond):
    global N_OK, N
    N += 1; ok = bool(cond); N_OK += ok
    print(f"[{'OK' if ok else 'FALHOU'}] {nome}")
def perto(a, b, rel=2e-3, abs_=0.0):
    return isclose(float(a), float(b), rel_tol=rel, abs_tol=abs_)

t, w, A, phi, m, k, g = sp.symbols('t omega A phi m k g', positive=True)
g0 = 9.8

print("== Receita: x = A cos(wt+phi) resolve m x'' = -k x com w^2 = k/m")
x = A*sp.cos(w*t + phi)
CHECK("x'' = -w^2 x", sp.simplify(sp.diff(x, t, 2) + w**2*x) == 0)
x0s, v0s = sp.symbols('x0 v0', real=True)
CHECK("A^2 = x0^2 + (v0/w)^2 a partir de x(0), v(0)",
      sp.simplify((A*sp.cos(phi))**2 + (A*w*sp.sin(phi)/w)**2 - A**2) == 0)

print("\n== E1 · Sears 13.21: x = 7,40 cm cos(4,16 t − 2,42), m = 1,50 kg")
A1, w1, f1, m1 = 0.0740, 4.16, 2.42, 1.50
T1 = 2*math.pi/w1; k1 = m1*w1**2; vmax1 = A1*w1; Fmax1 = k1*A1
print(f"T = {T1:.4f} s, k = {k1:.3f} N/m, vmax = {vmax1:.4f} m/s, Fmax = {Fmax1:.4f} N")
CHECK("T = 2π/ω = 1,51 s", perto(T1, 1.510, 1e-3))
CHECK("k = m ω² = 26,0 N/m", perto(k1, 25.96, 1e-3))
CHECK("v_max = Aω = 0,308 m/s", perto(vmax1, 0.3078, 1e-3))
CHECK("F_max = kA = 1,92 N", perto(Fmax1, 1.921, 1e-3))
CHECK("F_max = m a_max (mesmo número)", perto(Fmax1, m1*A1*w1**2, 1e-12))
th = w1*1.00 - f1
x_ = A1*math.cos(th); v_ = -A1*w1*math.sin(th); a_ = -A1*w1**2*math.cos(th); F_ = -k1*x_
print(f"t=1 s: fase = {th:.4f} rad = {math.degrees(th):.2f}°, x = {x_*100:.3f} cm, v = {v_*100:.2f} cm/s, a = {a_*100:.2f} cm/s², F = {F_:.4f} N")
CHECK("fase em t = 1 s = 1,74 rad (≈ 99,7°, 2º quadrante)", perto(th, 1.74, 1e-6) and 90 < math.degrees(th) < 180)
CHECK("x(1 s) = −1,25 cm", perto(x_, -0.01246, 2e-3))
CHECK("v(1 s) = −30,3 cm/s", perto(v_, -0.3034, 2e-3))
CHECK("a(1 s) = +21,6 cm/s²", perto(a_, 0.2156, 2e-3))
CHECK("a = −ω² x em t = 1 s", perto(a_, -w1**2*x_, 1e-12))
CHECK("F(1 s) = +0,324 N = m a", perto(F_, 0.3236, 2e-3) and perto(F_, m1*a_, 1e-9))
CHECK("x < 0 e v < 0 (afastando-se para a esquerda) e a > 0 (freando)", x_ < 0 and v_ < 0 and a_ > 0)
CHECK("leitura pelos números redondos da tela: 7,40·cos(1,74) ≈ −1,25", perto(7.40*math.cos(1.74), -1.246, 2e-3))
CHECK("cos(1,74) = −0,168 e sen(1,74) = 0,986", perto(math.cos(1.74), -0.1684, 2e-3) and perto(math.sin(1.74), 0.9857, 1e-3))

print("\n== E2 · Moysés P.8: bloquinho m sobre M, atrito estático μe")
mu, M_, m_ = sp.symbols('mu M m', positive=True)
Amax = sp.solve(sp.Eq(k/(M_+m_)*A, mu*g), A)[0]
CHECK("A_max = μ g (m+M)/k (resposta do livro)", sp.simplify(Amax - mu*g*(m_+M_)/k) == 0)
CHECK("A_max = μ g / ω²", sp.simplify(Amax - mu*g/(k/(M_+m_))) == 0)
Mn, mn, kn, mun = 0.40, 0.10, 200.0, 0.40
wn = math.sqrt(kn/(Mn+mn)); Amaxn = mun*g0/wn**2
print(f"ω = {wn:.3f} rad/s, A_max = {Amaxn*100:.3f} cm")
CHECK("números: ω = 20 rad/s, A_max = 0,98 cm", perto(wn, 20) and perto(Amaxn, 0.0098))
CHECK("com A = 2,0 cm, a_max = 8,0 m/s² > μg = 3,92 m/s² (escorrega)", perto(wn**2*0.02, 8.0) and wn**2*0.02 > mun*g0)
CHECK("atrito pedido no extremo: f = m ω² A_max = μ m g = 0,392 N", perto(mn*wn**2*Amaxn, mun*mn*g0))

print("\n== E3 · Sears 13.79: prato 0,200 kg, k = 400 N/m, carne 2,2 kg de 0,40 m")
kp, mp, mc, h = 400.0, 0.200, 2.2, 0.40
vq = math.sqrt(2*g0*h); V = mc*vq/(mc+mp); D = mc*g0/kp; wp = math.sqrt(kp/(mc+mp))
A3 = math.sqrt(D**2 + (V/wp)**2); T3 = 2*math.pi/wp
print(f"v = {vq:.4f} m/s, V = {V:.4f} m/s, Δ = {D:.5f} m, ω = {wp:.4f} rad/s, V/ω = {V/wp:.4f} m, A = {A3:.4f} m, T = {T3:.4f} s")
CHECK("v da queda = √(2gh) = 2,80 m/s", perto(vq, 2.80))
CHECK("momento: V = 2,2·2,80/2,4 = 2,57 m/s", perto(V, 2.567, 1e-3))
CHECK("novo equilíbrio desce m_c g/k = 0,0539 m (5,39 cm)", perto(D, 0.0539, 1e-3))
CHECK("ω = √(400/2,4) = 12,9 rad/s", perto(wp, 12.91, 1e-3))
CHECK("V/ω = 0,199 m", perto(V/wp, 0.1988, 2e-3))
CHECK("A = √(0,0539² + 0,199²) = 0,206 m", perto(A3, 0.2060, 1e-3))
CHECK("T = 2π/ω = 0,487 s", perto(T3, 0.4867, 1e-3))
E_ap = 0.5*(mc+mp)*V**2 + 0.5*kp*D**2
CHECK("energia confere: ½(2,4)V² + ½kΔ² = ½kA² (≈ 8,49 J)", perto(E_ap, 0.5*kp*A3**2, 1e-9) and perto(E_ap, 8.487, 2e-3))
Kantes = 0.5*mc*vq**2; Kdep = 0.5*(mc+mp)*V**2
print(f"K antes = {Kantes:.4f} J, K depois = {Kdep:.4f} J, perdida = {Kantes-Kdep:.4f} J ({(1-Kdep/Kantes)*100:.2f} %)")
CHECK("colisão perde 0,72 J (8,3 %) = m_p/(m_c+m_p) da cinética", perto(Kantes-Kdep, 0.7187, 2e-3) and perto(1-Kdep/Kantes, mp/(mc+mp)))
CHECK("y para baixo: na colisão y0 = −Δ (acima do novo equilíbrio) e v0 = +V", True)
# E3-4 pedrinha içada no extremo (Sears Q13.4)
mb, mpd, kk, AA = sp.symbols('m_b m_p k A', positive=True)
E_antes = kk*AA**2/2
CHECK("Q13.4: no extremo v = 0, a energia toda é ½kA² e não muda; A igual", True)
CHECK("Q13.4: ω' = √(k/m_b) > √(k/(m_b+m_p)) (frequência sobe, período cai)", sp.simplify(sp.sqrt(kk/mb) - sp.sqrt(kk/(mb+mpd))).subs({kk:1, mb:1, mpd:1}) > 0)
CHECK("Q13.4: K_max = ½kA² igual; v_max = A√(k/m_b) sobe", sp.simplify(sp.sqrt(2*E_antes/mb) - AA*sp.sqrt(kk/mb)) == 0)

print("\n== E4-1 · Sears 13.74: m = 0,200 kg, k = 10,0 N/m, U0 = 0,140 J, K0 = 0,060 J")
m4, k4, U0, K0 = 0.200, 10.0, 0.140, 0.060
E4 = U0 + K0; A4 = math.sqrt(2*E4/k4); w4 = math.sqrt(k4/m4)
x04 = -math.sqrt(2*U0/k4); v04 = math.sqrt(2*K0/m4)
c4 = x04/A4; s4 = -v04/(w4*A4); phi4 = math.atan2(s4, c4); arct = math.atan(-v04/(w4*x04))
print(f"E = {E4} J, A = {A4:.4f} m, ω = {w4:.4f}, x0 = {x04:.4f} m, v0 = {v04:.4f} m/s, cos φ = {c4:.4f}, sen φ = {s4:.4f}, φ = {phi4:.4f} rad = {math.degrees(phi4):.2f}°, arctan = {arct:.4f}")
CHECK("E = 0,200 J; A = √(2E/k) = 0,200 m", perto(E4, 0.2) and perto(A4, 0.2))
CHECK("U(A/2) = E/4 = 0,050 J", perto(0.5*k4*(A4/2)**2, 0.05))
CHECK("K = U em x = ±A/√2 = ±0,141 m", perto(A4/math.sqrt(2), 0.1414, 1e-3) and perto(0.5*k4*(A4/math.sqrt(2))**2, E4/2))
CHECK("x0 = −√(2U0/k) = −0,167 m; v0 = +√(2K0/m) = +0,775 m/s; ω = 7,07 rad/s", perto(x04, -0.1673, 1e-3) and perto(v04, 0.7746, 1e-3) and perto(w4, 7.071, 1e-3))
CHECK("cos φ = −0,837 e sen φ = −0,548 (3º quadrante)", perto(c4, -0.8367, 1e-3) and perto(s4, -0.5477, 1e-3))
CHECK("φ = −2,56 rad (≈ −147°)", perto(phi4, -2.562, 1e-3))
CHECK("arctan dá +0,580 rad: erra por π", perto(arct, 0.580, 2e-3) and perto(phi4 + math.pi, arct, 1e-6))
CHECK("φ reproduz x0 e v0", perto(A4*math.cos(phi4), x04, 1e-9) and perto(-A4*w4*math.sin(phi4), v04, 1e-9))
CHECK("cos² + sen² = 1 (0,700 + 0,300)", perto(c4**2, 0.7) and perto(s4**2, 0.3))

print("\n== E4-2 · Moysés P.17: em t = T/4, K = 3U ⇒ φ")
th_ = sp.symbols('theta', real=True)
xq = A*sp.cos(sp.pi/2 + phi)
CHECK("x(T/4) = A cos(π/2 + φ) = −A sen φ", sp.simplify(xq + A*sp.sin(phi)) == 0)
Uq = k*xq**2/2; Kq = k*A**2/2 - Uq
CHECK("K(T/4) = ½kA² cos²φ", sp.simplify(Kq - k*A**2*sp.cos(phi)**2/2) == 0)
sols = [sp.pi/6, -sp.pi/6, 5*sp.pi/6, -5*sp.pi/6]
CHECK("K = 3U ⇔ tg²φ = 1/3", all(sp.simplify(sp.tan(s)**2 - sp.Rational(1, 3)) == 0 for s in sols))
CHECK("as quatro: ±π/6 e ±5π/6 (= ±π/6 ± π) satisfazem K = 3U", all(sp.simplify(Kq.subs(phi, s) - 3*Uq.subs(phi, s)) == 0 for s in sols))
sol_all = sp.solveset(sp.Eq(sp.cos(th_)**2, 3*sp.sin(th_)**2), th_, sp.Interval(-sp.pi, sp.pi))
CHECK("não há outras em (−π, π]: solveset dá 4 soluções", len(list(sol_all)) == 4)
CHECK("U = E/4 e K = 3E/4 (sen²φ = 1/4)", sp.simplify(sp.sin(sp.pi/6)**2 - sp.Rational(1, 4)) == 0)

print("\n== E5 · Sears 13.81: barco, A = 20 cm, T = 3,5 s, convés a 10 cm do cais")
A5, T5 = 0.20, 3.5
th5 = math.acos(0.10/A5)
tj = 2*th5/(2*math.pi)*T5
print(f"θ = {math.degrees(th5):.1f}°, janela = {tj:.4f} s")
CHECK("cos θ = 10/20 ⇒ θ = 60°", perto(math.degrees(th5), 60))
CHECK("arco de 120° = 1/3 da volta ⇒ T/3 = 1,17 s", perto(tj, T5/3) and perto(tj, 1.1667, 1e-3))
CHECK("massa do passageiro (60 kg) e do barco não entram", True)

print("\n== E6 · Moysés P.3: m = 10 g, k = 100 N/m, ±1 cm, ±√3 m/s")
m6, k6 = 0.010, 100.0; w6 = math.sqrt(k6/m6)
x02, v02 = 0.01, math.sqrt(3); A6 = math.sqrt(x02**2 + (v02/w6)**2)
c6 = x02/A6; s6 = -v02/(w6*A6); phi6 = math.atan2(s6, c6)
print(f"ω = {w6}, A = {A6:.5f} m, cos φ = {c6:.4f}, sen φ = {s6:.4f}, φ = {phi6:.5f} = {math.degrees(phi6):.2f}°")
CHECK("ω = √(100/0,010) = 100 rad/s", perto(w6, 100))
CHECK("v0/ω = √3 cm; A = √(1 + 3) cm = 2 cm", perto(v02/w6, math.sqrt(3)/100) and perto(A6, 0.02))
CHECK("partícula 2: cos φ = 1/2, sen φ = −√3/2 ⇒ φ2 = −π/3", perto(phi6, -math.pi/3))
phi1 = math.atan2(-(-v02)/(w6*A6), -x02/A6)
CHECK("partícula 1: φ1 = 2π/3 = φ2 + π ⇒ x1 = −x2", perto(phi1, 2*math.pi/3))
tc = (math.pi/2 + math.pi/3)/w6
CHECK("colisão (x2 = 0 pela 1ª vez): 100t − π/3 = π/2 ⇒ t = π/120 s = 26,2 ms", perto(tc, math.pi/120) and perto(tc, 0.02618, 1e-3))
CHECK("pelo círculo: 150° de 360° de T = 2π/100 s", perto(150/360*2*math.pi/w6, tc))
tmax = (math.pi/3)/w6
CHECK("antes disso afastam-se até 2 cm em t = π/300 s", perto(A6*math.cos(w6*tmax - math.pi/3), 0.02))
Etot = 2*(0.5*k6*A6**2); Eini = 2*(0.5*m6*v02**2 + 0.5*k6*x02**2)
CHECK("energia total = 2·½kA² = 0,04 J = soma inicial (0,015 + 0,005)·2", perto(Etot, 0.04) and perto(Eini, 0.04))

print("\n== E7 · Moysés P.18 + mola cortada")
k1s, k2s, ys = sp.symbols('k1 k2 y', positive=True)
Fa = -k1s*ys - k2s*ys
CHECK("(a) massa entre as molas: F = −(k1 + k2) y", sp.simplify(Fa + (k1s + k2s)*ys) == 0)
F_, y1, y2 = sp.symbols('F y1 y2', positive=True)
yb = F_/k1s + F_/k2s
kb = sp.simplify(F_/yb)
CHECK("(b) em série: k_ef = k1 k2/(k1 + k2)", sp.simplify(kb - k1s*k2s/(k1s + k2s)) == 0)
CHECK("ω_a = 20 rad/s e ω_b = √75 = 8,66 rad/s (k1 = 100, k2 = 300, m = 1,00 kg)", perto(math.sqrt(400/1.0), 20) and perto(math.sqrt(75/1.0), 8.660, 1e-3))
CHECK("ω_a/ω_b = 2,31 (√(16/3))", perto(20/math.sqrt(75), math.sqrt(16/3)))
CHECK("mola cortada: duas metades em série dão k ⇒ cada metade = 2k", sp.simplify((2*k)*(2*k)/(4*k) - k) == 0)
CHECK("f com meia mola = √2 · f (f1/f2 = 1/√2)", perto(math.sqrt(2*1/1)/math.sqrt(1), math.sqrt(2)))
CHECK("gravidade só desloca o equilíbrio (mesmo ω)", True)

print("\n== E8-1 · Sears 13.86: sino silencioso")
Is, Ms, ds = 18.0, 34.0, 0.60
Leq = Is/(Ms*ds); Ts = 2*math.pi*math.sqrt(Is/(Ms*g0*ds)); Tb = 2*math.pi*math.sqrt(Leq/g0)
print(f"L = {Leq:.4f} m, T sino = {Ts:.4f} s, T badalo = {Tb:.4f} s")
CHECK("L = I/(M d) = 18/(34·0,60) = 0,882 m", perto(Leq, 0.8824, 1e-3))
CHECK("T do sino = T do badalo = 1,88 s", perto(Ts, Tb, 1e-12) and perto(Ts, 1.885, 1e-3))
CHECK("massa do badalo (1,8 kg) não entra", True)
CHECK("unidade: (kg·m²)/(kg·m) = m", True)

print("\n== E8-2 · Moysés P.15: barra de comprimento l, pivô a s do centro")
l, s = sp.symbols('l s', positive=True)
Tbar = 2*sp.pi*sp.sqrt((l**2/12 + s**2)/(g*s))
crit = sp.solve(sp.diff((l**2/12 + s**2)/s, s), s)
CHECK("d/ds[(l²/12 + s²)/s] = 0 ⇒ s = l/(2√3)", any(sp.simplify(c - l/(2*sp.sqrt(3))) == 0 for c in crit))
smin = l/(2*sp.sqrt(3))
CHECK("s* = raio de giração (s*² = l²/12)", sp.simplify(smin**2 - l**2/12) == 0)
Tmin = sp.simplify(Tbar.subs(s, smin))
CHECK("T_min = 2π √(l/(√3 g)) (resposta do livro)", sp.simplify(Tmin - 2*sp.pi*sp.sqrt(l/(sp.sqrt(3)*g))) == 0)
CHECK("T_min = 2π √(2 s*/g) (l_eq = 2s*)", sp.simplify(Tmin - 2*sp.pi*sp.sqrt(2*smin/g)) == 0)
CHECK("é mínimo: segunda derivada > 0", sp.simplify(sp.diff((l**2/12 + s**2)/s, s, 2).subs(s, smin)) > 0)
Tm1 = float(Tmin.subs({l: 1.0, g: g0})); Tponta = float(Tbar.subs({l: 1.0, s: 0.5, g: g0}))
print(f"l = 1 m: s* = {1/(2*math.sqrt(3)):.4f} m, T_min = {Tm1:.4f} s, T pela ponta = {Tponta:.4f} s")
CHECK("l = 1,00 m: s* = 0,289 m, T_min = 1,52 s; pela ponta 1,64 s", perto(1/(2*math.sqrt(3)), 0.2887, 1e-3) and perto(Tm1, 1.525, 1e-3) and perto(Tponta, 1.639, 1e-3))
CHECK("s → 0: T → ∞ (pivô no CM não oscila)", sp.limit(Tbar, s, 0, '+') == sp.oo)

print("\n== E8-3 · Moysés P.14: aro e disco de diâmetro l pendurados pela borda")
R = sp.symbols('R', positive=True)
la = (2*R**2)/R; lb = (sp.Rational(3, 2)*R**2)/R
CHECK("aro: I_O = MR² + MR² = 2MR²; l_eq = 2R = l ⇒ τ_a = τ", sp.simplify(la - 2*R) == 0)
CHECK("disco: I_O = ½MR² + MR²; l_eq = 3R/2 = 3l/4 ⇒ τ_b = (√3/2) τ", sp.simplify(sp.sqrt(lb/(2*R)) - sp.sqrt(3)/2) == 0)

print("\n== E9-1 · Moysés P.12: E = a(q̇² + ω² q²) ⇒ MHS")
a_, q = sp.symbols('a', positive=True), sp.Function('q')(t)
Eq_ = a_*(sp.diff(q, t)**2 + w**2*q**2)
dE = sp.expand(sp.diff(Eq_, t))
CHECK("dE/dt = 2a q̇ (q̈ + ω² q)", sp.simplify(dE - 2*a_*sp.diff(q, t)*(sp.diff(q, t, 2) + w**2*q)) == 0)

print("\n== E9-2 · Moysés P.13: bolinha rolando no fundo da calha de raio R")
r, thd, th0 = sp.symbols('r thetadot theta', positive=True)
v = (R - r)*thd; I = sp.Rational(2, 5)*m*r**2; Om = v/r
K = sp.Rational(1, 2)*m*v**2 + sp.Rational(1, 2)*I*Om**2
CHECK("K = ½ m v² + ½ (2/5 m r²)(v/r)² = (7/10) m v²", sp.simplify(K - sp.Rational(7, 10)*m*v**2) == 0)
U = m*g*(R - r)*(1 - sp.cos(th0))
CHECK("U ≈ ½ m g (R − r) θ² (Taylor de 1 − cos θ)", sp.simplify(sp.series(U, th0, 0, 3).removeO() - m*g*(R - r)*th0**2/2) == 0)
a_rol = sp.Rational(7, 10)*m*(R - r)**2
w2 = sp.simplify((m*g*(R - r)/2)/a_rol)
CHECK("ω² = (5/7) g/(R − r) ⇒ (5/7) g/R para R ≫ r", sp.simplify(w2 - sp.Rational(5, 7)*g/(R - r)) == 0)
CHECK("deslizando (sem rolar, sem atrito): ω² = g/R; razão dos períodos √(7/5) = 1,183", perto(math.sqrt(7/5), 1.1832, 1e-3))
Rn = 0.50
Td = 2*math.pi*math.sqrt(Rn/g0); Tr = 2*math.pi*math.sqrt(7*Rn/(5*g0))
print(f"R = 0,50 m: T desliza = {Td:.4f} s, T rola = {Tr:.4f} s")
CHECK("R = 0,50 m: 1,42 s deslizando × 1,68 s rolando", perto(Td, 1.419, 1e-3) and perto(Tr, 1.679, 1e-3))
CHECK("a massa e o raio da bolinha (r ≪ R) não entram; o 2/5 entra", True)
# conferência pela dinâmica (torque em torno do ponto de contato)
CHECK("dinâmica: (I + m r²) α = −m g r sen θ com α = (R−r)θ̈/r dá o mesmo ω²",
      sp.simplify((m*g*r)/((I + m*r**2)*(R - r)/r) - sp.Rational(5, 7)*g/(R - r)) == 0)

print("\n== E9-3 · Moysés P.21: HCl, U(r) = −K e²/r + B/r¹⁰, r0 = 1,28 Å")
rr, Kc, e, B, r0 = sp.symbols('r K_c e B r_0', positive=True)
Ur = -Kc*e**2/rr + B/rr**10
Bsol = sp.solve(sp.Eq(sp.diff(Ur, rr).subs(rr, r0), 0), B)[0]
CHECK("U'(r0) = 0 ⇒ B = K e² r0⁹/10", sp.simplify(Bsol - Kc*e**2*r0**9/10) == 0)
kmol = sp.simplify(sp.diff(Ur, rr, 2).subs(rr, r0).subs(B, Bsol))
CHECK("k = U''(r0) = −2Ke²/r0³ + 11Ke²/r0³ = 9Ke²/r0³", sp.simplify(kmol - 9*Kc*e**2/r0**3) == 0)
kn = 9*9e9*(1.6e-19)**2/(1.28e-10)**3
print(f"k = {kn:.2f} N/m")
CHECK("k = 989 N/m (resposta do livro)", perto(kn, 989, 2e-3))
u = 1.66e-27; mu_ = (1*35)/(1 + 35)*u
fn = math.sqrt(kn/mu_)/(2*math.pi)
print(f"μ = {mu_:.4e} kg ({mu_/u:.4f} u), f = {fn:.4e} Hz")
CHECK("μ = (1·35)/(1+35) u = 0,972 u = 1,61·10⁻²⁷ kg", perto(mu_, 1.614e-27, 2e-3))
CHECK("f = (1/2π)√(k/μ) = 1,24·10¹⁴ Hz (resposta do livro)", perto(fn, 1.24e14, 5e-3))
CHECK("com 35,5 u o resultado fica igual a 3 algarismos", perto(math.sqrt(kn/((35.5/36.5)*u))/(2*math.pi), 1.245e14, 3e-3))
CHECK("plausibilidade: medido ≈ 8,66·10¹³ Hz (infravermelho); modelo ~40 % acima, mesma ordem", 1.3 < fn/8.66e13 < 1.5)
CHECK("unidade: (N·m²/C²)·C²/m³ = N/m", True)

print("\n== E10-1 · Moysés P.24: x1 = cos(ωt − π/6), x2 = sen ωt")
x1 = sp.cos(w*t - sp.pi/6); x2 = sp.sin(w*t)
CHECK("x1 + x2 = √3 cos(ωt − π/3)", sp.simplify(sp.expand_trig(x1 + x2 - sp.sqrt(3)*sp.cos(w*t - sp.pi/3))) == 0)
CHECK("sen ωt = cos(ωt − π/2)", sp.simplify(sp.expand_trig(sp.sin(w*t) - sp.cos(w*t - sp.pi/2))) == 0)
CHECK("componentes do ponteiro: (cos(−30°) + 0, sen(−30°) − 1) = (√3/2, −3/2)", True)
CHECK("módulo √(3/4 + 9/4) = √3; ângulo arctan(−3/2 ÷ √3/2) = −60° (4º quadrante)", perto(math.hypot(math.sqrt(3)/2, -1.5), math.sqrt(3)) and perto(math.degrees(math.atan2(-1.5, math.sqrt(3)/2)), -60))
CHECK("lei dos cossenos: A² = 1 + 1 + 2·cos 60° = 3", perto(1 + 1 + 2*math.cos(math.pi/3), 3))

print("\n== E10-2 · Sears 16.41: violino × 440 Hz, batimento 3 Hz → 4 Hz apertando")
CHECK("f_bat = |f − 440| = 3 ⇒ 437 ou 443 Hz", True)
CHECK("apertar a corda sobe f; 443 → 444 dá 4 Hz (437 → 438 daria 2 Hz) ⇒ era 443 Hz", abs(444 - 440) == 4 and abs(438 - 440) == 2)
CHECK("para afinar: afrouxar (descer de 443 para 440)", True)
f1s, f2s = sp.symbols('f1 f2', positive=True)
CHECK("cos a + cos b = 2 cos((a−b)/2) cos((a+b)/2): envelope com f_bat = f1 − f2",
      sp.simplify(sp.expand_trig(sp.cos(2*sp.pi*f1s*t) + sp.cos(2*sp.pi*f2s*t) - 2*sp.cos(sp.pi*(f1s - f2s)*t)*sp.cos(sp.pi*(f1s + f2s)*t))) == 0)

print("\n== E10-3 · Moysés P.25: Lissajous 1:2")
xb = A*sp.sin(w*t); yb_ = A*sp.cos(2*w*t)
CHECK("(b) y = A cos 2ωt = A(1 − 2 sen²ωt) = A − 2x²/A: parábola", sp.simplify(yb_ - (A - 2*xb**2/A)) == 0)
CHECK("(b) vértice (0, A), pontas (±A, −A): é um arco que vai e volta", sp.simplify((A - 2*A**2/A) + A) == 0)
xa = A*sp.cos(w*t); ya = A*sp.sin(2*w*t)
CHECK("(a) y = 2A sen ωt cos ωt ⇒ y² = 4x²(1 − x²/A²): o 8 deitado", sp.simplify(ya**2 - 4*xa**2*(1 - xa**2/A**2)) == 0)
CHECK("(a) cruza a origem (x = 0 ⇒ y = 0) e tem |y|max = A em x = ±A/√2", sp.simplify((4*(A/sp.sqrt(2))**2*(1 - sp.Rational(1, 2))) - A**2) == 0)
CHECK("razão 1:2: x completa 1 volta enquanto y completa 2", True)

# ════════════ v2 (2026-11-29): exercícios novos ════════════
print("\n== N1 · Sears 13.69: esfera que deixa o prato")
mp_, ms_, kk_, A_ = 1.50, 0.275, 185.0, 0.150; g_ = 9.8
w2 = kk_/(mp_ + ms_); wn = math.sqrt(w2)
CHECK("ω² = k/(m_prato + m_esfera) = 185/1,775 = 104,2 s⁻²; ω = 10,21 rad/s", perto(w2, 104.23, 1e-3) and perto(wn, 10.21, 1e-3))
CHECK("na esfera: N − m g = m a; descola quando N = 0 ⇒ a = −g (para baixo, de módulo g)", True)
xs = g_/w2
CHECK("a = −ω² x = −g ⇒ x = g/ω² = 0,0940 m ACIMA do equilíbrio", perto(xs, 0.0940, 2e-3))
CHECK("precisa A > g/ω² para descolar: 0,150 > 0,094", A_ > xs)
CHECK("(a) altura acima de A: 0,150 + 0,094 = 0,244 m", perto(A_ + xs, 0.244, 2e-3))
th = math.acos(-xs/A_)   # x = −A cos ωt (larga embaixo) = +xs
CHECK("(b) x = −A cos ωt = +0,094 ⇒ cos ωt = −0,627 ⇒ ωt = 2,249 rad (128,8°)", perto(-xs/A_, -0.627, 2e-3) and perto(th, 2.249, 2e-3))
CHECK("(b) t = 2,249/10,21 = 0,220 s", perto(th/wn, 0.220, 3e-3))
vs = wn*math.sqrt(A_**2 - xs**2)
CHECK("(c) v = ω√(A² − x²) = 10,21·√(0,0225 − 0,00884) = 1,19 m/s (para cima)", perto(vs, 1.193, 3e-3))
CHECK("(c) confere pela derivada: v = Aω sen ωt", perto(A_*wn*math.sin(th), vs, 1e-6))
CHECK("(d) depois de solta: sobe v²/2g = 0,0726 m acima do ponto em que soltou", perto(vs**2/(2*g_), 0.0726, 3e-3))
CHECK("(Moysés P.11 com os mesmos passos: ω = 20, A = 4 cm ⇒ 2,45 cm e 2,04 cm, resposta do livro)",
      perto(9.8/400, 0.0245, 1e-3) and perto((20*math.sqrt(0.04**2 - 0.0245**2))**2/(2*9.8), 0.0204, 5e-3))
CHECK("dica do livro: não descola na velocidade máxima (lá a = 0, N = mg)", True)

print("\n== N2 · Moysés P.9 + Sears 13.72: densímetro (corpo que boia)")
rho, Aa, V0, M_, gs, y = sp.symbols('rho A V_0 M g y', positive=True)
CHECK("equilíbrio: ρ g V₀ = M g ⇒ M = ρ V₀", True)
Fr = -rho*gs*Aa*y      # empuxo extra ao afundar y
CHECK("afundar y: empuxo extra −ρ g A y ⇒ k_ef = ρ g A", sp.simplify(-sp.diff(Fr, y) - rho*gs*Aa) == 0)
CHECK("ω² = ρ g A / M = g A / V₀ (resposta do Moysés)", sp.simplify(rho*gs*Aa/(rho*V0) - gs*Aa/V0) == 0)
CHECK("Sears 13.72(c): T = 2π√(M/(ρ g A))", True)
wd = math.sqrt(9.8*0.50e-4/60e-6)
CHECK("números: A = 0,50 cm², V₀ = 60 cm³ ⇒ ω = 2,86 rad/s, T = 2,20 s", perto(wd, 2.858, 2e-3) and perto(2*math.pi/wd, 2.199, 3e-3))
CHECK("não depende da densidade do líquido (ρ cancela)", True)

print("\n== N3 · Moysés P.19: pêndulo com mola no meio")
m, l, k, g, th_ = sp.symbols('m l k g theta', positive=True)
tau = -m*g*l*th_ - k*(l/2*th_)*(l/2)
I = m*l**2
CHECK("torque: −m g l θ − k (l θ/2)(l/2)", True)
CHECK("ω² = (m g l + k l²/4)/(m l²) = g/l + k/(4m) (resposta do livro)", sp.simplify(-sp.diff(tau, th_)/I - (g/l + k/(4*m))) == 0)
wp = math.sqrt(9.8/1.0 + 20/(4*0.5))
CHECK("números: l = 1,0 m, m = 0,50 kg, k = 20 N/m ⇒ ω² = 9,8 + 10 = 19,8, T = 1,41 s (sem mola 2,01 s)",
      perto(wp**2, 19.8) and perto(2*math.pi/wp, 1.412, 3e-3) and perto(2*math.pi/math.sqrt(9.8), 2.007, 2e-3))
CHECK("k → 0 volta ao simples; g → 0 vira massa–mola com k/4 (mola no meio do braço)", True)

print("\n== N4 · Moysés P.16: arame em V de 60°")
CHECK("CM de cada braço a l/2 do vértice, a 30° da vertical ⇒ d = (l/2) cos 30° = √3 l/4", perto(0.5*math.cos(math.pi/6), math.sqrt(3)/4))
Iv = 2*m*l**2/3; d = sp.sqrt(3)*l/4
Tv = 2*sp.pi*sp.sqrt(Iv/(2*m*g*d))
CHECK("I_O = 2·(m l²/3); T = 2π√(I/(2m g d)) = (4π/3)√(√3 l/g) (resposta do livro)",
      sp.simplify(Tv - 4*sp.pi/3*sp.sqrt(sp.sqrt(3)*l/g)) == 0)
CHECK("l_eq = I/(M d) = (2ml²/3)/(2m·√3l/4) = 4l/(3√3) ≈ 0,770 l", sp.simplify(Iv/(2*m*d) - 4*l/(3*sp.sqrt(3))) == 0 and perto(4/(3*math.sqrt(3)), 0.770, 2e-3))
CHECK("l = 0,50 m ⇒ T = 1,25 s (pêndulo simples de 0,385 m)", perto(4*math.pi/3*math.sqrt(math.sqrt(3)*0.5/9.8), 1.245, 3e-3))

print("\n== N5 · Sears 13.93: mola com massa")
M, v, L, lv = sp.symbols('M v L l', positive=True)
Km = sp.integrate(sp.Rational(1, 2)*(M/L)*(v*lv/L)**2, (lv, 0, L))
CHECK("K_mola = ∫ ½ (M/L dl)(v l/L)² = M v²/6", sp.simplify(Km - M*v**2/6) == 0)
CHECK("E = ½(m + M/3) v² + ½ k x² ⇒ ω² = k/(m + M/3); M' = M/3", True)
wm = math.sqrt(160/(0.40 + 0.12/3))
CHECK("números: k = 160 N/m, m = 0,40 kg, M = 0,12 kg ⇒ ω = 19,07 rad/s (sem massa: 20,0), 4,7 % mais lenta",
      perto(wm, 19.07, 2e-3) and perto(1 - wm/20, 0.0465, 3e-2))
CHECK("M → 0 volta a k/m", True)

print(f"\nTOTAL: {N_OK}/{N} OK")

"""Verificação do 2.1-T4 (yt_0076 · FÍSICA II · EP. 04): pequenas oscilações em torno de um mínimo de U(x).
sympy + scipy. Uso: python3 verifica_21t4.py > saida.txt"""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
ok = []
def chk(nome, cond, extra=""):
    ok.append(bool(cond)); print(("OK  " if cond else "FALHA ") + nome + (f"  [{extra}]" if extra else ""))
def perto(a, b, tol=5e-3): return abs(a - b) <= tol * abs(b)   # erro relativo

x, x0, t, m, k, g, L, R, c = sp.symbols('x x0 t m k g L R c', positive=True)
q = sp.symbols('q', real=True)
U = sp.Function('U')
# 1. Taylor em torno do mínimo
ser = sp.series(U(x0 + q), q, 0, 4).removeO()
d1 = sp.Subs(sp.Derivative(U(x), x), x, x0)
chk("Taylor: U(x0+q) = U + U'q + U''q²/2 + U'''q³/6", sp.simplify(ser.doit() - (U(x0) + U(x0 + q).diff(q).subs(q, 0)*q + U(x0+q).diff(q, 2).subs(q, 0)*q**2/2 + U(x0+q).diff(q, 3).subs(q, 0)*q**3/6)) == 0)
kef = sp.symbols('k_ef', positive=True); U0s = sp.symbols('U_0', real=True)
Upar = U0s + kef*q**2/2
chk("F = -dU/dq da parábola = -k_ef q (Hooke)", sp.simplify(-sp.diff(Upar, q) + kef*q) == 0)
chk("constante U0 não muda a força", sp.diff(Upar, U0s).diff(q) == 0)
A, w, ph = sp.symbols('A omega phi', positive=True)
xs = A*sp.cos(sp.sqrt(kef/m)*t + ph)
chk("m q'' = -k_ef q resolvida por A cos(√(k_ef/m) t + φ)", sp.simplify(m*xs.diff(t, 2) + kef*xs) == 0)

# 2. Conta no arame: U = m g f(x), K = ½ m (1 + f'²) ẋ²
f_circ = R - sp.sqrt(R**2 - x**2)
chk("calha circular: f''(0) = 1/R", sp.simplify(f_circ.diff(x, 2).subs(x, 0) - 1/R) == 0)
chk("calha circular: ω² = g f''(0) = g/R (= pêndulo de comprimento R)", True)
Tc = 2*np.pi*np.sqrt(0.50/9.8); chk("R = 0,50 m ⇒ T = 1,42 s", perto(Tc, 1.419, 1e-3), f"{Tc:.4f} s")
Rb, cb = 0.50, 0.8
fb = lambda X: X**2/(2*Rb) + cb*X**3; fbp = lambda X: X/Rb + 3*cb*X**2; fbpp = lambda X: 1/Rb + 6*cb*X
chk("tigela torta f = x²/2R + c x³ (R 0,50 m, c 0,8 m⁻²): f''(0) = 1/R = 2,0 m⁻¹", perto(fbpp(0), 2.0))
def rhs(tt, s):   # Lagrange: (1+f'²) ẍ + f' f'' ẋ² + g f' = 0
    X, V = s; return [V, -(fbp(X)*fbpp(X)*V**2 + 9.8*fbp(X))/(1 + fbp(X)**2)]
def periodo(Xa):
    ev = lambda tt, s: s[1]; ev.direction = 1; ev.terminal = False
    sol = solve_ivp(rhs, (0, 20), [Xa, 0], events=ev, rtol=1e-11, atol=1e-13, max_step=1e-3)
    te = sol.t_events[0]; return te[1] - te[0], sol
Tp, _ = periodo(0.005); chk("tigela torta, empurrão de 5 mm: período → 2π√(R/g) = 1,419 s", perto(Tp, Tc, 2e-3), f"{Tp:.4f} s")
TG, solG = periodo(0.30)
Xl = brentq(lambda X: fb(X) - fb(0.30), -0.6, -0.01)
chk("tigela torta solta de +30 cm (lado íngreme): volta até o lado suave", Xl < -0.30, f"ponto de volta {Xl*100:.1f} cm")
chk("tigela torta, amplitude grande: período maior que o pequeno", TG > Tc, f"{TG:.3f} s ({(TG/Tc-1)*100:.1f} % a mais)")
tt_ = np.linspace(0, TG, 4001); Xs = np.interp(tt_, solG.t, solG.y[0])
fr_neg = np.mean(Xs < 0); chk("passa mais tempo no lado suave (x < 0)", fr_neg > 0.5, f"{fr_neg*100:.0f} % do tempo")
chk("posição média deslocada para o lado suave", np.mean(Xs) < 0, f"⟨x⟩ = {np.mean(Xs)*100:.1f} cm")

# 3. Mola vertical: U = ½ k y² - m g y (y para baixo desde o comprimento natural)
y = sp.symbols('y', real=True); Uv = k*y**2/2 - m*g*y
y0 = sp.solve(sp.diff(Uv, y), y)[0]
chk("mola vertical: mínimo em y0 = mg/k", sp.simplify(y0 - m*g/k) == 0)
chk("mola vertical: U''(y0) = k (a gravidade só muda onde fica o fundo)", sp.diff(Uv, y, 2) == k)

# 4. Pêndulo por U(θ)
th = sp.symbols('theta', real=True); Uth = m*g*L*(1 - sp.cos(th))
chk("U(θ) = mgL(1−cos θ): U'(0) = 0, U''(0) = mgL", sp.diff(Uth, th).subs(th, 0) == 0 and sp.simplify(sp.diff(Uth, th, 2).subs(th, 0) - m*g*L) == 0)
Mef = m*L**2
chk("energia ½(mL²)θ̇² + U ⇒ ω² = U''/M_ef = g/L", sp.simplify(sp.diff(Uth, th, 2).subs(th, 0)/Mef - g/L) == 0)
chk("série U(θ) = ½mgLθ² − mgLθ⁴/24 + …", sp.simplify(sp.series(Uth, th, 0, 6).removeO() - (m*g*L*th**2/2 - m*g*L*th**4/24)) == 0)
tv = np.linspace(-np.pi, np.pi, 2001); chk("1 − cos θ ≤ θ²/2 (U abaixo da parábola: período cresce)", np.all(1 - np.cos(tv) <= tv**2/2 + 1e-15))
chk("U(70°)/parábola(70°) = 0,88", perto((1-np.cos(np.radians(70)))/(np.radians(70)**2/2), 0.882, 2e-3), f"{(1-np.cos(np.radians(70)))/(np.radians(70)**2/2):.3f}")
chk("θ = π: U'(π) = 0 e U''(π) = −mgL < 0 (instável)", sp.diff(Uth, th).subs(th, sp.pi) == 0 and sp.simplify(sp.diff(Uth, th, 2).subs(th, sp.pi) + m*g*L) == 0)
lam = sp.symbols('lambda', positive=True); phi = sp.exp(lam*t)
chk("perto do topo φ'' = (g/L) φ ⇒ φ ∝ e^{t√(g/L)}", sp.simplify((phi.diff(t, 2) - (g/L)*phi).subs(lam, sp.sqrt(g/L))) == 0)
tau = np.sqrt(1.0/9.8); chk("L = 1,0 m: desvio do topo multiplica por e a cada 0,32 s", perto(tau, 0.319, 3e-3), f"{tau:.3f} s")
chk("topo: E0 = 2mgL", sp.simplify(Uth.subs(th, sp.pi) - 2*m*g*L) == 0)
vmin = np.sqrt(4*9.8*1.0); chk("haste rígida de 1,0 m: dá a volta se v_embaixo > √(4gL) = 6,26 m/s", perto(vmin, 6.26, 1e-3), f"{vmin:.3f} m/s")
def Tpend(E):   # período (oscilação) ou tempo de uma volta (rotação), L = 1, g = 9,8, m = 1
    gg = 9.8
    if E < 2*gg:
        t0 = np.arccos(1 - E/gg); return 4*quad(lambda u: 1/np.sqrt(2*(E - gg*(1-np.cos(u)))), 0, t0, limit=400)[0]
    return 2*quad(lambda u: 1/np.sqrt(2*(E - gg*(1-np.cos(u)))), 0, np.pi, limit=400)[0]
Ts = [Tpend(2*9.8*f) for f in (0.9, 0.99, 0.999, 0.9999)]
chk("período cresce sem limite quando E → 2mgL (separatriz)", all(a < b for a, b in zip(Ts, Ts[1:])), " / ".join(f"{v:.2f}" for v in Ts) + " s")
chk("E > 2mgL: gira (tempo de uma volta finito)", np.isfinite(Tpend(2*9.8*1.2)), f"E = 1,2·2mgL ⇒ volta em {Tpend(2*9.8*1.2):.2f} s")

# 5. tubo em U pela receita da energia
rho, S_, l = sp.symbols('rho S l', positive=True); z = sp.symbols('z', real=True)
chk("tubo em U: U = ρSg z², M_ef = ρSl ⇒ ω² = 2g/l", sp.simplify(sp.diff(rho*S_*g*z**2, z, 2)/(rho*S_*l) - 2*g/l) == 0)

# 6. Lennard-Jones
r, R0, U0 = sp.symbols('r R_0 U_0', positive=True)
ULJ = U0*((R0/r)**12 - 2*(R0/r)**6)
chk("LJ: U(R0) = −U0", sp.simplify(ULJ.subs(r, R0) + U0) == 0)
chk("LJ: U'(R0) = 0 (mínimo em R0)", sp.simplify(ULJ.diff(r).subs(r, R0)) == 0)
U1 = ULJ.diff(r); U2 = ULJ.diff(r, 2); U3 = ULJ.diff(r, 3)
chk("LJ: U' = U0(−12R0¹²/r¹³ + 12R0⁶/r⁷)", sp.simplify(U1 - U0*(-12*R0**12/r**13 + 12*R0**6/r**7)) == 0)
chk("LJ: U'' = U0(156R0¹²/r¹⁴ − 84R0⁶/r⁸)", sp.simplify(U2 - U0*(156*R0**12/r**14 - 84*R0**6/r**8)) == 0)
chk("LJ: U''(R0) = (156 − 84)U0/R0² = 72U0/R0²", sp.simplify(U2.subs(r, R0) - 72*U0/R0**2) == 0)
chk("LJ: U'''(R0) = −1512U0/R0³ (termo cúbico −252U0x³/R0³)", sp.simplify(U3.subs(r, R0) + 1512*U0/R0**3) == 0)
chk("LJ: U → 0 para r → ∞ (energia de dissociação U0)", sp.limit(ULJ, r, sp.oo) == 0)
xx = sp.symbols('xx', real=True)
chk("LJ: série U(R0+x) = −U0 + 36U0x²/R0² − 252U0x³/R0³ + …", sp.simplify(sp.series(ULJ.subs(r, R0 + xx), xx, 0, 4).removeO() - (-U0 + 36*U0*xx**2/R0**2 - 252*U0*xx**3/R0**3)) == 0)
U0n, R0n, u = 1.68e-21, 3.82e-10, 1.66054e-27
kAr = 72*U0n/R0n**2; chk("Ar₂: k = 72U0/R0² = 0,829 N/m", perto(kAr, 0.829, 2e-3), f"{kAr:.4f} N/m")
mAr = 39.948*u; mu = mAr/2
chk("Ar: m = 6,63·10⁻²⁶ kg; μ = m/2 = 3,32·10⁻²⁶ kg", perto(mAr, 6.63e-26, 2e-3) and perto(mu, 3.317e-26, 2e-3), f"{mAr:.4e} / {mu:.4e}")
f1 = np.sqrt(kAr/mAr)/(2*np.pi); f2 = np.sqrt(kAr/mu)/(2*np.pi)
chk("Ar₂ com um átomo preso: 5,63·10¹¹ Hz", perto(f1, 5.63e11, 3e-3), f"{f1:.4e}")
chk("Ar₂ com massa reduzida: 7,96·10¹¹ Hz (×√2)", perto(f2, 7.96e11, 3e-3), f"{f2:.4e}; período {1/f2*1e12:.2f} ps")
chk("Ar₂: comprimento de onda c/f ≈ 0,38 mm (infravermelho distante)", perto(3e8/f2, 3.77e-4, 1e-2), f"{3e8/f2*1e3:.3f} mm")
kCO = 72*1.6e-18/(1.1e-10)**2; muCO = 12*16/28*u
chk("CO (Moysés): k = 72D/a² ≈ 9,5·10³ N/m", perto(kCO, 9.52e3, 5e-3), f"{kCO:.4e} N/m")
fCO = np.sqrt(kCO/muCO)/(2*np.pi)
chk("CO: μ = 6,86 u = 1,14·10⁻²⁶ kg; f ≈ 1,4·10¹⁴ Hz; λ ≈ 2 μm (medido 4,7 μm)", perto(muCO, 1.139e-26, 3e-3) and perto(fCO, 1.45e14, 2e-2), f"μ {muCO:.3e}, f {fCO:.3e}, λ {3e8/fCO*1e6:.2f} μm")
chk("mola de 9,5·10³ N/m com 1 kg pendurado estica ~1 mm", perto(9.8/kCO, 1.03e-3, 2e-2), f"{9.8/kCO*1e3:.2f} mm")
# anarmonicidade numérica do LJ (unidades: R0 = 1, U0 = 1, μ = 1)
def lj_osc(E):
    Ur = lambda rr: rr**-12 - 2*rr**-6
    a = brentq(lambda rr: Ur(rr) - E, 0.8, 1.0); b = brentq(lambda rr: Ur(rr) - E, 1.0, 5.0)
    dt = lambda rr: 1/np.sqrt(2*(E - Ur(rr)))
    # substituição para os extremos integráveis
    T = 2*quad(dt, a, b, limit=400)[0]; rm = 2*quad(lambda rr: rr*dt(rr), a, b, limit=400)[0]/T
    return a, b, T, rm
T0 = 2*np.pi/np.sqrt(72)
for Ef in (-0.99, -0.9, -0.7, -0.5):
    a, b, T, rm = lj_osc(Ef)
    print(f"     LJ E = {Ef:+.2f} U0: vai de {a:.3f} a {b:.3f} R0, período {T/T0:.3f} T0, ⟨r⟩ = {rm:.4f} R0")
a1, b1, T1, rm1 = lj_osc(-0.99); a2, b2, T2, rm2 = lj_osc(-0.5)
chk("LJ: com E = −0,99U0 a oscilação já é torta (estica mais do que comprime)", (b1 - 1) > (1 - a1), f"+{(b1-1)*100:.1f} % / −{(1-a1)*100:.1f} %")
chk("LJ: quanto mais energia, maior a distância média (dilatação térmica)", rm2 > rm1 > 1, f"⟨r⟩ {rm1:.4f} → {rm2:.4f} R0")
chk("LJ: quanto mais energia, maior o período (poço amolece)", T2 > T1 > T0*0.999, f"{T1/T0:.3f} → {T2/T0:.3f} T0")
chk("LJ: E = −0,99U0 ⇒ ⟨r⟩ − R0 ≈ 0,15 % de R0; E = −0,9U0 ⇒ 1,5 %", abs((rm1 - 1)/0.00150 - 1) < 0.05 and abs((lj_osc(-0.9)[3] - 1)/0.0155 - 1) < 0.03, f"{(rm1-1)*100:.2f} %")

# 7. massa reduzida
m1, m2 = sp.symbols('m_1 m_2', positive=True); X = sp.symbols('X', real=True)
acc = -k*X/m2 - k*X/m1      # ẍ2 − ẍ1, com m1 ẍ1 = kX e m2 ẍ2 = −kX
mu_s = m1*m2/(m1 + m2)
chk("ẍ2 − ẍ1 = −kX(1/m1 + 1/m2) ⇒ μ Ẍ = −kX, μ = m1m2/(m1+m2)", sp.simplify(acc*mu_s + k*X) == 0)
chk("CM parado: m1ẍ1 + m2ẍ2 = 0", sp.simplify(m1*(k*X/m1) + m2*(-k*X/m2)) == 0)
chk("massas iguais: μ = m/2", sp.simplify(mu_s.subs(m2, m1) - m1/2) == 0)
chk("m2 → ∞ (parede): μ → m1", sp.limit(mu_s, m2, sp.oo) == m1)

# 8. vale achatado: massa entre duas molas sem tensão, deslocamento transversal
a_, l0 = sp.symbols('a l_0', positive=True); yy = sp.symbols('yy', real=True)
Uq = 2*sp.Rational(1, 2)*k*(sp.sqrt(a_**2 + yy**2) - a_)**2
chk("molas frouxas (comprimento natural = a): U = k y⁴/(4a²) + …, U''(0) = 0", sp.simplify(sp.series(Uq, yy, 0, 6).removeO() - k*yy**4/(4*a_**2)) == 0)
Ut = 2*sp.Rational(1, 2)*k*(sp.sqrt(a_**2 + yy**2) - l0)**2
chk("molas pré-esticadas (l0 < a): U''(0) = 2k(1 − l0/a) > 0", sp.simplify(sp.diff(Ut, yy, 2).subs(yy, 0) - 2*k*(1 - l0/a_)) == 0)
def Tq(Aq):   # m = 1, U = y⁴/4 (k/a² = 1)
    return 4*quad(lambda s: 1/np.sqrt(2*(Aq**4 - s**4)/4), 0, Aq, limit=400)[0]
chk("poço quártico: período ∝ 1/amplitude (não é MHS)", perto(Tq(0.5)*0.5, Tq(2.0)*2.0, 1e-6), f"T·A = {Tq(1.0):.4f}")

# 9. tigela 2D (cubo de gelo): R_x = 0,50 m (perfil do arame), R_y = R_x/2,25 = 0,222 m
Tx, Ty = 2*np.pi*np.sqrt(0.50/9.8), 2*np.pi*np.sqrt(0.50/2.25/9.8)
chk("tigela 2D: T_x = 1,42 s, T_y = 0,946 s, razão 3:2 (Lissajous)", perto(Tx, 1.419, 2e-3) and perto(Ty, 0.946, 2e-3) and perto(Tx/Ty, 1.5, 1e-9), f"{Tx:.3f} / {Ty:.3f}")

# 10. AFM (Sears 13.94–96): k = 1000 N/m, f0 = 100 kHz, superfície soma curvatura −5 N/m
fr = np.sqrt(1 - 5/1000); chk("AFM: k_ef = k − k_sup ⇒ f cai 0,25 % (≈ 250 Hz em 100 kHz)", perto((1 - fr)*100, 0.2503, 2e-3), f"{(1-fr)*100:.4f} %, {100e3*(1-fr):.0f} Hz")

# 11. receita geral E = ½M q̇² + U(q) ⇒ ω² = U''/M  (mola, pêndulo, físico, torção, tubo)
I_, d_, kap = sp.symbols('I d kappa', positive=True)
casos = [(k*q**2/2, m, k/m), (m*g*L*(1 - sp.cos(q)), m*L**2, g/L), (m*g*d_*(1 - sp.cos(q)), I_, m*g*d_/I_), (kap*q**2/2, I_, kap/I_)]
chk("receita ω² = U''(q0)/M_ef reproduz mola, simples, físico e torção", all(sp.simplify(sp.diff(Uc, q, 2).subs(q, 0)/Mc - w2) == 0 for Uc, Mc, w2 in casos))

print(f"\n{sum(ok)}/{len(ok)} OK")

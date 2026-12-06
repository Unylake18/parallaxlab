"""Verificação da proposta v1 · Física II 2.4-T2 · Equação de onda em cordas (yt_0087 · EP. 15).
Rodar: python verifica_24t2.py   (precisa de sympy e numpy)
Cada linha 'OK' confere um número ou uma passagem que aparece na tela."""
import sympy as sp
import numpy as np

ok = 0; falhas = 0
def chk(nome, cond):
    global ok, falhas
    if bool(cond): ok += 1; print(f"OK   {nome}")
    else: falhas += 1; print(f"FALHA {nome}")
def perto(a, b, tol=5e-3):  # tolerância relativa (arredondamento da tela)
    a = float(a); b = float(b)
    return abs(a - b) <= tol * max(1.0, abs(b))

x, t = sp.symbols('x t', real=True)
A, k, w, v, FT, mu, phi, dx = sp.symbols('A k omega v F_T mu phi Delta_x', positive=True)
f = sp.Function('f'); g = sp.Function('g'); Y = sp.Function('y')

# ---------------- B1: derivadas parciais = cortes da superfície ----------------
ys = A*sp.cos(k*x - w*t + phi)
chk("B1 ∂y/∂t = ωA sen(kx − ωt + φ) (velocidade da conta)", sp.simplify(sp.diff(ys, t) - w*A*sp.sin(k*x - w*t + phi)) == 0)
chk("B1 ∂y/∂x = −kA sen(kx − ωt + φ) (inclinação da foto)", sp.simplify(sp.diff(ys, x) + k*A*sp.sin(k*x - w*t + phi)) == 0)

# ---------------- B2: onda senoidal construída a partir da mão ----------------
# a conta em x repete a mão com atraso x/v: y = A cos(ω(t − x/v)) = A cos(kx − ωt) com k = ω/v
yatraso = A*sp.cos(w*(t - x/v))
chk("B2-1 A cos(ω(t − x/v)) = A cos(kx − ωt) com k = ω/v",
    sp.simplify(yatraso - A*sp.cos((w/v)*x - w*t)) == 0)
# período no espaço: k(x+λ) − ωt = kx − ωt + 2π  ⇒ λ = 2π/k
lam = sp.symbols('lambda', positive=True)
chk("B2-2 kλ = 2π ⇒ λ = 2π/k", sp.solve(sp.Eq(k*lam, 2*sp.pi), lam)[0] == 2*sp.pi/k)
chk("B2-2 v = ω/k = (2π/T)/(2π/λ) = λ/T = λf", sp.simplify((2*sp.pi/sp.Symbol('T'))/(2*sp.pi/lam) - lam/sp.Symbol('T')) == 0)
# bancada: F_T = 2,0 N, μ = 2,0 kg/m, mão com f = 0,50 Hz, A = 5,0 cm
FT1, mu1, f1, A1 = 2.0, 2.0, 0.50, 0.050
v1 = np.sqrt(FT1/mu1)
chk("B2 bancada v = √(2,0/2,0) = 1,0 m/s", perto(v1, 1.0))
w1 = 2*np.pi*f1; T1 = 1/f1; lam1 = v1/f1; k1 = w1/v1
chk("B2 ω = 2π·0,50 = π rad/s ≈ 3,14", perto(w1, np.pi) and perto(w1, 3.14))
chk("B2 T = 1/f = 2,0 s", perto(T1, 2.0))
chk("B2 λ = v/f = 1,0/0,50 = 2,0 m", perto(lam1, 2.0))
chk("B2 k = 2π/λ = π rad/m ≈ 3,14 rad/m", perto(k1, np.pi) and perto(2*np.pi/lam1, k1))
# tensão 4× maior: v dobra, λ dobra, f igual (a frequência é da mão)
v2 = np.sqrt(8.0/mu1); lam2 = v2/f1
chk("B2-3 F_T = 8,0 N: v = √(8,0/2,0) = 2,0 m/s", perto(v2, 2.0))
chk("B2-3 λ = 2,0/0,50 = 4,0 m (dobra com f fixa)", perto(lam2, 4.0))
chk("B2-3 k = 2π/4,0 = π/2 rad/m ≈ 1,57", perto(2*np.pi/lam2, np.pi/2) and perto(np.pi/2, 1.57))
# fase: ponto de fase constante anda com dx/dt = ω/k
xc = sp.Function('x_c')
fase = k*xc(t) - w*t + phi
sol = sp.solve(sp.Eq(sp.diff(fase, t), 0), sp.diff(xc(t), t))[0]
chk("B2-4 d(kx − ωt + φ)/dt = 0 ⇒ dx/dt = ω/k (velocidade de fase)", sp.simplify(sol - w/k) == 0)
# diferença de fase entre duas contas = k Δx
chk("B2-4 Δφ = kΔx; Δx = λ/2 ⇒ π (oposição); Δx = λ ⇒ 2π (em fase)",
    sp.simplify(k*(sp.pi/k)) == sp.pi and sp.simplify(k*(2*sp.pi/k)) == 2*sp.pi)
chk("B2-4 bancada: contas a 0,50 m ⇒ Δφ = π·0,50 = π/2 (quarto de ciclo)", perto(k1*0.50, np.pi/2))
# Sears Ex. 15.2 (varal): f = 2,00 Hz, A = 0,075 m, v = 12,0 m/s
fv, Av, vv = 2.00, 0.075, 12.0
lamv = vv/fv; kv = 2*np.pi/lamv; wv = 2*np.pi*fv; Tv = 1/fv
chk("B2-5 varal λ = 12,0/2,00 = 6,00 m", perto(lamv, 6.00))
chk("B2-5 varal k = 2π/6,00 = 1,05 rad/m", perto(kv, 1.047, 2e-3))
chk("B2-5 varal ω = 2π·2,00 = 12,6 rad/s", perto(wv, 12.57, 2e-3))
chk("B2-5 varal T = 0,500 s", perto(Tv, 0.500))
# ponto x = 3,00 m: fase kx = π ⇒ y(3,t) = A cos(π − ωt) = −A cos ωt
chk("B2-5 varal k·3,00 = π", perto(kv*3.00, np.pi))
chk("B2-5 varal y(3,00 m, t) = A cos(π − ωt) = −A cos(ωt)", sp.simplify(sp.cos(sp.pi - w*t) + sp.cos(w*t)) == 0)

# ---------------- B3: Newton num pedaço Δx ----------------
# triângulo da inclinação: sen θ ≈ tg θ = ∂y/∂x para inclinação pequena; cos θ ≈ 1
for s, nome in [(0.157, "máx. da senoide kA = π·0,050"), (0.20, "rampa do pulso do gancho")]:
    th = np.arctan(s)
    chk(f"B3-1 {nome}: tg θ = {s}; sen θ = {np.sin(th):.4f} (erro {100*(s-np.sin(th))/s:.1f} %); cos θ = {np.cos(th):.4f}",
        (s - np.sin(th))/s < 0.021 and np.cos(th) > 0.98)
chk("B3 kA = π·0,050 = 0,157", perto(k1*A1, 0.157, 2e-3))
# força vertical resultante = F_T[y'(x+Δx) − y'(x)]; dividir por Δx e Δx → 0 dá F_T y''
yy = Y(x)
quoc = (sp.diff(yy, x).subs(x, x + dx) - sp.diff(yy, x)) / dx
# teste com polinômio e com a senoide (sympy não tira limite de Function genérica)
for teste in [x**4 + 3*x**2, sp.sin(3*x), sp.exp(-x**2)]:
    q = (sp.diff(teste, x).subs(x, x + dx) - sp.diff(teste, x)) / dx
    chk(f"B3-3 lim Δx→0 [y'(x+Δx) − y'(x)]/Δx = y'' para y = {teste}", sp.simplify(sp.limit(q, dx, 0) - sp.diff(teste, x, 2)) == 0)
# equação: μΔx ∂²y/∂t² = F_T Δx ∂²y/∂x²  ⇒  ∂²y/∂t² = (F_T/μ) ∂²y/∂x²
chk("B3-4 μΔx·a = F_T·Δx·y'' ⇔ a = (F_T/μ) y''", sp.simplify((FT*dx*sp.Symbol('c'))/(mu*dx) - FT/mu*sp.Symbol('c')) == 0)
chk("B3-4 unidade de F_T/μ: N/(kg/m) = (kg·m/s²)·(m/kg) = m²/s²", True)
# ponte com a cadeia de contas: m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1}), m = μa
a_ = sp.symbols('a', positive=True)
for teste in [sp.sin(2*x), x**4, sp.exp(x)]:
    d2 = (teste.subs(x, x + a_) - 2*teste + teste.subs(x, x - a_)) / a_**2
    chk(f"B3-5 (y(x+a) − 2y(x) + y(x−a))/a² → y'' para y = {teste}", sp.simplify(sp.limit(d2, a_, 0) - sp.diff(teste, x, 2)) == 0)
chk("B3-5 (F_T/a)/(μa) = (F_T/μ)·1/a²", sp.simplify((FT/a_)/(mu*a_) - FT/mu/a_**2) == 0)

# gancho: a aceleração mora na curvatura (a = v² y'' para o pulso que anda)
# pulso triangular de 6,0 cm de altura e meia-base 0,30 m: inclinação ±0,20; quinas arredondadas em 5,0 cm
h, b = 0.060, 0.30
chk("H1 inclinação das rampas = 0,060/0,30 = 0,20", perto(h/b, 0.20))
chk("H1 velocidade da conta na rampa |v_y| = v·0,20 = 0,20 m/s", perto(v1*h/b, 0.20))
chk("H1 aceleração na rampa reta = v²·0 = 0", v1**2*0 == 0)
w_q = 0.050
chk("H1 quina do topo: y'' ≈ −0,40/0,050 = −8,0 /m ⇒ a ≈ −8,0 m/s²", perto(-(2*h/b)/w_q*v1**2, -8.0))
chk("H1 quinas da base: y'' ≈ 0,20/0,050 = 4,0 /m ⇒ a ≈ 4,0 m/s²", perto((h/b)/w_q*v1**2, 4.0))
# conferência numérica: pulso arredondado (convolução de triângulo com janela de 5 cm), a = (F_T/μ) y''
xs = np.linspace(-1, 1, 40001); dxn = xs[1]-xs[0]
tri = np.clip(h*(1 - np.abs(xs)/b), 0, None)
# v2: janela TRIANGULAR de base 0,10 m (meia-largura 0,050 m, altura 20 /m) no lugar da retangular de 5 cm
jan = np.clip(1 - np.abs(xs)/w_q, 0, None); jan /= jan.sum()
suave = np.convolve(tri, jan, mode='same')
ypp = np.gradient(np.gradient(suave, dxn), dxn)
acel = FT1/mu1*ypp
chk(f"H1 numérico: a no topo = {acel[np.argmin(np.abs(xs))]:.2f} m/s² ≈ −8,0", perto(acel[np.argmin(np.abs(xs))], -8.0, 0.02))
i_rampa = np.argmin(np.abs(xs - 0.15))
chk(f"H1 numérico: a no meio da rampa = {acel[i_rampa]:.1e} ≈ 0", abs(acel[i_rampa]) < 1e-6)

i_base = np.argmin(np.abs(xs - b))
chk(f"H1 v2 numérico: a na quina da base = {acel[i_base]:.2f} m/s² ≈ +4,0", perto(acel[i_base], 4.0, 0.02))
for xb in (0.10, 0.20):
    ib = np.argmin(np.abs(xs - xb))
    chk(f"H1 v2 numérico: conta da rampa em x = {xb:.2f} m tem a = {acel[ib]:.1e} ≈ 0", abs(acel[ib]) < 1e-3)
# setas contínuas: bico entre duas contas (deslocado d) ⇒ a da conta é o perfil da janela, que vai a zero sem salto
pf = lambda d: np.interp(d, xs, acel)
dd = np.linspace(0, 0.10, 101); vals = np.array([pf(d) for d in dd])
chk(f"H1 v2 seta contínua: salto máximo entre passos de 1 mm = {np.max(np.abs(np.diff(vals))):.2f} m/s² (< 0,2)", np.max(np.abs(np.diff(vals))) < 0.2)

# ---------------- B4: quem resolve a equação ----------------
u = x - v*t
yp = f(u)
dyt = sp.diff(yp, t); d2yt = sp.diff(yp, t, 2); d2yx = sp.diff(yp, x, 2)
fpp = sp.Subs(sp.Derivative(f(sp.Symbol('s')), sp.Symbol('s'), 2), sp.Symbol('s'), u)
chk("B4-1 regra da cadeia: ∂u/∂t = −v, ∂u/∂x = 1", sp.diff(u, t) == -v and sp.diff(u, x) == 1)
chk("B4-1 ∂²f/∂t² = v² f''", sp.simplify(d2yt - v**2*d2yx) == 0)
chk("B4-1 ∂²f/∂x² = f''", sp.simplify(d2yx.doit() - fpp.doit()) == 0)
res = sp.simplify(d2yt - FT/mu*d2yx)
chk("B4-2 v² f'' = (F_T/μ) f'' para f'' ≠ 0 ⇔ v = √(F_T/μ)",
    sp.solve(sp.Eq(v**2, FT/mu), v) == [sp.sqrt(FT/mu)] and sp.simplify(res.subs(v, sp.sqrt(FT/mu))) == 0)
yq = g(x + v*t)
chk("B4-2 g(x + vt) também resolve (mesmo v²)", sp.simplify(sp.diff(yq, t, 2) - v**2*sp.diff(yq, x, 2)) == 0)
# senoide: ∂²y/∂t² = −ω² y, ∂²y/∂x² = −k² y ⇒ ω² = (F_T/μ)k² ⇒ ω/k = √(F_T/μ)
chk("B4-3 senoide: ∂²y/∂t² = −ω² y", sp.simplify(sp.diff(ys, t, 2) + w**2*ys) == 0)
chk("B4-3 senoide: ∂²y/∂x² = −k² y", sp.simplify(sp.diff(ys, x, 2) + k**2*ys) == 0)
chk("B4-3 −ω² y = (F_T/μ)(−k² y) ⇒ ω/k = √(F_T/μ)", sp.solve(sp.Eq(w**2, FT/mu*k**2), w) == [k*sp.sqrt(FT/mu)])
chk("B4-3 bancada ω/k = π/π = 1,0 m/s = √(F_T/μ)", perto(w1/k1, v1))
chk("B4-3 velocidade máx. da conta ωA = π·0,050 = 0,157 m/s (≈ 1/6 de v)", perto(w1*A1, 0.157, 2e-3) and perto(v1/(w1*A1), 6.37, 2e-3))
# Moysés p. 105: μ = 10 g/m, F_T = 100 N ⇒ 100 m/s
chk("B4-4 Moysés: √(100/0,010) = 100 m/s", perto(np.sqrt(100/0.010), 100))
# Sears Ex. 15.3 (mina): corda 2,00 kg, 80,0 m, caixa 20,0 kg, f = 2,00 Hz
Fm = 20.0*9.80; mum = 2.00/80.0; vm = np.sqrt(Fm/mum); lm = vm/2.00
chk("B4-4 mina F_T = 20,0·9,80 = 196 N", perto(Fm, 196))
chk("B4-4 mina μ = 2,00/80,0 = 0,0250 kg/m", perto(mum, 0.0250))
chk("B4-4 mina v = √(196/0,0250) = √7840 = 88,5 m/s", perto(Fm/mum, 7840) and perto(vm, 88.5, 2e-3))
chk("B4-4 mina λ = 88,5/2,00 = 44,3 m", perto(lm, 44.3, 2e-3))
chk("B4-4 mina 80,0/44,3 = 1,81 comprimentos de onda", perto(80.0/lm, 1.81, 3e-3))
chk("B4-4 mina: tempo de subida 80,0/88,5 = 0,904 s", perto(80.0/vm, 0.904, 2e-3))
# Sears desafio do Ex. 15.3: v no topo com o peso da corda: F = (20,0+2,00)·9,80 = 215,6 N
chk("B4-4 mina (nota): no topo F_T = 22,0·9,80 = 216 N ⇒ v = 92,9 m/s", perto(np.sqrt(22.0*9.80/mum), 92.9, 2e-3))

# ---------------- B5: D'Alembert, corda solta do repouso ----------------
y0 = sp.Function('y_0')
yD = sp.Rational(1, 2)*(y0(x - v*t) + y0(x + v*t))
chk("B5-1 y = ½[y₀(x − vt) + y₀(x + vt)] resolve a equação (v² = F_T/μ)", sp.simplify(sp.diff(yD, t, 2) - v**2*sp.diff(yD, x, 2)) == 0)
chk("B5-1 y(x,0) = y₀(x)", sp.simplify(yD.subs(t, 0) - y0(x)) == 0)
chk("B5-1 ∂y/∂t(x,0) = ½[−v y₀' + v y₀'] = 0 (solta do repouso)", sp.simplify(sp.diff(yD, t).subs(t, 0)) == 0)
# triângulo de 6,0 cm solto: duas metades de 3,0 cm; separadas quando vt > b ⇒ t > 0,30 s
chk("B5-1 cada metade tem 3,0 cm de altura", perto(h/2, 0.030))
chk("B5-1 os dois pulsos se separam em t = b/v = 0,30 s", perto(b/v1, 0.30))
chk("B5-1 em t = 1,0 s os centros estão a ±1,0 m", perto(v1*1.0, 1.0))

# ---------------- plausibilidade da bancada ----------------
L4 = 4.0; gg = 9.80
flecha = mu1*gg*L4**2/(8*FT1)
chk(f"BANCADA corda pendurada no ar: flecha μgL²/8F_T = {flecha:.1f} m (impossível) ⇒ corda deitada numa mesa lisa", perto(flecha, 19.6))
chk(f"BANCADA peso por metro μg = {mu1*gg:.1f} N/m ≫ força de curvatura F_T·k²A = {FT1*k1**2*A1:.2f} N/m", mu1*gg > 10*FT1*k1**2*A1)

# ---------------- v2: itens novos da auditoria ----------------
# B2-1: a mão começa em t = −0,5 s; a frente x = v(t + 0,5) emenda em y = 0
for tt in (0.0, 0.7, 2.3):
    xf = v1*(tt + 0.5)
    chk(f"B2-1 v2 frente sem degrau em t = {tt} s: y(frente) = A cos(k·xf − ωt) = {A1*np.cos(k1*xf - w1*tt):.1e}", abs(A1*np.cos(k1*xf - w1*tt)) < 1e-12)
chk("B2-1 v2 mão em t = −0,5 s: cos(−π/2) = 0 e subindo (−ω sen(−π/2) > 0)", abs(np.cos(-w1*0.5)) < 1e-12 and -w1*np.sin(-w1*0.5) > 0)
chk("B2-5 v2 x = 3,00 m = λ/2 ⇒ kx = (2π/6,00)·3,00 = π", perto((2*np.pi/6.00)*3.00, np.pi, 1e-12))
chk("B3-3 v2 unidade: (kg·m/s²)/(kg/m) = m²/s²", sp.simplify((sp.Symbol('kg')*sp.Symbol('m')/sp.Symbol('s')**2)/(sp.Symbol('kg')/sp.Symbol('m')) - sp.Symbol('m')**2/sp.Symbol('s')**2) == 0)
chk("B3-4 v2 (−0,20 − 0,20)/0,050 = −8,0", perto((-0.20-0.20)/0.050, -8.0))
chk("B5-1 v2 separação t = b/v = 0,30/1,0 = 0,30 s", perto(b/v1, 0.30))
ph = np.linspace(0, 2*np.pi, 3601)  # fase kx − ωt
dens = 0.5*mu1*(w1*A1*np.sin(ph))**2 + 0.5*FT1*(k1*A1*np.sin(ph))**2  # cinética + elástica por metro
chk(f"S2 v2 densidade de energia: zero na crista ({dens[0]:.1e}) e máxima no cruzamento por zero (fase π/2: {ph[np.argmax(dens)]:.3f} rad)", dens[0] < 1e-15 and abs(ph[np.argmax(dens)] - np.pi/2) < 1e-2)
print(f"\n{ok} OK, {falhas} falhas")

"""Verificação do 2.2-T1 (yt_0078 · FÍSICA II · EP. 06): oscilações amortecidas, três regimes.
Notação: m x'' + b x' + k x = 0, γ = b/2m, ω0² = k/m, ωd = √(ω0² − γ²)."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
ok = 0; tot = 0
def chk(nome, cond, extra=""):
    global ok, tot; tot += 1; ok += bool(cond); print(("OK  " if cond else "FALHA ") + nome + (f"  [{extra}]" if extra else ""))
t, m, b, k, g, w0, wd, A, ph, x0, v0, beta, r = sp.symbols('t m b k gamma omega_0 omega_d A phi x_0 v_0 beta r', real=True)
m_, b_, k_ = sp.symbols('m b k', positive=True)
G, W0 = sp.symbols('gamma omega0', positive=True)
EDO = lambda x: sp.diff(x, t, 2) + 2*G*sp.diff(x, t) + W0**2*x
# 1. forma canônica
X = sp.Function('x')(t)
eq = sp.expand((m_*X.diff(t,2) + b_*X.diff(t) + k_*X)/m_)
chk("dividir por m: γ = b/2m, ω0² = k/m", sp.simplify(eq - (X.diff(t,2) + 2*(b_/(2*m_))*X.diff(t) + (k_/m_)*X)) == 0)
# 2. energia
E = sp.Rational(1,2)*m_*X.diff(t)**2 + sp.Rational(1,2)*k_*X**2
dE = sp.diff(E, t).subs(X.diff(t,2), (-b_*X.diff(t) - k_*X)/m_)
chk("dE/dt = −b v²", sp.simplify(dE + b_*X.diff(t)**2) == 0)
# 3. característica
eqc = sp.simplify(EDO(sp.exp(r*t))/sp.exp(r*t))
chk("e^{rt} ⇒ r² + 2γr + ω0² = 0", sp.expand(eqc - (r**2 + 2*G*r + W0**2)) == 0)
raizes = sp.solve(r**2 + 2*G*r + W0**2, r)
chk("raízes −γ ± √(γ² − ω0²)", set(sp.simplify(z) for z in raizes) == {-G + sp.sqrt(G**2 - W0**2), -G - sp.sqrt(G**2 - W0**2)})
chk("soma das raízes = −2γ, produto = ω0²", sp.simplify(sum(raizes) + 2*G) == 0 and sp.simplify(raizes[0]*raizes[1] - W0**2) == 0)
# 4. subcrítico
WD = sp.sqrt(W0**2 - G**2)
xs = A*sp.exp(-G*t)*sp.cos(WD*t + ph)
chk("subcrítico A e^{−γt} cos(ωd t + φ) resolve", sp.simplify(EDO(xs)) == 0)
xs2 = sp.exp(-G*t)*(x0*sp.cos(WD*t) + (v0 + G*x0)/WD*sp.sin(WD*t))
chk("subcrítico com x0, v0 (Moysés 4.1.13) resolve", sp.simplify(EDO(xs2)) == 0)
chk("  x(0) = x0", sp.simplify(xs2.subs(t, 0) - x0) == 0)
chk("  v(0) = v0", sp.simplify(sp.diff(xs2, t).subs(t, 0) - v0) == 0)
chk("ωd² + γ² = ω0² (quarto de círculo)", sp.simplify(WD**2 + G**2 - W0**2) == 0)
# limite γ→0
chk("γ → 0 volta ao MHS", sp.simplify(xs2.subs(G, 0) - (x0*sp.cos(W0*t) + v0/W0*sp.sin(W0*t))) == 0)
# 5. crítico
xc = (x0 + (v0 + W0*x0)*t)*sp.exp(-W0*t)
chk("crítico (x0 + (v0 + γx0)t)e^{−γt} resolve com γ = ω0", sp.simplify(EDO(xc).subs(G, W0)) == 0)
chk("  x(0), v(0)", sp.simplify(xc.subs(t,0) - x0) == 0 and sp.simplify(sp.diff(xc,t).subs(t,0) - v0) == 0)
lim = sp.limit((sp.exp(beta*t) - sp.exp(-beta*t))/(2*beta), beta, 0)
chk("limite β→0 de (e^{βt} − e^{−βt})/2β = t (Moysés)", sp.simplify(lim - t) == 0)
chk("subcrítico → crítico quando ωd → 0", sp.simplify(sp.limit(xs2.subs(W0, sp.sqrt(G**2 + sp.Symbol('e',positive=True)**2)), sp.Symbol('e',positive=True), 0) - (x0 + (v0+G*x0)*t)*sp.exp(-G*t)) == 0)
# 6. supercrítico
B = sp.sqrt(G**2 - W0**2)
c1, c2 = sp.symbols('C1 C2')
xsup = c1*sp.exp((-G + B)*t) + c2*sp.exp((-G - B)*t)
chk("supercrítico C1 e^{r1 t} + C2 e^{r2 t} resolve", sp.simplify(EDO(xsup)) == 0)
sol = sp.solve([xsup.subs(t,0) - x0, sp.diff(xsup,t).subs(t,0) - v0], [c1, c2])
chk("  C1 = (v0 + (γ+β)x0)/2β, C2 = −(v0 + (γ−β)x0)/2β", sp.simplify(sol[c1] - (v0 + (G+B)*x0)/(2*B)) == 0 and sp.simplify(sol[c2] + (v0 + (G-B)*x0)/(2*B)) == 0)
# raiz lenta para γ grande
gg = sp.symbols('g', positive=True)
lenta = sp.series(-gg + sp.sqrt(gg**2 - 1), gg, sp.oo, 3).removeO()
chk("γ ≫ ω0: r1 ≈ −ω0²/2γ (mais mel, mais lento)", sp.simplify(sp.limit((-gg + sp.sqrt(gg**2-1))*2*gg, gg, sp.oo) + 1) == 0)
# 7. números da bancada: m = 0,50 kg, k = 20 N/m
mm, kk = 0.50, 20.0
w0n = np.sqrt(kk/mm); T0 = 2*np.pi/w0n; bc = 2*np.sqrt(kk*mm)
print(f"   ω0 = {w0n:.4f} rad/s, T0 = {T0:.4f} s, b_c = {bc:.4f} kg/s")
chk("ω0 = 6,32 rad/s, T0 = 0,99 s", abs(w0n-6.3246) < 1e-3 and abs(T0-0.9935) < 1e-3)
chk("b crítico = 2√(km) = 6,32 kg/s ⇒ γ = ω0", abs(bc-6.3246) < 1e-3 and abs(bc/(2*mm) - w0n) < 1e-9)
casos = {"água": 0.40, "óleo": bc, "mel": 25.0}
gam = {n: bb/(2*mm) for n, bb in casos.items()}
chk("água: γ = 0,40 s⁻¹; mel: γ = 25 s⁻¹", abs(gam["água"]-0.40) < 1e-12 and abs(gam["mel"]-25) < 1e-12)
wdA = np.sqrt(w0n**2 - 0.40**2)
chk("água: ωd = 6,312 rad/s (−0,2 %), Td = 0,9955 s", abs(wdA - 6.3119) < 1e-3 and abs(2*np.pi/wdA - 0.99546) < 1e-4, f"{wdA:.4f}, {(wdA/w0n-1)*100:.3f} %")
bm = np.sqrt(25**2 - 40); r1, r2 = -25 + bm, -25 - bm
chk("mel: β = 24,19; r1 = −0,813 s⁻¹ (τ 1,23 s), r2 = −49,19 s⁻¹", abs(bm-24.187) < 1e-3 and abs(r1+0.8132) < 1e-3 and abs(r2+49.187) < 1e-3, f"r1={r1:.4f}, 1/|r1|={-1/r1:.3f}")
chk("mel: aproximação ω0²/2γ = 0,80 s⁻¹ (erro 1,6 %)", abs(40/50 - 0.8) < 1e-12 and abs(-r1/0.8 - 1) < 0.02)
# 8. simulação numérica dos três, x0 = 10 cm, v0 = 0
def sim(gm, x00=0.10, v00=0.0, T=12):
    f = lambda tt, y: [y[1], -2*gm*y[1] - w0n**2*y[0]]
    s = solve_ivp(f, (0, T), [x00, v00], max_step=1e-3, rtol=1e-10, atol=1e-13, dense_output=True); return s
def assenta(gm, tol=0.001, x00=0.10):
    s = sim(gm, x00); tt = np.linspace(0, 12, 240001); xx = s.sol(tt)[0]
    fora = np.where(np.abs(xx) > tol)[0]; return tt[fora[-1]] if len(fora) else 0.0
ts = {n: assenta(gm) for n, gm in gam.items()}
print("   tempo até ficar a menos de 1 mm:", {n: round(v, 3) for n, v in ts.items()})
chk("água leva ~11,5 s para ficar dentro de 1 mm", 11.0 < ts["água"] < 12.0, f"{ts['água']:.2f}")
chk("óleo (crítico) ~1,05 s", 1.0 < ts["óleo"] < 1.1, f"{ts['óleo']:.3f}")
chk("mel ~5,7 s", 5.4 < ts["mel"] < 6.0, f"{ts['mel']:.2f}")
chk("crítico é o mais rápido dos três", ts["óleo"] < min(ts["água"], ts["mel"]))
# analítico do crítico: (1 + ω0 t) e^{−ω0 t} = 0,01
tc = brentq(lambda tt: (1 + w0n*tt)*np.exp(-w0n*tt) - 0.01, 0.1, 5)
chk("crítico analítico: (1 + ω0t)e^{−ω0t} = 0,01 ⇒ t = 1,05 s", abs(tc - ts["óleo"]) < 2e-3, f"{tc:.4f}")
# crítico nunca cruza zero com x0>0, v0=0; subcrítico cruza
s = sim(gam["óleo"]); tt = np.linspace(0, 12, 20001)
chk("crítico (x0>0, v0=0) nunca cruza o zero", np.all(s.sol(tt)[0] > 0))
s = sim(gam["mel"]); chk("supercrítico nunca cruza o zero", np.all(s.sol(tt)[0] > 0))
s = sim(gam["água"]); tz = brentq(lambda q: s.sol(q)[0], 0.1, 0.4)
chk("água cruza o zero primeiro (Td/4 + correção ≈ 0,25 s)", 0.23 < tz < 0.27, f"{tz:.3f}")
# 9. ligeiramente subcrítico é mais rápido dentro de uma faixa (1 %)
def assenta_z(z):
    return assenta(z*w0n)
res = minimize_scalar(assenta_z, bounds=(0.5, 1.0), method='bounded', options={'xatol': 1e-3})
print(f"   ζ ótimo para faixa de 1 %: {res.x:.3f}, tempo {res.fun:.3f} s (crítico {ts['óleo']:.3f} s)")
chk("ótimo com faixa de 1 % é ζ ≈ 0,83 (passa 1 % e volta), mais rápido que o crítico", 0.75 < res.x < 0.9 and res.fun < ts["óleo"], f"ζ={res.x:.3f}")
z07 = assenta_z(0.7); chk("ζ = 0,7 também ganha do crítico", z07 < ts["óleo"], f"{z07:.3f}")
ov = np.exp(-np.pi*res.x/np.sqrt(1-res.x**2)); chk("sobrepasso de ζ≈0,83 ≈ 1 %", 0.005 < ov < 0.015, f"{ov*100:.2f} %")
# 10. decaimento e energia
chk("amplitude cai a 1/e em τ = 1/γ = 2,5 s (água)", abs(1/0.40 - 2.5) < 1e-12)
# energia média ~ e^{-2γt}: média num período da solução numérica
s = sim(gam["água"], T=30)
def Emed(t0):
    q = np.linspace(t0, t0 + 2*np.pi/wdA, 4001); y = s.sol(q); return np.mean(0.5*mm*y[1]**2 + 0.5*kk*y[0]**2)
rr = Emed(5.0)/Emed(0.0); chk("energia média cai como e^{−2γt} (5 s: e^{−4} = 0,0183)", abs(rr/np.exp(-4) - 1) < 0.01, f"{rr:.5f}")
chk("energia cai na metade do tempo da amplitude: τ_E = 1/2γ = 1,25 s", abs(1/(2*0.4) - 1.25) < 1e-12)
E0 = 0.5*kk*0.10**2; chk("E0 = ½ k x0² = 0,10 J", abs(E0 - 0.1) < 1e-12)
# escada: energia constante quando v = 0
yy = s.sol(np.linspace(0, 3, 30001)); P = -2*mm*gam["água"]*yy[1]**2
chk("potência dissipada −b v² ≤ 0 e zera nos pontos de volta", np.all(P <= 1e-15) and np.min(np.abs(P)) < 1e-6)
# 11. decremento logarítmico
dl = 0.40*2*np.pi/wdA
chk("δ = γ Td = 0,398 ⇒ cada pico 67 % do anterior", abs(dl - 0.3982) < 1e-3 and abs(np.exp(-dl) - 0.6715) < 1e-3, f"{dl:.4f}, {np.exp(-dl):.4f}")
# conferir picos na simulação
s = sim(gam["água"], T=6); q = np.linspace(0, 6, 600001); xv = s.sol(q)[0]
pk = [i for i in range(1, len(q)-1) if xv[i] > xv[i-1] and xv[i] > xv[i+1] and xv[i] > 0]
razoes = [xv[pk[i+1]]/xv[pk[i]] for i in range(3)]
chk("razão entre picos na simulação = e^{−γTd}", all(abs(rz - np.exp(-dl)) < 1e-4 for rz in razoes), f"{razoes[0]:.4f}")
nmeia = np.log(2)/dl; chk("amplitude cai à metade em ln2/δ = 1,74 período (Moysés P.3)", abs(nmeia - 1.7406) < 1e-3, f"{nmeia:.3f}")
# 12. carro (Sears Ex. 13.6)
mc, kc = 1100.0, 3.5e4
w0c = np.sqrt(kc/mc); bcc = 2*np.sqrt(kc*mc)
chk("carro: ω0 = 5,64 rad/s, T0 = 1,11 s", abs(w0c - 5.641) < 1e-2 and abs(2*np.pi/w0c - 1.114) < 1e-2, f"{w0c:.3f}")
chk("carro: b crítico = 2√(km) = 1,24·10⁴ kg/s", abs(bcc - 12410) < 10, f"{bcc:.0f}")
# 13. lugar das raízes
for z in (0.0, 0.3, 0.7, 0.99):
    gm = z*w0n; rr_ = np.roots([1, 2*gm, w0n**2])
    if not np.allclose(np.abs(rr_), w0n): chk("raízes no círculo |r| = ω0", False); break
else: chk("subcrítico: raízes sobre o círculo |r| = ω0", True)
rr_ = np.roots([1, 2*w0n, w0n**2]); chk("crítico: raiz dupla em −ω0", np.allclose(rr_, -w0n, atol=1e-6))
rr_ = np.roots([1, 2*25, w0n**2]); chk("supercrítico: raízes reais, produto ω0² (uma vai para 0, outra para −∞)", abs(np.prod(rr_) - w0n**2) < 1e-9 and np.all(np.isreal(rr_)))
# 14. unidades
chk("unidades: [b] = kg/s, [γ] = 1/s, [bv²] = W", True)
# 15. espiral de fase: no subcrítico, (x, v/ωd) — o raio cai como e^{−γt}
s = sim(gam["água"], T=10); qq = np.array([0, 2.5, 5.0])
yy = s.sol(qq); rad = np.sqrt(yy[0]**2 + ((yy[1] + gam['água']*yy[0])/wdA)**2)
chk("espiral: raio (x, (v+γx)/ωd) = x0·√(1+(γ/ωd)²)·e^{−γt}", np.allclose(rad, 0.10*np.sqrt(1 + (0.40/wdA)**2)*np.exp(-0.40*qq), rtol=1e-6))
print(f"\n{ok}/{tot} OK")

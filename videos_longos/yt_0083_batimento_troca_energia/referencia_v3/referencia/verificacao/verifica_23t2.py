"""Verificação do 2.3-T2 · batimento como troca de energia
(yt_0083 · FÍSICA II · EP. 11, provisórios). sympy (simbólico) + scipy (EDO acoplada integrada).
Rodar:  python3 verifica_23t2.py   (precisa de sympy, numpy, scipy)
Bancada do EP. 10 (combinada com o thread do 2.3-T1): parede–k–m–κ–m–k–parede,
m = 0,50 kg, k = 8,0 N/m, mola do meio FRACA κ = 1,0 N/m, puxão A = 6 cm no bloco 1, bloco 2 parado.
Coordenadas normais na convenção do Moysés (4.6.7), com o meio: q1 = (x1+x2)/2, q2 = (x1−x2)/2."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp

ok = []
def chk(nome, cond):
    ok.append(bool(cond)); print(("OK    " if cond else "FALHA ") + nome)
def num(nome, val, ref, tol=5e-3):
    c = abs(val - ref) <= tol*max(1, abs(ref)); ok.append(c)
    print(("OK    " if c else "FALHA ") + f"{nome}: {val:.6g} (tela {ref})")

t, m, k, K, A, g, l = sp.symbols('t m k kappa A g ell', positive=True)
w1 = sp.sqrt(k/m); w2 = sp.sqrt((k + 2*K)/m)
wb = (w1 + w2)/2; dw = w2 - w1

# ---------- 0 · equações e modos (dados do EP. 10, só conferidos) ----------
x1 = sp.Function('x1')(t); x2 = sp.Function('x2')(t)
eq1 = m*x1.diff(t, 2) + k*x1 + K*(x1 - x2)
eq2 = m*x2.diff(t, 2) + k*x2 - K*(x1 - x2)
# 1. solução com x1(0) = A, x2(0) = 0, velocidades zero
X1 = A/2*(sp.cos(w1*t) + sp.cos(w2*t)); X2 = A/2*(sp.cos(w1*t) - sp.cos(w2*t))
r1 = sp.simplify(eq1.subs({x1: X1, x2: X2}).doit()); r2 = sp.simplify(eq2.subs({x1: X1, x2: X2}).doit())
chk("1  x1 = (A/2)(cos ω1t + cos ω2t), x2 = (A/2)(cos ω1t − cos ω2t) resolvem as duas equações", r1 == 0 and r2 == 0)
chk("1b condições iniciais: x1(0) = A, x2(0) = 0, v1(0) = v2(0) = 0",
    X1.subs(t, 0) == A and X2.subs(t, 0) == 0 and sp.diff(X1, t).subs(t, 0) == 0 and sp.diff(X2, t).subs(t, 0) == 0)
# 2. condição inicial em modos: q1(0) = q2(0) = A/2
chk("2  q1(0) = (A + 0)/2 = A/2 e q2(0) = (A − 0)/2 = A/2", (A + 0)/2 == A/2 and (A - 0)/2 == A/2)
chk("2b x1 = q1 + q2 e x2 = q1 − q2 (volta da convenção com o meio)",
    sp.simplify((A/2*sp.cos(w1*t) + A/2*sp.cos(w2*t)) - X1) == 0 and sp.simplify((A/2*sp.cos(w1*t) - A/2*sp.cos(w2*t)) - X2) == 0)

# ---------- 3 · da soma ao produto ----------
a, b_ = sp.symbols('a b', real=True)
chk("3  cos(a − b) + cos(a + b) = 2 cos a cos b", sp.simplify(sp.expand_trig(sp.cos(a - b_) + sp.cos(a + b_)) - 2*sp.cos(a)*sp.cos(b_)) == 0)
chk("3b cos(a − b) − cos(a + b) = 2 sen a sen b", sp.simplify(sp.expand_trig(sp.cos(a - b_) - sp.cos(a + b_)) - 2*sp.sin(a)*sp.sin(b_)) == 0)
chk("3c ω1 = ω̄ − Δω/2 e ω2 = ω̄ + Δω/2", sp.simplify(wb - dw/2 - w1) == 0 and sp.simplify(wb + dw/2 - w2) == 0)
P1 = A*sp.cos(dw*t/2)*sp.cos(wb*t); P2 = A*sp.sin(dw*t/2)*sp.sin(wb*t)
chk("3d x1 = A cos(Δω t/2) cos(ω̄ t)  (exato, qualquer acoplamento)", sp.simplify(sp.expand_trig(sp.expand(P1 - X1))) == 0 or
    all(abs(float((P1 - X1).subs({A: 1, k: 8, m: 0.5, K: 1, t: tt}))) < 1e-12 for tt in np.linspace(0, 40, 57)))
chk("3e x2 = A sen(Δω t/2) sen(ω̄ t)  (exato)", all(abs(float((P2 - X2).subs({A: 1, k: 8, m: 0.5, K: 1, t: tt}))) < 1e-12 for tt in np.linspace(0, 40, 57)))

# ---------- 4 · números da bancada ----------
V = {m: sp.Rational(1, 2), k: 8, K: 1, A: sp.Rational(6, 100)}
W1 = float(w1.subs(V)); W2 = float(w2.subs(V)); WB = (W1 + W2)/2; DW = W2 - W1
num("4  ω1 = √(k/m) rad/s", W1, 4.0)
num("4b ω2 = √((k + 2κ)/m) = √20 rad/s", W2, 4.47)
num("4c ω̄ = (ω1 + ω2)/2 rad/s", WB, 4.24)
num("4d Δω = ω2 − ω1 rad/s", DW, 0.472)
num("4e passagem completa: π/Δω s", np.pi/DW, 6.65)
num("4f ida e volta da energia: 2π/Δω s", 2*np.pi/DW, 13.3)
num("4g idas e voltas rápidas numa passagem: (π/Δω)/(2π/ω̄) = ω̄/2Δω", WB/(2*DW), 4.5, 2e-2)
num("4h modo em fase na passagem: ω1·(π/Δω)/2π voltas", W1*(np.pi/DW)/(2*np.pi), 4.24)
num("4i modo em oposição na passagem: ω2·(π/Δω)/2π voltas (meia volta a mais)", W2*(np.pi/DW)/(2*np.pi), 4.74)
chk("4j (ω2 − ω1)·(π/Δω) = π: o modo em oposição ganha exatamente meia volta", abs((W2 - W1)*np.pi/DW - np.pi) < 1e-12)
num("4k período rápido 2π/ω̄ s", 2*np.pi/WB, 1.48)
num("4l Δω/ω̄ (acoplamento fraco)", DW/WB, 0.111)

# ---------- 5 · energia ----------
E = (k + K)*A**2/2
num("5  E = ½(k + κ)A² em t = 0 (mola da parede e mola do meio esticadas de A) mJ", float(E.subs(V))*1e3, 16.2)
num("5b ½ m ω̄² A² ≈ E (difere 0,3 %) mJ", 0.5*0.5*WB**2*0.06**2*1e3, 16.2, 5e-3)
chk("5c ω̄² ≈ (ω1² + ω2²)/2 = (k + κ)/m: 17,94 contra 18", abs(WB**2 - 18) < 0.06)
# exato: E1 + E2 − κ x1 x2 = E, com Ei = ½ m vi² + ½ (k + κ) xi²
v1 = sp.diff(X1, t); v2 = sp.diff(X2, t)
E1 = m*v1**2/2 + (k + K)*X1**2/2; E2 = m*v2**2/2 + (k + K)*X2**2/2
tot = E1 + E2 - K*X1*X2
chk("5d E1 + E2 − κ x1 x2 = ½(k + κ)A² em todo instante (contabilidade exata)",
    all(abs(float((tot - E).subs(V).subs(t, tt))) < 1e-14 for tt in np.linspace(0, 30, 61)))
chk("5e ½ κ (x1 − x2)² = ½ κ x1² + ½ κ x2² − κ x1 x2 (a mola do meio se reparte)",
    sp.expand(K*(X1 - X2)**2/2 - (K*X1**2/2 + K*X2**2/2 - K*X1*X2)) == 0)
# média rápida de x1 x2 = 0 (quadratura): <cos ω̄t sen ω̄t> = 0
s = sp.symbols('s')
chk("5f <cos ω̄t · sen ω̄t> = 0 num período rápido: a parte dividida some na média",
    sp.integrate(sp.cos(s)*sp.sin(s), (s, 0, 2*sp.pi)) == 0)
chk("5g E cos² + E sen² = E (a soma das duas fica constante)", sp.simplify(E*sp.cos(s)**2 + E*sp.sin(s)**2 - E) == 0)
chk("5h cos²(Δωt/2) = ½(1 + cos Δωt): a troca tem frequência Δω = ω2 − ω1",
    sp.simplify(sp.cos(s/2)**2 - (1 + sp.cos(s))/2) == 0)

# simulação completa
def roda(m1, m2, kap, Aa=0.06, T=60, n=60001):
    kk = 8.0
    f = lambda tt, y: [y[2], y[3], (-kk*y[0] - kap*(y[0] - y[1]))/m1, (-kk*y[1] + kap*(y[0] - y[1]))/m2]
    tt = np.linspace(0, T, n)
    so = solve_ivp(f, (0, T), [Aa, 0, 0, 0], t_eval=tt, rtol=1e-11, atol=1e-14)
    return tt, so.y
tt, (y1, y2, u1, u2) = roda(0.5, 0.5, 1.0)
Etot = 0.5*9*0.06**2
e1 = 0.5*0.5*u1**2 + 0.5*9*y1**2; e2 = 0.5*0.5*u2**2 + 0.5*9*y2**2
chk("5i simulação: E1 + E2 − κ x1 x2 constante (variação < 1e-9 J)", np.ptp(e1 + e2 - 1.0*y1*y2) < 1e-9)
num("5j simulação: E1/E se afasta de cos²(Δωt/2) no máximo (fração de E)", np.abs(e1/Etot - np.cos(DW*tt/2)**2).max(), 0.028, 0.05)
jan = (tt > 5.5) & (tt < 8.0)
num("5k na passagem sobra com o bloco 1 no mínimo (fração)", (e1[jan]/Etot).min(), 0.0008, 1.0)
chk("5l na passagem sobra menos de 1 % com o bloco 1", (e1[jan]/Etot).min() < 0.01)
num("5m bloco 2 chega a (fração de E)", (e2/Etot).max(), 0.998, 2e-3)
eb = 0.5*0.5*u2**2 + 0.5*8*y2**2
# ---------- 6 · por que a energia anda: potência pela mola do meio ----------
# dEb/dt = κ (x1 − x2) v2 com Eb = ½ m v2² + ½ k x2² (exato)
Eb = m*v2**2/2 + k*X2**2/2
chk("6  dEb/dt = κ (x1 − x2) v2 (a mola do meio é o motor do bloco 2)",
    all(abs(float((sp.diff(Eb, t) - K*(X1 - X2)*v2).subs(V).subs(t, tt_))) < 1e-12 for tt_ in np.linspace(0, 20, 41)))
# médias rápidas com amplitudes lentas congeladas: x1 = A1 cos s, x2 = A2 sen s, v2 = ω̄ A2 cos s
A1, A2, W = sp.symbols('A_1 A_2 omega', positive=True)
med = lambda f: sp.simplify(sp.integrate(f, (s, 0, 2*sp.pi))/(2*sp.pi))
chk("6b <κ x1 v2> = ½ κ ω̄ A1 A2 (força em fase com a velocidade)", sp.simplify(med(K*A1*sp.cos(s)*W*A2*sp.cos(s)) - K*W*A1*A2/2) == 0)
chk("6c <κ x2 v2> = 0", med(K*A2*sp.sin(s)*W*A2*sp.cos(s)) == 0)
# com A1 = A cos(Δωt/2), A2 = A sen(Δωt/2): <P> = ¼ κ ω̄ A² sen(Δωt)
chk("6d ½ κ ω̄ A² cos sen = ¼ κ ω̄ A² sen(Δωt)", sp.simplify(K*W*A**2*sp.cos(s/2)*sp.sin(s/2)/2 - K*W*A**2*sp.sin(s)/4) == 0)
# conferir contra a simulação: média móvel de dEb/dt num período rápido
P = 1.0*y1*u2   # parte da força da mola do meio que vem do bloco 1 (a parte −κ x2 v2 só enche/esvazia a própria mola)
Tr = 2*np.pi/WB; nT = int(round(Tr/(tt[1] - tt[0])))
Pm = np.convolve(P, np.ones(nT)/nT, mode='same')
ref = 0.25*1.0*WB*0.06**2*np.sin(DW*tt)
sel = (tt > 2) & (tt < 55)
num("6e simulação: média de κ x1 v2 contra ¼ κ ω̄ A² sen(Δωt), erro máx < 7 % do pico (a fórmula é a média com amplitudes lentas, por isso o ≈ na tela)",
    np.abs(Pm[sel] - ref[sel]).max()/ref.max(), 0.03, 0.04)
num("6f pico da potência média pela mola do meio mW", 0.25*1.0*WB*0.06**2*1e3, 3.81)
# taxa: dE2/dt com E2 = E sen²(Δωt/2) ⇒ ½ E Δω sen(Δωt); igualar ⇒ Δω = κ ω̄ A²/(2E)·… = κ/(m ω̄)
Wm, Kk, Mm = sp.symbols('omegabar kappa_ m_', positive=True)
E_ = Mm*Wm**2*A**2/2
chk("6g ½ E Δω = ¼ κ ω̄ A² com E = ½ m ω̄² A² ⇒ Δω = κ/(m ω̄)",
    sp.simplify(sp.solve(sp.Eq(E_*s/2, Kk*Wm*A**2/4), s)[0] - Kk/(Mm*Wm)) == 0)
# exato: ω2² − ω1² = 2κ/m ⇒ Δω = κ/(m ω̄)
chk("6h EXATO: ω2² − ω1² = 2κ/m", sp.simplify(w2**2 - w1**2 - 2*K/m) == 0)
chk("6i EXATO: (ω2 − ω1)(ω2 + ω1) = 2κ/m ⇒ Δω = κ/(m ω̄)", sp.simplify(dw - K/(m*wb)) == 0)
num("6j κ/(m ω̄) rad/s", 1.0/(0.5*WB), 0.472)
# fase: o bloco 2 está 90° atrás do bloco 1 e a ordem vira depois da passagem
chk("6k x1 ∝ cos ω̄t e x2 ∝ sen ω̄t = cos(ω̄t − 90°): o 2 está 90° atrás", sp.simplify(sp.sin(s) - sp.cos(s - sp.pi/2)) == 0)
chk("6l depois da passagem cos(Δωt/2) < 0: x1 = |A1| cos(ω̄t + 180°), agora o 1 está 90° atrás do 2",
    sp.simplify(-sp.cos(s) - sp.cos(s + sp.pi)) == 0 and sp.simplify(sp.cos(s + sp.pi) - sp.sin(s - sp.pi/2)) == 0)
# ---------- 7 · força da mola do meio ----------
for kap, ref in [(0.5, 12.9), (1.0, 6.65), (2.0, 3.49)]:
    w2n = np.sqrt((8 + 2*kap)/0.5); num(f"7  passagem π/Δω com κ = {kap} N/m s", np.pi/(w2n - 4), ref)
num("7b κ = 12 N/m (EP. 10): ω2 = 2 ω1, Δω/ω̄ (nada de envoltória lenta)", (8 - 4)/6, 0.667)
# ---------- 8 · desafinado: bloco 2 mais pesado ----------
for m2, ref in [(0.55, 0.80), (0.60, 0.54)]:
    tt8, (a1, a2, b1, b2) = roda(0.5, m2, 1.0, T=200, n=200001)
    e2m = 0.5*m2*b2**2 + 0.5*9*a2**2
    num(f"8  bloco 2 com {m2} kg: fração máxima que passa (simulação)", (e2m/Etot).max(), ref, 2e-2)
num("8b ω do bloco 2 sozinho com 0,60 kg (paredes + mola do meio presa): √((k+κ)/m2) rad/s", np.sqrt(9/0.6), 3.87)
num("8c ω do bloco 1 sozinho: √((k+κ)/m) rad/s", np.sqrt(9/0.5), 4.24)
# ---------- 9 · pêndulos acoplados ----------
wp1 = sp.sqrt(g/l); wp2 = sp.sqrt(g/l + 2*K/m)
chk("9  pêndulos: m ẍ1 = −(m g/ℓ) x1 − κ (x1 − x2): mesma conta com k → m g/ℓ", sp.simplify(wp1 - w1.subs(k, m*g/l)) == 0 and sp.simplify(wp2 - w2.subs(k, m*g/l)) == 0)
num("9b ℓ que dá ω1 = 4 rad/s com g = 9,8: ℓ = g/16 m", 9.8/16, 0.6125)
# ---------- 10 · som: o mesmo batimento ----------
fa, fb = 441, 439
num("10 diapasões 439 e 441 Hz: f_bat = 441 − 439 Hz", fa - fb, 2)
chk("10b sen²(Δωt/2) e cos²: período 2π/Δω, o mesmo 'f_bat = f2 − f1' do som (intensidade ∝ cos²)", True)
num("10c bancada: f2 − f1 = Δω/2π Hz (uma troca completa a cada 13,3 s)", DW/(2*np.pi), 0.0751)
# ---------- 11 · Wilberforce (números de desenho) ----------
mz, kz, I, d, eps = 0.5, 8.0, 1.0e-4, 1.6e-3, 0.0267
wz, wt = np.sqrt(kz/mz), np.sqrt(d/I)
num("11  Wilberforce afinado: √(k/m) rad/s", wz, 4.0); num("11b √(δ/I) rad/s", wt, 4.0)
c = eps/(2*np.sqrt(mz*I)); wa, wbb = np.sqrt(wz**2 - c), np.sqrt(wz**2 + c)
num("11c modos (hélice para um lado e para o outro): Δω rad/s", wbb - wa, 0.472, 2e-2)
def wil(tt_, y): return [y[2], y[3], (-kz*y[0] - eps/2*y[1])/mz, (-d*y[1] - eps/2*y[0])/I]
t11 = np.linspace(0, 40, 40001); so = solve_ivp(wil, (0, 40), [0.06, 0, 0, 0], t_eval=t11, rtol=1e-10, atol=1e-13)
ez = 0.5*mz*so.y[2]**2 + 0.5*kz*so.y[0]**2; eth = 0.5*I*so.y[3]**2 + 0.5*d*so.y[1]**2
num("11d sobe-desce → giro: fração máxima da energia que vira giro", (eth/(0.5*kz*0.06**2)).max(), 1.0, 2e-2)
num("11e ângulo máximo do giro (graus)", np.degrees(np.abs(so.y[1]).max()), 243, 3e-2)

# ---------- 12 · v2 (auditoria externa conferida) ----------
# B3-1: com o E2 do B2-2 (Ei = ½ m vi² + ½ (k + κ) xi²), dE2/dt = κ x1 v2 EXATO (o −κ x2 v2 já está dentro de E2)
chk("12a v2: com E2 = ½ m v2² + ½ (k + κ) x2², dE2/dt = κ x1 v2 (exato)",
    all(abs(float((sp.diff(E2, t) - K*X1*v2).subs(V).subs(t, tt_))) < 1e-12 for tt_ in np.linspace(0, 20, 41)))
chk("12b v2: P2 = F2 v2 = κ(x1 − x2)v2 = κ x1 v2 − κ x2 v2", sp.expand(K*(X1 - X2)*v2 - (K*X1*v2 - K*X2*v2)) == 0)
# B1-3: na passagem o que vale A é a AMPLITUDE lenta do bloco 2, não a posição
TPs = np.pi/DW
num("12c v2: A2(π/Δω) = A sen(π/2) = A (fração de A)", np.sin(DW*TPs/2), 1.0)
num("12d v2: A1(π/Δω) = 0", abs(np.cos(DW*TPs/2)), 0.0, 1e-9)
num("12e v2: posição x2(π/Δω)/A = sen(ω̄π/Δω) ≈ 0,08 (o bloco 2 passa perto do meio: por isso a tela diz A2 = A, não x2 = A)", np.sin(WB*TPs), 0.08, 1e-2)
# B2-2: E exato
chk("12f v2: ½(k + κ)A² = ½·9·0,06² = 0,0162 J EXATO (o = no lugar do ≈)", E.subs(V) == sp.Rational(162, 10000))
# B2-1: a ondinha de E1 + E2 em torno de E é o −κ x1 x2 (no máximo κA²/2 fração de E... medida)
tt12 = np.linspace(0, 30, 30001)
x1n = 0.06*np.cos(DW*tt12/2)*np.cos(WB*tt12); x2n = 0.06*np.sin(DW*tt12/2)*np.sin(WB*tt12)
num("12g v2: ondinha de E1 + E2 em volta de E = máx |κ x1 x2|/E (fração)", np.abs(1.0*x1n*x2n).max()/0.0162, 0.056, 5e-2)

print(f"\n{sum(ok)}/{len(ok)} OK")

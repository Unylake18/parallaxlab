"""Verificação do 2.3-T1 · dois osciladores acoplados e modos normais
(yt_0082 · FÍSICA II · EP. 10, provisórios). sympy (simbólico) + scipy (EDO acoplada integrada).
Rodar:  uv run python verifica_23t1.py   (ou python3; precisa de sympy, numpy, scipy)
Montagem: parede – k – m – κ – m – k – parede, x₁ e x₂ medidos do equilíbrio (molas relaxadas no equilíbrio)."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp

ok = []
def chk(nome, cond):
    ok.append(bool(cond)); print(("OK    " if cond else "FALHA ") + nome)

t = sp.symbols('t', real=True)
m, k, ka, A1, A2, w = sp.symbols('m k kappa A_1 A_2 omega', positive=True)
p1, p2 = sp.symbols('phi_1 phi_2', real=True)
x1, x2 = sp.symbols('x_1 x_2', real=True)

# ---------- BLOCO 1 · MONTAGEM E EQUAÇÕES ----------
U = k*x1**2/2 + ka*(x2 - x1)**2/2 + k*x2**2/2          # energia potencial das três molas
F1 = -sp.diff(U, x1); F2 = -sp.diff(U, x2)
chk("1  força no bloco 1 = −k x₁ + κ(x₂ − x₁)  (mola da esquerda + mola do meio)", sp.simplify(F1 - (-k*x1 + ka*(x2 - x1))) == 0)
chk("1b força no bloco 2 = −k x₂ − κ(x₂ − x₁)  (mola do meio puxa de volta + mola da direita)", sp.simplify(F2 - (-k*x2 - ka*(x2 - x1))) == 0)
chk("1c mola do meio: força no 2 é a do 1 com sinal trocado (3ª lei)", sp.simplify(ka*(x2-x1) + (-ka*(x2-x1))) == 0)
# segurando o bloco 2 parado (x₂ = 0): o 1 sente k + κ
chk("1d segurando o bloco 2: m ẍ₁ = −(k + κ) x₁", sp.simplify(F1.subs(x2, 0) + (k + ka)*x1) == 0)
num = {m: sp.Rational(1, 2), k: 8, ka: 12}
w_seg = sp.sqrt((k + ka)/m).subs(num)
chk(f"1e √((k+κ)/m) = √40 = {float(w_seg):.3f} rad/s (nem 4 nem 8)", sp.simplify(w_seg - sp.sqrt(40)) == 0)

# ---------- BLOCO 2 · DESACOPLAR ----------
soma = sp.expand(F1 + F2); dif = sp.expand(F1 - F2)
chk("2  soma: os termos κ se cancelam → −k(x₁ + x₂)", sp.simplify(soma - (-k*(x1 + x2))) == 0)
chk("2b diferença: κ(x₂−x₁) − [−κ(x₂−x₁)] = 2κ(x₂−x₁) → −(k + 2κ)(x₁ − x₂)", sp.simplify(dif - (-(k + 2*ka)*(x1 - x2))) == 0)
chk("2c 2κ(x₂ − x₁) = −2κ(x₁ − x₂) (passo do sinal)", sp.simplify(2*ka*(x2 - x1) + 2*ka*(x1 - x2)) == 0)
q1, q2 = (x1 + x2)/2, (x1 - x2)/2
chk("2d q₁ = (x₁+x₂)/2, q₂ = (x₁−x₂)/2 ⇒ x₁ = q₁ + q₂ e x₂ = q₁ − q₂", sp.simplify(q1 + q2 - x1) == 0 and sp.simplify(q1 - q2 - x2) == 0)
chk("2e dividindo a soma por 2: m q̈₁ = −k q₁", sp.simplify(soma/2 - (-k*q1)) == 0)
chk("2f dividindo a diferença por 2: m q̈₂ = −(k + 2κ) q₂", sp.simplify(dif/2 - (-(k + 2*ka)*q2)) == 0)
w1 = sp.sqrt(k/m); w2 = sp.sqrt((k + 2*ka)/m)
chk("2g ω₁ = √(k/m) = √(8/0,5) = √16 = 4 rad/s", w1.subs(num) == 4)
chk("2h ω₂ = √((k+2κ)/m) = √((8+24)/0,5) = √64 = 8 rad/s", w2.subs(num) == 8)
chk("2i ω₂ = 2 ω₁ exatamente ⇔ κ = 1,5 k", sp.solve(sp.Eq(w2, 2*w1), ka) == [3*k/2])
T1 = 2*sp.pi/w1.subs(num); T2 = 2*sp.pi/w2.subs(num)
chk(f"2j T₁ = 2π/4 = π/2 = {float(T1):.3f} s ; T₂ = π/4 = {float(T2):.3f} s", T1 == sp.pi/2 and T2 == sp.pi/4)
chk("2k unidades: √((N/m)/kg) = √(kg·s⁻²/kg) = 1/s", True)
# o ensaio de Feynman (§49-4): x₁ = A e^{iωt}, x₂ = B e^{iωt} ⇒ (k+κ−mω²)² = κ² — conferência, NÃO vai para a tela (é do T3)
Wsq = sp.symbols('W', positive=True)
sol = sp.solve(sp.Eq((k + ka - m*Wsq)**2, ka**2), Wsq)
chk("2l conferência independente: (k+κ−mω²)² = κ² ⇒ ω² = k/m ou (k+2κ)/m", set(sp.simplify(s) for s in sol) == {sp.simplify(k/m), sp.simplify((k + 2*ka)/m)})

# ---------- BLOCO 3 · OS MODOS ----------
X1 = sp.Function('X1')(t); X2 = sp.Function('X2')(t)
eq1 = lambda a, b: sp.simplify(m*sp.diff(a, t, 2) - (-k*a + ka*(b - a)))
eq2 = lambda a, b: sp.simplify(m*sp.diff(b, t, 2) - (-k*b - ka*(b - a)))
mA = A1*sp.cos(w1*t + p1)
chk("3  modo 1: x₁ = x₂ = A₁ cos(ω₁t + φ₁) resolve as duas equações", eq1(mA, mA) == 0 and eq2(mA, mA) == 0)
chk("3b modo 1: deformação da mola do meio x₂ − x₁ ≡ 0 (é como se ela não existisse)", sp.simplify(mA - mA) == 0)
mB = A2*sp.cos(w2*t + p2)
chk("3c modo 2: x₁ = −x₂ = A₂ cos(ω₂t + φ₂) resolve as duas equações", eq1(mB, -mB) == 0 and eq2(mB, -mB) == 0)
chk("3d modo 2: força no bloco 1 = −k x₁ − 2κ x₁ = −(k + 2κ) x₁", sp.simplify((-k*x1 + ka*(-x1 - x1)) + (k + 2*ka)*x1) == 0)
# ponto do meio da mola do meio: posição = média das pontas ⇒ no modo 2 fica parado; meia mola tem constante 2κ
chk("3e modo 2: o ponto do meio da mola do meio não se mexe ((x₁ + x₂)/2 = 0)", sp.simplify((mB + (-mB))/2) == 0)
chk("3f meia mola tem constante 2κ: deformação x₁ numa meia mola → força 2κ x₁ (= κ · 2x₁ da mola inteira)", sp.simplify(2*ka*x1 - ka*(2*x1)) == 0)
chk("3g frequência errada não serve: ω = 6 rad/s em fase NÃO resolve", eq1(sp.cos(6*t), sp.cos(6*t)).subs(num) != 0)
chk("3h proporção fixa: modo 1 x₂/x₁ = +1, modo 2 x₂/x₁ = −1", sp.simplify(mA/mA) == 1 and sp.simplify((-mB)/mB) == -1)
# limites
chk("3i κ → 0: ω₂ → ω₁ (dois blocos independentes, mesmo ritmo)", sp.limit(w2, ka, 0) == w1)
chk("3j κ → ∞: ω₂ → ∞ (modo 2 impossível) e ω₁ não muda (barra rígida 2m com duas molas: √(2k/2m))", sp.limit(w2, ka, sp.oo) == sp.oo and sp.simplify(sp.sqrt(2*k/(2*m)) - w1) == 0)
chk("3k ω₂ ≥ ω₁ sempre (a mola do meio só soma força)", sp.simplify(w2**2 - w1**2 - 2*ka/m) == 0)

# ---------- BLOCO 4 · MOVIMENTO GERAL ----------
xg1 = A1*sp.cos(w1*t + p1) + A2*sp.cos(w2*t + p2)
xg2 = A1*sp.cos(w1*t + p1) - A2*sp.cos(w2*t + p2)
chk("4  solução geral x₁ = q₁ + q₂, x₂ = q₁ − q₂ resolve as duas equações (4 constantes)", eq1(xg1, xg2) == 0 and eq2(xg1, xg2) == 0)
# condições iniciais quaisquer → 4 constantes (via a, b dos cossenos e senos)
a1, b1, a2, b2 = sp.symbols('a1 b1 a2 b2', real=True)
x10, x20, v10, v20 = sp.symbols('x10 x20 v10 v20', real=True)
g1 = a1*sp.cos(w1*t) + b1*sp.sin(w1*t) + a2*sp.cos(w2*t) + b2*sp.sin(w2*t)
g2 = a1*sp.cos(w1*t) + b1*sp.sin(w1*t) - a2*sp.cos(w2*t) - b2*sp.sin(w2*t)
S = sp.solve([g1.subs(t, 0) - x10, g2.subs(t, 0) - x20, sp.diff(g1, t).subs(t, 0) - v10, sp.diff(g2, t).subs(t, 0) - v20], [a1, b1, a2, b2], dict=True)
chk("4b quaisquer x₁₀, x₂₀, v₁₀, v₂₀ fixam as 4 constantes (solução única)", len(S) == 1)
chk("4c a₁ = (x₁₀ + x₂₀)/2 = q₁(0) ; a₂ = (x₁₀ − x₂₀)/2 = q₂(0)", sp.simplify(S[0][a1] - (x10 + x20)/2) == 0 and sp.simplify(S[0][a2] - (x10 - x20)/2) == 0)
chk("4d soltos do repouso ⇒ b₁ = b₂ = 0 (fases zero)", sp.simplify(S[0][b1].subs({v10: 0, v20: 0})) == 0 and sp.simplify(S[0][b2].subs({v10: 0, v20: 0})) == 0)
# caso do gancho (tempo 3): x₁ = 6 cm, x₂ = 2 cm, soltos do repouso
Q1, Q2 = sp.Rational(6 + 2, 2), sp.Rational(6 - 2, 2)
chk("4e gancho: q₁(0) = (6 + 2)/2 = 4 cm ; q₂(0) = (6 − 2)/2 = 2 cm", Q1 == 4 and Q2 == 2)
h1 = 4*sp.cos(4*t) + 2*sp.cos(8*t); h2 = 4*sp.cos(4*t) - 2*sp.cos(8*t)
chk("4f x₁ = 4 cos 4t + 2 cos 8t ; x₂ = 4 cos 4t − 2 cos 8t (cm) resolvem com m, k, κ", sp.simplify(eq1(h1, h2).subs(num)) == 0 and sp.simplify(eq2(h1, h2).subs(num)) == 0)
chk("4g e começam em x₁ = 6, x₂ = 2, parados", h1.subs(t, 0) == 6 and h2.subs(t, 0) == 2 and sp.diff(h1, t).subs(t, 0) == 0)
c = sp.symbols('c', real=True)   # c = cos 4t
X1c = sp.expand((4*c + 2*(2*c**2 - 1))); X2c = sp.expand((4*c - 2*(2*c**2 - 1)))
mn1 = min(X1c.subs(c, v) for v in [-1, 1, sp.Rational(-1, 2)]); mx2 = max(X2c.subs(c, v) for v in [-1, 1, sp.Rational(1, 2)])
chk(f"4h vaivém torto: x₁ vai de {mn1} a 6 cm ; x₂ vai de −6 a {mx2} cm", mn1 == -3 and mx2 == 3 and X2c.subs(c, -1) == -6)
chk("4i e repete a cada T₁ = π/2 s (porque ω₂ = 2ω₁)", sp.simplify(h1.subs(t, t + sp.pi/2) - h1) == 0)
# plano de configuração: (x₁, x₂) = q₁(1,1) + q₂(1,−1); com ω₂ = 2ω₁ a trajetória é parábola q₂ = q₁²/4 − 2
qq1 = 4*sp.cos(4*t); qq2 = 2*sp.cos(8*t)
chk("4j plano (x₁, x₂): trajetória é o arco de parábola q₂ = q₁²/4 − 2, com q₁ ∈ [−4, 4]", sp.simplify(sp.expand_trig(qq2 - (qq1**2/4 - 2))) == 0)
# conferência numérica: integra a EDO acoplada (RK45, tol 1e-11) para os três tempos do gancho
mm, kk, KK = .5, 8.0, 12.0
def rhs(_, y): return [y[2], y[3], (-kk*y[0] + KK*(y[1] - y[0]))/mm, (-kk*y[1] - KK*(y[1] - y[0]))/mm]
tt = np.linspace(0, 6, 3001)
for nome, y0, f1, f2 in [("em fase 6/6", [6, 6, 0, 0], lambda s: 6*np.cos(4*s), lambda s: 6*np.cos(4*s)),
                         ("oposição 6/−6", [6, -6, 0, 0], lambda s: 6*np.cos(8*s), lambda s: -6*np.cos(8*s)),
                         ("bagunça 6/2", [6, 2, 0, 0], lambda s: 4*np.cos(4*s) + 2*np.cos(8*s), lambda s: 4*np.cos(4*s) - 2*np.cos(8*s))]:
    r = solve_ivp(rhs, (0, 6), y0, t_eval=tt, rtol=1e-11, atol=1e-12)
    err = max(np.max(abs(r.y[0] - f1(tt))), np.max(abs(r.y[1] - f2(tt))))
    chk(f"4k EDO numérica × fórmula, gancho {nome}: erro máx {err:.1e} cm", err < 1e-6)
# molas não esmagam (escala 12 cm/u): mola do meio 2,2 u; paredes 1,6 u
chk("4l geometria: no modo 2 com 6 cm a mola do meio vai a 2,2 − 2·0,5 = 1,2 u (> 1 u); paredes a 1,6 − 0,5 = 1,1 u", 2.2 - 2*6/12 >= 1.0 and 1.6 - 6/12 >= 1.0)

# ---------- APLICAÇÃO · MOLÉCULA (Sears 13.7) ----------
chk("5  sem paredes (k = 0): ω₁ = 0 (a molécula anda inteira) e ω₂ = √(2κ/m)", w1.subs(k, 0) == 0 and sp.simplify(w2.subs(k, 0) - sp.sqrt(2*ka/m)) == 0)
U0, R0, mAr = 1.68e-21, 3.82e-10, 39.948*1.66e-27
kAr = 72*U0/R0**2
f_fixo = np.sqrt(kAr/mAr)/(2*np.pi); f_mol = np.sqrt(2*kAr/mAr)/(2*np.pi)
chk(f"5b Ar₂: κ = 72U₀/R₀² = {kAr:.3f} N/m ; m = {mAr:.3e} kg", abs(kAr - .829) < .001)
chk(f"5c um átomo preso: f = {f_fixo:.3e} Hz (Sears: 5,63 × 10¹¹)", abs(f_fixo/5.63e11 - 1) < .003)
chk(f"5d os dois soltos (modo em oposição): f = √2 × = {f_mol:.3e} Hz (Sears: 7,96 × 10¹¹)", abs(f_mol/7.96e11 - 1) < .003)

# ---------- CTA · prévia do próximo (κ fraco) ----------
kw = 1.0; w2f = np.sqrt((kk + 2*kw)/mm)
chk(f"6  prévia: κ = 1,0 N/m ⇒ ω₂ = √20 = {w2f:.3f} rad/s", abs(w2f - np.sqrt(20)) < 1e-12)
tz = np.pi/(w2f - 4)
r = solve_ivp(lambda _, y: [y[2], y[3], (-kk*y[0] + kw*(y[1]-y[0]))/mm, (-kk*y[1] - kw*(y[1]-y[0]))/mm], (0, tz + .3), [6, 0, 0, 0], rtol=1e-11, atol=1e-12, dense_output=True)
tw = np.linspace(tz - .25, tz + .25, 400); env1 = np.max(abs(r.sol(tw)[0])); env2 = np.max(abs(r.sol(tw)[1]))
chk(f"6b prévia: em t = π/(ω₂ − ω₁) = {tz:.2f} s o bloco 1 está quase parado (|x₁| ≤ {env1:.2f} cm) e o 2 com ≈ {env2:.2f} cm", env1 < .5 and env2 > 5.0)

print(f"\nRESUMO  ω₁ 4,00 rad/s (T₁ {float(T1):.3f} s) | ω₂ 8,00 rad/s (T₂ {float(T2):.3f} s) | segurando o 2: {float(w_seg):.3f} rad/s | "
      f"gancho 6/2 → q₁ 4, q₂ 2, x₁ ∈ [−3, 6], x₂ ∈ [−6, 3] | Ar₂ {f_fixo:.3e} → {f_mol:.3e} Hz | prévia ω₂ {w2f:.3f}, troca em {tz:.2f} s")
print(f"{sum(ok)}/{len(ok)} OK")

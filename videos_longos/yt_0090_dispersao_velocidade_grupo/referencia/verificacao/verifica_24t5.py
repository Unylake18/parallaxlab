"""Verificação da proposta v1 · Física II 2.4-T5 · Dispersão e velocidade de grupo (yt_0090 · EP. 18).
Rodar: python verifica_24t5.py   (precisa de sympy, numpy e scipy)
Cada linha 'OK' confere um número ou uma passagem que aparece na tela."""
import sympy as sp
import numpy as np
from scipy.integrate import solve_ivp

ok = 0; falhas = 0
def chk(nome, cond):
    global ok, falhas
    if bool(cond): ok += 1; print(f"OK    {nome}")
    else: falhas += 1; print(f"FALHA {nome}")
def perto(a, b, tol=5e-3):
    a = float(a); b = float(b)
    return abs(a - b) <= tol * max(1.0, abs(b))

x, t, xj = sp.symbols('x t x_j', real=True)
A, k, w, a, m, FT, mu, g, w0 = sp.symbols('A k omega a m F_T mu g omega_0', positive=True)

# ---------------- bancada: corda de contas de verdade ----------------
FT1, a1, m1 = 2.0, 0.10, 0.20
mu1 = m1/a1; W0 = np.sqrt(FT1/(m1*a1)); v1 = np.sqrt(FT1/mu1)
chk("A1 μ = m/a = 0,20/0,10 = 2,0 kg/m (a mesma massa por metro da corda lisa)", perto(mu1, 2.0))
chk("A1 v = √(F_T/μ) = √(2,0/2,0) = 1,0 m/s", perto(v1, 1.0))
chk("B1-2 ω₀ = √(F_T/(m a)) = √(2,0/0,020) = 10 rad/s", perto(W0, 10.0))
chk("B1-2 m a = 0,20 · 0,10 = 0,020 kg·m", perto(m1*a1, 0.020))

# ---------------- B1-1: Newton na conta j ----------------
# força vertical da tensão: F_T (y_{j+1} − y_j)/a − F_T (y_j − y_{j−1})/a  (ângulos pequenos, sen ≈ tg)
yjm, yj, yjp = sp.symbols('y_jm y_j y_jp')
Fy = FT*(yjp - yj)/a - FT*(yj - yjm)/a
chk("B1-1 F_y = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})", sp.simplify(Fy - FT/a*(yjp - 2*yj + yjm)) == 0)
for s in (0.10, 0.157, 0.20):
    th = np.arctan(s)
    chk(f"B1-1 inclinação {s}: sen θ ≈ tg θ (erro {100*(s-np.sin(th))/s:.1f} %)", (s - np.sin(th))/s < 0.021)

# ---------------- B1-2: tentativa de onda ----------------
yt = lambda X: A*sp.cos(k*X - w*t)
soma = yt(xj + a) + yt(xj - a)
chk("B1-2 cos(k(x+a) − ωt) + cos(k(x−a) − ωt) = 2cos(ka)·cos(kx − ωt)",
    sp.simplify(sp.expand_trig(soma - 2*sp.cos(k*a)*yt(xj))) == 0)
lap = soma - 2*yt(xj)
chk("B1-2 y_{j+1} − 2y_j + y_{j−1} = (2cos ka − 2)·y_j", sp.simplify(sp.expand_trig(lap - (2*sp.cos(k*a) - 2)*yt(xj))) == 0)
chk("B1-2 ÿ_j = −ω² y_j", sp.simplify(sp.diff(yt(xj), t, 2) + w**2*yt(xj)) == 0)
# −m ω² = (F_T/a)(2cos ka − 2)  ⇒ ω² = (2F_T/(m a))(1 − cos ka)
w2 = sp.solve(sp.Eq(-m*w**2, FT/a*(2*sp.cos(k*a) - 2)), w**2)
w2 = [s for s in sp.solve(sp.Eq(-m*w**2, FT/a*(2*sp.cos(k*a) - 2)), w)]
chk("B1-2 ω² = (2F_T/(m a))(1 − cos ka)", any(sp.simplify(s**2 - 2*FT/(m*a)*(1 - sp.cos(k*a))) == 0 for s in w2))
chk("B1-2 1 − cos ka = 2 sen²(ka/2)", sp.simplify(1 - sp.cos(k*a) - 2*sp.sin(k*a/2)**2) == 0)
chk("B1-2 ω² = 4ω₀² sen²(ka/2) ⇒ ω = 2ω₀ sen(ka/2)",
    sp.simplify(2*FT/(m*a)*(1 - sp.cos(k*a)) - 4*(FT/(m*a))*sp.sin(k*a/2)**2) == 0)
wk = lambda K: 2*W0*np.sin(K*a1/2)

# ---------------- B1-3: relação de dispersão, teto, limite contínuo ----------------
kmax = np.pi/a1
chk("B1-3 teto: ka/2 = π/2 ⇒ k = π/a = 31,4 rad/m", perto(kmax, 31.4, 2e-3))
chk("B1-3 ω_máx = 2ω₀ = 20 rad/s", perto(wk(kmax), 20.0))
chk("B1-3 f_máx = 20/2π = 3,18 Hz", perto(20/(2*np.pi), 3.18, 2e-3))
chk("B1-3 λ_mín = 2π/k_máx = 2a = 0,20 m", perto(2*np.pi/kmax, 0.20))
ser = sp.series(2*w0*sp.sin(k*a/2), k, 0, 4).removeO()
chk("B1-3 ka ≪ 1: 2ω₀ sen(ka/2) ≈ ω₀ a k − ω₀ a³k³/24", sp.simplify(ser - (w0*a*k - w0*a**3*k**3/24)) == 0)
chk("B1-3 ω₀ a = √(F_T/(m a))·a = √(F_T a/m) = √(F_T/μ) com μ = m/a",
    sp.simplify(sp.sqrt(FT/(m*a))*a - sp.sqrt(FT/(m/a))) == 0)
chk("B1-3 bancada ω₀ a = 10 · 0,10 = 1,0 m/s = v", perto(W0*a1, v1))

# ---------------- B1-4: tabela da velocidade de fase ----------------
tab = {}
for lam, vf_tela, f_tela in [(2.0, 0.996, 0.50), (1.0, 0.984, 0.984), (0.40, 0.900, 2.25), (0.30, 0.827, 2.76), (0.25, 0.757, 3.03), (0.20, 0.637, 3.18)]:
    K = 2*np.pi/lam; W = wk(K); vf = W/K; vg = W0*a1*np.cos(K*a1/2)
    tab[lam] = (K, W, vf, vg)
    chk(f"B1-4 λ = {lam:.2f} m: k = {K:.2f} rad/m, ω = {W:.2f} rad/s, f = {W/2/np.pi:.2f} Hz, v_φ = {vf:.3f} m/s",
        perto(vf, vf_tela, 1.5e-3) and perto(W/2/np.pi, f_tela, 3e-3))
K4, W4, vf4, vg4 = tab[0.40]
chk("B1-4 λ = 0,40 m: ka/2 = 15,7·0,10/2 = π/4", perto(K4*a1/2, np.pi/4))
chk("B1-4 ω = 20 sen(π/4) = 20·√2/2 = 10√2 ≈ 14,1 rad/s", perto(W4, 10*np.sqrt(2)) and perto(W4, 14.14, 1e-3))
chk("B1-4 v_φ = ω/k = 14,1/15,7 = 0,90 m/s (exato 2√2/π)", perto(vf4, 2*np.sqrt(2)/np.pi) and perto(vf4, 0.90, 1e-2))
chk("B1-4 v_φ(λ) = v·sen(ka/2)/(ka/2): fórmula fechada confere", perto(vf4, v1*np.sin(np.pi/4)/(np.pi/4)))

# ---------------- B2-1: duas ondas ----------------
k1s, k2s, w1s, w2s = sp.symbols('k_1 k_2 omega_1 omega_2', positive=True)
P = k1s*x - w1s*t; Q = k2s*x - w2s*t
chk("B2-1 cos P + cos Q = 2 cos((P − Q)/2) cos((P + Q)/2)",
    sp.simplify(sp.expand_trig(sp.cos(P) + sp.cos(Q) - 2*sp.cos((P - Q)/2)*sp.cos((P + Q)/2))) == 0)
chk("B2-1 (P − Q)/2 = (Δk/2)x − (Δω/2)t", sp.expand((P - Q)/2 - ((k1s - k2s)/2*x - (w1s - w2s)/2*t)) == 0)
chk("B2-1 (P + Q)/2 = k̄ x − ω̄ t", sp.expand((P + Q)/2 - ((k1s + k2s)/2*x - (w1s + w2s)/2*t)) == 0)
# B2-2 velocidades: fase constante na portadora e na envoltória
xc = sp.Function('x_c'); kb, wb, dk, dw = sp.symbols('kbar omegabar Delta_k Delta_omega', positive=True)
sol_f = sp.solve(sp.Eq(sp.diff(kb*xc(t) - wb*t, t), 0), sp.diff(xc(t), t))[0]
sol_g = sp.solve(sp.Eq(sp.diff(dk/2*xc(t) - dw/2*t, t), 0), sp.diff(xc(t), t))[0]
chk("B2-2 crista: d(k̄x − ω̄t)/dt = 0 ⇒ v_φ = ω̄/k̄", sp.simplify(sol_f - wb/kb) == 0)
chk("B2-2 envoltória: d((Δk/2)x − (Δω/2)t)/dt = 0 ⇒ v_g = Δω/Δk", sp.simplify(sol_g - dw/dk) == 0)
# exemplo numérico das duas ondas: λ₁ = 0,38 m e λ₂ = 0,42 m (vizinhas de 0,40)
L1, L2 = 0.38, 0.42; Ka, Kb = 2*np.pi/L1, 2*np.pi/L2; Wa, Wb = wk(Ka), wk(Kb)
chk(f"B2-3 λ₁ = 0,38 m: k₁ = {Ka:.2f}, ω₁ = {Wa:.2f}; λ₂ = 0,42 m: k₂ = {Kb:.2f}, ω₂ = {Wb:.2f}",
    perto(Ka, 16.53, 1e-3) and perto(Kb, 14.96, 1e-3) and perto(Wa, 14.71, 1e-3) and perto(Wb, 13.60, 1e-3))
chk(f"B2-3 Δω/Δk = {(Wa-Wb):.2f}/{(Ka-Kb):.2f} = {(Wa-Wb)/(Ka-Kb):.3f} ≈ 0,71 m/s", perto((Wa - Wb)/(Ka - Kb), 0.707, 1e-2))
chk(f"B2-3 comprimento do grupo (meio período da envoltória) = 2π/Δk = {2*np.pi/(Ka-Kb):.2f} m ≈ 4,0 m", perto(2*np.pi/(Ka - Kb), 3.99, 5e-3))
# B2-4 corda lisa: ω = v k ⇒ v_g = v_φ = v
chk("B2-4 corda lisa ω = v k: dω/dk = ω/k = v", sp.diff(sp.Symbol('v')*k, k) == sp.Symbol('v'))

# ---------------- B3-1: v_g na cadeia ----------------
vg_s = sp.diff(2*w0*sp.sin(k*a/2), k)
chk("B3-1 dω/dk = 2ω₀ · cos(ka/2) · a/2 = ω₀ a cos(ka/2)", sp.simplify(vg_s - w0*a*sp.cos(k*a/2)) == 0)
chk("B3-1 λ = 0,40 m: cos(π/4) = √2/2 (triângulo 45°) ⇒ v_g = 1,0·0,707 = 0,71 m/s", perto(vg4, np.sqrt(2)/2) and perto(vg4, 0.71, 1e-2))
chk("B3-1 v_g/v_φ = cos(π/4)/(sen(π/4)/(π/4)) = π/4 = 0,785", perto(vg4/vf4, np.pi/4))
chk("B3-1 crista anda dentro do grupo a v_φ − v_g = 0,90 − 0,71 = 0,19 m/s", perto(vf4 - vg4, 0.19, 2e-2))
# Moysés (5.5.21): v_g = v_φ + k dv_φ/dk
vphi = 2*w0*sp.sin(k*a/2)/k
chk("B3-1 conferência pela forma do Moysés: v_φ + k dv_φ/dk = dω/dk", sp.simplify(vphi + k*sp.diff(vphi, k) - vg_s) == 0)
# B3-3 borda: λ = 2a
Kz, Wz, vfz, vgz = tab[0.20]
chk("B3-3 λ = 2a = 0,20 m: v_g = cos(π/2) = 0 (grupo parado)", abs(vgz) < 1e-12)
chk("B1-4 v2 λ = 0,25 m (3º exemplo que anda): ka/2 = 2π/5 = 72°, ω = 20 sen 72° = 19,0 rad/s, v_φ = 19,0/25,1 ≈ 0,76 m/s", perto(tab[0.25][2], 0.757, 2e-3) and perto(tab[0.25][1], 19.02, 1e-3))
# v2: em k = π/a a onda NÃO anda: y_j = A cos(πj − ωt) = A (−1)^j cos ωt (onda parada; ±π/a são o mesmo estado das contas)
jj = np.arange(8); tt_ = 0.137
chk("B3-3 v2 λ = 2a: A cos(πj − ωt) = A(−1)^j cos ωt (ziguezague parado, nenhuma crista anda)", np.allclose(np.cos(np.pi*jj - 20*tt_), (-1.0)**jj*np.cos(20*tt_)))
chk("B3-3 v2 k = +π/a e k = −π/a dão o mesmo deslocamento em todas as contas", np.allclose(np.cos(np.pi*jj), np.cos(-np.pi*jj)))
chk("B3-3 λ = 0,20 m: sen(k a j) com ka = π ⇒ contas vizinhas em oposição (ziguezague)", perto(np.cos(Kz*a1), -1.0))
# desafio do CTA: v_g = v/2 ⇔ cos(ka/2) = 1/2 ⇔ ka/2 = π/3 ⇔ λ = 3a
lam_d = 2*np.pi/(2*np.pi/3/a1*1)  # ka = 2π/3 ⇒ k = 2π/(3a) ⇒ λ = 3a
K3, W3, vf3, vg3 = tab[0.30]
chk("S2 desafio: v_g = v/2 ⇔ cos(ka/2) = 1/2 ⇔ ka/2 = π/3 ⇔ λ = 3a (= 0,30 m aqui; 15 cm com a = 5 cm)", perto(vg3, 0.5) and perto(3*a1, 0.30))
# evanescente acima do teto (B3-4): ω = 2π·4,0 Hz
We = 2*np.pi*4.0; ch = We**2/(2*W0**2) - 1; kap = np.arccosh(ch)
chk(f"B3-4 4,0 Hz: ω = {We:.1f} rad/s > 20 ⇒ cos(ka) = 1 − ω²/2ω₀² = {1-We**2/(2*W0**2):.2f} < −1 (sem k real)", 1 - We**2/(2*W0**2) < -1)
chk(f"B3-4 4,0 Hz: amplitude cai {np.exp(-kap):.2f}× por conta, com sinal trocado (y_j ∝ (−1)^j e^(−κ a j), κa = {kap:.2f})",
    perto(np.exp(-kap), 0.244, 1e-2))
# conferência: y_j = (−1)^j r^j resolve a equação da cadeia com ω = 4 Hz
r = np.exp(-kap); j = 5
lhs = -m1*We**2*((-1)**j*r**j); rhs = FT1/a1*((-1)**(j+1)*r**(j+1) - 2*(-1)**j*r**j + (-1)**(j-1)*r**(j-1))
chk("B3-4 perfil evanescente satisfaz m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})", perto(lhs, rhs, 1e-9))

# ---------------- B5: água profunda (Moysés, Problema 5 do cap. 5) ----------------
lam_s = sp.symbols('lambda', positive=True)
vphi_w = sp.sqrt(g*lam_s/(2*sp.pi))
chk("B5-1 λ = 2π/k ⇒ gλ/2π = g/k ⇒ v_φ = √(g/k)", sp.simplify(vphi_w.subs(lam_s, 2*sp.pi/k) - sp.sqrt(g/k)) == 0)
ww = k*sp.sqrt(g/k)
chk("B5-1 ω = k v_φ = k √(g/k) = √(g k)", sp.simplify(ww - sp.sqrt(g*k)) == 0)
vgw = sp.diff(sp.sqrt(g*k), k)
chk("B5-1 dω/dk = g / (2√(g k)) = ½ √(g/k)", sp.simplify(vgw - sp.sqrt(g/k)/2) == 0)
chk("B5-1 v_g = ½ v_φ", sp.simplify(vgw/sp.sqrt(g/k) - sp.Rational(1, 2)) == 0)
G = 9.8; Lw = 1.0; Kw = 2*np.pi/Lw
chk(f"B5-2 λ = 1,0 m: v_φ = √(9,8·1,0/2π) = {np.sqrt(G*Lw/2/np.pi):.2f} m/s", perto(np.sqrt(G*Lw/2/np.pi), 1.25, 3e-3))
chk(f"B5-2 λ = 1,0 m: v_g = 1,25/2 = {np.sqrt(G*Lw/2/np.pi)/2:.2f} m/s", perto(np.sqrt(G*Lw/2/np.pi)/2, 0.62, 1e-2))
chk(f"B5-2 λ = 1,0 m: k = 6,28 rad/m, ω = √(9,8·6,28) = {np.sqrt(G*Kw):.2f} rad/s, T = {2*np.pi/np.sqrt(G*Kw):.2f} s",
    perto(np.sqrt(G*Kw), 7.85, 2e-3) and perto(2*np.pi/np.sqrt(G*Kw), 0.80, 2e-3))
Ld, Td = sp.symbols("L T", positive=True)
chk("B5-2 análise dimensional: √(g λ) tem unidade de velocidade", sp.simplify(sp.sqrt(Ld/Td**2*Ld) - Ld/Td) == 0)
# ondas longas viajam mais rápido: λ = 4,0 m ⇒ v_φ dobra
chk("B5-3 λ = 4,0 m: v_φ = √(9,8·4,0/2π) = 2,50 m/s (4× o comprimento, 2× a velocidade)", perto(np.sqrt(G*4/2/np.pi), 2.50, 3e-3))

# ---------------- simulação da cadeia (o que a tela anima) ----------------
# cadeia longa e periódica (N contas); evolução EXATA pelos modos: cada k anda com o seu ω(k) = 2ω₀ sen(|k|a/2).
# Pacote só com k > 0 (vai para +x): ψ = A·env·e^{ik₀x}; y = Re ψ. É a mesma receita do handoff (cadeia_modos.py).
N = 1200; xs = np.arange(N)*a1
k0 = 2*np.pi/0.40; s0 = 0.50; xc0 = 20.0
psi0 = 0.05*np.exp(-(xs - xc0)**2/(2*s0**2))*np.exp(1j*k0*xs)
kk = 2*np.pi*np.fft.fftfreq(N, d=a1); om = 2*W0*np.abs(np.sin(kk*a1/2))   # v2: sem sign(k), igual ao cadeia_modos.py v2
C = np.fft.fft(psi0)
ts = np.linspace(0, 6.0, 121)
Y = np.array([np.real(np.fft.ifft(C*np.exp(-1j*om*tt))) for tt in ts]).T
YD = np.array([np.real(np.fft.ifft(-1j*om*C*np.exp(-1j*om*tt))) for tt in ts]).T
def energia(i):
    y = Y[:, i]; yd = YD[:, i]
    K = 0.5*m1*yd**2; dU = 0.5*FT1/a1*(np.roll(y, -1) - y)**2
    return K + 0.5*(dU + np.roll(dU, 1))
cent = []; larg = []
for i in range(len(ts)):
    e = energia(i); c = (e*xs).sum()/e.sum(); cent.append(c); larg.append(np.sqrt((e*(xs - c)**2).sum()/e.sum()))
cent = np.array(cent); larg = np.array(larg)
vg_med = np.polyfit(ts, cent, 1)[0]
chk(f"SIM centro da energia anda a {vg_med:.3f} m/s ≈ v_g = 0,707 (não 0,90)", perto(vg_med, 0.707, 1e-2))
# velocidade da crista: segue o máximo local mais perto do centro por 0,5 s
def crista_perto(i, x_ref):
    y = Y[:, i]; idx = [q for q in range(1, N - 1) if y[q] > y[q - 1] and y[q] >= y[q + 1] and y[q] > 0]
    xq = []
    for q in idx:  # interpolação parabólica do pico
        d = 0.5*(Y[q-1, i] - Y[q+1, i])/(Y[q-1, i] - 2*Y[q, i] + Y[q+1, i]); xq.append(xs[q] + d*a1)
    xq = np.array(xq); return xq[np.argmin(abs(xq - x_ref))]
# a crista é seguida por um tempo curto (ela "anda" pelo grupo): passo de 0,05 s
x_c = crista_perto(40, cent[40]); traj = [x_c]
for i in range(41, 61):
    x_c = crista_perto(i, x_c + vf4*(ts[1] - ts[0])); traj.append(x_c)
vf_med = np.polyfit(ts[40:61], traj, 1)[0]
chk(f"SIM crista anda a {vf_med:.3f} m/s ≈ v_φ = 0,900", perto(vf_med, 0.900, 1.5e-2))
chk(f"SIM o grupo se espalha: largura da energia {larg[0]:.3f} → {larg[-1]:.3f} m em 6,0 s (cresce)", larg[-1] > larg[0]*1.05)
w2k = -W0*a1**2/2*np.sin(np.pi/4)
chk(f"SIM ω''(k₀) = −ω₀ a² sen(k₀a/2)/2 = {w2k:.4f} m²/s (origem do espalhamento)", perto(w2k, -0.0354, 1e-2))
cons = [energia(i).sum() for i in (0, 60, 120)]
chk(f"SIM energia total conservada: {cons[0]*1e3:.4f} → {cons[-1]*1e3:.4f} mJ", perto(cons[-1], cons[0], 1e-6))

# ---------------- v2: ziguezague (B3-3) e fila de trens (H1, B3-2, B4-1, B5) ----------------
k0z = np.pi/a1; sz = 0.60; xcz = 60.0
psiz = 0.05*np.exp(-(xs - xcz)**2/(2*sz**2))*np.exp(1j*k0z*xs); Cz = np.fft.fft(psiz)
dz = []; lz = []
for tt in np.linspace(0, 6.0, 61):
    ps = np.fft.ifft(Cz*np.exp(-1j*om*tt)); env = np.abs(ps); q = np.argmax(env)
    dz.append(xs[q]); lz.append(np.sqrt(((xs - xcz)**2*env**2).sum()/(env**2).sum()))
chk(f"SIM v2 ziguezague: centro do grupo deriva {max(abs(np.array(dz) - xcz))*100:.2f} cm em 6 s (< 3 cm; grupo parado)", max(abs(np.array(dz) - xcz)) < 0.03)
chk(f"SIM v2 ziguezague: envoltória só alarga, {lz[0]:.2f} → {lz[-1]:.2f} m", lz[-1] > lz[0])
yd0 = np.real(np.fft.ifft(-1j*om*Cz))
chk("SIM v2 ziguezague: contas soltas do repouso (velocidade inicial nula)", np.abs(yd0).max() < 1e-10)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "handoff_ref")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
try:
    import cadeia_modos as cm
    F = cm.Fila(.40, .50, -1.5, D=6.5); nt = [len(F.centros(t)) for t in np.arange(1.5, 62, .5)]
    chk(f"SIM v2 fila D = 6,5 m (um trem a cada {6.5/0.707:.1f} s): sempre ≥ 1 trem no palco de 6 m em 62 s (mín {min(nt)}, máx {max(nt)})", min(nt) >= 1 and max(nt) <= 2)
    Pz = cm.Pacote(.20, .60, 3.0); dzz = [cm.centro_grupo(*cm.Pacote.em(Pz, t)[0:3:2]) for t in np.linspace(0, 6, 31)]
    chk(f"SIM v2 cadeia_modos.py: ziguezague parado (deriva {max(abs(np.array(dzz) - 3.0))*1000:.2f} mm)", max(abs(np.array(dzz) - 3.0)) < 1e-3)
    P2 = cm.Pacote(.40, .25, 1.0, L=60); L2 = cm.Pacote(.40, .25, 1.0, rel="lisa", L=60)
    def larg(P, t):
        xs_, _, env, _ = P.em(t); return np.sqrt(((xs_ - (xs_*env**2).sum()/(env**2).sum())**2*env**2).sum()/(env**2).sum())
    r8 = larg(P2, 8.0)/larg(P2, 0.0); rl = larg(L2, 8.0)/larg(L2, 0.0)
    chk(f"SIM v2 B4-2: em 8,0 s o trem da cadeia fica {r8:.1f}× mais largo; o da corda lisa {rl:.2f}× (não muda)", r8 > 3 and abs(rl - 1) < 0.01)
except ImportError as e:
    print("cadeia_modos.py não encontrado:", e)

print(f"\n{ok}/{ok + falhas} OK")

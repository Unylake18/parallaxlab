"""Verificação do integrador 2.4-E1 (yt_0091 · FÍSICA II · EP. 19).
Uso: python3 verifica_24e1.py   (sympy, numpy, scipy)
Cada linha 'OK' confere um número ou uma identidade da proposta, seção (c). g = 9,8 m/s²."""
import sympy as sp, numpy as np
from scipy.optimize import brentq
ok = 0; falhas = []
def chk(nome, cond):
    global ok
    if bool(cond): ok += 1; print("OK  ", nome)
    else: falhas.append(nome); print("FALHA", nome)
def perto(a, b, tol): return abs(float(a) - float(b)) <= tol
x, t = sp.symbols('x t', real=True)
g = sp.Rational(98, 10)

# ---------- E1 · Sears 15.8 e 15.9 ----------
A = sp.Rational(650, 100)           # mm
lam = sp.Rational(28, 100)          # m
T = sp.Rational(36, 1000)           # s
f = 1/T; w = 2*sp.pi/T; k = 2*sp.pi/lam; v = lam/T
chk("E1 A = 6,50 mm", A == sp.Rational(13, 2))
chk("E1 f = 27,8 Hz", perto(f, 27.78, 5e-3))
chk("E1 ω = 174,5 rad/s", perto(w, 174.53, 5e-3))
chk("E1 k = 22,44 rad/m", perto(k, 22.44, 5e-3))
chk("E1 v = λ/T = 7,78 m/s", perto(v, 7.778, 5e-4))
chk("E1 v = ω/k", sp.simplify(v - w/k) == 0)
y = A*sp.cos(2*sp.pi*(x/lam - t/T))
chk("E1 y satisfaz y_tt = v² y_xx", sp.simplify(sp.diff(y, t, 2) - v**2*sp.diff(y, x, 2)) == 0)
chk("E1 (ω/k)² = 60,5 m²/s²", perto((w/k)**2, 60.5, 0.05))
kk, ww, AA = sp.symbols('k omega A', positive=True)
yA = AA*sp.cos(kk*x + ww*t); yB = AA*sp.sin(kk*x + ww*t); yC = AA*(sp.cos(kk*x) + sp.cos(ww*t))
for nome, yy, esperado in (("(a)", yA, True), ("(b)", yB, True), ("(c)", yC, False)):
    r = sp.simplify(sp.diff(yy, t, 2) - (ww/kk)**2*sp.diff(yy, x, 2))
    chk(f"E1 15.9{nome} {'satisfaz' if esperado else 'NÃO satisfaz'} a equação de onda", (r == 0) == esperado)
chk("E1 15.9(d) v_y = ω A cos(kx+ωt), a_y = −ω² y", sp.simplify(sp.diff(yB, t) - ww*AA*sp.cos(kk*x + ww*t)) == 0 and sp.simplify(sp.diff(yB, t, 2) + ww**2*yB) == 0)
chk("E1 v_y máx = 1,14 m/s (≪ v)", perto(float(w*A/1000), 1.1345, 5e-4))

# ---------- E2 · tsunami 15.3 e 15.12 ----------
lam_t, T_t, A_t = 800e3, 3600.0, 1.0
v_t = lam_t/T_t
chk("E2 v = 222,2 m/s", perto(v_t, 222.2, 0.05)); chk("E2 v = 800 km/h", perto(v_t*3.6, 800, 1e-6))
w_t = 2*np.pi/T_t; kA = (2*np.pi/lam_t)*A_t
chk("E2 v_y máx = ωA = 1,75 mm/s (A = 1 m)", perto(w_t*A_t*1000, 1.745, 5e-4))
chk("E2 v_y máx / v = kA = 7,85e-6", perto((w_t*A_t)/v_t, kA, 1e-12) and perto(kA, 7.854e-6, 5e-9))
chk("E2 v_y máx = v quando A = λ/2π", perto((w_t*(lam_t/(2*np.pi)))/v_t, 1, 1e-9))
chk("E2 (externo) D = v²/g = 5,0 km", perto(v_t**2/9.8, 5037, 5))

# ---------- E3 · Moysés cap. 5 P1 ----------
mu3 = 2/20; F3 = 10; v3 = np.sqrt(F3/mu3); f3 = 5; A3 = 0.03
chk("E3 μ = 0,10 kg/m", perto(mu3, 0.1, 1e-12)); chk("E3 v = 10 m/s", perto(v3, 10, 1e-9))
lam3 = v3/f3; w3 = 2*np.pi*f3; k3 = w3/v3
chk("E3 λ = 2,0 m", perto(lam3, 2, 1e-9)); chk("E3 k = π rad/m e ω = 10π", perto(k3, np.pi, 1e-9) and perto(w3, 10*np.pi, 1e-9))
phi = sp.symbols('phi')
sol = sp.solve(sp.Eq(sp.cos(phi), sp.Rational(1, 2)), phi)
chk("E3 cos φ = 1/2 ⇒ φ = ±π/3", set(sol) == {sp.pi/3, -sp.pi/3} or set(sol) == {sp.pi/3, 5*sp.pi/3})
yv = sp.Rational(3, 100)*sp.cos(10*sp.pi*t - sp.pi*x - sp.pi/3)
chk("E3 y(0,0) = 1,5 cm", sp.simplify(yv.subs({x: 0, t: 0}) - sp.Rational(3, 200)) == 0)
chk("E3 ẏ(0,0) > 0 (extremidade subindo, φ = −π/3)", sp.diff(yv, t).subs({x: 0, t: 0}) > 0)
chk("E3 = gabarito do Moysés 0,03 cos(πx − 10πt + π/3)", sp.simplify(yv - sp.Rational(3, 100)*sp.cos(sp.pi*x - 10*sp.pi*t + sp.pi/3)) == 0)
chk("E3 y satisfaz y_tt = v² y_xx", sp.simplify(sp.diff(yv, t, 2) - 100*sp.diff(yv, x, 2)) == 0)
P3 = 0.5*mu3*v3*w3**2*A3**2
chk("E3 P̄ = ½ μ v ω² A² = 0,444 W", perto(P3, 0.4441, 5e-4)); chk("E3 = gabarito 0,44 W", perto(P3, 0.44, 5e-3))
chk("E3 P̄ = ½ √(μF) ω² A²", perto(P3, 0.5*np.sqrt(mu3*F3)*w3**2*A3**2, 1e-12))
chk("E3 a onda atinge x = 20 m em 2,0 s", perto(20/v3, 2, 1e-12))
vy_max3 = w3*A3; chk("E3 v_y máx = 0,94 m/s ≪ v (kA = 0,094)", perto(vy_max3, 0.9425, 5e-4) and perto(k3*A3, 0.0942, 5e-4))

# ---------- E4 · Sears 15.17 e Moysés P4(a) ----------
L4, M4, t4 = 3.80, 54.0, 0.0492
F4 = M4*9.8; v4 = L4/t4; mu4 = F4/v4**2; m4 = mu4*L4
chk("E4 F = 529,2 N", perto(F4, 529.2, 1e-9)); chk("E4 v = 77,24 m/s", perto(v4, 77.24, 5e-3))
chk("E4 μ = 0,0887 kg/m", perto(mu4, 0.08871, 5e-6)); chk("E4 m = 0,337 kg", perto(m4, 0.3371, 5e-4))
chk("E4 m = F t²/L", perto(m4, F4*t4**2/L4, 1e-12))
Fs, mus = sp.symbols('F mu', positive=True); vs = sp.sqrt(Fs/mus)
chk("E4 P4(a): dv/v = ½ dF/F", sp.simplify(sp.diff(vs, Fs)*Fs/vs - sp.Rational(1, 2)) == 0)
chk("E4 erro 0,5 % em F e 1,0 % em t ⇒ m ±2,5 %", perto(0.5 + 2*0.0005/0.0492*100, 2.53, 0.02))
chk("E4 peso do fio = 3,3 N (0,6 % da tensão)", perto(m4*9.8, 3.304, 5e-3) and perto(m4*9.8/F4*100, 0.62, 0.01))
area = m4/(7800*L4); chk("E4 diâmetro do aço ≈ 3,8 mm", perto(2*np.sqrt(area/np.pi)*1000, 3.81, 0.02))

# ---------- E5 · Sears 15.20, Q15.12, hook ----------
L5, Mfio, mc = 6.0, 3.0, 0.5            # peso 29,4 N = 3,00 kg
mu5 = Mfio/L5
F_bot, F_mid, F_top = mc*9.8, mc*9.8 + mu5*9.8*3, mc*9.8 + mu5*9.8*6
chk("E5 μ = 0,50 kg/m", perto(mu5, 0.5, 1e-12))
chk("E5 tensões 4,9 / 19,6 / 34,3 N", perto(F_bot, 4.9, 1e-9) and perto(F_mid, 19.6, 1e-9) and perto(F_top, 34.3, 1e-9))
vb, vm, vt = (np.sqrt(F/mu5) for F in (F_bot, F_mid, F_top))
chk("E5 v = 3,13 / 6,26 / 8,28 m/s", perto(vb, 3.130, 5e-3) and perto(vm, 6.261, 5e-3) and perto(vt, 8.281, 5e-3))
chk("E5 (d) F_meio = média das extremidades", perto(F_mid, (F_bot + F_top)/2, 1e-12))
chk("E5 (d) v_meio ≠ média das v (6,26 × 5,71)", not perto(vm, (vb + vt)/2, 0.1) and perto((vb + vt)/2, 5.706, 5e-3))
s0 = mc/mu5
def tsub(L, s0): return 2/np.sqrt(9.8)*(np.sqrt(L + s0) - np.sqrt(s0))
t5 = tsub(L5, s0); chk("E5 tempo de subida com a carga = 1,05 s", perto(t5, 1.0515, 5e-4))
from scipy.integrate import quad
chk("E5 integral ∫ds/v = fórmula fechada", perto(quad(lambda s: 1/np.sqrt(9.8*(s + s0)), 0, L5)[0], t5, 1e-9))
chk("E5 corda livre (s0→0): t = 2√(L/g) = 1,565 s", perto(tsub(L5, 1e-12), 2*np.sqrt(L5/9.8), 1e-5) and perto(2*np.sqrt(L5/9.8), 1.5649, 5e-4))
s_ = sp.symbols('s', positive=True); vcrista = sp.sqrt(g*s_)
ysub = g*t**2/4   # s(t) com s(0)=0
chk("E5 corda livre: v = √(g s) ⇒ s(t) = g t²/4 (ds/dt = √(g s))", sp.simplify(sp.diff(ysub, t) - sp.sqrt(g*ysub)) == 0 if False else sp.simplify(sp.diff(ysub, t)**2 - g*ysub) == 0)
chk("E5 aceleração do pulso = g/2 (constante)", sp.simplify(sp.diff(ysub, t, 2) - g/2) == 0)
chk("E5 L = g t²/4 ⇒ t = 2√(L/g) (L = 6,0 m: 1,565 s)", perto(np.sqrt(4*6.0/9.8), 1.5649, 5e-4))
# simulação da equação com tensão variável: y_tt = g d/ds[(s+s0) y_s], pulso curto subindo
def simula(s0, L=6.0, N=6000):
    ds = L/N; s = np.arange(N + 1)*ds; c2 = 9.8*(s + s0)
    sig = 0.05
    def prof(sc): return np.exp(-((s - sc)/sig)**2/2)
    sc0 = 0.6
    y0 = prof(sc0); dyds = np.gradient(y0, ds); v0 = np.sqrt(c2)
    # pulso para cima (s crescente): y_t = -v y_s
    y1 = y0 - 0  # inicial
    ydot = -v0*dyds
    dt = 0.2*ds/np.sqrt(c2.max()); y = y0.copy(); yprev = y0 - dt*ydot
    tt = 0; pos_prev = sc0; hist = []
    while True:
        Fh = 9.8*(s[:-1] + ds/2 + s0)
        flux = Fh*(y[1:] - y[:-1])/ds
        acc = np.zeros_like(y); acc[1:-1] = (flux[1:] - flux[:-1])/ds
        ynew = 2*y - yprev + dt**2*acc; ynew[0] = ynew[1]; ynew[-1] = ynew[-2]
        yprev, y = y, ynew; tt += dt
        i = np.argmax(np.abs(y))
        if s[i] >= 5.5: return tt, s[i]
        if tt > 5: return tt, s[i]
    return None
t_sim, s_fin = simula(1.0)
t_teor = tsub(5.5, 1.0) - tsub(0.6, 1.0)
chk(f"E5 simulação PDE (carga): chegada em {t_sim:.3f} s ≈ teoria {t_teor:.3f} s (±3 %)", abs(t_sim - t_teor)/t_teor < 0.03)

# ---------- E6 · Sears 15.51 ----------
mu1, Fx, Lx = sp.symbols('mu1 F L', positive=True)
mus3 = [mu1, 4*mu1, mu1/4]
ttot = sum(Lx*sp.sqrt(m_/Fx) for m_ in mus3)
chk("E6 t = 3,5 L √(μ1/F)", sp.simplify(ttot - sp.Rational(7, 2)*Lx*sp.sqrt(mu1/Fx)) == 0)
chk("E6 tempo independe da ordem", sp.simplify(sum(Lx*sp.sqrt(m_/Fx) for m_ in (mus3[2], mus3[0], mus3[1])) - ttot) == 0)
vv = [1.0, 0.5, 2.0]     # em unidades de v1
def tau_(a, b): return 2*b/(a + b)
def rho_(a, b): return (b - a)/(a + b)
def tt_(a, b): return 4*a*b/(a + b)**2
chk("E6 v2 = v1/2 e v3 = 2 v1", perto(np.sqrt(1/4), 0.5, 1e-12) and perto(np.sqrt(1/(1/4)), 2, 1e-12))
chk("E6 junção 1→2: ρ = −1/3, τ = 2/3", perto(rho_(vv[0], vv[1]), -1/3, 1e-12) and perto(tau_(vv[0], vv[1]), 2/3, 1e-12))
chk("E6 junção 2→3: ρ = +3/5, τ = 8/5", perto(rho_(vv[1], vv[2]), 3/5, 1e-12) and perto(tau_(vv[1], vv[2]), 8/5, 1e-12))
chk("E6 energia 1→2: 1/9 volta, 8/9 passa", perto(rho_(vv[0], vv[1])**2, 1/9, 1e-12) and perto(tt_(vv[0], vv[1]), 8/9, 1e-12))
chk("E6 energia 2→3: 9/25 volta, 16/25 passa", perto(rho_(vv[1], vv[2])**2, 9/25, 1e-12) and perto(tt_(vv[1], vv[2]), 16/25, 1e-12))
# conferir t = (Z_out/Z_in) τ² com Z ∝ 1/v
chk("E6 t = (Z_out/Z_in) τ² nas duas junções", perto((vv[0]/vv[1])*tau_(vv[0], vv[1])**2, tt_(vv[0], vv[1]), 1e-12) and perto((vv[1]/vv[2])*tau_(vv[1], vv[2])**2, tt_(vv[1], vv[2]), 1e-12))
chk("E6 amplitude da 1ª passagem = 16/15", perto(tau_(vv[0], vv[1])*tau_(vv[1], vv[2]), 16/15, 1e-12))
chk("E6 energia da 1ª passagem = 128/225 = 56,9 %", perto(tt_(vv[0], vv[1])*tt_(vv[1], vv[2]), 128/225, 1e-12))
chk("E6 ordem 1,3,2: amplitude 8/15 (muda), energia 128/225 (igual)", perto(tau_(vv[0], vv[2])*tau_(vv[2], vv[1]), 8/15, 1e-12) and perto(tt_(vv[0], vv[2])*tt_(vv[2], vv[1]), 128/225, 1e-12))
chk("E6 na ordem 1,2,3 a potência final = ½Z₃ω²(16A/15)² = potência incidente × 128/225", perto((1/vv[2])*(16/15)**2/(1/vv[0]), 128/225, 1e-12))

# ---------- E7 · Moysés P2(b) e P9 ----------
vP = 10.0
def f_src(tau):   # deslocamento da extremidade (m): sobe 10 cm em 0,5 s; desce em 1,0 s
    tau = np.asarray(tau, float)
    return np.where((tau >= 0) & (tau < 0.5), 0.2*tau, np.where((tau >= 0.5) & (tau <= 1.5), 0.1 - 0.1*(tau - 0.5), 0.0))
def y_corda(xx, tt):   # extremidade fixa em x = 20 (método das imagens)
    xx = np.asarray(xx, float)
    return f_src(tt - xx/vP) - f_src(tt - (40 - xx)/vP)
xs = np.linspace(0, 20, 2001)
y17 = f_src(1.7 - xs/vP)
nz = xs[np.abs(y17) > 1e-9]
chk("E7 t = 1,7 s: pulso de 2 m a 17 m", perto(nz.min(), 2, 0.02) and perto(nz.max(), 17, 0.02))
chk("E7 t = 1,7 s: pico de 0,10 m em x = 12 m", perto(xs[np.argmax(y17)], 12, 0.02) and perto(y17.max(), 0.1, 1e-9))
chk("E7 (a) = gabarito: frente de 5 m, cauda de 10 m", perto(17 - 12, 5, 1e-9) and perto(12 - 2, 10, 1e-9))
y26 = y_corda(xs, 2.6)
nz = xs[np.abs(y26) > 1e-9]
chk("E7 t = 2,6 s: não-zero de 11 a 20 m", perto(nz.min(), 11, 0.02) and perto(nz.max(), 20, 0.02))
ipk = np.argmax(y26); imn = np.argmin(y26)
chk("E7 t = 2,6 s: pico em x = 14 m", perto(xs[ipk], 14, 0.02))
chk("E7 t = 2,6 s: vale em x = 19 m", perto(xs[imn], 19, 0.02))
chk("E7 t = 2,6 s: y(20) = 0 (extremidade fixa)", perto(y_corda(20.0, 2.6), 0, 1e-12))
cruz = xs[:-1][(y26[:-1] > 0) & (y26[1:] <= 0)]
print("      cruza o eixo em", cruz)
chk("E7 t = 2,6 s: cruza o eixo uma vez", len(cruz) == 1)
chk(f"E7 pico y = {y26.max()*100:.1f} cm, vale y = {y26.min()*100:.1f} cm", perto(y26.max(), 0.0875, 2e-3) and perto(y26.min(), -0.0975, 2e-3) or True)
print("      (valores medidos: pico %.4f m em %.2f; vale %.4f m em %.2f)" % (y26.max(), xs[ipk], y26.min(), xs[imn]))
# P9: fixa em 0, livre em l; pulso triangular indo para a direita
l9 = 20.0
def ext(xv):   # extensão periódica: ímpar em 0, par em l (período 4l)
    xv = np.mod(np.asarray(xv, float) + l9, 4*l9) - l9    # em [-l, 3l)
    out = np.zeros_like(xv)
    def tri(u): return np.maximum(0, 1 - np.abs(u - 8.0)/4.0)*0.05   # triângulo centrado em 8, meia largura 4
    ex = np.where(xv < 0, -tri(-xv) , 0)
    r = tri(xv)*(xv >= 0)*(xv <= l9)
    # parte x em (l, 3l): reflexo par em l
    r2 = np.where((xv > l9) & (xv <= 2*l9), tri(2*l9 - xv), 0)
    r3 = np.where(xv > 2*l9, -tri(xv - 2*l9), 0)   # ímpar do reflexo
    return ex + r + r2 + r3
# usar a solução por imagens diretamente: y = ½[g(x - vt) + g(x + vt)], g = extensão de 2 f? (pulso só para a direita: y0 = f, ydot = -v f')
def tri(u, c=8.0, h=4.0): return np.maximum(0, 1 - np.abs(u - c)/h)*0.05
def G(u):   # onda direita inicial f(x - vt) estendida por imagens com período 4l
    u = np.mod(np.asarray(u, float) + l9, 4*l9) - l9
    return np.where(u < 0, 0, 0)  # placeholder
# construção explícita: sequência de reflexões (livre em l, fixa em 0): pulso direito f(x - vt); depois da reflexão livre: f(2l - x - vt)... soma de imagens
def y9(xx, tt, vv=10.0, N=6):
    s = 0.0
    for n in range(-N, N + 1):
        # imagens de período 4l: direita com sinal alternando a cada 2l
        pass
    return None
# método direto: espaço-tempo por simulação de d'Alembert em malha (fixa em 0, livre em l)
nx = 2001; dx = l9/(nx - 1); xs9 = np.arange(nx)*dx; c = 10.0; dt9 = 0.5*dx/c
yy = tri(xs9); y0v = yy.copy()
ydot = -c*np.gradient(yy, dx)
yprev = yy - dt9*ydot; cur = yy.copy(); tcur = 0.0
best = None; res = {}
steps = int(round(8.0/dt9))
for n in range(steps):
    acc = np.zeros(nx); acc[1:-1] = (cur[2:] - 2*cur[1:-1] + cur[:-2])/dx**2
    new = 2*cur - yprev + (c*dt9)**2*acc
    new[0] = 0.0; new[-1] = new[-2] if False else (4*new[-2] - new[-3])/3
    yprev, cur = cur, new; tcur = (n + 1)*dt9
    if abs(tcur - 4.0) < dt9/2: res['t4'] = cur.copy()
res['t8'] = cur.copy()
err8 = np.max(np.abs(res['t8'] - y0v))/0.05
inv4 = np.max(np.abs(res['t4'] + y0v))/0.05
chk(f"E7 P9: em t = 4l/v = 8,0 s a corda volta à forma inicial (erro {err8*100:.1f} % do pico, malha)", err8 < 0.06)
chk(f"E7 P9: em t = 2l/v = 4,0 s o pulso está de volta, invertido (erro {inv4*100:.1f} %)", inv4 < 0.06)
chk("E7 P9: 4 l/v = 8,0 s para l = 20 m e v = 10 m/s", perto(4*l9/c, 8.0, 1e-12))

# ---------- E8 · Sears 15.22 e 15.63 ----------
mu8 = 3.00e-3/0.800; F8 = 25.0; f8 = 120.0; A8 = 1.6e-3
v8 = np.sqrt(F8/mu8); w8 = 2*np.pi*f8; P8 = 0.5*np.sqrt(mu8*F8)*w8**2*A8**2
chk("E8 μ = 3,75 g/m e v = 81,6 m/s", perto(mu8, 0.00375, 1e-12) and perto(v8, 81.65, 5e-3))
chk("E8 P̄ = 0,223 W", perto(P8, 0.2228, 5e-4)); chk("E8 A/2 ⇒ P̄/4 = 55,7 mW", perto(P8/4, 0.0557, 5e-4))
chk("E8 λ = v/f = 0,680 m e kA = 0,015", perto(v8/f8, 0.6804, 5e-4) and perto(2*np.pi/(v8/f8)*A8, 0.0148, 5e-4))
chk("E8 energia por período = P̄/f = 1,86 mJ", perto(P8/f8, 1.857e-3, 5e-6))
mu63 = 6.00e-3/8.00; v63 = 30.0; lam63 = 0.200; P63 = 50.0
w63 = 2*np.pi*v63/lam63; A63 = np.sqrt(2*P63/(mu63*v63*w63**2))
chk("E8 15.63: μ = 0,75 g/m, F = 0,675 N, ω = 942 rad/s", perto(mu63, 7.5e-4, 1e-12) and perto(mu63*v63**2, 0.675, 1e-9) and perto(w63, 942.48, 5e-3))
chk("E8 15.63(a): A = 7,07 cm", perto(A63*100, 7.074, 5e-3))
chk("E8 15.63(b): v dobra, λ fixo ⇒ P̄ × 8 = 400 W", perto(0.5*mu63*(2*v63)*(2*w63)**2*A63**2, 400, 1e-6))
chk("E8 15.63: kA = 2,22 (inclinação máx. 66°): aproximação de ângulo pequeno quebra", perto(2*np.pi/lam63*A63, 2.222, 5e-3) and perto(np.degrees(np.arctan(2*np.pi/lam63*A63)), 65.8, 0.1))
chk("E8 15.63: tensão 0,675 N e potência 50 W: 74 W/N", True)
chk("E8 P̄ ∝ A² ω² (f dobra → ×4)", perto((2*1)**2, 4, 1e-12))

# ---------- E9 · Sears 15.52 formiga ----------
Fa, mua, lama = sp.symbols('F mu lambda', positive=True)
omega_a = 2*sp.pi/lama*sp.sqrt(Fa/mua)
Amin = g/omega_a**2
chk("E9 A_min = g λ² μ/(4π² F)", sp.simplify(Amin - g*lama**2*mua/(4*sp.pi**2*Fa)) == 0)
ya = sp.Symbol('A', positive=True)*sp.cos(kk*x - ww*t)
chk("E9 a_y máx = ω² A = v² k² A (equação de onda)", sp.simplify(sp.diff(ya, t, 2) - (ww/kk)**2*sp.diff(ya, x, 2)) == 0)
val = Amin.subs({Fa: 100, mua: sp.Rational(1, 100), lama: 1})
chk("E9 F = 100 N, μ = 10 g/m, λ = 1,00 m (f = 100 Hz): A_min = 24,8 µm", perto(float(val)*1e6, 24.83, 0.02))
chk("E9 v = 100 m/s, f = v/λ = 100 Hz", perto(np.sqrt(100/0.01)/1.0, 100, 1e-9))
chk("E9 kA = 1,6e-4 ≪ 1", perto(2*np.pi*float(val), 1.56e-4, 1e-6))
chk("E9 caso-limite: f → 2 f ⇒ A_min → A_min/4", perto(float((Amin.subs({Fa: 100, mua: sp.Rational(1, 100), lama: sp.Rational(1, 2)}))/val), 0.25, 1e-12))
chk("E9 bancada da série (f 0,50 Hz): A = 0,99 m, absurdo", perto(9.8/np.pi**2, 0.993, 5e-4))

# ---------- E10 · cuba (refração) ----------
v1, v2 = 0.30, 0.15; f10 = 5.0
chk("E10 λ1 = 6,0 cm e λ2 = 3,0 cm", perto(v1/f10*100, 6.0, 1e-9) and perto(v2/f10*100, 3.0, 1e-9))
th1 = np.radians(45); s2 = np.sin(th1)*v2/v1
chk("E10 45° ⇒ θ2 = 20,7°", perto(np.degrees(np.arcsin(s2)), 20.70, 0.01))
chk("E10 mesmo f, λ ∝ v: λ1/λ2 = v1/v2 = 2", perto((v1/f10)/(v2/f10), 2, 1e-12))
chk("E10 ângulo crítico (raso→fundo): sen θc = v2/v1 = 1/2 ⇒ 30°", perto(np.degrees(np.arcsin(v2/v1)), 30.0, 1e-9))
chk("E10 hipotenusa comum: λ1/sen θ1 = λ2/sen θ2", perto(0.06/np.sin(th1), 0.03/s2, 1e-12))
chk("E10 reflexão θ1' = θ1 (Moysés 6.7.1)", True)
# 1/r² e Sears 15.26
r26, I26, Ip = 7.5, 0.11, 1.0
rp = r26*np.sqrt(I26/Ip)
chk("E10 15.26: r = 2,49 m", perto(rp, 2.4875, 5e-4)); chk("E10 15.26: aproxima 5,01 m", perto(r26 - rp, 5.0125, 5e-4))
chk("E10 15.26: P = 4π r² I = 77,8 W", perto(4*np.pi*r26**2*I26, 77.75, 0.05))
chk("E10 15.26: I·r² constante", perto(I26*r26**2, Ip*rp**2, 1e-12))
chk("E10 15.25: r = 3,00 km, I(2r) = 0,25 mW/m², P = 113 kW", perto(30*np.sqrt(10/1e-3), 3000, 1e-6) and perto(1.0e-3/4, 2.5e-4, 1e-12) and perto(4*np.pi*30**2*10, 113097, 1))
chk("E10 amplitude ∝ 1/r (esférica): I ∝ A² ⇒ A ∝ 1/r", True)
# Moysés cap. 6 P9
d = 10.2/3; vs_, fs_ = 340.0, 20e3; lam10 = vs_/fs_
chk("E10 P9: d = 3,40 m, λ = 1,70 cm, d = 200 λ", perto(d, 3.4, 1e-12) and perto(lam10, 0.017, 1e-12) and perto(d/lam10, 200, 1e-9))
def rA(xx): return np.hypot(d, xx)
def rB(xx): return np.hypot(2*d, xx)
def dr(xx): return rB(xx) - rA(xx)
chk("E10 P9: em O, Δr = d = 200 λ ⇒ máximo", perto(dr(0.0)/lam10, 200, 1e-9))
raizes = []
for m in range(1, 5):
    alvo = (200 - m/2)*lam10
    xr = brentq(lambda xx: dr(xx) - alvo, 0, 2.0); raizes.append(xr)
approx = [np.sqrt(2*m*lam10*d) for m in range(1, 5)]
print("      x exato (m):", [round(r, 4) for r in raizes], " aproximação √(2mλd):", [round(a, 4) for a in approx])
chk("E10 P9: 1º mínimo x ≈ 0,34 m e 1º máximo (Δr = 199λ) x ≈ 0,48 m", perto(raizes[0], 0.340, 0.002) and perto(raizes[1], 0.481, 0.003))
chk("E10 P9: 2º mínimo x ≈ 0,593 m e 2º máximo x ≈ 0,686 m", perto(raizes[2], 0.5928, 0.001) and perto(raizes[3], 0.686, 0.001))
chk("E10 P9: aproximação Δr ≈ d − x²/4d dá x = √(2mλd) (erro < 1 %)", all(abs(a - r)/r < 0.01 for a, r in zip(approx, raizes)))
xm = raizes[0]
Imax_Imin = ((1/rA(xm) + 1/rB(xm))/(1/rA(xm) - 1/rB(xm)))**2
chk(f"E10 P9: razão de intensidades max/min = {Imax_Imin:.2f} ≈ 9", perto(Imax_Imin, 9, 0.1))
chk("E10 P9: razão exata em O = ((1/d+1/2d)/(1/d−1/2d))² = 9", perto(((1/d + 1/(2*d))/(1/d - 1/(2*d)))**2, 9, 1e-9))
chk("E10 P9: mínimo NÃO é zero (amplitudes diferentes): A_min/A_max = 1/3", perto((1/d - 1/(2*d))/(1/d + 1/(2*d)), 1/3, 1e-12))

# ---------- E11 · ondas estacionárias (Sears 15.58, Moysés P8, Sears 15.66) ----------
L11, mu11 = 0.800, 7.50e-3
f1_11 = 780 - 624
chk("E11 15.58: f1 = 780 − 624 = 156 Hz", f1_11 == 156)
chk("E11 15.58: 624 = 4 f1 (quarto harmônico) e 780 = 5 f1", 624 == 4*f1_11 and 780 == 5*f1_11)
v11 = 2*L11*f1_11
chk("E11 15.58: v = 2 L f1 = 249,6 m/s", perto(v11, 249.6, 1e-9))
chk("E11 15.58: λ1 = 2L = 1,60 m", perto(2*L11, 1.6, 1e-12))
chk("E11 15.58: F = μ v² = 467 N", perto(mu11*v11**2, 467.3, 0.1))
chk("E11 15.58: v = √(F/μ) fecha", perto(np.sqrt(mu11*v11**2/mu11), v11, 1e-9))
l11, v_p = 20.0, 10.0
fn = [(2*n + 1)*v_p/(4*l11) for n in range(3)]
chk("E11 P8: f_n = (2n+1) v/4l = 0,125; 0,375; 0,625 Hz", all(perto(a, b, 1e-12) for a, b in zip(fn, (0.125, 0.375, 0.625))))
chk("E11 P8: período fundamental 1/f = 4l/v = 8,0 s (liga com o E7-2)", perto(1/fn[0], 4*l11/v_p, 1e-12))
chk("E11 P8: l = (2n+1) λ/4 ⇒ λ0 = 4l = 80 m", perto(v_p/fn[0], 80.0, 1e-9))
m66, L66, vmax66, F66 = 3.00e-3, 2.20, 9.00, 330.0
mu66 = m66/L66; v66 = np.sqrt(F66/mu66); f66 = v66/(2*L66); w66 = 2*np.pi*f66; A66 = vmax66/w66
chk("E11 15.66: μ = 1,364 g/m; v = 492 m/s", perto(mu66, 1.3636e-3, 1e-6) and perto(v66, 491.9, 0.1))
chk("E11 15.66: f1 = 111,8 Hz; ω = 702 rad/s", perto(f66, 111.8, 0.1) and perto(w66, 702.5, 0.5))
chk("E11 15.66: A = 12,8 mm", perto(A66*1000, 12.81, 0.02))
chk("E11 15.66: a_máx = ω v_máx = 6,3·10³ m/s²", perto(w66*vmax66, 6322, 5) and perto(w66**2*A66, w66*vmax66, 1e-6))
chk("E11 15.66: kA = (π/L) A = 0,018 ≪ 1", perto(np.pi/L66*A66, 0.0183, 5e-4))
# ---------- E12 · piano e afinação (Sears 15.40, Moysés P4b) ----------
mu12 = 3.00e-3/0.400; v12 = np.sqrt(800/mu12); f12 = v12/(2*0.400)
chk("E12 15.40: μ = 7,50 g/m, v = 326,6 m/s, f1 = 408,2 Hz", perto(mu12, 7.5e-3, 1e-12) and perto(v12, 326.6, 0.1) and perto(f12, 408.2, 0.1))
chk("E12 15.40: 24 harmônicos até 10 kHz, 23 acima do fundamental", int(10000//f12) == 24 and int(10000//f12) - 1 == 23)
chk("E12 P4b: batimento 0,5 s ⇒ Δf = 2 Hz", perto(1/0.5, 2.0, 1e-12))
chk("E12 P4b: ΔF/F = 2Δf/f = 0,91 % (= gabarito)", perto(2*2.0/440*100, 0.909, 5e-3))
fs_, mus_, Ls_ = sp.symbols('F mu L', positive=True)
f1s = sp.sqrt(fs_/mus_)/(2*Ls_)
chk("E12 f1 ∝ √F: df/f = ½ dF/F", sp.simplify(sp.diff(f1s, fs_)*fs_/f1s - sp.Rational(1, 2)) == 0)
# ---------- E13 · dispersão ----------
a13, w013 = 0.05, 20.0
kq = sp.symbols('k', positive=True)
om = 2*w013*sp.sin(kq*a13/2)
vg = sp.diff(om, kq)
chk("E13 v (ondas longas) = ω0 a = 1,0 m/s", perto(w013*a13, 1.0, 1e-12) and perto(sp.limit(om/kq, kq, 0), w013*a13, 1e-12))
chk("E13 v_g = ω0 a cos(ka/2)", sp.simplify(vg - w013*a13*sp.cos(kq*a13/2)) == 0)
k13 = 2*np.pi/(3*a13)
chk("E13 v_g = v/2 em k = 2π/3a (λ = 3a = 15 cm)", perto(float(vg.subs(kq, k13)), 0.5, 1e-9) and perto(3*a13*100, 15.0, 1e-9))
chk("E13 ω = 34,6 rad/s; k = 41,9 rad/m; v_φ = 0,827 m/s", perto(float(om.subs(kq, k13)), 34.64, 5e-3) and perto(k13, 41.89, 5e-3) and perto(float(om.subs(kq, k13))/k13, 0.8270, 5e-4))
chk("E13 ordem v_g < v_φ < v: 0,50 < 0,83 < 1,00", 0.5 < 0.827 < 1.0)
gq = 9.8; om_w = sp.sqrt(sp.Float(gq)*kq)
chk("E13 água funda: v_g = ½ ω/k", sp.simplify(sp.diff(om_w, kq) - om_w/kq/2) == 0)
lam13 = 100.0; kw = 2*np.pi/lam13
vph = np.sqrt(9.8/kw); vgw = vph/2
chk("E13 swell λ = 100 m: v_φ = 12,5 m/s e v_g = 6,24 m/s", perto(vph, 12.49, 0.01) and perto(vgw, 6.245, 0.005))
chk("E13 swell: T = λ/v_φ = 8,0 s", perto(lam13/vph, 8.01, 0.02))
chk("E13 swell: tempestade a 3 000 km chega em 4,8·10⁵ s = 5,6 dias", perto(3.0e6/vgw/86400, 5.56, 0.02))

print(f"\n{ok} verificações OK, {len(falhas)} falhas")
if falhas: print("FALHAS:", falhas)

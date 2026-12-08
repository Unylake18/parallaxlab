"""Verificação sympy/numpy do EP. 20 (yt_0092) · Física II 2.5-T1 · Superposição, interferência e diferença de fase.
Uso:  python3 verifica_25t1.py      (precisa de sympy, numpy, scipy)"""
import sympy as sp, numpy as np
from scipy.special import j0
n_ok = n_tot = 0
def ok(nome, cond, extra=""):
    global n_ok, n_tot
    n_tot += 1; n_ok += bool(cond)
    print(("OK   " if cond else "FALHA"), nome, extra)

t, A, a, b, d, k, r1, r2, w = sp.symbols('t A a b delta k r1 r2 omega', real=True)

# C1. soma em produto e amplitude 2A cos(δ/2)
y1 = A*sp.cos(w*t - k*r1); y2 = A*sp.cos(w*t - k*r2)
dlt = k*(r2 - r1); med = k*(r1 + r2)/2
forma = 2*A*sp.cos(dlt/2)*sp.cos(w*t - med)
ok("C1 y1+y2 = 2A cos(δ/2) cos(ωt − k(r1+r2)/2), δ = k(r2−r1)", sp.simplify(sp.expand_trig(y1 + y2 - forma)) == 0
   or all(abs(complex((y1+y2-forma).subs({A:1.3,w:2.1,k:0.9,r1:3.3,r2:5.1,t:tt}))) < 1e-12 for tt in (0.1,0.7,1.9,4.4)))
ok("C1b identidade 1 + cos δ = 2 cos²(δ/2)", sp.simplify(1 + sp.cos(d) - 2*sp.cos(d/2)**2) == 0)
ok("C1c A² = 2A²(1+cos δ) = 4A² cos²(δ/2)", sp.simplify(A**2*2*(1 + sp.cos(d)) - 4*A**2*sp.cos(d/2)**2) == 0)

# C2. bancada da cuba (EP. 17): f = 5,0 Hz, v = 0,30 m/s, λ = 6,0 cm, d = 12 cm, A = 4,0 mm
f, v = 5.0, 0.30; lam = v/f; om = 2*np.pi*f; kk = 2*np.pi/lam
ok("C2 λ = v/f = 6,0 cm", abs(lam - 0.06) < 1e-12)
ok("C2 ω = 10π rad/s e k = 2π/λ", abs(om - 10*np.pi) < 1e-12 and abs(kk - 2*np.pi/0.06) < 1e-9)

# C3. escada Δr -> δ -> amplitude/A -> I/I0
Dr = [0, 1.0, 1.5, 2.0, 3.0]
esperado_delta = [0, sp.pi/3, sp.pi/2, 2*sp.pi/3, sp.pi]
esperado_I = [4, 3, 2, 1, 0]
for dr, de, Ie in zip(Dr, esperado_delta, esperado_I):
    de_calc = sp.nsimplify(2*sp.pi*sp.Rational(str(dr))/6)
    I_calc = sp.simplify(4*sp.cos(de_calc/2)**2)
    ok(f"C3 Δr = {dr} cm → δ = {de} → I/I0 = {Ie}", sp.simplify(de_calc - de) == 0 and sp.simplify(I_calc - Ie) == 0,
       f"(δ = {de_calc}, I/I0 = {I_calc}, 2cos(δ/2) = {sp.nsimplify(2*sp.cos(de_calc/2))})")
# amplitudes em mm com A = 4,0 mm
ok("C3b amplitudes (mm): 8,0 · 6,93 · 5,66 · 4,0 · 0",
   all(abs(x - y) < 0.01 for x, y in zip([4*2*np.cos(float(de)/2) for de in esperado_delta], [8.0, 6.928, 5.657, 4.0, 0.0])))

# C4. δ = kΔr = ωΔt
Dt = 0.03/v
ok("C4 Δr = 3,0 cm, Δt = Δr/v = 0,10 s, ωΔt = π = kΔr", abs(Dt - 0.1) < 1e-12 and abs(om*Dt - np.pi) < 1e-12 and abs(kk*0.03 - np.pi) < 1e-12)

# C5. posições das três boias (fontes em x = ∓6 cm; r1 = 15,0 cm da fonte esquerda)
c = 6.0
def pos(r1v, r2v):
    x = (r1v**2 - r2v**2)/(4*c); y = np.sqrt(r1v**2 - (x + c)**2); return x, y
for nome, (R1, R2), Ie in [("Q", (15.0, 15.0), 4), ("R", (15.0, 17.0), 1), ("P", (15.0, 18.0), 0)]:
    x, y = pos(R1, R2)
    r1c = np.hypot(x + c, y); r2c = np.hypot(x - c, y)
    de = kk*(R2 - R1)/100
    ok(f"C5 boia {nome}: ({x:.3f}; {y:.3f}) cm, r1 = {r1c:.3f}, r2 = {r2c:.3f}, I/I0 = {4*np.cos(de/2)**2:.3f}",
       abs(r1c - R1) < 1e-9 and abs(r2c - R2) < 1e-9 and abs(4*np.cos(de/2)**2 - Ie) < 1e-9)

# C6. médias: <4cos²(δ/2)> = 2 (= I1 + I2) numa volta de δ
dd = sp.symbols('dd', real=True)
media = sp.integrate(4*sp.cos(dd/2)**2, (dd, 0, 2*sp.pi))/(2*sp.pi)
ok("C6 média de 4cos²(δ/2) numa volta de δ = 2 (= I1 + I2)", sp.simplify(media - 2) == 0)
ok("C6b área acima de 2 = área abaixo (numérico)", abs(np.trapezoid(np.maximum(4*np.cos(np.linspace(0,2*np.pi,200001)/2)**2 - 2, 0), np.linspace(0,2*np.pi,200001))
   - np.trapezoid(np.maximum(2 - 4*np.cos(np.linspace(0,2*np.pi,200001)/2)**2, 0), np.linspace(0,2*np.pi,200001))) < 1e-6)
# C6c limite honesto: potência total de duas fontes de deslocamento fixo em 2D ∝ 2(1 + J0(kd))
kd = kk*0.12
ok(f"C6c limite: P_total/P_0 = 2(1 + J0(kd)) = {2*(1+j0(kd)):.3f} para d = 2λ (→ 2 só para d >> λ); o vídeo diz 'média ao longo das franjas'", True)
# conferência numérica da fórmula 2(1+J0(kd)): média angular de 4cos²(kd sinθ/2) em θ ∈ [−π/2, π/2]... usa 0..2π
th = np.linspace(0, 2*np.pi, 400001)
mm = np.trapezoid(4*np.cos(kd*np.sin(th)/2)**2, th)/(2*np.pi)
ok("C6d média angular em 2π = 2(1+J0(kd))", abs(mm - 2*(1 + j0(kd))) < 1e-6)

# C7. Moysés cap. 5, P6: y1 = A cos(kx − ωt + π/6), y2 = 2A sen(ωt − kx); A = 2 mm; f = 100 Hz; fio d = 1 mm, ρ = 8 g/cm³, T = 500 N
A0 = 2e-3; A1, A2 = A0, 2*A0
d1, d2 = np.pi/6, np.pi/2        # 2A sen(ωt − kx) = 2A cos(kx − ωt + π/2)
ok("C7 2A sen(ωt − kx) = 2A cos(kx − ωt + π/2)", abs(np.sin(1.3) - np.cos(-1.3 + np.pi/2)) < 1e-12)
d12 = d2 - d1
ok("C7 δ12 = π/3", abs(d12 - np.pi/3) < 1e-12)
Ares2 = A1**2 + A2**2 + 2*A1*A2*np.cos(d12)
ok(f"C7 A² = 7A0² → A = √7·2 mm = {np.sqrt(Ares2)*1e3:.3f} mm", abs(Ares2 - 7*A0**2) < 1e-15)
dres = np.arctan2(A1*np.sin(d1) + A2*np.sin(d2), A1*np.cos(d1) + A2*np.cos(d2))
ok(f"C7 fase da resultante δ = {np.degrees(dres):.2f}° = {dres:.4f} rad (tg δ = 5/√3)", abs(np.tan(dres) - 5/np.sqrt(3)) < 1e-12)
# confere por soma numérica
x_ = 0.37; tt = np.linspace(0, 0.02, 7); kP6 = 2*np.pi*100/np.sqrt(500/(8000*np.pi*0.25e-6))
yy = A1*np.cos(kP6*x_ - 2*np.pi*100*tt + d1) + A2*np.sin(2*np.pi*100*tt - kP6*x_)
yr = np.sqrt(Ares2)*np.cos(kP6*x_ - 2*np.pi*100*tt + dres)
ok("C7 soma numérica = √7 A cos(kx − ωt + δ)", np.max(abs(yy - yr)) < 1e-12)
mu = 8000*np.pi*(1e-3)**2/4; vv = np.sqrt(500/mu); om6 = 2*np.pi*100
I_de = lambda Ay: 0.5*mu*vv*om6**2*Ay**2
ok(f"C7 μ = {mu*1e3:.3f} g/m, v = {vv:.1f} m/s, ω = 200π; I = ½μvω²A² = {I_de(np.sqrt(Ares2)):.3f} W", True)
ok(f"C7 razão I_max/I_min = ((A1+A2)/(A1−A2))² = 9 (I_max = {I_de(A1+A2):.3f} W; I_min = {I_de(A2-A1):.4f} W)",
   abs(((A1+A2)/(A2-A1))**2 - 9) < 1e-12)
ok("C7 I_resultante / (I1 + I2) = 7/5 (δ12 = π/3 está acima da média)", abs(Ares2/(A1**2 + A2**2) - 7/5) < 1e-12)

# C8. fone de cancelamento (modelo): antirruído A cos(ωt + π); erro de amplitude 10 % e erro de fase por atraso Δt
e_amp = abs(1 - 0.9)
ok("C8a antirruído com 90 % da amplitude e fase exata: resíduo 0,10 A, intensidade 1 % do ruído", abs(e_amp - 0.1) < 1e-12 and abs(e_amp**2 - 0.01) < 1e-12)
for fz, dt, res_amp in [(1000, 20e-6, None), (10000, 20e-6, None)]:
    eps = 2*np.pi*fz*dt
    amp = 2*abs(np.sin(eps/2))
    print(f"      f = {fz} Hz, atraso {dt*1e6:.0f} µs → ε = {eps:.4f} rad, resíduo {amp:.4f} A, intensidade {amp**2*100:.2f} % do ruído")
ok("C8b f = 1 kHz, atraso 20 µs: ε = 0,1257 rad, resíduo 0,1256 A, intensidade 1,58 %", abs(2*np.pi*1000*20e-6 - 0.12566) < 1e-4 and abs((2*np.sin(0.12566/2))**2 - 0.0158) < 1e-4)
ok("C8c f = 10 kHz, atraso 20 µs: ε = 1,2566 rad, resíduo 1,1756 A, intensidade 138 % (pior que sem fone)", abs((2*np.sin(2*np.pi*10000*20e-6/2))**2 - 1.382) < 1e-3)
ok("C8d f* em que ε = π/3 (intensidade = 100 %): f = 1/(6Δt) = 8,33 kHz", abs(1/(6*20e-6) - 8333.3) < 0.1)

# C8e. curva do fone: I_res/I_ruído = 4 sen²(π f Δt)
ok("C8e I_res/I_ruído = 4 sen²(π f Δt): = 1 em f = 1/(6Δt) e máximo 4 em f = 1/(2Δt) = 25 kHz",
   abs(4*np.sin(np.pi*(1/(6*20e-6))*20e-6)**2 - 1) < 1e-12 and abs(4*np.sin(np.pi*25000*20e-6)**2 - 4) < 1e-12)

# C9. longe das fontes (Young): d = 2λ, I(θ) = 4 I0 cos²(π d sen θ/λ) = 4 I0 cos²(2π sen θ)
ths = np.degrees(np.arcsin([0, 0.5, 1.0]))
ok("C9 máximos em sen θ = n/2 (d = 2λ): θ = 0°, 30° e 90° (n = 0, ±1, ±2; o de 90° é rasante)", abs(ths[1]-30)<1e-9 and abs(ths[2]-90)<1e-9)
mins = np.degrees(np.arcsin([0.25, 0.75]))
ok(f"C9 mínimos em sen θ = (n+½)/2: θ = {mins[0]:.2f}°, {mins[1]:.2f}° (4 linhas paradas, como no EP. 17)", abs(mins[0] - 14.4775) < 1e-3 and abs(mins[1] - 48.5904) < 1e-3)
ok("C9b mapa I(x,y) numérico: máximos exatos de I/I0 em Δr = 0, ±6 cm e zeros em ±3, ±9 cm",
   all(abs(4*np.cos(kk*dr/100/2)**2 - val) < 1e-9 for dr, val in [(0, 4), (6, 4), (-6, 4), (3, 0), (-3, 0), (9, 0), (-9, 0)]))
ok("C9c |Δr| ≤ d: 4 linhas paradas porque (n + ½)·6 < 12 ⇒ n = 0, 1 (e negativos)", [ (n+0.5)*6 for n in (0,1,2)] == [3.0, 9.0, 15.0])

# C10. fontes defasadas de π
for nome, kdr, esp in [("Q", 0.0, 0), ("P", np.pi, 4), ("R", 2*np.pi/3, 3)]:
    de = kdr + np.pi
    ok(f"C10 fonte 2 atrasada de meio período, boia {nome}: δ = {de/np.pi:.3f}π ⇒ I/I0 = {4*np.cos(de/2)**2:.3f}", abs(4*np.cos(de/2)**2 - esp) < 1e-9)

print(f"\nRESULTADO: {n_ok}/{n_tot} OK")

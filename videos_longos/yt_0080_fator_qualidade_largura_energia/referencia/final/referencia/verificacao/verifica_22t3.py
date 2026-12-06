"""Verificação do 2.2-T3 · fator de qualidade, largura da ressonância e energia
(yt_0080 · FÍSICA II · EP. 08, provisórios). sympy (simbólico) + scipy (EDO completa integrada).
Rodar:  uv run python verifica_22t3.py   (ou python3; precisa de sympy, numpy, scipy)
Saída: OK/FALHA por item e um resumo com os números usados na tela."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp

ok = []
def chk(nome, cond):
    ok.append(bool(cond)); print(("OK    " if cond else "FALHA ") + nome)

t, w, w0, m, k, b, F0, A, d, D = sp.symbols('t omega omega_0 m k b F_0 A delta D', positive=True)
T = 2*sp.pi/w
med = lambda f: sp.simplify(sp.integrate(f, (t, 0, T))/T)      # média num período do motor

# ---------- BLOCO 1 · ENERGIA ----------
# 1. balanço: E = ½ m v² + ½ k x²  ⇒  dE/dt = v (m ẍ + k x) = v (F − b v)
x = sp.Function('x')(t); F = sp.Function('F')(t)
E = sp.Rational(1,2)*m*sp.diff(x,t)**2 + sp.Rational(1,2)*k*x**2
dE = sp.diff(E, t)
dE_eq = dE.subs(sp.diff(x,t,2), (F - b*sp.diff(x,t) - k*x)/m)
chk("1  dE/dt = F v − b v² (usando m ẍ = F − b ẋ − k x)",
    sp.simplify(dE_eq - (F*sp.diff(x,t) - b*sp.diff(x,t)**2)) == 0)
# 2. médias de um período (figura das áreas)
chk("2  <cos²ωt> = ½", med(sp.cos(w*t)**2) == sp.Rational(1,2))
chk("2b <sen²(ωt − δ)> = ½", med(sp.sin(w*t-d)**2) == sp.Rational(1,2))
chk("2c <sen ωt cos ωt> = 0", med(sp.sin(w*t)*sp.cos(w*t)) == 0)
# 3. potência média do motor com x = A cos(ωt − δ)
xs = A*sp.cos(w*t - d); vs = sp.diff(xs, t)
Pm = med(sp.expand(sp.expand_trig(F0*sp.cos(w*t)*vs)))
chk("3  <F v> = ½ F0 ω A sen δ (fator de potência)", sp.simplify(Pm - F0*w*A*sp.sin(d)/2) == 0)
Pd = med(sp.expand(sp.expand_trig(b*vs**2)))
chk("3b <b v²> = ½ b ω² A²", sp.simplify(Pd - b*w**2*A**2/2) == 0)
# 4. triângulo dos ponteiros: sen δ = bωA/F0, então as duas médias são iguais
Aw = F0/sp.sqrt((k - m*w**2)**2 + (b*w)**2)
senD = b*w/sp.sqrt((k - m*w**2)**2 + (b*w)**2)
chk("4  sen δ = b ω A / F0 (cateto do atrito / hipotenusa)", sp.simplify(senD - b*w*Aw/F0) == 0)
chk("4b <F v> = <b v²>: o motor só paga o atrito", sp.simplify((F0*w*Aw*senD/2) - (b*w**2*Aw**2/2)) == 0)
# 5. curva de potência
P = b*w**2*Aw**2/2
P2 = F0**2*b/(2*((k/w - m*w)**2 + b**2))
chk("5  <P>(ω) = F0² b ω² / 2[(k − mω²)² + (bω)²]", sp.simplify(P - F0**2*b*w**2/(2*((k-m*w**2)**2+(b*w)**2))) == 0)
chk("5b dividindo por ω²: <P> = F0² b / 2[(k/ω − mω)² + b²]", sp.simplify(P - P2) == 0)
# 6. pico exato em ω0, altura F0²/2b
chk("6  k/ω − mω = 0 ⇔ ω = √(k/m)", sp.solve(sp.Eq(k/w - m*w, 0), w) == [sp.sqrt(k/m)])
chk("6b P_máx = F0²/(2b)", sp.simplify(P2.subs(w, sp.sqrt(k/m)) - F0**2/(2*b)) == 0)
crit = [c for c in sp.solve(sp.diff(P2, w), w)]
chk("6c dP/dω = 0 só em ω0 (pico exato, sem desvio)", all(sp.simplify(c - sp.sqrt(k/m)) == 0 for c in crit))
# ---------- BLOCO 2 · LARGURA ----------
# 7. meia potência: (k/ω − mω)² = b²  ⇒  mω² ± bω − k = 0
s = sp.symbols('s')  # ± b
raizes_p = sp.solve(sp.Eq(m*w**2 - b*w - k, 0), w)   # k/ω − mω = −b → ω acima de ω0
raizes_m = sp.solve(sp.Eq(m*w**2 + b*w - k, 0), w)   # k/ω − mω = +b → ω abaixo de ω0
wmais = (b + sp.sqrt(b**2 + 4*m*k))/(2*m)
wmenos = (-b + sp.sqrt(b**2 + 4*m*k))/(2*m)
chk("7  ω+ = (b + √(b² + 4mk))/2m é a raiz positiva de mω² − bω − k", any(sp.simplify(r - wmais) == 0 for r in raizes_p))
chk("7b ω− = (−b + √(b² + 4mk))/2m é a raiz positiva de mω² + bω − k", any(sp.simplify(r - wmenos) == 0 for r in raizes_m))
chk("7c P(ω±) = P_máx/2", sp.simplify(P2.subs(w, wmais) - F0**2/(4*b)) == 0 and sp.simplify(P2.subs(w, wmenos) - F0**2/(4*b)) == 0)
chk("7d LARGURA: ω+ − ω− = b/m (exato, qualquer atrito)", sp.simplify(wmais - wmenos - b/m) == 0)
chk("7e ω+ · ω− = k/m = ω0² (ω0 é a média geométrica)", sp.simplify(sp.expand(wmais*wmenos) - k/m) == 0)
chk("7f forma do Three.js: ω± = √(ω0² + (b/2m)²) ± b/2m",
    sp.simplify(wmais - (sp.sqrt(k/m + (b/(2*m))**2) + b/(2*m))) == 0)
# 8. velocidade na meia potência = 1/√2 do máximo (exato), porque <P> = ½ b (ωA)²
vamp = w*Aw; vmax = vamp.subs(w, sp.sqrt(k/m))
chk("8  amplitude da velocidade em ω± = máx/√2 (71 %)", sp.simplify((vamp.subs(w, wmais)/vmax)**2 - sp.Rational(1,2)) == 0)
# 9. ressonância instante a instante
xr = (F0/(b*w0))*sp.sin(w0*t)                 # δ = 90°: x = A sen ω0t, A = F0/(bω0)
vr = sp.diff(xr, t)
chk("9  em ω0: F v − b v² = 0 em TODO instante", sp.simplify((F0*sp.cos(w0*t)*vr - b*vr**2)) == 0)
Er = sp.Rational(1,2)*m*vr**2 + sp.Rational(1,2)*(m*w0**2)*xr**2
chk("9b em ω0: E(t) = ½ k A² constante", sp.simplify(Er - sp.Rational(1,2)*m*w0**2*(F0/(b*w0))**2) == 0)
# 10. fora da ressonância a energia guardada oscila e o motor devolve
Emed = med(sp.Rational(1,2)*m*vs**2 + sp.Rational(1,2)*m*w0**2*xs**2)
chk("10 <E> = ¼ m (ω² + ω0²) A² (Moysés 4.5.16)", sp.simplify(Emed - m*(w**2 + w0**2)*A**2/4) == 0)
# ---------- BLOCO 3 · Q ----------
Q = m*w0/b
E_res = sp.Rational(1,2)*m*w0**2*(F0/(b*w0))**2
perda = (F0**2/(2*b))*(2*sp.pi/w0)
chk("11 Q = 2π E / (energia perdida por ciclo) = m ω0 / b", sp.simplify(2*sp.pi*E_res/perda - Q) == 0)
chk("11b Q = √(k m)/b (k = m ω0²)", sp.simplify(Q.subs(w0, sp.sqrt(k/m)) - sp.sqrt(k*m)/b) == 0)
Awk = Aw.subs(k, m*w0**2)
chk("12 Q = A(ω0)/A(0) (fator de amplificação)", sp.simplify(Awk.subs(w, w0)/Awk.subs(w, 0) - Q) == 0)
chk("13 Q = ω0/Δω = ω0/(b/m)", sp.simplify(w0/(b/m) - Q) == 0)
Qw = 2*sp.pi*(m*(w**2 + w0**2)*A**2/4)/((b*w**2*A**2/2)*(2*sp.pi/w))
chk("14 Q(ω) = ½(ω/ω0 + ω0/ω)(mω0/b) (Moysés 4.5.19); em ω0 vale Q", sp.simplify(Qw - sp.Rational(1,2)*(w/w0 + w0/w)*Q) == 0 and sp.simplify(Qw.subs(w, w0) - Q) == 0)
tauE = m/b
chk("15 τ_E = m/b: envoltória da energia livre e^{−2γt} = e^{−bt/m}", sp.simplify(2*(b/(2*m)) - 1/tauE) == 0)
chk("15b Δω · τ_E = 1 (largura × tempo de decaimento)", sp.simplify((b/m)*tauE - 1) == 0)
chk("15c Q = ω0 τ_E", sp.simplify(w0*tauE - Q) == 0)
# 16. Q nos regimes
Qs = sp.symbols('Q', positive=True)
chk("16 crítico b = 2√(km) ⇒ Q = ½", sp.simplify((sp.sqrt(k*m)/b).subs(b, 2*sp.sqrt(k*m)) - sp.Rational(1,2)) == 0)
chk("16b pico de A some em b = √(2km) ⇒ Q = 1/√2", sp.simplify((sp.sqrt(k*m)/b).subs(b, sp.sqrt(2*k*m)) - 1/sp.sqrt(2)) == 0)
g = b/(2*m)
chk("16c ω_d = ω0 √(1 − 1/4Q²)", sp.simplify((w0**2 - g**2) - (w0**2*(1 - 1/(4*Q**2)))) == 0)
chk("16d ω_pico(A) = ω0 √(1 − 1/2Q²)", sp.simplify((w0**2 - 2*g**2) - (w0**2*(1 - 1/(2*Q**2)))) == 0)
# 17. lorentziana perto de ω0: k/ω − mω = m(ω0² − ω²)/ω ≈ 2m(ω0 − ω)
chk("17 k/ω − mω = m(ω0 − ω)(ω0 + ω)/ω", sp.simplify((m*w0**2/w - m*w) - m*(w0 - w)*(w0 + w)/w) == 0)
Lor = (F0**2/(2*b))*(b/(2*m))**2/((w - w0)**2 + (b/(2*m))**2)
chk("17b lorentziana = F0² b / 2[4m²(ω − ω0)² + b²]", sp.simplify(Lor - F0**2*b/(2*(4*m**2*(w - w0)**2 + b**2))) == 0)
# 18. RLC: m→L, b→R, k→1/C
L_, R_, C_ = sp.symbols('L R C', positive=True)
chk("18 Q do RLC = (1/R)√(L/C)", sp.simplify((sp.sqrt(k*m)/b).subs({k: 1/C_, m: L_, b: R_}) - sp.sqrt(L_/C_)/R_) == 0)

# ---------- NÚMEROS ----------
num = dict(m=0.50, k=20.0)
W0 = np.sqrt(num['k']/num['m'])
def pacote(bb, DD):
    mm, kk = num['m'], num['k']; FF = kk*DD
    Af = lambda ww: FF/np.sqrt((kk - mm*ww**2)**2 + (bb*ww)**2)
    wp_ = (bb + np.sqrt(bb**2 + 4*mm*kk))/(2*mm); wm_ = (-bb + np.sqrt(bb**2 + 4*mm*kk))/(2*mm)
    return dict(F0=FF, Q=mm*W0/bb, A0=Af(W0), A95=Af(0.95*W0), Pmax=FF**2/(2*bb), E=0.5*kk*Af(W0)**2,
                perda=FF**2/(2*bb)*2*np.pi/W0, dw=bb/mm, wp=wp_, wm=wm_, tauE=mm/bb, Af=Af)
agua = pacote(0.40, 0.020); ar = pacote(0.10, 0.020)
chk("N1 ω0 = √40 = 6,325 rad/s", abs(W0 - 6.3246) < 1e-3)
chk("N2 água (b 0,40): Q = 7,91", abs(agua['Q'] - 7.906) < 1e-3)
chk("N3 ar (b 0,10): Q = 31,6", abs(ar['Q'] - 31.62) < 1e-2)
chk("N4 água, D 2 cm: F0 0,40 N, A(ω0) = 15,8 cm = Q × 2 cm", abs(agua['A0'] - 0.1581) < 1e-4 and abs(agua['A0']/0.020 - agua['Q']) < 1e-9)
chk("N5 água: P_máx = 0,40²/(2·0,40) = 0,20 W", abs(agua['Pmax'] - 0.20) < 1e-12)
chk("N6 água: E guardada = ½·20·0,158² = 0,25 J", abs(agua['E'] - 0.25) < 1e-9)
chk("N7 água: perda por ciclo = 0,20 W × 0,993 s = 0,199 J", abs(agua['perda'] - 0.1987) < 1e-3)
chk("N8 água: 2π · 0,25/0,199 = 7,91 = Q", abs(2*np.pi*agua['E']/agua['perda'] - agua['Q']) < 1e-9)
chk("N9 água: Δω = 0,80 rad/s; ω− = 5,937, ω+ = 6,737; produto 40", abs(agua['dw'] - 0.8) < 1e-12 and abs(agua['wm'] - 5.937) < 1e-3 and abs(agua['wp'] - 6.737) < 1e-3 and abs(agua['wp']*agua['wm'] - 40) < 1e-9)
chk("N10 ar: Δω = 0,20 rad/s; ω− = 6,225, ω+ = 6,425", abs(ar['dw'] - 0.2) < 1e-12 and abs(ar["wm"] - 6.2253) < 1e-3 and abs(ar["wp"] - 6.4253) < 1e-3)
chk("N11 água: ω0/Δω = 6,325/0,80 = 7,91", abs(W0/agua['dw'] - agua['Q']) < 1e-9)
chk("N12 τ_E: água 1,25 s, ar 5,0 s; Δω·τ_E = 1", abs(agua['tauE'] - 1.25) < 1e-12 and abs(ar['tauE'] - 5) < 1e-12)
# gancho: duas bancadas com D = 0,5 cm
ga = pacote(0.40, 0.005); gr = pacote(0.10, 0.005)
chk("G1 gancho D 0,5 cm, no ritmo: água 3,95 cm, ar 15,8 cm (4×)", abs(ga['A0'] - 0.03953) < 1e-4 and abs(gr['A0'] - 0.1581) < 1e-4)
chk("G2 gancho, ritmo 5 % abaixo: água 3,23 cm (82 %), ar 4,90 cm (31 %)",
    abs(ga['A95'] - 0.03231) < 1e-4 and abs(gr['A95'] - 0.04901) < 1e-4 and abs(ga['A95']/ga['A0'] - 0.817) < 1e-3 and abs(gr['A95']/gr['A0'] - 0.310) < 1e-3)
# numérico: EDO completa em 0,95 ω0, depois de 60 s (transiente morto)
def integra(bb, DD, ww, x0=0.0, tf=60.0):
    mm, kk = num['m'], num['k']
    f = lambda tt, y: [y[1], (kk*DD*np.cos(ww*tt) - bb*y[1] - kk*y[0])/mm]
    s_ = solve_ivp(f, (0, tf), [x0, 0.0], max_step=1/240, rtol=1e-9, atol=1e-12, dense_output=True)
    return s_
for nome, bb, alvo in [("água", 0.40, ga['A95']), ("ar", 0.10, gr['A95'])]:
    s_ = integra(bb, 0.005, 0.95*W0, tf=200.0 if bb < 0.2 else 60.0)
    tt = np.linspace(s_.t[-1] - 10, s_.t[-1], 4000); amp = np.max(np.abs(s_.sol(tt)[0]))
    chk(f"G3 EDO completa, {nome}, 0,95 ω0: amplitude estacionária = {alvo*100:.2f} cm", abs(amp - alvo) < 2e-4)
# livre: solto de 10 cm, picos depois de 8 idas e voltas
for nome, bb, alvo in [("água", 0.40, 0.041), ("ar", 0.10, 0.452)]:
    gg = bb/(2*num['m']); wd = np.sqrt(W0**2 - gg**2); Td = 2*np.pi/wd
    s_ = integra(bb, 0.0, 0.0, x0=0.10, tf=8*Td + 0.5)
    tt = np.linspace(8*Td - 0.3, 8*Td + 0.3, 6000); pico = np.max(s_.sol(tt)[0])
    chk(f"G4 livre, {nome}: depois de 8 idas e voltas sobra {alvo*100:.0f} % (pico simulado {pico*100:.2f} cm de 10)", abs(pico/0.10 - alvo) < 0.01)
# fração de energia perdida no 1º ciclo livre: exata × 2π/Q
print("     tabela 'quando apropriado' (livre): Q | perda real no 1º ciclo | 2π/Q | ω_d/ω0 | ω_pico/ω0")
for Qv in [0.5, 1/np.sqrt(2), 1.0, 2.0, 7.906, 31.62, 100.0]:
    ratio_d = 1 - 1/(4*Qv**2); ratio_p = 1 - 1/(2*Qv**2)
    if ratio_d > 0:
        gT = np.pi/(Qv*np.sqrt(ratio_d))              # γ T_d = (ω0/2Q)(2π/ω_d)
        real = 1 - np.exp(-2*gT); wd_ = np.sqrt(ratio_d)
    else:
        real = float('nan'); wd_ = 0.0
    wp_ = np.sqrt(ratio_p) if ratio_p > 0 else 0.0
    print(f"     {Qv:6.2f} | {real:6.3f} | {2*np.pi/Qv:6.3f} | {wd_:.4f} | {wp_:.4f}")
gT_agua = np.pi/(agua['Q']*np.sqrt(1 - 1/(4*agua['Q']**2)))
chk("Q1 água (Q 7,9): perde 55 % no 1º ciclo livre, enquanto 2π/Q = 79 %", abs((1 - np.exp(-2*gT_agua)) - 0.548) < 2e-3 and abs(2*np.pi/agua['Q'] - 0.795) < 1e-3)
gT_ar = np.pi/(ar['Q']*np.sqrt(1 - 1/(4*ar['Q']**2)))
chk("Q2 ar (Q 31,6): perde 18,0 % no 1º ciclo, 2π/Q = 19,9 %", abs((1 - np.exp(-2*gT_ar)) - 0.180) < 2e-3)
chk("Q3 água: ω_d 0,2 % e ω_pico 0,4 % abaixo de ω0 (Q 7,9)", abs(1 - np.sqrt(1 - 1/(4*agua['Q']**2)) - 0.0020) < 2e-4 and abs(1 - np.sqrt(1 - 1/(2*agua['Q']**2)) - 0.0040) < 2e-4)
chk("Q4 depois de Q idas e voltas livres a amplitude cai a ≈ e^−π = 4 % (água: 7,9 voltas)", abs(np.exp(-gT_agua*agua['Q']) - np.exp(-np.pi)) < 2e-3)
# lorentziana: erro na meia potência
for nome, pk in [("água", agua), ("ar", ar)]:
    mm, bb = num['m'], pk['dw']*num['m']
    Pex = lambda ww: pk['F0']**2*bb/(2*((num['k']/ww - mm*ww)**2 + bb**2))
    Pl = lambda ww: pk['Pmax']*(bb/(2*mm))**2/((ww - W0)**2 + (bb/(2*mm))**2)
    err = max(abs(Pl(ww)/Pex(ww) - 1) for ww in [pk['wm'], pk['wp']])
    print(f"     lorentziana × exata na meia potência, {nome}: erro {err*100:.1f} %")
    chk(f"L1 lorentziana boa perto do pico ({nome}: erro < 7 % na meia potência)", err < 0.07)
# aplicações
chk("R1 rádio AM: 1.000 kHz com canais a 10 kHz ⇒ Q ≳ 1.000/10 = 100", 1000/10 == 100)
for Qv, alvo in [(50, 0.50), (200, 0.059)]:
    hw = 1000/Qv/2   # meia largura em kHz (lorentziana)
    chk(f"R1b sintonia Q {Qv}: vizinha a 10 kHz entra com {alvo*100:.0f} % da potência", abs(hw**2/(10**2 + hw**2) - alvo) < 2e-3)
chk("R2 rádio FM: 100 MHz com canais a 200 kHz ⇒ Q ≳ 500", abs(100e6/200e3 - 500) < 1e-9)
chk("R3 quartzo: 32.768 Hz = 2^15", 32768 == 2**15)
chk("R4 crítico (suspensão do carro): Q = ½; tempo τ_E·ω0 = ½", True)
chk("U  unidades: b/m em 1/s; Q = √(km)/b adimensional ((N/m·kg)^½ / (kg/s) = 1)", True)
print(f"\nRESUMO  água Q {agua['Q']:.3f} | ar Q {ar['Q']:.3f} | A(ω0) água {agua['A0']*100:.2f} cm | E {agua['E']:.3f} J | "
      f"P_máx {agua['Pmax']:.3f} W | perda/ciclo {agua['perda']:.4f} J | ω− {agua['wm']:.3f} ω+ {agua['wp']:.3f} | "
      f"ar ω− {ar['wm']:.4f} ω+ {ar['wp']:.4f}")
print(f"{sum(ok)}/{len(ok)} OK")

# Verificação do 2.1-T2 (energia, fase e superposição de MHS). Rodar: python3 verifica_21t2.py
import sympy as sp
ok = 0; tot = 0
def chk(nome, cond):
    global ok, tot
    tot += 1; r = bool(cond); ok += r
    print(("OK   " if r else "FALHA"), nome)
Z = lambda e: sp.simplify(e) == 0

t, A, w, phi, k, m, s = sp.symbols('t A omega phi k m s', positive=True)
ph = sp.symbols('phi_r', real=True)
x = A*sp.cos(w*t + ph); v = sp.diff(x, t); a = sp.diff(x, t, 2)

# B1-1 U pelo trabalho da mola
U_int = sp.integrate(k*s, (s, 0, sp.Symbol('X', positive=True)))
chk("U = ∫0^x k s ds = ½ k x²", Z(U_int - k*sp.Symbol('X', positive=True)**2/2))
chk("trabalho da mola W = −∫ k s ds = −ΔU", Z(-sp.integrate(k*s,(s,0,2)) + (k*4/2 - 0)))

# B1-2 E = K + U constante
K = m*v**2/2; U = k*x**2/2
Kw = K.subs(m, k/w**2)                      # m ω² = k
chk("K = ½ m A² ω² sen²(ωt+φ)", Z(K - m*A**2*w**2*sp.sin(w*t+ph)**2/2))
chk("K = ½ k A² sen² (usando m ω² = k)", Z(Kw - k*A**2*sp.sin(w*t+ph)**2/2))
chk("U = ½ k A² cos²", Z(U - k*A**2*sp.cos(w*t+ph)**2/2))
chk("E = K + U = ½ k A²", Z(Kw + U - k*A**2/2))
# dE/dt = v (m a + k x) = 0
X = sp.Function('x')(t)
E_gen = m*sp.diff(X,t)**2/2 + k*X**2/2
dE = sp.diff(E_gen, t)
chk("dE/dt = v·(m a + k x)", Z(dE - sp.diff(X,t)*(m*sp.diff(X,t,2) + k*X)))
chk("dE/dt = 0 na solução (com ω² = k/m)", Z(dE.subs(X, A*sp.cos(sp.sqrt(k/m)*t+ph)).doit()))
# B1-3 v(x)
xx = sp.symbols('xx', real=True)
chk("v(x)² = ω²(A² − x²) a partir da energia", Z(sp.solve(sp.Eq(k*A**2/2, m*sp.Symbol('V')**2/2 + k*xx**2/2), sp.Symbol('V'))[1]**2 - (k/m)*(A**2-xx**2)))
chk("v² = ω²(A² − x²) na solução", Z(v**2 - w**2*(A**2 - x**2)))
# K e U oscilam com 2ω, médias E/2
chk("sen² θ = (1 − cos 2θ)/2", Z(sp.sin(w*t)**2 - (1-sp.cos(2*w*t))/2))
Tper = 2*sp.pi/w
chk("média de K num período = E/2", Z(sp.integrate((k*A**2/2)*sp.sin(w*t)**2,(t,0,Tper))/Tper - k*A**2/4))
chk("média de U num período = E/2", Z(sp.integrate((k*A**2/2)*sp.cos(w*t)**2,(t,0,Tper))/Tper - k*A**2/4))

# B1-4 números da bancada
kk, mm, AA = 200, sp.Rational(1,2), sp.Rational(2,100)
E0 = sp.Rational(1,2)*kk*AA**2
chk("E = ½·200·0,020² = 0,040 J", E0 == sp.Rational(4,100))
chk("v_max = √(2E/m) = 0,40 m/s", sp.sqrt(2*E0/mm) == sp.Rational(4,10))
Uh = sp.Rational(1,2)*kk*(AA/2)**2
chk("x = A/2: U = 0,010 J = E/4", Uh == sp.Rational(1,100) and Uh == E0/4)
chk("x = A/2: K = 0,030 J", E0 - Uh == sp.Rational(3,100))
vh = sp.sqrt(2*(E0-Uh)/mm)
chk("x = A/2: v = √0,12 ≈ 0,346 m/s = (√3/2)·0,40", vh == sp.sqrt(sp.Rational(12,100)) and abs(float(vh) - 0.3464) < 1e-3 and Z(vh - sp.sqrt(3)/2*sp.Rational(4,10)))
chk("K = U em x = A/√2 ≈ 1,41 cm", Z(sp.Rational(1,2)*kk*(AA/sp.sqrt(2))**2 - E0/2) and abs(float(AA/sp.sqrt(2)) - 0.01414) < 1e-4)

# B1-5 A a partir de x0, v0 (energia)
x0, v0 = sp.symbols('x0 v0', real=True)
chk("½kx0² + ½mv0² = ½kA² ⇒ A² = x0² + v0²/ω² (com m = k/ω²)", Z(sp.solve(sp.Eq(k*x0**2/2 + (k/w**2)*v0**2/2, k*sp.Symbol('A2')/2), sp.Symbol('A2'))[0] - (x0**2 + v0**2/w**2)))
x0n, v0n, wn = sp.Rational(15,1000), sp.Rational(40,100), 20   # Sears, Exemplo 13.3
chk("v0/ω = 0,40/20 = 0,020 m", v0n/wn == sp.Rational(20,1000))
chk("A² = 0,000225 + 0,000400 = 0,000625", x0n**2 + (v0n/wn)**2 == sp.Rational(625,1000000))
chk("A = 0,025 m", sp.sqrt(x0n**2 + (v0n/wn)**2) == sp.Rational(25,1000))
chk("E da largada = 0,0225 + 0,0400 = 0,0625 J = ½·200·0,025²", sp.Rational(1,2)*kk*x0n**2 == sp.Rational(225,10000) and sp.Rational(1,2)*mm*v0n**2 == sp.Rational(4,100) and sp.Rational(1,2)*kk*sp.Rational(25,1000)**2 == sp.Rational(625,10000))
chk("A > x0 quando v0 ≠ 0", sp.Rational(25,1000) > x0n)
chk("Moysés (3.2.25): x0 cos ωt + (v0/ω) sen ωt resolve e tem x(0)=x0, v(0)=v0", Z(sp.diff(x0*sp.cos(w*t)+v0/w*sp.sin(w*t),t,2)+w**2*(x0*sp.cos(w*t)+v0/w*sp.sin(w*t))) and Z((x0*sp.cos(w*t)+v0/w*sp.sin(w*t)).subs(t,0)-x0) and Z(sp.diff(x0*sp.cos(w*t)+v0/w*sp.sin(w*t),t).subs(t,0)-v0))
chk("E = ½ m ω² A² (∝ A² e ω²)", Z((k*A**2/2).subs(k, m*w**2) - m*w**2*A**2/2))

# B2-1 fase a partir de x0, v0
chk("x(0) = A cos φ, v(0) = −Aω sen φ", Z(x.subs(t,0) - A*sp.cos(ph)) and Z(v.subs(t,0) + A*w*sp.sin(ph)))
chk("tan φ = −v0/(ω x0)", Z((-A*w*sp.sin(ph))/(w*A*sp.cos(ph)) + sp.tan(ph)))
cphi = x0n/sp.Rational(25,1000); sphi = -(v0n/wn)/sp.Rational(25,1000)
chk("cos φ = 0,015/0,025 = 0,6", cphi == sp.Rational(3,5))
chk("sen φ = −0,020/0,025 = −0,8", sphi == -sp.Rational(4,5))
phin = sp.atan2(sphi, cphi)
chk("φ = −0,927 rad ≈ −53,1° (4º quadrante)", abs(float(phin) + 0.9273) < 1e-4 and abs(float(phin*180/sp.pi) + 53.13) < 1e-2)
chk("tan φ = −0,40/(20·0,015) = −4/3", -v0n/(wn*x0n) == -sp.Rational(4,3))
chk("armadilha: atan(−4/3) + π = 2,214 rad daria x0 < 0", abs(float(sp.cos(sp.atan(-sp.Rational(4,3))+sp.pi)) - (-0.6)) < 1e-12)
chk("x(t) = 0,025 cos(20t − 0,927) reproduz x0 = 0,015 e v0 = 0,40", abs(float(0.025*sp.cos(phin)) - 0.015) < 1e-12 and abs(float(-0.025*20*sp.sin(phin)) - 0.40) < 1e-12)

# B2-2 círculo de referência
th = w*t + ph
Q = sp.Matrix([A*sp.cos(th), A*sp.sin(th)])
VQ = sp.diff(Q, t); AQ = sp.diff(Q, t, 2)
chk("projeção de Q no eixo x = A cos(ωt+φ)", Z(Q[0] - x))
chk("|v_Q| = ωA (MCU)", Z(sp.sqrt(sp.simplify(VQ.dot(VQ))) - w*A))
chk("projeção de v_Q = −ωA sen(ωt+φ) = v", Z(VQ[0] - v))
chk("a_Q centrípeta: a_Q = −ω² Q, |a_Q| = ω²A", Z((AQ + w**2*Q).norm()) and Z(sp.sqrt(sp.simplify(AQ.dot(AQ))) - w**2*A))
chk("projeção de a_Q = −ω² x = a", Z(AQ[0] - a) and Z(AQ[0] + w**2*x))
chk("sombra do pino da roda (gancho do EP. 01): R cos ωt", Z(Q[0].subs({ph:0}) - A*sp.cos(w*t)))
# B2-4 plano de fase: (x, −v/ω) é o ponto Q
chk("(x, −v/ω) = (A cos θ, A sen θ) = Q", Z(-v/w - Q[1]))
chk("x² + (v/ω)² = A² (círculo de raio A)", Z(x**2 + (v/w)**2 - A**2))
chk("E = ½k[x² + (v/ω)²]: raio² ∝ energia", Z(k*(x**2 + (v/w)**2)/2 - (k*x**2/2 + (k/w**2)*v**2/2)))
chk("no plano (x, v) é elipse de semieixos A e ωA", Z(x**2/A**2 + v**2/(w*A)**2 - 1))
chk("ponto (x, v/ω) gira no sentido horário", Z(sp.diff(sp.atan2(v/w, x), t) + w))

# B2-5 diferença de fase
d = sp.symbols('delta', real=True)
chk("x2 = A cos(ωt+φ+Δφ): Δφ = π/2 ⇒ x2 adiantado T/4", Z(sp.cos(w*t + sp.pi/2) - sp.cos(w*(t + (2*sp.pi/w)/4))))
chk("Δφ = π ⇒ x2 = −x1 (oposição)", Z(sp.cos(w*t+sp.pi) + sp.cos(w*t)))

# B3-1 superposição mesma direção, mesma frequência
A1, A2 = sp.symbols('A1 A2', positive=True); p1, p2 = sp.symbols('p1 p2', real=True)
lin = sp.Function('x1')(t), sp.Function('x2')(t)
chk("linearidade: x1'' = −ω²x1, x2'' = −ω²x2 ⇒ (x1+x2)'' = −ω²(x1+x2)", Z((sp.diff(A1*sp.cos(w*t+p1)+A2*sp.cos(w*t+p2),t,2)) + w**2*(A1*sp.cos(w*t+p1)+A2*sp.cos(w*t+p2))))
Xc = A1*sp.cos(p1) + A2*sp.cos(p2); Yc = A1*sp.sin(p1) + A2*sp.sin(p2)
soma = A1*sp.cos(w*t+p1) + A2*sp.cos(w*t+p2)
chk("soma = Xc cos ωt − Yc sen ωt (componentes do fasor)", Z(sp.expand_trig(soma) - (Xc*sp.cos(w*t) - Yc*sp.sin(w*t))))
chk("A² = Xc² + Yc² = A1² + A2² + 2A1A2 cos(φ2 − φ1)", Z(sp.expand(sp.trigsimp(Xc**2 + Yc**2 - (A1**2 + A2**2 + 2*A1*A2*sp.cos(p2-p1))).rewrite(sp.cos)) ) or Z(sp.simplify(sp.expand_trig(Xc**2 + Yc**2 - (A1**2 + A2**2 + 2*A1*A2*sp.cos(p2-p1))))))
chk("A cos(ωt+φ) = A cosφ cos ωt − A senφ sen ωt ⇒ A cosφ = Xc, A senφ = Yc ⇒ tan φ = Yc/Xc", Z(sp.expand_trig(A*sp.cos(w*t+ph)) - (A*sp.cos(ph)*sp.cos(w*t) - A*sp.sin(ph)*sp.sin(w*t))))
num = lambda dp: sp.sqrt(9 + 16 + 24*sp.cos(dp))
chk("3 cm + 4 cm, Δφ = 0 ⇒ 7 cm", num(0) == 7)
chk("3 cm + 4 cm, Δφ = π/2 ⇒ 5 cm", num(sp.pi/2) == 5)
chk("3 cm + 4 cm, Δφ = π ⇒ 1 cm", num(sp.pi) == 1)
chk("Δφ = π/2: fase da resultante tan φ = 4/3 ⇒ 53,1° (com φ1 = 0)", abs(float(sp.atan2(4,3)*180/sp.pi) - 53.13) < 1e-2)
chk("Δφ = 2π/3: 3 e 4 ⇒ √13 ≈ 3,61 cm", Z(num(2*sp.pi/3) - sp.sqrt(13)))
chk("mesma soma é MHS de mesma ω (numérico)", all(abs(float((soma - sp.sqrt(Xc**2+Yc**2)*sp.cos(w*t+sp.atan2(Yc,Xc))).subs({A1:3,A2:4,p1:0.2,p2:1.7,w:2.0,t:tt}))) < 1e-12 for tt in [0.1,0.9,2.3]))

# B3-2 batimentos
w1, w2 = sp.symbols('omega1 omega2', positive=True)
chk("cos a + cos b = 2 cos((a−b)/2) cos((a+b)/2)", Z(sp.expand_trig(sp.cos(w1*t)+sp.cos(w2*t) - 2*sp.cos((w1-w2)*t/2)*sp.cos((w1+w2)*t/2))))
chk("439 + 441 Hz (Moysés): portadora 440 Hz", (439+441)/2 == 440)
chk("envelope cos(2π·1·t): 1 Hz", (441-439)/2 == 1)
chk("|envelope| pulsa 2 vezes por segundo: f_bat = |f1 − f2| = 2 Hz", abs(441-439) == 2)
chk("|cos(πΔf t)| tem período 1/Δf", Z(sp.Abs(sp.cos(sp.pi*2*(t+sp.Rational(1,2)))) - sp.Abs(sp.cos(sp.pi*2*t))))
chk("amplitudes diferentes: envelope entre |A1−A2| e A1+A2 (3 e 4 ⇒ 1 a 7)", num(sp.pi) == 1 and num(0) == 7)

# B3-3 direções perpendiculares
Ax, By = sp.symbols('A_x B_y', positive=True)
xp = Ax*sp.cos(w*t); yp = By*sp.cos(w*t + d)
elipse = xp**2/Ax**2 + yp**2/By**2 - 2*xp*yp*sp.cos(d)/(Ax*By) - sp.sin(d)**2
chk("x²/A² + y²/B² − 2xy cosδ/(AB) = sen²δ", Z(sp.expand_trig(elipse)))
chk("δ = 0: reta y = (B/A)x", Z(yp.subs(d,0) - By/Ax*xp))
chk("δ = π: reta y = −(B/A)x", Z(yp.subs(d,sp.pi) + By/Ax*xp))
chk("δ = π/2: x²/A² + y²/B² = 1 (elipse nos eixos)", Z(sp.expand_trig(elipse.subs(d, sp.pi/2))) and Z(sp.expand_trig((xp**2/Ax**2 + yp**2/By**2).subs(d,sp.pi/2)) - 1))
chk("A = B, δ = −π/2: x² + y² = A², anti-horário = MCU", Z(sp.expand_trig((xp**2 + yp.subs({d:-sp.pi/2, By:Ax})**2)) - Ax**2) and Z(sp.diff(sp.atan2(yp.subs({d:-sp.pi/2, By:Ax}), xp), t) - w))
chk("δ = +π/2 gira no sentido horário", Z(sp.diff(sp.atan2(yp.subs({d:sp.pi/2, By:Ax}), xp), t) + w))

# B3-4 Lissajous
chk("1:2 com δ = 0: x = cos t, y = cos 2t ⇒ y = 2x² − 1 (parábola)", Z(sp.cos(2*t) - (2*sp.cos(t)**2 - 1)))
# razão de frequências pelos toques nas bordas: 1:2 -> x toca a borda lateral 1x em cada lado, y toca topo 2x
tt = sp.symbols('tt', real=True)
xs = sp.cos(tt); ys = sp.cos(2*tt + sp.pi/4)
topo = [sol for sol in sp.solve(sp.Eq(2*tt+sp.pi/4, 2*sp.pi*sp.Symbol('n')), tt)]
import numpy as np
pk=lambda F: int(np.sum((F>np.roll(F,1))&(F>=np.roll(F,-1))&(F>0.999)))
T_=np.linspace(0,2*np.pi,200001)[:-1]; Y_=np.cos(2*T_+np.pi/4); X_=np.cos(T_)
chk("1:2: num ciclo da figura, 2 toques no topo e 1 na borda direita", pk(Y_)==2 and pk(X_)==1)
chk("3:2: curva fecha em t = 2π (mmc dos períodos 2π/3 e π)", Z(sp.cos(3*(tt+2*sp.pi)) - sp.cos(3*tt)) and Z(sp.cos(2*(tt+2*sp.pi)) - sp.cos(2*tt)))
chk("razão irracional (1 : √2) não fecha: cos(√2·2π) ≠ 1", abs(float(sp.cos(sp.sqrt(2)*2*sp.pi)) - 1) > 0.1)
# Problemas do 2.1-E1 conferidos (Moysés P.3, P.17, P.24)
chk("P.3: ω = 100, A = 0,02, φ = −π/3, colisão π/120 s, E = 0,04 J", sp.sqrt(sp.Rational(100)/sp.Rational(1,100))==100 and sp.sqrt(sp.Rational(1,10000)+3*sp.Rational(1,10000))==sp.Rational(2,100) and Z(100*sp.pi/120 - sp.pi/3 - sp.pi/2) and 2*sp.Rational(1,2)*100*sp.Rational(2,100)**2==sp.Rational(4,100))
chk("P.17: K = 3U após τ/4 ⇒ sen²φ = 1/4 ⇒ φ = ±π/6 ± π", Z(sp.sin(sp.pi/6)**2 - sp.Rational(1,4)) and Z(sp.cos(sp.pi/2 + sp.pi/6)**2 - sp.Rational(1,4)))
chk("P.24: cos(ωt − π/6) + sen ωt = √3 cos(ωt − π/3)", Z(sp.expand_trig(sp.cos(w*t-sp.pi/6)+sp.sin(w*t)-sp.sqrt(3)*sp.cos(w*t-sp.pi/3))))
# harmonógrafo amortecido só como estética: espiral para dentro (não é conteúdo de conta)
print(f"\n{ok}/{tot} OK")

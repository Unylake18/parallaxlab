"""Verificação do 2.2-T2 · oscilador forçado, transiente e ressonância (yt_0079 · EP. 07 provisório).
sympy (simbólico) + scipy (integração numérica da EDO completa). Saída: OK/FALHA por item."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
ok = []
def chk(nome, cond):
    ok.append(bool(cond)); print(("OK    " if cond else "FALHA ") + nome)

t, w, w0, m, k, b, F0, A, d = sp.symbols('t omega omega_0 m k b F_0 A delta', positive=True)
x = sp.Function('x')
# 1. equação: m x'' + b x' + k x = F0 cos(wt)
# 2. superposição: x_h + x_p resolve se x_p resolve
xh, xp = sp.Function('xh')(t), sp.Function('xp')(t)
L = lambda f: m*sp.diff(f,t,2)+b*sp.diff(f,t)+k*f
chk("2  linearidade: L[xh+xp] = L[xh]+L[xp]", sp.simplify(L(xh+xp)-L(xh)-L(xp))==0)
# 3. sem atrito: tentativa C cos wt
C = sp.symbols('C')
eq = sp.expand(m*sp.diff(C*sp.cos(w*t),t,2)+k*C*sp.cos(w*t)-F0*sp.cos(w*t))
Csol = sp.solve(sp.simplify(eq/sp.cos(w*t)), C)[0]
chk("3  C = F0/(k - m w^2)", sp.simplify(Csol - F0/(k-m*w**2))==0)
chk("3b C = (F0/m)/(w0^2-w^2) com k = m w0^2", sp.simplify(Csol.subs(k,m*w0**2) - F0/(m*(w0**2-w**2)))==0)
chk("4  limite lento: C -> F0/k", sp.limit(Csol, w, 0)==F0/k)
chk("4b limite rápido: C*w^2 -> -F0/m", sp.limit(Csol*w**2, w, sp.oo)==-F0/m)
# 5. partindo do repouso sem atrito: (4.3.18)
xr = F0/(m*(w0**2-w**2))*(sp.cos(w*t)-sp.cos(w0*t))
chk("5  repouso sem atrito resolve a EDO", sp.simplify(m*sp.diff(xr,t,2)+m*w0**2*xr-F0*sp.cos(w*t))==0)
chk("5b x(0)=0, v(0)=0", xr.subs(t,0)==0 and sp.diff(xr,t).subs(t,0)==0)
chk("5c forma do Moysés (4.3.18)", sp.simplify(xr - (-F0/(m*(w0+w))*(sp.cos(w0*t)-sp.cos(w*t))/(w0-w)))==0)
lim = sp.limit((sp.cos(w*t)-sp.cos(w0*t))/(w0**2-w**2), w, w0)
chk("6  limite w->w0: t sen(w0 t)/(2 w0)", sp.simplify(lim - t*sp.sin(w0*t)/(2*w0))==0)
xres = F0/(2*m*w0)*t*sp.sin(w0*t)
chk("6b ressonância sem atrito resolve a EDO", sp.simplify(m*sp.diff(xres,t,2)+m*w0**2*xres-F0*sp.cos(w0*t))==0)
# 7. com atrito: A cos(wt - d) resolve se A e d como abaixo
Aw = F0/sp.sqrt((k-m*w**2)**2+(b*w)**2)
xs = A*sp.cos(w*t-d)
res = sp.expand(sp.expand_trig(L(xs)-F0*sp.cos(w*t)))
cc, ss = res.coeff(sp.cos(w*t)), res.coeff(sp.sin(w*t))
sol_cos = sp.simplify(cc.subs({sp.cos(d):(k-m*w**2)/sp.sqrt((k-m*w**2)**2+(b*w)**2), sp.sin(d):b*w/sp.sqrt((k-m*w**2)**2+(b*w)**2), A:Aw}))
sol_sin = sp.simplify(ss.subs({sp.cos(d):(k-m*w**2)/sp.sqrt((k-m*w**2)**2+(b*w)**2), sp.sin(d):b*w/sp.sqrt((k-m*w**2)**2+(b*w)**2), A:Aw}))
chk("7  estacionário: coef. de cos(wt) zera", sol_cos==0)
chk("7b estacionário: coef. de sen(wt) zera", sol_sin==0)
chk("7c sen(atraso) = b w/raiz(...) > 0: atraso entre 0 e pi", sp.simplify(b*w/sp.sqrt((k-m*w**2)**2+(b*w)**2)).is_positive)
# 8. ponteiros: x' = wA cos(wt-d+pi/2), x'' = w^2 A cos(wt-d+pi)
chk("8  x' é o ponteiro adiantado 90°", sp.simplify(sp.diff(xs,t) - w*A*sp.cos(w*t-d+sp.pi/2))==0)
chk("8b x'' é o ponteiro adiantado 180°", sp.simplify(sp.diff(xs,t,2) - w**2*A*sp.cos(w*t-d+sp.pi))==0)
# 9. limites e ressonância
chk("9  A(0) = F0/k", sp.simplify(Aw.subs(w,0)-F0/k)==0)
chk("9b A(w0) = F0/(b w0)", sp.simplify(Aw.subs(k,m*w0**2).subs(w,w0)-F0/(b*w0))==0)
chk("9c b -> 0 recupera |C| (comparando quadrados)", sp.simplify(Aw.subs(b,0)**2 - Csol**2)==0)
# 10. pico exato
den = (k-m*w**2)**2+(b*w)**2
crit = sp.solve(sp.diff(den,w), w)
wp = sp.sqrt(k/m - b**2/(2*m**2))
chk("10 dD/dw = 0 em w = sqrt(k/m - b^2/2m^2)", any(sp.simplify(c-wp)==0 for c in crit))
chk("10b d²D/dw² > 0 no pico (k=20,m=.5,b=.4)", sp.diff(den,w,2).subs({k:20,m:sp.Rational(1,2),b:sp.Rational(2,5),w:wp.subs({k:20,m:sp.Rational(1,2),b:sp.Rational(2,5)})})>0)
chk("10c pico some se b^2 >= 2km", sp.simplify((k/m - b**2/(2*m**2)).subs(b,sp.sqrt(2*k*m)))==0)
v_amp = w*Aw
cv = [c for c in sp.solve(sp.diff(v_amp**2,w),w) if c.is_positive is not False]
chk("10d velocidade máxima em w0 exatamente", any(sp.simplify(c - sp.sqrt(k/m))==0 for c in cv))
# 11. números do aparato
mv, kv, bv, D = .50, 20.0, .40, .020
F0v = kv*D; w0v = np.sqrt(kv/mv)
Af = lambda ww, bb=bv: F0v/np.sqrt((kv-mv*ww**2)**2+(bb*ww)**2)
df = lambda ww, bb=bv: np.degrees(np.arctan2(bb*ww, kv-mv*ww**2))
print(f"   w0 = {w0v:.4f} rad/s, T0 = {2*np.pi/w0v:.4f} s, f0 = {w0v/2/np.pi:.4f} Hz, F0 = {F0v:.2f} N, b/2m = {bv/2/mv:.2f} 1/s")
for ww in (2.0, w0v, 15.0):
    print(f"   w = {ww:6.3f}: A = {100*Af(ww):6.3f} cm, atraso = {df(ww):6.2f} graus")
chk("11 w0 = 6,32 rad/s e T0 = 0,99 s", abs(w0v-6.3246)<1e-3 and abs(2*np.pi/w0v-0.9935)<1e-3)
chk("11b lento (2 rad/s): 2,22 cm, 2,5°", abs(100*Af(2)-2.220)<.005 and abs(df(2)-2.54)<.05)
chk("11c ressonância: 15,8 cm, 90°", abs(100*Af(w0v)-15.81)<.01 and abs(df(w0v)-90)<1e-9)
chk("11d rápido (15 rad/s): 0,43 cm, 176°", abs(100*Af(15)-0.4315)<.001 and abs(df(15)-176.29)<.05)
wpv = np.sqrt(kv/mv - bv**2/(2*mv**2))
chk(f"11e pico em {wpv:.3f} rad/s (0,4 % abaixo), A_max = {100*Af(wpv):.2f} cm", abs(wpv-6.2992)<1e-3 and abs(100*Af(wpv)-15.84)<.01)
chk("11f sem pico: b = raiz(2km) = 4,47 kg/s", abs(np.sqrt(2*kv*mv)-4.472)<1e-3)
for bb in (0.2, 0.4, 0.7, 1.0, 2.0):
    bs = bb*np.sqrt(kv*mv); ws = np.linspace(.01, 3*w0v, 20001); i = np.argmax(Af(ws,bs))
    print(f"   família do Sears b = {bb}·raiz(km) = {bs:.2f} kg/s: pico {Af(ws[i],bs)/(F0v/kv):.2f}·F0/k em w/w0 = {ws[i]/w0v:.3f}")
# 12. integração numérica: transiente some, estacionário fica, para três condições iniciais
def edo(tt, y, ww, bb):
    return [y[1], (F0v*np.cos(ww*tt)-bb*y[1]-kv*y[0])/mv]
def xstac(tt, ww, bb=bv):
    dd = np.arctan2(bb*ww, kv-mv*ww**2); return Af(ww,bb)*np.cos(ww*tt-dd)
ww = 4.0
fins = []
for y0 in ([0,0],[.10,0],[-.05,.5]):
    s = solve_ivp(edo,(0,25),y0,args=(ww,bv),rtol=1e-10,atol=1e-12,dense_output=True)
    tt = np.linspace(20,25,400); fins.append(np.max(np.abs(s.sol(tt)[0]-xstac(tt,ww))))
chk(f"12 três condições iniciais, mesmo estacionário depois de 20 s (erro máx {max(fins)*1000:.3f} mm)", max(fins)<1e-3)
tt = np.linspace(0, 12, 6001)
s = solve_ivp(edo,(0,12),[0,0],args=(w0v,bv),rtol=1e-10,atol=1e-12,dense_output=True)
xx = s.sol(tt)[0]
env_teo = Af(w0v)*(1-np.exp(-bv*tt/(2*mv)))
picos = [(tt[i],abs(xx[i])) for i in range(1,len(tt)-1) if abs(xx[i])>=abs(xx[i-1]) and abs(xx[i])>=abs(xx[i+1])]
err = max(abs(a-Af(w0v)*(1-np.exp(-bv*tp/(2*mv)))) for tp,a in picos if tp>0.5)
print(f"   ressonância a partir do repouso: picos {', '.join(f'{100*a:.1f}' for tp,a in picos[1:12:2])} cm …; erro máx do envelope 1-e^(-bt/2m): {100*err:.2f} cm")
chk("12b envelope (F0/b w0)(1 - e^{-bt/2m}) dentro de 0,3 cm", err<.003)
chk("12c inclinação inicial F0/(2 m w0) = 6,3 cm/s", abs(100*F0v/(2*mv*w0v)-6.325)<.01)
for T_ in (2.5, 5, 10):
    print(f"   transiente após {T_:>4} s: e^(-b t/2m) = {100*np.exp(-bv*T_/(2*mv)):.1f} %")
# 13. batimento do transiente (sem atrito, w = 5 rad/s)
wb = 5.0
chk(f"13 batimento sem atrito: período 2π/(w0-w) = {2*np.pi/(w0v-wb):.2f} s", abs(2*np.pi/(w0v-wb)-4.742)<.01)
chk(f"13b amplitude máxima do batimento = 2F0/m|w0²-w²| = {100*2*F0v/(mv*abs(w0v**2-wb**2)):.2f} cm", abs(100*2*F0v/(mv*abs(w0v**2-wb**2))-10.67)<.01)
s = solve_ivp(edo,(0,30),[0,0],args=(wb,bv),rtol=1e-10,atol=1e-12,dense_output=True)
tt = np.linspace(25,30,500)
chk(f"13c com atrito, o batimento morre: depois de 25 s sobra só o estacionário ({100*Af(wb):.2f} cm)", np.max(np.abs(s.sol(tt)[0]-xstac(tt,wb)))<5e-4)
# 14. ressonância: força em fase com a velocidade => potência média positiva máxima
P = sp.simplify(sp.integrate((F0*sp.cos(w*t))*sp.diff(A*sp.cos(w*t-d),t),(t,0,2*sp.pi/w))*w/(2*sp.pi))
chk("14 potência média = (1/2) F0 w A sen(atraso) ≥ 0", sp.simplify(P - F0*w*A*sp.sin(d)/2)==0)
# 15. máquina de lavar (ordem de grandeza) e taça
chk("15 1200 rpm = 20 Hz = 126 rad/s", abs(1200/60-20)<1e-9)
print(f"\n{sum(ok)}/{len(ok)} OK")

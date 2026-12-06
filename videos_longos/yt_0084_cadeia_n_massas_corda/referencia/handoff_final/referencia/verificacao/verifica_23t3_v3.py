"""Checagens extras da narração v3 (refino Gemini filtrado). Rodar: python3 verifica_23t3_v3.py"""
import numpy as np
ok=0; tot=0
def chk(nome, cond):
    global ok, tot
    tot+=1; ok+=bool(cond); print(("OK  " if cond else "ERRO"), nome)
# B1-4: matriz K - w^2 M da bancada (m 0,5; k 8; kappa 12)
m,k,ka=0.5,8.0,12.0
K=np.array([[k+ka,-ka],[-ka,k+ka]]); M=m*np.eye(2)
A1=K-16*M; A2=K-64*M
chk("w=4: linhas OPOSTAS ([[12,-12],[-12,12]])", np.allclose(A1,[[12,-12],[-12,12]]) and np.allclose(A1[0],-A1[1]))
chk("w=4: linhas NAO sao iguais", not np.allclose(A1[0],A1[1]))
chk("w=8: toda -12", np.allclose(A2,-12*np.ones((2,2))))
w2=np.sort(np.linalg.eigvals(np.linalg.inv(M)@K).real); chk("autovalores w^2 = 16 e 64", np.allclose(w2,[16,64]))
chk("det: (20-0,5w^2)^2-144 raizes w^2=16,64", all(abs((20-0.5*x)**2-144)<1e-9 for x in (16,64)))
# cadeia
w0=4.0
def modos(N,w0=4.0):
    K=2*np.eye(N)-np.eye(N,k=1)-np.eye(N,k=-1)
    ev,V=np.linalg.eigh(K); return w0*np.sqrt(ev),V
w,V=modos(3)
chk("N=3: 3,06 5,66 7,39", np.allclose(w,[3.0615,5.6569,7.3910],atol=1e-3))
chk("N=3: c = sqrt2, 0, -sqrt2 (c=2-w^2/w0^2)", np.allclose(2-(w/w0)**2,[np.sqrt(2),0,-np.sqrt(2)],atol=1e-9))
chk("modos ortogonais (K simetrica)", np.allclose(V.T@V,np.eye(3),atol=1e-9))
chk("2pi/3,06 = 2,05 s", abs(2*np.pi/w[0]-2.053)<0.002)
# n=4 zera, n=5 = -(modo 3)
j=np.arange(1,4); N=3
chk("n=4 zera todas as contas", np.allclose(np.sin(4*j*np.pi/(N+1)),0,atol=1e-12))
chk("n=5 = - modo 3", np.allclose(np.sin(5*j*np.pi/(N+1)),-np.sin(3*j*np.pi/(N+1)),atol=1e-12))
chk("n=0 zera", np.allclose(np.sin(0*j),0))
# puxao do meio
y0=np.array([0,1,0.]); a=[V[:,i]@y0/(V[:,i]@V[:,i]) for i in range(3)]
v1=V[:,0]/V[1,0]*np.sqrt(2); 
chk("meio: alfa2 = 0 (modo 2 tem no)", abs(V[1,1])<1e-12)
chk("razao w3/w1 = 1+sqrt2", abs(w[2]/w[0]-(1+np.sqrt(2)))<1e-3)
# zigzag: w^2 = 4 w0^2
N=10; wz=modos(N)[0][-1]; chk("N=10 modo mais alto < 2 w0 e ziguezague 4 y", wz<2*w0 and wz>0.97*2*w0)
Kz=2*np.eye(N)-np.eye(N,k=1)-np.eye(N,k=-1); yz=(-1.0)**np.arange(N)
chk("ziguezague puro: K y ~ 4 y no miolo", np.allclose((Kz@yz)[1:-1],4*yz[1:-1]))
# limite
for Np,exp in ((3,3.0615),(7,3.1214),(15,3.1366),(47,3.1411)):
    om=2*(Np+1)*np.sin(np.pi/(2*(Np+1))); chk(f"w1 com N={Np} = {exp}", abs(om-exp)<6e-4)
for Np,pct in ((3,2.6),(47,0.02)):
    e=np.pi**2/(24*(Np+1)**2)*100; chk(f"erro 1o modo N={Np} ~ {pct} %", abs(e-pct)<0.05)
chk("w0*a = sqrt(F/mu) independe de N", all(abs((Np+1)*(1.0/(Np+1))-1)<1e-12 for Np in (3,7,47)))
# contrabaixo e atomos
v=np.sqrt(1600/0.040); chk("contrabaixo v=200 m/s, f1=20 Hz", abs(v-200)<1e-9 and abs(v/(2*5)-20)<1e-9)
chk("0,65 m / 0,25 nm = 2,6e9 atomos", abs(0.65/0.25e-9-2.6e9)<1e7)
chk("teto N=47: 2*w0 = 96 rad/s (w0=48)", abs(2*48-96)<1e-9)
print(f"\n{ok}/{tot}")

"""Alvos v2 da cordilheira (B4-2): ortográfica, perfis opacos (sem malha), teto = 0,80 W.
Unidades = unidades do Manim (1 u = 120 px a 1080p). Rode: python3 qa22t3_3d_v2.py"""
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
m,k,F0=0.5,20.0,0.4; w0=(k/m)**.5; PM=0.8   # pico de b=0,10 => 0,80 W
def P(w,b): return F0**2*b/(2*((k/w-m*w)**2+b**2))
BS=[2.0,1.2,0.8,0.4,0.2,0.1]                 # perfis (frente -> fundo)
def X(r): return (r-1)*10                    # ω/ω0 0,7..1,3 -> ±3 u
def Y(p): return p/PM*3
def Z(b): return (2.0-b)/1.9*5
def wpm(b): d=(-b+(b*b+4*m*k)**.5)/(2*m)*0,0 if False else None
def wpm(b): return (-b+(b*b+4*m*k)**.5)/(2*m),(b+(b*b+4*m*k)**.5)/(2*m)
BG='#081A25'; CY='#35D9FF'; AR='#C9D6E3'; VI='#9C8CFF'; DIM='#8FA3C4'
def base(fn,titulo):
    f=plt.figure(figsize=(16,9),dpi=120); ax=f.add_axes([0,0,1,1]); ax.set_xlim(-8,8); ax.set_ylim(-4.5,4.5); ax.axis('off')
    f.patch.set_facecolor(BG)
    for g in range(-8,9): ax.plot([g,g],[-4.5,4.5],color='#12384a',lw=.5)
    for g in range(-4,5): ax.plot([-8,8],[g,g],color='#12384a',lw=.5)
    ax.text(-7.7,4.1,'OSCILAÇÕES E ONDAS · FATOR DE QUALIDADE, LARGURA E ENERGIA',color=DIM,fontsize=9,va='center')
    ax.text(-7.7,3.6,'A CORDILHEIRA DA RESSONÂNCIA',color='w',fontsize=17,fontweight='bold',va='center')
    ax.text(-6.8,2.9,titulo,color=DIM,fontsize=13,fontweight='bold',va='center')
    return f,ax
OX,OY=-3.5,-2.9   # origem na retícula? (-3,5 não é inteiro): use -4 ou -3
OX=-3.0
def frente():
    f,ax=base(None,'DE FRENTE'); el=np.radians(32)
    sx=lambda x:OX+x; sy=lambda y,z:OY+y*np.cos(el)+z*np.sin(el)
    w=np.linspace(.7,1.3,1201)
    for b in BS[::-1]:           # fundo primeiro
        pass
    for b in sorted(BS,key=lambda b:-Z(b)):   # maior Z (fundo) primeiro
        x=sx(X(w)); y=sy(Y(P(w*w0,b)),Z(b)); y0=sy(0*w,Z(b))
        ax.fill_between(x,y0,y,color='#0C3347',zorder=2+Z(b),lw=0)
        ax.plot(x,y,color={0.4:CY,0.1:AR}.get(b,'#2AA7C9'),lw={0.4:3,0.1:3}.get(b,1.6),zorder=3+Z(b))
        wm,wp=wpm(b); 
        for ww in (wm,wp):
            if .7<=ww/w0<=1.3: ax.plot(sx(X(ww/w0)),sy(Y(P(ww,b)),Z(b)),'o',color=VI,ms=6,zorder=4+Z(b))
    for ww in (0,1):
        pts=[(sx(X(wpm(b)[ww]/w0)),sy(Y(P(wpm(b)[ww],b)),Z(b))) for b in sorted(BS,key=lambda b:-Z(b))]
    ax.plot([OX-3,OX+3.4],[OY,OY],color=DIM,lw=1.2); ax.plot([OX-3,OX-3],[OY,OY+3.4],color=DIM,lw=1.2)
    ax.text(OX+3.6,OY,r'$\omega/\omega_0$',color=VI,fontsize=15,va='center'); ax.text(OX-3,OY+3.6,r'$\langle P\rangle$',color=CY,fontsize=15,ha='center')
    ax.text(OX-3.3,OY+3*np.cos(el),'0,80 W',color=DIM,fontsize=10,ha='right'); ax.plot([OX-3.1,OX-2.9],[OY+3*np.cos(el)]*2,color=DIM)
    ax.text(OX+0.6,OY+3.9,'AR  b = 0,10',color=AR,fontsize=12,fontweight='bold'); ax.text(OX+0.9,OY+1.9,'ÁGUA  b = 0,40',color=CY,fontsize=12,fontweight='bold')
    ax.text(OX+3.1,OY+0.8,'b = 2,0 na frente\nb = 0,10 ao fundo',color=DIM,fontsize=10)
    f.savefig('21_B4-2_frente_v3_REF.jpg',dpi=120,facecolor=BG); plt.close(f)
def lado():
    f,ax=base(None,'DE LADO'); bb=np.linspace(.1,1.0,400)
    sx=lambda b:-6+(b-.1)/0.9*6; sy=lambda p:OY+Y(p)
    for r,c,lw in [(1,'w',3),(.98,CY,1.5),(.95,CY,1.5),(.9,CY,1.5),(.8,CY,1.5),(.7,CY,1.5)]:
        ax.plot(sx(bb),sy(P(r*w0,bb)),color=c,lw=lw)
    ax.plot([-6,0.4],[OY,OY],color=DIM,lw=1.2); ax.plot([-6,-6],[OY,OY+3.4],color=DIM,lw=1.2)
    ax.text(0.6,OY,'b',color='#FF5A3C',fontsize=15,va='center'); ax.text(-6,OY+3.6,r'$\langle P\rangle$',color=CY,fontsize=15,ha='center')
    ax.text(-1.4,OY+0.6,r'CRISTA $\propto 1/b$',color='w',fontsize=14,fontweight='bold')
    ax.annotate('ω ≠ ω₀',xy=(-3.3,OY+0.42),xytext=(-2.0,OY+1.4),color=DIM,fontsize=11,arrowprops=dict(arrowstyle='-',color=DIM,lw=.8))
    for bv in (0.1,0.2,0.4,0.6,0.8,1.0):
        ax.plot([sx(bv)]*2,[OY-.06,OY+.06],color=DIM); ax.text(sx(bv),OY-.3,str(bv).replace('.',','),color='#FF5A3C',fontsize=9,ha='center')
    ax.annotate('b = 0,40 (água)',xy=(sx(.4),OY+Y(P(w0,.4))),xytext=(-3.0,OY+2.4),color=CY,fontsize=11,arrowprops=dict(arrowstyle='-',color=CY,lw=.8))
    ax.annotate('b = 0,10 (ar)',xy=(sx(.1),OY+Y(P(w0,.1))),xytext=(-5.4,OY+3.3),color=AR,fontsize=11,arrowprops=dict(arrowstyle='-',color=AR,lw=.8))
    f.savefig('22_B4-2_lado_v3.jpg',dpi=120,facecolor=BG); plt.close(f)
def cima():
    f,ax=base(None,'DE CIMA'); w=np.linspace(.7,1.3,500); bb=np.linspace(.1,1.6,300); W,B=np.meshgrid(w,bb)
    sx=lambda x:OX+x; sy=lambda z:OY+(Z(1e-9+0)*0)+(2.0-z)/1.9*4*0+ (z-0.1)/1.9*4  # b cresce para cima
    Pm=P(W*w0,B); ax.contour(OX+X(W),OY+(B-.1)/1.9*4,Pm,levels=[.05,.1,.2,.4,.8],colors=['#1B6C86','#2395B3','#2AA7C9',CY,'w'],linewidths=1.3)
    for s in (0,1):
        ax.plot([OX+X(wpm(b)[s]/w0) for b in bb],[OY+(b-.1)/1.9*4 for b in bb],color=VI,lw=2.5)
    ax.plot([OX,OX],[OY,OY+4],color='w',lw=1)
    ax.plot([OX-3,OX+3.4],[OY,OY],color=DIM,lw=1.2); ax.plot([OX-3,OX-3],[OY,OY+4.4],color=DIM,lw=1.2)
    for bv,t in ((1.5,'3,0'),(0.6,'1,2')):
        pass
    for bv,t in ((1.5,'3,0'),(0.6,'1,2')):
        yy=OY+(bv-.1)/1.9*4; a,bq=wpm(bv); ax.annotate('',xy=(OX+X(bq/w0),yy),xytext=(OX+X(a/w0),yy),arrowprops=dict(arrowstyle='<->',color='w',lw=1.6))
        ax.text(OX+X(bq/w0)+.2,yy,rf'$\Delta\omega={t}$ rad/s   ($b={str(bv).replace(".",",")}$)',color=VI,fontsize=11,va='center')
    ax.text(OX+3.6,OY,r'$\omega/\omega_0$',color=VI,fontsize=15,va='center'); ax.text(OX-3,OY+4.6,'b',color='#FF5A3C',fontsize=15,ha='center')
    for lv,wq in ((0.05,'0,05 W'),(0.2,'0,20 W'),(0.8,'0,80 W')):
        bt=[b for b in bb if abs(P(w0,b)-lv)<.004]
        if bt: ax.text(OX+.08,OY+(bt[0]-.1)/1.9*4+.02,wq,color=DIM,fontsize=8)
    f.savefig('23_B4-2_de_cima_v3.jpg',dpi=120,facecolor=BG); plt.close(f)
frente(); lado(); cima()

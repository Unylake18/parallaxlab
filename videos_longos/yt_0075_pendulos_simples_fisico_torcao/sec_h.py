"""yt_0075 · PH = H1 com gravidade no lugar da mola, ainda é MHS? (alvos 01 e 02).
10° × 70° com T₀ = 2,0 s pela equação completa (RK4): cruzam a vertical em sentidos opostos em τ ≈ 10,5 s e ficam em oposição
em τ = 11,0 s (5 oscilações do de 70° = 5,5 do de 10°), com câmera lenta 0,5× nesse trecho. Depois aço × madeira juntos."""
from k75 import *  # noqa: F401,F403
from k75 import _base_y  # noqa: F401

W_H = math.pi            # T₀ = 2,0 s
XL, XR, YP = -3.0, 3.0, 3.0      # pivôs em u inteiros (alvo v2)
TAU_LENTO = (9.8, 11.6)  # trecho em câmera lenta (τ, s)


def rotulo_h(s):
    return ta(s, 30, ANG if "70" in s else WH).move_to(P3(0, -1.6))


def pergunta():
    q = ta("COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?", 28, WH).move_to(P3(0, 3.72))
    q._caneta, q._esc = True, False
    return q


def par_aco_madeira(c):
    a = Pend(c, XL, YP, 3.0, th=8.0, r=0.3, mat="bolaesc", aro_cor=STEEL, nome="H1 aço")
    b = Pend(c, XR, YP, 3.0, th=8.0, r=0.3, mat="madeira", aro_cor=WOOD, nome="H1 madeira")
    la = ta("AÇO", 17, GEO).move_to(P3(XL + 0.42, -0.6))
    lm = ta("MADEIRA", 17, GEO).move_to(P3(XR + 0.42, -0.6))
    h3 = rotulo_h("AÇO × MADEIRA: JUNTOS")
    h3._caneta, h3._esc = True, False
    return a, b, la, lm, h3


def fim_ph(c):
    """último quadro do PH (= 1º do PA): aço e madeira seguindo juntos, pergunta e rótulos na tela."""
    st = json.loads((AQUI / "estados" / "PH.json").read_text(encoding="utf-8"))
    a, b, la, lm, h3 = par_aco_madeira(c)
    ig = Integ(8.0, W_H, tmax=60)
    tau = TempoSim(c, t0=-st["tau2"])
    for p_ in (a, b):
        p_.solta(8.0, W_H, integ=ig, tau=tau)
        c.ap(p_.f3d)
    q = pergunta()
    for m in (q, h3):
        ja_escrita(m)
    return (a, b), (q, la, lm, h3, a.vert, a.aro, b.vert, b.aro)


class PH(Base):
    CANTO = False

    def corpo(self):
        self.an("H1")
        q = pergunta()
        a = Pend(self, XL, YP, 3.0, th=0.0, alpha=1.0, nome="H1 10°")          # já no 1º quadro do vídeo (Q-VAZIO)
        b = Pend(self, XR, YP, 3.0, th=0.0, alpha=1.0, nome="H1 70°")
        for p in (a, b):
            self.ap(p.f3d)
            self.add(p.aro)
        cq = caneta(q, ritmo=0.45)
        self.play(cq, a.al.animate.set_value(1.0), b.al.animate.set_value(1.0), Create(a.vert), Create(b.vert), run_time=cq.tot)
        self._reg_pena(q)
        self.gat("um fio uma bolinha e mais nada")
        self.wait(0.1)
        self.gb("um eu solto de dez graus o outro de setenta")
        self.play(a.th.animate.set_value(-10.0), b.th.animate.set_value(-70.0), run_time=1.4, rate_func=smooth)
        g1 = DashedVMobject(Circle(radius=0.24).move_to(P3(*a.bola())), num_dashes=14).set_stroke(MAS, 1.6, 0.4)
        g2 = DashedVMobject(Circle(radius=0.24).move_to(P3(*b.bola())), num_dashes=14).set_stroke(MAS, 1.6, 0.4)
        ar1 = Arc(radius=1.1, start_angle=-PI / 2, angle=math.radians(-10), arc_center=P3(XL, YP)).set_stroke(ANG, 2.6)
        ar2 = Arc(radius=1.1, start_angle=-PI / 2, angle=math.radians(-70), arc_center=P3(XR, YP)).set_stroke(ANG, 2.6)
        t1 = ta("10°", 17, ANG)
        t1.move_to(P3(0, 1.45)).align_to(P3(XL, 0), LEFT)
        t2 = linha([(r"\theta_0", ANG), ("@= 70°", ANG)], size=26.4, tsize=16.0).move_to(P3(XR, -1.0))
        h = rotulo_h("10° × 70°")
        for m in (t1, t2, h):
            m._caneta, m._esc = True, False
        self.add(g1, g2)
        self.play(Create(ar1), Create(ar2), run_time=0.5)
        self.pena(t1, t2, h)
        tau = TempoSim(self)
        ia, ib = Integ(-10.0, W_H, tmax=80), Integ(-70.0, W_H, tmax=80)
        a.solta(-10.0, W_H, integ=ia, tau=tau)
        b.solta(-70.0, W_H, integ=ib, tau=tau)
        t_rel = self.tc()
        tau.muda(0.5, t=t_rel + TAU_LENTO[0])
        tau.muda(1.0, t=t_rel + TAU_LENTO[0] + 2 * (TAU_LENTO[1] - TAU_LENTO[0]))
        t_op = t_rel + TAU_LENTO[0] + 2 * (11.0 - TAU_LENTO[0])
        print(f"[pendulo] H1 solta em t = {t_rel:.3f} s; câmera lenta 0,5× de τ = {TAU_LENTO[0]} a {TAU_LENTO[1]} s; oposição τ = 11,0 s no t = {t_op:.3f} s")
        self.gb("uma duas três e na quinta")
        h2 = rotulo_h("DESCOMPASSAM")
        h2._caneta, h2._esc = True, False
        self.play(FadeOut(h), run_time=0.3)
        self.remove(h)
        self.play(caneta(h2), run_time=caneta(h2.copy()).tot)          # v3: sem a nota de bastidor (a voz diz)
        self._reg_pena(h2)
        self.ate_t(t_op)
        print(f"[pendulo] H1 oposição: θ10 = {a.deg():.3f}°, θ70 = {b.deg():.3f}° em τ = {tau():.4f} s")
        self.marca("01_H1_10x70")
        # corte: aço × madeira, mesmo fio, mesmo ângulo pequeno
        self.gat("agora outro teste")
        self.tira(a.f3d, b.f3d)
        self.corta(q)
        c, d, la, lm, h3 = par_aco_madeira(self)
        for p in (c, d):
            self.ap(p.f3d)
            self.add(p.vert, p.aro)
        self.add(la, lm)
        self.gb("um com uma bola de aço e o outro com uma bola de madeira")
        tau2 = TempoSim(self)
        ig = Integ(8.0, W_H, tmax=40)
        c.solta(8.0, W_H, integ=ig, tau=tau2)
        d.solta(8.0, W_H, integ=ig, tau=tau2)
        self.pena(h3)
        self.ate_max(c, self.alvo / FPS - 1.2)
        self.marca("02_H1_aco_madeira")
        self.estado_fim = lambda t: {"tau2": tau2.em(t)}       # o PA começa com este quadro e faz a troca cruzada para o logo

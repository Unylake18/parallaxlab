"""yt_0088 · PA = A1 bem-vindos, título e retomada (alvos 02–03) · R1 o que vem pronto (alvo 04)."""
from a88 import *  # noqa: F401,F403
from a88 import _casa, _base_y  # noqa: F401


def Lc(pares, y, x=COLX):
    return poe(linha(pares, size=CS), y, x)


class PA(C88P):
    CANTO = False
    ANTES_PH = TIT["H1"]

    def corpo(self):
        self.a1()
        self.r1()

    # ═══════════════════ A1 (alvos 02–03) ═══════════════════
    def a1(self):
        self.an("A1")
        lg = self.logo(5.2)
        lg.move_to(P3(0.0, 1.3 + lg.height / 2))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 20, WH).move_to(P3(0.0, 0.55)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeOut(self.wm), FadeIn(lg), cb, run_time=max(1.4, cb.tot))
        self._reg_pena(bv)
        self.remove(self.wm)
        # A.1 · EP, título e NESTE VÍDEO
        self.b()
        ep = pend_txt(ta("FÍSICA II · EP. 16", 18, TURQ).move_to(P3(0.0, -0.35)))
        t1 = pend_txt(ta("ENERGIA, POTÊNCIA E INTENSIDADE DE UMA ONDA", 36, WH).move_to(P3(0.0, -1.05)))
        nv = pend_txt(ta("NESTE VÍDEO: DE ONDE VEM A ENERGIA QUE A ONDA CARREGA, E QUANTA ELA CARREGA", 16, GEO).move_to(P3(0.0, -1.8)))
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.3), run_time=1.6)
        self._reg_pena(ep)
        self._reg_pena(t1)
        self.pena(nv, ritmo=0.3)
        self.degrau("A.1", "título · neste vídeo: de onde vem a energia que a onda carrega")
        self.ate_t(self.t + 0.6)
        self.marca("02_A1_titulo")
        self.ate_t(self.t + 0.3)
        self.play(*[FadeOut(m) for m in (lg, bv, ep, t1, nv)], run_time=0.45)
        self.remove(lg, bv, ep, t1, nv)
        self.wm.set_opacity(0.45)
        self.add(self.h1)
        self.play(FadeIn(self.wm), caneta(pend_txt(self.h1), ritmo=0.18), run_time=0.5)
        # retomada: a corda da bancada em regime; uma conta com anel só sobe e desce
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = Corda(self, y_reg, rel, m0=0.0, m1=4.0, xa=-6.0, sx=3.0, yc=-1.6, sy=15.0, passo=1 / 6, r=0.10, mao=True, nome="A1")
        lgc = leg(LEG5.split(" · BARRAS")[0], -7.0, -3.2)
        self.add(cd)
        self.titulo(TIT["A1"], rt=1.4, extra=(*nasce_corda(cd),))
        self.rotulos(lgc, ritmo=0.35)
        an = cd.anel(1.0, ANG)
        xs1 = float(cd.X(1.0)) - 0.34
        sa = VGroup(SetaF((xs1, cd.yc + 0.2), (xs1, cd.yc + 0.9), ANG, w=1.8, ponta=0.13, larg=0.11),
                    SetaF((xs1, cd.yc - 0.2), (xs1, cd.yc - 0.9), ANG, w=1.8, ponta=0.13, larg=0.11))
        sv = seta_v(-3.25, 2.75, 1.25)
        rv = rot_m([v_], -1.75, 2.62, size=24)
        # A.2 · y(x,t) = A cos(kx − ωt)
        self.b()
        self.play(Create(an), Create(sa), Create(sv), run_time=0.6)
        self.rotulos(rv, ritmo=0.4)
        L1 = Lc([y_, "(x,t)=", A_, r"\cos"] + arg(), LIN[0])
        self.escs(L1, rmax=1.6)
        self.degrau("A.2", "y(x,t) = A cos(kx − ωt)")
        # A.3 · F_T, μ, v
        self.b()
        L2 = Lc([FT_, r"=2{,}0\,\mathrm{N}\ \cdot\ ", mu_, r"=2{,}0\,\mathrm{kg/m}"], LIN[1])
        L3 = Lc([v_, r"=1{,}0\,\mathrm{m/s}"], LIN[2])
        self.escs(L2, L3, rmax=1.6)
        self.degrau("A.3", "F_T = 2,0 N · μ = 2,0 kg/m · v = 1,0 m/s")
        # A.4 · f, A, λ
        self.b()
        L4 = Lc([("f", VEL), r"=0{,}50\,\mathrm{Hz}\ \cdot\ ", A_, r"=5{,}0\,\mathrm{cm}\ \cdot\ ", la_, r"=2{,}0\,\mathrm{m}"], LIN[3])
        self.escs(L4, rmax=1.8)
        self.degrau("A.4", "f = 0,50 Hz · A = 5,0 cm · λ = 2,0 m")
        self.ate_t(self.alvo / FPS - 0.9)
        self.marca("03_A1_retomada")
        self.fecha_ancora(keep=())

    # ═══════════════════ R1 · O QUE VEM PRONTO (alvo 04) ═══════════════════
    def r1(self):
        self.an("R1")
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = Corda(self, y_reg, rel, m0=0.0, m1=4.0, xa=-6.0, sx=3.0, yc=-1.3, sy=15.0, passo=1 / 6, r=0.10, mao=True, nome="R1")
        self.add(cd)
        lg = leg(LEG5.split(" · BARRAS")[0], -7.0, -2.55)
        card = card88_grande()
        box, tit, l1, l2 = card[0], card[1], card[2], card[3]
        # R.1 · cartão ENSINO MÉDIO (1ª menção)
        self.b()
        self.titulo_e(TIT["R1"], tit, l1, l2, ritmo=0.55, extra=(DrawBorderThenFill(box), *nasce_corda(cd)))
        self.rotulos(lg, ritmo=0.35)
        self.ponte_log("cartão ENSINO MÉDIO (1ª menção)")
        self.degrau("R.1", "onda transporta energia, não matéria")
        # R.2 · quanta? por onde? em que ritmo?
        self.b()
        q = ta("QUANTA? POR ONDE? EM QUE RITMO?", 19, GEO).move_to(P3(3.5, -2.95))
        q._coluna = False
        self.escs(q, rmax=1.4, reserva=2.6)
        self.degrau("R.2", "quanta? por onde? em que ritmo?")
        self.ate_t(self.alvo / FPS - 2.4)
        self.marca("04_R1_cartao")
        mini = card88_mini()
        for m in mini.get_family():
            if hasattr(m, "_tex") or hasattr(m, "_txt"):
                ja_escrita(m)
        grande = VGroup(box, tit, l1, l2)
        self.play(FadeOut(q), ReplacementTransform(grande, mini), run_time=1.0)
        self.remove(q)
        self.fecha_ancora(keep=(), antes=0.5)

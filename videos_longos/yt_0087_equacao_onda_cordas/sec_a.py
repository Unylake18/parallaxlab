"""yt_0087 · PA = A1 bem-vindos, título e retomada (alvos 02–03) · R1 as duas fórmulas prontas (alvo 04)."""
from p87 import *  # noqa: F401,F403
from p87 import _casa, _base_y  # noqa: F401

LEG10 = "VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×"
PER = 6.4


def Lc(pares, y, x=COLX):
    return poe(linha(pares), y, x)


def c_a(t):
    return -1.2 + (t % PER)


def y_a(xs, t):
    c = c_a(t)
    xs = np.asarray(xs, float)
    return lomb(xs - c) + lomb(xs - (c - PER)) + lomb(xs - (c + PER))


class PA(C87P):
    CANTO = False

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
        ep = pend_txt(ta("FÍSICA II · EP. 15", 18, TURQ).move_to(P3(0.0, -0.35)))
        t1 = pend_txt(ta("EQUAÇÃO DE ONDA EM CORDAS", 40, WH).move_to(P3(0.0, -1.05)))
        nv = pend_txt(ta("NESTE VÍDEO: DA FORÇA NUM PEDAÇO DE CORDA À EQUAÇÃO DE ONDA", 17, GEO).move_to(P3(0.0, -1.8)))
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.3), run_time=1.4)
        self._reg_pena(ep)
        self._reg_pena(t1)
        self.pena(nv, ritmo=0.35)
        self.degrau("A.1", "título · neste vídeo: da força num pedaço de corda à equação de onda")
        T_a2 = self.tq(1)
        self.ate_t(min(self.t + 1.8, T_a2 - 7.0))
        self.marca("02_A1_titulo")
        self.ate_t(min(self.t + 1.2, T_a2 - 5.6))
        self.play(*[FadeOut(m) for m in (lg, bv, ep, t1, nv)], run_time=0.45)
        self.remove(lg, bv, ep, t1, nv)
        self.wm.set_opacity(0.45)
        self.add(self.h1)
        self.play(FadeIn(self.wm), caneta(pend_txt(self.h1), ritmo=0.18), run_time=0.8)
        # retomada: o pulso suave anda; a conta em 1,0 m só sobe e desce; o pico anda com v
        rel = Relogio(self, t=0.0).liga(de=0.0)
        cd = Corda(self, y_a, rel, yc=0.0, sy=20.0, mao=False, nome="A1")
        lgc = leg(LEG10, -7.0, -2.6)
        self.add(cd)
        self.titulo(TITULOS["A1"], rt=1.4, extra=(*nasce_corda(cd),))
        self.rotulos(lgc, ritmo=0.35)
        an = cd.anel(1.0, ANG)
        xs1 = float(cd.X(1.0)) + 0.32
        sa = VGroup(SetaF((xs1, -0.6), (xs1, 0.25), ANG, w=1.8, ponta=0.13, larg=0.11),
                    SetaF((xs1, 0.75), (xs1, 0.2), ANG, w=1.8, ponta=0.13, larg=0.11))

        def pk():
            c = c_a(rel())
            return None if not (0.15 <= c <= 3.4) else c
        dv = Dot(radius=0.07, color=VEL)
        dv.add_updater(lambda m: m.move_to(P3(float(cd.X(pk() or 0.0)), 1.0)).set_opacity(0.0 if pk() is None else 1.0))
        sv = SetaViva(lambda: None if pk() is None else ((float(cd.X(pk())) + 0.5, 1.3), (float(cd.X(pk())) + 1.4, 1.3)), VEL,
                      w=2.2, ponta=0.16, larg=0.13)
        dv.update()
        # A.2 · y(x,t) = f(x − vt)
        self.b()
        self.play(Create(an), Create(sa), GrowFromCenter(dv), run_time=0.6)
        self.add(sv)
        L1 = Lc([y_, "(x,t)=", f_, "(x-", v_, "t)"], LIN[0])
        self.escs(L1, rmax=1.6)
        self.degrau("A.2", "y(x,t) = f(x − vt)")
        # A.3 · os números da bancada
        self.b()
        L2 = Lc([FT_, r"=2{,}0\ \mathrm{N}\ \cdot\ ", mu_, r"=2{,}0\ \mathrm{kg/m}"], LIN[1])
        L3 = Lc([v_, r"=1{,}0\ \mathrm{m/s}"], LIN[2])
        self.escs(L2, L3, rmax=1.6)
        self.degrau("A.3", "F_T = 2,0 N · μ = 2,0 kg/m · v = 1,0 m/s")
        # marca com o pico perto de 2,2 m (alvo 03)
        T_end = self.alvo / FPS - 0.9
        cands = [T_end - ((rel() + (T_end - self.t)) - (2.2 + 1.2) - k * PER) for k in range(-3, 40)]
        cands = [c for c in cands if self.t < c <= T_end]
        if cands:
            self.ate_t(max(cands))
        self.marca("03_A1_retomada")
        self.fecha_ancora(keep=())

    # ═══════════════════ R1 · AS DUAS FÓRMULAS PRONTAS (alvo 04) ═══════════════════
    def r1(self):
        self.an("R1")
        rel = Relogio(self, t=-0.5).liga(de=-0.5)       # o PB1 continua este relógio: t = −0,5 + duração do R1
        cd = Corda(self, lambda xs, t: seno_mao(xs, t), rel, mao=False, nome="R1")
        self.add(cd)
        card, _ = card_grande()
        box, tit, l1, l2 = card[0], card[1], card[2], card[3]
        # R.1 · cartão + v = λ f (1ª frase da âncora: o título vem junto)
        self.b()
        self.titulo_e(TITULOS["R1"], tit, l1, ritmo=0.6, extra=(DrawBorderThenFill(box), *nasce_corda(cd)))
        self.ponte_log("cartão ENSINO MÉDIO (1ª menção)")
        self.degrau("R.1", "v = λ f")
        # R.2
        self.b()
        self.escs(l2, rmax=1.4)
        self.degrau("R.2", "v = √(F_T/μ)")
        # R.3 · de onde elas vêm?
        self.b()
        q = ta("DE ONDE ELAS VÊM?", 20, GEO).move_to(P3(3.5, -1.0))
        q._coluna = False
        self.escs(q, rmax=1.2, reserva=3.0)
        self.degrau("R.3", "de onde elas vêm?")
        self.ate_t(self.alvo / FPS - 2.6)
        self.marca("04_R1_formulas_prontas")
        mini, _ = card_mini()
        for m in mini.get_family():
            if hasattr(m, "_tex") or hasattr(m, "_txt"):
                ja_escrita(m)
        grande = VGroup(box, tit, l1, l2, card[4])
        self.play(FadeOut(q), ReplacementTransform(grande, mini), run_time=1.0)
        self.remove(q)
        self.mini = mini
        self.fecha_ancora(keep=(mini, cd), antes=0.5)
        self.rel_r1 = rel

    def fim(self):
        super().fim()
        (AQUI / "qa_ped").mkdir(exist_ok=True)
        (AQUI / "qa_ped" / "PA_rel_fim.json").write_text(json.dumps({"rel": self.rel_r1(), "tc": self.tc()}), encoding="utf-8")
        print(f"[rel-fim] PA relógio da corda do R1 = {self.rel_r1():.4f} s")

"""yt_0085 · PH = H1 · por que o CO₂ segura o infravermelho e o N₂ não? (alvo 01)."""
from x85 import *  # noqa: F401,F403
from sec_e4 import letra, onda_ir

WV = 2 * math.pi * 0.9           # câmera lenta (~1 Hz visual)
V_IR = 1.2                       # frente da onda (u/s)


class PH(Base):
    CANTO = False

    def corpo(self):
        self.an("H1")
        rel = Rel(self).liga()
        ro = Rel(self)
        cres = ValueTracker(0.0)         # o CO₂ passa para o modo assimétrico (ressonância)

        def n2():
            s_ = 0.06 * math.cos(1.25 * WV * rel.tau())
            return [[-5.0 - s_, 0.3, 0.3], [-4.0 + s_, 0.3, 0.3]]

        def o2():
            s_ = 0.06 * math.cos(1.1 * WV * rel.tau())
            return [[-0.5 - s_, 0.3, 0.3], [0.5 + s_, 0.3, 0.3]]

        def co2():
            t = rel.tau()
            k_ = cres.get_value()
            s_ = 0.06 * (1 - k_) * math.cos(WV * t)
            z = 0.11 * k_ * math.cos(CO2_R * WV * t)
            return [[3.1 - s_ - z, 0.3, 0.3], [4.5 + 8 / 3 * z, 0.3, 0.24], [5.9 + s_ - z, 0.3, 0.3]]
        aps = [Ap(self, lambda: [o_mol(n2(), [[0, 1]], esp=6, rm=0.08, fio=0.015, idx="N2")]),
               Ap(self, lambda: [o_mol(o2(), [[0, 1]], esp=6, rm=0.08, fio=0.015, idx="O2")]),
               Ap(self, lambda: [o_mol(co2(), [[0, 1], [1, 2]], esp=7, rm=0.08, fio=0.015, idx="CO2")])]
        lts = VGroup(*[letra(s_, (lambda g=g, k=k: (g()[k][0], 0.3)), size=17.0 if s_ != "C" else 15.0)
                       for g, w in ((n2, "NN"), (o2, "OO"), (co2, "OCO")) for k, s_ in enumerate(w)])
        nomes = VGroup(*[ta(s_, 22, WH).move_to(P3(x, -0.5)) for s_, x in (("N₂", -4.5), ("O₂", 0.0), ("CO₂", 4.5))])
        sel = VGroup(selo_esc("AMPLITUDE", 6.6, 0.42, ha="left"), selo_esc("AMPLIADA", 6.6, 0.18, ha="left"))
        p_old = Lm(r"‹E COM 4 CONTAS? QUAL É O› «V|\omega_1» ‹DO MODO MAIS GRAVE?›", size=30, tsize=20.5)
        p_old._coluna = False
        p_old.move_to(P3(0, 3.05))
        p_new = ta("POR QUE O CO₂ SEGURA O INFRAVERMELHO E O N₂ NÃO?", 26, WH).move_to(P3(0, 3.05))
        lir = Lm(r"‹L|INFRAVERMELHO› \ «L|\lambda\approx4\,\mu\mathrm{m}»", size=22, tsize=14.6)
        lir._coluna = False
        poe_em(lir, -6.9, -1.15, "left")

        def amp(x):
            # depois do CO₂ (x > 6,2) a onda sai mais baixa
            if cres.get_value() < 0.5:
                return 0.22
            return 0.22 - 0.10 * min(1.0, max(0.0, (x - 5.9) / 0.6))
        onda = onda_ir(lambda: ro.tau() if ro.t0 is not None else 0.0, -7.6, 7.6, -1.6, amp, lam=1.0, v=V_IR)
        setas = VGroup(seta((4.75, 0.85), (5.25, 0.85), X, w=2.8, ponta=0.15, larg=0.12), seta((3.1, 0.85), (2.75, 0.85), X, w=2.8, ponta=0.15, larg=0.12),
                       seta((5.9, 0.85), (5.55, 0.85), X, w=2.8, ponta=0.15, larg=0.12))
        self.add(lts)
        for t_ in lts:
            t_.set_opacity(0)
        # a linha que ficou no fim do módulo (2 s) e vira a pergunta deste vídeo
        self.play(*[a.ver() for a in aps], lts.animate.set_opacity(1), *E(p_old, ritmo=0.3), run_time=1.2)
        self.play(*E(nomes, sel, ritmo=0.4), run_time=0.8)
        self.play(TransformMatchingShapes(p_old, p_new), run_time=1.0)
        self.remove(p_old)
        self.add(p_new)
        ja_escrita(p_new)
        # H.p1 + H.1: o infravermelho entra pela esquerda
        self.b()
        ro.liga()
        self.add(onda)
        h1 = ta("TRÊS MOLÉCULAS, UMA LUZ SÓ", 24, WH).move_to(P3(0, -2.6))
        self.play(*E(lir, ritmo=0.4), *E(h1, ritmo=0.5), run_time=1.4)
        # H.p2 + H.2: ao passar sob o CO₂ ele cresce para o modo assimétrico; N₂ e O₂ não mudam
        self.b()
        t_ch = (3.0 + 7.6) / V_IR
        self.ate_t(max(self.t, ro.t0 + t_ch - 0.3) if ro.t0 is not None else self.t)
        h2 = ta("SÓ O CO₂ RESPONDE", 24, WH).move_to(P3(0, -2.6))
        self.play(cres.animate.set_value(1.0), FadeOut(h1), *E(setas, ritmo=0.5), run_time=1.6, rate_func=smooth)
        self.remove(h1)
        self.pena(pend_txt(h2), ritmo=0.6)
        self.ate_t(self.tb() - 0.6)
        self.marca("01_H1_pergunta")
        # H.3: a pergunta do topo desce e vira a linha da resposta que vem no fim
        self.b()
        self.play(FadeOut(h2), run_time=0.4)
        self.remove(h2)
        alvo = ta("POR QUE O CO₂ SEGURA O INFRAVERMELHO E O N₂ NÃO?", 26, WH).move_to(P3(0, -2.6))
        self.voa(p_new, alvo, rt=0.9, arco=0.0, nota="pergunta do topo")
        self.remove(p_new)
        self.ate_t(self.alvo / FPS - 0.5)
        self.encerra(rt=0.4)

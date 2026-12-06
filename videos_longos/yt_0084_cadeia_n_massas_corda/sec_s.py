"""yt_0084 · PS = S1 síntese · S2 CTA e prévia: o pulso que anda pela corda de 47 contas (alvos 24–25)."""
from p84 import *  # noqa: F401,F403
from p84 import _nglifos  # noqa: F401


class PS(C84):
    ANTES = TITULOS["B4-4"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 · SÍNTESE (alvo 24) ═══════════════════
    def s1(self):
        self.an("S1")
        XS = -4.6
        ox, oy = -6.2, 2.4
        pl = VGroup(seg((ox - 0.42, oy), (ox + 0.42, oy), DIM, 1.4), seg((ox, oy - 0.42), (ox, oy + 0.42), DIM, 1.4),
                    seg((ox - 0.35, oy - 0.35), (ox + 0.35, oy + 0.35), X, 2.4), seg((ox - 0.35, oy + 0.35), (ox + 0.35, oy - 0.35), X, 2.4))
        t0 = self.tc()
        P = Dot(radius=0.06, color=X)
        P.add_updater(lambda m: m.move_to(P3(ox + 0.3 * math.cos(8.0 * (self.tc() - t0)), oy - 0.3 * math.cos(8.0 * (self.tc() - t0)))))
        P.update()
        self.titulo(TITULOS["S1"], rt=0.6, extra=tuple(E(pl, ritmo=0.3)))
        self.add(P)
        # Gatilho 0 (S.1): a 1ª linha nasce junto com o título (≤ 1 s)
        self.b()
        self.esc(Lc_s(["@MODO NORMAL = AUTOVETOR:", KK, vv, "=", w2_, MM, vv], 2.4, XS))
        self.degrau("S.1", "modo normal = autovetor: K v = ω² M v")
        # Gatilho 1 (S.2): 3 contas com o seno
        self.b()
        c3 = self.mini(3, 4.0, 0.75, 0.07)
        self.esc(Lc_s(["@N CONTAS: SENOS AMOSTRADOS,", (r"\omega_n", VEL), "=2", w0_, r"\,\mathrm{sen}(n\pi/2(N+1))"], 0.75, XS))
        self.degrau("S.2", "N contas: senos amostrados, ω_n = 2ω₀ sen(nπ/2(N + 1))")
        # Gatilho 2 (S.3): 20 contas com o seno; a frase final
        self.b()
        c20 = self.mini(20, 21.0, -0.9, 0.05)
        self.esc(Lc_s(["@QUANDO", (r"\lambda", LIMA), r"\gg", a_, "@:", ("f_n", VEL), r"=n\,", ("v", VEL), r"/\,2", L_], -0.9, XS), reserva=2.0)
        fr = tx("QUANTAS CONTAS FAZEM UMA CORDA? TANTAS QUE A ONDULAÇÃO NÃO ENXERGA O ESPAÇO ENTRE ELAS", 0.0, -2.5, size=19, cor=GEO, minimo=19.0)
        fr._coluna = False
        self.esc(fr, reserva=2.0)
        self.degrau("S.3", "quando λ ≫ a: f_n = n v/2L")
        self.fim_ancora("24_S1_sintese")

    def mini(self, N, w0, y, r):
        f = Fonte(self, N)
        f.roda(cad_modo(N, 1, w0, tmax=40.0, nome=f"S1 mini N={N} modo 1"))
        cd = Corda(self, N, f, x0=-6.9, x1=-5.3, yf=y, esc=0.3 / 4.0, r=r, hsup=0.3, legenda=False, wfio=1.2, nome=f"S1 mini N={N}")
        cd.al.set_value(0.0)
        cd.atualiza()
        self.add(cd)
        sn = SenoCorda(cd, 1, X, w=1.8)
        self.add(sn)
        self.play(cd.al.animate.set_value(1.0), run_time=0.4)
        self.play(sn.s.animate(rate_func=linear).set_value(1.0), run_time=0.8)
        return cd

    # ═══════════════════ S2 · CTA E PRÉVIA (alvo 25) ═══════════════════
    def s2(self):
        self.an("S2")
        sai_ = [m for m in (self.h1, self.h2) if m is not None and m in self.mobjects]
        self.remove(*sai_)
        self.h2 = None
        # corda de 47 contas larga (x de −6,5 a 6,5, fio em y = 0,9) JÁ no 1º quadro, com o pulso solto perto da ponta (EDO, RK4)
        N = 47
        j = np.arange(1, N + 1)
        y0 = 4.0 * np.exp(-((j - 8) / 2.5) ** 2)
        f = Fonte(self, N)
        f.roda(Cadeia(N, N + 1.0, y0, tmax=40.0, nome="S2 pulso gaussiano na conta 8 (2,5 contas, 4 cm), solto do repouso"))
        cd = Corda(self, N, f, x0=-6.5, x1=6.5, yf=0.9, legenda=False, r=0.07, nome="S2 corda N=47")
        self.add(cd)
        leg = txt("ALTURA AMPLIADA 3×", 12.0, GEO, op=0.85, up=False).move_to(P3(0.0, 0.9 + 1.05))
        leg._mini_cartao = True
        leg._coluna = False
        # Gatilho 0 (S2.1): cartão PRÓXIMO VÍDEO + desafio (a pergunta nasce em ≤ 1,5 s)
        self.b()
        nv = tx("PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO", 0.0, 3.05, size=20, cor=TURQ)
        q1 = tx("E COM 4 CONTAS?", 0.0, -0.75, size=30, cor=WH)
        q2 = linha(["@QUAL É O", (r"\omega_1", VEL), "@DO MODO MAIS GRAVE?"], size=40, tsize=28 * 0.84)
        poe_em(q2, 0.0, -1.78, "center")
        q3 = tx("RESPONDA NOS COMENTÁRIOS", 0.0, -2.9, size=22, cor=TURQ)
        for t_ in (nv, q1, q2, q3):
            t_._coluna = False
        self.pena(nv, leg, q1, ritmo=0.4)
        self.pena(q2, ritmo=0.45)
        self.pena(q3, ritmo=0.45)
        print(f"[cta] {self.lote} {self.t:.2f} cartão PRÓXIMO VÍDEO + desafio (resposta não mostrada)")
        self.degrau("S2.p", "pulso solto perto da ponta desde o 1º quadro: anda pelo fio (EDO, N = 47)")
        self.ate_t(self.t + 1.2)
        self.marca("25_S2_cta")
        self.ate_t(self.alvo / FPS - 0.5)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], FadeOut(self.wm), run_time=0.45)
        self.remove(*sai_, self.wm)


def Lc_s(pares, y, x):
    return poe(linha(pares), y, x)

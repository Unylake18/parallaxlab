"""yt_0079 · PH = H1 gancho: o motor sacode a ponta da mola em três ritmos (devagar, rápido, no ritmo) (alvos 01–02)."""
from k79 import *  # noqa: F401,F403


class PH(Base):
    CANTO = False

    def corpo(self):
        self.an("H1")
        piso = 1.0
        ig_d = integ_estac(W_DEVAGAR, tmax=40.0, nome="H1 devagar (estacionário)")
        ig_r = integ_estac(W_RAPIDO, tmax=30.0, nome="H1 rápido (estacionário)")
        ig_0 = integ(W0, tmax=40.0, nome="H1 no ritmo (do repouso)")
        bc, ap, rots = bancada_viva(self, piso, ig_d, amort_op=0.30, nome="H1 bancada", rotulos=False)
        perg = tx("E SE ALGUÉM EMPURRAR?", 0.0, 3.4, size=26, cor=WH)
        self.add(rots)
        self.play(ap.ver(), *E(rots, ritmo=0.4), caneta(pend_txt(perg), ritmo=0.35), run_time=1.2)
        self._reg_pena(perg)

        # mostrador do motor (violeta, canto direito)
        MX, MY, RD = 4.6, 1.75, 0.62
        dial, ptr, rdial = mostrador(MX, MY, "DEVAGAR", r=RD)
        rdial = tx("DEVAGAR", MX, 2.75, size=24, cor=VEL)
        st = {"f": 0.15, "nome": "DEVAGAR"}
        ptr.add_updater(lambda m: ponteiro_dial(m, MX, MY, st["f"], r=RD))
        self.play(*E(dial[0], ritmo=0.4), Create(ptr), caneta(pend_txt(rdial), ritmo=0.4), run_time=0.8)
        self._reg_pena(rdial)

        # régua de amplitude em cima do bloco (y = 2,15): do equilíbrio até o maior |x| desde a troca de ritmo
        mx = {"v": 0.0}

        def up_mx(m):
            mx["v"] = max(mx["v"], abs(bc.xm()))
        umx = Mobject()
        umx.add_updater(up_mx)
        self.add(umx)
        YR = 2.55
        regua = VGroup(seg((EQ_B, YR - 0.1), (EQ_B, YR + 0.1), X, 2.0), seg((EQ_B, YR), (EQ_B + 0.01, YR), X, 2.4), seg((EQ_B, YR - 0.1), (EQ_B, YR + 0.1), X, 2.0),
                       seg((EQ_B, YR - 0.07), (EQ_B, YR + 0.07), X, 1.6))

        def up_regua(g):
            L_ = max(0.01, mx["v"] / U_M)
            g[0].put_start_and_end_on(P3(EQ_B - L_, YR - 0.1), P3(EQ_B - L_, YR + 0.1))
            g[1].put_start_and_end_on(P3(EQ_B - L_, YR), P3(EQ_B + L_, YR))
            g[2].put_start_and_end_on(P3(EQ_B + L_, YR - 0.1), P3(EQ_B + L_, YR + 0.1))
        regua.add_updater(up_regua)
        rreg = tx("± 0,0 cm", EQ_B, 2.9, size=18, cor=X)
        ult = [""]

        def up_rr(m):
            s_ = "± " + f"{mx['v'] * 100:.1f}".replace(".", ",") + " cm"
            if s_ != ult[0]:
                ult[0] = s_
                m.become(tx(s_, EQ_B, 2.9, size=18, cor=X))
        rreg.add_updater(up_rr)

        # painel duplo: mão (azul) e bloco (laranja) numa janela que rola (1 u = 0,5 s; 1 u = 16 cm; últimos 4,8 s)
        PX, PY = -7.0, -2.0
        pj = painel_eixos(PX, PY, 13.6, 1.0, hneg=1.0, rot_x="t", roty=None)
        jm = curva_janela(lambda t: D * math.cos(bc.w * t) * 100 / 16.0, bc.tau, PX, PY, 13.6, 3.0, 1.0, FC, w=2.4)
        jb = curva_janela(lambda t: bc.ig.x(t) * 100 / 16.0, bc.tau, PX, PY, 13.6, 3.0, 1.0, X, w=3.4)
        lm = tx("MÃO", -4.2, -0.55, size=17, cor=FC, ha="left")
        lb = tx("BLOCO", -5.9, -0.55, size=17, cor=X, ha="left")

        def tira_frase(old, novo):
            self.play(FadeOut(old, rate_func=lambda a: min(1.0, 3 * a)), caneta(pend_txt(novo), atraso=0.15, ritmo=0.4),
                      run_time=caneta(novo.copy(), ritmo=0.4).tot + 0.15)
            self.remove(old)
            self._reg_pena(novo)

        def troca_ritmo(ig, nome, f):
            bc.troca(ig)
            mx["v"] = 0.0
            st["f"], st["nome"] = f, nome
            nr = tx(nome, MX, 2.75, size=24, cor=VEL)
            return nr

        # Gatilho 0 (H.p1): "Olha o traço da mão" — abre o painel com os dois traços
        self.b()
        self.play(FadeOut(perg), run_time=0.4)
        self.remove(perg)
        bc.tau.segs = [(self.tc(), 0.0, 1.0, math.inf)]
        self.add(pj, jb, jm, regua, rreg)
        self.play(*E(pj, ritmo=0.35), *E(lm, lb, ritmo=0.4), Create(regua), run_time=0.9)

        # Gatilho 1 (H.1): DEVAGAR: O BLOCO COPIA A MÃO
        self.b()
        h1 = tx("O BLOCO COPIA A MÃO", MX, 0.6, size=26, cor=WH)
        self.pena(h1, ritmo=0.4)

        # Gatilho 2 (H.2): RÁPIDO — começa já no estacionário
        self.b()
        nr = troca_ritmo(ig_r, "RÁPIDO", 0.92)
        self.play(FadeOut(rdial), caneta(pend_txt(nr), ritmo=0.4), run_time=0.6)
        self.remove(rdial)
        rdial = nr
        h2 = tx("QUASE PARADO, AO CONTRÁRIO", MX, 0.6, size=26, cor=WH)
        tira_frase(h1, h2)
        self.ate_t(self.tb(3) - 1.0)
        self.marca("02_H1_rapido")

        # Gatilho 3 (H.p2): "E agora o ritmo certo" — NO RITMO, do repouso
        self.b()
        nr = troca_ritmo(ig_0, "NO RITMO", 0.5)
        self.play(FadeOut(rdial), FadeOut(h2), caneta(pend_txt(nr), ritmo=0.4), run_time=0.6)
        self.remove(rdial, h2)
        rdial = nr

        # Gatilho 4 (H.3): NO RITMO: SETE VEZES O CURSO DA MÃO
        self.b()
        h3 = tx("SETE VEZES O CURSO DA MÃO", MX, 0.6, size=26, cor=WH)
        self.pena(h3, ritmo=0.4)

        # a pergunta (fim da fala): POR QUE SÓ UM RITMO FAZ O BLOCO ENLOUQUECER?
        self.gat("Por que só um ritmo faz o bloco enlouquecer")
        q = tx("POR QUE SÓ UM RITMO FAZ O BLOCO ENLOUQUECER?", 0.0, 3.4, size=26, cor=WH)
        self.pena(q, ritmo=0.35)
        self.ate_t(self.alvo / FPS - 0.6)
        self.marca("01_H1_no_ritmo")
        print(f"[din] H1 no ritmo: maior |x| = {mx['v'] * 100:.2f} cm em τ = {bc.tau():.2f} s")
        self.encerra(rt=0.4)

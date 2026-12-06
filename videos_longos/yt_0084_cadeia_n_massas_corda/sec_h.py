"""yt_0084 · PH = H1 quantas contas fazem uma corda? (alvos 01–02). Fio fixo (L = 1,0 m, F_T = 2,0 N, μ = 2,0 kg/m):
a corda troca N = 1 → 2 → 3 → 7 → 15 → 47 no modo 1 (EDO da cadeia, ω₀ = N + 1) e o mostrador marca T₁."""
from p84 import *  # noqa: F401,F403

X0H, X1H, YH = -6.5, 2.5, 1.0
TS = {1: ("2{,}22", 2.221), 2: ("2{,}09", 2.094), 3: ("2{,}05", 2.052), 7: ("2{,}01", 2.013), 15: ("2{,}00", 2.003), 47: ("2{,}000", 2.000)}
AMP_H = 5.0         # cm reais (0,9 u com a altura ampliada 3×)


def topo_txt(s):
    t = ta(s, 24, WH)
    t.move_to(P3(0, 3.05))
    t._coluna = False
    return t


class PH(C84):
    CANTO = False

    def corpo(self):
        self.h1c()

    def corda_h(self, N, sup):
        f = Fonte(self, N)
        f.roda(cad_modo(N, 1, N + 1.0, amp=AMP_H, tmax=70.0, nome=f"H1 fio fixo N={N} modo 1"))
        return Corda(self, N, f, x0=X0H, x1=X1H, yf=YH, legenda=False, sup=sup, nome=f"H1 corda N={N}")

    def mostr(self, N):
        n_ = ta(f"N = {N}", 30, WH).move_to(P3(4.8, 1.6))
        t_ = Fm([("T_1", VEL), (r"=" + TS[N][0] + r"\ \mathrm{s}", VEL)], size=40, caneta=False)
        t_.move_to(P3(4.8, 0.75))
        for m in (n_, t_):
            m._coluna = False
        return VGroup(n_, t_)

    def ponto_hist(self, i, T, comp=False):
        y = (0.3 - (2.25 - T) * 1.2) if comp else (-1.55 - (2.25 - T) * 3)
        return Dot(P3(3.6 + 0.38 * i, y), radius=0.065 if comp else 0.07, color=VEL)

    def h1c(self):
        self.an("H1")
        tp = topo_txt("E SE FOSSEM TRÊS MASSAS? E CEM?")
        cd = self.corda_h(1, True)
        self.add(cd)
        leg = txt("ALTURA AMPLIADA 3×", 12.0, GEO, op=0.85, up=False).move_to(P3((X0H + X1H) / 2, YH + 1.05))
        leg._mini_cartao = True
        leg._coluna = False
        most = self.mostr(1)
        # a corda já balança no 1º quadro; o título e o mostrador nascem juntos (≤ 1 s)
        self.pena(tp, leg, *most, ritmo=0.3)
        hl = DashedLine(P3(3.4, -2.3), P3(6.0, -2.3), dash_length=0.08, stroke_width=1.6, color=VEL).set_stroke(opacity=0.6)
        h2s = ta("2 s", 13, VEL, bold=False, minimo=17.0).move_to(P3(6.32, -2.3))
        h2s._coluna = False
        pts = [self.ponto_hist(0, TS[1][1])]
        self.play(Create(hl), GrowFromCenter(pts[0]), run_time=0.6)
        self.pena(h2s, ritmo=0.35)
        self.palco("H1 corda N=1 + mostrador", self.t, self.t, 0, 0)

        lin = [None]

        def frase(m, rmax=1.6):
            m._coluna = False
            if lin[0] is not None:
                self.play(FadeOut(lin[0]), run_time=0.3)
                self.remove(lin[0])
            lin[0] = m
            self.esc(m, rmax=rmax)

        # Gatilho 0 (H.1)
        self.b()
        frase(tx("MESMO FIO, MESMA TENSÃO, MESMA MASSA POR METRO", 4.3, -0.6, size=17, cor=WH))
        self.degrau("H.1", "mesmo fio, mesma tensão, mesma massa por metro")

        atual = [cd, most]

        def troca(N, i):
            novo = self.corda_h(N, False)
            novo.alc.set_value(0.0)
            novo.dy.set_value(0.8)
            novo.atualiza()
            self.add(novo)
            velho, mv = atual
            nm = self.mostr(N)
            for m in nm:
                pend_txt(m)
            p = self.ponto_hist(i, TS[N][1])
            self.play(velho.alc.animate.set_value(0.0), velho.dy.animate.set_value(0.8), novo.alc.animate.set_value(1.0),
                      novo.dy.animate.set_value(0.0), *[FadeOut(m) for m in mv], run_time=0.5)
            self.remove(*mv)
            if velho is not cd:
                self.remove(velho)
            self.pena(*nm, ritmo=0.22)
            self.play(GrowFromCenter(p), run_time=0.3)
            pts.append(p)
            atual[0], atual[1] = novo, nm
            print(f"[troca] {self.lote} {self._aid} {self.t:.2f} N={N} T1={TS[N][1]} s (ω0 = {N + 1})")

        # Gatilho 1 (H.p1): duas, três, sete contas
        self.b()
        troca(2, 1)
        self.ate_t(self.tb() - 6.6)
        troca(3, 2)
        self.ate_t(self.tb() - 6.4)
        troca(7, 3)
        faixas = []
        for k_i, (N, ttl, lbl) in enumerate(((3, "3 CONTAS", r"2{,}05:1{,}11:0{,}85"), (47, "47 CONTAS", r"2{,}00:1{,}00:0{,}668"))):
            x0 = -6.6 + k_i * 4.9
            tt = tx(ttl, x0 + 1.9, -1.25, size=17, cor=GEO)
            cs, rs = [], []
            for r_, n in enumerate((2, 3)):
                f = Fonte(self, N)
                f.roda(cad_modo(N, n, N + 1.0, tmax=40.0, nome=f"H1 faixa N={N} modo {n}"))
                c_ = Corda(self, N, f, x0=x0, x1=x0 + 3.8, yf=-1.85 - 0.9 * r_, esc=0.28 / 4.0, r=0.09 if N < 20 else 0.045,
                           hsup=0.35, legenda=False, wfio=1.5, nome=f"H1 faixa N={N} n={n}")
                c_.al.set_value(0.0)
                c_.atualiza()
                self.add(c_)
                cs.append(c_)
                rr = tx(f"n = {n}", x0 - 0.22, -1.85 - 0.9 * r_, size=15, cor=DIM, ha="right", bold=False, minimo=17.0)
                rs.append(rr)
            raz = Fm([("T_1:T_2:T_3", VEL), ("=" + lbl, VEL)], size=24, caneta=False)
            raz.move_to(P3(x0 + 1.9, -3.38))
            for t_ in (tt, *rs, raz):
                t_._coluna = False
            faixas.append((tt, cs, rs, raz))
        self.play(*[c_.al.animate.set_value(1.0) for _, cs, _, _ in faixas for c_ in cs], run_time=0.7)
        self.pena(*[m for tt, _, rs, raz in faixas for m in (tt, *rs, raz)], ritmo=0.25)
        self.degrau("H.p1", "trocas N = 2, 3, 7 (fio fixo; ω₀ = N + 1)")
        # Gatilho 2 (H.2): o período encosta em 2 s; depois 15 e 47
        self.b()
        frase(tx("MAIS CONTAS: O PERÍODO ENCOSTA EM 2 s", 4.8, -0.6, size=17, cor=WH), rmax=0.7)
        self.ate_t(self.t + 0.6)
        self.marca("01_H1_trocas")
        troca(15, 4)
        self.ate_t(self.tb() - 4.6)
        troca(47, 5)
        self.degrau("H.2", "o período encosta em 2 s (N = 15, 47)")
        # Gatilho 3 (H.p2): o histórico sobe comprimido; as faixas de baixo nascem
        self.b()
        hl2 = DashedLine(P3(3.4, 0.0), P3(6.0, 0.0), dash_length=0.08, stroke_width=1.6, color=VEL).set_stroke(opacity=0.6)
        anims = [Transform(hl, hl2), h2s.animate.move_to(P3(6.32, 0.0))]
        for i, (p, N) in enumerate(zip(pts, (1, 2, 3, 7, 15, 47))):
            q = self.ponto_hist(i, TS[N][1], comp=True)
            anims.append(Transform(p, q))
        self.play(*anims, run_time=0.8)
        self.degrau("H.p2", "o histórico sobe comprimido entre o mostrador e a frase")
        # Gatilho 4 (H.3)
        self.b()
        l3 = linha(["@47 CONTAS: 2 : 1 :", r"\tfrac{2}{3}", "@, COMO NUM VIOLÃO"], tsize=17 * 0.84 * 1.2)
        poe_em(l3, 4.8, -0.6 - 0.07, "center")
        frase(l3)
        self.degrau("H.3", "47 contas: 2 : 1 : 2/3, como num violão")
        # Gatilho 5 (H.4): a linha do topo vira a pergunta
        self.b()
        tq = topo_txt("QUANTAS CONTAS FAZEM UMA CORDA?")
        ja_escrita(tq)
        self.play(TransformMatchingShapes(tp, tq), run_time=1.2)
        self.remove(tp)
        self.add(tq)
        self.degrau("H.4", "QUANTAS CONTAS FAZEM UMA CORDA?")
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("02_H1_escada")
        self.fecha_ancora(antes=0.45)

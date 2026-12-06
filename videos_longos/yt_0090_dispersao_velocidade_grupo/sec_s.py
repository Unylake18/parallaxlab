"""yt_0090 · PS = S1 síntese (cadeia pequena + painel 0,75× + quatro linhas; a pergunta volta com ✓) · S2 CTA e prévia
(alvos 19–20)."""
from p90 import *  # noqa: F401,F403
from p90 import _base_y  # noqa: F401

K0 = KPI / 2


class PS(C90P):
    ANTES = TITULOS["B5-2"]

    def corpo(self):
        self.s1()
        self.s2()

    # ═══════════════════ S1 · SÍNTESE (alvo 19) ═══════════════════
    def s1(self):
        self.an("S1")
        pal = Palco(-7.3, -2.1, 1.5, 3.0, r=0.06, ampl=6.0)
        rel = Relogio(self, t=1.2).liga()
        mot = mot_fila(0.40, 0.40, -0.5, 3.4, n=14)          # um trem sempre à vista dentro dos 3,0 m
        cad = Cadeia(self, pal, mot, rel, nome="S1 cadeia")
        pts = Pontos(self, cad, vphi(0.40), ntrens=14, auto=(0.25, -0.15), r=0.075, dy_c=0.22, dy_a=0.20, nome="S1")
        pn = PainelWK(esc=0.75, marcas=False)
        w0 = float(wc(K0))
        vf0, vg0 = w0 / K0, V * math.cos(K0 * AE / 2)
        arco = pn.arco_pronto(w=2.8)
        reta = pn.reta_lisa()
        sec = Line(pn.P(0, 0), pn.P(K0, w0), stroke_width=2.2, color=ANG).set_z_index(6)
        tan = Line(pn.P(K0 - 7, w0 - 7 * vg0), pn.P(K0 + 7, w0 + 7 * vg0), stroke_width=2.2, color=CIA).set_z_index(6)
        pt = Dot(pn.P(K0, w0), radius=0.065, color=WH).set_z_index(8)
        q = Lcent([("@" + PERGUNTA, WH)], 3.05 - 0.08, size=M_COL, tsize=T_COL * 1.04)
        X0 = -1.5
        Ys = [1.98, 0.88, -0.22, -1.32]          # passo de 132 px (302, 434, 566, 698 px)
        # S.1 · crista: v_φ = ω/k (a cena de síntese nasce com a 1ª linha)
        self.b()
        L1 = poe(linha([("@CRISTA: ", ANG), vf_, "=", om_, "/", k_]), Ys[0], X0)
        self.add(cad, pts)
        self.titulo_e(TITULOS["S1"], q, L1, antes=(cad.nasce(0.5),), extra=tuple(pn.entra(ritmo=0.2)), reserva=3.4)
        self.play(Create(arco), Create(reta), run_time=1.0)
        self.play(Create(sec), run_time=0.6)
        self.play(GrowFromCenter(pt), GrowFromPoint(tan, pn.P(K0, w0)), run_time=0.6)
        ck = check_vec(q.get_right()[0] + 0.30, 3.05 - 0.02, s=0.20, cor=TURQ, w=3.4)
        self.play(Create(ck), run_time=0.5)
        self.degrau("S.1", "crista: v_φ = ω/k")
        # S.2 · grupo (energia, sinal): v_g = dω/dk
        self.b()
        L2 = poe(linha([("@GRUPO (ENERGIA, SINAL): ", CIA), vg_, "=", (r"d\omega", VEL), "/", ("dk", LIMA)]), Ys[1], X0)
        self.escs(L2, rmax=1.6)
        self.degrau("S.2", "grupo (energia, sinal): v_g = dω/dk")
        # S.3 · cadeia: ω = 2ω₀ sen(ka/2) · v_g = v cos(ka/2)
        self.b()
        L3 = poe(linha([("@CADEIA: ", WH), om_, "=2", om0_, (r"\,\mathrm{sen}(", WH), k_, a_, "/2)", r"\ \cdot\ ", vg_, "=", v_,
                        r"\cos(", k_, a_, "/2)"]), Ys[2], X0)
        self.escs(L3, rmax=1.6)
        self.degrau("S.3", "cadeia: ω = 2ω₀ sen(ka/2) · v_g = v cos(ka/2)")
        # S.4 · corda lisa: ω = v k ⇒ v_φ = v_g
        self.b()
        L4 = poe(linha([("@CORDA LISA: ", WH), om_, "=", v_, k_, r"\ \Rightarrow\ ", vf_, "=", vg_]), Ys[3], X0)
        self.escs(L4, rmax=1.6)
        self.degrau("S.4", "corda lisa: ω = v k ⇒ v_φ = v_g")
        self.marca_fim("19_S1_sintese", antes=1.0)
        self.fecha_ancora(keep=())

    # ═══════════════════ S2 · CTA E PRÉVIA (alvo 20) ═══════════════════
    def s2(self):
        self.an("S2")
        rel = Relogio(self, t=4.0).liga()
        mot = mot_fila(0.40, 0.50, -0.5, 6.5, n=6)
        cad = Cadeia(self, LARGO, mot, rel, mao=True, nome="S2 cadeia")
        pv = topo_txt("PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO", 18, y=2.6)
        pv.set_color(TURQ)
        d1 = Lcent([("@DESAFIO: CONTAS A CADA 5,0 cm.", WH)], -1.4 - 0.1, size=34, tsize=21.8)
        d2 = Lcent([("@QUAL ", WH), la_, ("@ FAZ O GRUPO ANDAR COM METADE DE ", WH), v_, ("@?", WH)], -2.25 - 0.1, size=36, tsize=21.8)
        # S2.1 · cartão + desafio
        self.b()
        self.add(cad)
        self.titulo_e(TITULOS["S2"], pv, antes=(cad.nasce(0.5),), ritmo=0.45)
        self.escs(d1, d2, rmax=0.7, reserva=1.0)          # o texto começa a nascer já no gatilho
        self.degrau("S2.1", "próximo vídeo · exercícios do módulo; desafio: contas a cada 5,0 cm, qual λ faz o grupo andar com metade de v?")
        self.marca_fim("20_S2_cta", antes=1.0)

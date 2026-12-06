"""yt_0081 · PA = A1 bem-vindos e o roteiro · H2 a receita (alvos 02–03)."""
from u81 import *  # noqa: F401,F403

ETQ = [["OITO CICLOS", "O RATO", "TRÊS VEZES O ATRITO", "Q = 10", "O TRANCO CRÍTICO"],
       ["A GOTINHA", "O CUBO NO FLUIDO", "ATRITO SECO", "A MÃO QUE SACODE"],
       ["O EMPURRÃO QUE SE APAGA", "QUEM PAGA A CONTA", "OS DIAPASÕES"]]
# palavra da fala em que cada etiqueta acende (12, na ordem do vídeo)
ETQ_FALA = ["oito idas e voltas", "um rato", "atrito triplicado", "fator de qualidade dez", "tranco", "gotinha",
            "um cubo", "o atrito seco", "uma mão", "um empurrão", "a conta", "nos diapasões"]

REC = [r"‹ESCREVA A EQUAÇÃO: QUEM É ›«M|m»,\ «H|b»,\ «K|k»‹ E ›«F|F(t)»‹?›",
       r"‹COMPARE AS TAXAS: ›«H|\gamma»=«H|b»/2«M|m»‹ CONTRA ›«V|\omega_0»\ ‹(OU O ›Q=«M|m»«V|\omega_0»/«H|b»‹)›",
       r"‹LIVRE OU FORÇADO? LIVRE MORRE COMO ›e^{-«H|\gamma» t}‹; FORÇADO = TRANSIENTE + ESTACIONÁRIO›",
       r"‹CONFERE: ENERGIA, UNIDADE, CASO-LIMITE›"]
REC_Y = [1.5, 0.5, -0.5, -1.5]
REC_Y_S1 = [1.5, 0.3, -0.9, -2.1]


def largura(s_):
    """Largura inteira da etiqueta (v2): ⌈0,125·nº de letras + 0,45⌉ u, mínimo 1 u."""
    return max(1, math.ceil(len(s_) * 0.125 + 0.45))


def etiqueta(s_, w=None, cor=GEO, size=14.6, fc=CARD, h=0.5):
    """Etiqueta de largura inteira (bordas em cruzamentos quando posicionada com cantos inteiros)."""
    w = w or largura(s_)
    r = RoundedRectangle(corner_radius=0.1, width=w - 0.16, height=h).set_stroke(cor, 1.6).set_fill(fc, 0.95)
    t = txt(s_, size, WH, up=False)
    t.move_to(r.get_center())
    g = VGroup(r, t)
    g.r, g.t, g.w = r, t, w
    return g


def fileira(nomes, y, **kw):
    """Fileira centrada em y; cantos esquerdos em x inteiro (v2)."""
    es = [etiqueta(n, **kw) for n in nomes]
    xx = math.floor(-sum(e.w for e in es) / 2)
    for e in es:
        e.move_to(P3(xx + e.w / 2, y))
        xx += e.w
    return es


def receita_cartao(s1=False):
    """Cartão da receita (v2): x de −7 a 7, y de −3,2 a 3; equação em (0 ou −1,5; 2,3)."""
    card = RoundedRectangle(corner_radius=0.15, width=14.0, height=6.2).set_stroke(GEO, 1.6).set_fill(PANEL, 0.97).move_to(P3(0, -0.1))
    eq = Lm(r"«M|m»«X|\ddot{x}»+«H|b»«X|\dot{x}»+«K|k»«X|x»=«F|F(t)»", size=36)
    eq._coluna = False
    eq.move_to(P3(-1.5 if s1 else 0.0, 2.3))
    lin = []
    for i, (s_, y) in enumerate(zip(REC, REC_Y_S1 if s1 else REC_Y)):
        c = Circle(radius=0.3).set_stroke(TURQ, 2.2).set_fill(CARD, 1).move_to(P3(-6.25, y))
        n = txt(str(i + 1), 17.6, TURQ, up=False).move_to(P3(-6.25, y))
        l_ = Lm(s_, size=27, tsize=16.4)
        l_._coluna = False
        poe_em(l_, -5.7, y - 0.09, "left")
        lin.append((c, n, l_))
    return card, eq, lin


class PA(Base):
    CANTO = False

    def corpo(self):
        # ═══════════════════════════════════════════════════════════════════════
        # A1 · BEM-VINDOS E O ROTEIRO (alvo 02)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("A1")
        lg = self.logo(4.0)
        lg.move_to(P3(0.0, 2.55 + lg.height / 2))
        bv = pend_txt(ta("BEM-VINDOS AO PARALLAX LAB", 24, WH).move_to(P3(0.0, 1.25)))
        cb = caneta(bv, ritmo=0.3)
        self.play(FadeIn(lg, scale=0.97), cb, run_time=max(1.2, cb.tot))
        self._reg_pena(bv)

        # Gatilho 0 (A.1): episódio, título e NESTE VÍDEO
        self.b()
        ep = pend_txt(ta("FÍSICA II · EP. 09", 21.4, TURQ).move_to(P3(0.0, 2.1)))
        t1 = pend_txt(ta("EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS", 30, WH).move_to(P3(0.0, 1.4)))
        nv = pend_txt(ta("NESTE VÍDEO:", 21.4, DIM).move_to(P3(0.0, 0.75)))
        self.play(FadeOut(bv), run_time=0.35)
        self.remove(bv)
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.22), run_time=1.8)
        self._reg_pena(ep)
        self._reg_pena(t1)
        self.pena(nv, ritmo=min(1.6, max(0.4, (self.tb() - self.t - 0.4) / caneta(nv.copy()).tot)))
        filas = [fileira(ETQ[0], 0.0), fileira(ETQ[1], -1.0), fileira(ETQ[2], -2.0)]
        todas = [e for f in filas for e in f]

        def acende(ini, fim):
            for k in range(ini, fim):
                e = todas[k]
                tg = self.t_gat(ETQ_FALA[k])
                if tg is not None and tg - self.t > 1 / FPS:
                    self.wait(tg - self.t)
                self.play(DrawBorderThenFill(e.r), caneta(pend_txt(e.t), ritmo=0.3), run_time=0.45)
                self._reg_pena(e.t)
        # Gatilho 1 (A.2): as seis primeiras etiquetas acendem uma a uma
        self.b()
        acende(0, 6)
        # Gatilho 2 (A.3): as outras seis
        self.b()
        acende(6, 12)
        # Gatilho 3 (A.4): a seta GEO cresce da esquerda para a direita (a escada só sobe)
        self.b()
        sa = seta_cor(-6.0, -3.0, 12.0, 0, GEO, w=2.4, ponta=0.24, larg=0.18)
        self.play(GrowArrow_(sa), run_time=max(1.6, min(7.0, self.alvo / FPS - 2.0 - self.t)), rate_func=smooth)
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("02_A1_bem_vindos")
        # o título sai e o cabeçalho vai para o canto
        self._fecha(antes=0.45)
        sai_ = self.snap()
        for m in sai_:
            for x in m.get_family():
                x.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.wait(1 / FPS)

        # ═══════════════════════════════════════════════════════════════════════
        # H2 · A RECEITA (alvo 03)
        # ═══════════════════════════════════════════════════════════════════════
        self.an("H2")
        card, eq, lin = receita_cartao()
        self.add(self.h1)
        self.play(*E(self.h1, ritmo=0.18), DrawBorderThenFill(card), run_time=0.6)
        self.titulo("A RECEITA", rt=0.45)
        # Gatilho 0 (H2.0): a equação do módulo no topo do cartão
        self.b()
        self.pena(pend_txt(eq), ritmo=min(6.0, max(0.6, (self.tb() - self.t - 0.4) / caneta(eq.copy()).tot)))
        # Gatilhos 1–4 (H2.1–H2.4): as quatro perguntas
        for i in range(4):
            self.b()
            c, n, l_ = lin[i]
            self.play(GrowFromCenter(c), caneta(pend_txt(n), ritmo=0.4), run_time=0.45)
            self._reg_pena(n)
            tot = caneta(l_.copy()).tot
            folga = self.tb() - self.t - 0.3
            self.pena(pend_txt(l_), ritmo=min(6.0, max(0.35, folga / tot)))
        self.ate_t(self.alvo / FPS - 1.2)
        self.marca("03_H2_receita")
        self.encerra(rt=0.4)

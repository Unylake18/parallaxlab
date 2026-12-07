"""yt_0091 · PA = A1 bem-vindos e o roteiro · H2 a receita e as cinco ferramentas (alvos 02–03)."""
from c91 import *  # noqa: F401,F403
from k91 import _base_y

ETQ = [["LER A ONDA", "O TSUNAMI", "A CORDA DE 20 m", "O FIO DE AÇO", "A CORDA PENDURADA", "TRÊS FIOS EM SÉRIE", "AS PAREDES"],
       ["A POTÊNCIA", "A FORMIGA", "A CUBA", "OS MODOS", "O PIANO", "A DISPERSÃO"]]
# frase da fala em que cada etiqueta acende (a 1ª fileira começa no A.2, a 2ª fileira continua no A.3)
FALA = [["lendo uma função de onda", "velocidade da água", "corda de vinte metros", "fio de aço", "corda pendurada",
         "três fios emendados", "bate na parede"],
        ["potência que uma onda", "formiga", "cuba de ondas", "seus modos", "corda de piano", "e a dispersão"]]
MODS = ["MHS", "AMORTECIDAS E FORÇADAS", "ACOPLADAS", "ONDAS MECÂNICAS"]
PASSOS = ["LEIA: QUEM É O MEIO, QUEM É A FONTE", "ESCOLHA A FERRAMENTA", "FAÇA A CONTA INTEIRA", None]
FERR = [r"«V|v»=\sqrt{«F|F_T»/«M|\mu»}", r"«V|v»=«L|\lambda»«V|f»=«V|\omega»/«L|k»",
        r"«X|y»=«X|A»\cos(«L|k»x-«V|\omega»t+«P|\phi»)", r"\partial^2«X|y»/\partial t^2=«V|v»^2\,\partial^2«X|y»/\partial x^2",
        r"«C|\bar{P}»=\tfrac{1}{2}«M|\mu»«V|v»«V|\omega»^2«X|A»^2"]
FERR_FALA = ["a velocidade pela raiz", "comprimento de onda vezes frequência", "a função de onda", "a equação de onda", "e a potência média"]


def etiqueta(s_, x, y, size=15.5, h=0.48, cor=GEO, tcor=WH, ok=False, pad=0.42):
    t = txt(s_, size, tcor, up=False)
    w = t.width + pad + (0.34 if ok else 0)
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(cor, 1.8).set_fill(SELO_F, 0.95).move_to(P3(x, y))
    t.move_to(P3(x - (0.17 if ok else 0), y))
    cap = txt("H", size, up=False).height
    t.shift(UP * ((y - cap / 2) - _base_y(t)))            # linha de base comum (Ç e acentos não desalinham)
    g = VGroup(r, t)
    if ok:
        g.add(check_vec(t.get_right()[0] + 0.24, y, s=0.2, cor=TURQ, w=2.8))
    g.r, g.t, g.w = r, t, w
    return g


def fileira(textos, y, gap=0.08, **k):
    es = [etiqueta(s_, 0, y, **k) for s_ in textos]
    tot = sum(e.w for e in es) + gap * (len(es) - 1)
    x = -tot / 2
    for e in es:
        e.shift(RIGHT * (x + e.w / 2))
        x += e.w + gap
    return es


class PA(Base):
    CANTO = False

    def acende(self, es, frases, prox=None):
        """Cada etiqueta nasce (borda e caneta) quando a voz a cita."""
        for k, (e, fr) in enumerate(zip(es, frases)):
            tg = self.t_gat(fr)
            if tg is not None and tg - self.t > 1 / FPS:
                self.wait(tg - self.t)
            nxt = self.t_gat(frases[k + 1]) if k + 1 < len(frases) else prox
            rt = max(0.7, min(2.2, (nxt or self.t + 1.6) - self.t - 0.1))
            self.play(DrawBorderThenFill(e.r, rate_func=smooth), caneta(pend_txt(e.t), ritmo=0.45), run_time=rt)
            self._reg_pena(e.t)

    def corpo(self):
        self.a1()
        self.h2_()

    # ═══════════════════════════════════════════════════════════════════════
    # A1 · BEM-VINDOS E O ROTEIRO (alvo 02)
    # ═══════════════════════════════════════════════════════════════════════
    def a1(self):
        self.an("A1")
        lg = self.logo(4.0)
        lg.move_to(P3(0.0, 1.9 + lg.height / 2))
        bv = pend_txt(rot_txt("BEM-VINDOS AO PARALLAX LAB", 0.0, 1.0, cor=WH, size=22.0))
        cb = caneta(bv, ritmo=0.35)
        self.play(FadeIn(lg, scale=0.97), cb, run_time=max(1.4, cb.tot))
        self._reg_pena(bv)
        # A.1 · episódio, título (52 px) e NESTE VÍDEO
        self.b()
        ep = pend_txt(rot_txt("FÍSICA II · EP. 19", 0.0, 2.6, cor=TURQ, size=17.0))
        t1 = pend_txt(rot_txt("EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS", 0.0, 1.85, cor=WH, size=29.0))
        nv = pend_txt(rot_txt("NESTE VÍDEO:", 0.0, 1.05, cor=GEO, size=15.5))
        self.play(FadeOut(bv), FadeOut(lg), run_time=0.45)
        self.remove(bv, lg)
        self.play(caneta(ep, ritmo=0.35), caneta(t1, ritmo=0.2), run_time=2.0)
        self._reg_pena(ep)
        self._reg_pena(t1)
        self.pena(nv, ritmo=0.6)
        f1 = fileira(ETQ[0], 0.36)
        f2 = fileira(ETQ[1], -0.44)
        # A.2 · a 1ª fileira acende nas citações (as duas últimas etiquetas dela são citadas no A.3)
        self.b()
        self.acende(f1[:5], FALA[0][:5], prox=self.tb())
        self.b()
        self.acende(f1[5:] + f2, FALA[0][5:] + FALA[1], prox=self.t_gat("os dois primeiros"))
        # "os dois primeiros são para aquecer": chave GEO sobre as duas primeiras etiquetas
        tg = self.t_gat("os dois primeiros")
        if tg is not None and tg - self.t > 1 / FPS:
            self.wait(tg - self.t)
        x0, x1 = f1[0].r.get_left()[0], f1[1].r.get_right()[0]
        ch = chave_h(x0, x1, 0.72, GEO, para_baixo=False, w=1.8)
        aq = rot_txt("AQUECIMENTO", (x0 + x1) / 2, 1.13, cor=GEO, size=12.5)
        self.play(Create(ch), caneta(pend_txt(aq), ritmo=0.5), run_time=1.4)
        self._reg_pena(aq)
        # A.4 · módulos da Física II: três com ✓ turquesa, ONDAS MECÂNICAS acendendo em âmbar; seta para o próximo módulo
        self.b()
        fx, x = [], -6.4
        for i, s_ in enumerate(MODS):
            ok = i < 3
            e = etiqueta(s_, 0, -1.9, size=15.5, h=0.52, cor=TURQ if ok else GEO, tcor=TURQ if ok else GEO, ok=ok, pad=0.6)
            e.shift(RIGHT * (x + e.w / 2))
            x += e.w + 0.2
            fx.append(e)
        self.play(LaggedStart(*[AnimationGroup(DrawBorderThenFill(f.r), caneta(pend_txt(f.t), ritmo=0.3),
                                               *([Create(f[2])] if len(f) > 2 else [])) for f in fx], lag_ratio=0.45), run_time=3.4)
        for f in fx:
            self._reg_pena(f.t)
        x_s = x + 0.2
        sa = SetaF((x_s, -1.9), (x_s + 0.6, -1.9), GEO, w=2.2, ponta=0.16, larg=0.13)
        l1 = rot_txt("SUPERPOSIÇÃO", x_s + 0.8, -1.9, cor=GEO, size=13.5, ha="left").set_opacity(0.75)
        l2 = rot_txt("E ONDAS ESTACIONÁRIAS", x_s + 0.8, -2.32, cor=GEO, size=13.5, ha="left").set_opacity(0.75)
        fim = self.alvo / FPS - 1.3
        # cada chip acende em âmbar (realce) quando a fala cita um título; o anterior volta à cor própria
        cites = ["pulsos e ondas progressivas", "equação de onda em cordas", "energia potência e intensidade", "reflexão transmissão"]
        base = [(TURQ, TURQ)] * 3 + [(AMB, AMB)]
        for i, fr in enumerate(cites):
            tg = self.t_gat(fr)
            if tg is not None and tg - self.t > 1 / FPS:
                self.wait(tg - self.t)
            an = [fx[i].r.animate.set_stroke(AMB, 3.0), fx[i].t.animate.set_color(AMB)]
            if i:
                an += [fx[i - 1].r.animate.set_stroke(base[i - 1][0], 1.8), fx[i - 1].t.animate.set_color(base[i - 1][1])]
            self.play(*an, run_time=0.4, rate_func=smooth)
        tg = self.t_gat("dispersão e velocidade de grupo")
        if tg is not None and tg - self.t > 1 / FPS:
            self.wait(tg - self.t)
        resta = max(2.0, fim - self.t)
        self.play(GrowArrow_(sa), run_time=resta * 0.4, rate_func=smooth)
        self.play(caneta(pend_txt(l1), ritmo=1.0), caneta(pend_txt(l2), ritmo=1.0), run_time=resta * 0.6)
        self._reg_pena(l1)
        self._reg_pena(l2)
        self.ate_t(self.alvo / FPS - 0.9)
        self.marca("02_A1")
        self._fecha(antes=0.45)
        sai_ = self.snap()
        for m in sai_:
            for x_ in m.get_family():
                x_.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.wait(1 / FPS)

    # ═══════════════════════════════════════════════════════════════════════
    # H2 · A RECEITA E AS CINCO FERRAMENTAS (alvo 03)
    # ═══════════════════════════════════════════════════════════════════════
    def h2_(self):
        self.an("H2")
        card = RoundedRectangle(corner_radius=0.15, width=13.2, height=5.4).set_stroke(GEO, 1.4).set_fill(PANEL, 0.95).move_to(P3(0, -0.1))
        rel = Rel(self)
        VO = 0.8

        def yf(x, t):
            x = np.asarray(x, float)
            return np.where(x <= VO * t, 0.17 * np.sin(2 * np.pi * (x / 0.9 - t * VO / 0.9)), 0.0)
        cd = Corda(yf, rel, mapa_h(-0.9, 1.0, 2.2, 1.0), 0.0, 2.0, 0.25, r=0.06, wfio=1.8, rep=False)
        mao = Mao(cd, 0.0, seta=False)
        self.add(self.h1)
        self.play(*E(self.h1, ritmo=0.18), DrawBorderThenFill(card), run_time=0.7)
        self.titulo("A RECEITA E AS CINCO FERRAMENTAS", rt=0.6)
        self.add(cd)
        rel.liga()
        self.play(nasce(cd, 1.0), FadeIn(mao), run_time=1.0)
        # H2.0 · meio × fonte (cada metade quando a voz a diz) e o λ que sai da conta
        self.b()
        lm = rot_txt("O MEIO MANDA NA VELOCIDADE", -3.9, 2.2, cor=VEL, size=17.5)
        lf = rot_txt("A FONTE MANDA NA FREQUÊNCIA", 3.9, 2.2, cor=VIOL_CL, size=17.5)
        lam = rotm(r"«L|\lambda»=«V|v»/«V|f»", 0.1, 1.55, size=24, ha="center")
        self.pena(pend_txt(lm), ritmo=0.45)
        tg = self.t_gat("a fonte a mão")
        if tg is not None and tg - self.t > 1 / FPS:
            self.wait(tg - self.t)
        self.pena(pend_txt(lf), ritmo=0.45)
        tg = self.t_gat("e o comprimento de onda sai")
        if tg is not None and tg - self.t > 1 / FPS:
            self.wait(tg - self.t)
        self.pena(pend_txt(lam), ritmo=0.6)
        ys = [1.2, 0.35, -1.2, -2.0]

        def passo(i, s_):
            c = Circle(radius=0.24).set_stroke(TURQ, 2.2).set_fill(SELO_F, 1).move_to(P3(-6.0, ys[i]))
            n = txt(str(i + 1), 16.0, TURQ, up=False).move_to(P3(-6.0, ys[i]))
            if s_ is None:
                l_ = Lm(r"‹CONFERE: UNIDADE, CASO-LIMITE,› «L|k»«X|A»\ll1", size=27, tsize=19.5)
                l_._coluna = False
                poe_em(l_, -5.55, ys[i] - 0.1, "left")
            else:
                l_ = rot_txt(s_, -5.55, ys[i], cor=WH, size=19.5, ha="left")
            return c, n, l_

        def escreve_passo(i, s_, folga=None):
            c, n, l_ = passo(i, s_)
            self.play(GrowFromCenter(c), caneta(pend_txt(n), ritmo=0.4), run_time=0.45)
            self._reg_pena(n)
            tot = caneta(l_.copy()).tot
            f = (self.tb() - self.t - 0.3) if folga is None else folga
            self.pena(pend_txt(l_), ritmo=min(1.6, max(0.35, f / tot)))
        # H2.1 · passo 1
        self.b()
        escreve_passo(0, PASSOS[0])
        # H2.2 · passo 2 e as cinco ferramentas, cada uma na citação
        self.b()
        escreve_passo(1, PASSOS[1], folga=1.2)
        fs, x, seps = [], -5.55, []
        for i_, s_ in enumerate(FERR):
            if i_ == 3:                                  # 2ª linha: as duas últimas fórmulas
                x = -5.55
            ylin = -0.1 if i_ < 3 else -0.6
            m = Lm(s_, size=22)
            m._coluna = False
            poe_em(m, x, ylin, "left")
            if i_ not in (0, 3):
                seps.append(Dot(P3(x - 0.21, ylin + 0.1), radius=0.03, color=GEO))
            x = m.get_right()[0] + 0.42
            fs.append(m)
        for k, (m, fr) in enumerate(zip(fs, FERR_FALA)):
            tg = self.t_gat(fr)
            if tg is not None and tg - self.t > 1 / FPS:
                self.wait(tg - self.t)
            ex = [GrowFromCenter(seps.pop(0))] if k not in (0, 3) else []
            self.play(caneta(pend_txt(m), ritmo=0.5), *ex, run_time=max(0.8, caneta(m.copy(), ritmo=0.5).tot))
            self._reg_pena(m)
        # H2.3 · passos 3 e 4 juntos
        self.b()
        escreve_passo(2, PASSOS[2], folga=2.0)
        escreve_passo(3, None, folga=3.0)
        self.ate_t(self.alvo / FPS - 0.9)
        self.marca("03_H2")
        # fim limpo: só o cabeçalho de cima fica (o PE1 escreve o título do E1-1)
        self._fecha(antes=0.45)
        sai_ = self.snap() + [self.h2]
        for m in sai_:
            for x_ in m.get_family():
                x_.clear_updaters()
        self.play(*[FadeOut(m) for m in sai_], run_time=0.4)
        self.remove(*sai_)
        self.h2 = None
        self.wait(1 / FPS)

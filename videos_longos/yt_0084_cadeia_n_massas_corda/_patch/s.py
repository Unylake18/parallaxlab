p = 'sec_s.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


rep('''        self.titulo(TITULOS["S1"], rt=0.6)
        XS = -4.6
        # Gatilho 0 (S.1): plano com as diagonais (P anda no modo (1, −1))
        self.b()
        ox, oy = -6.2, 1.9''', '''        XS = -4.6
        ox, oy = -6.2, 2.4''')
rep('''        self.play(*E(pl, ritmo=0.3), run_time=0.5)
        self.add(P)
        self.esc(Lc_s(["@MODO NORMAL = AUTOVETOR:", KK, vv, "=", w2_, MM, vv], 1.9, XS))''', '''        self.titulo(TITULOS["S1"], rt=0.6, extra=tuple(E(pl, ritmo=0.3)))
        self.add(P)
        # Gatilho 0 (S.1): a 1ª linha nasce junto com o título (≤ 1 s)
        self.b()
        self.esc(Lc_s(["@MODO NORMAL = AUTOVETOR:", KK, vv, "=", w2_, MM, vv], 2.4, XS))''')
rep('c3 = self.mini(3, 4.0, 0.6, 0.07)', 'c3 = self.mini(3, 4.0, 0.75, 0.07)')
rep('r"\\,\\mathrm{sen}(n\\pi/2(N+1))"], 0.6, XS))', 'r"\\,\\mathrm{sen}(n\\pi/2(N+1))"], 0.75, XS))')
rep('c20 = self.mini(20, 21.0, -0.7, 0.05)', 'c20 = self.mini(20, 21.0, -0.9, 0.05)')
rep('r"/\\,2", L_], -0.7, XS), reserva=2.0)', 'r"/\\,2", L_], -0.9, XS), reserva=2.0)')
rep('0.0, -2.4, size=16, cor=GEO)', '0.0, -2.5, size=19, cor=GEO, minimo=19.0)')

a = s.index('    def s2(self):')
s = s[:a] + '''    def s2(self):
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
        q2 = linha(["@QUAL É O", (r"\\omega_1", VEL), "@DO MODO MAIS GRAVE?"], size=40, tsize=28 * 0.84)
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
'''
open(p, 'w', encoding='utf-8').write(s)
print('ok')

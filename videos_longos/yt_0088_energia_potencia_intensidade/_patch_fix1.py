import re
from pathlib import Path
U = Path(__file__).resolve().parent


def ed(nome, fn):
    p = U / nome
    s = p.read_text(encoding='utf-8')
    n = fn(s)
    if n == s:
        print('SEM MUDANÇA', nome)
    p.write_text(n, encoding='utf-8')


# 1 · BarrasU com varredura (as barras nascem uma a uma, da mão para a frente)
def a88(s):
    s = s.replace("def __init__(self, cd, ufun, base=-1.5, esc=25.3, larg=0.22, eixo=True):\n        super().__init__()\n",
                  "def __init__(self, cd, ufun, base=-1.5, esc=25.3, larg=0.22, eixo=True, sweep=False):\n        super().__init__()\n        self.sweep = sweep\n")
    s = s.replace("        for i, (q1, q2) in enumerate(zip(self.q1, self.q2)):\n            h = float(u[i]) * self.esc * g\n",
                  "        n_ = len(self.q1)\n        for i, (q1, q2) in enumerate(zip(self.q1, self.q2)):\n            gi = g if not self.sweep else smooth01((g * (n_ + 4) - i) / 4.0)\n            h = float(u[i]) * self.esc * gi\n")
    s = s.replace("(r\"\\mathrm{IGUAL\\ \\cdot\\ ANDA\\ 2\\times\\ MAIS\\ R\\acute{A}PIDO}\", GEO)", "X")
    s = s.replace("return cartao88(6.0, -2.25 - 0.625, 3.0, 1.25, 14.0, 13.0 * 0.84 * 1.0, ok=ok)", "return cartao88(6.0, -2.25 - 0.625, 3.0, 1.25, 14.0, 12.6, ok=ok)")
    return s


ed('a88.py', a88)


# 2 · H1: varredura das barras e frase mais lenta
def sh(s):
    s = s.replace("bar = BarrasU(cd, u_of(vy_env), base=-1.5, esc=25.3, larg=0.22)", "bar = BarrasU(cd, u_of(vy_env), base=-1.5, esc=25.3, larg=0.22, sweep=True)")
    s = s.replace("        self.play(bar.gr.animate(rate_func=smooth).set_value(1.0), run_time=0.6)\n        frase([(\"@CONGELA: A BARRA É A ENERGIA DE CADA PEDAÇO\", WH)])",
                  "        tsw = max(1.2, min(8.0, self.tb() - self.t - 6.0))\n        self.play(bar.gr.animate(rate_func=linear).set_value(1.0), run_time=tsw)\n        frase([(\"@CONGELA: A BARRA É A ENERGIA DE CADA PEDAÇO\", WH)])")
    s = s.replace("self.escs(m, rmax=1.6)", "self.escs(m, rmax=4.5)")
    return s


ed('sec_h.py', sh)


# 3 · B1: período 4,6 s sem intervalo entre pulsos; contas e L1 mais lentas
def sb1(s):
    s = s.replace("PER_P = 5.2 ", "PER_P = 4.6 ")
    s = s.replace("    return 0.3 + ((t + 0.9) % PER_P) - 0.9", "    return -0.3 + ((t + 0.6) % PER_P)")
    s = s.replace("rel = Relogio(self, t=-0.9).liga(de=-0.9)", "rel = Relogio(self, t=-0.6).liga(de=-0.6)")
    s = s.replace("run_time=max(2.0, min(6.0, self.tb() - self.t - 1.5)))", "run_time=max(2.0, self.tb() - self.t - 1.0))")
    s = s.replace("col.escreve(L1, rmax=2.6)\n        self.degrau(\"B1-1.1\"", "col.escreve(L1, rmax=6.0)\n        self.degrau(\"B1-1.1\"")
    return s


ed('sec_b1.py', sb1)


# 4 · rmax 2.4 → 4.5 nas escritas de coluna (preenche a folga entre gatilhos)
for f in ('sec_b1.py', 'sec_b2.py', 'sec_b3.py', 'sec_b4.py', 'sec_b5.py'):
    ed(f, lambda s: s.replace('rmax=2.4', 'rmax=4.5').replace('rmax=2.6', 'rmax=4.5'))


# 5 · alavancas: rótulo em duas linhas ≥ 18 px; quatro cordas na grade de 0,25 u
def sb3(s):
    a = s.index("        ru = rot_m([UMED_")
    b = s.index("\n", a)
    s = s[:a] + ('        ru = rot_m([UMED_, (r"\\ \\mathrm{IGUAL}", WH)], -4.0, 2.84, size=26, ha="left")\n'
                 '        ru2 = rot_m([(r"\\mathrm{AN\\!DA\\ 2\\times\\ MAIS\\ R\\acute{A}PIDO}", WH)], -4.0, 2.42, size=24, ha="left")') + s[b:]
    s = s.replace("self.rotulos(r8, ru, ritmo=0.5)", "self.rotulos(r8, ru, ru2, ritmo=0.5)")
    s = s.replace("b3[0], b3[1], b3[2], r8, ru, lg)", "b3[0], b3[1], b3[2], r8, ru, ru2, lg)")
    s = s.replace("yy = 1.5 - 1.15 * i if i == 0 else [1.5, 0.35, -0.8, -1.95][i]", "yy = [1.5, 0.5, -0.5, -1.5][i]")
    return s


ed('sec_b3.py', sb3)


# 6 · QA: grade (texto fora do grupo), regex de [folga]
def qa(s):
    s = s.replace('("quatro cordas: eixos", [1.5, 0.35, -0.8, -1.95], 1)', '("quatro cordas: eixos", [1.5, 0.5, -0.5, -1.5], 1)')
    s = s.replace('("slot de cima (centro y = 2,8)", [SLOT_Y], 1), ("coluna: linhas", COL_YS + COL_SLOT, 1), ("S2: bico, cartão, pergunta", [-3.0, 2.75, -2.4], 1),',
                  '("S2: bico (x) e cartão (y)", [-3.0, 2.75], 1),')
    s = s.replace('L += ["", "nada abaixo de y = −3,6 u',
                  'L += ["", f"posições de TEXTO fixadas pelo §4.1 fora da grade de 0,25 u (não são elementos de grade): slot de cima y = {SLOT_Y}; coluna {COL_SLOT} e {COL_YS}; pergunta do S2 y = −2,4", "", "nada abaixo de y = −3,6 u')
    s = s.replace('r"\\[folga\\] (\\S+) caixas=(\\d+) menor', 'r"\\[folga\\] still (\\S+) t=\\S+ caixas=(\\d+) menor')
    return s


ed('qa88.py', qa)
print('ok')

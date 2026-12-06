p = 'sec_h.py'
s = open(p, encoding='utf-8').read()
a = s.index('        faixas = []')
b = s.index('        self.degrau("H.p2"')
bloco = s[a:b]
s = s[:a] + s[b:]
# a faixa entra junto com o N = 7 (fim do gatilho p1)
k = s.index('        self.degrau("H.p1"')
s = s[:k] + bloco + s[k:]
s = s.replace('self.degrau("H.p2", "faixas: 3 contas (2,05 : 1,11 : 0,85) e 47 contas (2,00 : 1,00 : 0,668), modos 2 e 3")',
              'self.degrau("H.p2", "o histórico sobe comprimido entre o mostrador e a frase")')
open(p, 'w', encoding='utf-8').write(s)
print('ok')

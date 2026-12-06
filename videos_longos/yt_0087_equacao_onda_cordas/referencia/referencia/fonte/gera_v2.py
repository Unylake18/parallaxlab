"""Gera narração v2 e gatilhos v2 a partir da proposta v2 (dispara = mapa da v1 + B3-1.p0)."""
import re, json
s = open('fisica2_24t2_equacao_onda_cordas_proposta_v2.md', encoding='utf-8').read()
sec = s.split('## (b) Roteiro')[1].split('## (c)')[0]
v1 = json.load(open('fonte/gatilhos_v1.json', encoding='utf-8'))
mapa = {}
for g in v1: mapa.setdefault(g['ancora'], []).append(g['dispara'])
mapa['B3-1'].insert(1, 'B3-1.p0')
narr, tab, js, n = [], [], [], 0
for b in re.split(r'\n### ', sec)[1:]:
    if '**Fala:**' not in b: continue
    head = b.split('\n')[0]; nome = head.split(' ·')[0]
    fala = b.split('**Fala:**')[1].split('\n---')[0].strip()
    narr.append(f"## {head}\n\n{fala}\n")
    neg = re.findall(r'\*\*(.+?)\*\*', fala)
    assert len(neg) == len(mapa[nome]), (nome, len(neg), len(mapa[nome]))
    tab.append(f"## {head}\n\n| # | Negrito (literal) | Dispara |\n|---|---|---|")
    for t, d in zip(neg, mapa[nome]):
        n += 1; tab.append(f"| {n} | {t} | {d} |"); js.append(dict(n=n, ancora=nome, negrito=t, dispara=d))
    tab.append("")
cont = open('fonte/contagem.txt', encoding='utf-8').read().strip().splitlines()[-2]
open('fisica2_24t2_narracao_v2.md', 'w', encoding='utf-8').write(
 "# Narração v2 · yt_0087 · FÍSICA II · EP. 15 · Equação de onda em cordas\n\n"
 f"Igual à fala da proposta v2 §(b) (auditoria do pacote v1 filtrada, ver §(g)). Gatilhos em **negrito**, na ordem; o que cada um dispara está em `fisica2_24t2_gatilhos_v2.md`. {cont.replace('TOTAL ','')}, a 3 palavras/s. "
 "Pronúncia: \"ômega\", \"lâmbda\", \"phi\", \"téta\" (só o ângulo do fio no B3-1); letras latinas como a própria letra. Ouvir no teste de voz: \"Euler\" e \"D'Alembert\" (B3-3). A voz só é gerada no HANDOFF FINAL, depois do preview avaliado.\n\n"
 + "\n".join(narr))
open('fisica2_24t2_gatilhos_v2.md', 'w', encoding='utf-8').write(
 "# Gatilhos v2 · yt_0087 · EP. 15 · o que a tela faz em cada negrito\n\n"
 "Cada frase em **negrito** da narração dispara o que está à direita (linha da coluna `X.n` ou evento de palco `X.pN`), na ordem. Tabela canônica do handoff v2. Novo na v2: `B3-1.p0` (as forças F_T nascem).\n"
 f"Total: {n} gatilhos.\n\n" + "\n".join(tab))
json.dump(js, open('fonte/gatilhos_v2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(n)

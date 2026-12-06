"""Gera narração v2 e gatilhos v2 a partir da proposta v2 (mapa negrito → dispara abaixo)."""
import re, json, subprocess
P = 'fisica2_24t3_energia_potencia_intensidade_proposta_v2.md'
mapa = {
 'H1': ['H.1', 'H.2', 'H.3', 'H.p1', 'H.4'],
 'A1': ['A.1', 'A.2', 'A.3', 'A.4'],
 'R1': ['R.1', 'R.2'],
 'B1-1': ['B1-1.p1', 'B1-1.1', 'B1-1.p2 + B1-1.2', 'B1-1.3', 'B1-1.4'],
 'B1-2': ['B1-2.1', 'B1-2.2 + B1-2.p1', 'B1-2.3', 'B1-2.4'],
 'B1-3': ['B1-3.1 + B1-3.p1', 'B1-3.2', 'B1-3.3', 'B1-3.4', 'B1-3.5'],
 'B2-1': ['B2-1.1', 'B2-1.2', 'B2-1.3 + B2-1.p1'],
 'B2-2': ['B2-2.1 + B2-2.p1', 'B2-2.2', 'B2-2.3', 'B2-2.4', 'B2-2.5', 'B2-2.6'],
 'B2-3': ['B2-3.1', 'B2-3.2 + B2-3.p1', 'B2-3.3', 'B2-3.4', 'B2-3.p2'],
 'B2-4': ['B2-4.1 + B2-4.p1', 'B2-4.2', 'B2-4.3', 'B2-4.4'],
 'B3-1': ['B3-1.1', 'B3-1.2', 'B3-1.3', 'B3-1.4', 'B3-1.5'],
 'B3-2': ['B3-2.1 + B3-2.p1', 'B3-2.2', 'B3-2.3', 'B3-2.4 + B3-2.p2', 'B3-2.5'],
 'B3-3': ['B3-3.1', 'B3-3.2', 'B3-3.3', 'B3-3.4', 'B3-3.5 + B3-3.p1'],
 'B3-4': ['B3-4.1', 'B3-4.2a + B3-4.p1', 'B3-4.2b + B3-4.p2', 'B3-4.3 + B3-4.p3', 'B3-4.p4', 'B3-4.4', 'B3-4.5'],
 'B4-1': ['B4-1.p1', 'B4-1.1', 'B4-1.2', 'B4-1.3', 'B4-1.4', 'B4-1.5 + B4-1.p2'],
 'B5-1': ['B5-1.1', 'B5-1.2 + B5-1.p1', 'B5-1.3', 'B5-1.4', 'B5-1.5'],
 'S1': ['S.1', 'S.2', 'S.3'],
 'S2': ['S2.1'],
}
s = open(P, encoding='utf-8').read()
sec = s.split('## (b) Roteiro')[1].split('## (c)')[0]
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
cont = subprocess.run(['python3', 'fonte/conta_fala.py', P], capture_output=True, text=True).stdout
open('fonte/contagem.txt', 'w', encoding='utf-8').write(cont)
tot = [l for l in cont.splitlines() if l.startswith('TOTAL')][0]
open('fisica2_24t3_narracao_v2.md', 'w', encoding='utf-8').write(
 "# Narração v2 · yt_0088 · FÍSICA II · EP. 16 · Energia, potência e intensidade de uma onda\n\n"
 f"Igual à fala da proposta v2 §(b). Gatilhos em **negrito**, na ordem; o que cada um dispara está em `fisica2_24t3_gatilhos_v2.md`. {tot.replace('TOTAL ','')}, a 3 palavras/s. "
 "Pronúncia: \"ômega\", \"lâmbda\", \"o ângulo téta\" uma vez no B1-1 (depois \"o ângulo\"), \"pi\"; letras latinas como a própria letra (x, t, v, k, A, f). "
 "Versão v2: auditoria externa filtrada (pronúncia, menos leitura de símbolos, pausas); ainda pode passar pelo refino Gemini/GPT (`fisica2_24t3_prompt_refino_narracao.md`). A voz só é gerada no HANDOFF FINAL, depois do preview aprovado.\n\n"
 + "\n".join(narr))
open('fisica2_24t3_gatilhos_v2.md', 'w', encoding='utf-8').write(
 "# Gatilhos v2 · yt_0088 · EP. 16 · o que a tela faz em cada negrito\n\n"
 "Cada frase em **negrito** da narração dispara o que está à direita (linha da coluna `X.n` e/ou evento de palco `X.pN`), na ordem. Tabela canônica do handoff v2.\n"
 f"Total: {n} gatilhos.\n\n" + "\n".join(tab))
json.dump(js, open('fonte/gatilhos_v2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(n); print(cont)

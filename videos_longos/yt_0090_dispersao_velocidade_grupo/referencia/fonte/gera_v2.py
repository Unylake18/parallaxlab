"""Gera narração v1, tabela de gatilhos v1 (md + json) a partir da proposta v1 (§b).
Uso: python3 gera_v2.py   (rodar dentro de fonte/)"""
import re, json
P = '../fisica2_24t5_dispersao_velocidade_grupo_proposta_v2.md'
s = open(P, encoding='utf-8').read()
sec = s.split('## (b) Roteiro')[1].split('## (c)')[0]
ORD = {
 'H1': ['H.1', 'H.2', 'H.3', 'H.p1', 'H.4'], 'A1': ['A.1', 'A.2', 'A.3', 'A.4'], 'R1': ['R.1', 'R.2', 'R.3'],
 'B1-1': ['B1-1.p1', 'B1-1.1', 'B1-1.p2', 'B1-1.2', 'B1-1.3', 'B1-1.4'],
 'B1-2': [f'B1-2.{i}' for i in range(1, 9)], 'B1-3': [f'B1-3.{i}' for i in range(1, 7)], 'B1-4': [f'B1-4.{i}' for i in range(1, 6)],
 'B2-1': [f'B2-1.{i}' for i in range(1, 5)], 'B2-2': [f'B2-2.{i}' for i in range(1, 5)], 'B2-3': ['B2-3.1', 'B2-3.2'],
 'B3-1': [f'B3-1.{i}' for i in range(1, 6)], 'B3-2': ['B3-2.1', 'B3-2.p1', 'B3-2.2', 'B3-2.3'], 'B3-3': [f'B3-3.{i}' for i in range(1, 4)],
 'B4-1': [f'B4-1.{i}' for i in range(1, 4)], 'B4-2': ['B4-2.1', 'B4-2.2', 'B4-2.3', 'B4-2.p1'],
 'B5-1': [f'B5-1.{i}' for i in range(1, 6)], 'B5-2': [f'B5-2.{i}' for i in range(1, 4)], 'S1': [f'S.{i}' for i in range(1, 5)], 'S2': ['S2.1']}
blocos = re.split(r'\n### ', sec)[1:]
nar = ['# Narração v2 · yt_0090 · FÍSICA II · EP. 18 · Dispersão e velocidade de grupo', '']
gat = ['# Gatilhos v2 · yt_0090 · EP. 18 · o que a tela faz em cada negrito', '',
       'Cada frase em **negrito** da narração dispara o que está à direita (linha da coluna `X.n` ou evento de palco `X.pN`), na ordem. Tabela canônica do handoff v2. O instante é estimado a 3 palavras/s, contado do início do vídeo, sem respiros (o real vem da voz).', '']
js = []; n = 0; palavras = 0; tot_w = 0
for b in blocos:
    if '**Fala:**' not in b: continue
    titulo = b.split('\n')[0]; nome = titulo.split(' ·')[0]
    corpo = b.split('**Fala:**')[0]
    fala = b.split('**Fala:**')[1].split('\n---')[0].strip()
    colmap = {}
    for m in re.finditer(r'^- ([A-Z0-9][\w\-\.]*\.\d+) (.*)$', corpo, flags=re.M):
        colmap[m.group(1)] = m.group(2)
    for m in re.finditer(r'\b([A-Z0-9\-]+\.p\d+) \(([^)]*)\)([^;\n]*)', corpo):
        colmap.setdefault(m.group(1), 'palco: ' + (m.group(2) + m.group(3)).strip())
    bold = re.findall(r'\*\*(.+?)\*\*', fala)
    ids = ORD[nome]; assert len(ids) == len(bold), (nome, len(ids), len(bold))
    nar += [f'## {titulo}', '', fala, '']
    gat += [f'## {titulo}', '', '| # | Negrito (literal) | Dispara | O que é | t est. |', '|---|---|---|---|---|']
    # tempos: palavras antes de cada negrito
    plain = re.sub(r'\[[^\]]*\]', '', fala)
    partes = plain.split('**')
    acc = tot_w
    for i, p in enumerate(partes):
        w = len(re.findall(r"[\wÀ-ú]+(?:[-'][\wÀ-ú]+)*", p))
        if i % 2 == 1:
            idx = i // 2; n += 1; t = acc / 3
            o = colmap.get(ids[idx], '').replace('|', '\\|')
            gat.append(f'| {n} | {bold[idx]} | {ids[idx]} | {o} | {int(t//60)}:{t%60:04.1f} |')
            js.append({'n': n, 'ancora': nome, 'id': ids[idx], 'negrito': bold[idx], 't_est_s': round(t, 1), 'o_que': colmap.get(ids[idx], '')})
        acc += w
    tot_w = acc
    gat.append('')
cab = f'Igual à fala da proposta v2 §(b) (refino externo filtrado). Gatilhos em **negrito**, na ordem; o que cada um dispara está em `fisica2_24t5_gatilhos_v2.md`. {tot_w} palavras ≈ {int(tot_w/3//60)}:{int(tot_w/3%60):02d} a 3 palavras/s, {n} gatilhos. Pronúncia: "ômega", "ômega zero", "lâmbda", "phi" (não aparece falado: a fala diz "velocidade de fase"), "pi"; a letra a (espaçamento) nunca é falada sozinha. Tags (uma por trecho, nunca combinadas): [curious], [thoughtful], [surprised], [happy], [excited], [short pause], [calm, satisfied]. A voz só é gerada no HANDOFF FINAL, depois do preview avaliado e do refino.'
nar.insert(2, cab); nar.insert(3, '')
gat.insert(4, f'Total: {n} gatilhos · {tot_w} palavras ≈ {int(tot_w/3//60)}:{int(tot_w/3%60):02d}.'); gat.insert(5, '')
open('../fisica2_24t5_narracao_v2.md', 'w', encoding='utf-8').write('\n'.join(nar))
open('../fisica2_24t5_gatilhos_v2.md', 'w', encoding='utf-8').write('\n'.join(gat))
json.dump(js, open('gatilhos_v2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(n, 'gatilhos', tot_w, 'palavras')

"""Conta palavras da fala (sem tags), gatilhos em negrito e intervalos entre gatilhos.
Uso: python3 conta_fala.py ../fisica2_23e1_exercicios_integradores_proposta_v1.md
Intervalo = palavras do gatilho j + palavras corridas até o gatilho j+1 (do início de um ao início do outro).
Regra: entre 5 e 40 palavras... a 3 palavras/s, 40 palavras ≈ 13 s; o teto do canal é 40 s (120 palavras)."""
import re, sys
s = open(sys.argv[1], encoding='utf-8').read()
sec = s.split('## (b) Roteiro')[1].split('## (c)')[0]
blocos = re.split(r'\n### ', sec)[1:]
tot = gat = 0; ruins = []; linhas = []
for b in blocos:
    if '**Fala:**' not in b: continue
    nome = b.split('\n')[0].split(' ·')[0]
    fala = b.split('**Fala:**')[1].split('\n---')[0]
    antes = b.split('**Fala:**')[0]
    col = len(re.findall(r'^- [A-Z0-9][\w\-\.]*\.\d+ ', antes, flags=re.M))
    palco = len(set(re.findall(r'\b[A-Z0-9\-]+\.p\d+\b(?! \(junto)', antes)))
    fala = re.sub(r'\[[^\]]*\]', '', fala)
    w = len(re.findall(r"[\wÀ-ú]+(?:[-'][\wÀ-ú]+)*", fala.replace('**', '')))
    partes = fala.split('**'); ng = len(partes)//2
    cont = [len(re.findall(r"[\wÀ-ú]+", partes[i])) for i in range(0, len(partes), 2)]
    bw = [len(re.findall(r"[\wÀ-ú]+", partes[i])) for i in range(1, len(partes), 2)]
    gaps = [bw[j] + cont[j+1] for j in range(len(bw)-1)]
    tot += w; gat += ng
    for g in gaps:
        if g > 120 or g < 5: ruins.append((nome, g))
    linhas.append((nome, w, ng, col, palco, gaps))
    print(f"{nome:7s} {w:4d} palavras ({w/3:4.0f} s)  {ng:2d} gatilhos (coluna {col} + palco {palco})  maior intervalo {max(gaps) if gaps else 0}")
print(f"TOTAL {tot} palavras ≈ {int(tot/3//60)}:{int(tot/3%60):02d} (3 p/s)  gatilhos na fala {gat}")
print("intervalos fora de 5–120 palavras (5 palavras a 40 s):", ruins)
print("maior intervalo do vídeo:", max(max(l[5]) for l in linhas if l[5]), "palavras")

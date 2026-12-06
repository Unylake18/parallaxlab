"""Conta palavras da fala (sem tags), gatilhos em negrito e intervalos entre gatilhos.
Uso: python3 conta_fala.py ../fisica2_24t1_pulsos_ondas_progressivas_proposta_v2.md"""
import re, sys
s = open(sys.argv[1], encoding='utf-8').read()
sec = s.split('## (b) Roteiro')[1].split('## (c)')[0]
blocos = re.split(r'\n### ', sec)[1:]
tot = gat = 0; ruins = []
for b in blocos:
    if '**Fala:**' not in b: continue
    nome = b.split('\n')[0].split(' ·')[0]
    cab = b.split('**Fala:**')[0]
    fala = b.split('**Fala:**')[1].split('\n---')[0]
    # gatilhos esperados: linhas de coluna (- X.n) e eventos únicos de palco (.pN)
    col = len(re.findall(r'^- [A-Z0-9][\w\-\.]*\.\d+ ', cab, flags=re.M))
    palco = len(set(re.findall(r'\b[A-Z0-9\-]+\.p\d+\b', cab)))
    fala = re.sub(r'\[[^\]]*\]', '', fala)
    w = len(re.findall(r"[\wÀ-ú]+(?:[-'][\wÀ-ú]+)*", fala.replace('**', '')))
    partes = fala.split('**'); ng = len(partes)//2
    cont = [len(re.findall(r"[\wÀ-ú]+", partes[i])) for i in range(0, len(partes), 2)]
    bw = [len(re.findall(r"[\wÀ-ú]+", partes[i])) for i in range(1, len(partes), 2)]
    gaps = [bw[j] + cont[j+1] for j in range(len(bw)-1)]
    tot += w; gat += ng
    if col + palco != ng:
        ruins.append((nome, f"desalinhado col({col})+palco({palco})!=ng({ng})"))
    for g in gaps:
        if g > 40*3 or g < 5: ruins.append((nome, g))
    print(f"{nome:6s} {w:4d} palavras ({w/3:5.0f} s)  {ng:2d} gatilhos (coluna {col} + palco {palco})  gaps em palavras {gaps}")
print(f"TOTAL {tot} palavras ≈ {int(tot/3//60)}:{int(tot/3%60):02d}  gatilhos na fala {gat}")
print("intervalos fora de 5 palavras–40 s ou desalinhados:", ruins)

"""Conta palavras da fala (sem tags e sem os códigos {…}), gatilhos em negrito e intervalos;
gera a narração limpa e a tabela de gatilhos.
Uso: python3 conta_fala.py <proposta.md> [<narracao_out.md> <gatilhos_out.md>]"""
import re, sys, json
s = open(sys.argv[1], encoding='utf-8').read()
sec = s.split('## (b) Roteiro')[1].split('## (c)')[0]
blocos = re.split(r'\n### ', sec)[1:]
tot = gat = 0; ruins = []; nar = []; tab = []; js = []; n = 0
for b in blocos:
    if '**Fala:**' not in b: continue
    titulo = b.split('\n')[0]; nome = titulo.split(' ·')[0]
    fala = b.split('**Fala:**')[1].split('\n---')[0].strip()
    linhas_tab = []
    for m in re.finditer(r'\*\*(.+?)\*\*\s*\{([^}]+)\}', fala):
        n += 1; linhas_tab.append(f"| {n} | {m.group(1)} | {m.group(2)} |"); js.append({"n": n, "ancora": nome, "negrito": m.group(1), "dispara": m.group(2)})
    limpa = re.sub(r'\s*\{[^}]+\}', '', fala)
    nar.append(f"## {titulo}\n\n{limpa}\n")
    tab.append(f"## {titulo}\n\n| # | Negrito (literal) | Dispara |\n|---|---|---|\n" + "\n".join(linhas_tab) + "\n")
    sem_tag = re.sub(r'\[[^\]]*\]', '', limpa)
    w = len(re.findall(r"[\wÀ-ú]+(?:[-'][\wÀ-ú]+)*", sem_tag.replace('**', '')))
    partes = sem_tag.split('**'); ng = len(partes) // 2
    cont = [len(re.findall(r"[\wÀ-ú]+", partes[i])) for i in range(0, len(partes), 2)]
    bw = [len(re.findall(r"[\wÀ-ú]+", partes[i])) for i in range(1, len(partes), 2)]
    gaps = [bw[j] + cont[j + 1] for j in range(len(bw) - 1)]
    tot += w; gat += ng
    for g in gaps:
        if g > 40 * 3 or g < 5: ruins.append((nome, g))
    print(f"{nome:6s} {w:4d} palavras ({w/3:5.0f} s)  {ng:2d} gatilhos  gaps em palavras {gaps}")
print(f"TOTAL {tot} palavras ≈ {int(tot/3//60)}:{int(tot/3%60):02d}  gatilhos na fala {gat}  (códigos {n})")
print("intervalos fora de 5 palavras–40 s:", ruins)
if len(sys.argv) > 3:
    cab = (f"# Narração v2 · yt_0089 · FÍSICA II · EP. 17 · Reflexão, transmissão e ondas em 2D\n\n"
           f"Igual à fala da proposta v2 §(b), sem os códigos de gatilho. Gatilhos em **negrito**, na ordem; o que cada um dispara está em "
           f"`fisica2_24t4_gatilhos_v2.md`. {tot} palavras ≈ {int(tot/3//60)}:{int(tot/3%60):02d} a 3 palavras/s, {gat} gatilhos. "
           f"Pronúncia: \"ômega\", \"lâmbda\", \"téta\", \"pi\"; letras latinas como a própria letra; ρ, τ e Δr nunca pronunciados "
           f"(\"o coeficiente de reflexão\", \"o coeficiente de transmissão\", \"a diferença de caminho\"). Ouvir no teste de voz: \"Thomas Young\" (B3-5) e \"Snell\" (B3-4). "
           f"A voz só é gerada no HANDOFF FINAL, depois do preview avaliado e do refino.\n\n")
    open(sys.argv[2], 'w', encoding='utf-8').write(cab + "\n".join(nar))
    open(sys.argv[3], 'w', encoding='utf-8').write(
        "# Gatilhos v2 · yt_0089 · EP. 17 · o que a tela faz em cada negrito\n\n"
        "Cada frase em **negrito** da narração dispara o que está à direita (linha da coluna `X.n` ou evento de palco `X.pN`; `+` = os dois juntos), na ordem. "
        f"Tabela canônica do handoff v2. Total: {n} gatilhos.\n\n" + "\n".join(tab))
    open(sys.argv[3].replace('.md', '.json'), 'w', encoding='utf-8').write(json.dumps(js, ensure_ascii=False, indent=1))

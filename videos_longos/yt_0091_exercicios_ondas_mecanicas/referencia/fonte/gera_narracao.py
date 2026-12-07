"""Extrai da proposta v1.1 a narração v1 (sem marcadores), os gatilhos (md + json) e a tabela de palavras. Uso: python3 gera_narracao.py"""
import re, json
from pathlib import Path
D = Path(__file__).resolve().parent.parent
S = (D / "fisica2_24e1_integrador_proposta_v1_2.md").read_text()
B = S.split("## (b)")[1].split("## (c)")[0]
blocks = re.split(r"\n### ", B)[1:]
nar = []; gat = []; N = 0; tot = 0; linhas_tab = []
for blk in blocks:
    h = blk.split("\n")[0]
    if h.startswith("Convenções"): continue
    k = h.split(" · ")[0].strip(); tit = re.sub(r" \((?:Sears|Moysés)[^)]*\)", "", h.split(" · ", 1)[1])
    fala = blk.split("**Fala:**")[1].split("\n---")[0].strip("\n")
    fala = re.sub(r" ?\[EM×SUP [^\]]*\]", "", fala)
    ls = [l for l in fala.split("\n") if l.strip()]
    pref = k.replace("-", "-")
    col = re.findall(r"^- (\S+) (?:[✓⚠] )?`", blk, re.M)
    pal = re.findall(r"\b(" + re.escape(k) + r"\.p\d+)\b", blk.split("**Palco:**")[1].split("**Fala:**")[0]) if "**Palco:**" in blk else []
    pal = list(dict.fromkeys(pal))
    trig = []
    for l in ls:
        for m in re.finditer(r"\*\*(.+?)\*\*", l): trig.append(m.group(1).strip())
    n = len(trig)
    # distribuição padrão: linhas da coluna e eventos de palco, na ordem, em n gatilhos contíguos
    alvo = []
    itens = col + pal
    esp = {'A1': ['A.1','A.2','A.3','A.4'], 'S1': ['S1.1','S1.2','S1.3'], 'H2': ['H2.0','H2.1','H2.2','H2.3']}
    if k in esp: itens = esp[k]
    for i in range(n):
        a = round(i * len(itens) / n) if n else 0; b = round((i + 1) * len(itens) / n) if n else 0
        grp = itens[a:b]
        alvo.append(" + ".join(grp) if grp else "(só fala; nenhum gesto novo)")
    nar.append(f"## {k} · {tit}\n\n" + "\n".join(ls) + "\n")
    for t, d in zip(trig, alvo):
        N += 1; gat.append(dict(n=N, ancora=k, negrito=t, dispara=d))
    w = len(re.sub(r"\[[^\]]*\]|\*\*", "", " ".join(ls)).split()); tot += w
    linhas_tab.append((k, w, n))
head = ("# Narração v2 · yt_0091 · FÍSICA II · EP. 19 · Exercícios do módulo: ondas mecânicas\n\n"
        f"Extraída da proposta v1.2 (narração v1 + refino externo filtrado), sem os marcadores. Gatilhos em **negrito**, na ordem; o que cada um dispara está em `fisica2_24e1_gatilhos_v2.md`. "
        f"{tot:,} palavras ≈ {tot/3/60:.1f} min a 3 palavras/s, {N} gatilhos, {len(nar)} âncoras. ".replace(",", ".") +
        "Pronúncia: \"ômega\", \"lâmbda\", \"pi\", \"téta\" (quase não aparece); letras latinas como a própria letra; ρ e τ nunca pronunciados (\"o coeficiente de reflexão/transmissão\"). "
        "Ouvir no teste de voz: \"Snell\" (se aparecer), \"tsunami\", \"quilohertz\". A voz só é gerada no HANDOFF FINAL, depois do preview avaliado e do refino.\n\n")
(D / "fisica2_24e1_narracao_v2.md").write_text(head + "\n".join(nar))
(D / "fisica2_24e1_gatilhos_v2.json").write_text(json.dumps(gat, ensure_ascii=False, indent=1))
md = [f"# Gatilhos v2 · yt_0091 · EP. 19 · o que a tela faz em cada negrito\n\nCada frase em **negrito** da narração dispara o que está à direita (linha da coluna `X.n` ou evento de palco `X.pN`; `+` = os dois juntos), na ordem. "
      f"A coluna da direita é a **distribuição padrão** (itens da coluna e do palco repartidos em ordem pelos gatilhos da âncora); o Claude Code pode deslocar um item de gatilho vizinho quando a fala disser a coisa antes, mas nunca muda a ordem nem a quantidade de gatilhos. Total: {N} gatilhos.\n"]
cur = None
for g in gat:
    if g["ancora"] != cur:
        cur = g["ancora"]; md.append(f"\n## {cur}\n\n| # | Negrito (literal) | Dispara |\n|---|---|---|")
    md.append(f"| {g['n']} | {g['negrito']} | {g['dispara']} |")
(D / "fisica2_24e1_gatilhos_v2.md").write_text("\n".join(md) + "\n")
print(len(nar), "âncoras", tot, "palavras", N, "gatilhos")

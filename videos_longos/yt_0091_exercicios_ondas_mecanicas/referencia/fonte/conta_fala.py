"""Conta palavras da fala, gatilhos (negrito) e intervalos por âncora. Uso: python3 conta_fala.py proposta.md"""
import re, sys
txt = open(sys.argv[1], encoding='utf-8').read()
txt = txt.split("## (b) Roteiro por âncoras", 1)[1].split("## (c)", 1)[0]
blocos = re.split(r'\n### ', txt)[1:]
tot_p = tot_g = 0; saida = []; maior = (0, '')
for b in blocos:
    nome = b.split('\n', 1)[0].strip()
    m = re.search(r'\*\*Fala:\*\*\n(.*?)(?:\n---|\Z)', b, re.S)
    if not m: continue
    fala = m.group(1)
    fala = re.sub(r'\[EM×SUP \d\]', '', fala)
    fala = re.sub(r'\[[a-z ,]+\]', '', fala)
    palavras = len(re.findall(r"[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9'’\-,.]*", fala.replace('**', ' ')))
    partes = re.split(r'\*\*(.+?)\*\*', fala, flags=re.S)
    segs = []; cur = 0; ng = 0
    for i, p in enumerate(partes):
        n = len(re.findall(r"[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9'’\-,.]*", p))
        if i % 2 == 1:
            if cur: segs.append(cur)
            cur = n; ng += 1
        else:
            cur += n
    if cur: segs.append(cur)
    segs = segs[1:] if (partes and len(re.findall(r'\w', partes[0])) > 0) else segs   # a fala antes do 1º gatilho não conta como intervalo
    mx = max(segs) if segs else 0
    if mx > maior[0]: maior = (mx, nome)
    tot_p += palavras; tot_g += ng
    saida.append((nome, palavras, ng, min(segs) if segs else 0, mx))
print(f"{'âncora':50s} {'palavras':>8s} {'gatilhos':>8s} {'menor':>6s} {'maior':>6s}")
for n, p, g, mn, mx in saida: print(f"{n[:50]:50s} {p:8d} {g:8d} {mn:6d} {mx:6d}" + ("  <-- >120" if mx > 120 else "") + ("  <-- <15" if 0 < mn < 15 else ""))
print(f"\nTOTAL: {len(saida)} âncoras, {tot_p} palavras ≈ {tot_p/3/60:.2f} min ({int(tot_p/3//60)}:{int(tot_p/3%60):02d}) a 3 p/s, {tot_g} gatilhos; maior intervalo {maior[0]} palavras ({maior[1]})")

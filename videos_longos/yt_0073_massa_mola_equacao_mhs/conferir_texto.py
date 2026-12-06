"""yt_0073 final · conferência do texto (handoff final §1.2): os 167 gatilhos de referencia/fisica2_21t1_gatilhos_v1_5.md têm de
aparecer literalmente, na ordem, no narracao_final.md (115 em negrito, 52 entre {{ }}); maior trecho sem gatilho ≤ 50 palavras.
Saída: renders/final/qa/conferencia_texto_final.txt"""
import re
from pathlib import Path

U = Path(__file__).resolve().parent
ref = []
for ln in (U / "referencia" / "fisica2_21t1_gatilhos_v1_5.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"^(\d+) \| (\S+) \| (coluna|palco) \| (.*)$", ln)
    if m:
        ref.append((m.group(2), m.group(3), m.group(4).strip()))
txt = []
aid = None
pal_tot = []                     # (índice da palavra no texto inteiro) de cada gatilho
corrido = []
for ln in (U / "narracao_final.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"^## (\S+) ·", ln)
    if m:
        aid = m.group(1)
        continue
    if not aid or not ln.strip() or ln.startswith("_") or ln.startswith("#"):
        continue
    for mm in sorted(list(re.finditer(r"\*\*(.+?)\*\*", ln)) + list(re.finditer(r"\{\{(.+?)\}\}", ln)), key=lambda x: x.start()):
        tipo = "coluna" if mm.group(0).startswith("**") else "palco"
        antes = re.sub(r"\[[^\]]*\]", "", ln[:mm.start()]).replace("**", "").replace("{{", "").replace("}}", "")
        txt.append((aid, tipo, mm.group(1).strip(), len(corrido) + len(re.findall(r"\w+", antes))))
    corrido += re.findall(r"\w+", re.sub(r"\[[^\]]*\]", "", ln).replace("**", "").replace("{{", "").replace("}}", ""))
ok = 0
lin = []
for i, (r, t) in enumerate(zip(ref, txt)):
    igual = r == t[:3]
    ok += igual
    lin.append(f"{i + 1:3d} {'OK ' if igual else 'DIF'} {r[0]:5s} {r[1]:6s} «{r[2]}»" + ("" if igual else f"  × texto: {t[:3]}"))
pos = [t[3] for t in txt]
fins = [t[3] + len(re.findall(r"\w+", t[2])) for t in txt]
vaos = [b - a for a, b in zip(fins[:-1], pos[1:])]          # palavras faladas entre o fim de um gatilho e o início do seguinte
mx = max(vaos)
i_mx = vaos.index(mx)
cab = [f"referência: {len(ref)} gatilhos ({sum(1 for r in ref if r[1] == 'coluna')} coluna + {sum(1 for r in ref if r[1] == 'palco')} palco)",
       f"narracao_final.md: {len(txt)} gatilhos ({sum(1 for t in txt if t[1] == 'coluna')} coluna + {sum(1 for t in txt if t[1] == 'palco')} palco)",
       f"literais idênticos e na ordem: {ok}/{len(ref)}",
       f"palavras faladas: {len(corrido)}; maior trecho sem gatilho: {mx} palavras (limite 50), entre os gatilhos {i_mx + 1} e {i_mx + 2}", ""]
(U / "renders" / "final" / "qa").mkdir(parents=True, exist_ok=True)
(U / "renders" / "final" / "qa" / "conferencia_texto_final.txt").write_text("\n".join(cab + lin) + "\n", encoding="utf-8")
print("\n".join(cab))

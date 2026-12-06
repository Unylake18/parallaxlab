r"""yt_0077 · extrai do gerador dos alvos (referencia/final/quadros_alvo_v4/qa21e1_v4.py) as linhas da coluna e do cartão DADOS → textos.json.
Só acerta tipografia (unidades romanas, texto em índice, símbolos que a Space Grotesk não tem); a matemática não muda."""
import ast
import json
from pathlib import Path

U = Path(__file__).resolve().parent
q = (U / "referencia/final/quadros_alvo_v4/qa21e1_v4.py").read_text(encoding="utf-8")
FIX = [("ERRA POR π›", r"ERRA POR ›\pi"),
       ("‹INFRAVERMELHO; MEDIDO ≈ 8,7·10¹³ Hz: A ORDEM BATE›", r"‹INFRAVERMELHO; MEDIDO ›\approx8{,}7\cdot10^{13}\,Hz‹: A ORDEM BATE›"),
       *[("_{%s}" % p, r"_{\text{%s}}" % p) for p in ("máx", "mín", "mola", "meia", "rola", "desliza", "bat")],
       ("_{Cl}", r"_{\mathrm{Cl}}"), ("«M|m_H»", r"«M|m_{\mathrm{H}}»"), ("_{ef}", r"_{\mathrm{ef}}"), ("_{eq}", r"_{\mathrm{eq}}"),
       (r"‹A MASSA DO BADALO NÃO ENTRA; ›kg\cdot m^2/(kg\cdot m)=m", r"‹A MASSA DO BADALO NÃO ENTRA; ›\mathrm{kg\cdot m^2/(kg\cdot m)=m}"),
       (r"18{,}0\,kg\cdot m^2", r"18{,}0\,\mathrm{kg\cdot m^2}"), (r"\,Å", r"\,\text{\AA}"), (r"\,N\,m^2/C^2", r"\,\mathrm{N\,m^2/C^2}"),
       (r"\,cm^2\ ", r"\,\mathrm{cm}^2\ "), (r"\,cm^3\ ", r"\,\mathrm{cm}^3\ "), (r"\,cm/s^2", r"\,\mathrm{cm/s^2}"),
       (r"\ \ (m)", r"\ \ (\mathrm{m})"), ("«G|s^*»", "«G|s^{*}»"), ("1 EM ›", "1 EM ›"),
       ("‹EQUILÍBRIO: ›«U|U'»", r"‹EQUILÍBRIO: ›«U|U'»"),
       (r"\varphi", r"\varphi"), ("‹(b) ›", r"\mathrm{(b)}\ "), ("‹(a) ›", r"\mathrm{(a)}\ "), ('"8"', "“8”")]
T, pend = {}, None
for n in ast.parse(q).body:
    if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and getattr(n.value.func, "id", "") in ("dados", "col", "salvar"):
        f = n.value.func.id
        if f == "dados":
            pend = ast.literal_eval(n.value.args[1])
        elif f == "col":
            kw = {k.arg: ast.literal_eval(k.value) for k in n.value.keywords}
            T[kw["nome"]] = {"col": ast.literal_eval(n.value.args[1]), "size": kw.get("size", 24), "dados": pend}
            pend = None
        else:
            pend = None


def fix(t):
    for a, b in FIX:
        t = t.replace(a, b)
    return t


for v in T.values():
    v["col"] = [fix(x) for x in v["col"]]
    v["dados"] = [fix(x) for x in v["dados"]] if v["dados"] else None
# E1-2: mesmo enunciado em toda a âncora; alvo 05 não traz cartão
(U / "textos.json").write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
print({k: (len(v["col"]), v["size"], bool(v["dados"])) for k, v in T.items()})

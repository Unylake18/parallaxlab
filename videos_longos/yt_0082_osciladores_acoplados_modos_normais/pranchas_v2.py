"""yt_0082 v2 · prancha de 6 quadros (960x540) por correção, a partir do preview montado. Saída: renders/v2/qa/pranchas/"""
import json, re, sys
from pathlib import Path
import av
from PIL import Image, ImageDraw
U = Path(__file__).resolve().parent
R = U / "renders" / "v2"; O = R / "qa" / "pranchas"; O.mkdir(parents=True, exist_ok=True)
L = json.loads((R / "lotes_v2.json").read_text(encoding="utf-8"))["inicio"]
ini = {k: v / 15 for k, v in L.items()}
anc = {}
for l in ini:
    for s in (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[ancora\] (\S+) (\S+) ([\d.]+)", s)
        if m: anc[m.group(2)] = (l, float(m.group(3)))
        m = re.match(r"\[marca\] (\S+) ([\d.]+)", s)
        if m: anc["marca_" + m.group(1)[:2]] = (l, float(m.group(2)))
ordem = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
fim = {}
allanc = sorted(((ini[v[0]] + v[1], k) for k, v in anc.items() if not k.startswith("marca")))
for i, (t, k) in enumerate(allanc):
    fim[k] = allanc[i + 1][0] if i + 1 < len(allanc) else 1111.7
corr = {"B1-1_pulso": ("B1-1", 28, 34), "B1-2_DCL": ("B1-2", None, None), "B1-3_par": ("B1-3", None, None), "B2-4_chaves": ("B2-4", None, None),
        "B4-2_tres_linhas": ("B4-2", None, None), "B4-3_tres_bancadas": ("B4-3", None, None), "B4-4_rotulos": ("B4-4", None, None),
        "B4-5_molecula": ("B4-5", None, None), "S2_previa": ("S2", None, None)}
c = av.open(str(R / "yt_0082_preview_v2_540p15.mp4")); fr = {}
need = {}
for nome, (a, x, y) in corr.items():
    t0 = ini[anc[a][0]] + anc[a][1]; t1 = fim[a]
    ts = [t0 + (t1 - t0) * (0.08 + 0.84 * i / 5) for i in range(6)]
    need[nome] = ts
want = {round(t * 15): (n, i) for n, ts in need.items() for i, t in enumerate(ts)}
for i, f in enumerate(c.decode(video=0)):
    if i in want: fr[want[i]] = f.to_image()
for nome, ts in need.items():
    W, H = 960, 540
    im = Image.new("RGB", (W * 3, H * 2), (8, 8, 8)); d = ImageDraw.Draw(im)
    for i, t in enumerate(ts):
        q = fr.get((nome, i))
        if q: im.paste(q, ((i % 3) * W, (i // 3) * H)); d.text(((i % 3) * W + 8, (i // 3) * H + 6), f"{t:7.2f} s", fill=(255, 255, 0))
    im.convert("RGB").save(O / f"prancha_{nome}.jpg", quality=88)
print("ok", len(need))

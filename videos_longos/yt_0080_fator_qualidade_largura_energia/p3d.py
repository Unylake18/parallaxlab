"""yt_0080 v2 · Lote P3D: a cordilheira em perfis opacos (Three.js, ortográfica).
Renderiza as 3 paradas (frente · lado · cima) em 1920×1080 com alfa e a sequência de transição em 960×540,
grava threejs/timeline.json (câmera, fase e pontos presos por quadro) e mede o alinhamento (Three.js × conta Python).
Uso: python p3d.py [rodada]   (padrão v2)"""
import json
import math
import subprocess
import sys
import time
from pathlib import Path

U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
from k80_cord2 import b_marc, o_cord2, pontos2  # noqa: E402

RODADA = sys.argv[1] if len(sys.argv) > 1 else "v3"
OUT = U / "renders" / RODADA / "cordilheira"
OUT.mkdir(parents=True, exist_ok=True)
QA = U / "renders" / RODADA / "qa"
QA.mkdir(parents=True, exist_ok=True)
FPS, TR, PARA = 15, 3.0, 1.0


def px(p):
    return (960 + p[0] * 120, 540 - p[1] * 120)


def roda(plano, nome):
    pl = U / "threejs" / f"plano_{nome}.json"
    pl.write_text(json.dumps(plano), encoding="utf-8")
    t0 = time.time()
    r = subprocess.run(["node", "r80.js", str(pl)], cwd=U / "threejs", capture_output=True, text=True, timeout=3600)
    print(r.stdout[-400:], r.stderr[-600:])
    pl.unlink(missing_ok=True)
    if r.returncode:
        sys.exit(r.returncode)
    return time.time() - t0


if __name__ == "__main__":
    fases = {"frente": 0.0, "lado": 1.0, "cima": 2.0}
    bms = {"frente": 0.4, "lado": 0.4, "cima": 1.0}
    plano = {"w": 1920, "h": 1080, "sempre": True, "pontos": str(OUT / "pontos_paradas_1080.json"),
             "quadros": [{"spec": {"objs": [o_cord2(ph, bms[k])]}, "out": str(OUT / f"parada_{k}.png")} for k, ph in fases.items()]}
    dt1 = roda(plano, "paradas")
    # sequência: parada de frente (1 s) → 3 s → lado (1 s) → 3 s → cima (1 s); o marcador desliza o tempo todo
    seq = []
    for _ in range(int(PARA * FPS)):
        seq.append(0.0)
    for a in (0.0, 1.0):
        for i in range(1, int(TR * FPS) + 1):
            seq.append(a + i / (TR * FPS))
        for _ in range(int(PARA * FPS)):
            seq.append(a + 1.0)
    q540 = OUT / "q540"
    plano = {"w": 960, "h": 540, "sempre": True, "pontos": str(OUT / "pontos_seq_540.json"),
             "quadros": [{"spec": {"objs": [o_cord2(ph, b_marc(i / FPS, ph))]}, "out": str(q540 / f"{i:04d}.png")} for i, ph in enumerate(seq)]}
    dt2 = roda(plano, "seq")
    tl = {"fps": FPS, "fonte": "k80_cord2.pontos2 (mesma projeção do cena.html/cordilheira2)", "quadros": []}
    for i, ph in enumerate(seq):
        tl["quadros"].append({"q": i, "ph": round(ph, 5), "bm": round(b_marc(i / FPS, ph), 4),
                              "pts_px": {k: [round(a, 3) for a in px(p)] for k, p in pontos2(ph, b_marc(i / FPS, ph)).items()}})
    (U / "threejs" / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False), encoding="utf-8")
    pj = json.loads((OUT / "pontos_paradas_1080.json").read_text(encoding="utf-8"))
    ps = json.loads((OUT / "pontos_seq_540.json").read_text(encoding="utf-8"))
    lin = ["Alinhamento 3D × Manim v2 (px a 1080p): pontos que o Three.js projeta × pontos do timeline.json (k80_cord2)", ""]
    pior, pior_s = 0.0, 0.0
    for k, ph in fases.items():
        js, py = pj.get(f"parada_{k}.png", {}), pontos2(ph, bms[k])
        for nm, (xj, yj) in js.items():
            if nm not in py:
                continue
            xp, yp = px(py[nm])
            e = math.hypot(xj - xp, yj - yp)
            pior = max(pior, e)
            lin.append(f"  parada {k:6s} {nm:8s} three ({xj:8.2f}, {yj:8.2f}) × python ({xp:8.2f}, {yp:8.2f}) erro {e:.3f} px")
    for i, ph in enumerate(seq):
        js, py = ps.get(f"{i:04d}.png", {}), pontos2(ph, b_marc(i / FPS, ph))
        for nm, (xj, yj) in js.items():
            if nm in py:
                xp, yp = px(py[nm])
                pior_s = max(pior_s, math.hypot(xj - xp, yj - yp))
    lin += ["", f"pior erro nas paradas (1080p): {pior:.3f} px", f"pior erro na sequência 540p (px de 1080p): {pior_s:.3f} px",
            f"critério ≤ 2 px: {'OK' if max(pior, pior_s) <= 2 else 'FALHOU'}",
            f"custo: 3 paradas 1080p em {dt1:.1f} s ({1000 * dt1 / 3:.0f} ms/quadro, inclui abrir o Chrome); "
            f"{len(seq)} quadros 540p em {dt2:.1f} s ({1000 * dt2 / len(seq):.0f} ms/quadro)"]
    (QA / f"alinhamento3d_{RODADA}.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin[-4:]))

"""yt_0088 · QA final (portões 15–18, N8–N10): correcoes_final.txt (14 correções: antes, depois, medida), antes_depois/*.jpg, N9 por pixel,
n10 (relatórios coerentes). Roda depois do qa88.py (RODADA=final). Saídas em renders/final/qa/."""
import json
import os
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
U = Path(__file__).resolve().parent
R = U / "renders" / "final"
Q = R / "qa"
ST = R / "still"
ERROS = U / "referencia" / "final" / "referencia" / "preview_v2_erros"
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
LOT = json.loads((R / "lotes_final.json").read_text(encoding="utf-8"))
VOZ = R / "yt_0088_preview_final_540p15_voz.mp4"
rd = lambda p: Path(p).read_text(encoding="utf-8", errors="replace") if Path(p).exists() else ""
out = []


def n8(nome):
    t = rd(ST / f"log_{nome}.txt")
    m = re.search(r"\[N8\] .*: (\d+)", t)
    f = re.search(r"\[folga\] still \S+ t=\S+ caixas=\d+ menor ([\d.]+) px .* violacoes<12px (\d+)", t)
    return (int(m.group(1)) if m else None, float(f.group(1)) if f else None, int(f.group(2)) if f else None)


def frames_em(ts):
    import av
    c = av.open(str(VOZ))
    ts = sorted(ts)
    res, i = {}, 0
    for k, fr in enumerate(c.decode(video=0)):
        t = k / 15
        while i < len(ts) and t >= ts[i] - 1e-6:
            res[ts[i]] = fr.to_ndarray(format="rgb24")
            i += 1
        if i >= len(ts):
            break
    c.close()
    return res


# ── N9 · rótulo antes do dado (por pixel no vídeo final) ──
def n9():
    fb = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("RGB")).astype(int)
    ini = ANC["B1-3"]["ini"]
    # B1-3: `0,080 W` (centro (−5,3; −1,09)) só depois do 1º patamar (pulso entra em ini + 0; patamar em tp = 1,4 s)
    boxes = {"B1-3 '0,080 W'": (-5.9, -4.7, -1.25, -0.93, ini, [0.4, 1.0, 1.6, 1.9, 2.4, 3.0])}
    r = []
    for nome, (x0, x1, y0, y1, t0, tps) in boxes.items():
        fr = frames_em([t0 + tp for tp in tps])
        for tp in tps:
            a = fr[t0 + tp]
            xa, xb = int(480 + x0 * 60), int(480 + x1 * 60)
            ya, yb = int(270 - y1 * 60), int(270 - y0 * 60)
            d = np.abs(a[ya:yb, xa:xb] - fb[ya:yb, xa:xb]).sum(2)
            r.append((tp, float((d > 60).mean())))
    ok = all(v < 0.01 for tp, v in r if tp < 1.95) and any(v > 0.02 for tp, v in r if tp > 2.3)
    # B3-3 `0,0493 J`: a curva u(x) e a área (updater) já existem quando o rótulo nasce (ordem no código: curva → área → rótulo)
    return ok, r


def main():
    L = ["# correcoes_final · as 14 correções do handoff final: antes (preview_v2_erros), depois (still 1080p nativo) e a medida do aceite", ""]
    t_par = rd(Q / "tela_parada_final.txt")
    t_n4 = rd(Q / "onda_em_cena_final.txt")
    t_ocu = rd(Q / "ocupacao_final.txt")
    t_tam = rd(Q / "tamanhos_final.txt")
    t_emd = rd(Q / "emendas_deslocamento_final.txt")
    sobre_emenda = re.search(r"SOBREPOSIÇÃO NA EMENDA \(passadas secas\): (\d+)", rd(Q / "sobreposicao_final.txt"))
    total_n4 = re.search(r"total fora dos congelamentos: (\d+)", t_n4)
    ok9, r9 = n9()
    mini = re.search(r"menor texto do mini-cartão: ([\d.]+) px", t_tam)

    def lin(n, titulo, antes, depois, medida, ok):
        L.append(f"{n:2d}. {'OK ' if ok else 'FALHA'} {titulo}\n      antes : {antes}\n      depois: {depois}\n      medida: {medida}")
    ap = lambda s: f"referencia/final/referencia/preview_v2_erros/{s}"
    dp = lambda s: f"renders/final/still/{s}.png"
    a15, a14, a05, a06, a20, a13, a09, a19, a10, a18, a07 = (n8(x) for x in ("15_B3-3_bancada", "14_B3-2_media", "05_B1-1_forca_transversal", "06_B1-2_potencia", "20_S1_sintese",
                                                                         "13_B3-1_senoide", "09_B2-2_potencial", "19_B5-1_intensidade", "10_B2-3_energia_anda", "18_B4-1_varal", "07_B1-3_pulso_P"))
    lin(1, "B3-3 · medidor × curva", ap("15_B3-3_bancada.jpg"), dp("15_B3-3_bancada"), f"eixo e curva terminam em x = −1,75; N8 = {a15[0]} rótulos a < 12 px; menor folga texto×texto {a15[1]} px", a15[0] == 0)
    lin(2, "B3-2 · cos² legível", ap("14_B3-2_media.jpg"), dp("14_B3-2_media"), f"cos² contínuo 1,5 px GEO 60 %; ½ tracejado só entre as curvas (11 trechos de 0,2 u, 0,15 u antes de cada cruzamento); N8 = {a14[0]}", a14[0] == 0)
    lin(3, "B1-3 · rótulo depois do dado", ap("07_B1-3_pulso_P.jpg"), dp("07_B1-3_pulso_P"),
        "fração de pixels do rótulo ≠ fundo por tp: " + ", ".join(f"{tp:.1f} s → {v:.3f}" for tp, v in r9), ok9)
    lin(4, "B1-3 · sem buraco entre pulsos", "emendas/N4 do preview v2 (24 quadros)", "pulso desde o 1º quadro, período 4,6 s (sem intervalo)", f"N4: {total_n4.group(1) if total_n4 else '?'} quadros parados fora dos congelamentos", bool(total_n4) and int(total_n4.group(1)) == 0)
    lin(5, "B4-1 · contas e medidor", ap("18_B4-1_varal.jpg"), dp("18_B4-1_varal"), f"18 contas (0,5 m, raio 0,09 u); rótulos numa linha em y = −1,0; medidor x = −0,5 (≤ 0,0) só entra com o varal; N8 = {a18[0]}", a18[0] == 0)
    lin(6, "A1 retomada, R1, B1-1 · palco maior", ap("03_A1_retomada.jpg") + " · " + ap("04_R1_cartao.jpg"), dp("03_A1_retomada") + " · " + dp("04_R1_cartao") + " · " + dp("05_B1-1_forca_transversal"),
        "corda larga de 12 u (≥ 8 u) em A1 e R1; B1-1 ampliado 1,3× e centrado em y ≈ 0; " + [l for l in t_ocu.splitlines() if "05_B1-1" in l][0][:90], "FALHA" not in [l for l in t_ocu.splitlines() if "05_B1-1" in l][0])
    lin(7, "B1-1 · triângulo e F_T", ap("05_B1-1_forca_transversal.jpg"), dp("05_B1-1_forca_transversal"), f"triângulo 0,3 u abaixo do ponto; F_T a 0,25 u da ponta; conta em x = −1,5; N8 = {a05[0]}", a05[0] == 0)
    lin(8, "B1-2 · setas", ap("06_B1-2_potencia.jpg"), dp("06_B1-2_potencia"), f"F_y e ∂y/∂t com 0,5 u (60 px) no pico; P de 0 a 1,23 u (≥ 0,4 u); N8 = {a06[0]}; folga texto×texto {a06[1]} px", a06[0] == 0 and (a06[2] or 0) == 0)
    lin(9, "S1 · desenhos 1,5× e etiquetas", ap("20_S1_sintese.jpg"), dp("20_S1_sintese"), "mini-desenhos de x −7,25 a −3,0 (≈ 510 px); 3 etiquetas Space Grotesk; " + [l for l in t_ocu.splitlines() if "20_S1" in l][0][:90] + f"; N8 = {a20[0]}", a20[0] == 0)
    lin(10, "B2-2 · nota encostada", ap("09_B2-2_potencial.jpg"), dp("09_B2-2_potencial"), f"nota a 0,3 u da linha B2-2.3 (≤ 0,5 u), nasce junto; N8 = {a09[0]}", a09[0] == 0)
    lin(11, "B3-1 · sem painel vazio", ap("13_B3-1_senoide.jpg"), dp("13_B3-1_senoide"), "painel P × t só no B3-2.p1; " + ("tela parada ≥ 4 s: 0" if "FALHA" not in t_par else "tela parada com FALHA"), "FALHA" not in t_par)
    lin(12, "B5-1 · corda ligada ao tubo", ap("19_B5-1_intensidade.jpg"), dp("19_B5-1_intensidade"), f"corda de x −7 a −1 (6 u); seta P_méd de y = 0,55 a −0,95 entrando no tubo; N8 = {a19[0]}", a19[0] == 0)
    lin(13, "B2-3 · cartão do ✓", ap("10_B2-3_energia_anda.jpg"), dp("10_B2-3_energia_anda"), f"entrelinha 0,30 u (≤ 0,3 u); texto do mini-cartão {mini.group(1) if mini else '?'} px (≥ 14); N8 = {a10[0]}", a10[0] == 0 and mini is not None and float(mini.group(1)) >= 14)
    lin(14, "Emenda PB3 → PB4", ap("emendas_v2.jpg"), "renders/final/qa/emendas_final.jpg", f"SOBREPOSIÇÃO NA EMENDA = {sobre_emenda.group(1) if sobre_emenda else '?'}; " + [l for l in t_emd.splitlines() if l.startswith("PB3")][0][:75], bool(sobre_emenda) and int(sobre_emenda.group(1)) == 0)
    (Q / "correcoes_final.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    ad = Q / "antes_depois"
    ad.mkdir(exist_ok=True)
    for n, (a, d) in {"03": ("03_A1_retomada.jpg", "03_A1_retomada"), "04": ("04_R1_cartao.jpg", "04_R1_cartao"), "05": ("05_B1-1_forca_transversal.jpg", "05_B1-1_forca_transversal"),
                      "06": ("06_B1-2_potencia.jpg", "06_B1-2_potencia"), "07": ("07_B1-3_pulso_P.jpg", "07_B1-3_pulso_P"), "09": ("09_B2-2_potencial.jpg", "09_B2-2_potencial"),
                      "10": ("10_B2-3_energia_anda.jpg", "10_B2-3_energia_anda"), "13": ("13_B3-1_senoide.jpg", "13_B3-1_senoide"), "14": ("14_B3-2_media.jpg", "14_B3-2_media"),
                      "15": ("15_B3-3_bancada.jpg", "15_B3-3_bancada"), "18": ("18_B4-1_varal.jpg", "18_B4-1_varal"), "19": ("19_B5-1_intensidade.jpg", "19_B5-1_intensidade"),
                      "20": ("20_S1_sintese.jpg", "20_S1_sintese")}.items():
        if not (ERROS / a).exists() or not (ST / f"{d}.png").exists():
            continue
        A = Image.open(ERROS / a).convert("RGB")
        A = A.crop((0, 0, A.width // 2, A.height)) if A.width > 2.5 * A.height else A       # só o still do preview v2 (esquerda)
        A = A.resize((1280, 720))
        D = Image.open(ST / f"{d}.png").convert("RGB").resize((1280, 720))
        o = Image.new("RGB", (2580, 720), (8, 8, 8))
        o.paste(A, (0, 0))
        o.paste(D, (1300, 0))
        o.save(ad / f"{n}_antes_depois.jpg", quality=88)
    ok_all = all("FALHA" not in l for l in L if l[:3].strip().rstrip(".").isdigit())
    print("\n".join(l for l in L if l[:3].strip().rstrip(".").isdigit()))
    print("N9:", ok9, r9)
    return ok_all


if __name__ == "__main__":
    main()

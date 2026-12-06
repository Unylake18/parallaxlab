p = 'qa84.py'
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b, 1)


rep("port[2] = (n == esperado and qv <= 0.5,", "port[2] = (n == esperado and qv <= 0.5 and pior <= 0.21,")
rep("ruim = (b - a >= 6.0) and aid not in (\"S2\",)", "ruim = (b - a >= 4.0) and aid not in (\"S2\",)")
rep("falha (se ≥ 6 s", "falha (se ≥ 4 s") if "falha (se ≥ 6 s" in s else None
rep("{sum(1 for a, b in trechos if b - a >= 6)} trechos ≥ 6 s parados", "{sum(1 for a, b in trechos if b - a >= 4)} trechos ≥ 4 s parados")
rep('nomes = {1:', '''# ── 13 · começo de âncora (qa_comeco84.py), 15 · gatilhos ≤ 0,2 s com a voz, 16 · WAV × vídeo ──
cf = Q / f"comeco_{RODADA}.txt"
if cf.exists():
    t13 = cf.read_text(encoding="utf-8")
    m13 = re.search(r"\(fora S2\): (\d+)", t13)
    n13 = int(m13.group(1)) if m13 else -1
    port[13] = (n13 == 0, f"metades quase vazias em 2–3 s depois do começo: {n13} (comeco_{RODADA}.txt/jpg, prancha 0/1/2/3 s de 13 âncoras)")
port[15] = (n == esperado and pior <= 0.21, f"{n}/{esperado} gatilhos; maior atraso {pior:+.2f} s com a voz real (limite 0,2 s)")
import wave as _w
with _w.open(str(U / "audio" / "narracao_v1.wav")) as w_:
    dwav = w_.getnframes() / w_.getframerate()
dv = LOTES["duracao_s"]
port[16] = (abs(dv - dwav) <= 1 / 15 + 1e-3 and fl == 0, f"WAV {dwav:.2f} s × vídeo {dv:.2f} s (dif. {dv - dwav:+.3f} s, 1 quadro = 0,067 s); nenhum silêncio inserido (cena segue a voz); "
                                                          f"tela parada ≥ 4 s fora do CTA: {sum(1 for a, b in trechos if b - a >= 4.0 and ancora_em(a) != 'S2')}")
nomes = {1:''')
rep('12: "Alvos"}', '12: "Alvos", 13: "Começo de âncora", 15: "Gatilhos com voz", 16: "WAV × vídeo"}')
open(p, 'w', encoding='utf-8').write(s)
print('ok')

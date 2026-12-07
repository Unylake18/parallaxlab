"""yt_0091 · ocupação da faixa de baixo (y 290–490 em 540p) a cada 2 s: segundos com a faixa vazia (diferença para o fundo < 60 px)."""
import sys, av, numpy as np
from PIL import Image
bg = np.asarray(Image.open("../../assets/fisica2/fundo_fisica2_960x540.png").convert("RGB")).astype(int)
c = av.open(sys.argv[1]); vazio = []; n = 0
for i, f in enumerate(c.decode(video=0)):
    if i % 30: continue
    a = f.to_ndarray(format="rgb24").astype(int)
    d = (np.abs(a - bg).max(2) > 40)[290:490].sum()
    n += 1
    if d < 60: vazio.append(i / 15)
print([round(v) for v in vazio]); print(f"amostras {n}; faixa vazia em {len(vazio)} ({100*len(vazio)/n:.1f} %) = {2*len(vazio)} s")

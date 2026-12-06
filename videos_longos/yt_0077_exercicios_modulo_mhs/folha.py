"""folha de quadros: python folha.py LOTE saida.jpg t1 t2 …"""
import sys, av
from PIL import Image
L, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
c = av.open(f"media_{L}/videos/cena/540p15/{L}.mp4"); q = {round(t*15): i for i, t in enumerate(ts)}
o = Image.new("RGB", (960*2, 540*((len(ts)+1)//2)))
for k, f in enumerate(c.decode(video=0)):
    if k in q: o.paste(f.to_image(), (960*(q[k] % 2), 540*(q[k]//2)))
    if k > max(q): break
o.save(out, quality=88)

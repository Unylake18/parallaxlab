import sys, av, numpy as np
from PIL import Image
c=av.open(sys.argv[1]); prev=None; mv=[]
for fr in c.decode(video=0):
    g=np.asarray(fr.to_image().convert('L').resize((240,135),Image.BILINEAR),dtype=np.float32)
    if prev is not None: mv.append(float(np.abs(g-prev).mean())>0.02)
    prev=g
mv=np.array(mv); i=0; out=[]
while i<len(mv):
    j=i
    while j<len(mv) and mv[j]==mv[i]: j+=1
    if (j-i)>=int(sys.argv[2] if len(sys.argv)>2 else 15): out.append(("MOV" if mv[i] else "par", round(i/15,1), round(j/15,1)))
    i=j
print(out)

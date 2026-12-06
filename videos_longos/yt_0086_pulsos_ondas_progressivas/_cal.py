import av, numpy as np, json
from PIL import Image
V='renders/final/yt_0086_preview_final_540p15.mp4'
A=json.load(open('ancoras.json',encoding='utf-8'))['ancoras']['B3-3']['ini']
c=av.open(V); fps=15
want={int((A+30)*fps), int((A+60)*fps)}
for i,fr in enumerate(c.decode(video=0)):
    if i in want:
        Image.fromarray(fr.to_ndarray(format='rgb24')).save(f'_f_b33_{i}.png')
    if i>max(want): break
im=np.array(Image.open(f'_f_b33_{int((A+30)*fps)}.png')).astype(int)
sx=lambda u:480+60*u; sy=lambda u:270-60*u
r=im[int(sy(2.4)):int(sy(0.9)), int(sx(-6.2)):int(sx(-2.0))]
for th in (30,45,60):
    print(th, (((r[...,0]-r[...,2])>th)&(r[...,0]>r[...,1])).sum())

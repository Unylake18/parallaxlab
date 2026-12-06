"""frames de um lote 540p: python fr.py LOTE ANCORA f1 f2 f3 f4 -> renders/final/qa/fr_<ANCORA>.jpg (frações da âncora; ancoras.json estimado)"""
import json, sys, av
from pathlib import Path
from PIL import Image
U=Path(__file__).resolve().parent
L,A=sys.argv[1],sys.argv[2]; fr=[float(x) for x in sys.argv[3:]]
an=json.load(open(U/'ancoras.json',encoding='utf-8'))['ancoras']
lot={'PB1':'B1-1','PB2':'B2-1','PB3':'B3-1','PB4':'B4-1','PB5':'B5-1','PS':'S1','PA':'A1','PH':'H1'}[L]
off=an[lot]['ini']; a=an[A]
ts=[a['ini']-off+(a['fim']-a['ini'])*f for f in fr]
c=av.open(str(U/f'media_{L}/videos/cena/540p15/{L}.mp4')); st=c.streams.video[0]
want=[int(t*15) for t in ts]; got={}
for i,f in enumerate(c.decode(video=0)):
    if i in want: got[i]=f.to_image().convert('RGB')
    if i>max(want): break
n=len(want); W=Image.new('RGB',(960*2,540*((n+1)//2)))
for k,i in enumerate(want): W.paste(got[i],((k%2)*960,(k//2)*540))
out=U/'renders/final/qa'/f'fr_{A}.jpg'; W.save(out,quality=88); print(out,[round(t,1) for t in ts])

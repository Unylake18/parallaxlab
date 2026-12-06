import json,re,difflib
t=re.findall(r"\w+",open('texto_narracao.txt',encoding='utf-8').read().lower())
s=re.findall(r"\w+",json.load(open('transcricao_stt.json',encoding='utf-8'))['text'].lower())
sm=difflib.SequenceMatcher(a=t,b=s,autojunk=False)
print('razao',round(sm.ratio(),3))
for op,a1,a2,b1,b2 in sm.get_opcodes():
    if op!='equal': print(op,' '.join(t[a1:a2]),'|',' '.join(s[b1:b2]))

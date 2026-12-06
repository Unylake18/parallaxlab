import json,subprocess,sys,itertools
def run(c,el0,D0,tx,ty):
    q=[{"spec":{"c":c,"tw":3.0,"el":el0,"el0":el0,"tr":None,"D0":D0,"tela0":[tx,ty]},"out":"teste/t.png"}]
    json.dump({"w":1920,"h":1080,"sempre":True,"quadros":q,"pontos":"teste/pts.json"},open("teste/plano_t.json","w"))
    subprocess.run(["node","r89.js","teste/plano_t.json"],capture_output=True)
    return json.load(open("teste/pts.json"))["t.png"]
c=sys.argv[1]; el0=float(sys.argv[2]); D0=float(sys.argv[3]); tx=float(sys.argv[4]); ty=float(sys.argv[5])
p=run(c,el0,D0,tx,ty)
for k in ("c00","c10","c01","c11"): print(k,[round(v,1) for v in p[k]])

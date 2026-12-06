import zipfile, os

Z = 'renders/yt0079_avaliacao_final.zip'
inc = []
for f in os.listdir('.'):
    if f.endswith(('.py', '.md', '.json', '.sh', '.srt', '.png')) and os.path.isfile(f) and os.path.getsize(f) < 3e6:
        inc.append(f)
for r, d, fs in os.walk('renders/final/qa'):
    for f in fs:
        inc.append(os.path.join(r, f))
for r, d, fs in os.walk('threejs'):
    d[:] = [x for x in d if x not in ('node_modules', 'frames', 'cache')]
    for f in fs:
        p = os.path.join(r, f)
        if f.endswith(('.html', '.js', '.json', '.py', '.mjs')) and os.path.getsize(p) < 2e6:
            inc.append(p)
inc += ['renders/master_540p_para_avaliar.mp4', 'renders/final/yt_0079_preview_final_540p15.mp4']
inc += [os.path.join('referencia', f) for f in os.listdir('referencia') if f.endswith('.md')]
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in sorted(set(inc)):
        if os.path.exists(p):
            z.write(p, p.replace(chr(92), '/'))
print(round(os.path.getsize(Z) / 1e6, 1), 'MB')

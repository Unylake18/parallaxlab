# Atlas Parallax Lab (fonte)

Fonte da página do atlas publicada em https://claude.ai/artifact/TFdJzpBzZSEbuvUeHUng2j.
A página é gerada; não edite `docs/mapa_interativo/mapa_parallax_lab.html` à mão.

```
atlas/
  atlas.py              valida os dados e gera a página
  dados/ordem.json      ordem das disciplinas (trilhas) e dos planos
  dados/disciplinas/    um JSON por disciplina: blocos, módulos, tópicos, pré-requisitos e plano de vídeos
  dados/videos.json     vídeos registrados (id, módulo interno, situação, formato, tópicos)
  dados/marcacoes_banco.json  fotografia das marcações feitas pelo botão "Marcar vídeos" (ainda não incorporadas)
  pagina/               estrutura.html, estilo.css e app.js (com __DATA__ e __PLANS__ preenchidos no build)
  testes/fumaca.js      teste no navegador (1280 e 390 px) com o banco simulado
```

## Uso

```
uv run python atlas/atlas.py             # valida e gera docs/mapa_interativo/mapa_parallax_lab.html
uv run python atlas/atlas.py --validar   # só valida
node atlas/testes/fumaca.js              # precisa de playwright + chromium
```

O build para com erro quando há módulo repetido, módulo pré-requisito de si mesmo, vídeo apontando para
módulo inexistente, situação ou formato inválido, plano de módulo inexistente, `ok` com vídeo que não está
em `videos.json` ou reaproveitamento (`r`/`u`) quebrado. Avisos (ciclo no texto de pré-requisitos, tópico
que não marca nada) só são listados.

## Campos

- Módulo: `id` interno (ex.: `10.12`, `EM 2.2`), `disp` = número exibido (ex.: `3.12`), `topics`, `f` (pré-requisitos, pontes, âncora, observação).
- Plano (`plano.<disp>`): `t` = vídeos de teoria (texto, `{t, d}`, `{t, d, ok: yt_NNNN}` ou reaproveitamento `{t, r: '3.12-T1', u: '10.12', d}`), `e` = nº de exercícios, `ed` = conteúdo de cada exercício.
- Vídeo: `id`, `t` título, `m` módulo interno, `s` entregue|producao, `k` longo|curto, `c` tópicos cobertos (`#i`, código da seção ou `all`).

## Origem

Extraído byte a byte da versão 53 publicada (2026-11-27): o build reproduz o HTML idêntico.
Próximas etapas (roteiro do atlas): IDs estáveis por vídeo (`atlas_id`) nas fichas, status calculado das
fichas e de `videos/entregas_registro.json`, estado "publicado" e GitHub Action com validação e testes.

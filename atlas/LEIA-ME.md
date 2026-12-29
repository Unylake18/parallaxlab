# Atlas Parallax Lab (fonte)

Fonte da página do atlas publicada em https://claude.ai/artifact/TFdJzpBzZSEbuvUeHUng2j.
A página é gerada; não edite `docs/mapa_interativo/mapa_parallax_lab.html` à mão.

```
atlas/
  atlas.py              valida os dados e gera a página
  dados/ordem.json      ordem das disciplinas (trilhas) e dos planos
  dados/disciplinas/    um JSON por disciplina: blocos, módulos, tópicos, pré-requisitos e plano de vídeos
  dados/videos.json     vídeos registrados (id, módulo interno, situação, formato, tópicos)
  dados/marcacoes_banco.json  marcações do botão "Marcar vídeos" ainda não incorporadas (--incorporar)
  dados/ids_retirados.json    atlas_id que não podem voltar a ser usados
  IDS.md                gerado: vídeos longos × atlas_id e módulos × ID interno
  pagina/               estrutura.html, estilo.css e app.js (com __DATA__ e __PLANS__ preenchidos no build)
  testes/fumaca.js      teste no navegador (1280 e 390 px) com o banco simulado
  testes/test_atlas.py  regras (status do repo, atlas_id, marcações): python -m unittest atlas/testes/test_atlas.py
```

## Uso

```
uv run python atlas/atlas.py             # valida e gera docs/mapa_interativo/mapa_parallax_lab.html
uv run python atlas/atlas.py --validar   # só valida
uv run python atlas/atlas.py --emitir-ids   # dá atlas_id a vídeos novos do plano
uv run python atlas/atlas.py --incorporar   # aplica marcacoes_banco.json aos dados-base
node atlas/testes/fumaca.js              # precisa de playwright + chromium
```

O build para com erro quando há módulo repetido, módulo pré-requisito de si mesmo, vídeo apontando para
módulo inexistente, situação ou formato inválido, plano de módulo inexistente, `ok` com vídeo que não está
em `videos.json` ou reaproveitamento (`r`/`u`) quebrado. Avisos (ciclo no texto de pré-requisitos, tópico
que não marca nada) só são listados.

## Campos

- Disciplina: `enfoque` (opcional) = tom e rigor da disciplina; aparece no topo dela e entra no prompt de cada vídeo.
- Módulo: `id` interno (ex.: `10.12`, `EM 2`, um módulo por capítulo do Griffiths), `disp` = número exibido (ex.: `3.12`), `topics`, `f` (pré-requisitos, pontes, âncora, observação).
- Plano (`plano.<disp>`): `t` = vídeos de teoria (`{t, d, a}`, `{t, d, a, ok: yt_NNNN}` ou reaproveitamento `{t, r: '3.12-T1', u: '10.12', d}`), `e` = nº de exercícios, `ea` = atlas_id dos exercícios, `ed` = conteúdo de cada exercício, `x` = exercícios com vídeo (`{t, ok}`).
- Vídeo: `id`, `a` atlas_id (longos), `t` título, `m` módulo interno, `s` entregue|producao, `k` longo|curto, `c` tópicos cobertos (`#i`, código da seção ou `all`).

## Status vindo do repositório

O build aplica por cima dos dados-base o que o repositório sabe (desligue com `--sem-repo`):

| Sinal no repositório | Situação no atlas |
| --- | --- |
| pasta `videos_longos/yt_*` ou `videos/vid_*` com `ficha.md` | em produção |
| `situacao: entregue` na ficha (o `videos/entregar.py` grava) ou entrada em `videos/entregas_registro.json` | entregue |
| `publicado: AAAA-MM-DD https://youtu.be/...` ou `situacao: publicado` | entregue + selo "no ar" |
| `divulga: yt_NNNN` na ficha de um curto | curto ligado ao longo |
| `fase: pauta` / `roteiro` / `preview` / `voz` / `final` | etapa mostrada em "Em produção agora" (só enquanto em produção) |
| `atlas_id:` na ficha | liga ao vídeo do plano (cria o vídeo no atlas se não existir) |

Só avança: se o atlas já diz "entregue" e o repo diz "em produção", vale "entregue" (o repo pode estar
atrasado em relação ao PC). Para voltar uma situação, edite `dados/videos.json`. Na página, o dono também
marca "no ar" colando o link do YouTube no botão "Marcar vídeos". Longo no ar sem curto de divulgação gera aviso.

Depois de `videos/entregar.py vid_NNNN` (sem `--dry-run`) a ficha ganha `situacao: entregue` e o atlas é
regerado. A GitHub Action `.github/workflows/atlas.yml` roda as regras, o build, confere que a página gerada
está no commit e faz o teste de fumaça.

## Marcação automática na entrega

Na entrega de um longo, o `videos/entregar.py` chama `atlas/marcar.py`, que acha a posição do vídeo no plano (pelo `yt`
reservado) e guarda em `fila_marcacoes.json` (local, fora do Git) a gravação para a coleção `status` do banco da página. O
Claude Code grava com a ferramenta de banco do Artifact e tira da fila com `marcar.py --ok yt_NNNN`. O que não for gravado
continua na fila e reaparece na entrega seguinte. A página recalcula na hora feitos, custo e a ordem de Prioridade
(`dados/prioridade.json` guarda só as notas fixas, a rotação e as regras; o próximo EP. e o "em produção" vêm das marcações). Curtos não têm posição no plano: ficam só na ficha e no
atlas gerado.

## Calendário de postagens

Fica no fim do Início. `dados/calendario.json` guarda a data de início, quantos episódios já estavam no ar nessa data
(`postados`), a disciplina de cada dia da semana (`grade`, 0 = domingo; `ate` = último EP. antes de passar para a próxima
da lista) e exceções por data (vazio = sem postagem). A página distribui os episódios em ordem e supõe que cada dia foi
cumprido. Em "Marcar vídeos", o dono pode pular um dia: o episódio vai para a próxima vaga da disciplina. Os dias pulados
ficam no banco, no documento `status/calendario`.

## Ferramentas do canal (Fase 3)

- **Ritmo de entregas** (Visão geral): entregas por semana nas últimas 8 semanas, média das últimas 4 e previsão
  de término por disciplina no ritmo atual. Usa a data de entrega `d` de cada vídeo: `situacao: entregue AAAA-MM-DD`
  na ficha (o `entregar.py` grava), a data da marcação na página ou, para o histórico, a data em que o atlas
  registrou a entrega (`da: true` = aproximada).
- **Texto para o YouTube e o que pode citar** (botão no popover de "Marcar vídeos"): para cada vídeo do plano,
  lista os vídeos anteriores do módulo e dos pré-requisitos que já estão no ar (pode citar) e os entregues sem
  link (não citar até publicar), e monta a descrição: o que o vídeo trata, "Assista antes" com links, anterior e
  próximo da trilha que já estão no ar. Sem emojis.

## atlas_id

Prefixo da disciplina (F1–F4, EM, C1–C4, AL, EDO, EDP, MA, MQ, FE, FM1–FM3, GT, FC, MS, GA, PE) + número exibido do
módulo + `T`/`E` + nº. Na primeira emissão o nº é a posição no plano (igual à chave das marcações da página).
Depois disso nunca muda: vídeo novo recebe o próximo nº livre, vídeo removido vai para `ids_retirados.json`.
As fichas dos longos levam `atlas_id:` logo depois de `formato:`; o build confere.

## Origem

Extraído byte a byte da versão 53 publicada (2026-11-27): o build reproduz o HTML idêntico.
Em 2026-11-28: atlas_id emitidos (1.045 vídeos planejados) e as 10 marcações do banco incorporadas aos dados-base.
Em 2026-11-28 (Fase 2): status calculado do repositório, selo "no ar" com link do YouTube, curto de
divulgação ligado ao longo, gancho no `entregar.py` e GitHub Action.

## Prompt de cada vídeo

Cada item do plano (teoria e exercícios; os reaproveitados não) tem o botão "Copiar prompt do vídeo". Ele abre um
diálogo com o prompt completo para colar no Claude, no GPT ou no Gemini: o vídeo (código, módulo, tópicos, pergunta-âncora,
pré-requisitos com nome), o lugar dele no módulo e o que já existe, o que pode ser citado (só o que está no ar), as regras do canal
(tela × voz, conta inteira, caneta, cores, fundo, 3D em Three.js, narração com audio tags) e o fluxo (proposta → quadros-alvo →
handoff v1 do preview → correções → narração para refino → handoff final). O seletor escolhe a etapa a pedir agora. O texto das
regras e das etapas está em `PM_REGRAS`, `PM_ETAPAS` e `PM_FORMATO` (`pagina/app.js`); mudou a regra do canal, muda lá.

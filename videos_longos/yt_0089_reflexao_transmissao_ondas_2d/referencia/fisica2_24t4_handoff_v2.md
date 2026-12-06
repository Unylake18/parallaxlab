# HANDOFF v2 · yt_0089 · FÍSICA II · EP. 17 · Reflexão, transmissão e ondas em 2D · PREVIEW

> **v2 = v1 + refino externo filtrado** (2026-12-05). Este handoff substitui o v1 por inteiro; ainda é o handoff do **preview v1** (nada foi renderizado antes). O que mudou está no §10, para quem já tinha lido o v1.

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_24t4_handoff_v2_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração v2 (`referencia/fisica2_24t4_narracao_v2.md`, igual à fala da proposta §(b)) só serve para marcar gatilhos e tempos. A voz vem no HANDOFF FINAL, depois do preview aprovado e da narração refinada. Exceção: stills nativos 1920×1080 só para o QA (§6).
> **Números:** `yt_0089` · **FÍSICA II · EP. 17** (provisórios; irmãos: 2.4-T1 = yt_0086 · EP. 14, 2.4-T2 = yt_0087 · EP. 15, 2.4-T3 = yt_0088 · EP. 16, 2.4-T5 = yt_0090 · EP. 18). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **17:50** de fala (3.211 palavras a 3 palavras/s, **102 gatilhos**, 18 âncoras; fala v2). É estimativa, **não** alvo: não acelere a escrita, não tire degrau, não estique cena.
> **3D:** **um aparelho Three.js** (campo de altura da cuba de ondas) usado em **duas** âncoras: B3-1 (uma fonte, depois régua) e B3-5 (duas fontes). Todo o resto é Manim 2D.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0089_*`:
   - se não existe, crie `videos_longos/yt_0089_reflexao_transmissao_ondas_2d/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0089_reflexao_transmissao_ondas_2d/referencia/` só o que faltar.
4. **Padrão da Física II:** `assets/fisica2/` e a seção "Série Física II · Oscilações e Ondas" de `docs/padrao_video_longo.md` devem existir (use `aplicar_fundo_fisica2`). Só se tiverem sumido, use `referencia/padrao_fisica2/fundo_oficial/` dentro da unidade e anote. Nunca crie nada global.
5. **Kit da série (copie; não altere as unidades de origem):**
   - corda de contas vista de cima, mão, caneta, coluna, mini-cartão, painéis com cursor: parta do **yt_0087** (EP. 15) se existir; senão do **yt_0086** (EP. 14); senão do **yt_0084**. A corda da bancada é a mesma dos EP. 14 e 15.
   - **Three.js:** parta de `videos_longos/yt_0016_sistemas_momento/threejs/` (ou `yt_0015_momento_impulso/threejs/`): render por quadro com câmera controlada + `timeline.json`.

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", Three.js).
2. `referencia/fisica2_24t4_reflexao_transmissao_2d_proposta_v2.md` §(b): âncoras, **Tela**, **Coluna** (o texto exato de cada linha), **Palco** e fala; §(g): camada Three.js.
3. `referencia/fisica2_24t4_gatilhos_v2.md` (+ `fonte/gatilhos_v2.json`): **tabela canônica negrito → gatilho** (102 linhas). Um negrito pode disparar uma linha da coluna (`B2-4.3`), um evento de palco (`B2-4.p1`) ou os dois (`B3-2.3 + B3-2.p2`).
4. `referencia/quadros_alvo_v2/`: **posição, tamanho e cor**. 22 jpg 1920×1080 (v2: os 8 erros de desenho da v1 corrigidos, ver §10), `00_folha_contato_v2.jpg` e o gerador `qa24t4.py` + `base24.py` (matplotlib em unidades do Manim, curvas pelas fórmulas exatas). Se proposta e `qa24t4.py` divergirem numa **posição**, vale o `qa24t4.py` (§4.1). Se divergirem no **texto** de uma linha da coluna, vale a proposta (alguns alvos abreviam a linha). Os quadros 13 e 19 são amostra em mplot3d do que o Three.js faz.
5. Proposta §(c): **matemática**, conferida em `referencia/verificacao/verifica_24t4.py` → `saida.txt` (sympy + numpy + scipy, **83/83**).
6. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: fundo, paleta, cabeçalho.
7. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| Texto da coluna | proposta §(b) |
| O que se fala, a ordem e o momento | narração v2 + tabela de gatilhos v2 |
| Aparência e posição | alvos v2 (`qa24t4.py`) |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0089_reflexao_transmissao_ondas_2d/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`PB2`** (B2-1 a B2-6): calibra fundo, caneta, coluna em x = 0,6, o **palco da emenda** (duas cordas de espessuras diferentes, solução exata), a mão, o painel em t, a barra de 9 partes. Alvos 07–12.
   2. **`PB1`** (B1-1, B1-2): parede, corda de mentira, haste com anel, zoom da tangente. Alvos 05–06.
   3. **`PB3`** (B3-2, B3-3, B3-4): cuba vista de cima no Manim (anéis, setor, figura do espaço, frentes retas, reflexão, refração). Alvos 15–18.
   4. **`T3D`** (Three.js: cuba) + **B3-1** e **B3-5** (Three.js como fundo da cena, Manim por cima). Alvos 13, 14, 19, 20.
   5. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2). Alvos 01–04, 21, 22.
   6. Por último: `montar.py`, `qa_emendas89.py`, `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3 (B3-1 do T3D entra antes do B3-2; B3-5 depois do B3-4), PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real** (por exemplo, Three.js sem Chromium): não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, bloom, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Corda viva:** sempre que a corda estiver na tela, ela anda pela fórmula exata da âncora (§3), em 1×. "Congelar" (H.p2, B2-5.p2) é gatilho explícito; fora dele, a corda anda. A senoide que vem da mão nasce com a frente saindo inclinada (fórmula da mão no §3) e a corda reta na frente dela, **sem degrau vertical**.
   - **Água viva:** na cuba (Manim ou Three.js), as frentes andam na velocidade da cena (câmera lenta 10× indicada na legenda: 0,30 m/s real ⇒ 0,030 m/s na tela; a 1 u = 3,0 cm isso é 1 u/s).
   - **Gráfico nasce com o tempo ou com o cursor:** o painel do B2-2 e as hipérboles do B3-5 são traçados por cursor. Nada pronto no 1º quadro da âncora.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (palco da emenda do B2-1 ao B2-4, ρ e τ emoldurados no slot de cima do fim do B2-4 ao fim do B2-6, mini-cartão) fica parado no mesmo lugar e não pisca.
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de painéis e emendas em cruzamentos inteiros (1 u = 120 px); nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos 16 px; mini-cartão e legendas de ampliação ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib. Eles fixam **o quê, onde e de que cor**, não o acabamento. Use a liberdade para deixar cada representação melhor que nos alvos:
- **Desenho dos objetos:** contas e fio das três cordas (bancada, pesada, leve: a espessura é a única pista da massa, deixe isso claro e elegante), o nó da emenda, a parede hachurada, a haste com o anel, a mão, a placa de vidro translúcida, a parede da cuba, as fontes (pinos) e a régua.
- **Zooms:** o círculo do nó (B2-1) e o da tangente no anel (B1-2): borda fina, fundo levemente mais escuro, setas finas.
- **Cuba no Manim:** cristas como traços laranja contínuos e vales tracejados finos (como diz a convenção), raios lima finos, arcos âmbar finos, pontinhos dos pés das cristas correndo pela parede (B3-3).
- **Three.js:** material da água translúcido e suave (laranja `#D2823A`, escuro no vale, claro na crista), malha fina sem serrilhado, iluminação simples, bordas da cuba GEO; câmera só faz o movimento escrito (sobe da vista baixa para a de cima, sem girar).
- **Animação:** easing, ritmo dos cursores, a divisão do pulso na emenda, o voo das 9 partes da barra de potência, o congelar/descongelar do gancho.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos para respirar, sem sobreposição.

O que **não** muda: física e números (§3), posições do §4.1, coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira na caneta e a lista do §8. Registre no relatório o que você melhorou.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 17 min, 960×540, 15 fps) | `renders/v1/yt_0089_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros do Three.js (540p, PNG) + `timeline.json` | `threejs/out_540/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 22 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento3d_v1.txt`, `fisica_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0089_reflexao_transmissao_ondas_2d/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k89.py                   (kit: corda vista de cima com contas e ampliação, três espessuras; emenda; parede;
                            haste com anel; mão; solução exata pulso/senoide na emenda; zooms circulares;
                            cuba vista de cima (anéis, frentes retas, raios, normais, arcos); barra de potência;
                            caneta, coluna, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1, PB2, PB3 com B3-1/B3-5, PS)
  threejs/                 (cuba: cena, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa89.py · qa_emendas89.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 17**
# REFLEXÃO, TRANSMISSÃO E ONDAS EM 2D
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T4 (teoria)
referencia: Moysés vol. 2 §5.6 (p. 112–114) e Problemas 11–12 do cap. 5 (p. 121), §6.5–6.8 (p. 138–147); Sears vol. 2 §15.5 (Ex. 15.5), §15.6, Q15.11, §16.6; Feynman vol. 1 §26-2, §29-4/5 (consulta)
3d_threejs: cuba de ondas (campo de altura): B3-1 uma fonte → régua; B3-5 duas fontes (câmera baixa → de cima)
solido_3d: nenhum do arsenal Blender (geometria nova simples: campo de altura)
valores: corda F_T = 2,0 N, μ₁ = 2,0 kg/m, v₁ = 1,0 m/s, Z₁ = 2,0 kg/s; pesada μ₂ = 8,0 (v₂ 0,50, Z₂ 4,0, ρ −1/3, τ 2/3); leve μ₂ = 0,50 (v₂ 2,0, Z₂ 1,0, ρ +1/3, τ 4/3); mão f = 0,50 Hz, A = 5,0 cm; cuba f = 5,0 Hz, v₁ 0,30 m/s, λ₁ 6,0 cm, v₂ 0,15 m/s, λ₂ 3,0 cm, θ₁ 30°, θ₂ ≈ 14°; duas fontes d = 12 cm, P a 15,0/18,0 cm
## Estado
(uma linha por lote)
```

## 3. Física e números (congelados)

- **Corda da bancada:** deitada numa mesa lisa, **vista de cima**. F_T = 2,0 N, μ₁ = 2,0 kg/m ⇒ v₁ = 1,0 m/s, **Z₁ = √(F_T μ₁) = 2,0 kg/s**. Mesma tensão nas cordas novas:
  - **pesada:** μ₂ = 8,0 kg/m ⇒ v₂ = 0,50 m/s, Z₂ = 4,0 kg/s, **ρ = −1/3, τ = 2/3**, λ₂ = 1,0 m;
  - **leve:** μ₂ = 0,50 kg/m ⇒ v₂ = 2,0 m/s, Z₂ = 1,0 kg/s, **ρ = +1/3, τ = 4/3**, λ₂ = 4,0 m.
  - Potência: **1/9 volta, 8/9 passa** nas duas. P̄ da mão = ½·2,0·π²·0,050² ≈ 0,025 W.
- **Emenda em x = 0 (metros), corda 1 em x < 0, corda 2 em x > 0, "cordas longas" (sem reflexão nas pontas da tela).**
  - **Pulso** (gaussiano, A₀ = 0,050 m, largura L = 0,35 m) que chega ao nó em t = 0:
    - x < 0: `y = A₀·exp(−((x − v₁t)/L)²) + ρ·A₀·exp(−((−x − v₁t)/L)²)`
    - x > 0: `y = τ·A₀·exp(−(((v₁/v₂)·x − v₁t)/L)²)` (largura na corda 2 = L·v₂/v₁: 0,70 m na leve, 0,175 m na pesada)
  - **Senoide** (B2-3, B2-4; regime depois que a frente passa):
    - x < 0: `y = A₀[cos(k₁x − ωt) + ρ·cos(k₁x + ωt)]`
    - x > 0: `y = τ·A₀·cos(k₂x − ωt)`; ω = π rad/s, k₁ = π rad/m, k₂ = ω/v₂.
    - No B2-3 a senoide entra pela borda esquerda e a frente chega ao nó em t = 0; antes disso a corda à direita está reta; a refletida nasce no nó e anda para a esquerda a v₁ (só existe para x > −v₁t).
- **Pontas (B1):** `y = f(x − vt) − f(−x − vt)` (presa) e `y = f(x − vt) + f(−x − vt)` (solta), com f = o pulso gaussiano acima e x = 0 na ponta (x < 0 é a corda real). O anel sobe a **2A** no instante do encontro. A **corda de mentira** (tracejada GEO) é o espelho da solução real, `y(−x, t)` para x > 0 (o mesmo par de pulsos visto do outro lado): ela continua a corda real **sem quina** na parede/anel e, no B1-2, chega ao anel também com 2A.
- **Mão (B2-2, B2-6):** `y(u, t) = A₀ sen(ω(t − u/v₁))` para 0 ≤ u ≤ v₁t e y = 0 adiante (u = distância à mão): a frente sai da mão com inclinação, **sem degrau vertical**; `F_mão = Z₁·v_y` (as duas curvas coincidem no painel com a escala da curva azul ajustada: F_mão,máx = Z₁ωA₀ ≈ 0,31 N, v_y,máx = ωA₀ ≈ 0,157 m/s; o painel começa em t = 0 com v_y = ωA₀cos(ωt)). Potência instantânea P = Z₁v_y² (a barrinha ciano enche quando a mão passa pelo meio).
- **Cuba:** f = 5,0 Hz; água funda v₁ = 0,30 m/s, λ₁ = 6,0 cm; água rasa (placa de vidro) v₂ = 0,15 m/s, λ₂ = 3,0 cm. Reflexão θ′₁ = θ₁ = 30°; refração sen θ₂ = 0,25 ⇒ θ₂ ≈ 14,5° (tela: `≈ 14°`). Pés das cristas na fronteira a cada **λ₁/sen θ₁ = λ₂/sen θ₂ = 12 cm** (4 u a 1 u = 3,0 cm).
  - **Reflexão (B3-3), fase das cristas:** incidente com raio a −60° do eixo x: cristas em `x·cos60° − y·sen60° = mλ + 0,3`; refletida com raio a +60°: `x·cos60° + y·sen60° = mλ + φ_r` com **φ_r = 0,3 + 2·y_parede·sen60°** (y_parede = −2,2 u). Só assim as duas famílias se encontram **nos mesmos pés** sobre a parede (x = 4m − 3,21 u: −7,21 e −3,21 dentro do quadro). A v1 tinha φ_r = 0,3 e os pés não casavam.
  - **Campo da fonte:** `cos(k·r − ωt)/√(max(r, r₀)/r_ref)`: o r₀ (anti-singularidade) entra **só no denominador**, nunca dentro do cosseno (a v1 deslocava a fase).
  - **Uma fonte:** y = (a/√r)·cos(kr − ωt), frente em r = v₁t (água lisa fora dela).
  - **Duas fontes em fase**, d = 12 cm = 2λ₁: linhas paradas Δr = ±3,0 e ±9,0 cm (hipérboles com focos nas fontes, semieixo |Δr|/2); crista com crista em Δr = 0 e ±6,0 cm. P com r₁ = 15,0 cm, r₂ = 18,0 cm (Δr = 3,0 cm = λ/2): no quadro de cima (1 u = 4,0 cm, fontes em (−5,5; −2,2) e (−2,5; −2,2)) **P fica dentro**, em **(−5,03; 1,52) u**, exatamente sobre a hipérbole Δr = +3,0 cm (conferido no `verifica_24t4.py`). Sem legenda de desculpa.
- **Espalhamento:** plano I = P/(2πr), A ∝ 1/√r; espaço I₁/I₂ = r₂²/r₁²; sirene 0,250 W/m² a 15,0 m → 0,010 W/m² a **75,0 m**.
- **CTA:** grupo de ondas em água funda, cristas a v_φ, envoltória a v_g = v_φ/2 (só desenho, sem número).
- **Escalas de desenho** (legenda GEO 14 px sempre que a corda ou a cuba estiver na tela):

| Onde | Escala |
|---|---|
| H1 | 1 u = 0,35 m; corda de −6,5 a +6,5 u, emenda em x = 0, eixo y = 0,1; deslocamento 22,9 u/m ⇒ `DESLOCAMENTO AMPLIADO 8×`; contas a cada 0,10 m |
| Palco padrão (A1, R1, B1, B2-1, B2-3, B2-4) | 1 u = 0,667 m; corda de −7,0 a −1,0 u, eixo y = 1,5; emenda em x = −4,0 u; 15 u/m ⇒ `AMPLIADO 10×`; contas a cada 1/6 m. B1: parede/haste em x = −2,5 u |
| B2-2 | mão em x = −6,4 (as setas F_mão e v_y cabem à esquerda dela), corda até −1,0, eixo 1,5; painel com origem (−7; −2), 1 u = 1 s |
| B2-5, faixa de baixo do B2-6 | 1 u = 0,435 m; corda de −6,76 a −0,32 u, emenda em −4,0; 11,5 u/m ⇒ `AMPLIADO 5×`; faixas com eixo 2,0 e −0,6 (B2-6: mão em cima com eixo 2,0 e 12 u/m; emenda embaixo com eixo −0,9) |
| B3-1 (de cima) | 1 u = 6,0 cm (λ₁ = 1 u) |
| B3-2 | esquema sem escala (anéis a cada 0,4 u até 2,8 u) |
| B3-3, B3-4 | 1 u = 3,0 cm (λ₁ = 2 u, λ₂ = 1 u) |
| B3-5 (de cima) | 1 u = 4,0 cm (d = 3 u, λ₁ = 1,5 u) |

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §(b). Pontos que mudam a implementação:

- **H1:** o pulso entra pela esquerda a 1,0 m/s (seta violeta embaixo), chega à emenda (**H.p1**) e se divide pela fórmula exata. **H.p2 congela** em t = 0,70 s depois do choque: refletido centrado em −0,70 m (x = −2,0 u), transmitido em +1,40 m (x = +4,0 u). Medidas: linha de base GEO tracejada sob cada pulso e seta dupla vertical do eixo até a crista (`1,7 cm` laranja-claro acima do refletido; `6,7 cm` laranja-escuro dentro da corcova do transmitido). Coluna centrada em (0; −2,5), uma linha por vez; H.4 `QUEM DECIDE O QUE VOLTA E O QUE PASSA?` nasce ali e sobe para (0; 3,05), onde fica até o fim do H1 (alvo 01 = depois do H.3, antes do H.4).
- **A1:** título padrão do template (logo, `BEM-VINDOS…`, `FÍSICA II · EP. 17` turquesa, título, `NESTE VÍDEO…`). Retomada no palco padrão sem emenda: **A.p1** dois pulsos se cruzam (um de cada lado, o da direita invertido e menor); as formas tracejadas laranja-claro/laranja-escuro só enquanto se sobrepõem (alvo 03).
- **R1:** cartão `ENSINO MÉDIO` grande, canto superior esquerdo em (0,6; 2,0), escala 1,3; à esquerda, um pulso pequeno indo e voltando de uma parede (ilustração). **R.4** o cartão encolhe para o mini-cartão (escala 0,8) com `POR QUÊ? E QUANTO VOLTA?` GEO pequeno embaixo. **Plano do mini-cartão (v2):** dois slots fixos, nunca sobre a coluna nem sobre o palco.
  - **Slot direito** (x de 4,3 a 7,74; topo −1,5): **R1** e **B3-4**.
  - **Slot esquerdo** (x de −7,3 a −3,86; topo −1,75): **B1-1, B1-2, B2-3, B2-5** (a coluna desce até −2,0/−2,5 na direita).
  - **✓ quando a regra é provada:** linha 1 no **B1-1.6**, linha 2 no **B1-2.5**, linha 3 no **fim do B2-3**; no B2-5 os ✓ 1 e 2 reacendem (60 → 100 %) no B2-5.6 e no B2-5.7; no B3-4 o ✓ 3 reacende no B3-4.2.
  - Entre âncoras com o mesmo slot (B1-1 → B1-2) ele fica parado; trocando de slot ou com âncora sem cartão no meio, sai (FadeOut 0,4 s) e volta. Fora dessas âncoras, não está na tela.
- **B1-1:** corda real de −7,0 a −2,5 u, parede GEO hachurada em x = −2,5 (`x = 0`). **B1-1.p1** nasce a corda de mentira (GEO tracejada a 50 %, de −2,5 até ~0, = espelho da solução real, §3) com o pulso-imagem invertido; **B1-1.p2** os dois se encontram na parede, a corda real mostra a soma (zero na parede sempre) e o refletido sai de cabeça para baixo (alvo 05).
- **B1-2:** a parede vira **haste** vertical com **anel** vazado; seta azul `F_T` no anel ao longo da corda. **B1-2.p1** a imagem vem de pé; o anel sobe a 2A e desce. O alvo 06 é o **instante do encontro (t = 0)**: corda real e corda de mentira contínuas no anel, as duas em 2A; seta dupla laranja `2A` em x = −0,35 (ao lado da haste, do eixo até a altura do anel). Zoom circular **com centro (−1,65; −2,25), raio 0,9 u**, durante o B1-2.2: a corda chegando ao anel com o traço âmbar curto da tangente sempre horizontal e a legenda `A CORDA CHEGA DEITADA` (alvo 06).
- **B2-1:** emenda bancada | pesada no palco padrão (pesada some pela direita). A corda anda com uma senoide fraca já em regime (só para estar viva; a conta é a do B2-3). **B2-1.p1** zoom circular do nó com centro em (−4,0; −1,4), raio 1,1 u: corda inclinada (fino à esquerda, grosso à direita), duas setas azuis `F_T` opostas ao longo dos fios, componentes verticais tracejadas (alvo 07).
- **B2-2:** a emenda sai; corda longa da bancada com a mão em x = −6,4, senoide pela fórmula do §3 (sem degrau na frente). Setas verticais à esquerda da mão: azul `F_mão` e violeta `v_y` lado a lado, mesmo sentido, oscilando (comprimento ∝ v_y; no alvo, 5 u por m/s). **B2-2.p1** painel com origem (−7; −2), eixo t com marcas 1…5, cursor traça a partir de t = 0 a curva violeta (grossa) e a azul tracejada por cima (coincidem); o cursor anda junto com o tempo da corda. Legenda GEO `IGUAL A UM AMORTECEDOR: F ∝ v` ao lado do painel no B2-2.4 (alvo 08).
- **B2-3:** palco da emenda (bancada | pesada), a mão fora da tela (`← VEM DA MÃO, 0,50 Hz` GEO na borda). **B2-3.p1** senoide entra pela borda e atravessa a emenda (§3); anel âmbar no nó. Com as duas partes cheias, chaves lima `λ₁ = 2,0 m` (de −7,0 a −4,0) e `λ₂ = 1,0 m` (de −4,0 a −2,5). Mini-cartão no slot esquerdo; o ✓ da linha 3 entra no fim do B2-3 (alvo 09, com os três ✓).
- **B2-4:** **B2-4.p1** parcelas tracejadas finas sobre a corda: incidente laranja (→), refletida laranja-claro (←, 1/3, invertida), transmitida laranja-escuro; rótulos `y_i y_r` e `y_t` acima. A coluna passa de 8 linhas: depois do B2-4.4, sobe e ficam as 3 últimas. A linha do agrupamento `A_i(Z₁ − Z₂) = A_r(Z₁ + Z₂)` é **sublinha** do B2-4.6, antes de isolar ρ. No fim do B2-4.8, `ρ` e `τ` ganham **uma moldura turquesa só, em volta das duas linhas** (alvo 10) e depois sobem juntos, numa linha só, para o **slot de cima** (x de 0,45 a 6,9; y de 2,65 a 3,5), onde ficam até o fim do B2-6.
- **B2-5:** duas faixas (§3); mini-cartão no slot esquerdo. **B2-5.p1** pulso na emenda de cima (pesada): volta invertido 1,7 cm, passa 3,3 cm estreito e lento; **B2-5.p2** na de baixo (leve): volta de pé 1,7 cm, passa 6,7 cm largo e rápido; as duas faixas congelam em t = 0,55 s depois do choque, com os números nas cores de A_r e A_t perto de cada pulso (alvo 11). Coluna começa em y = 2,0 com passo 0,75.
- **B2-6:** em cima a mão com corda longa (eixo 2,0) e a barrinha ciano de potência **abaixo da mão** (x −7,75 a −7,5, y 0,4 a 1,3; rótulo `P` ao lado), cheia quando a mão passa pelo meio. Embaixo a emenda bancada | leve (eixo −0,9) com o pulso já dividido. **B2-6.p1** barra ciano de 9 partes sobre a emenda: 1 voa para a esquerda (`1/9`) e 8 para a direita (`8/9`), em y ≈ −2,2 (alvo 12).
- **B3-1 (Three.js):** §(g) da proposta. Câmera baixa (elevação 22°) → **B3-1.p2** sobe até 90° em ~3 s, sem girar; véu `#08202C` a 55 % sobre a retícula enquanto o 3D está na tela (entra e sai em 0,6 s). Na vista de cima (1 u = 6,0 cm, cuba ocupando de x = −7,6 a −0,8 e y = −2,9 a 3,3), o Manim desenha a crista destacada (laranja grosso, r = 2 u) com `FRENTE DE ONDA`, três raios lima e a chave lima `λ₁` entre r = 2 e 3 u, que nasce **no B3-1.4** junto com a conta do λ₁ (ainda com os círculos; alvo 14). `FRENTE DE ONDA` em pílula escura (fundo `#06161F` a 88 %) para ler sobre a água. **B3-1.5 + B3-1.p3** (juntos) a fonte vira régua na borda esquerda e as frentes viram retas; um raio lima horizontal. Legendas `ALTURA AMPLIADA 4× · CÂMERA LENTA 10×` (alvos 13 e 14).
- **B3-2:** 3D sai, retícula volta a 100 %. Anéis no Manim com fonte em (−4,6; 0,1), novos a cada 1/5 s; setor de 30° ciano translúcido, arcos ciano grossos em r = 1,2 e 2,4 u com `r` e `2r`, três setinhas ciano saindo do setor (alvo 15). **B3-2.p2** a esquerda troca para a figura do espaço em perspectiva oblíqua (X = x + 0,45 z, Y = y + 0,30 z): fonte em (−6,8; 0,2), quadrados GEO translúcidos a d = 2,2 u (1×1) e 4,4 u (2×2, com 4 quadradinhos), raios lima, `ÁREA ×4` (alvo 16).
- **B3-3:** parede GEO hachurada em y = −2,2 (x de −7,4 a −0,6); frentes retas a λ = 2 u, raio a 30° da normal (normal GEO tracejada em x = −4,0); **B3-3.p1** as frentes andam contra a parede e os pés (pontinhos laranja com borda branca fina) correm pela parede; chave GEO `λ/sen θ` (4 u) sob a parede **entre dois pés reais** (no alvo, de −7,21 a −3,21); **B3-3.3** nascem as refletidas (laranja-claro a ~60 %) **dos mesmos pés** (fase do §3; QA ≤ 2 px): o padrão cruzado é a água de verdade. Raio refletido e arcos âmbar `θ₁`, `θ′₁` (alvo 17). O zoom do triângulo (proposta) entra no B3-3.2 numa área livre acima à direita da normal; não está no alvo.
- **B3-4:** fronteira GEO tracejada em y = −0,4; placa translúcida embaixo. **B3-4.p1** frentes chegam a θ₁ = 30° (espaçamento perpendicular 2 u) e, ao cruzar, ficam a 1 u e mais deitadas (θ₂ ≈ 14,5°); **cada frente de cima continua numa de baixo no mesmo pé** (pés a cada 4 u: x = −7,2; −3,2; +0,8…). Raio lima dobrando no pé x = −3,2; normal tracejada; arcos `θ₁`, `θ₂`; chave GEO `12 cm` entre dois pés (de −7,2 a −3,2), um pouco acima da fronteira (y = −0,22). Refletida fraca (laranja-claro a 30 %) acima da fronteira, **nascendo dos mesmos pés**, cristas na direção (−cos 30°, sen 30°). `PLACA DE VIDRO: ÁGUA RASA` em pílula escura no canto inferior esquerdo da placa. Mini-cartão no slot direito (alvo 18). **B3-4.p2** os dois triângulos com a mesma hipotenusa sobre a fronteira (proposta; não estão no alvo).
- **B3-5 (Three.js):** duas fontes, câmera baixa (18°, ao longo do eixo de simetria) → **B3-5.p2** de cima (1 u = 4,0 cm; fontes em (−5,5; −2,2) e (−2,5; −2,2); água de y = −2,2 a 3,3; faixa abaixo das fontes escura, sem onda). Manim: `F₁` à esquerda da fonte 1 e `F₂` à direita da fonte 2; chave GEO `d = 12 cm` logo abaixo das fontes (y = −2,42; rótulo em (−4,0; −2,85)); **P (anel âmbar) em (−5,03; 1,52) u**, sobre a hipérbole Δr = +3,0 cm; segmentos `r₁`, `r₂` das fontes até P. **B3-5.p3** as quatro hipérboles GEO tracejadas traçadas por cursor das fontes para fora, recortadas na borda da cuba (nunca fora dela), e as de crista com crista em branco fino a 50 % (alvo 20). As faixas lisas da água coincidem com as tracejadas (≤ 2 px).
- **S1:** pergunta do H1 no topo, troca por `A FRONTEIRA: CASAR E CONSERVAR` turquesa no S.4; três linhas em x = −2,6 (y 0,95; −0,1; −1,15) e mini-desenhos à esquerda (alvo 21).
- **S2:** grupo de ondas (envoltória gaussiana tracejada GEO) andando para a direita; cristas dentro dele a 2× (nascem atrás, somem na frente); setinha **ciano curta** presa ao pico da envoltória (grupo) e **âmbar longa** presa a uma crista com pontinho âmbar (no alvo, a crista em x = 2π/3,2); âmbar = crista, ciano = grupo, como no próximo episódio; `PRÓXIMO VÍDEO · DISPERSÃO E VELOCIDADE DE GRUPO` em (0; 2,6); pergunta em (0; −2,0) (alvo 22).

### 4.1 Posições que valem (alvo prevalece sobre a proposta)

| Âncora | Posição |
|---|---|
| H1 | corda de −6,5 a 6,5 u, eixo y = 0,1, emenda em 0; rótulos μ em (±3,6; 2,3); coluna centrada em (0; −2,5); pergunta final em (0; 3,05) |
| A1, R1, B1, B2-1, B2-3, B2-4 | palco padrão: x de −7,0 a −1,0, eixo y = 1,5; emenda em −4,0; parede/haste em −2,5 |
| R1 | cartão grande com canto superior esquerdo em (0,6; 2,0); mini-cartão no slot direito (x 4,3 a 7,74, topo −1,5) |
| B1-1, B1-2, B2-3, B2-5 | mini-cartão no slot esquerdo (x −7,3 a −3,86, topo −1,75) |
| B1-2 | seta `2A` em x = −0,35; zoom com centro (−1,65; −2,25), raio 0,9 |
| B2-1 | zoom do nó com centro (−4,0; −1,4), raio 1,1 |
| B2-2 | mão em x = −6,4; painel com origem (−7; −2), 6 u |
| B2-4 a B2-6 | ρ e τ no slot de cima (x 0,45 a 6,9; y 2,65 a 3,5); coluna em 2,0; 1,25; 0,5; −0,25; −1,0; −1,75; −2,5 |
| B2-5 | faixas com eixo 2,0 e −0,6 |
| B2-6 | mão com eixo 2,0; emenda com eixo −0,9; barra de 9 em y ≈ −2,2 |
| B3-1 | cuba de cima de x −7,6 a −0,8, y −2,9 a 3,3; fonte em (−4,2; 0,4) |
| B3-2 | fonte em (−4,6; 0,1); figura do espaço com a fonte em (−6,8; 0,2) |
| B3-3 | parede y = −2,2; normal em x = −4,0; pés em x = −7,21 e −3,21 |
| B3-4 | fronteira y = −0,4; pé do raio em x = −3,2; mini-cartão no slot da direita |
| B3-5 | cuba de cima de x −7,6 a −0,4, y −3,0 a 3,3; fontes em (−5,5; −2,2) e (−2,5; −2,2); P em (−5,03; 1,52); chave d em y = −2,42 |
| S1 | linhas em x = −2,6; mini-desenhos de x −6,6 a −3,2 |
| Coluna | x = 0,6; linhas em 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 |

Sublinhas (mesmo gatilho, a seguinte desce 0,75 u): B2-1.1, B1-1.4, B1-2.2, B1-2.4, B2-2.5, B2-4.1, B2-4.3, B2-4.4, B2-4.5, B2-4.6, B2-6.2, B2-6.5, B3-1.4, B3-2.5, B3-5.6, e qualquer outra que passar de x = 7,6 u em 1080p.

### 4.2 Gatilhos e instantes
- **Gatilhos:** use a tabela de `referencia/fisica2_24t4_gatilhos_v2.md` (102 linhas, negrito → `X.n` e/ou `X.pN`). O instante estimado de cada gatilho = início da frase em negrito na contagem a 3 p/s; grave em `ancoras.json` e em `gatilhos_v1.txt`.
- **Alvos (`self.marca`):**

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | congelado (H.p2), H.3 escrita, antes do H.4 |
| 02 | A1 | título |
| 03 | A1 | retomada completa (A.4) |
| 04 | R1 | cartão grande completo, antes de encolher |
| 05, 06 | B1-1, B1-2 | última linha (06: instante do encontro no anel, zoom na tela) |
| 07 | B2-1 | última linha, zoom do nó na tela |
| 08 | B2-2 | última linha, painel completo |
| 09 | B2-3 | última linha, chaves λ, mini-cartão com os três ✓ |
| 10 | B2-4 | B2-4.8 com as molduras, antes de subir para o slot |
| 11 | B2-5 | última linha, faixas congeladas, mini-cartão com os dois ✓ |
| 12 | B2-6 | última linha, barra dividida |
| 13 | B3-1 | câmera baixa, B3-1.1 escrita (amostra mplot3d) |
| 14 | B3-1 | vista de cima, B3-1.4 escrita (com a chave λ₁), antes da régua |
| 15 | B3-2 | B3-2.2 escrita, anéis e setor |
| 16 | B3-2 | última linha, figura do espaço |
| 17 | B3-3 | última linha |
| 18 | B3-4 | última linha, mini-cartão com os três ✓ |
| 19 | B3-5 | câmera baixa, B3-5.1 escrita (amostra mplot3d) |
| 20 | B3-5 | última linha, hipérboles traçadas |
| 21 | S1 | as três linhas |
| 22 | S2 | cartão + pergunta, grupo andando |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-1.1 → 1.6:** condição → solução geral → em x = 0 → `g(vt) = −f(−vt)` → **sublinha** `u = vt: g(u) = −f(−u)` → solução com o menos → frase.
- **B1-2.1 → 2.5:** anel sem massa → `F_y = −F_T ∂y/∂x(0,t) = 0` + **sublinha** `⇒ ∂y/∂x(0,t) = 0` → `f′(−vt) + g′(vt) = 0` → `g′(u) = −f′(−u)` + **sublinha** `⇒ g(u) = +f(−u)` (regra da cadeia: a derivada de f(−u) é −f′(−u)) → frase.
- **B2-1:** as duas condições escritas separadas; a 2ª primeiro com as forças (−F_T ∂y₁/∂x + F_T ∂y₂/∂x = 0) e só depois o F_T riscado (glyph map) → derivadas iguais.
- **B2-2.1 → 2.6:** F_mão com o sinal → derivadas de f(x − vt) → `∂y/∂x = −(1/v)∂y/∂t` → `F_mão = (F_T/v) v_y = Z v_y` (o F_T/v vira Z por glyph map) → `Z = F_T/v = F_T/√(F_T/μ) = √(F_T μ)` → **sublinha** `[Z] = N/(m/s) = kg/s` → Z₁ e Z₂ com as raízes escritas.
- **B2-3:** ω igual dos dois lados → v₂ com `√(2,0/8,0) = √0,25` → λ₂ com a divisão → k₁ e k₂ com as divisões.
- **B2-4.1 → 4.8:** as três ondas → em x = 0 com os cossenos e **sublinha** sem eles → derivada em x com os senos e **sublinha** fatorada → × F_T/ω com a identificação `F_T k/ω = F_T/v = Z` → Z₁A_i − Z₁A_r = Z₂A_i + Z₂A_r (A_t substituído por A_i + A_r, voando da linha B2-4.3) + **sublinha** `A_i(Z₁ − Z₂) = A_r(Z₁ + Z₂)` (agrupar) → ρ (A_r isolado por glyph map) → τ = 1 + ρ → forma final.
- **B2-5:** cada coeficiente com a subtração e a divisão escritas (`(2,0 − 4,0)/(2,0 + 4,0) = −2,0/6,0 = −1/3`) → Z₂ da leve com a raiz → ρ, τ → A_t e A_r em cm → extremos.
- **B2-6:** P = F_mão v_y = Zv_y² (F_mão voando da linha do B2-2 não é preciso: escreve na caneta) → média com ⟨sen²⟩ = ½ → número com cada fator → razões → caso leve em duas linhas: `P_r/P_i = (1/3)² = 1/9` e `P_t/P_i = (1,0/2,0)(4/3)² = (1/2)(16/9) = 8/9` → **sublinha** `P_r/P_i + P_t/P_i = 1/9 + 8/9 = 1` → identidade geral com o numerador expandido (Z em rosa-claro também dentro da fração).
- **B3-1.4 (v2: antes era a .5):** `f = 5,0 Hz · v₁ = 0,30 m/s` → **sublinha** `λ₁ = v₁/f = 0,30/5,0 = 0,060 m = 6,0 cm`. Depois, B3-1.5 `PONTO → CÍRCULOS · RÉGUA → RETAS` junto com a régua (p3).
- **B3-2:** plano (P = I·2πr → I ∝ 1/r ⇒ A ∝ 1/√r) → espaço (P = I·4πr² → igualdade das duas esferas → razão) → sirene com a raiz escrita (`r₂ = r₁√(I₁/I₂) = 15,0·√(0,250/0,010)` e **sublinha** `r₂ = 15,0·√25 = 75,0 m`) → A ∝ 1/r. A linha do B3-2.2 é a mesma nos alvos 15 e 16.
- **B3-3:** definição de θ → passo dos pés → mesma λ → `λ/sen θ₁ = λ/sen θ′₁ ⇒ θ′₁ = θ₁`.
- **B3-4:** v₂ → λ₂ com a divisão → casar → `λ₁/λ₂ = (v₁/f)/(v₂/f) = v₁/v₂` (os f riscados por glyph map) → `sen θ₂ = (0,15/0,30)·sen 30° = 0,50·0,50 = 0,25` → arcsen.
- **B3-5:** d = 2λ → Δr → construtiva → parada → P com a subtração `Δr = 18,0 − 15,0 = 3,0 cm = λ/2` → contagem `(n + ½)·6,0 cm < 12 cm ⇒ n = 0, 1` → **sublinha** `Δr = ±3,0 e ±9,0 cm → 4 LINHAS`.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): `1,7 cm` e `6,7 cm` do H1 para a coluna do H.2; `λ₁`/`λ₂` das chaves para as linhas do B2-3; `ρ`/`τ` das molduras para o slot; `12 cm` da chave do B3-4 para a linha B3-4.3 (como lembrete); `18,0` e `15,0` dos segmentos r₂, r₁ para a linha B3-5.5. Nunca `FadeIn` de linha pronta; nada na tela antes do seu gatilho.

## 6. QA (portões; cada lote passa antes do próximo)
1. **Física por quadro** (`fisica_v1.txt`): em 5 instantes de cada âncora com corda, compare a posição de 10 contas com a fórmula do §3 (erro ≤ 1 px a 1080p). No H1 e no B2-5, meça no quadro congelado as alturas das cristas (1,7/6,7 cm e 1,7/3,3/6,7 cm na escala da legenda, ±2 %) e as posições dos centros. No B1-1, y na parede = 0 em todos os quadros; no B1-2, o anel chega a 2A ± 2 % e a corda de mentira encosta no anel sem quina. No B2-2, nenhuma conta com salto na frente da senoide (diferença entre contas vizinhas ≤ a inclinação máxima da fórmula).
2. **Cuba:** no B3-4, cada frente de cima encontra uma de baixo no mesmo ponto da fronteira (≤ 2 px) e os espaçamentos perpendiculares são 2 u e 1 u (±1 %); θ₂ medido no raio = 14,5° ± 0,3°. No B3-3, ângulo refletido = incidente ± 0,3° **e** cada crista refletida nasce no mesmo pé de uma incidente (≤ 2 px).
3. **Alinhamento 3D × Manim** (`alinhamento3d_v1.txt`): na vista de cima do B3-1, crista destacada sobre a crista da água; no B3-5, hipérboles sobre as faixas lisas, F₁, F₂ sobre os pinos e P sobre a faixa lisa Δr = +3,0 cm: ≤ 2 px.
4. **Gatilhos** (`gatilhos_v1.txt`): 102 eventos na ordem da tabela, cada um no seu instante ± 0,2 s; nenhum termo na tela antes do gatilho.
5. **Caneta** (`pena_ordem_v1.txt`): toda linha escrita glifo a glifo da esquerda para a direita; FLASH POR QUADRO com zero eventos (nenhuma linha aparecendo inteira num quadro).
6. **Mini-cartão:** só nas 6 âncoras do §4 (R1), no slot certo, ✓ nos instantes certos; nunca sobre coluna ou palco.
7. **Tamanhos e grade** (`tamanhos_v1.txt`, `grade_v1.txt`): texto ≥ 18 px (legendas ≥ 14 px); origens de painéis e emenda em cruzamentos inteiros; nada abaixo de y = −3,6 u nem fora do quadro; nenhuma sobreposição de texto com texto ou com desenho (bounding boxes).
8. **Tela parada** (`tela_parada_v1.txt`): fração de quadros consecutivos idênticos > 2 s. Fora dos congelamentos explícitos (H.p2, B2-5.p2), nenhum trecho parado > 2 s.
9. **Dinâmica** (`dinamica_v1.txt`): a corda e a água andam em toda âncora em que aparecem.
10. **Emendas** (`emendas_v1.jpg`, `emendas_deslocamento_v1.txt`): deslocamento ≤ 1 px do que continua; nada piscando; FadeOut completo antes do novo entrar.
11. **Comparação com os alvos:** 22 pares lado a lado + `prancha_alvos.jpg`; liste as diferenças intencionais (liberdade de acabamento) e as não intencionais corrigidas.
12. **Montagem** (`montagem_v1.txt`): duração total, duração por âncora vs. `ancoras.json`, 960×540, 15 fps, sem áudio.

## 7. Relatório (obrigatório, ao final)
1. Saída do `git status --short` inicial e lista de arquivos criados/alterados (só dentro da unidade).
2. Lotes, tempo de render de cada um e resultado dos 12 portões (com os números medidos).
3. Caminho do preview e dos artefatos de QA.
4. Three.js: resolução, custo por quadro, alinhamento medido (px), o que foi portado (nada do arsenal: geometria nova) e o que faltou.
5. O que você melhorou na liberdade de acabamento (§0.3).
6. Pendências reais e verificações que não puderam ser concluídas.

## 8. Não fazer
- Voz, SRT, 1080p, master, legendado, `entregar.py`, commit, branch, push.
- Alterar `template/`, `assets/`, `docs/`, `AGENTS.md`, `pyproject.toml`, `uv.lock` ou outra unidade.
- Efeitos novos (brilho, bloom, partículas, sombras, reflexos, câmera passeando, fundo animado).
- Encurtar contas, fundir degraus, `FadeIn` de linha pronta, preview do destino dentro de `Succession`/`AnimationGroup`.
- Numeração interna na tela (2.4-T4, yt_0089) ou citação de vídeo anterior; o cartão do S2 diz só `PRÓXIMO VÍDEO`.
- Pronunciar ou escrever "rô", "tau" ou "delta r" em qualquer texto falado (não há voz nesta fase, mas não crie legenda com isso).
- Cores novas além da paleta do §3 da proposta (o rosa-claro `#FFB3D1` do Z é a única cor proposta neste vídeo). Z sempre rosa-claro, inclusive dentro de frações e nas linhas de ρ/τ; θ sempre âmbar, inclusive dentro de `sen θ`; números e operadores brancos.
- Blender, `ponte.py`, `Solido3D`.

## 9. Condição de parada
Pare quando o preview silencioso do vídeo inteiro estiver em `renders/v1/yt_0089_preview_v1_540p15.mp4`, os 12 portões do §6 tiverem resultado registrado e o relatório do §7 estiver escrito. Não comece voz, refino de narração nem outra rodada sem novo handoff.


## 10. O que mudou da v1 para a v2 (refino filtrado)
Base: a v1. Do parecer externo entraram só os achados que conferem com a física e com as regras do canal; o texto de narração dele não veio no pacote, então as trocas de fala foram feitas aqui, frase a frase.

**Desenho (alvos refeitos):**
1. **B3-3:** as refletidas não nasciam dos pés das incidentes (fase errada). Agora φ_r = φ_i + 2·y_parede·sen 60°, pés marcados e chave entre pés reais.
2. **B2-2:** a senoide da mão tinha um degrau vertical na frente. Agora y = A₀ sen(ω(t − u/v)) só para u ≤ vt; painel desde t = 0; mão em x = −6,4.
3. **B1-2:** a corda de mentira chegava ao anel só com A. Agora é o espelho da solução, contínua no anel em 2A, alvo no instante do encontro, zoom da tangente desenhado.
4. **Cuba (B3-1, B3-5):** o r₀ estava dentro do cosseno. Agora só no denominador.
5. **B3-5:** P mudou para 15,0/18,0 cm e cabe no quadro, sobre a hipérbole. Sem legenda de desculpa; chave `d = 12 cm`; F₁/F₂ nas laterais.
6. **H1:** legenda de ampliação duplicada removida; `F_T = 2,0 N` nas duas pontas.
7. **Mini-cartão:** colidia com a coluna. Agora são dois slots fixos (§4 R1), com os ✓ nas provas.
8. **B3-1:** a chave λ₁ e a conta vêm no B3-1.4 (com os círculos); `PONTO → CÍRCULOS · RÉGUA → RETAS` vem no B3-1.5 junto com a régua.

**Degraus novos na coluna:** B1-2.2, B1-2.4, B2-2.5, B2-4.6, B2-6.5 (em três linhas), B3-2.5 e B3-5.5 (§5).

**Paleta:** Z rosa-claro em todo lugar; θ âmbar dentro de `sen θ`; y laranja só no y de `y(x, z, t)`; CTA com âmbar = crista e ciano = grupo.

**Fala (v2, 3.211 palavras ≈ 17:50, mesmos 102 gatilhos):**
- B3-4.2: "pontinha" → "régua";
- letras soltas trocadas pelo nome da grandeza;
- B2-5.1, B2-6.5 e B3-4.5 sem ler número por número;
- "x igual a zero" → "na emenda"/"na parede";
- "módulo de superposição" → "fica para outra conversa" (nada de citar módulo);
- B3-5.5 com 15 e 18 cm.

**Verificação:** 83/83. Novos testes: regra da cadeia do B1-2.4, unidade de Z, agrupamento do B2-4.6, frente sem degrau, pés casando no B3-3, pés a 4 u no B3-4 e P dentro do quadro.

**Não entrou:**
- o texto de fala do parecer (não veio no pacote);
- a contagem dele (3.536 palavras): a fala v2 aqui tem 3.211;
- nenhuma mudança de escopo ou de números da bancada.

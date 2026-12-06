# HANDOFF v2 · yt_0082 · FÍSICA II · EP. 10 · Dois osciladores acoplados e modos normais · PREVIEW (rodada de acabamento)

Unidade: `videos_longos/yt_0082_osciladores_acoplados_modos_normais/`, formato `longo_horizontal`. Esta rodada só **corrige o preview v1** (já renderizado e aprovado nos portões automáticos). Sem voz, sem SRT, sem master, sem 1080p, sem entrega, sem commit/push. Esta v2 vale POR CIMA do HANDOFF v1.1 (que está em `referencia/fisica2_23t1_handoff_v1_1.md` do zip e continua a fonte para tudo o que não aparece aqui: física, textos, contas, gatilhos, paleta, QA).

## 0. Como trabalhar

0.1 `git status --short`; preserve alterações existentes; mexa só na unidade yt_0082 (não toque em `template/`, `assets/`, docs globais).
0.2 Reescreva só as cenas citadas na §2; as demais não são re-renderizadas. Renderize o preview 960×540 / 15 fps **só das âncoras afetadas** durante a iteração, e o vídeo inteiro uma única vez no fim.
0.3 Física, retícula (1 u = 120 px; bancada 1 u = 12 cm; painéis 1 u = 4 cm e 1 u = 0,5 s), origens inteiras, cores, textos da tela, tempos dos gatilhos e a ordem das âncoras ficam **travados**. A conta continua escrita linha a linha.
0.4 Regras da casa que seguem valendo: caneta glifo a glifo, nada de FadeIn de linha pronta, emendas sem sobreposição (sai tudo, depois entra; o que persiste fica parado), curvas nascem do cursor, nada abaixo de y = −3,6, coluna de texto em x = 0,6, "numeração interna" nunca na tela.

## 1. Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)

Além dos alvos abaixo, você tem liberdade para deixar tudo mais bonito e legível dentro destes limites: física, retícula, paleta e gatilhos ficam travados; **nenhum efeito novo** (sem partículas, brilho, sombras pesadas, 3D); pode refinar o desenho das molas e dos blocos, espaçamentos, espessuras, a suavidade das easings, a ordem fina das entradas dentro do gatilho e o alinhamento de rótulos. Se achar algo que melhora a didática e não está aqui, faça e **liste no relatório**; se exigir mudar a física, os textos ou os tempos, não faça e avise.

## 2. Correções por cena

### 2.1 Acabamento global (todas as cenas com bancada)
- **Mola**: bobina uniforme em forma de zigue-zague arredondado (ou helicoidal projetada) com passo constante; **mínimo 14 px entre espiras**; não mais que 12 espiras na mola do meio (2,3 u) e 6 nas das pontas; mola comprimida mantém o passo mínimo (a mola se "encolhe" reduzindo a amplitude da espira, nunca o passo abaixo de 14 px).
- **Bloco**: mesmo desenho do bloco da Física II (T1 massa–mola): corpo escuro com tampa clara de 6 px e borda rosa 2,5 px (no 540p ≥ 1,5 px); "m" em rosa centrado.
- **x₂** (#B8692E): espessura 3,5 px e selo "x₂" nas duas pontas visíveis; x₁ (#F2A65E) mantém 3,0 px.
- **Legenda de escala** ("SETAS: 1 u = 0,15 N" nas cenas com DCL, ver abaixo) fica encostada na região das setas (≤ 0,6 u abaixo do DCL), não flutuando.

### 2.2 B1-2 · "As forças no bloco da esquerda" (≈ 179–236 s)
Problema: 13,5 s de bancada parada; 45 % inferior vazio.
Correção:
1. A bancada fica no topo (piso y = 1) e **solta**: no 1º gatilho do bloco 1 os dois blocos deslizam (0,8 s, easing suave) até o instante x₁ = 3 cm, x₂ = 6 cm e ficam parados depois (instante congelado como na v1.1, o que muda é que o movimento até ele existe).
2. Embaixo, centrado em x = −3,5, **diagrama de corpo livre ampliado do bloco 1**: bloco grande (1,2 u × 0,9 u, centro em (−3,5; −1,5)), rótulo "m" rosa. As setas nascem uma a uma, no gatilho da força correspondente (a bancada em cima perde as setas pequenas; as forças moram só no DCL):
   - −kx₁ (azul #5AA2FF), saindo da face esquerda para a esquerda, comprimento = 0,24 N / 0,15 N/u = **1,6 u**; rótulo "−k x₁" à esquerda da ponta, na cor da força com x₁ âmbar.
   - +κ(x₂ − x₁) (azul), saindo da face direita para a direita, comprimento = 12 × 0,03 / 0,15 = **2,4 u**; rótulo "+κ(x₂ − x₁)" abaixo da ponta, alinhado à retícula.
   - Linha tracejada vertical fina ligando o DCL ao bloco 1 da bancada (para o aluno ligar os dois).
3. "SETAS: 1 u = 0,15 N" logo abaixo do DCL (y = −2,4).
4. Texto da coluna da direita, equações e gatilhos: idênticos à v1.1. A seta "ALONGAMENTO DO MEIO = x₂ − x₁" fica a chave de 3 cm da v1 (acima da mola do meio), sem mudança.
Aceite: nenhum trecho ≥ 6 s sem movimento visível em 179–236 s (a fala sobre a mola do meio passa a ter a chave e o DCL nascendo; a única parada é a de leitura da álgebra, ≤ 4 s).

### 2.3 B1-3 · 3ª lei e sistema (≈ 237–283 s)
1. DCL do bloco 1 (herdado do B1-2) + **DCL do bloco 2**, lado a lado: bloco 1 em (−5,2; −1,5) e bloco 2 em (−1,8; −1,5), mesma escala 1 u = 0,15 N. Em cada DCL, a seta da mola do meio: no bloco 1 aponta para a direita (+κ(x₂−x₁), 2,4 u), no bloco 2 aponta para a esquerda (−κ(x₂−x₁), 2,4 u): **mesmo comprimento, sentidos opostos, na mesma linha horizontal y = −1,5**, para o aluno enxergar o par ação–reação. Rótulo de cada uma sobre a seta (y = −0,9).
2. As setas de mola das pontas (−kx₁ no bloco 1, −kx₂ no bloco 2: 0,24 N → 1,6 u; k·x₂ = 8·0,06 = 0,48 N → **3,2 u**) nascem depois do par.
3. No trecho final (≈ 269–283 s, sistema escrito na direita): a bancada em cima **solta** por uma volta de T₁ = 1,57 s com a condição inicial do caso 6/2 cm do EP; os DCL ficam como imagem do instante inicial, sem animar.
4. Textos e gatilhos: v1.1.
Aceite: nenhum trecho ≥ 6 s parado; o par ação–reação com o mesmo comprimento medido em pixel (±1 px).

### 2.4 B2-4 · "Os dois ritmos" (≈ 520–566 s)
Problema: as chaves de T₁ e T₂ ficam fixas enquanto a curva rola; não ficam de crista a crista; "T₂ ≈ 0,785 s" encosta em q₁.
Correção:
1. A janela de q₁(t) e q₂(t) **não rola** durante as chaves: rolagem só até o instante em que as cristas coincidem com a retícula; então congela.
2. Chave de T₁ cobre exatamente [crista, crista] de q₁ (de t = 0 a t = π/2 s = 1,571 s, que são 3,14 u no painel de 0,5 s por unidade; arredonde as extremidades da chave ao cruzamento inteiro mais próximo da retícula se a diferença for ≤ 0,1 u e **escreva** o valor exato no rótulo). Idem T₂ em q₂ (0 a π/4 s = 0,785 s → 1,57 u).
3. Rótulo "T₁ ≈ 1,57 s" 0,5 u acima da chave, centralizado; "T₂ ≈ 0,785 s" **abaixo** da chave de T₂, dentro do vão entre as curvas (não sobre q₁); nenhum rótulo a menos de 12 px de curva.
Aceite: crista da curva medida em pixel nos dois extremos de cada chave (≤ 3 px); QA Q-SOBRE-LINHA ≥ 12 px.

### 2.5 B4-2 e B4-3 · bancadas somadas (≈ 851–929 s)
1. Três linhas mantendo pisos inteiros 1 / −1 / −3 (dentro do limite y ≥ −3,6), mesma bancada e blocos do §2.1.
2. "+" (entre linhas 1 e 2, em x = 0,3; y = 0) e "=" (entre 2 e 3, x = 0,3; y = −2), brancos, 36 px, nascem com a linha de baixo.
3. Rótulos numéricos junto de cada seta de modo: "4 cm" (modo 1, em x₁ e em x₂), "2 cm" (modo 2), "6 cm" / "−2 cm"… exatamente os da v1.1; seta de modo com comprimento mínimo de 0,6 u (usar a escala 1 u = 12 cm só para a posição dos blocos; as setas de modo são **indicadores de sentido** em comprimento fixo de 0,6 u e o número ao lado dá a grandeza — avise na legenda "SETAS: SÓ O SENTIDO").
4. Bancadas animam em fase / oposição / soma por 2 períodos de T₁ enquanto a fala percorre as linhas; o modo 2 (T₂ = 0,785 s) roda 2× mais rápido que o modo 1 e a soma reproduz x₁, x₂ do caso 6/2 cm.
Aceite: três linhas se mexendo ao mesmo tempo, soma = modo 1 + modo 2 conferida a cada 0,25 s no script (diferença ≤ 1 px).

### 2.6 B4-4 · parábola (≈ 930–981 s)
Rótulos "q₁ (1, 1)" e "q₂ (1, −1)" a ≤ 40 px da ponta das setas correspondentes (hoje ≈ 200 px). Nenhuma outra mudança.

### 2.7 B4-5 · molécula de dois átomos (≈ 980–1047 s)
1. Átomos Ar com raio 0,55 u (hoje 0,38), bobina entre eles no estilo do §2.1, composição centrada na metade esquerda.
2. **Sem parada inicial**: a molécula começa a andar já no primeiro quadro da âncora (translação lenta de 1 u em ≈ 6 s, ida e volta suave), com a seta de translação de 1,0 u (↠ ↠ nos dois átomos, mesmo comprimento). No gatilho p1 a translação pára e começa a vibração em oposição (setas ← → de 1,0 u, de comprimento alternando).
3. Resto dos textos e números: v1.1.
Aceite: nenhum trecho ≥ 6 s parado.

### 2.8 S2 · prévia (≈ 1081–1112 s)
1. A mola fraca da prévia (κ = 1,0 N/m) como **bobina do mesmo estilo**, com 8 espiras, entre os dois blocos; blocos do §2.1; nenhum arco chato.
2. O CTA padrão, anéis girando no ritmo padrão do canal (visíveis, ≥ 10/255 de variação), sem texto novo.
Aceite: nenhum trecho ≥ 6 s parado.

### 2.9 Outros achados
- B1-4 (trava de √40) e B3-x: conferir com `qa82.py` (Q-SOBRE-SETA ≥ 12 px) e mover rótulos até zerar as ocorrências (2 instantes apontados na avaliação).
- Painel de x(t) com janela rolante (B2-x): nos 2 primeiros segundos da âncora a curva nasce da esquerda sem rolar (amplitude inicial 6 cm / 2 cm visível); só depois rola.

## 3. QA desta rodada

Rodar `qa82.py`, `qa_emendas82.py`, `qa_montagem.py` (já existem na unidade) e acrescentar:
- Q-PARADO: nenhum trecho ≥ 6 s sem pixel mudando, **exceto** leitura de álgebra ≤ 4 s e o CTA.
- Q-CRISTA (§2.4), Q-PAR (§2.3, ±1 px), Q-SOMA (§2.5, ≤ 1 px), Q-ESPIRA (passo ≥ 14 px em todos os quadros com mola), Q-SOBRE-SETA ≥ 12 px.
- Pranchas ±0,5 s nas emendas das âncoras afetadas e 1 prancha de 6 quadros cobrindo cada correção da §2.

## 4. Relatório (uma vez, no fim)

Arquivos alterados; render(s) e resultado dos QA; pranchas e caminho do preview v2; quadros antes/depois por correção; o que fez além da §2 (liberdade de acabamento); pendências reais. Zip para o GPT na pasta do preview. Pare aí (sem voz, SRT, master, 1080p, entrega).

## 5. O que não fazer

Não mudar física, textos, números, tempos de gatilho, ordem das âncoras, paleta. Não criar efeito novo. Não regerar âncoras que não estão na §2. Não alterar `template/`, `assets/`, `docs/`. Não atualizar documentação global. Sem commit/push.

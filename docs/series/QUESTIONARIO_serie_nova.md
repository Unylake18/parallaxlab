---
titulo: Questionário para abrir uma SÉRIE/MÓDULO novo de longos
versao: v1 · 2026-12-07
uso: a Produção traz este questionário (já com 2–3 sugestões por pergunta e uma recomendação) sempre que o Kaio abrir uma série nova. As respostas viram docs/series/SERIE_<nome>.md, que sobe no repo junto com o HANDOFF v1 do primeiro vídeo.
---

# Questionário · série nova

Regra: só se pergunta o que muda em relação ao `PADRAO_COMUM_longos.md`. Para cada pergunta, a Produção leva opções com imagem (amostras) e recomenda uma. O que o Kaio não responder fica com a recomendação, marcado `[provisório]` até o EP. 03.

## A. Identidade e organização
1. Nome público e prefixo: `<SÉRIE> · EP. NN` (ex.: `ÁLGEBRA LINEAR · EP. 01`). Numeração continua de outra série ou começa do 01?
2. Tag do canto, linha 1: nome da área, do módulo ou da série?
3. Livro-base (rigor) + livro de didática/exemplos; livros só de consulta.
4. Público e ponto de partida: pré-requisitos assumidos; vídeos anteriores que podem ser citados.
5. Plano do módulo: quantos teoria (T) + exercícios (E); ordem; onde entra o curto de divulgação.

## B. Fundo e grade
6. Família de cor do fundo (não repetir: violeta = Cálculo, petróleo = Física II, céu azul com faixa de baixo rosa = Mecânica, liso #050816 = EM). Escolher entre 10 amostras.
7. Textura: liso, grade que nasce dos eixos (`papel(ax)`), retícula fixa no PNG ou elemento temático na faixa de baixo.
8. Passo e cor da grade; o que fica alinhado a ela (origens, cartões, aparato em múltiplos de quantos px).
9. Zona livre (faixa onde não vai conteúdo) e onde fica a coluna da conta.
10. Fundo parado na câmera (padrão) ou com algum movimento? (Recomendação: parado.)

## C. Paleta das grandezas
11. Lista das grandezas/objetos da série (ex. AL: vetor, matriz, coluna, escalar, autovalor, autovetor, base, núcleo, imagem, det).
12. Cor de cada um (tabela símbolo → hex). Quais cores herdar de outras séries de propósito (ex.: velocidade sempre violeta) e quais ficam proibidas aqui.
13. Corpos/objetos neutros (aço, cinza GEO) e cor de destaque/resultado.
14. Teste de contraste: 3 quadros-alvo com a paleta sobre o fundo escolhido (≥ 30% de tinta colorida, nada esmaecido).

## D. Leiaute e aparato
15. Leiaute-padrão da tela: palco + coluna? dois painéis? três cartões? Qual por tipo de cena.
16. O "aparato que atravessa o vídeo" desta série (bancada, plano cartesiano, grade de matriz...).
17. Como um objeto típico é desenhado (ex.: matriz com colchetes e colunas coloridas; vetor como seta da origem).
18. Cartões padrão: DADOS, DEFINIÇÃO, RESULTADO, PRÓXIMO VÍDEO: formato e cor da borda.

## E. 3D
19. Onde o 3D realmente ajuda (lista de cenas candidatas) e onde fica proibido.
20. Three.js ou projeção oblíqua 2D no Manim; câmera fixa; grade sob o 3D.
21. Fichas do arsenal de referência que serão portadas.

## F. Didática e narração
22. Ideia-mãe por vídeo e a "escada da conta inteira" própria da série (ex.: escalonamento linha a linha com a operação escrita ao lado).
23. Ponte com ensino médio: usa? onde? (máx. ~5 por vídeo).
24. Exemplos e aplicações palpáveis recorrentes (para a voz conversar).
25. Pronúncia: símbolos novos e como escrever na narração (testar no ElevenLabs antes do EP. 01 se houver dúvida).
26. Notação fixa (ex.: vetor em negrito ou com seta; sen; T só período).
27. Integradores: nível, número de exercícios, estilo de enunciado.

## G. Fechamento
28. Gancho de série (próximo vídeo) e CTA: algo próprio?
29. Capa: tema/cores para o gerador de capas.
30. O que NUNCA fazer nesta série (lista curta, ex.: estrelas, arame 3D, amarelo ao lado do ciano).

## Saída
- `SERIE_<nome>.md` (modelo: `SERIE_algebra_linear_RESERVADO.md`, 8 seções).
- `assets/<serie>/`: `fundo.py` (gera o PNG e aplica na câmera) + `paleta.py` (dicionário TOK símbolo → cor), para o padrão viver no código, não só no texto.
- No HANDOFF v1 do 1º vídeo: seção "Registrar o padrão da série" (criar `docs/series/SERIE_<nome>.md`, `assets/<serie>/`, linha no `docs/decisoes.md`, campo `padrao_serie:` na ficha).

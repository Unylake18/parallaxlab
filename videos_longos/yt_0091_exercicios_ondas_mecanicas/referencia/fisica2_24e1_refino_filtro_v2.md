# Filtro do refino externo (Gemini) · yt_0091 · EP. 19 · narração v1 → v2

Base: a minha narração v1 (6.224 palavras). O parecer trouxe 11 alertas, 4 achados de pacote e 58 trocas. Entraram **52 trocas** (algumas ajustadas); **6 recusadas**. Resultado: narração v2 com **6.924 palavras ≈ 38:28**, **154 gatilhos idênticos em ordem** (nenhuma âncora encurtou), proposta v1.2 com a fala atualizada, gatilhos v2 com as 26 linhas ✓/⚠ restauradas.

## Alertas conferidos por mim (todos confirmados)
1. E2-2: "mil setecentos e cinquenta milésimos de metro por segundo" era 1,75 m/s; a conta dá 1,745 mm/s. Corrigido para "quase dois milésimos de metro por segundo" (a frase seguinte já diz 1,75 mm/s).
2. E1-2: a derivada em x só vira −ω² depois de multiplicar por v². Entrou a explicação (e o argumento "função só do tempo ≠ função só da posição").
3. E7-1: rampas trocadas na fala. Certo: de 2 a 12 m são 10 m (longa, atrás), de 12 a 17 m são 5 m (curta, na frente); a subida rápida da mão sai na frente. Redigi a correção por conta própria.
4. E10-2: perguntava onde o som "some e dobra", contradizendo o E10-3 (mínimo não é zero, máximo é 3/2). Fala e título da cena corrigidos ("se cancela / se reforça").
5. E10-2: o corte pelo plano perpendicular a AB que passa por O dá **anéis concêntricos**, não hipérboles (as hipérboles estão no plano que contém A e B). Corrigido.
6. E10-3: "a sobre d, três a sobre dois d" arrisca o TTS ler "a" como artigo; passou para razões de amplitude ("metade", "uma vez e meia"), a tela mostra a/d, 3a/2d, a/2d.
7. E6-2: a fórmula de ρ e τ vale em qualquer emenda (não só "para um fio mais lento") e o sinal v₂ − v₁ fica explícito; entrou a energia invariante (57 %) na ordem 1-3-2.
8. E4-1/E4-2: μ = 88,7 g/m (a fala truncava para 0,088 kg/m) e a massa em gramas com as incertezas na mesma unidade.
9. Precisões: kA = 7,85·10⁻⁶; a_máx/g = 645 (era "seiscentas"); 408 Hz fica entre sol e sol sustenido (mais perto do sustenido); o ajuste do afinador é "para mais ou para menos".
10. A1 faltava o vídeo de Dispersão; 11. S1 listava 12 problemas e dizia "treze" (faltava o tsunami). Corrigidos.

## Achados do pacote v1 (tratados)
- **Bug real:** as 26 linhas ✓/⚠ da coluna sumiram de `gatilhos_v1` **e dos alvos** (o parser ignorava o símbolo antes da crase). Corrigido nos dois; o `qa24e1.py` agora desenha ✓ e ⚠.
- Ordem das etiquetas `OS MODOS` → `O PIANO` no A1/S1 (proposta, alvos e handoff).
- Cabeçalho de cena com `(Sears …)`/`(Moysés …)`: tirado dos alvos e da narração (livro nunca na tela). Fala sem "livro" (2 ocorrências removidas).

## Recusadas (6) e ajustes
| Item | Âncora | Motivo |
|---|---|---|
| 7 | E1-1 | troca seis resultados por "quase vinte e oito hertz"/"como aparece na tela": a voz deve dizer o resultado |
| 26 | E5-2 | esconde o resultado da integral (0,639 · 1,645); fica o original |
| 33 | E7-1 | perde o zero em onze e os pontos que a tela mostra |
| 35 | E8-1 | troca resultados por "está na tela" e inventa a caixa de ressonância |
| 36 | E8-1 | só repete a fórmula com palavras vagas |
| 50 | E11-3 | quatro resultados viram "quase quinhentos"/"passa de setecentos" |

Ajustes nos aceitos: 16 (E2-2, redação própria), 21 (sem a "lâmpada de LED"), 22 (88,7 g/m dito inteiro), 23 (cabo: só o princípio, sem a afirmação sobre engenharia), 32 (E7-1, redação própria), 37 (só o 3º trecho: fator 2 × 4 = 8), 42 (marcador do ensino médio preservado), 44 (só a troca das letras nos dois primeiros negritos; a fórmula de x fica), 51 (sem "de aço").

## Tags
O parecer trocou os 24 `[calm]` por `[calm, satisfied]` e pôs `[thoughtful, emphatic]` e `[short pause]`. **Recusado em bloco**, como nos vídeos anteriores (tag combinada e pausa saem): ficam `[curious]`, `[thoughtful]`, `[excited]`, `[happy]`, `[calm]`.

## O que ainda vale ouvir no teste de voz
"tsunami", "quilohertz", "sol sustenido", "ômega zero", "cravelha".

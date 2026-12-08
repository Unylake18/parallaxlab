---
titulo: Padrão da série ÁLGEBRA LINEAR (reservado; discussão em outra thread)
versao: v0 · 2026-12-07 · ESQUELETO. Preencher quando o Kaio decidir.
---

Este arquivo é também o MODELO de qualquer `SERIE_*.md` nova. Cada série responde às mesmas 8 perguntas (herda o resto de `PADRAO_COMUM_longos.md`):

1. Nome público, prefixo do EP e tag do canto: `ÁLGEBRA LINEAR · EP. NN` (a confirmar).
2. Fundo: cor/degradê, parado ou não, grade/retícula (de onde nasce e passo), zona livre, arquivo e helper em `assets/<série>/`.
3. Paleta: grandezas da série (vetor, matriz, autovalor, espaço, base, transformação...) com hex; o que NUNCA usar; conflitos com as outras séries.
4. Aparato/leiaute: o que ocupa a esquerda, o que ocupa a direita, grade de alinhamento (múltiplos de quantos px).
5. 3D: quando usa Three.js (ex.: transformação linear em 3D, autovetores/elipsoide); fichas do arsenal portáveis: `transformacao_linear_3d`, `autovetores_elipsoide`, `plano_e_reta_r3`; quando fica 2D.
6. Didática própria: como mostra a matriz (grade de números com colunas coloridas?), operação linha a linha (a "escada da conta inteira" para escalonamento, determinante, autovalor), analogia ensino médio dosada.
7. Narração: como ler matriz, vetor e índices; pronúncia especial.
8. Referência (livro-base), pré-requisitos e exceções ao padrão comum.

Pontos de atenção já conhecidos: não reutilizar o violeta liso do Cálculo nem o petróleo da Física II (evita confundir a série); verde, âmbar e magenta têm dono em outras séries (corrente, ângulo/x, B/momento): se reaproveitar, decidir de propósito. O fundo e o método estão sendo discutidos na thread de Álgebra Linear.

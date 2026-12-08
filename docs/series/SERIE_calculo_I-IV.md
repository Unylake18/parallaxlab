---
titulo: Padrão da série CÁLCULO I–IV (Guidorizzi)
versao: v1 · 2026-12-07 · consolida repo (seção "Série Cálculo I–IV") + memória
---

Longos: yt_0026–yt_0072 (Cálculo III, 3.1–3.12, EP. 01–47) e curtos de divulgação. Série pública: `CÁLCULO III · EP. NN`. Tag do canto: `CÁLCULO III · TÍTULO`. Já no repo: `docs/padrao_video_longo.md` (seção da série) + `assets/calculo/papel.py`.

## Fundo (no repo)
Violeta liso parado na câmera, #18143A → #0F0C26, e grade de quadradinhos iguais #2B2558 (traço 1,2) que NASCE DOS EIXOS: `papel(ax)`; passo 0,25 da unidade (0,5 ou 1 se < 20 px em 1080p); 2 painéis: `papel(ax, area=...)`; sem gráfico: `papel()`. Sem estrelas nem poeira. Render ~2,3× mais rápido.
Falta no repo [só memória]: a grade cobre a TELA INTEIRA (nada de caixa recortada); cartão sem gráfico usa `papel(passo=0.5)`; lupa/painel secundário tem fundo opaco próprio; nos quadros-alvo usar o papel de tela inteira, nunca `papel(a0,a1,b0,b1)`.

## Paleta
Base: cor por família como no EM/Mecânica; x do Cálculo em âmbar #FFC24D (decisão final 2026-11-14: não trocar; se incomodar, reduzir áreas grandes em âmbar ao lado do ciano); superfície ciano; y magenta; campo vetorial verde. Menta/✓ vira branco quando o verde é usado. [confirmar tabela única: hoje cada kit de vídeo define seu TOK]

## 3D
Three.js só onde a câmera trabalha; nunca `ThreeDScene`. [só memória] O 3D precisa estar alinhado na grade: papel de 30 px em todas as cenas (ou projeção oblíqua 2D no Manim com U múltiplo de 30, kx=0,2, ky=0,4 em U=150 para cúpulas), origem fixa em cruzamento, triedro pequeno no canto, superfície opaca em vez de arame, no máximo 2 hastes de ≤ 90 px, setas de campo em meios-inteiros. Corte 2D quando o 3D não basta.

## Didática própria
Toda definição formal com figura (Guidorizzi + didática do Stewart); conta inteira rigorosa (§9); narração lê os símbolos em voz alta com "lê-se…" uma vez e traz aplicação; gancho para o próximo vídeo da série; curto de divulgação de ≤ 3 min por módulo (grade única de 40 px).

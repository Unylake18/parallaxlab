# HANDOFF v2 · yt_0076 · 2.1-T4 · correções do preview (SEM voz, SEM 1080p, SEM entrega)

Fase aberta: **preview visual 960×540/15 fps**. Não criar voz, SRT, master, entrega, commit, branch ou PR. Não alterar template/ nem assets/. Só a unidade yt_0076.

Alvos de referência: `quadros_alvo_v2/` (25 jpg 1920×1080; os de número 01, 02, 05, 06, 07, 09, 10, 11, 12, 13, 14, 16, 24 mudaram; os demais são iguais ao v1). Reproduzir lado a lado e medir o desvio em px. Gerador: `quadros_alvo_v2/qa24.py` + `three/` (tigela3d v2: material fosco, contornos de nível, cubo `eg`=5 cm).

## Regras gerais desta rodada (valem para TODA a cena)
1. **Escala:** o gráfico principal de cada cena ocupa ≥ 45 % da largura; rótulos ≥ 20 px a 1080p (22 nos gráficos), coluna de álgebra 25–30 px. Nenhum texto < 18 px.
2. **Nada cortado pela borda** nem abaixo de y = −3,6. Medir por script: bounding box de cada curva/rótulo dentro de [−7,4; +7,4] × [−3,6; +4,0].
3. **Sem sobreposição:** rótulo × curva × rótulo medido em pixel (≥ 8 px de folga).
4. **Câmera da tigela:** `pos [0,14,20]`, `alvo [0,0.3,0]`, fov 30 (H1); o fundo da tigela e o gelo devem estar sempre visíveis (a borda da frente não pode tapar). No B2-5 câmera por cima, tigela menor no alto à esquerda + lupa 2D (alvo 12).
5. **Material:** tigela fosca (sem reflexo ambiental), contornos de nível finos (#D6E2F2 α .5), cubo de gelo de 5 cm com arestas brancas. Sem brilho, partículas ou sombras.
6. **Animar de verdade:** pêndulos balançam com o ponto magenta percorrendo U(θ) (B3-2); no B3-4 os três pêndulos se movem ligados às retas E₁, 2mgL, E₂; no B2-3 as janelas ×4 e ×16 nascem sobre a curva e as parábolas aparecem pela escrita; no B5-1 legenda "pontos de volta × ⟨r⟩"; no B4-2 inset de zoom no fundo do poço; no B4-4 eixo λ rotulado.
7. **Escrita:** caneta finíssima (glifo a glifo) em todo termo novo; nada de FadeIn de linha pronta (portão FadeIn = 0 real, medido no código e por quadro; os 8 do v1 devem ser removidos).
8. **Portões novos:** (a) nada cortado pela borda; (b) tela vazia > 0,5 s = 0; (c) cubo visível em todo quadro do H1; (d) tamanho mínimo de texto; (e) FadeIn de linha pronta = 0; (f) alinhamento 3D × Manim ≤ 2 px.

## Itens por cena (ver o alvo de mesmo número)
- **01/02 H1:** painel x(t) com origem (−6,1; −2,6), 1,6 u/s; chave de período T e "T = 1,42 s" / "T = 1,69 s" (34 px) ao lado; cosseno fantasma tracejado GEO no 02; linhas "+30 cm"/"−41 cm"; legenda "O COSSENO DE 1,42 s".
- **05:** seta F sai da bolinha (3,4 px, ponta 0,45).
- **06/09:** rótulos de 20 px.
- **07:** barra K vertical na posição da bolinha, rótulo K à esquerda.
- **10 B2-3:** curva em ox = −4,0, oy = 0,3, escala 12; janelas ×4 e ×16 desenhadas sobre a curva; painéis em x = 2,1/4,4/6,7 (largura 2,0).
- **11 B2-4:** arame em ox = −4,0, oy = −2,3, escala 10; U = mgh como cópia magenta 1,45 u acima com tracejado até a bolinha; chave h(x).
- **12 B2-5:** tigela por cima menor; lupa 2D em (−4,15; −2,6), escala 17 u/m, caixa 5,8 × 1,96; tracejados da tigela à lupa; "O FUNDO DE PERTO" à direita da caixa; coluna em x = 1,6.
- **13:** "COMPRIMENTO NATURAL" em (−1,2; 0,52), 16 px, alinhado à direita.
- **14 B3-2:** pivô (−4,0; 3,1), L = 2,4, θ = 25°; U(θ) com origem (−4,0; −3,2); ponto magenta em θ = 25° e tracejado; "70°: 88 %".
- **16 B3-4:** pêndulos em py = 1,4 (px −6,2/−4,0/−1,8) com rótulos; nota da haste em (4,0; −1,3).
- **24 S1:** regra dos sinais com U'' em cada termo.

## Relatório de entrega (obrigatório, sem voz)
Arquivos alterados, quadros conferidos (lista dos beats com tempo), desvio medido em px, custo por quadro do Three.js, portões novos com resultado, pendências. Pare ao concluir; não inicie a fase de voz.

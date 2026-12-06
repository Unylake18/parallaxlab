# Avaliação do preview v2 · yt_0082 · FÍSICA II · EP. 10 · Dois osciladores acoplados e modos normais

Avaliado: `renders/v2/yt_0082_preview_v2_zip_gpt.zip` (540p/15 fps, 18:31,7; 118/118 gatilhos; 12 portões passaram; 9 pranchas; 25 stills 1080p; emendas; QA numérico).

## Veredito

**Quase pronto: desenho aprovado, 7 microcorreções, e já dá para seguir para a narração.** A v2 resolveu os pontos pesados da v1: não há mais nenhum trecho parado ≥ 6 s (era 5, 48 s), o diagrama de corpo livre ampliado ensina a conta das forças, o par ação–reação tem exatamente o mesmo comprimento (287 px nas duas setas), o "+" e o "=" apareceram, as molas ficaram uniformes (passo ≥ 16,5 px) e a soma dos modos bate com a fórmula (3×10⁻¹³ px). As emendas estão limpas (sai tudo, depois entra; 6/6 em ≤ 1 px).

## O que melhorou (não mexer)
B1-2 (DCL do bloco 1 nascendo seta a seta), B1-3 (par ação–reação alinhado; −kx₂ e −κ(x₂−x₁) legíveis), B2-4 (janela congela, chaves nas cristas), B4-2 (condições iniciais com x₁₀/x₂₀ nas setas), B4-3 (três bancadas animadas), B4-5 (molécula com translação), S2 (mola fraca em bobina, curvas nascendo), acabamento de molas e blocos.

## Microcorreções (7)

| # | Cena | Problema medido/visto | Correção |
|---|------|-----------------------|----------|
| 1 | B4-4 (≈ 942–981 s) | Q-SOBRE-SETA **−1 px**: o rótulo "q₂ (1, −1)" cruza a própria seta; em 976 s "q₁ (1, 1)" e "q₂ (1, −1)" se sobrepõem entre si e ao ponto branco | Rótulo ≥ 12 px de qualquer seta/ponto/curva, do lado de fora do ângulo formado pelas duas setas; quando as duas setas ficam menores que 1 u (perto da origem), os rótulos saem (apagar, sem FadeIn de linha pronta) e voltam quando as setas crescem |
| 2 | B4-3 (891–929 s) | "+" e "=" estão sobre a parede hachurada à direita (pequenos, 20 px); "4 cm" quase encosta (10 px) no título "MODO 1 · 4 cm · EM FASE" | "+" e "=" brancos, 32 px, no começo do rótulo da linha ("+ MODO 2 · 2 cm · EM OPOSIÇÃO", "= SOMA · A BANCADA DE VERDADE"); números "4 cm", "2 cm", "−2 cm", "6 cm" ≥ 14 px de distância do título e da seta |
| 3 | B4-5 (985–1047 s) | Translação quase imperceptível (≈ 9 px em 22 s) e os 2 átomos "andam" para a esquerda com as setas apontando para a direita; metade inferior da tela ainda vazia | Translação ≥ 1 u (120 px) em ida suave a cada ≈ 10 s no sentido da seta; centro da molécula em y = −1 (metade de baixo aproveitada); tudo o mais igual |
| 4 | B2-4 (≈ 524–574 s) | 1ª crista da chave de T₁ com 6 px de erro (no limite) | Chaves de T₁ e T₂ exatamente nas cristas (≤ 3 px a 1080p); conferir que "T₂ ≈ 0,785 s" fica ≥ 12 px da curva de q₂ |
| 5 | B1-3 (≈ 241–279 s) | As setas +κ(x₂−x₁) e −κ(x₂−x₁) ficam a 24 px uma da outra, entre linhas tracejadas | Afastar para 36 px (y = −1,35 e −1,65) mantendo o mesmo comprimento (≤ 1 px de diferença) |
| 6 | B4-2 (852–891 s) | 40 % inferior vazio enquanto a coluna da direita cresce | Liberdade: descer o piso da bancada para y = 0 só nesta cena (origem inteira) e usar a folga para as setas de x₁₀/x₂₀ maiores; sem elemento novo |
| 7 | S2 (1093 s) | Na emenda do CTA, os eixos e a etiqueta "1 u = 1,25 s" nascem antes da curva e a etiqueta aparece rabiscada junto do "t" | Escrever a etiqueta só depois dos eixos completos, ≥ 12 px do "t"; nenhuma outra mudança |

## Observações sem ação
- Parado ≥ 6 s: nenhum; 5,8 % dos quadros sem mudança (informativo).
- B1-1 e B2-x mantêm o terço inferior vazio nas fases de montagem: aceito (cena de introdução / gráfico cabe só na janela).
- Sem Three.js neste vídeo (decisão da proposta); o "3D" que você via era a bancada, agora com acabamento.

## Próximo passo
HANDOFF FINAL (microcorreções + voz da narração v1.1 + sincronia + 1080p + master + legenda + entrega). A narração v1.1 já passou pelo refino do Gemini filtrado (118 gatilhos, ≈ 18:21).

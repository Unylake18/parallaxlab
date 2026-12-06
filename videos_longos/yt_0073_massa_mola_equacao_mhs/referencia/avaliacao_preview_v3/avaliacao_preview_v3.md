# Avaliação do preview v3 — yt_0073 · FÍSICA II · EP. 01 (massa–mola)

Vídeo: yt_0073_preview_v3_540p15.mp4, 21:19,5 (igual ao v2). Conferido em 213 quadros (1 a cada 6 s, planilhas de contato; os tempos das planilhas têm ±3 s), nos stills 1080p, nos 24 portões do QA e por medição de pixel nos pontos suspeitos (posição do bloco no B1-2, aliasing das planilhas).

## Veredito

**O desenho está aprovado para seguir. A tela só pede 5 microcorreções, que cabem no HANDOFF FINAL sem outra rodada de preview.** Os 12 itens do v3 (C1–C11 e N1) foram atendidos e os 24 portões do QA passam. Ainda não vai para a voz por causa do fluxo combinado: antes vem o refino Gemini/GPT da narração v1.4 (e do trailer).

## Conferência dos itens do v3 (visto no vídeo, não só no QA)
| Item | Resultado |
|---|---|
| C1 B3-2, bloco na parede | OK: distância mínima 1,30 u; molas sempre visíveis; gráfico sem encostar no cartão |
| C2/C3 B5-1, cartão e mola | OK: moldura só com `MESMO ω = √(k/m)`, frase abaixo; mola encosta no bloco (0,00 px) |
| C4 margem direita | OK: nenhuma linha passa de x = 7,0 (mas ver M2) |
| C5 S1 e S2 vazios | OK: bancada e gráfico vivos na Síntese; a bancada entra junto da roda; Q-VAZIO = 0 trecho |
| C6 B3-3, C7 B1-4 | OK: bancadas em movimento (janelas de 0,5 s sem movimento = 0); rótulos novos legíveis |
| C8 piso 19 pt | OK fora do trailer (335 textos medidos, 0 abaixo de 19 pt) |
| C10 B2-3, C11 lombada | OK: minigráficos desde o início; lombada atrás da roda |
| N1 gatilho | OK: 52 de palco, maior vão = 50 palavras |
| B1-2 (dúvida do v2) | Resolvido: bloco em x = 1 → 2 → −1 → 1, como nos gatilhos #13–#15; era artefato de amostragem |

## Microcorreções (para o HANDOFF FINAL)
- **M1 · Moldura nasce antes do texto.** A1 (≈ 2:36–2:42): as duas caixas `ENSINO MÉDIO` e `ENSINO SUPERIOR` aparecem vazias; R1 (≈ 3:09–3:18): o cartão grande aparece vazio antes de `F = kx`. Pela regra da caneta, o contorno da caixa se traça junto com o primeiro termo (ou a caixa entra já com o conteúdo). Ver `problemas_v3.jpg`, quadros 1 e 2.
- **M2 · Linhas encolhidas por escala.** O QA registrou 7 linhas reduzidas para caber; 4 ficam visivelmente menores que as vizinhas (×0,86–0,91): B2-3 `v(0) = −Aω sen φ = v₀ > 0 ⇒ … φ = −π/2` (×0,905), B3-2 `T = 2π√(1,0/10) = … ≈ 1,99 s` (×0,864), B4-2 `cos(θ + π/2) = cos θ cos(π/2) − sen θ sen(π/2)` (×0,893), B5-2 `ω = √(98 000/1500) = √65,3 ≈ 8,08 rad/s` (×0,889). Quebrar cada uma em duas linhas no mesmo gatilho (a 2ª entra 0,6 s depois), como já foi feito nas contas do B3-2.6 e B4-3.3, e descer as vagas seguintes. Tamanho único de 27 pt na coluna.
- **M3 · Troca de cena com dois títulos sobrepostos.** Em ≈ 9:03 (B2-1 → B2-2) e ≈ 6:51 (B1-3 → B1-4) o título antigo e o novo ficam empilhados por alguns quadros e sobra um fantasma do desenho anterior. Trocar por corte seco no título (título novo entra no quadro seguinte ao desaparecimento do antigo). Ver `problemas_v3.jpg`, quadros 3 e 4.
- **M4 · Trailer H2 com texto pequeno.** 27 textos do trailer ficam entre 11 e 16 pt (`ÁREA`, `UM PONTO A CADA MESMO INTERVALO DE TEMPO`, `A ÁGUA EMPURRA MAIS ONDE É MAIS FUNDO`, `A FORMA ANDA`, `FOGE DEVAGAR`…). O handoff v3 mandou não mexer no trailer por causa do refino; subir tudo ao piso de 19 pt no mesmo passo em que o refino do trailer entrar (ou cortar os rótulos redundantes).
- **M5 · Palco.** Em todas as cenas de bancada o palco ocupa só ~25–30% da largura, no canto superior esquerdo, e deixa o terço de baixo vazio (B2-3, B4-3, B5-1, B5-2, A1). É a queixa de "representação gráfica". Não ampliei no v3 porque muda o "1 u = 1 quadradinho" da fala. Decisão do Kaio.

## O que está bom (não mexer)
Retícula (15 linhas, desvio ≤ 1 px), conta inteira, caneta (0 flash), cores, sincronia bloco × cursor (0 px), B4-1/B4-2, gancho da roda, cartão `ENSINO MÉDIO`, seta `v adiantada de π/2`, Síntese com bancada viva.

## Fluxo
1. Kaio decide M5 (palco).
2. Kaio leva a narração v1.4 e o pedido do trailer ao Gemini/GPT.
3. Eu monto o HANDOFF FINAL: M1–M4 (+ M5 se aprovado) + voz + sincronia + 1080p + entrega, usando o texto refinado.

Arquivo de apoio: `problemas_v3.jpg`.

# ENERGIA, FASE E SUPERPOSIÇÃO DE MHS

Série pública: **FÍSICA II · EP. 02**

```
id: yt_0074
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.1-T2
modulo: 2.1 Movimento harmônico simples
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 3, §3.1, §3.2(c)–(e), §3.4 e §3.5(a)–(d); Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.2 e §13.3 (Exemplos 13.3 e 13.4) e §16.7. Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 02 · ENERGIA, FASE E SUPERPOSIÇÃO DE MHS
abertura: gancho curto (roda e bloco juntos + desenho de Lissajous) + bem-vindos + retomada em uma frase (sem trailer); ponte ensino médio → superior em 3 passos (R1; ✓ no B1-1, B1-2, B2-3; selos no B1-3, B1-5, B2-2, B2-5, B3-2)
título: ENERGIA, FASE E SUPERPOSIÇÃO DE MHS
pergunta narrativa: por que a sombra de um pino girando acompanha o bloco na mola, e o que esse círculo diz sobre energia, fase e soma de MHS?
pergunta_central: como a energia, a fase e a superposição do MHS se leem num ponteiro girando (círculo de referência)?
pre_requisitos: 2.1-T1 (x = A cos(ωt + φ), ω = √(k/m)); integral de potência; derivada e regra da cadeia; cosseno da soma, arco duplo e soma em produto; MCU (velocidade tangente, aceleração centrípeta)
payoff_principal: U = ½kx²; E = ½kA² constante e dE/dt = 0; v = ±ω√(A² − x²); K e U com 2ω e média E/2; A = √(x₀² + v₀²/ω²) e φ pelos sinais; MHS = projeção do MCU (x, v, a); plano de fase com raio² ∝ E; A² = A₁² + A₂² + 2A₁A₂ cos Δφ; batimento f_bat = |f₁ − f₂|; elipse dos perpendiculares; MCU = dois MHS em quadratura; Lissajous
aplicações/exemplos: bancada k = 200 N/m, m = 0,50 kg, A = 2,0 cm (Sears Ex. 13.4: E = 0,040 J, v_max = 0,40 m/s; em x = 1 cm, U = 0,010 J, K = 0,030 J, v ≈ 0,35 m/s; K = U em 1,41 cm); largada do Sears Ex. 13.3 x₀ = 1,5 cm, v₀ = 0,40 m/s (A = 2,5 cm, φ ≈ −0,927 rad); fasores 3 e 4 cm (7, 5, 1 cm); diapasões 439 e 441 Hz (Moysés: lá de 440 Hz, 2 batidas/s); construção da elipse com dois círculos (Moysés Fig. 3.34); polarização da luz (uma frase); osciloscópio; harmonógrafo
duracao_alvo: ≈ 22:07 (versão completa)
3d_threejs: hélice do tempo (B2-4: MCU de frente, cosseno de lado; câmera para na vista lateral na transição para o 2D); harmonógrafo (B3-6: papel e caneta em dois MHS perpendiculares, figura 2:3; câmera termina de cima)
solido_3d: nenhum do arsenal Blender (hélice e harmonógrafo são geometria nova simples em Three.js; bloco, mola, roda e gráficos são 2D no Manim)
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; eixos sobre a retícula de 1 u; retícula em fade durante o 3D; nada abaixo de y = −3,6 u
física/matemática congelada: x a partir do equilíbrio, positivo à direita; U = 0 no equilíbrio; plano de fase (x, v/ω) com escalas iguais; φ no 4º quadrante pelos sinais (cos φ = 0,6, sen φ = −0,8); fasores somados ponta com cauda; batimento contado pelo módulo do envelope; δ = −π/2 ⇒ círculo anti-horário
hipóteses: sem atrito nem amortecimento (o encolhimento do harmonógrafo é só visual); Hooke válida no trecho usado; superposição de soluções da mesma equação linear
cores: x, A, y, B laranja #D2823A; x₁/A₁ #F2A65E e x₂/A₂ #B8692E; v, ω, f violeta #9C8CFF; a verde #3FE08B; F azul #5AA2FF; k azul-gelo #9CC7FF; m rosa #FF7EB6; φ, θ, Δφ, δ âmbar #FFC24D; K ciano #35D9FF; U magenta #EA63FF; E branco; corpos aço #7A8696 com borda na cor da grandeza
gancho do próximo: harmonógrafo sem mola, "COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?"; pago pelo 2.1-T3 (pêndulos, yt_0075 · EP. 03)
```

Números provisórios (yt_0074 · EP. 02), combinados com o 2.1-T3 (yt_0075 · EP. 03).

## Arquivos

- `k74.py` (kit: cópia renomeada do `k73.py` do EP. 01 + barra de energia, ponteiros/fasores, plano x–y, grade do painel, camada 3D por quadro e troca de opacidade da retícula), `cena.py`, `sec_h.py` (PH), `sec_a.py` (PA), `sec_b1.py` (PB1), `sec_b2.py` (PB2), `sec_b3.py` (PB3), `sec_s.py` (PS).
- `gerar_ancoras.py` → `ancoras.json` (fala estimada a 3 p/s da narração v1.1; 116 gatilhos em negrito).
- `threejs/`: `r74.js` (render por quadro, fundo transparente), `tl74.py` (timelines das duas cenas a partir das âncoras), `helice/` e `harmonografo/` (cena.html, cena.js, timeline.json, quadros `q540/` e `q1080/`, `pontos_540.json`/`pontos_1080.json`).
- `gerar_sem_reticula.py` → `fundo_sem_reticula_*.png` (só para a troca de opacidade da retícula durante o 3D).
- `render.sh`, `still.sh`, `seco.sh`, `montar.py`, `qa74.py`, `qa3d74.py`, `qa_emendas74.py`, `qa_montagem.py`, `gera_comparacao.py`, `compara.py`.

## Estado

| Lote | Âncoras | Render 540p15 | QA |
|---|---|---|---|
| P0 | — | sem render | já aplicado pelo yt_0073 (asset, helper e seção da Física II já existiam) |
| PB1 | B1-1 a B1-7 | 375 s (última passada) | alvos 04–10 conferidos; FLASH 0; MHS 0 px; sincronia barra/segmento/cursor 0 px |
| PB2 | B2-1 a B2-6 (hélice Three.js no B2-4) | 391 s | alvos 11–16 conferidos; hélice × cosseno 1,19 px; Q × sombra × bloco 0 px |
| PB3 | B3-1 a B3-6 (harmonógrafo Three.js no B3-6) | 463 s | alvos 17–23 conferidos; harmonógrafo × 2:3 1,49 px; B3-2.2 em duas sublinhas |
| PH | H1 | 29 s | alvo 01; sombra × bloco 0 px |
| PA | A1, R1 | 49 s | alvos 02, 03 |
| PS | S1, S2 | 30 s | alvos 24, 25; CTA sozinho após self.clear() |
| Montagem | PH, PA, PB1, PB2, PB3, PS | — | preview 22:20,33 (20 105 quadros); 16/16 portões (renders/v1/qa/resumo_portoes_v1.txt) |

### v2 (handoff v2, 2026-11-29): G1–G5 e correções por cena
| Lote | O que mudou | Render 540p15 | QA |
|---|---|---|---|
| PB1 | equilíbrio em x = −4, pisos e origens inteiros; cartão sobre o desenho; B1-3 ×1,3 e oscilando no fim; B1-4 uma escala (bloco sobre o marcador); legendas K/U junto das curvas | 308 s | alvos 04–10; folgas OK |
| PB2 | triângulo/eixos em (−5; −1); a_Q afastada 0,28 u; hélice v2 (oblíqua 25°/35° parada 3 s, parede com o cosseno, chave T, ponto sempre em movimento); B2-5 bloco na vertical do ponto; B2-6 círculo ×1,4 e legendas | 402 s | alvos 11–16; hélice × cosseno 1,21 px |
| PB3 | fasores ×1,5 sem "GIRA RÍGIDO"; B3-2 rótulos junto dos vetores e curva resultante; B3-3 faixa em x ∈ [−6; 0]; B3-4 círculos de raio verdadeiro e blocos com mola; B3-5 projeções e blocos; harmonógrafo v2 (papel só em x, caneta só em y, ≤ 6 laços) | 403 s | alvos 17–23; harmonógrafo × 2:3 1,38 px |
| PH | roda R = 1,5 em (−4; 1), anteparo y = −1, painel 4 × 4 com cantos inteiros | 23 s | alvo 01 |
| PS | síntese maior e centrada; gancho com massa em fio (sem L, g, fórmula); tela vazia 0 s | 26 s | alvos 24, 25 |
| PA | não mudou (render do v1 reaproveitado) | — | alvos 02, 03 |
| Montagem | preview v2 22:20,33 | — | 18/18 portões (renders/v2/qa/resumo_portoes_v2.txt) |

### v3 (handoff v3, 2026-11-29): microcorreções M1–M7
| Lote | Mudança | Render 540p15 | QA |
|---|---|---|---|
| PB1 | M6: B1-3 e bancada do B1-6 descem 1 u (equilíbrio em x = −4 mantido) | 452 s | folgas M6 ≥ 63 px |
| PB2 | M4: legendas do B2-4 em 20,5 pt | 458 s | — |
| PB3 | M1/M2: harmonógrafo com mesa em contorno, papel translúcido, sem hastes no carro; M3: rótulo x do plano 0,3 u para dentro; M5: fasores do B3-3 ×1,5 com A1 no eixo | 644 s | 3D 1,21 / 1,38 px; folgas M3 ≥ 36 px |
| Montagem | preview v3 22:20,33 | — | 18/18 portões (renders/v3/qa/resumo_portoes_v3.txt) |

### Final (handoff final, 2026-11-29): voz, sincronia, 1080p e entrega
| Etapa | Resultado |
|---|---|
| Voz | ElevenLabs v4 (qw7jgPZWOKrl10GsjQ82, eleven_v4), narração v1.2 sem edição; `audio/narracao_final.wav` 1430,72 s |
| Âncoras | voz real (alinhamento forçado), 4405/4405 palavras; 116/116 gatilhos, atraso máx +0,07 s |
| Render | 1080p30 CRF 14.0, 6 lotes; master `renders/yt_0074_master_final_1080p30.mp4` 42922 quadros = 23:50,73 |
| Three.js | hélice e harmonógrafo em 1920×1080: 1,21 / 1,38 px; 0,090 / 0,089 s por quadro |
| QA | 18/18 portões (`renders/final/qa/resumo_portoes_final.txt`); paradas 10,2 % justificadas (`paradas_final.txt`) |
| Legenda | `legenda.srt` (382 blocos) |
| Entrega | `entregas/Vídeos Longos/Física II/Física II - EP 02 - Energia, fase e superposição de MHS - 0074/` |

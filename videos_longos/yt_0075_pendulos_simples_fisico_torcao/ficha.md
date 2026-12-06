Série pública: **FÍSICA II · EP. 03**

# PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO

```
id: yt_0075
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.1-T3
modulo: 2.1 Movimento harmônico simples
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 3, §3.3 (a)–(d); Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.4 (MHS angular), §13.5 e §13.6 (Exemplos 13.8, 13.9 e 13.10). Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 03 · PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO
abertura: gancho de episódio (paga "COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?": 10° × 70° descompassam; aço × madeira juntos) + bem-vindos + retomada de 1 frase; ponte ensino médio → superior (R1; ✓ no B1-3 e B2-2; "só para ângulo pequeno" no B3-1; selos no B3-1, B4-3, B5-1)
título: PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO
pergunta narrativa: com a gravidade no lugar da mola, ainda é MHS? por que dois pêndulos iguais soltos de 10° e 70° se desencontram, e os de aço e de madeira não?
pergunta_central: quando um pêndulo faz MHS, qual é o seu período, qual o erro da aproximação de pequenos ângulos, e como a mesma ideia vale para o pêndulo físico, o de torção e a água no tubo em U?
pre_requisitos: equação do MHS e sua solução; segunda lei de Newton para rotação (Iα = τ); momento de inércia e eixos paralelos; conservação da energia; derivada e integral (arco-seno)
payoff_principal: θ'' = −(g/L) sen θ; sen θ ≈ θ com erro tabelado; T = 2π√(L/g) sem a massa; período exato pela integral da energia e T = T₀(1 + θ₀²/16 + …); T = 2π√(I/mgd), l_eq = I/(md), centro de oscilação recíproco; τ = −κθ, T = 2π√(I/κ); tubo em U ω² = 2g/l; ω² = restauração/inércia
aplicações/exemplos: pêndulo de 1,000 m (2,007 s; relógio de pêndulo); 4L ⇒ 2T; Lua (4,94 s); 10°/23°/70° (0,19 %, 1 %, 10 %); régua de 1 m pela ponta (1,64 s; l_eq = 0,667 m; pendurada em C, mesmo período); perna e T. rex (2,9 s; 1,4 m/s); disco de 2,0 kg e 10 cm (κ = 0,099 N·m/rad; I de peça nova = 0,0225 kg·m²); roda de balanço; balança de torção; tubo em U de 0,50 m (1,00 s)
duracao_alvo: ≈ 20:21 (versão completa, v1.1)
3d_threejs: pêndulo de torção (B5-1, B5-2): disco no fio vertical com faixa que torce, câmera três-quartos de cima; timeline.json com o centro do disco, um ponto da borda (para θ) e a ponta do fio
solido_3d: nenhum do arsenal Blender; geometria de pendulo_simples só como referência de estilo para o pêndulo de torção portado para Three.js
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; gráficos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; no Three.js a retícula sai em fade
física/matemática congelada: θ da vertical, positivo com a bolinha à direita (anti-horário), em radianos; fio inextensível sem massa; sem ar nem atrito; g = 9,80 m/s² (9,8 nos números arredondados); tração = F_T; série T = T₀(1 + θ₀²/16 + 11θ₀⁴/3072); régua com I_cm = mL²/12; torção no regime elástico
hipóteses: oscilações num plano (simples, físico); eixo fixo; corpo rígido; líquido ideal no tubo em U
cores: θ, θ₀ âmbar #FFC24D; s, z laranja #D2823A; ω, T, f, dθ/dt violeta #9C8CFF; g verde #3FE08B; m, M, I rosa #FF7EB6; L, d, l_eq, R, l, S cinza #B8C4DA; peso, F_T, τ azul #5AA2FF; κ azul-gelo #9CC7FF; U magenta #EA63FF; E branco; corpos aço #7A8696
gancho do próximo: pêndulo, tubo em U e bolinha numa tigela torta oscilando pouco; "POR QUE O FUNDO DE TODO VALE VIRA MOLA?"; resposta não dita; cumprir no 2.1-T4
```

## Estado

Fase aberta: preview silencioso 960×540 / 15 fps (handoff v1, 2026-11-29). Padrão da Física II já no repositório (`assets/fisica2/`, `docs/padrao_video_longo.md` seção "Série Física II"): usado `aplicar_fundo_fisica2`.

| Lote | Âncoras | Render 540p15 | QA |
|---|---|---|---|
| P3D | torção Three.js (B5-1) | 61 quadros 960×540 + 61 a 1080p, ≈ 100 ms/quadro | conta × projeção 0,008 px; fita com topo parado; MHS T = 2,0 s exato (`renders/v1/qa/alinhamento3d_p3d_v1.txt`) |
| PB1 | B1-1 a B1-4 | 397 s (3D 1037 quadros, 76 ms/q) | alvos 05–08 conferidos; FLASH 0; B1-4 para em θ = 0 |
| PB2 | B2-1 a B2-3 | 415 s (3D 1597 q, 83 ms/q) | alvos 09–11 conferidos; FLASH 0 |
| PB3 | B3-1 a B3-3 | 537 s (3D 2109 q, 91 ms/q) | alvos 12–14 conferidos; pontos da EDO sobre a curva exata 0,000 px; FLASH 0 |
| PB4 | B4-1 a B4-4 | 480 s (3D 2728 q, 94 ms/q) | alvos 15–18 conferidos; régua e fantasma com o mesmo integrador (fase 0°); FLASH 0 |
| PB5 | B5-1 a B5-3 | 371 s (3D 1897 q, 117 ms/q) | alvos 19–21 conferidos; 3D sai em θ = 0,000000° no quadro; FLASH 0 |
| PH | H1 | 183 s (3D 620 q, 90 ms/q) | alvos 01–02; oposição em τ = 11,000 s (θ10 = 9,978°, θ70 = −69,878°); FLASH 0 |
| PA | A1, R1 | 162 s (3D 84 q) | alvos 03–04; FLASH 0 |
| PS | S1, S2 | 127 s (3D 379 q) | alvos 22–23; FLASH 0 |

Preview v1 montado em 2026-11-29: `renders/v1/yt_0075_preview_v1_540p15.mp4` (20:33,33, 18 500 quadros); emendas 0 px; portões em `renders/v1/qa/resumo_portoes_v1.txt`.

### Rodada v2 (handoff v2 de correções, 2026-11-29)

| Lote | Render 540p15 (seco · 3D · manim) | QA v2 |
|---|---|---|
| PH | 121 s · 3D 549 q (82 ms/q) | alvos 01–02; pivôs (±3; 3); sem metrônomo; pêndulos no 1º quadro; FLASH 0 |
| PA | 137 s | alvos 03–04; troca cruzada com o fim do PH e entre A1 e R1; FLASH 0 |
| PB1 | 501 s · 3D 961 q | alvos 05–08; retângulo da decomposição; F_T no meio da seta; B1-4 na coluna 1,75/1,0; seta × rótulo ≥ 12 px |
| PB2 | 536 s · 3D 1604 q | alvos 09–11; gráfico em (−4; 0) com eixo F; marcador âmbar na cossenoide; FLASH 0 |
| PB3 | 543 s · 3D 1750 q | alvos 12–14; fantasma em fio/anel tracejados; graus a cada 15°; legenda legível |
| PB4 | 639 s · 3D 2662 q (104 ms/q) | alvos 15–18; réguas em u inteiros; T. rex novo (marcha de compasso, pé plantado, Δx = 5,16 u) |
| PB5 | 500 s · 3D 1295 q | alvos 19–21; τ pela frente do disco (fora do fio); 3D sai em θ = 0 |
| PS | 232 s · 3D 321 q | alvos 22–23; síntese com os cinco sistemas desde o 1º quadro |

Preview v2 montado: `renders/v2/yt_0075_preview_v2_540p15.mp4` (20:33,33, 18 500 quadros); portões em `renders/v2/qa/resumo_portoes_v2.txt`.

### Rodada v3 (handoff v3 de microcorreções, 2026-11-29)

| Lote | Render 540p15 |
|---|---|
| PH | seco 11s · 3d 44s · manim 85s · total 140s |
| PA | seco 21s · 3d 12s · manim 97s · total 130s |
| PB1 | seco 49s · 3d 0s · manim 355s · total 404s |
| PB2 | seco 27s · 3d 128s · manim 341s · total 496s |
| PB3 | seco 49s · 3d 0s · manim 386s · total 435s |
| PB4 | seco 53s · 3d 250s · manim 441s · total 744s |
| PB5 | seco 119s · 3d 41s · manim 512s · total 672s |
| PS | seco 15s · 3d 41s · manim 119s · total 175s |

Texto ≥ 18 px de versal (eixos/unidades ≥ 16,7 px), θ pequeno do outro lado do fio, coluna do B3-2 com passo 0,75 u (rola 2 linhas), selo no topo (y = 3,05), T. rex com quadril em x = −3,5 e chave Δx fixa, placa com suporte +0,25 u, inserto da torção em (−5; −2), setas z maiores.
Preview v3: `renders/v3/yt_0075_preview_v3_540p15.mp4` (20:33,33); portões em `renders/v3/qa/resumo_portoes_v3.txt`.

### Rodada FINAL (handoff final, 2026-11-30): microajustes + voz + sincronia + 1080p + entrega

- Texto: `narracao_final.md` = v1.2 (92/92 negritos iguais à lista de gatilhos); `narracao_tags.md` para a síntese.
- Voz: ElevenLabs v4 (voz/modelo fixos), 6 blocos colados sem silêncio inserido, `audio/narracao_final.wav` 1298,40 s; alinhamento forçado 4072/4072 palavras; `gerar_ancoras_voz.py` → ancoras.json (fonte voz real).
- Gatilhos: B2-2 sem mudança de código (o prefixo do `gb` não mudou); 7 `gat` auxiliares trocados para frases da v1.2 (B1-2, B1-4, B2-1, B2-3, B3-3, B4-4, B5-1).
- Microajustes: selo B5-1 em (3,0; 3,05); inserto da torção em y = −2,4; selo B4-3 +0,25 u; selo B3-2 mantido na margem (o handoff pedia +0,25 u para a direita, mas o suporte fica à direita: encostava; 25 px na posição v3); `d sen θ` segue a borda da placa (≥ 0,15 u fora do corpo); coxa do T. rex −15 % (c75.html).
- 1080p30 CRF 14: `fila1080.sh`/`fila1080b.sh` (secas em ordem → r75.js → reais em 2 filas). Master `renders/yt_0075_master_final_1080p30.mp4` (38 952 quadros, 1298,40 s, crf=14.0); legenda `legenda.srt` (361 blocos).
- QA final em `renders/final/qa/` (resumo_portoes_final.txt).
- Entrega: `entregas/Vídeos Longos/Física II/Física II - EP 03 - Pêndulos simples, físico e de torção - 0075`.

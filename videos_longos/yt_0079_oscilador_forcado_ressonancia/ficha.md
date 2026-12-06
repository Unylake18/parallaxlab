Série pública: **FÍSICA II · EP. 07**

# OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA

```
id: yt_0079
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.2-T2
modulo: 2.2 Oscilações amortecidas e forçadas
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 4, §4.3 (a)–(c) e §4.4 (a)–(b) com os Exemplos; Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.8. Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 07 · OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA
abertura: gancho de episódio (motor sacudindo a ponta da mola em três ritmos: copia, quase parado e ao contrário, enlouquece) + bem-vindos + retomada de 1 frase; ponte ensino médio → superior (R1; ✓ no B3-2, B3-5 "quase", B5-3; selo no B3-3, B3-4, B4-1, B4-3)
título: OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA
pergunta narrativa: por que só um ritmo faz o bloco enlouquecer?
pergunta_central: qual é o movimento de um oscilador amortecido sacudido por uma força senoidal, desde o instante em que o motor liga, e o que fixa a amplitude e o atraso da resposta?
pre_requisitos: MHS e sua solução; ponteiros girando (fasores); oscilador amortecido subcrítico e^{−γt} cos(ω_d t + φ); derivada de seno e cosseno; limite por derivada (L'Hôpital em uma linha)
payoff_principal: m ẍ + b ẋ + k x = F₀ cos ωt; F₀ = kD; x = x_h + x_p; transiente × estacionário; C = F₀/(k − mω²) e os três limites; x = (F₀/2mω₀) t sen ω₀t; ponteiros ⇒ A = F₀/√((k − mω²)² + (bω)²), tg δ = bω/(k − mω²); A(ω₀) = F₀/(bω₀); δ(ω₀) = π/2; força em fase com a velocidade; ω_pico = √(k/m − b²/2m²), velocidade com pico exato em ω₀; envelope (F₀/bω₀)(1 − e^{−γt}); batimento do transiente
aplicações/exemplos: bancada (m 0,50 kg, k 20 N/m, ω₀ 6,32 rad/s, D 2 cm, b 0,40 kg/s; 2,2 cm / 15,8 cm / 0,43 cm); balanço; carrinho de bebê na calçada (pedrinhas rápidas); máquina de lavar (1.200 rpm = 20 Hz); taça de cristal; carro numa rotação; alto-falante; rádio; tropa na ponte
duracao_alvo: ≈ 17:15 (3 palavras/s; versão completa)
3d_threejs: taça de cristal com a borda no modo de ressonância (B5-2), câmera de cima → inclinada 35°; timeline.json com a borda projetada; aparatos 2D como camada Three.js ortográfica por quadro (bancada com motor e amortecedor, balanço, máquina de lavar, ícones do B5-3)
solido_3d: nenhum do arsenal Blender; taça de cristal é geometria nova em Three.js (perfil de revolução + borda r(φ,t) = R[1 + ε cos 2φ cos ωt])
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; gráficos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; no Three.js a retícula sai em fade
física/matemática congelada: m ẍ + b ẋ + k x = F₀ cos ωt; F₀ = kD; m = 0,50 kg, k = 20 N/m, D = 0,020 m, b = 0,40 kg/s; ω₀ = √(k/m); ω_d = √(ω₀² − b²/4m²); x_h = B e^{−γt} cos(ω_d t + φ₀) com γ = b/2m; x_p = A cos(ωt − δ), A = F₀/√((k − mω²)² + (bω)²), tg δ = bω/(k − mω²), δ ∈ [0, π]; sem atrito C = F₀/(k − mω²) e x = (F₀/m)(cos ωt − cos ω₀t)/(ω₀² − ω²); ressonância x = (F₀/2mω₀) t sen ω₀t; ω_pico = √(k/m − b²/2m²) = √(ω₀² − 2γ²); B3-5 exagerado com b = 0,7√(km); bancada na tela 1 u = 12 cm; família b = (0,2; 0,4; 0,7; 1,0; 2,0)·√(km)
hipóteses: atrito viscoso linear; Hooke; força senoidal; motor impõe o suporte; amortecedor preso ao chão; pequenas oscilações
cores: x, A, D laranja #D2823A (x_h #F2A65E tracejado, x_p #B8692E); ω, ω₀, ω_d, v, T, f violeta #9C8CFF; F, F₀ azul #5AA2FF; k azul-gelo #9CC7FF; m rosa #FF7EB6; b e b/2m vermelho HEAT #FF5A36; δ, φ₀ âmbar #FFC24D; corpos aço #7A8696; óleo HEAT 20 %
gancho do próximo: família A(ω) com o pico mais fino com menos atrito; "POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?"; cartão "PRÓXIMO VÍDEO: FATOR DE QUALIDADE, LARGURA E ENERGIA" (2.2-T3)
```

## Estado

- Fase aberta: **preview silencioso v1** (960×540 / 15 fps + stills 1920×1080 para QA). Sem voz, SRT, 1080p, master, entrega.
- Padrão Física II: já existente no repositório (`assets/fisica2/fundo.py`, seção no `docs/padrao_video_longo.md`).
- Kit: portado do yt_0078 (k78 → k79), com bancada forçada viva (RK4 h = 1/480 s), jugo escocês, máquina de lavar, balanço, ícones e taça em perspectiva.
- `P3D` (taça): PASSOU · perspectiva fov 25°, câmera 90° → 35° em 3 s (parada seca), ε = 0,06 com s(z) e haste rígida, trinca sem partícula; 681 quadros no B5-2; alinhamento Three.js × Manim (seta dupla) máx 0,008 px em 41 quadros; `threejs/timeline.json`
- `PB1` 151,8 s · `PB2` 171,9 s · `PB3` 260,8 s · `PB4` 150,3 s · `PB5` 122,8 s · `PH` 58,2 s · `PA` 65,0 s · `PS` 66,0 s — todos com FLASH 0, FadeIn 0, borda 0, sobreposição 0 (tempos de render em `rl_<LOTE>.txt`)
- `Montagem + QA`: **13/13 portões** (`renders/v1/qa/resumo_portoes_v1.txt`) · `renders/v1/yt_0079_preview_v1_540p15.mp4` (15702 quadros = 17:26,80, ordem PH→PA→PB1→PB2→PB3→PB4→PB5→PS); tela parada 12,2 % (só o CTA ≥ 6 s); 23/23 alvos em `renders/v1/qa/prancha_alvos.jpg`
- **v2 (02/12, avaliação do preview v1):** `renders/v1/yt_0079_preview_v2_540p15.mp4` (mesma duração, 17:26,80). Corrigidos: B4-4 (um rótulo por curva, sem-atrito inteira primeiro, conclusão só depois da curva com atrito, ticks na base), B4-3/B4-2 (ticks na base, envelope e 15,8 cm na mesma cor, vírgula), B5-1 (máquina 1,35× e quase parada em 1.200 rpm), B5-2 (taça menor e centrada, anel em repouso, ε até 0,10, trinca saindo da borda, sem linha-guia), B5-3 (ícones com a mesma entrada), cartão ENSINO MÉDIO (≈ 17 px), S2 (respiro), cursores que somem fora da curva, esc() mais rápido. QA: 12/13 portões; o 7 (movimento) passa no critério de pixels (13,7 %, nenhum trecho ≥ 6 s fora o CTA) e FALHA no critério 2 (2 fps, 33,9 %); justificativa em `qa/tela_parada_justificativa_v2.txt`.
- **v2 (handoff v2, 03/12):** `renders/v2/yt_0079_preview_v2_540p15.mp4` (17:26,80; md5 ≠ v1). Bancada +0,5 u, coluna a x = 1,0 nas cenas com bancada, texto ≥ 24 px e marcas ≥ 20 px, eixos com marcas na base, B4-4 em dois painéis traçados uma vez, máquina 4×4,2 u quase parada a 1.200 rpm, taça no alvo com vista de cima fixa ao lado, ícones iguais no B5-3, cartão ENSINO MÉDIO no canto, S2 com respiro. Cursores correndo em todos os gráficos. QA: **15/15 portões** (`renders/v2/qa/resumo_portoes_v2.txt`); tela parada 5,5 % (pixels) e 5,6 % (2 fps), só título e CTA ≥ 4 s.
- **Preview v3 (03/12/2026, handoff v3, silencioso 960×540/15 fps):** `renders/v3/yt_0079_preview_v3_540p15.mp4`, 17:26,80; 15/15 portões do qa79 + portão 16 (grade) PASSOU + portão 17 (prancha de cursores) conferida; 14 comparações com os alvos v3; tela parada 5,3 % (2 fps) com só A1 (título) e S2 (CTA) ≥ 4 s. Cronometragem em `renders/v3/qa/cronometragem_v3.txt`. Narração/voz/1080p só após aprovação.

## Versão final (04/12/2026)
ENTREGUE: master 1080p30 CRF 14, 1023,43 s, voz v1.2 (1023,44 s), 112/112 gatilhos (atraso ≤ 0,10 s), FLASH 0, tela parada 3,5 %/3,9 %. entregas/Vídeos Longos/Física II/ e Drive. MD5 master c4f0fd74ba6655c904448eb1792d1a56.

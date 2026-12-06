Série pública: **FÍSICA II · EP. 06**

# OSCILAÇÕES AMORTECIDAS: OS TRÊS REGIMES

```yaml
id: yt_0078
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.2-T1
modulo: 2.2 Oscilações amortecidas e forçadas
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 4, §4.1–4.2 e problemas 1–4; Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.7, Exemplo 13.6, exercícios 13.59–13.62; Feynman, Lições vol. 1, cap. 24 (consulta). Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 06 · OSCILAÇÕES AMORTECIDAS: OS TRÊS REGIMES
abertura: gancho de episódio (água, óleo, mel: "QUAL DELES PARA PRIMEIRO?") + bem-vindos + retomada de 1 frase; ponte ensino médio → superior (R1; ✓ no B1-3, B3-1, B4-4; selo no B2-2, B3-2, B4-3, B5-2)
título: OSCILAÇÕES AMORTECIDAS: OS TRÊS REGIMES
pergunta narrativa: três blocos iguais, freados por água, óleo e mel: qual para primeiro, e por quê?
pergunta_central: como um oscilador com força de amortecimento −bv volta ao equilíbrio, quantos comportamentos existem e o que decide entre eles?
pre_requisitos: equação do MHS e solução; energia do oscilador; derivada da exponencial; equação do 2º grau; números complexos e fórmula de Euler (uma linha)
payoff_principal: F_b = −bv; ẍ + 2γẋ + ω₀²x = 0 com γ = b/2m; dE/dt = −bv²; equação característica; r = −γ ± √(γ² − ω₀²); b_c = 2√(km); subcrítico A e^{−γt}cos(ω_d t + φ), ω_d² + γ² = ω₀²; condições iniciais; τ = 1/γ e 1/2γ; decremento δ = γT_d; supercrítico com a lenta ≈ ω₀²/2γ; crítico (x₀ + (v₀ + γx₀)t)e^{−γt}; crítico = o mais rápido sem passar; 0,83 b_c com faixa de 1 %; espiral de fase; lugar das raízes
aplicações/exemplos: água/óleo/mel (m = 0,50 kg, k = 20 N/m; 11,5 / 1,05 / 5,7 s); relógio de pêndulo; sino; amortecedor do carro (Sears Ex. 13.6, b_c = 1,24·10⁴ kg/s); galvanômetro e balança de precisão; violão e diapasão; circuito RLC (uma frase)
duracao_alvo: ≈ 20:47 (3 palavras/s; versão completa)
3d_threejs: espiral de fase (x, v/ω₀, t) com câmera de lado → ao longo do eixo t → recuo (B5-1), timeline.json com origem, eixos e pontos da curva projetados; aparatos 2D como camada Three.js ortográfica por quadro (três bancadas com pistão e líquidos, bancada padrão com amortecedor em corte, zoom do pistão em corte, carro com suspensão, motor com biela do S2)
solido_3d: nenhum do arsenal Blender; espiral de fase é geometria nova em Three.js (tubo ao longo de (x(t), v(t)/ω₀, t) nos três regimes)
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; gráficos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; no Three.js a retícula sai em fade
física/matemática congelada: m ẍ + b ẋ + k x = 0; γ = b/2m; ω₀² = k/m; ω_d = √(ω₀² − γ²); β = √(γ² − ω₀²); bancada m = 0,50 kg, k = 20 N/m (ω₀ = 6,32 rad/s, b_c = 6,32 kg/s); água b = 0,40 kg/s; óleo b = b_c; mel b = 25 kg/s; x₀ = 10 cm, v₀ = 0 (H1, B4-3); faixa de parada ±1 mm; B3-3 x₀ = 6 cm, v₀ = 0 e 40 cm/s; espiral γ = 0,15 ω₀; carro m = 1.100 kg, k = 3,5·10⁴ N/m. Conversão: γ_Moysés = b/m = 2γ (Moysés escreve e^{−γt/2})
hipóteses: força viscosa linear em v; m, k, b constantes; uma dimensão; mola ideal; trilho sem atrito; atrito seco fora do modelo
cores: x, x₀, A laranja #D2823A; v, ω₀, ω_d, T, τ violeta #9C8CFF; a verde #3FE08B; b, γ, β, F_b, P_diss HEAT #FF5A36; k azul-gelo #9CC7FF; m rosa #FF7EB6; F_mola azul #5AA2FF; K ciano #35D9FF; U magenta #EA63FF; E branco; φ âmbar #FFC24D; r, δ brancos; líquidos água #6FA8B8, óleo #C9A24A, mel #D98B2B (35 %); corpos aço #7A8696
gancho do próximo: pistão com motor; "E SE ALGUÉM EMPURRAR?"; cartão "PRÓXIMO VÍDEO: OSCILADOR FORÇADO"; pago no 2.2-T2 (yt_0079)
```

## Estado

- Fase aberta: **preview silencioso v1** (960×540 / 15 fps + stills nativos 1920×1080 para QA)
- Padrão Física II: já existente no repositório (`assets/fisica2/fundo.py` e seção no `docs/padrao_video_longo.md`)
- `P3D`: **PASSOU** · 183 quadros a 15 fps (960×540 em 24,6 s = 134 ms/q; 1920×1080 em 28,9 s = 158 ms/q); alinhamento Manim × Three.js máx 0,014 px a 1080p; vista de lado (Z=0) 0,000 px; roll 0,000°; `threejs/timeline.json` e `alinhamento3d_p3d_v1.txt` gerados
- `PB1`: **PASSOU** · 216,80 s (3252 q), render 462,1 s (seco 23,6 s · 3d 119,7 s · manim 318,8 s); FLASH 0, FadeIn 0, borda 0, seta×rótulo ≥ 19,2 px; alvos 05–07 conferidos em 1080p
- `PB2`: **PASSOU** · 131,33 s (1970 q), render 255,5 s (seco 74,7 s · 3d 0,1 s · manim 180,7 s); FLASH 0, FadeIn 0, borda 0, seta×rótulo ≥ 19,4 px; alvos 08–09 conferidos em 1080p
- `PB3`: **PASSOU** · 315,13 s (4727 q), render 492,6 s (seco 41,1 s · 3d cache 0,1 s [44,6 s 1ª vez] · manim 451,4 s); FLASH 0, FadeIn 0, borda 0, seta×rótulo ≥ 19,4 px; alvos 10–14 conferidos em 1080p (símbolos gregos em MathTex, zero livro na tela)
- `PB4`: **PASSOU** · 285,73 s (4286 q), render 691,2 s (seco 190,0 s · 3d 79,7 s [59,1 ms/q] · manim 421,5 s); FLASH 0, FadeIn 0, borda 0, seta×rótulo ≥ 19,4 px; alvos 15–18 conferidos em 1080p (lupa ×10 exata e carro 3D com suspensão em corte)
- `PB5`: **PASSOU** · 130,27 s (1954 q), render 233,7 s (seco 35,7 s · 3d P3D cache 0,1 s · manim 198,0 s); FLASH 0, FadeIn 0, borda 0; retícula em fade no B5-1 e restaurada no B5-2; alvos 19–22 conferidos em 1080p
- `PH`: **PASSOU** · 37,47 s (562 q), render 157,4 s (seco 99,9 s · 3d 6,4 s · manim 51,1 s); FLASH 0, FadeIn 0, borda 0; congelamento exato aos 2,10 s; alvos 01–02 conferidos em 1080p
- `PA`: **PASSOU** · 60,73 s (911 q), render 165,8 s (seco 59,8 s · 3d 16,0 s · manim 90,0 s); FLASH 0, FadeIn 0; retomada com amortecedor encaixando e cartão R1 completo; alvos 03–04 conferidos em 1080p
- `PS`: **PASSOU** · 80,00 s (1200 q), render 186,1 s (seco 55,9 s · 3d 19,9 s · manim 110,4 s); FLASH 0, FadeIn 0, borda 0, seta×rótulo ≥ 188,6 px; CTA 2 tempos (CTA sozinho em 42,73 s) e motor com biela 3D no S2; alvos 23–24 conferidos em 1080p
- `Montagem + QA`: **PASSOU (12/12 portões)** · `renders/v1/yt_0078_preview_v1_540p15.mp4` (`960×540`, `15 fps`, `18862` quadros = `1257,47 s` = `20:57.47`, ordem `PH→PA→PB1→PB2→PB3→PB4→PB5→PS`); 0 quadros pretos; Q-VAZIO > 0,5 s: 0; FLASH POR QUADRO: 0; emendas ≤ 1 px (`dx=0, dy=0` nas 7 emendas); 24/24 alvos comparados em 1080p nativo (`prancha_alvos.jpg` e `emendas_v1.jpg` conferidos)

**Final (handoff final, 2026-12-02): ENTREGUE (aguardando aprovação do Kaio).** Preview v4 (correções de tela, `renders/v4/`, 1257,46 s, tela parada 14,9 %, `qa78.py` 12/12) → voz v1.1 (`audio/narracao_final.wav`, 1229,20 s = 20:29,20; voz qw7jgPZWOKrl10GsjQ82, eleven_v4, 6 blocos), alinhada por forced alignment (`ancoras.json` = voz real; estimado em `renders/ancoras_estimado_v3.json`; `ritmo_gatilhos.json` regenerado com durações reais).
Render 1080p30 (CRF 14): `renders/yt_0078_master_final_1080p30.mp4` (`crf=14.0`, 1229,200 s, 36.876 quadros; vídeo 1229,185 s), legenda `legenda.srt` (332 blocos). Gatilhos 100/100 com atraso ≤ +0,20 s; FLASH 0, FadeIn 0, borda 0, sobreposição 0, 3D sem PNG 0; áudio sem clipping (pico 0,912) e sem silêncio > 1,2 s.
Entrega: `entregas/Física II - EP 06 - Oscilações amortecidas os três regimes - 0078/` (copiada por `videos/entregar.py`; registro em `videos/entregas_registro.json`). Rastro de construção NÃO apagado.

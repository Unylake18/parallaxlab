# Avaliação do preview v2 — yt_0073 · FÍSICA II · EP. 01 (massa–mola)

Vídeo: yt_0073_preview_v2_540p15.mp4, 21:19,5, 19.193 quadros. Conferido em quadros a cada 6 s (213 quadros), em planilhas de contato, mais os QA do pacote e conferência por diferença de quadros nos trechos suspeitos.

> **Errata (2026-11-29):** os rótulos de cena desta avaliação saíram na ordem de exibição e alguns estavam trocados. Esta versão já está corrigida; a tabela título na tela → âncora → alvo está no §0.2 do HANDOFF v3.

## Veredito

Melhorou muito do v1 ao v2: a estrutura está na malha (parede, equilíbrio, pisos), a conta inteira aparece escrita, só restam 2 trechos de tela vazia (eram 31 intervalos longos) e as bancadas agora vivem na maior parte do vídeo. Mas **ainda não vai para a voz**. Faltam uma rodada v3 curta (11 itens abaixo) e o refino Gemini/GPT da narração. O texto da narração v1.3 pode ir ao refino já, em paralelo, porque nada da v3 muda a fala (só 1 gatilho novo, item N1).

## Correções para a v3 (numeradas)

**Erros de desenho (sem discussão)**
- **C1 · B3-2 (13:30–14:00):** as amplitudes 1/2/3 passam da parede: o bloco atravessa a parede e a mola some. Reduzir as amplitudes para 0,5 / 1,0 / 1,5 u (mesma razão 1:2:3) e manter a mola visível com no mínimo 1 u.
- **C2 · B5-1 (18:54–19:06):** o cartão "MESMO ω = √(k/m): A GRAVIDADE SÓ MUDA O CENTRO" começa à esquerda da coluna e termina na borda direita da tela (corta). Quebrar em duas linhas ou encurtar; cartão dentro de x 4–7.
- **C3 · B5-1:** a mola do bloco "OSCILANDO" não alcança o bloco (folga de ~20 px a 540p). Esticar a mola até o topo do bloco.
- **C4 · Margem direita da coluna:** linhas longas terminam a 936 de 960 px (B2-3 "v(0)…φ = −π/2", B4-2 primeira linha, B5-2 "ω = √(98 000/1500)…"). Margem direita mínima de 0,5 u (60 px a 1080p); se não couber, quebrar em duas linhas na mesma ação.

**Vida e vazio**
- **C5 · Q-VAZIO (portão ≤ 1,5 s):** 1218,07–1228,33 s (Síntese, 10,3 s) e 1254,80–1263,67 s (final, roda sozinha, 8,9 s). Síntese: bancada com cursor viva à esquerda desde o primeiro quadro, as três linhas na coluna. Final: a bancada já presente (apagada) quando a roda aparece.
- **C6 · B3-3 (14:06–14:36):** as duas bancadas ficam quase paradas (diferença de quadros zero em trechos de 1–2 s). Deixar as duas oscilando continuamente, T e 2T, em câmera lenta declarada.
- **C7 · B1-4 (7:18–7:54, ~40 s):** bancada e gráfico parados durante a conversão de unidades. Manter bloco e cursor se movendo.

**Legibilidade**
- **C8 · Rótulos minúsculos:** "IDA E VOLTA EM T", "RELAXADA/EQUILÍBRIO/OSCILANDO", "PICOS: A, Aω, Aω² (ESCALAS NORMALIZADAS)", "MESMOS ZEROS, A CADA 2 QUADRADINHOS", "A 0,020 m (AMPLIADO)", rótulo do cartão ENSINO MÉDIO ficam com 8–11 px a 540p (16–22 px a 1080p). Piso: 13 px a 540p (26 px a 1080p). Cortar o que for dispensável (o "PICOS…" some).
- **C9 · Palco pequeno:** nas cenas B1-3, B2-3, B4-3, B5-1 e B5-2 a bancada ocupa ~25% da largura e ~35% da altura, com 35–40% da tela vazios embaixo. Ampliar o palco ×1,25–1,5 sobre a malha e centrar verticalmente (é a queixa de "representação gráfica" do Kaio).

**Didática e animação**
- **C10 · B2-3 (10:12–10:36):** as duas bancadas existem, mas os minigráficos só entram aos 10:36. Entrar com os traços desde o primeiro gatilho (cursor sobre cada bancada).
- **C11 · B5-2 (19:54):** a lombada aparece como um semicírculo cinza por cima da roda. Desenhar a lombada atrás da roda (ou o carro subindo nela).

**Narração**
- **N1:** maior intervalo sem gatilho = 52 palavras (limite 50), no B5-2, entre "lombada" e "amortecedor". Um gatilho de palco a mais fecha (feito na narração v1.4).

## O que está bom (não mexer)
- B4-1 (três gráficos x, v, a com o cursor) e B4-2 (v adiantada de π/2) ficaram claros; a álgebra de φ no B2-3 agora tem o sinal certo.
- Vinhetas do trailer, CTA e gancho da roda com sombra.
- Q-SOBRE: 44 pares, todos transitórios ou por desenho.

## Não confirmado (conferir no QA, não tratar como erro)
- B1-2: bloco parece deslocado ~1,25 u onde deveria ser 1 u nas ações de palco #14/#15; medir por pixel.
- Selos vazios por frações de segundo antes do texto (A1/B2-3): conferir se é só a transição.
- Algumas bancadas pareceram paradas nos quadros a cada 6 s mas isso pode ser alias com o período; só C6 foi confirmado por diferença de quadros.

## Fluxo a seguir
1. Kaio leva o texto da narração v1.3 ao refino Gemini/GPT (e o pedido de refino do trailer).
2. Eu monto o HANDOFF v3 (C1–C11, N1, alvos novos de B2-1, B4-3, Síntese).
3. Preview v3, avaliação; só então voz, sincronização, 1080p, entrega.

Arquivo de apoio: problemas_v2.jpg (4 quadros: B2-1, B4-3, Síntese, B4-2).

# yt_0077 · 2.1-E1 · Avaliação do preview v3 (540p/15 fps, 46:58)

Avaliado em 2026-11-30 sobre `yt_0077_preview_v3_540p15.mp4`: os 10 portões, os 4 portões novos, a medição preview × alvo, o Q-VAZIO, as emendas, 9 quadros de movimento e os stills 1080p em resolução cheia (01, 05, 10, 12, 13, 14, 19, 25, 28 e, pela medição, os demais).

## Veredito

**A tela está pronta para a voz, com um pacote curto de correções milimétricas que podem ir no mesmo handoff final.** O que o Kaio reprovou no v2 foi resolvido: sólidos com aresta, aparatos ocupando o palco, E5-2 respirando, sem esfera solta no E6-2, sem tracejado no H1, nenhum vazio de palco (Q-VAZIO: 0 trechos, antes 2). O preview v3 bate com os alvos v3 (desvio máx. 0,04 u nas caixas de tinta; 0,001 px na projeção do círculo). Os 10 portões antigos passam; o conteúdo da narração v2.1 não muda.

O que sobrou é pouco e quase todo mecânico (abaixo). Duas coisas dos meus próprios alvos v3 estavam erradas e o QA novo pegou: vetores a 100 px do corpo (E5-1, E6-2) e coordenadas fora da grade de 0,5 u. Assumo; entram na lista.

## Resultado dos portões novos

| Portão | Resultado | Leitura |
|---|---|---|
| Q-VAZIO | 0 trechos | Passou. |
| Q-ARTEFATO | 4 componentes | **Falso alarme.** Aos 52,13 s é o primeiro glifo da caneta escrevendo "BEM-VINDOS AO PARALLAX LAB" (conferi o quadro seguinte, 53,0 s); aos 2.445,60 s é a cena E11-4 saindo em fade. O resíduo do H1 do v2 não existe mais. Ajustar o portão para ignorar glifo em escrita e fade. |
| Q-SETA-CORPO | 4 de 20 fora | **Reais, culpa do alvo:** E5-1 (seta v a 109 px da carne), E6-2 (duas setas F a 110 px da mola), E5-2 (V a 43 px, perto do limite). |
| Q-GRADE | 25 medidas fora | Os alvos v3 usam parede em x = −6,9, círculos em x = −3,8 e cy = 1,4, pisos em −0,6, −1,2, −2,2… Nada disso é múltiplo de 0,5 u. Erro do alvo, não do render. |
| Q-SOBRE (24 px) | 50 rótulos abaixo | 10 estão abaixo de 12 px (os reais, abaixo); 40 entre 12 e 24 px são aceitáveis. Sugiro portão = 12 px, aviso até 24. |

## Correções restantes (v3 → final)

**Reais, por cena:**
1. **E5-1 (queda):** a seta v fica solta, 109 px à direita da carne. Fazê-la nascer na **base da carne** (x = −4,6, de y = 1,86 para baixo 0,9 u) no lugar do tracejado vertical; "v" à direita dela. Na colisão a seta **some** (hoje fica ao lado da carne já pousada), o colchete h **some junto**, e o rótulo m_c não pode ficar em cima de m_p (no quadro do pouso eles se sobrepõem).
2. **E6-2:** as setas F ficam a 110 px da mola. Trazer para x = −5,1 (cauda a 0,3 u da borda da mola); rótulo F à esquerda (x = −5,45); k₁ e k₂ ainda mais à esquerda (x = −5,95).
3. **E6-1 (sem alvo novo):** a mola de baixo está densa (≈ 13 voltas em 2,3 u; regra G6: passo ≥ 0,4 u → 5 voltas). Rótulo "m" encosta no fantasma tracejado (0 px): subir o fantasma 0,1 u.
4. **E11-3:** "v" a 1 px da seta e "θ" a 5 px do arco; afastar 0,15 u.
5. **Rótulos a menos de 12 px (10):** E6-1 "m" (0), E11-3 "v" (1) e "θ" (5), E2 "x" (6), E10-4 "d" (8), E10-3 "CM" (9), E1-2 "v" (9), E4-2 legenda do círculo (10), E10-1 "CM" (10), E4-1 "0" (11). Cada um 0,15 a 0,25 u para longe da borda.
6. **E7:** "MARCA DO EQUILÍBRIO" ainda corta o tracejado dentro da água; o "A" fica solto no alto à esquerda (ligar à haste por um tracinho de 0,3 u ou tirar).
7. **E10-1:** a haste do badalo ainda corta o sino como uma risca branca; passar para 2 px a 60 % (o sino continua com a cor meio enlameada, aceitável).
8. **E12-2:** alto-falante é uma caixa chata cinza; usar `bloco` com chanfro (já existe) em duas peças (caixa + cone) para ter aresta. O violino está bom.

**Grade (Q-GRADE): snap das coordenadas dos alvos** (tudo vira múltiplo de 0,5 u; mexe só em posição, não em conteúdo):
- parede x = −7,0 (era −6,9) em E1, E3 e E11-1; piso/teto em y = −0,5 (E1-1), −2,0 (E1-2), −1,0 (E3), −2,0 (E4, E5-1), −1,5 (E5-2), 3,0 (E6-2 teto); suporte do E10-3 em (−4,5; 3,0);
- circulo do E1-2 em (−4,0; 1,5) e EQ = −4,0 nos E1-1, E1-2 e E3 (o bloco anda junto); círculo do E2 em (−1,5; 0); E4-2 em (−2,5; 0,5);
- E5-2: o centro do círculo em (−2,0; 0,5) já está certo.

**Animação (conferida em 9 quadros):** transições entre lotes passam todas pelo fundo limpo, sem corte seco; E4-2, E5-1, E10-1/2, E11-1/2/3 e E12-2 entram sem sobra. Único problema de animação é o do item 1 (colisão do açougueiro).

## Próximo passo

Sugiro **HANDOFF FINAL num lote só**: as correções acima (alvos v4 só das cenas mexidas) + voz v2.1 (31 âncoras, ≈ 46:40) + 1080p + entrega. A narração já passou pelo refino do Gemini (v2.1); se você quiser passar também pelo GPT antes da voz, é só trazer. Me diga e eu monto.

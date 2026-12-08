---
titulo: Padrão da série MECÂNICA (Física I)
versao: v1 · 2026-12-07 · reconstruído do código (yt_0013–yt_0025) e da memória; marcar [confirmar] para o Kaio validar
---

Longos: yt_0013 a yt_0025 (colisões, momento/impulso, sistemas, centro de massa, foguete, rotação em 6 vídeos). Tag do canto: `MECÂNICA · TÍTULO`. Série pública: `MECÂNICA · EP. N (SUBSÉRIE)`, ex. `MECÂNICA · EP. 5 (ROTAÇÃO DE CORPOS RÍGIDOS)`.

## Fundo
- Céu do laboratório azul espacial, nunca #050816 quase preto: gradiente #0B1A3A → #08122B → #0A1030, vinheta −8%, brilho magenta #EA63FF baixo no horizonte, sem estrelas (ver decisão abaixo). Modelo de gerador: `videos_longos/yt_0024_momento_angular_particula/fundo.py`. Piso com grade ciano só onde há chão e gravidade.
- **DECISÃO (Kaio, 2026-12-07): sem estrelas.** Vídeo novo de Mecânica usa o céu azul com a faixa de baixo rosa/magenta (o brilho #EA63FF no horizonte já usado em yt_0016–0025), sem estrelas e sem `poeira_estelar`, PARADO na câmera (`camera.background_image`; render ~2× mais rápido). Gerar com `ceu(fr_estrelas=0)` do `fundo.py` modelo (yt_0024) ou um helper em `assets/fisica1/`. Os vídeos já entregues (estrelas fixas em yt_0016–0018, andando em yt_0019–0025) não são refeitos.
- Sólidos 3D: contraste, luminância ≤ 85%, rótulos ≥ 0,3 u fora do sólido (repo §7.3).

## Paleta (repo §4 só cobre o EM; a de Mecânica estava só na memória)
Velocidade, ω, período violeta #9C8CFF · força azul #5AA2FF · momento linear magenta · impulso J #9CC7FF · energia dissipada laranja #FF7A3D · aço #7A8696 · massa/inércia rosa #FF7EB6 (rotação; massa que varia: âmbar) · vetor posição #D2823A · ângulo âmbar #FFC24D (arco, não branco) · aceleração e α verde #3FE08B · geometria GEO #B8C4DA. Verde nunca é corrente aqui (conversa com a do EM de propósito).

## Aparato e 3D
Aparato 2D limpo e vetores finos; setas do mesmo comprimento exigem vista frontal ao plano do movimento. 3D em Three.js (modelos: `yt_0015/threejs`, `yt_0016/threejs`); a câmera para exatamente no quadro da transição para o 2D.

## Didática própria
Teoria construída como no Sears (derivar passo a passo, p = mv saindo da 2ª lei); exercícios com situação didática ligada à teoria. Conferir hipóteses (atrito, massa constante, referencial) em voz alta no bloco.

## Pendências a decidir com o Kaio
1. (decidido 2026-12-07: sem estrelas) 2. Cor de massa m (hoje branco/rosa). 3. Livro-base da Mecânica clássica intermediária (pendente no mapa). 4. Tag do canto exata (`MECÂNICA` ou `FÍSICA I`).

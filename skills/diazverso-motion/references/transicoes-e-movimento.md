# Transições e movimento

Como o vídeo passa de um beat ao outro e como cada movimento deve se comportar. Os campos são do contrato `contentlab-motion-v1`; as prévias tocam na aba Documentação do Content Lab como `transicao:<variante>`.

## Passagem entre beats

O campo `transicao` vale para o beat que **entra**. O beat anterior continua montado por baixo durante a passagem.

| `transicao` | O que acontece | Quando usar |
|---|---|---|
| `fluida` (padrão, 0,33 s) | Os elementos do beat que sai somem, o fundo novo cruza por cima e os elementos novos entram. | Mesma cena em sequência, mudança de tom, entrada e saída de aparte. |
| `empurrar` (0,53 s) | A cena nova empurra a anterior no mesmo plano. As duas andam coladas, com aceleração, overshoot leve e rastro no eixo do empurrão. `direcao`: `esquerda` (padrão), `direita`, `cima`, `baixo`. | Passagem preferida do canal entre beats de **tipos diferentes** (obra → título → obra, frase → evidência). Dá a sensação de mesmo plano com beat novo. |
| `janela` (1,3 s) | A palavra do beat anterior vira uma janela recortada nas letras. O contorno neon acende no tamanho do título, piscando, e só então a cena nova (já visível dentro das letras) cresce em ease-in-out suave até a janela ocupar a tela. Texto em `janela`, ou a última palavra do título anterior. | Gancho e títulos de capítulo: a palavra dita abre a cena da obra que prova o que ela diz. Uma ou duas vezes por vídeo. |
| `glitch` (0,33 s) | Falha digital nas cores do personagem: vermelho e azul deslocados como o contorno dele, faixas escorregando, blocos amarelos e de tinta. A troca acontece no meio. | Erro, "não é bem assim", desmentido, virada, entrada do personagem opinando. No máximo uma a cada ~20 s, com o SFX `glitch`. |
| `pixel` (0,4 s) | O beat que sai vira mosaico que engrossa em seis degraus discretos, até quase um bloco só; o beat novo aparece no bloco grande e afina em degraus até ficar nítido. Sem rampa contínua. | Virada de assunto, referência a jogo, tela de computador, mudança de plano "digital". Com parcimônia. |
| `corte` | Troca seca, com `flash` opcional. | Golpe proposital (susto, impacto). |

**Duração (`duracaoTransicao`).** Campo do beat que entra, em segundos, de 0,15 a 3. Vale para `fluida`, `empurrar`, `glitch`, `pixel` e `janela`; é ignorado no `corte`. Sem o campo, cada tipo usa o padrão da tabela. No render, a passagem nunca ocupa mais que 75% do beat que entra: num beat de 1,6 s, a passagem fica em no máximo 1,2 s. Valor fora dos limites faz o `motion_plan_set` recusar o plano. `motion_plan_auto` aceita `duracaoTransicao` e grava o valor em todos os beats que entram com transição.

- Janela de gancho com respiro: `duracaoTransicao` 1,6 a 2, com o beat da obra de 2,5 s ou mais. Prévia: `transicao:janela-lenta`.
- Empurrão mais calmo em vídeo reflexivo: 0,7 a 0,9. Acima de ~1 s o wipe perde o impacto.
- Glitch: mantenha curto (0,25 a 0,45).

Direção do empurrão:

- Mantenha a mesma direção numa sequência: `esquerda` no 16:9 e `cima` no 9:16.
- Inverta (`direita`/`baixo`) só para voltar a um assunto anterior.
- O `cta` sobe (`cima`).

O plano automático (`motion_plan_auto` com `transicoes: "empurrar"`, que é o padrão) já aplica estas regras:

- empurrão entre beats de tipos diferentes;
- janela do título do gancho para a primeira evidência;
- glitch em erro ou discordância;
- aparte com fusão.

Revise as prévias:

- O empurrão precisa de beats com pelo menos ~1 s.
- A janela só funciona se a palavra for curta e legível.

`transicaoLiquida` e `transicaoOnda` não são passagens de beat. São **cenas** entre duas mídias (`cena` → `proxima`), para virar de um momento da obra a outro com forma orgânica.

## Princípios de animação profissional no kit

| Princípio | No kit | Como usar |
|---|---|---|
| Easy in/out | Curvas `ease`, `pop`, `slide`, `anticipate`. Fusão, empurrão, janela, deriva do fundo e Ken Burns aceleram e freiam. | Nada entra ou para em velocidade constante. Em cena nova, usar essas curvas; nunca `interpolate` linear em posição ou escala. |
| Motion blur | `Rastro` / `useRastro`: borrão direcional pela velocidade. Usado no empurrão, nas letras da `queda`, no `pular`, nos golpes do `hudGame` e no chicote do `confronto`. A câmera do `CameraQuadro` borra no zoom. | Movimento rápido deixa rastro no eixo do movimento; parado, fica nítido. |
| Pullback | `evidencia.camera` `zoomRosto` (do rosto para a cena), `elencoCinema`, `capitulo`, `capaQuadrinho` com `camera`. | Revelar contexto depois do detalhe. Dividir em dois beats com a mesma mídia parece um plano só. |
| Parallax | Fundo em plano próprio com deriva; planos 2.5D em elencoCinema, cartaz, confronto, ranking, capitulo, numero, mesas. | Já vem nas cenas; em cena nova, fundo, meio e frente com velocidades diferentes. |
| Match cut / track match | `transicao: "janela"` (a palavra vira janela para a próxima cena) e `titulo` com `saida: "mergulho"` (a câmera entra na palavra e estoura na cor dela). | Ligar a palavra dita à imagem que a prova. |
| Wipe | `transicao: "empurrar"`. | Entre beats de tipos diferentes (ver acima). |
| Glitch | `transicao: "glitch"` e o texto `Punch` (aberração vermelho/azul). | Erro ou virada. |
| Mask reveal | `titulo` `entrada: "mascara"` e `frase` `estilo: "mascara"`. | Revelações calmas, tese, título de capítulo. |
| Split text | `titulo` e `frase` entram no ritmo da voz (tempos da transcrição; `tempos` fixa à mão); `falaFlutuante` palavra por palavra. | Sempre com narração transcrita; conferir que a palavra aparece quando é dita. |
| Tirar a cara de digital | Grão, linhas e vinheta (`Film`), halftone da luz de cinema, TV nas obras e `textura` do plano (`filme`, `papel`, `nenhuma`). | `filme` por padrão; `papel` em vídeo de HQ ou ensaio. |

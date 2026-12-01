# Princípios de animação profissional: auditoria e próximos passos

Origem: lista que o criador trouxe de um vídeo sobre animação profissional. O kit foi auditado contra ela (ContentLab 3455262), as lacunas foram preenchidas (ContentLab 6ab5696, 2f1ae70, 253882e) e os plugins atualizados (plugin 1.34.0, skill nova `diazverso-criar-cenas`).

## A lista, e o que verificar em cada item

1. **Easy in/out** (acelera e freia, como objeto real): conferir se todas as entradas e saídas usam curvas com ease, sem movimento linear.
2. **Motion blur** (rastro que mostra velocidade): verificar onde existe, em quais cenas e como é ativado; criar helper compartilhado se faltar.
3. **Pullback** (a câmera começa colada no detalhe e recua até revelar tudo): já existe em parte (`camera` da `evidencia`, `elencoCinema`); mapear as cenas que usam e oferecer o recurso como opção geral.
4. **Parallax** (camadas em velocidades diferentes dão movimento): já é padrão do kit; confirmar cobertura nas cenas planas.
5. **Match cut** (a forma de uma cena continua na próxima), incluindo o **track match** (o texto vira a janela para a próxima cena): relacionado à saída `mergulho` do título; verificar e ampliar.
6. **Wipe** (uma cena empurra a outra): uma das mais queridas do criador, dá a sensação de mesmo plano mesmo com o beat mudando. Verificar `transicaoLiquida` e `transicaoOnda`, e criar o wipe de empurrar (direções, ease, motion blur) como transição padrão entre beats.
7. **Glitch** (transição), nas cores do Nox: combina com o personagem; verificar se existe e criar com a paleta do Nox.
8. **Mask reveal** (a palavra sobe de trás de uma linha): verificar nos títulos e criar se faltar.
9. **Split text** (animar palavra por palavra no ritmo da voz): ligar à transcrição; verificar onde já é usado (`falaFlutuante`, `titulo`) e ampliar.
10. **Tirar a cara de digital** (textura, grão, imperfeição de papel/filme): conferir halftone, grão e filtro de TV.

## Entregas planejadas

- Relatório: para cada item, se existe, em quais cenas e como é usado.
- Implementar as lacunas, com prioridade para o **wipe de empurrar**.
- Atualizar os plugins:
  - Content Lab: o que mudou no kit.
  - Diazverso: ensinar os elementos novos e as mudanças desta rodada (moldura, espelhamento, filtro de TV, caixinhas CTA, sound wave, cenas novas).
- **Nova skill dedicada a criar cenas novas para o Content Lab**: a skill que o criador chama de "content deploy" do Diazverso para cenas. Deve conter receita (câmera, luz, 2.5D, Disney, neon de uma cor, halftone), checklist de pronto (prévia, `previa.segundos`, exemplo com mídias de demonstração, contrato, testes, 16:9 e 9:16, catálogo regerado) e esta lista de princípios.

## Auditoria do kit (ContentLab 3455262, antes desta rodada)

Estado: **sim** (existe e o plano automático usa), **parcial** (existe só em algumas cenas ou o plano automático não usa), **não**.

| Princípio | Estado | Onde | Lacuna |
|---|---|---|---|
| 1. Easy in/out | parcial | `ease`, `pop`, `slide`, `anticipate` em fx.tsx; ~71 de 155 `interpolate` com easing (o resto são fades ou keyframes com overshoot) | Fusão entre beats (`Fluida` em Composition.tsx) em rampa linear; deriva do fundo (`Background`) para seco em 10 s; Ken Burns da `Media` linear |
| 2. Motion blur | parcial | rastro da `falaFlutuante` (cinema.tsx); borrão de zoom do `CameraQuadro`; borrão isotrópico no chicote do `confronto` e na saída da fusão | Sem helper compartilhado nem borrão direcional por velocidade; quedas (`LetrasQueda`, `pular`) e golpes do `hudGame` sem rastro |
| 3. Pullback | parcial | `evidencia.camera` preset `zoomRosto`; `elencoCinema` (abre do foco para o grupo); `capitulo` | Planner não usa a câmera da evidência (sempre `movimento: fixo`) |
| 4. Parallax | sim | `Background` em plano próprio com deriva; planos 2.5D em elencoCinema, cartaz, confronto, ranking, capitulo, numero, mesas | Deriva do fundo para seco em 300 quadros (corrigir junto com o item 1) |
| 5. Match cut / track match | parcial | `titulo` com `saida: mergulho` (a câmera entra na palavra e estoura na cor dela) | Não há texto virando janela para a próxima cena; o plano automático não usa `mergulho` |
| 6. Wipe (empurrar) | não | `transicaoLiquida` e `transicaoOnda` são cenas entre duas mídias (máscara, não empurrão); transições de beat só `fluida` e `corte` | Falta o empurrão entre beats (duas cenas no mesmo plano, direções, ease com overshoot, rastro) e o uso no planner |
| 7. Glitch | parcial | `Punch` (aberração vermelho/azul) e `neonFlicker`; SFX `glitch` | Sem transição de glitch entre beats nas cores do Nox |
| 8. Mask reveal | não | `escrito` e `abrir` do título usam recorte, mas nenhuma palavra sobe de trás de uma linha | Variante de entrada no `titulo` e estilo da `frase` |
| 9. Split text | parcial | `falaFlutuante` (tempos por palavra no extra), `titulo` (palavra por vez), legenda palavra a palavra | `titulo` e `frase` dividem o beat em partes iguais, sem seguir a transcrição |
| 10. Tirar a cara de digital | parcial | `Film` (grão animado, linhas, vinheta) em todo o vídeo; halftone da `LuzCinema`; `TelaTV` nas obras | Sem textura de papel/filme (poeira, risco, oscilação de projetor, fibra) |

## Depois desta rodada (ContentLab 6ab5696, 2f1ae70, 253882e; plugin 1.34.0)

| Princípio | Estado | O que entrou |
|---|---|---|
| 1. Easy in/out | sim | Fusão fluida com ease; empurrão com curva de aceleração e overshoot; janela com zoom exponencial; deriva do fundo satura suavemente (sem parar seco); Ken Burns da `Media` meio linear, meio senoidal |
| 2. Motion blur | sim | `Rastro`/`useRastro` (movimento.tsx): borrão direcional pela velocidade, no empurrão, na `queda`, no `pular`, nos golpes do `hudGame` e no chicote do `confronto` |
| 3. Pullback | parcial | Sem mudança no kit (zoomRosto, elencoCinema, capitulo); documentado no guia de transições. O plano automático continua sem câmera na evidência para manter a moldura da cena crua |
| 4. Parallax | sim | Deriva do fundo corrigida |
| 5. Match cut / track match | sim | `transicao: "janela"`: a palavra do título vira janela recortada para a próxima cena e a câmera entra nela; o plano automático usa no gancho |
| 6. Wipe | sim | `transicao: "empurrar"` com `direcao`, overshoot e rastro; as duas cenas andam coladas. Plano automático: empurrão entre beats de tipos diferentes (esquerda no 16:9, cima no 9:16) |
| 7. Glitch | sim | `transicao: "glitch"` nas cores do Nox (`GlitchNox`: canais vermelho/azul, faixas, blocos); plano automático em erro ou discordância, com SFX `glitch` |
| 8. Mask reveal | sim | `titulo` `entrada: "mascara"` e `frase` `estilo: "mascara"` |
| 9. Split text | sim | `titulo` e `frase` entram pelos tempos da transcrição dentro do beat (`useTemposFala`), ou por `tempos` |
| 10. Tirar a cara de digital | sim | `textura` do plano: `filme` (padrão: poeira, fiapo, risco, exposição, oscilação de projetor), `papel` (fibra) ou `nenhuma` |

Verificação: `npm run check` (514 testes e build); quadros do `MotionRenderer` em 16:9 e 9:16 de empurrar (esquerda e cima), glitch, janela, mask reveal (título e frase) e queda com rastro; prévias `transicao:*` tocando na aba Documentação. Não conferido: render final em vídeo com narração real (split text com transcrição verdadeira), quadros do hudGame/confronto com rastro e a textura `papel` em tela cheia.

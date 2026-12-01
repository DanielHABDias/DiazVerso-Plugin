# Princípios de animação profissional: auditoria e próximos passos

Origem: lista que o criador trouxe de um vídeo sobre animação profissional. Plano: **depois** que o Opus atual terminar a rodada em andamento (hudGame, auditoria, cenas novas, caixinhas CTA, sound wave, filtro de TV, espelhamento e moldura), auditar o kit contra esta lista, preencher as lacunas e só então atualizar os plugins (Content Lab e Diazverso).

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

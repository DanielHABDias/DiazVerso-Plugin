---
name: diazverso-revisao-edicao
description: "Use para revisar a edição de um vídeo Diazverso em três passes (abertura, visual e movimento, áudio e sincronia), antes do render e sobre o MP4 conferido, com estado e evidência por cena."
---

# Revisão de edição

Revisão específica da edição, separada da revisão de roteiro (`../diazverso-revisao/SKILL.md`). Cada passe devolve achados com cena, tempo ou arquivo; nenhum aprova o vídeo sozinho. A decisão de entrega continua em `../diazverso-criacao-video/scripts/approval_gate.py`.

## Estados

Cada cena ou item fica **CONFORME**, **CORRIGIR** ou **NÃO VERIFICADO**. CORRIGIR reprova; NÃO VERIFICADO não aprova. Sem quadros, prévia ou áudio conferidos, registrar NÃO VERIFICADO, nunca presumir. Se o mesmo agente fez os três passes, registrar isso sem alegar revisão independente.

## Dois momentos

- **Antes do render:** percorrer cada cena da timeline (`scene_list`, `motion_plan_get`), não uma amostra. Gerar prévias só das cenas afetadas (`motion_preview`, prévia por cena). Libera o render completo.
- **Depois do render:** assistir e ouvir o MP4 no tamanho final (16:9; no Short, 9:16). Só então o vídeo pode seguir para o gate de aprovação.

## Passe 1: abertura

Prévia dos primeiros 30 s com narração e som. Conferir promessa visível cedo, primeira prova legível, palavra-âncora pronta antes do termo ([direção audiovisual](../diazverso-motion/references/direcao-audiovisual.md)), holds suficientes para a leitura e a cena seguinte sem queda de energia. A abertura usa o kit vigente (`motion_kit`); não exigir duração mínima nem TSX por vídeo.

## Passe 2: visual e movimento

Por cena, conferir entrada, pico, hold e saída: um foco por beat, legibilidade em tela de celular, legenda e área segura, continuidade de olhar e de cor entre cenas, mídia que prova o que é dito e direitos ([padrão visual](../diazverso-core/references/padrao-visual.md), [montagens 2D](../diazverso-motion/references/montagens-2d.md)). Movimento e efeito sem função são achado; plano estável é válido.

No Content Lab, obtenha `motion_plan_get` e use os tempos reais de `narration_transcript`. Para cada beat, registre **tempo, trecho da fala, função e o que aparece**. Em cenas de prova, abra a mídia e confira obra, personagem e momento citados. Se a cena servir de ambientação, opinião ou transição, registre o que ela faz naquele ponto. Se trocar a cena por outra genérica não mudar a compreensão, procure uma imagem mais pertinente ou simplifique. Corrija o beat no app, leia o plano salvo e abra uma prévia dele e das passagens vizinhas. `motion_plan_auto` é ponto de partida.

## Passe 3: áudio e sincronia

Por som, conferir a janela do SFX dentro do movimento, a voz sobre a trilha, o silêncio como decisão registrada, o áudio original da obra quando é evidência e o término do Short (até 1,00 s depois da última fala) ([som](../diazverso-motion/references/som.md), [música](../diazverso-decupagem/references/musica.md)). Medir loudness e pico do render; sincronia só vale com o MP4 ouvido.

## Registro e correção

Montar o relatório com uma seção por passe, cada item com estado e evidência (cena, tempo, arquivo). Usar os utilitários de [QA](../diazverso-decupagem/references/qa.md) quando houver os arquivos, e `correction_loop.py` para tratar um achado por vez. Depois de corrigir, rever só o achado e as cenas vizinhas, sem repetir render completo por rotina.

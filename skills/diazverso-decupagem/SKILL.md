---
name: diazverso-decupagem
description: "Use para decupar um roteiro aprovado em beats de motion (fala, evidência da obra, cena do kit, som), escolher as mídias e revisar o vídeo renderizado: frames, áudio, ritmo, direitos e correções."
---

# Decupagem e revisão

A montagem é a composição de motion do kit (`../diazverso-motion/SKILL.md`); pelo Content Lab, é `motion_plan_auto` seguido de ajustes com `motion_plan_set`. Esta skill cuida do que vem antes e depois: decidir o que cada beat mostra e revisar o resultado.

## Decupar

1. Receber ID, formato e revisão aprovada do roteiro. Conferir narração, mídias, origem e justificativa editorial; para trechos das obras, seguir a autorização permanente do guia de mídia, sem nova confirmação.
2. Decupar em beats visuais, usando 1,5–3 s como referência de troca de informação, não como tamanho de frase nem obrigação de corte. Planejar foco, tempo de leitura e transição conforme [direção audiovisual](../diazverso-motion/references/direcao-audiovisual.md). Ancorar nos pontos de sentido e tempos reais das palavras; um período pode atravessar vários beats. Preservar a narração aprovada e não inventar timestamps quando faltar transcrição. Para cada beat, definir:
   - a função: evidência, explicação, reação/humor ou orientação;
   - a cena do kit;
   - a mídia da obra;
   - o som.
3. Seguir a [receita do formato](references/receitas.md) e o [padrão visual](../diazverso-core/references/padrao-visual.md). Toda afirmação sobre a obra mostra a obra ([imagens e direitos](../diazverso-core/references/imagens-e-direitos.md)). Sem mídia, buscar com `../find-broll/SKILL.md` ou mudar a abordagem do beat.
4. Trilha e SFX seguem [música](references/musica.md).
5. Em diálogo didático com o Nox, definir dúvida → tentativa → consequência → explicação, sem inventar falas canônicas.
6. Para cada bloco `scene`, aplicar a [regra de cena / som original](../diazverso/SKILL.md#regras-inegociáveis): reservar um vídeo real com áudio da própria cena, sem narração. Conferir fonte, trecho, movimento, faixa de áudio, direitos e adaptação/continuidade. Imagem/painel permanece sob narração; não preencher a pausa com música sobre imagem nem com vídeo fabricado de stills.
7. Para cada mídia da obra, registrar o tipo (`filme`, `desenho`, `serie`, `jogo`, `hq`) na importação (`obra`) ou no beat. Mídia de filme, desenho ou série sai **sempre espelhada** em qualquer cena do kit (jogo e HQ não) e, na `evidencia`, com filtro de TV forte. Cena da obra **crua em tela cheia** (sem cena do kit em volta) leva a **moldura**: marca d'água do canal e caixinha com o nome da obra (`moldura: { obra, subtitulo }`). Detalhes em [motion](../diazverso-motion/SKILL.md).
8. Caixinhas de CTA (inscrição, Instagram, like, sininho, produto/curso na descrição, comenta) entram como lembretes discretos ao longo do vídeo, espaçadas e fora de rostos, legendas e falas importantes ([motion](../diazverso-motion/SKILL.md)).


## Revisar

1. Antes do render: prévias de frames (`motion_preview` no Content Lab), conferidas beat a beat.
2. Na retomada solicitada pelo criador após o render: frames e áudio reais, com os utilitários de [QA e correções](references/qa.md). Um achado por vez; enviar o novo render à fila e encerrar o turno. Revisar o mesmo achado quando o criador voltar, conforme a [regra de render](../diazverso/SKILL.md#regras-inegociáveis).
3. Vertical: `../diazverso-shorts/SKILL.md`.
4. Conferir que a mídia de filme, desenho ou série está espelhada, com TV forte e moldura quando for cena crua; texto e logos legíveis (não espelhados).
5. Assistir e escutar cada intervalo de áudio original do começo ao fim: vídeo real em movimento, som da obra audível, narrador ausente e retorno sincronizado. Reprovar imagem/painel com trilha no lugar de cena original, mesmo que o arquivo seja MP4; registrar a correção antes de concluir o QA.

## Som

Os SFX ficam em `assets/sfx/motion/` e seguem o [guia de som](../diazverso-motion/references/som.md).

## Limites

- Não simular análise visual, escuta, transcrição, render ou aprovação.
- Não publicar.
- O kit final depende da revisão real dos arquivos e da decisão do criador.

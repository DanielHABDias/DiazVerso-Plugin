---
name: diazverso
description: "Ponto de entrada obrigatório do Diazverso. Use em qualquer pedido sobre o canal Diazverso ou seus vídeos: ideia, pauta, roteiro, título, thumbnail, narração, edição, motion, Nox, Shorts, Content Lab, revisão ou retomada de produção. Define as regras do canal, o fluxo e qual skill abrir."
---
# Diazverso

## Antes da primeira ação

1. Identifique o projeto, a entrega pedida e a etapa. Ao retomar, leia a revisão, os pedidos de mudança e as aprovações no Content Lab com `project_get` antes de criar ou editar. O estado gravado e o pedido explícito mais recente prevalecem sobre suposições do chat. Abra o projeto com `contentlab_open`. Se houver mais de um projeto plausível, esclareça qual.
2. Abra só a skill da ação na tabela. Se o pedido for «ajusta só a B», abra thumbnail mesmo com Edição ativa. Consulte outras referências conforme a skill indicar. Ao retomar, recupere o que faltar, em vez de reler toda a produção.
3. Em nova produção, confirme o fluxo e a voz uma vez, conforme [Content Lab](../diazverso-contentlab/SKILL.md). Em retomada, preserve as preferências e aprovações registradas. Consulte o caminho de conexão antes de propor produção fora do app.
4. Antes de delegar, passe projeto/caminho, revisão, etapa, pedido, decisões aprovadas, skill exata e evidência esperada. Quem recebe lê o estado real e a skill antes de agir. Ao terminar, devolve o que foi feito, a evidência e o pendente. O coordenador confere a evidência no projeto.

## Regras inegociáveis

- **Fluxo:** tema e tese → título/thumbnail → roteiro e revisão → aprovação → mídia → narração e transcrição → decupagem, edição e prévias → render → revisão do MP4 → kit manual. Use o [modo manual](../diazverso-drive-setup/references/modo-manual.md) quando o criador optar por seguir sem Drive. O plugin nunca publica, agenda nem envia vídeos; se o criador agendar a publicação no YouTube, registre o agendamento (status AGENDADO, data futura) depois que ele informar. O ID da produção é único entre longos e Shorts (`VD_0001`, `SH_0002`...), vem do Content Lab (`productionId`) e nunca é inventado.
- **Formato:** longo usa título/thumbnail A e B. Short usa só A em 9:16, normalmente cortado do longo, com chamada ao vídeo completo. Escolha os [modelos de thumbnail](../diazverso-thumbnail/references/modelo-palavra.md) conforme a tese; os slots A/B não limitam a escolha da composição.
- **Roteiro:** gancho no primeiro segundo, narração conversada, prova que avança a tese e humor seco. Fontes e direção ficam fora da fala. No longo, distribua pelo menos duas chamadas naturais durante o desenvolvimento e peça inscrição e like no fim. Indique apenas vídeos reais relacionados que já estejam no canal. No Short, faça uma chamada curta. Última fala exatamente **falou**. Confira [escrita](../diazverso-roteiro/references/escrita.md), incluindo a referência obrigatória de voz e humor para narração.
- **Edição:** use o kit e importe o Nox canônico antes do plano. Use a narração final e a transcrição Whisper `large-v3` palavra por palavra para sincronizar. Cada cena precisa mostrar a evidência que a fala pede ou ter uma função narrativa clara. Verifique em prévia o que de fato aparece e se ouve. Confira [motion](../diazverso-motion/SKILL.md) e [revisão de edição](../diazverso-revisao-edicao/SKILL.md).
- **Cena com som original:** 2–3 trechos no longo, vídeo real da obra com áudio original e narração pausada. Priorize dublagem PT-BR da obra. Em inglês, traduza as falas com caixinhas HQ sincronizadas. Identifique a continuidade de cada adaptação. Sem trecho pertinente e conferido, preserve a narração ou registre a pendência. Painel e foto entram sob narração. Veja [seleção e direitos](../diazverso-contentlab/references/baixar-midia.md) e [tradução](../diazverso-motion/SKILL.md#tradução-das-cenas-com-som-original).
- **Som e encerramento:** trilha licenciada audível abaixo da voz, efeitos sincronizados e abaixo da fala. Legenda palavra por palavra no Short todo e, no longo, no gancho e apartes, além da tradução das cenas em inglês. Tela final de 15–20 s no longo, depois da última fala, só com a trilha. Se o canal não tiver vídeos relacionados publicados, use uma tela de inscrição sem espaços de indicação.
- **Render:** após `render_start`, confirme a fila e encerre o turno. Ao retomar para revisar, consulte o estado uma vez. Se concluído, abra, assista e ouça o MP4. Se ainda estiver rodando, informe. Nenhuma consulta de progresso em loop. Leia de volta o que foi gravado. Não certifique arquivo ou etapa sem a evidência correspondente.
- **Integridade:** confira fatos e fontes, registre direitos dos assets e use música e SFX com licença adequada. Preserve o Nox canônico. Não invente fatos, falas canônicas, licenças ou estimativas de CTR e retenção.

## Qual skill abrir

| Pedido | Skill |
| --- | --- |
| Iniciar, conectar, retomar no app ou enviar à fila de render | diazverso-contentlab |
| Conduzir produção fora do app ou preparar kit de publicação manual | diazverso-criacao-video |
| Pauta, tese, pesquisa | diazverso-pesquisa |
| Título ou teste de embalagem antes do roteiro | diazverso-titulos |
| Fazer, testar ou ajustar thumbnail A ou B | diazverso-thumbnail |
| Escrever ou editar roteiro | diazverso-roteiro |
| Revisar fatos, roteiro, voz ou coerência da embalagem | diazverso-revisao |
| Traduzir roteiro aprovado em beats e escolher evidências | diazverso-decupagem |
| Montar ou editar cenas, transições, som ou legendas | diazverso-motion |
| Criar ou elevar uma cena, extra ou transição do kit | diazverso-criar-cenas |
| Revisar edição, prévia, render ou MP4 | diazverso-revisao-edicao |
| Buscar cenas ou mídias das obras | find-broll |
| Nox e poses | diazverso-nox |
| Posts 1:1 | diazverso-posts |
| Shorts | diazverso-shorts |
| Identidade e linguagem | diazverso-core |
| Drive e Sheets | diazverso-drive-setup |
| Mudar, enviar à main ou recarregar o plugin | diazverso-manutencao |

Para pedido com várias ações, faça uma etapa por vez. O [mapa](../GRAFO.md) indica as referências de cada rota.

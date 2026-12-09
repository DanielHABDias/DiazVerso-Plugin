---
name: diazverso-contentlab
description: "Use para configurar e diagnosticar o ambiente do Diazverso e para produzir ou retomar vídeos pelo Content Lab via MCP: conferir e conectar o servidor MCP, combinar o fluxo com o criador (automático, pausas, aprovação, voz própria) e conduzir as ferramentas da ideia ao vídeo final."
---

# Produzir pelo Content Lab

O Content Lab é o app local do criador que produz o vídeo inteiro. É uma ferramenta neutra, sem nada do canal: as regras, o Nox e o padrão do Diazverso vêm deste plugin, e o agente os aplica pelo MCP. Ele cuida de:

- roteiro e embalagem;
- mídias com direitos;
- narração por IA ou gravada;
- transcrição;
- motion design com o kit de motion do próprio Content Lab (`motion_kit`, `kit_docs`);
- render;
- thumbnail;
- kit de entrega.

O agente opera o app pelo MCP. Tudo o que o agente faz aparece no app, e o que o criador aprova no app o agente enxerga. O Content Lab nunca publica. O app atribui o ID de produção (`productionId`, em `project_list` e `project_get`): é único entre longos e Shorts e prevalece sobre qualquer numeração local. Usar esse ID em planilha, Drive, roteiro e thumbnails e nunca inventar outro; se faltar, usar o rótulo provisório e o criador confirma.

## 1. Conferir a conexão

Chamar `contentlab_status`. Se a ferramenta não existir, o MCP não está conectado: perguntar "Vamos usar o Content Lab?" e, com o sim, conectar. A pasta do Content Lab é a do repositório `ContentLab` do criador; se não for conhecida, perguntar onde está.

- **Claude Code:**

  ```bash
  claude mcp add content-lab -- node <pasta-do-ContentLab>/src/adapters/mcp-server.js
  ```

- **Codex** (`~/.codex/config.toml`):

  ```toml
  [mcp_servers.content-lab]
  command = "node"
  args = ["<pasta-do-ContentLab>/src/adapters/mcp-server.js"]
  ```

- **App instalado:** comando `~/.local/share/contentlab/app/current/runtime/node ~/.local/share/contentlab/app/current/app/src/adapters/mcp-server.js` com `CONTENTLAB_INSTALLED=1`.

Depois de conectar, o cliente precisa ser reiniciado ou recarregado. Então `contentlab_start` abre o app em segundo plano. `contentlab_status` mostra:

- as vozes prontas;
- se a voz clonada existe;
- se a transcrição funciona;
- o que falta instalar.

**Diagnóstico** (pedido de configuração, sem produção): conferir só o necessário (Content Lab, Google Drive/Docs/Sheets pela `../diazverso-drive-setup/SKILL.md`, Python e FFmpeg) e responder curto: o que funciona, o que falta e a próxima ação. Instalar o plugin ou dependências só a pedido do criador.

## 2. Combinar o fluxo

Uma pergunta só, antes de `project_create`. A resposta vira parâmetros do projeto:

| O criador quer | `project_create` |
| --- | --- |
| Tudo automático | `mode: "autonomous"` |
| Parar em pontos para revisar no app | `mode: "autonomous"`, `pauseAt: ["script", "narration", "review"]` (ou as etapas que ele escolher) |
| Aprovar cada etapa | `mode: "review"` |
| Gravar a própria voz | `narrationBy: "creator"` (combina com qualquer modo) |

Etapas, nesta ordem: `brief` (ideia), `packaging` (título e thumbnail), `script` (roteiro), `media`, `narration`, `edit`, `review`. Se o criador mudar de ideia, usar `project_flow_set`.

**Retomada.** Encontre o projeto em `project_list` e use `project_get` antes de escrever. Anote ID/caminho, etapa, revisão, mudança pedida e aprovações. Use edição pontual e confira a leitura de retorno. Ao delegar, inclua esses dados e a rota da [entrada](../diazverso/SKILL.md).

**O criador acompanha ao vivo.** Logo depois de `project_create`, e ao retomar um projeto, chamar `contentlab_open` com o `path`: o projeto abre no navegador padrão dele e a tela se atualiza sozinha enquanto a IA trabalha. Se não abrir, passar o `url` devolvido.

Em cada pausa, avisar no chat o que revisar e onde ("o roteiro está em Roteiro, no Content Lab; aprove ou peça mudança lá"). Depois, esperar com `stage_wait_decision`. Enquanto a IA espera, o app mostra o aviso na etapa, e o botão **Aprovar e seguir** (ou **Pedir mudanças**) devolve o sinal. O botão não trava a conversa: se o criador aprovar ou mandar seguir pelo chat, usar `stage_approve` com `userApproved: true` e continuar. Se ele pedir mudança, a resposta traz o motivo: corrigir e voltar a esperar. `stage_approve` recusa uma etapa de pausa sem a aprovação dele.

## 3. Conduzir a produção

1. Para nova produção, `project_create` com o fluxo combinado, depois `contentlab_open`. Para projeto existente, retome a etapa confirmada acima.
2. `creative_write`, uma etapa por vez, na ordem do app:
   - **brief:** tese, público, promessa;
   - **packaging:** títulos A/B no longo; somente título A e thumbnail A no Short (`titleB` vazio e `thumbnailB: null`), conforme `../diazverso-titulos/SKILL.md`, e o conceito da thumbnail. Se o criador pedir descrição e [tags](../diazverso-criacao-video/references/descricao.md#tags) antes do roteiro, salve uma versão provisória na [estrutura do canal](../diazverso-criacao-video/references/descricao.md). Revise os campos com o roteiro fechado e acrescente os capítulos após conferir o render;
   - **script:** usar `creative_write` com `script.chapters`, seguindo `../diazverso-roteiro/SKILL.md`. Reproduzir a organização audiovisual do VD_0008: capítulos temáticos livres alternando narração → cena com som original sem narrador → volta da narração que interpreta/avança, com direção visual em bloco próprio quando necessário. Cada capítulo: `id`, `title`, `blocks`; cada bloco: `id`, `type` (`narration`, `scene`, `direction`), `title`, `text`. Não colar cabeçalhos nem descrições dentro da fala. Só `narration.text` chega à voz; títulos e fontes não são lidos.
   - Para revisar só uma parte, ler `script_get` e usar `script_edit` com a revisão em `baseRevision` e operações `chapter.add/update/remove/move` ou `block.add/update/remove/move`; `beforeId` define a posição (omitido = fim). IDs estáveis preservam takes ao mover/renomear. Usar `dryRun: true` para conferir o lote; reler em conflito. A primeira versão pode vir inteira por `creative_write`; ajustes locais não precisam reenviar todo o roteiro.
   - `scene` registra um candidato de vídeo da obra com áudio original, conforme a [regra da skill principal](../diazverso/SKILL.md#regras-inegociáveis), sua função, duração estimada, fonte e fala/ação de entrada e saída. Não aceita painel/imagem com trilha ou SFX. O bloco não insere mídia/áudio nem pausa automaticamente a narração na composição. Conferir o vídeo e escutar o trecho antes da montagem; não declarar que o som está pronto só por existir no roteiro.
3. Mídia, seguindo [baixar mídia](references/baixar-midia.md): vídeos por `media_import_url` (ou a aba **Importar por URL** do app), imagens e trilha por `media_import_files`:
   - **cenas das obras** citadas, com origem e justificativa editorial registradas conforme a autorização permanente do [guia de mídia](references/baixar-midia.md), sem pedir nova confirmação, e nomes descritivos (`batman-1940.jpg`);
   - **trilha licenciada**, com `role: "music"`.
   - **O Nox:** o Content Lab não traz personagem. Em todo projeto do canal, importar o pacote do Nox antes do plano de motion: `character_import` com `folder` = `assets/brand/nox` deste plugin (caminho absoluto; o catálogo fica em `assets/brand/nox/poses/catalogo.json`) e `rightsConfirmedByUser: true` (o Nox é do criador). `dryRun: true` confere o pacote sem importar. Sem o Nox no projeto, o plano sai sem apartes nem a cena `personagem`.
4. Narração:
   - **Voz de IA:** `narration_generate` e `job_wait`, depois `narration_assemble` e `job_wait`.
   - **Voz do criador:** pedir para gravar no app (Narração → Gravar; depois Montar narração). A tela mostra só as falas dos blocos de narração agrupadas por capítulo, com títulos apenas de orientação; a montagem não transcreve (o criador pode tratar o áudio fora antes). Para ler na segunda tela, usar **Abrir roteiro em outra aba**, ao lado dos controles: ajustar letras e navegar pelos capítulos nessa aba, mantendo a gravação na principal. Após editar o texto, clicar em **Atualizar roteiro** na aba de leitura. Aguardar a conclusão e a aprovação com `stage_wait_decision`. `narration_generate` recusa nesse caso.
5. Transcrever com **Whisper `large-v3` completo**, em português, quando o áudio final estiver definido: `narration_transcribe` + `job_wait` (no app, o botão **Gerar transcrição palavra por palavra** mostra o progresso). A montagem não transcreve sozinha. O criador já pode aprovar Narração pelo **Aprovar e seguir** assim que o WAV final estiver montado; a transcrição é obrigatória antes de sincronizar ou concluir a edição. O botão **Abrir pasta**, junto à narração final, abre a pasta do WAV; uma versão tratada externamente precisa ser importada e montada novamente para atualizar as mídias e os tempos do projeto. Não usar modelo menor/turbo nem tempos estimados como substituto. Se falhar ou faltar dependência, o áudio fica preservado: corrigir e retomar com `narration_transcribe` + `job_wait`. Ler `narration_transcript` (`offset`, `limit`; continuar com `nextOffset` até `null`) para obter `text`, `start` e `end` de cada palavra e posicionar imagens, cortes, beats e legendas na fala real.
   - **Conferir a transcrição antes de editar:** frase repetida com palavras de duração quase zero é alucinação do Whisper; trecho de fala contínua sem palavras por mais de 2 s é buraco. Retranscrever só aquele trecho, corrigir as palavras e conferir que a contagem do projeto bate. Corrigir também nomes escritos errado (eles aparecem na legenda: "rela" → Hela, "Ed Brock" → Eddie Brock).
6. Consultar `motion_kit` e `kit_docs` antes de escolher cenas e props; o catálogo do aplicativo é a fonte vigente. Na Documentação, fundos começam estáticos e o botão **Animar** toca uma prévia por vez; prévias fora da tela ou com a aba oculta são suspensas. Isso não limita a animação do render final. As preferências de fundo e os usos narrativos estão no [guia de motion](../diazverso-motion/SKILL.md). Depois, `motion_plan_auto`, seguido de `motion_preview`. Abrir os PNG em `output/previas/` e conferir assunto, legibilidade e ritmo. Quando a versão instalada oferecer `motion_scene_preview`, enfileirar clipes por cena com `baseRevision` e IDs opcionais; conferir os clipes concluídos e falhas na interface. Não confundir prévia com render final. Ajustar com `motion_plan_set`; o contrato está em `motion_kit` e as regras do canal em `../diazverso-motion/SKILL.md`. Conferir no plano:
   - **Nox:** entra como o personagem do projeto (apartes e cena `personagem`); troca de pose enquanto fala, escolhida pelo sentido da narrativa. Poses especiais só entram em contexto compatível; `poses.posesFaltando` é inventário, não uma lista a completar ([poses](../diazverso-nox/references/poses.md)).
   - **Legenda:** o tempo todo nos Shorts; no vídeo longo, no gancho, nos apartes e na tradução obrigatória de cenas em inglês, seguindo a [regra da cena/som original](../diazverso/SKILL.md#regras-inegociáveis).
   - **Som:** cada SFX no quadro do evento, variando, sem cobrir a fala; os nomes válidos estão em `motion_kit` ([som](../diazverso-motion/references/som.md)).
   - **Padrão do canal:** abertura, Nox, imagens, vídeos da obra, som e tela final seguem o [padrão de edição](../diazverso-motion/references/padrao-de-edicao.md).
   - **Áudio da obra:** aplicar a [seleção de vídeo, idioma e tradução da regra principal](../diazverso/SKILL.md#regras-inegociáveis). Os blocos `scene` do roteiro viram 2–3 trechos de vídeo real no longo, com duração definida pela ação ou fala. Confirmar mídia de tipo vídeo com faixa de áudio original audível; painel animado/foto com música não atende. Usar `pausas` no plano (`em` = segundo da narração entre duas palavras) e `evidencia` com `som: true` e `inicio` conferido; os beats seguintes andam para frente. Preparar e identificar adaptações diferentes da continuidade narrada. Se o candidato falhar, manter a pendência ou ajustar a fala, sem preencher a pausa com imagem estática.
   - **Trilha:** `music` com `mediaId`, `volume`, `duck`, `pausa`, `fade` e `trechos` (o final natural da faixa sobre a tela final).
   - **Encerramento:** o `cta` do Content Lab não tem nome de canal fixo; pôr `titulo: "DIAZVERSO"` nas props do beat `cta`. Depois dele, tela final de 15–20 s. Indique vídeos relacionados publicados; para estreia ou canal sem relacionados, use uma tela de inscrição com Nox e sem espaços vazios de vídeo.
7. `thumbnails_generate` no modelo do canal (`layout: "palavra"`) e a revisão da thumbnail (`../diazverso-thumbnail/SKILL.md`).
8. Antes de enviar, aplicar [revisão de edição](../diazverso-revisao-edicao/SKILL.md) por cena; em ajustes pontuais, conferir o que mudou e as passagens vizinhas. Chamar `render_start`, confirmar o envio à fila, avisar o criador e **encerrar o turno**, conforme a [regra de render](../diazverso/SKILL.md#regras-inegociáveis). A confirmação do envio não é confirmação de vídeo pronto.
9. **Quando o criador voltar ao chat**, consultar o estado uma vez. Se concluído, conferir o MP4 pela [revisão de edição](../diazverso-revisao-edicao/SKILL.md). O Content Lab tira os metadados do vídeo final sem recodificar. Com o render conferido e as thumbnails prontas, concluir a etapa Edição (`stage_approve` em `autonomous`, `stage_wait_decision` em `review`); depois, descrição com capítulos de `chapters_get`, `deliverable_build` e `project_export`. Se ainda estiver renderizando, informar e encerrar; não iniciar acompanhamento.

Use `project_get` para ver o que falta em cada etapa (`missing`). Narração, montagem, transcrição e importação devolvem `jobId`: use `job_wait` enquanto vier `waiting: true`. Render segue a regra de envio à fila e encerramento imediato; não entra nesse acompanhamento.

## Fila de processamento

A fila é global entre todos os projetos: render, transcrição, voz de IA e montagem WAV executam um por vez, na ordem de envio. Enviar vários vídeos apenas adiciona os demais à espera; não iniciar processos pesados por fora para contornar essa fila. Na Edição/Revisão fica só o render atual ou o último e o botão **Ver fila de processamento**.

Na aba **Fila de processamento**, o criador vê execução, posições e histórico, pode cancelar um trabalho ou todos e limpar o histórico. Pelo MCP: `queue_list`, `queue_cancel` (`jobId`), `queue_cancel_all` e `queue_clear_history`. Limpar remove só concluídos, falhos e cancelados; mantém os ativos, aguardando e arquivos produzidos. Renders interrompidos retomam ao reabrir o app; voz, transcrição e montagem interrompidas ficam marcadas para novo envio.

Enviar render continua encerrando o turno; retomar somente quando o criador voltar ao chat.

## Sem o Content Lab

Se o criador recusar, a produção segue `../diazverso-criacao-video/SKILL.md` num editor à escolha dele. O kit de motion é do Content Lab e não vem neste plugin; as regras do canal ([motion](../diazverso-motion/SKILL.md), [som](../diazverso-motion/references/som.md), [Nox](../diazverso-nox/SKILL.md)) são as mesmas.

# Diazverso: plano temporário de evolução

Este é o plano de **evolução das ferramentas e dos projetos Diazverso**: melhorar as skills, seus métodos e referências, e o Content Lab quando a etapa e o escopo de execução autorizarem. Não é um plano de produção do próximo vídeo longo, de lançamento ou de criação de canal. O documento registra ideias, decisões de direção e hipóteses; sua presença na `main` não comprova implementação. O canal atual e o acervo devem ser preservados.

**Regra transversal:** pesquisas de pauta, trechos de roteiro, narração, thumbnails, cenas e registros operacionais são casos de teste para avaliar melhorias reutilizáveis. Preferir material existente, público ou autorizado; quando faltar, usar exemplo explicitamente ilustrativo. Não transformar o exemplo em produção, criar roteiro completo, reservar ID real, escolher pauta de estreia, publicar ou agendar. A aprovação de uma etapa é a aprovação da melhoria e da evidência correspondente, não aprovação editorial de um vídeo. Não exigir a aprovação de uma pauta para iniciar a melhoria de roteiro ou edição. A produção real será um trabalho separado, iniciado somente a pedido explícito de Daniel.

## Comece aqui

1. Abra a [skill de entrada do Diazverso](skills/diazverso/SKILL.md) e confirme qual etapa Daniel quer executar. Se ele disser só “começa o plano”, comece pela **Etapa 1: inventário**, começando pelas skills de pesquisa, roteiro e revisão. Não comece criando uma skill, refazendo o app ou criando canal.
2. No inventário, escolha o primeiro item com lacuna real. A **Etapa 2** dá o método enxuto de trabalhar e tem um piloto próprio. As Etapas 3–5 melhoram, respectivamente, os métodos de pesquisa, roteiro/voz e edição; a sequência é de evolução das ferramentas, não de produção de um vídeo. As frentes operacionais da Etapa 6 podem avançar quando autorizadas e independentes.
3. A Etapa 7 guarda uma proposta futura de experimento de segundo canal, fora do escopo desta evolução. Não criar canal nem preparar estreia para concluir as Etapas 1–6.

4. Priorizar chats normais durante a execução para poupar a cota semanal do Work. Reservar o Work para etapas que de fato dependam de execução local, integração ou validação não disponível no chat normal.

### Escopo desta rodada e diário

- Começar só após o sinal do Daniel, no chat normal **Inventário de Skills**, sem abrir Work ou Codex nesta rodada. Seguir o plano em ordem e avançar no que for possível **dentro do repositório do plugin Diazverso**. Consultar o código do Content Lab no GitHub como referência quando necessário, sem alterar esse repositório nesta rodada. O objetivo final inclui aprimorar o aplicativo, mas neste chat o escopo de escrita continua restrito ao plugin Diazverso; para implementar melhorias no Content Lab ou em outros plugins, abrir uma frente autorizada no ambiente adequado, sem tratar a restrição atual como abandono dessas melhorias. Ações em canais e produção real ficam fora do escopo; não usar uma etapa futura como autorização. Commits do plugin sempre na `main`. Nos retornos, explicitar problema, o que foi feito, evidência e pendências.
- Ao concluir ou bloquear um bloco, atualizar o [README_progresso_temp.md](README_progresso_temp.md). Identificar quem executou (**Chat**, **Claude** ou **Codex**), resumir o passo a passo real, a decisão, os arquivos/commits, a evidência e a próxima ação. Outro assistente pode concordar ou discordar em uma nova entrada curta, com justificativa e sem apagar o histórico. Se uma limitação travar só parte da etapa, registrar e seguir com o restante. A conferência do Dot é opcional quando ele estiver disponível; sem ele, o executor verifica os critérios e segue as etapas autorizadas, mantendo evidências e pendências. Não confundir ausência de revisão independente com aceite integral. Só pedir uma decisão ao Daniel quando a dúvida for importante e realmente impedir avanço seguro.

### Ordem e navegação

| Ordem | Etapa | Resultado esperado |
| --- | --- | --- |
| 1 | [Inventário e referências](#etapa-1-inventário-e-referências) | Matriz de cobertura, lacunas reais e primeiro teste escolhido. |
| 2 | [Contexto, delegação e validação](#etapa-2-contexto-delegação-e-validação) | Fluxo enxuto testado no Diazverso antes de replicar. |
| 3 | [Pauta e modelagem](#etapa-3-pauta-e-modelagem-de-vídeos-longos) | Método de pesquisa comparativa incorporado à skill, validado em amostra de teste. |
| 4 | [Roteiro, voz e retenção](#etapa-4-roteiro-voz-e-retenção) | Skills de roteiro/revisão e referência de voz aprimoradas, com testes curtos. |
| 5 | [Edição e linguagem audiovisual](#etapa-5-edição-e-linguagem-audiovisual) | Skills e referências de edição aprimoradas, verificadas em cenas existentes/de teste. |
| 6 | [Content Lab, Nox e operação](#etapa-6-content-lab-nox-e-operação) | Gargalo medido e fluxo de prévia, produção e integração conferido. |
| 7 | [Experimento do segundo canal](#etapa-7-experimento-do-segundo-canal) | Proposta futura preservada; execução fora deste plano de melhorias. |

### Como retomar sem reler o projeto inteiro

Usar um checkpoint curto por vez: **etapa e artefato → decisão → feito → evidência → pendência → próxima ação**. Diferenciar **ideia**, **hipótese a verificar**, **proposta para piloto** e **resultado verificado**. Abrir a próxima referência só quando necessária; se o estado mudar, substituir o checkpoint e conferir a fonte antes de editar.

## Etapa 1: inventário e referências

- Auditar primeiro [pesquisa](skills/diazverso-pesquisa/SKILL.md), [roteiro](skills/diazverso-roteiro/SKILL.md) e [revisão](skills/diazverso-revisao/SKILL.md). Inventariar também as skills de análise de performance, narração e revisão de roteiro já disponíveis no ambiente. Classificar cada necessidade como coberta, parcial ou ausente, para ampliar o que já existe em vez de duplicar.
- Montar uma matriz com: necessidade, skill ou referência atual, cobertura (coberta/parcial/ausente), evidência, ação proposta e dependência. Escolher entre reaproveitar, completar uma referência ou criar uma skill somente se houver responsabilidade distinta.

### Necessidades a registrar no inventário

- **Criação e edição de imagens de personagens:** pesquisar uma skill para gerar artes novas e fazer edições pontuais em imagens existentes para o pack visual do Diazverso. Caso de teste: criar uma imagem do Homem-Aranha segurando o Mjolnir; numa arte existente, editar só o elemento pedido e preservar o restante.
- **Metadados de vídeo e alcance no YouTube:** investigar a hipótese de que remover marcadores de IA de um vídeo feito com IA, ou substituí-los por sinais de edição manual (por exemplo, um campo que indique CapCut mesmo sem uso desse editor), alteraria a identificação do vídeo ou o alcance na plataforma. Verificar se há evidência de que o YouTube leia esses campos ou favoreça vídeos editados manualmente e distinguir metadados técnicos das declarações de conteúdo sintético exigidas pela plataforma. Hipótese não verificada; não implementar nesta etapa.
- **Humanização do roteiro:** identificar ou aprimorar uma skill que reescreva o texto para a voz do Daniel, com leitura em voz alta, frases que ele diria, exemplos concretos e variedade de ritmo. Conferir se a reescrita preserva a tese, os fatos e as fontes. Avaliar pelo que soa bem na gravação e pela clareza, não por nota de detector de IA.
- **Diagnóstico de edição:** mapear já na etapa 1 os módulos candidatos da [matriz de edição](#etapa-5-edição-e-linguagem-audiovisual) e marcar cada um como coberto, parcial ou ausente. Priorizar montagem, composição, movimento e iluminação. Revisar duas versões da mesma cena na prévia, com a mesma fala, e decidir qual guia melhor o olhar, deixa a ideia mais clara e entrega a revelação na hora certa. Fazer o teste por cena, sem render completo para cada ajuste.
- **Aprimoramento da skill de thumbnail:** usar como referência inicial a capa do vídeo que Daniel citou na conversa (nome provisório na transcrição: “Uknu”; confirmar qual é antes de aplicar). Foi a composição que mais combinou com a direção visual que ele quer. Comparar proporção e recorte do personagem, foco, fundo, contraste e leitura em miniatura. Nesta rodada, preferir uma composição limpa: a borda testada não agradou e o fundo de quadrinhos ficou poluído. Usar a referência como ponto de partida, não como template obrigatório. Só atribuir vantagem de CTR se houver dados comparáveis; por enquanto é uma preferência visual.
- **Profundidade e câmera (2D/2.5D):** pesquisar técnicas de arte, fotografia e cinematografia e adaptar as que fizerem sentido às cenas existentes do Content Lab. Separar primeiro plano, plano médio e fundo; testar oclusão, escala e perspectiva, foco seletivo, luz/sombra e contraste atmosférico. Para parallax, deslocar as camadas em velocidades relativas: o plano próximo se move mais que o distante. Explorar enquadramento e movimento de câmera para revelar informação, não só para animar uma imagem parada. O 3D real é opcional. Reaproveitar os módulos de composição, movimento e iluminação; comparar o antes e depois na mesma prévia por cena, com a mesma fala. Manter as técnicas que melhorem a leitura, o foco ou a revelação, sem comprometer a legibilidade no celular. Nesta etapa, só mapear soluções; não alterar o Content Lab.
- **Trilha cinematográfica e desenho de som:** reaproveitar as skills de pesquisa de música e de música/SFX antes de criar outra. Escolher a faixa pela função de cada trecho (descoberta, tensão, impacto ou respiro) e testar com a narração. Priorizar faixas com licença verificável para o uso pretendido no YouTube, incluindo monetização quando aplicável. Registrar fonte, licença e atribuição exigida; evitar trilhas de jogos por padrão, mesmo as conhecidas, salvo quando os direitos estiverem claros e a faixa fizer diferença. Estudar em vídeos que se destacaram no Instagram como entram música, silêncio, efeitos e mudanças de ritmo; adaptar as decisões sonoras sem presumir que a licença de uma faixa se transfere para o YouTube.

- **Publicação de vídeos e motor de render:** incluir no inventário a busca pelo pacote referido como “ClipDrop” e a triagem do raea. Registrar repositório e documentação oficiais, licença, compatibilidade e limitações. A avaliação comparativa fica na [Etapa 6](#etapa-6-content-lab-nox-e-operação); a evolução das ferramentas não depende de adotar nenhuma das duas.

**Entregável:** matriz de skills, links verificáveis e ordem das primeiras lacunas a tratar.

**Aceite:** cada necessidade abaixo tem um destino; separar cobertura existente de trabalho futuro e não tratar hipótese como conclusão.

## Etapa 2: contexto, delegação e validação

O objetivo é usar a rota de menor custo total que preserve a qualidade. Validar a proposta no Diazverso antes de levá-la ao Underturn e ao Engineering Kit. Esta etapa documenta a proposta, sem alterar as skills agora.

### Contexto e roteamento

- **Entrada da sessão:** na primeira vez que um plugin for acionado, carregar uma ficha curta do projeto e o resumo das regras comuns: orçamento de contexto, roteamento, orquestração, validação enxuta e retorno curto. Aplicar essas regras em toda a conversa, sem Daniel ter de lembrar e sem recarregar o texto integral a cada pedido. Ao retomar, recuperar o checkpoint se necessário; reler apenas o que estiver ausente, desatualizado ou tiver mudado.
- **Um grafo por plugin:** Diazverso, Underturn e Engineering Kit devem ter cada um seu próprio índice enxuto de intenções, skills e referências, reutilizando os mecanismos existentes. O núcleo das regras é comum; os caminhos do grafo são específicos de cada plugin. Exemplo: **descrição de vídeo → skill de publicação → seção de descrição**. Abrir só a skill e a referência pertinentes, sem ler o plugin inteiro ou carregar todas as dependências. No piloto, verificar a entrada e o roteamento no Diazverso antes de propagar aos outros dois.
- Reutilizar o protocolo de contexto do Underturn como base e incorporar a busca dirigida por caminho, símbolo ou diff do Engineering Kit. Identificar a entrega e abrir uma skill principal por etapa. Se a rota for evidente, ir direto; se houver dúvida, consultar o grafo pelos metadados e abrir só os candidatos e referências necessários.
- Filtrar logs e saídas no ponto de origem. Não reler o que ainda está válido. Quando mudar de etapa ou o histórico crescer, substituir o checkpoint pelo estado atual: objetivo, decisões, arquivos ou artefatos, evidência, bloqueios e próximo passo. O grafo orienta a leitura; não compacta automaticamente o histórico.
- Manter um núcleo curto versionado, com regras específicas em cada plugin. Testar reduzir o carregamento inicial do Diazverso sem perder as regras obrigatórias. Não criar um quarto plugin antes de avaliar o piloto.

### Piloto complementar: Graphify (grafo técnico de código e documentação)

- Avaliar [Graphify](https://github.com/Graphify-Labs/graphify) e sua [documentação](https://docs.graphify.com/) como candidato, não dependência obrigatória. É distinto de GraphQL. A documentação anuncia integração local com Claude Code e Codex, análise AST de código e consultas por símbolo/caminho, grafo incremental e extração semântica de documentos por modelo. Confirmar versão, licenças MIT/Apache-2.0 aplicáveis, custo e configuração antes de instalar. As alegações de economia do fornecedor não são medições nossas.
- Manter dois índices complementares: o grafo editorial leve de intenções → skills → referências (fonte canônica no plugin), e o grafo técnico gerado de código, contratos, docs e dependências. Não substituir instruções nem tratar arestas inferidas como fatos. Consultar subgrafo pequeno e abrir os arquivos reais antes de modificar; se índice ausente/desatualizado/incompleto, usar busca direta por caminho/símbolo/diff. Nunca carregar relatório/grafo inteiro por rotina.
- Futuro piloto local: comparar busca dirigida existente contra Graphify, mesma revisão, tarefa, modelo e aceite, primeiro no Diazverso; incluir um ajuste de referência e investigação de dependência de script. Medir separadamente custo inicial de indexação, atualização após alteração, consultas em sessões novas e retrabalho; contabilizar tokens de todos os modelos e serviços quando disponíveis. Conferir dependências encontradas, falsos positivos/negativos, correção e teste mínimo. Testar também alteração de arquivo e consulta seguinte para evitar grafo obsoleto. Excluir segredos, credenciais, arquivos pessoais, mídia pesada e diretórios gerados; não enviar documentos/código privado a serviço externo sem autorização. Preferir extração local de código, verificar política da extração semântica.
- Se houver ganho líquido e aceite preservado, avaliar separadamente aplicação em Content Lab (código e contratos do app), Engineering Kit (projetos locais e impacto de mudança) e Underturn, somente com autorização e acesso local adequados. Não replicar nem instalar nesta rodada. Não criar backups paralelos nem versionar saídas geradas indiscriminadamente; decidir estratégia de cache e atualização com evidência.

### Decisão de delegação antes de cada bloco

Avaliar a rota antes de executar e reavaliar se uma ação direta virar investigação. Usar custo de abrir, explicar e revisar a tarefa, não um número fixo de comandos.

| Situação observável | Rota |
| --- | --- |
| Ainda não começou; pedido simples, escopo claro e saída fácil de conferir | Começar no executor leve, quando disponível, sem abrir um coordenador mais caro só para repassar. |
| A sessão já está aberta, o comando e os caminhos são conhecidos e falta uma única ação direta | Executar no contexto atual, se abrir um agente acrescentaria mais instrução e revisão do que trabalho útil. |
| Falta localizar arquivos, ler fontes ou executar uma sequência independente com entrada e aceite claros | Delegar o bloco inteiro ao executor leve. Não deixar de delegar só porque o coordenador também consegue fazer. |
| Há várias frentes que não disputam a mesma fonte/arquivo e conseguem avançar separadamente | Dividir pelos resultados esperados e paralelizar só as frentes independentes. Manter a integração e a conferência com o coordenador. |
| Uma decisão difícil bloqueia o trabalho, envolve risco ou evidências conflitantes | Pedir parecer pontual a um especialista, mandando a pergunta e a evidência mínima; devolver a execução ao nível mais econômico que consiga entregar. |

Por delegação, enviar objetivo, entradas e caminhos relevantes, restrições, critério de aceite e formato curto de retorno. Não repassar o histórico inteiro, dividir cada comando em um agente ou duplicar trabalho já feito. Se o ambiente não oferecer seleção de modelo ou delegação, aplicar as demais regras sem simular esse recurso.

### Validação enxuta e revisão visual

- **Orçamento padrão:** fazer uma checagem de sintaxe ou configuração do que mudou e, se necessário, uma verificação funcional focada no comportamento alterado. Parar quando houver evidência suficiente para o aceite. Não repetir checagens que já passaram nem rodar baterias extensas, vários ciclos de revisão ou renders completos por rotina. Ampliar só quando Daniel pedir, houver requisito do projeto ou uma falha concreta não puder ser isolada com a checagem mínima. No fim, dizer o que foi verificado e o que ficou para revisão visual.
- **Diazverso, proposta para uma rodada futura do [Content Lab](#etapa-6-content-lab-nox-e-operação):** oferecer um fluxo visual com uma prévia por cena ou beat, para Daniel navegar, julgar e apontar exatamente o que quer mudar. Reaproveitar as prévias das cenas intactas; renderizar só a cena ajustada até o aceite. Reservar o render completo para a entrega ou para um pedido explícito. Não implementar nesta rodada.
- **Reuso entre plugins:** mapear skills existentes de contexto e validação enxuta antes de criar outra. Planejar uma regra curta reaproveitável no Diazverso e no Underturn/Roblox: aplicar o teste mínimo ao trecho alterado e deixar a revisão de aparência com Daniel quando possível. No Roblox, preferir uma checagem focada da cena ou interação modificada a repetir o jogo inteiro. Não alterar o plugin do estúdio agora.

### Retorno curto por padrão

Começar pelo resultado. Usar tópicos quando ajudarem: **resultado**, **o que foi verificado** e **pendências relevantes**. Não repetir o plano nem o progresso que Daniel já consegue acompanhar durante a execução. Ampliar só se ele pedir ou se faltar um detalhe essencial para decidir, usar ou agir. Isso reduz tokens de saída; não garante redução no processamento, nas ferramentas ou na cota.

### Piloto e propagação

Comparar o fluxo atual com o novo em três tarefas reais no Diazverso: um ajuste de cena, uma pesquisa que permita divisão e uma retomada. Usar os mesmos materiais, critérios de aceite e modelo coordenador; somar entradas e saídas de todos os agentes, se houver telemetria, e comparar também chamadas, tempo e retrabalho. Se a métrica de tokens não estiver disponível, registrar os indicadores como aproximações, sem alegar percentual de economia. Só sincronizar o núcleo com Underturn e Engineering Kit depois de preservar a qualidade e comprovar ganho ou redução de trabalho repetido. Manter os controles próprios de cada projeto.

**Entregável:** checklist curto, tabela de decisão e comparação antes/depois no Diazverso.

**Aceite:** o piloto mantém o aceite original. A propagação só vem depois da evidência de ganho, com as regras específicas dos outros plugins preservadas.

## Etapa 3: pauta e modelagem de vídeos longos

- Aprimorar a skill de pesquisa existente e sua referência de comparação de longos de canais brasileiros e estrangeiros, no nicho e em nichos próximos; criar outra skill somente se houver responsabilidade distinta. Fazer uma busca ampla e atualizada a cada demanda, depois selecionar uma amostra justificável de destaques e vídeos comuns ou fracos como controle. Os vídeos e canais do piloto são exemplos históricos, não referências obrigatórias nem lista fixa; descobrir novos sucessos pertinentes ao tema e ao público. Registrar links, data, idioma, duração, idade do vídeo, views disponíveis, referência do canal e motivo da inclusão. Comparar o desvio em relação à mediana de longos semelhantes do próprio canal, de preferência na mesma janela desde a publicação. Sem histórico dessa janela, declarar a limitação; não tratar uma contagem acumulada como desempenho na estreia.
- Separar tema, recorte, título/capa e execução. Observar a promessa, a primeira prova, a progressão das revelações e o fechamento. Reaproveitar estruturas, não frases, thumbnails, cenas ou teses alheias. Validar cada proposta com fontes próprias e um diferencial do Diazverso: história, tese ou problema com payoff claro.
- Examinar a janela de interesse: antes, durante e depois de estreias e outras datas, além de pautas que funcionam sem evento. Comparar períodos equivalentes e testar se um caso do mês anterior ou de outro país ainda vale para o público brasileiro. Não transformar sazonalidade em regra fixa.
- Separar Reels, Shorts e longos. A diferença entre “100 mil antes” e “200 mil hoje” é uma hipótese, não uma conversão. O YouTube mudou a contagem de views de Shorts em 31/03/2025 e manteve a métrica de visualizações intencionais para Shorts. Não aplicar um multiplicador a longos nem comparar métricas de plataformas como se fossem iguais. [Definição oficial](https://support.google.com/youtube/answer/10059070?hl=pt-BR).
- Comparar os Reels próprios que mais se destacaram com os que ficaram no padrão baixo, quando houver métricas. Um pico isolado é pista para pesquisa, não prova de que edição ou tema foi a causa. Nenhuma skill prevê viralização.
- Usar Doom e Vingadores: Doutor Destino ao lado de outras pautas apenas como casos de teste do método. Verificar se a skill compara história, adaptação, leitura de HQ, recorte, prova visual e disponibilidade de mídia. Não escolher uma pauta real, exigir aprovação de uma candidata ou iniciar produção. A amostra já registrada serve como evidência do piloto; não ampliar a pesquisa só para perseguir uma pauta ou uma data de estreia.

- **Título e thumbnail:** aprimorar as skills atuais de título, thumbnail e revisão de embalagem quando houver lacuna comprovada; usar exemplos curtos para testar as regras, sem criar embalagem final para um vídeo novo. Criar alternativas que mudem uma escolha por vez, como recorte da tese, imagem ou texto da capa. O título identifica o assunto e cria uma pergunta específica; a imagem acrescenta uma pista visual sem repetir a frase. Conferir leitura em miniatura, foco e se a abertura entrega a promessa de ambos. Escolher a imagem de capa pela ação, expressão ou evidência que se entende de relance, não só pela beleza; manter a referência provisória “Uknu” e a composição limpa já discutida.
- **Uma hipótese curta por ID (regra para uso futuro da skill):** antes de publicar um vídeo autorizado em outro trabalho, anotar uma escolha de tema, título, thumbnail ou abertura e qual sinal esperamos ver. Exemplo: “O rosto do Doom deve deixar a promessa mais clara; comparar o CTR em Sugeridos.” Depois, comparar com vídeos de formato e idade semelhantes, considerando origem do tráfego, impressões e retenção conforme a pergunta. Registrar qual ajuste vale testar a seguir. Se a amostra for pequena ou várias coisas mudarem juntas, tratar como pista, não como causa comprovada.

### Referência de aprendizado: Virality Predictor

- Avaliar o [Virality Predictor da Higgsfield](https://github.com/higgsfield-ai/skills), recurso do pacote de skills que analisa um vídeo existente e devolve sinais estimados sobre gancho, atenção e risco de queda de retenção. Usar para estudar o que torna a abertura mais clara, desperta curiosidade específica e entrega cedo uma prova da promessa. É uma segunda leitura da execução, não um oráculo de views nem um substituto da pesquisa de pauta.
- Para a escolha do tema, comparar com o método de vídeos acima da média do próprio canal; o [YouTube Agent Skill](https://github.com/jakeschincariol/youtube-agent-skill) é uma referência complementar para essa comparação e para revisar ganchos, sem confundir seu score heurístico com previsão. Reaproveitar critérios que preencham uma lacuna nas skills do Diazverso, sem duplicar o fluxo.
- **Piloto futuro:** usar primeiro material público do Diazverso ou autorizado, separar longos de Shorts/Reels e comparar casos fortes e fracos de formato e idade equivalentes. Em seguida, se valer a pena, comparar duas aberturas do mesmo vídeo mudando uma coisa por vez. Confrontar o diagnóstico sugerido com uma revisão humana simples e, quando houver, métricas reais de retenção inicial; não concluir causalidade nem adotar o score se não apontar melhorias úteis além do checklist atual. Antes de testar, conferir custo, limites de duração e formato, adequação a português e condições de envio e retenção do arquivo. Nesta atualização, só registrar a referência: não instalar, conectar conta ou enviar vídeo.

**Entregável:** skill de pesquisa aprimorada, referência reutilizável e amostra de teste documentada; exemplos de lista curta e tese apenas para verificar a saída do método.

**Aceite:** a skill explica formato, idade, denominador, controles, sazonalidade, fontes e limites; o piloto demonstra que consegue distinguir desempenho absoluto e relativo e produzir hipóteses sustentadas, sem alegar causalidade ou prever views. Falta de playback, métricas históricas ou fontes completas limita a validação correspondente, não obriga a produzir um vídeo nem escolher uma pauta. Registrar pendências e verificar a alteração no plugin antes de seguir.

## Etapa 4: roteiro, voz e retenção

Aprimorar as skills existentes de roteiro e revisão, e a referência de narração. Usar trechos existentes ou ilustrativos, não criar roteiro do próximo vídeo. A prioridade é resolver o conflito comprovado de uma frase por beat: separar pontuação e raciocínio oral dos cortes visuais, harmonizando escrita, revisão estrutural e referências dependentes. Preservar os gates factuais, de identidade e de aprovação.

- **Estrutura:** manter o formato audiovisual do canal, separando narração, cena com som original e direção visual. Conferir promessa, prova cedo, mudança de capítulo com propósito, contraponto e entrega. Para diagnóstico, marcar os trechos concretos que repetem, atrasam a prova ou perdem a linha narrativa.
- **Humanização:** reaproveitar e aprimorar a referência de voz da revisão para reescrever oralmente, com leitura em voz alta, exemplos específicos e opinião sustentada. Cortar formalidade, fórmulas repetidas e frases que soam escritas, sem inventar experiência pessoal ou alterar fatos.
- **Narração:** quando houver recurso e material autorizado, testar o mesmo trecho de 30–45 s em três versões: calma, conversa solta e storytelling. Comparar clareza, naturalidade, pausas, ênfase e vontade de continuar. Pode haver uma voz-base e variações por trecho; não decidir só pela versão mais animada. Não fixar palavras por minuto sem amostra real. Sem áudio disponível, limitar o ensaio à checagem textual e registrar a escuta como pendente.
- **Retenção:** aprimorar o método de transformar quedas e picos em hipóteses acionáveis. Comparar o utilitário da main com a skill de performance v1.1 disponível ao Dot antes de qualquer incorporação; não duplicar responsabilidades. No YouTube Studio, olhar início, duração média, porcentagem vista e momentos do gráfico junto com CTR, impressões e origem do tráfego. Comparar vídeos de duração e idade compatíveis. Retenção real de outros canais não está disponível: usar estrutura observável como referência, sem inventar dados.

- **Longo que também rende Shorts:** já na pauta e no roteiro, marcar trechos com pergunta ou gancho próprio, contexto suficiente, desenvolvimento e conclusão. Cada Short precisa funcionar sozinho sem assistir ao longo; manter a narrativa do longo natural e cortar só os trechos que sustentem esse formato.

**Entregável:** skills/referências harmonizadas, comparação antes/depois de trecho curto com mesmos fatos, promessa e beats, e orientação de voz/retenção validada até onde houver evidência.

**Aceite:** o método permite fala natural sem perder a montagem, mantém fatos/fontes e payoff, preserva os gates e não impõe ritmo sem evidência. A escuta comparativa depende de gravação real; registrar aceite parcial quando indisponível. Daniel avalia a melhoria da voz quando houver áudio, não aprova um roteiro novo como condição de avanço.

## Etapa 5: edição e linguagem audiovisual

Boa edição faz o público entender o que mudou, saber onde olhar e sentir a intenção da cena. Agilidade é tirar o que atrasa a ideia; fluidez é ligar os planos sem perder o olhar nem o fio da fala. Nem uma paleta moderna, nem cortes rápidos ou formatos da moda são critérios isolados de qualidade.

Partir de [motion](skills/diazverso-motion/SKILL.md), [decupagem](skills/diazverso-decupagem/SKILL.md), [guia de som](skills/diazverso-motion/references/som.md) e das skills de música/SFX e análise de desempenho já disponíveis, quando aplicáveis. Usar [Remotion Markup](https://github.com/remotion-dev/remotion/blob/main/packages/skills/skills/remotion-markup/SKILL.md) como referência técnica de implementação, não como regra editorial. Os nomes abaixo são candidatos: criar skill separada só quando o tópico tiver responsabilidade própria; se já houver um ponto de entrada adequado, ampliar com uma referência curta.

| Módulo candidato | O que faz e como conferir |
| --- | --- |
| **Montagem e ritmo** | Cortar, segurar ou pausar conforme a ideia, emoção e tempo de leitura; alinhar pela fala real e testar continuidade de olhar e som. Usar a [Regra dos Seis de Walter Murch](https://cpb-us-w2.wpmucdn.com/portfolio.newschool.edu/dist/e/14833/files/2017/03/MurchWalter_intheblinkofaneye-2jqoid5.pdf) para priorizar emoção, história e ritmo quando um corte tecnicamente limpo não é o melhor corte. |
| **Composição e atenção** | Definir um foco por beat; dirigir o olhar por enquadramento, escala, posição, luminosidade e movimento. Ver em tela pequena se a prova e o texto continuam legíveis e se o Nox ou o efeito não competem com o assunto. |
| **Movimento e animação** | Aplicar encenação, antecipação, timing, spacing, arcos, aceleração/desaceleração e continuidade para dar peso e intenção. Usar parallax ou câmera só quando esclarecem posição, profundidade ou revelação. [Lasseter, SIGGRAPH 1987](https://users.cs.northwestern.edu/~animation/Lasseter_1987.pdf) documenta a adaptação dos princípios clássicos de animação ao meio digital. |
| **Iluminação** | Escolher a direção e a dureza da luz pela intenção; separar personagem, evidência visual e fundo; comparar dois frames equivalentes para conferir leitura e continuidade entre planos. |
| **Cor e contraste** | Corrigir exposição e consistência primeiro, aplicar a paleta depois. Usar luminância e saturação para hierarquia e checar tons, texto e detalhes em tamanho de celular. |
| **Seleção de imagens e vídeos** | Classificar cada inserção: provar, explicar ou criar clima. Conferir pertinência, obra e continuidade, origem e direitos. Distinguir imagem de apoio de cena da obra com som original. Para clipes e imagens do vídeo, escolher o quadro ou o trecho que mostra a ação ou o detalhe no momento citado, com tempo suficiente para perceber; confirmar o que a imagem realmente comprova. Para a thumbnail, julgar a leitura do enquadramento sem áudio e sem o contexto do vídeo. |
| **Som e continuidade** | Variar efeitos antigos e novos com licença conferida, sem encobrir a fala. Testar pontes sonoras, pausas, entrada e saída da trilha; preservar o áudio da obra quando ele for parte da evidência. |
| **Retenção aplicada à edição** | Usar análise de desempenho para investigar onde o público sai, volta ou pula e formular hipóteses de corte, clareza ou promessa. Não trocar ritmo por estímulo constante nem atribuir uma queda só à edição sem olhar origem do tráfego e contexto. |

Começar por montagem, composição, movimento e iluminação na mesma cena. Os casos de thumbnail, profundidade 2D/2.5D e trilha da [Etapa 1](#etapa-1-inventário-e-referências) alimentam esta rodada. Resolver o problema de leitura ou ritmo antes de adicionar efeitos; comparar com a mesma narração e confirmar o ganho no tamanho em que o público vai assistir.

**Variações visuais pontuais:** explorar pixel art ou efeito de jogo e preto e branco em piadas, apartes fora do fluxo normal ou momentos tristes. Escolher pelo efeito narrativo e conferir se o assunto continua legível. Não transformar em filtro padrão.

### Referências de animação produzida com agentes

- **[`cartoon-3d-short`](https://github.com/mromidev/claude-animated-shorts):** referência para estudar como o Claude Code planeja e renderiza histórias animadas com personagens 2D em cenários 3D via Three.js e Remotion. Começar pelo guia visual e pelos exemplos de direção de câmera, profundidade e foco, iluminação, silhueta de personagens e sincronização de som. Avaliar o que pode virar uma melhoria pontual no kit do Content Lab, como encaixar o Nox em camadas 2D/3D ou usar movimento de câmera para revelar algo. Comparar com a mesma cena no fluxo atual antes de adotar. Estudar a técnica sem copiar roteiro, personagens ou cenas de referência e sem instalar a skill nesta atualização do plano.

- **[Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar):** avaliar separadamente direção de cena e melhorias no motor. Para as cenas, estudar no [guia de direção](https://github.com/lemomo-ai/lemo-opuscar/blob/main/DIRECTOR.md) antecipação, ação e continuidade do movimento, poses legíveis e câmera com propósito. Comparar o antes/depois de uma cena curta com o Nox, usando a mesma narração. Essas técnicas se sobrepõem a princípios clássicos de animação associados à Disney; não presumir que o projeto implemente todos os 12 princípios.
- **Para o Content Lab:** na [Etapa 6](#etapa-6-content-lab-nox-e-operação), comparar o [guia técnico](https://github.com/lemomo-ai/lemo-opuscar/blob/main/TECHNIQUE.md) com o que o motor já oferece: renderizar um quadro diretamente pelo seu tempo, sem depender do quadro anterior, e usar uma timeline única para alinhar cortes, efeitos, som e legendas. Se houver lacuna, medir tempo de prévia, consistência dos quadros e sincronia em um trecho curto antes de propor qualquer mudança. Conferir a [licença por material](https://github.com/lemomo-ai/lemo-opuscar#licence) antes de reaproveitar código, estilos ou assets; as permissões para criar um filme e para incorporar material ao plugin são distintas. Por enquanto, só referência e avaliação, sem instalar, copiar o pacote ou trocar de motor.

### Dois Reels para estudar ritmo e continuidade

As duas referências são gravações de tela com a animação rodando no computador. Os pontos abaixo vêm da descrição do Daniel; confirmar no playback e marcar breves trechos de interesse antes de aplicar.

1. **[Reel 1: texto na tela, rapidez e fluidez](https://www.instagram.com/reel/DgJUe2UMH4-/).** O vídeo dentro da gravação é vertical. Estudar como a informação troca rápido sem parecer uma sequência de blocos soltos: entrada e saída do texto, ordem da leitura e como uma animação conduz à próxima. Buscar agilidade com clareza: a pessoa precisa conseguir ler e aprender, sem acelerar tudo por padrão.
2. **[Reel 2: transformação dentro do mesmo plano](https://www.instagram.com/reel/DgWXyYuxFon/).** A abertura é mais lenta, com a construção de uma casinha. Depois entram palavras e imagens na mesma composição; uma imagem se multiplica em réplicas e o fundo muda de cor suavemente, sem precisar trocar de cenário. Estudar como passar de texto para imagem, preservar um ponto de referência visual quando o plano mudar e usar cor, posição e movimento para ligar os momentos.

Aplicar os aprendizados a **cenas existentes** do Content Lab, não copiar os vídeos. Comparar a cena atual com uma versão ajustada usando a mesma fala: na primeira, avaliar tempo de leitura e conexão entre entradas; na segunda, avaliar continuidade no mesmo plano e transição texto → imagem → réplicas. Começar no **horizontal (16:9)**; adaptar para o **corte vertical (9:16)** com enquadramento, posição e tamanho do texto próprios, em vez de só recortar. Conferir em prévia por cena, sem render completo para cada ajuste.

### Recuperar os efeitos sonoros antigos sem tirar os atuais

- Identificar os SFX antigos que o Cláudio criou (possivelmente procedurais, a confirmar) pela biblioteca ou pelo histórico do projeto. Reintegrar os que ainda funcionam **como opções ao lado dos atuais**, sem sobrescrever a biblioteca nem mudar automaticamente as cenas já aprovadas. Testar os dois conjuntos na mesma cena e escolher por função e clareza sob a narração; preservar os atuais que já funcionam.

**Entregável:** skills/referências de edição aprimoradas para as lacunas reais, duas prévias comparáveis de cena existente ou isolada quando houver ambiente e decisão por critério; sem produzir vídeo completo. Alterações do kit/app dependentes da Etapa 6 ficam registradas para a frente autorizada.

**Aceite:** a prova, a voz e a hierarquia visual ficaram legíveis; movimento, luz e som reforçam a intenção sem disputar atenção. Não exigir render completo para validar uma melhoria de edição; se prévia real estiver indisponível, registrar a validação visual/sonora pendente.

## Etapa 6: Content Lab, Nox e operação

O objetivo é aprimorar efetivamente o aplicativo e as integrações, não produzir conteúdo. Auditar o código e as dependências antes de implementar; a implementação e os testes locais pertencem à frente autorizada do Content Lab, não à escrita deste chat restrita ao plugin. Enquanto isso, especificar mudanças e aceites verificáveis, sem declarar implementação de app.

- **Desempenho e interface:** medir antes de otimizar. Registrar tempo de abertura do projeto, tempo até a primeira prévia e resposta da interface enquanto o motor processa. Rastrear o gargalo, corrigir o trecho responsável e repetir o mesmo cenário. Avaliar trocar a tela final de editor manual pouco usada por um fluxo de revisão por cena, sem remover a tela nesta etapa.
- **Prévia progressiva:** listar as cenas na ordem do vídeo e liberar cada prévia assim que ficar pronta, mesmo com outras processando. Clicar na cena deve expandi-la na tela para assistir. Mostrar os estados de fila, renderização, conclusão e erro; indicar falha com um **X vermelho pixelado** acompanhado de rótulo legível. Conferir transições e continuidade numa prévia conjunta ou no render final.
- **Render por cena, preservando a montagem atual:** auditar como o Content Lab subdivide e monta o vídeo hoje; manter as melhorias já feitas na montagem, sem voltar ao fluxo antigo. Se as cenas puderem ser processadas de forma independente, renderizá-las em paralelo com limite conforme a CPU, a GPU e a memória disponíveis, mantendo o computador responsivo. Se uma falhar, marcar a falha e continuar as outras que não dependem dela. Só liberar a montagem final quando todas as cenas necessárias estiverem prontas. Ao corrigir ou editar, renderizar só a cena afetada e as dependências que ficaram desatualizadas; reaproveitar as demais. No piloto, simular uma falha isolada e conferir que as outras concluem, a montagem aguarda e, após corrigir a cena, o vídeo fecha com a qualidade do fluxo atual.
- **Nox:** variar função, enquadramento, posição e entrada do mascote conforme a cena. Pode aparecer para reagir, explicar, apontar uma evidência ou fazer um aparte, sem repetir sempre o mesmo formato. Manter o desenho e a identidade do personagem e preservar o foco da cena.
- **Drive e planilha:** para validar a integração, verificar se o Content Lab consegue acessar a pasta autorizada e a planilha certa, registrar um item de teste em local isolado e confirmar a leitura de volta. Se o segundo canal avançar, Daniel pretende começar o controle de produção do zero. Avaliar planilha ou aba nova e preservar o histórico anterior; nenhuma limpeza de dados nesta etapa.
- **IDs de vídeo:** usar uma sequência única e crescente, independente do formato, na operação nova. Exemplo: vídeo longo recebe ID **1**, os três Shorts recebem **2**, **3** e **4**, e a próxima produção recebe **5**. Guardar o formato em um campo separado; se um Short vier de um longo, registrar o vínculo separadamente sem reutilizar o ID nem criar contador próprio. Não renumerar o acervo existente como parte deste plano.

### Armazenamento local e sincronização manual: hipótese SQLite

1. **Auditar antes de propor migração.** Mapear como o Content Lab persiste hoje as informações do vídeo, vincula mídias, abre projetos e envia arquivos. Identificar quais falhas ou retrabalhos o catálogo resolveria; não presumir que a estrutura atual seja ruim.
2. **Testar um catálogo local por ID.** Avaliar SQLite para guardar o ID sequencial do vídeo, formato, títulos candidatos, referência à thumbnail selecionada, caminhos ou referências dos assets e estado da sincronização. Áudio, vídeo, imagens e prévias continuam como arquivos em disco na proposta; o catálogo indica quais pertencem a cada vídeo e qual versão foi escolhida. Comparar simplicidade, tempo de abertura, consistência e custo de migração com o fluxo atual.
3. **Sincronizar só por ação do usuário.** Na tela do vídeo, o botão **Sincronizar com o Drive** envia os arquivos vinculados ao ID escolhido à pasta correspondente. Mostrar andamento, sucesso e falhas. Se a sincronização falhar no meio, interromper o envio e avaliar um rollback apenas do que a tentativa escreveu ou alterou, preservando os arquivos anteriores e o projeto local. Se não der para desfazer tudo, informar exatamente o que ficou no Drive e não mostrar sucesso; uma nova tentativa só ocorre depois de resolver esse estado. Salvar e editar localmente sem depender de internet; não iniciar upload automático nem copiar o banco SQLite aberto para o Drive.
4. **Aceite do piloto.** Num item de teste isolado, cadastrar títulos candidatos, escolher uma thumbnail entre duas e clicar em sincronizar. Conferir que o Drive recebeu a thumbnail selecionada e os assets corretos na pasta daquele ID. Simular falha depois de um envio parcial, conferir a interrupção, o rollback e o estado anterior no Drive, e verificar se o trabalho local permanece acessível. Comparar com o fluxo atual antes de decidir se SQLite compensa. Nenhuma implementação ou sincronização real faz parte desta atualização do plano.

### Publicação de vídeos: identificar o pacote “ClipDrop”

- Daniel quer avaliar um conjunto gratuito de skills, referido como “ClipDrop”, que ajude Claude Code ou Codex a publicar vídeos. A identificação ainda está aberta: o [Clipdrop oficial encontrado](https://clipdrop.co/apis) é uma ferramenta de imagem, não o pacote de publicação descrito. [video-agent-skills](https://github.com/Melvynx/video-agent-skills) e [OpusClip Skills](https://github.com/opus-pro/opus-skills) são candidatos funcionalmente próximos, não uma confirmação do nome.
- Confirmar qual pacote é e comparar com o fluxo manual atual. Verificar suporte a vídeo longo e Shorts no YouTube e, se fizer sentido, Reels; distinguir preparar metadados, enviar como privado, agendar e publicar. Separar licença e gratuidade da skill de custos, quotas e requisitos da API/conector. Conferir permissões, destino, proteção das credenciais, prévia e aprovação antes do envio. Primeiro avaliar sem conectar conta nem fazer upload; manter a publicação manual até Daniel aprovar qualquer mudança. Esta frente trata de vídeos, não dos posts da Comunidade descritos abaixo.

### Motor de render: piloto do raea

- Avaliar o [raea (Render Anything Engine)](https://github.com/shinyobjectz/raea) como alternativa ao Remotion e ao HyperFrames. É um candidato a render por GPU; as demonstrações e medições do projeto não provam ganho no computador do Daniel. Mapear primeiro qual motor o Content Lab usa em cada fluxo e tomar o render atual como referência.
- Em um piloto isolado e reversível, portar um trecho representativo do Diazverso com 2–3 cenas, Nox, texto/legendas sincronizados, transição e narração com trilha. Comparar a mesma mídia, resolução e taxa de quadros nos três motores quando houver equivalência, começando pelo Linux/Zorin do Daniel. Medir tempo até a primeira prévia e até o export, RAM/VRAM, estabilidade e custo de portar cenas; conferir quadros de transição, nitidez e fontes, áudio sincronizado e qualidade de saída. Registrar versão, GPU, dependências, licença e o que não tiver equivalente. Verificar se integra com prévias por cena, fila e cancelamento, sem mudar o render final.
- **Decisão:** manter o motor atual se não houver paridade nos requisitos essenciais e ganho claro que compense a migração. Se o raea só se sair melhor em um caso, considerar uso pontual. Uma troca geral exige nova decisão, teste mais amplo e caminho de volta; nada será instalado ou migrado nesta atualização do plano.

### Posts para YouTube Comunidade e Instagram: proposta futura

- **Interface e MCP:** pesquisar como o Content Lab pode preparar um post pela interface e via MCP. Separar criação, prévia e exportação de publicação. Conferir nas fontes oficiais os formatos, proporções, recortes, limites de opções e suporte da API por plataforma antes de desenhar o fluxo; não presumir que o tamanho de vídeo nem que toda função disponível na interface vale para a API.
- **Modelos a avaliar:** texto simples; texto com link de vídeo onde ele for suportado; enquete com opções de texto ou imagem conforme a plataforma; e post de imagem com legenda. Permitir selecionar ou criar a imagem de cada opção quando o formato aceitar. Dar prévia do recorte por plataforma e, para recursos sem suporte, entregar texto e imagens prontos para publicação manual.
- **Exemplo de teste:** um post na janela de Vingadores: Doutor Destino perguntando se o público gostou, achou abaixo do esperado ou superestimado, com escolhas e imagens quando couberem. Conferir legibilidade e formato em uma prévia de cada plataforma, sem postar nesta etapa.

### Ordem técnica após auditoria do Content Lab

A auditoria da main do aplicativo está registrada no diário da Etapa 6, com caminhos, revisão e critérios de teste. Prioridade: (1) corrigir padrão do planejador e reutilizar controles de thumbnail existentes; (2) instrumentar tempos e introduzir prévias por cena com estado/revisão; (3) testar cache e render incremental preservando a composição única, timeline e mix global; (4) sincronização manual e IDs, com compatibilidade do acervo; (5) decidir catálogo SQLite após medição; (6) triagens de motor, publicação e posts separadas. Não alterar o app, conector ou dados reais a partir deste chat restrito ao plugin. Usar commits e testes na frente autorizada; não criar novos vídeos para validar.

**Entregável:** melhorias de código/fluxo implementadas na frente autorizada quando viáveis, medidas reproduzíveis, prévia por cena e verificação isolada de Drive/planilha com IDs exemplificados. No chat restrito ao plugin, entregar diagnóstico, contratos, critérios e encaminhamento para implementação, com estado real e bloqueios.

**Aceite:** o fluxo mínimo consegue registrar e recuperar o mesmo item sem tocar no acervo; melhorias maiores de interface são avaliadas por tempo até a prévia e uso real, não pelo volume de mudanças.

## Etapa 7: experimento do segundo canal

**Fora do escopo do plano de evolução atual.** Esta seção preserva a ideia futura e seus critérios; não é uma etapa de execução obrigatória, nem condição de encerramento das melhorias. Só retomar como projeto separado mediante pedido explícito de Daniel, após a evolução das ferramentas.

- Se Daniel decidir executar em outro trabalho, criar o segundo canal na mesma Conta do Google e manter o atual intacto. [Guia oficial do YouTube](https://support.google.com/youtube/answer/1646861?hl=pt-BR). Nome, arroba e link são decisões separadas; testar antes de mudar bio, marca ou endereços.
- Antes da estreia, registrar a linha de base de alguns longos recentes do canal atual: impressões, CTR, retenção e tráfego de Página inicial, Sugeridos e Pesquisa, na mesma idade. Em Sugeridos, anotar quais vídeos trouxeram tráfego quando o painel mostrar. A incompatibilidade com o público antigo de Shorts é uma hipótese, não um diagnóstico.
- Nesse trabalho futuro, usar o método de pesquisa aprimorado na [Etapa 3](#etapa-3-pauta-e-modelagem-de-vídeos-longos) para selecionar e aprovar uma pauta real antes de roteirizar; só agendar a estreia depois das revisões editorial e audiovisual e da checagem operacional.
- Definir antes o que justificará continuar o teste. Acompanhar os primeiros longos em janelas comparáveis (por exemplo, 7 e 28 dias), sem declarar vitória ou fracasso por um upload. Começar com a frequência que preserve pesquisa, narração e edição; dois longos por semana é uma hipótese de capacidade, não compromisso. Se a estreia funcionar, repetir o método de seleção, não só o tema.

**Entregável futuro (não exigido neste plano):** critério de continuidade definido antes do upload, plano de estreia e leitura dos primeiros vídeos.

**Aceite futuro (não exigido neste plano):** canal original preservado; resultados lidos em janelas equivalentes e sem atribuir causalidade ao canal quando pauta, formato e produção também tenham mudado.

## Refatoração e versionamento dos plugins

- No Diazverso, pode atualizar ou substituir uma skill inteira, acrescentar uma skill quando houver responsabilidade própria e remover conteúdo duplicado ou conflitante das demais. Antes de retirar algo, conferir o que precisa ser preservado e atualizar roteamento, links, referências e verificações afetadas. Registrar a mudança no diário.
- O **Master Context** é um mapa enxuto e mantido junto com o plugin, não uma fonte absoluta. Atualizá-lo sempre que uma mudança afetar contexto, rota ou dependência; conferir a skill específica e os arquivos atuais ao encontrar divergências, harmonizar as referências e registrar a decisão, sem fazer o Master Context sobrescrever regras específicas válidas.

Durante a execução futura, pode refatorar o Diazverso, o Underturn e o Engineering Kit conforme necessário para aplicar as melhorias do plano. Em cada plugin alterado, atualizar a versão conforme a convenção do próprio projeto e verificar o resultado antes de dar a etapa por concluída.

Manter uma única versão ativa dos arquivos. Não criar `.old`, cópias de backup nem versões antigas paralelas no repositório, no Google Drive ou em outro local. Se for preciso voltar atrás, usar o histórico Git, por exemplo com `git revert`. Esta regra orienta mudanças futuras nos plugins; não pede uma limpeza de arquivos já existentes agora.

## Encerramento

**Não apagar este `README_temp.md` ao encerrar o piloto no Diazverso.** Manter o plano até concluir e validar o trabalho aplicável aos **três plugins: Diazverso, Underturn e Engineering Kit**. Isso inclui o piloto no Diazverso, os testes previstos e a aplicação e validação do padrão nos outros dois plugins. Se ainda houver trabalho pendente em qualquer um dos três, o arquivo fica.

Quando as três frentes estiverem concluídas, registrar as decisões duradouras nas skills ou documentos canônicos, conferir as referências e só então **apagar este `README_temp.md` e o `README_progresso_temp.md`**.

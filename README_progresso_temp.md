# Diazverso: progresso temporário do plano

Plano e critérios: [README_temp.md](README_temp.md). Este diário é para quem executar ou revisar uma etapa. A preparação destes arquivos não conta como início da execução.

## Como registrar

- Abra uma entrada curta por etapa ou bloco concluído. Identifique-se como **Chat** (ChatGPT em chat normal), **Claude** ou **Codex**. Se estiver usando outro assistente, escreva o nome dele.
- Registre na ordem os passos que de fato levou a cabo (geralmente 2–4 linhas), o que mudou, por que escolheu a abordagem, a evidência disponível e o que falta. Cite arquivos e commit quando houver. Não cole logs longos, contexto inteiro nem credenciais. Diferencie verificação feita de teste não executado.
- Na retomada, confira a fonte atual e a revisão registrada. Se discordar de uma decisão, acrescente uma entrada curta com a evidência e a alternativa; não reescreva silenciosamente a entrada anterior. Não repita o trabalho que o próximo passo não exige.
- Se uma etapa não puder avançar no chat normal, registre o bloqueio e siga com o restante que couber no escopo. Só leve ao Daniel dúvidas que realmente impeçam uma decisão, com as opções e a recomendação.

## Modelo de entrada

### AAAA-MM-DD | Etapa N — bloco | Chat / Claude / Codex

- **Estado:** em andamento / concluído / bloqueado / revisão.
- **Passos feitos:** 1. … 2. … 3. …
- **Mudança e motivo:** …
- **Evidência:** arquivo, commit e checagem (ou o que não pôde ser verificado).
- **Pendência / próxima ação:** …

## Ponto de partida

Escopo e diário documentados. Nenhuma etapa iniciada por esta atualização. Aguardar o sinal do Daniel antes de iniciar a execução.


## Sessão: Inventário de Skills — Chat

### 2026-11-30 | Etapa 1 — retomada editorial e origem das skills | Chat

- **Estado:** inventário editorial concluído nesta sessão; sem alteração de skills.
- **Passos feitos:** 1. Retomado o inventário anterior (8 necessidades cobertas, 7 parciais). 2. Relidos os dois READMEs temporários e o README geral; conferida a árvore completa da main e o catálogo deste chat. 3. Reabertas as referências de escrita/estrutura e auditadas as dependências de motion, decupagem e narração.
- **Decisão:** manter pesquisa, roteiro e revisão como pontos de entrada; ampliar referências, não duplicar. Humanização já coberta por [voz](skills/diazverso-revisao/references/voz.md); pesquisa de outliers/modelagem permanece parcial. A análise de performance tem base conceitual no Master Context V1.4, mas não há skill independente na main (16 SKILL.md na árvore), nem no catálogo consultável deste Chat. O Dot informa ter diazverso-analise-performance v1.1; conteúdo e versão não conferidos por Chat. Narração existe na main como [referência](skills/diazverso-core/references/narracao.md), não como skill independente. Master Context é referência revisável por evidência; não impor 150–170 nem 220 ppm sem medição.
- **Evidência:** [snapshot da main auditada](https://github.com/DanielHABDias/DiazVerso-Plugin/tree/209015d50864643a588816557b0409344b1b3dd9); [pesquisa](skills/diazverso-pesquisa/SKILL.md), [roteiro](skills/diazverso-roteiro/SKILL.md), [revisão](skills/diazverso-revisao/SKILL.md).
- **Próximo:** Dot comparar a v1.1 disponível em seu ambiente com a cobertura da main antes de decidir incorporar/adaptar; não instalar nem importar agora.

### 2026-11-30 | Etapa 1 — P1: frase por beat, checagem textual | Chat

- **Estado:** conflito confirmado; piloto textual ilustrativo executado; validação com áudio real pendente.
- **Passos feitos:** 1. [Escrita](skills/diazverso-roteiro/references/escrita.md) linha 3 permite fala contínua, mas exige conectivos mas/então; [estrutura](skills/diazverso-revisao/references/estrutura.md) item 5 exige uma frase por beat 1,5–3 s e divisão de frases longas. 2. [Decupagem](skills/diazverso-decupagem/SKILL.md) já aceita meia frase por beat; [motion](skills/diazverso-motion/SKILL.md) e [padrão visual](skills/diazverso-core/references/padrao-visual.md) trabalham com tempos da fala e mudanças visuais. 3. Não localizado trecho final aprovado na árvore da main; VD_0008 é referência citada, não roteiro disponível. Usada amostra fictícia, não fala do Daniel.
- **Teste:** promessa idêntica: explicar por que o movimento não basta para dar clareza a uma cena. Mesmos 12 beats visuais planejados (36 s nominais, 3 s por beat, sem timecode medido): personagem, fundo, recorte, rosto, detalhe, seta, reação, destaque, fundo escuro, comparação, detalhe final, síntese. A e B seguem os mesmos pontos e ordem; barras marcam beats, não pausas obrigatórias.
  - A (controle, frases isoladas): O personagem entra na tela. / O fundo também se move. / O recorte muda de tamanho. / O rosto perde destaque. / O detalhe fica escondido. / A seta indica outra região. / A reação passa despercebida. / O destaque compete com a prova. / Escurecer o fundo ajuda. / A comparação deixa isso claro. / O detalhe volta a aparecer. / Movimento sozinho não garante clareza.
  - B (proposta, períodos encadeados): O personagem entra na tela / e o fundo também se move, / só que, quando o recorte muda de tamanho, / o rosto perde destaque. / O detalhe fica escondido, / a seta indica outra região / e a reação passa despercebida, / porque o destaque compete com a prova. / Escurecer o fundo ajuda, / e a comparação deixa isso claro: / o detalhe volta a aparecer. / Movimento sozinho não garante clareza.
  - **Resultado textual:** ambas mantêm os mesmos elementos e payoff; B tem quatro períodos em vez de doze, preserva os 12 pontos de montagem e explicita relações. A frase causal em B interpreta a mesma composição fictícia; em roteiro factual exigir que o nexo esteja sustentado. Não há áudio, render, escuta, duração real, preferência do criador ou métrica de retenção medida.
- **Decisão:** propor harmonização de escrita/estrutura e conferir referências dependentes de narração, decupagem, motion e entrada antes de editar; conservar beats independentes de pontuação e usar tempos reais quando disponíveis. Não fixar palavras/min. Etapa 1 pede inventário e teste escolhido, não alteração de regras.
- **Próximo:** após aceite do Dot, testar com trecho aprovado de 30–45 s, mesma promessa/fatos e beats, comparar leitura e sincronismo; escolher direção vocal com Daniel a partir de amostra real. Sem mudança de skill agora.

### 2026-11-30 | Etapa 1 — matriz audiovisual | Chat

- **Estado:** mapeamento documental concluído; pilotos visuais e sonoros não executados. Coberta = procedimento documentado; parcial = base com lacuna; ausente = procedimento específico não localizado. Nenhuma afirmação de capacidade do app em execução.
- **Passos feitos:** lidas motion, decupagem, padrão de edição/visual, montagens 2D, som, música, QA, imagens/direitos, thumbnail/modelo, Nox e find-broll; confrontadas com os oito módulos da Etapa 5.
 
| Necessidade | Cobertura na main | Evidência e menor ação útil | Dependência |
| --- | --- | --- | --- |
| Montagem e ritmo | Parcial | [Decupagem](skills/diazverso-decupagem/SKILL.md) + [padrão](skills/diazverso-motion/references/padrao-de-edicao.md): beats, ritmo e prévias; substituir rigidez de cortes por intenção/tempo de leitura; testar continuidade com mesma fala. | Prévia real; Regra dos Seis de Murch, indicada no plano, ainda não aplicada. |
| Composição e atenção | Parcial | [Padrão visual](skills/diazverso-core/references/padrao-visual.md): contraste, evidência, legibilidade; [montagens 2D](skills/diazverso-motion/references/montagens-2d.md): foco, zoom, enquadramento. Complementar foco dominante e hierarquia por beat; conferir tamanho de celular. | Dois frames comparáveis. |
| Movimento e animação | Parcial | [Motion](skills/diazverso-motion/SKILL.md) e montagens 2D: zoom, máscaras, troca de poses, transições; falta método de antecipação, timing, spacing, arcos e easing por intenção. | Kit vigente e referência Lasseter indicada no plano; sem adoção automática. |
| Iluminação | Ausente (método específico) | Padrão visual e montagens 2D usam contraste/escurecimento, não roteiro de direção, dureza e continuidade de luz. Acrescentar referência curta à motion, não criar skill por padrão. | Dois frames equivalentes; capacidade do kit a confirmar. |
| Cor e contraste | Parcial | Padrão visual define contraste 4,5:1 e identidade, modelo de thumbnail usa contraste; falta correção de exposição e hierarquia de luminância/saturação antes da paleta. | Frames reais e tela pequena. |
| Seleção de imagens/vídeos | Coberta | [find-broll](skills/find-broll/SKILL.md), [imagens e direitos](skills/diazverso-core/references/imagens-e-direitos.md), decupagem: origem, enquadramento, beat, prova e áudio original. Reaproveitar; rotular função provar/explicar/clima se necessário. | Arquivo real, origem, direitos, tempo. |
| Som e continuidade | Parcial | [Som](skills/diazverso-motion/references/som.md) + [música](skills/diazverso-decupagem/references/musica.md): eventos, silêncio, ducking, licença, síntese de SFX. Testar pontes/caudas, reduzir som obrigatório a cada troca quando não serve à fala; recuperar antigos sem retirar atuais. | Escuta real; histórico e catálogo de SFX do app. |
| Retenção aplicada à edição | Parcial | [QA](skills/diazverso-decupagem/references/qa.md) prevê review_pacing e [estrutura](skills/diazverso-revisao/references/estrutura.md) diferencia retenção potencial de analytics; falta protocolo pós-publicação na main. | Dot v1.1 e métricas reais, formato/idade/tráfego comparáveis. |
| Arte de personagens, edição localizada | Parcial | [Nox](skills/diazverso-nox/SKILL.md), [modelo thumbnail](skills/diazverso-thumbnail/references/modelo-palavra.md) e imagens/direitos cobrem poses/recortes, não edição genérica controlada. Candidata externa [OpenAI imagegen](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md): separar criação de edição e preservar invariantes; adaptar referência curta sem instalar. | Ferramenta autorizada e direitos; teste Homem-Aranha/Mjolnir + edição só do elemento solicitado, comparar restante; não gerado. |
| Thumbnail limpa | Parcial | [Thumbnail](skills/diazverso-thumbnail/SKILL.md) já testa A/B, prévia 320px, foco e legibilidade; [modelo](skills/diazverso-thumbnail/references/modelo-palavra.md) ainda impõe moldura, fundo HQ e Nox grande, contrariando preferência do plano para teste limpo. Propor opção sem borda/fundo HQ obrigatório. | Confirmar qual referência “Uknu” e comparar com mesma promessa; sem atribuir CTR. |
| Profundidade/câmera 2D/2.5D | Parcial | Montagens 2D: primeiro plano, sobreposição e zoom/detalhe; não método integrado de camadas com parallax relativo, oclusão, luz e atmosfera. Reaproveitar composição/movimento/iluminação. | Prévia mesma fala; 3D não obrigatório; catálogo app não verificado. |
| Trilha cinematográfica/pesquisa | Parcial | Música registra fontes/atribuição/licença e clima; som tem busca Openverse. Falta seleção por função de cada trecho e comparação de Reels fortes/fracos com direitos separados. | Faixas licenciadas, escuta, métricas Reels e playback. |
| Nox e identidade | Parcial | Nox tem Character Lock, poses, importação e aparições previstas, mas regra de frequência/aparte pode limitar variação; escolher função narrativa e foco. | Pacote e cenas reais. |

- **Hipóteses e limites:** Murch, Lasseter, cartoon-3d-short e Lemo-Opuscar são referências já apontadas pelo plano, não técnicas testadas neste bloco. Reels não vistos; origem dos SFX antigos não confirmada. Instruções rígidas de corte, câmera, trilha e frequência de Nox são candidatos a piloto, não erros comprovados de desempenho. O padrão atual não foi modificado.
- **Próximo:** depois das frentes editoriais, piloto da mesma cena (montagem/composição/movimento/luz) com mesma fala e análise de leitura, foco e revelação. Não alterar Content Lab.

### 2026-11-30 | Etapa 1 — matriz operacional e triagem externa | Chat

- **Estado:** inventário concluído; hipóteses e dependências em aberto.
- **Passos feitos:** conferidos [Content Lab](skills/diazverso-contentlab/SKILL.md), [Drive](skills/diazverso-drive-setup/SKILL.md), [estrutura](skills/diazverso-drive-setup/references/estrutura.md), [coordenação](skills/diazverso-criacao-video/SKILL.md), READMEs e fontes públicas oficiais das ferramentas/plataforma. Sem operação em app, conta ou canal.

| Necessidade | Cobertura na main | Evidência e menor ação útil | Dependência |
| --- | --- | --- | --- |
| Metadados de vídeo/alcance | Ausente (diagnóstico específico) | [YouTube: divulgação de GenAI](https://support.google.com/youtube/answer/14328491) e [codificação](https://support.google.com/youtube/answer/1722171) não demonstram benefício de remover tags técnicas ou simular CapCut; [comunicado oficial](https://support.google.com/youtube/thread/424874071?hl=en) afirma que rótulo sozinho não afeta recomendações/monetização. Manter metadados verdadeiros, licença, origem e divulgação aplicável; não implementar. | Evidência causal inexistente nesta triagem; não testar falsificação de editor. |
| Publicação / ClipDrop | Ausente (automação, manual coberto) | [Coordenação](skills/diazverso-criacao-video/SKILL.md) entrega kit manual, proíbe envio. [Clipdrop](https://clipdrop.co/apis) é API de imagem; nome do pacote de publicação segue incerto. [video-agent-skills](https://github.com/Melvynx/video-agent-skills) MIT, Claude Code, publish via Treg para longos/Shorts/Reels/TikTok; depende de conta/API/serviço, gratuidade do repositório não garante custo zero. [OpusClip](https://github.com/opus-pro/opus-skills) MIT, CLI/MCP com chave API, foco em clips/postagem social; suporte exato ao longo, privados, quotas e custos não verificados. | Identificar pacote; revisar permissões, API, custos e aprovação em Etapa 6, sem upload. |
| Motor raea | Ausente (integração); candidato | [raea README](https://github.com/shinyobjectz/raea), [LICENSE](https://github.com/shinyobjectz/raea/blob/main/LICENSE), [NOTICE](https://github.com/shinyobjectz/raea/blob/main/NOTICE): Rust/Bevy, GPU, React/TS, Linux/macOS/Windows, build Rust/Bun/CMake e libs Vulkan no Linux; FSL-1.1-ALv2 restringe uso concorrente, Apache-2.0 após dois anos de cada versão. Main do plugin documenta Remotion; paridade com kit, áudio, legendas, HyperFrames e ganho em Zorin não verificados. | Licença por uso, GPU real, piloto isolado 2–3 cenas; não instalar, migrar ou trocar motor. |
| Prévia e revisão por cena | Parcial | Decupagem/motion descrevem motion_preview e inspeção beat a beat; Content Lab descreve fila e kit_docs, não comprova prévias progressivas independentes por cena. | Código do app como referência futura e execução real para medir. |
| Render incremental/paralelo e desempenho | Parcial | [Entrada](skills/diazverso/SKILL.md) documenta fila de um job por vez; motion usa composição única Remotion. Não comprova cache de cena, paralelismo, cancelamento ou isolamento de falhas. | Auditoria do app e métricas Etapa 6; sem mudança de app. |
| Drive/planilha | Parcial | Drive já prevê esquema, permissões, leitura de retorno e modo manual; não valida nova pasta/planilha nem integração real. | Conta e ambiente autorizados, teste isolado. |
| IDs únicos entre formatos | Parcial | Estrutura atual TF_/VD_/SH_, reserva por ID; plano futuro de sequência única longa/Short não está implementado. | Decidir migração somente para novo fluxo, preservar acervo. |
| SQLite e sync manual por ID | Ausente (proposta específica) | Plugin documenta checkpoints/links, não comprova SQLite, upload transacional ou rollback. | Auditar persistência do app; medir benefício e piloto de falha, Etapa 6. |
| Posts Comunidade/Instagram | Ausente (fluxo específico na main) | Kit manual de vídeo não equivale a criação/prévia/publicação de posts e enquetes. | Documentação oficial e teste de formatos Etapa 6, sem postar. |

- **Decisão:** manter manual e Remotion documentado como baseline até evidência; nenhuma instalação, edição de metadados, execução local, publicação ou alteração no app. A triagem de documentação não prova compatibilidade, gratuidade dos serviços ou performance. 
- **Próximo:** aguardar conferência do Dot para aceite da Etapa 1. Prioridades: P1 conflito frase/beat; P2 método comparativo de pauta (outliers, idade, mediana, controle e fontes); P3 narração por áudio aprovado; P4 comparar skill de performance do Dot antes de incorporar; P5 piloto audiovisual. Decisões importantes futuras: identificar referência “Uknu” e pacote “ClipDrop”; confirmar a amostra de voz. Não são impedimentos para o inventário.

### 2026-11-30 | Etapa 1 — checkpoint para revisão | Chat

- **Estado:** inventário e checagem textual entregues; aceite do Dot pendente. Matriz distingue documentação na main, disponibilidade relatada no Dot e referências externas. Etapa 2 não iniciada.
- **Evidência:** este diário, links acima e snapshot auditado. Única escrita nesta rodada é o próprio diário; commit gerado pelo GitHub e conferido na resposta do Chat após leitura da main. Nenhuma alteração de skill, app ou outros plugins.
- **Pendências:** trecho aprovado/áudio, prévias reais, métricas de performance, identidade de Uknu e ClipDrop, licenças/integração a confirmar na etapa aplicável. Não declarar esses pilotos como concluídos.


### 2026-11-30 | Etapa 2 — contexto, roteamento e piloto A/B documental | Chat

- **Sessão:** Inventário de Skills (continuação). **Estado:** proposta e três ensaios documentais concluídos; aceite integral de ganho/qualidade em execução real parcial, revisão do Dot pendente. Etapa 1 aceita documentalmente pelo Dot, conforme mensagem recebida; Daniel autorizou continuar sem nova confirmação não bloqueante.
- **Passos feitos:** 1. Relidos plano, diário, entrada, [AGENTS](AGENTS.md) e [hook](hooks/hooks.json), na [main de partida b7ac981](https://github.com/DanielHABDias/DiazVerso-Plugin/tree/b7ac9810438e45b9d7141ca3ed3be02a271cd2c5). 2. Reutilizados roteamento, checkpoint e QA existentes. 3. Comparadas duas rotas sobre mesmas entradas/aceite nos três casos abaixo, sem agente externo, execução local ou app. 4. Registrada proposta, sem alterar skills.
- **Decisão:** não inventar um novo orquestrador. A entrada já exige uma skill principal por etapa, referências mínimas e checkpoint; AGENTS reforça isso; hook do Claude carrega a entrada inteira em startup/resume/clear/compact. O ganho a testar é compactar a entrada e evitar releituras preservando regras obrigatórias, não substituir uma baseline já enxuta por uma caricatura de leitura integral. A compatibilidade do núcleo com outros plugins e seus protocolos não foi auditada por restrição de escopo.

**Checklist proposto (núcleo comum, ainda não implantado):**
1. Na entrada, identificar projeto, próxima entrega, regra de contexto, permissões/gates e checkpoint; carregar as regras indispensáveis e conservar as decisões vigentes.
2. Usar o índice de intenções já existente; abrir uma skill principal e somente caminho/símbolo/diff/referência pertinente. Filtrar resultados na origem, reutilizar leitura válida; buscar fonte atual ao mudar revisão.
3. Escolher rota pela tabela, reavaliar se uma ação direta virar investigação. Para delegar: objetivo, entradas/caminhos, restrições, aceite e retorno curto; evitar duplicidade.
4. Validar configuração/sintaxe do trecho afetado e dependências/limites; executar teste funcional focado quando disponível. Preservar revisão factual, direitos, aprovação, sincronismo, identidade, QA e gates finais; prévia isolada não certifica o vídeo completo.
5. Parar ao alcançar evidência suficiente; retornar resultado, verificação e pendência. Atualizar checkpoint ativo: objetivo, decisão, feito, evidência/revisão, bloqueio, próxima ação. Não apagar histórico do diário nem criar backups.

**Tabela de roteamento (proposta):**

| Situação | Rota |
| --- | --- |
| Tarefa simples nova e verificável | Executor leve se disponível; sem coordenador de repasse. |
| Sessão aberta, caminho/comando conhecido, ajuste único | Execução direta no contexto atual. |
| Bloco independente com localização/leitura e aceite claro | Delegar o bloco inteiro a executor leve se disponível. |
| Frentes com fontes/saídas independentes | Dividir por resultado, paralelizar somente quando possível, integrar e conferir no coordenador. |
| Risco, evidências conflitantes ou decisão difícil | Parecer pontual especializado; retornar execução à rota econômica. |
| Sem seleção de modelo/delegação | Executar diretamente e distinguir limitação de resultado; não simular agentes. |

**Grafo mínimo de intenções:** ajuste de cena → [motion](skills/diazverso-motion/SKILL.md) → beat/contrato vigente; QA pontual → [decupagem](skills/diazverso-decupagem/SKILL.md) → [QA](skills/diazverso-decupagem/references/qa.md) apenas para o achado; pauta → [pesquisa](skills/diazverso-pesquisa/SKILL.md) → [acesso web](skills/diazverso-pesquisa/references/acesso-web.md) se pertinente; métricas/retomada/descrição → [coordenação](skills/diazverso-criacao-video/SKILL.md) → [analyze_metrics.py](skills/diazverso-criacao-video/scripts/analyze_metrics.py), [resume.py](skills/diazverso-criacao-video/scripts/resume.py) ou [descrição](skills/diazverso-criacao-video/references/descricao.md), respectivamente. Não duplicar a tabela completa da entrada.

**Piloto (A = procedimento atual documentado; B = proposta; mesmo Chat e entradas por caso; não A/B independente de custo/modelo):**

| Caso e aceite comum | A — atual | B — enxuto | Resultado observado / limite |
| --- | --- | --- | --- |
| Ajuste de cena: mudar apenas movimento de S02 para static, alinhar descrição; preservar S01, ativo, texto, áudio, objetivos, formato, duração e continuidade. Usado [exemplo versionado de Short](skills/diazverso-decupagem/examples/short-remotion-props.example.json) SH_0001 MODELO_DE_ESTRUTURA (contrato legado de clips, não produção aprovada). | Ajuste por ID e conferência dos campos selecionados nas duas cenas e timeline, conforme [validador](skills/diazverso-decupagem/scripts/validate_composition.py) e QA atuais. | Ajuste direto S02, checagem de movimento/referência/cues/objetivo no alvo, igualdade do restante e limites da timeline. | Ensaio em memória via JS: saídas idênticas; S01 e dados globais iguais, 1080×1920, 30 fps, 180 frames, captions/áudio/asset preservados, timeline contígua; reframe→static. Primeira tentativa falhou por structuredClone indisponível; repetida com JSON e passou nas checagens selecionadas. Não executado validador Python, preview ou render; não certifica runtime, aparência ou qualidade real. |
| Pesquisa divisível: auditoria real de cobertura de pesquisa comparativa e métricas, retomando Etapa 1 (não seleção de pauta da Etapa 3). Mesmas três fontes: pesquisa, acesso-web e analyze_metrics.py; cinco critérios de evidência (contexto de idade/porte, registro de fonte/certeza, acesso honesto, métricas verificadas/CTR/duração/sem causalidade, hipótese com aprovação). | Conferência sequencial pelo coordenador sobre o conjunto. | Bloco editorial/fontes e bloco métricas separados, integração por critérios IDs R1–R5. | Três leituras GitHub feitas no ensaio; as duas rotas no mesmo contexto retornaram os mesmos cinco critérios presentes e mesmas fontes. Leitura confirma ausência de método explícito de mediana comparativa nesses textos e de dimensão de superfície no utilitário. A/B usa a mesma função/entradas, equivalência documental, não avaliação independente, agentes ou pesquisa de público real. |
| Retomada: retomar Etapa 1→2 real, sem repetir inventário, preservar aceite, escopo e próximo passo, conferir revisão. Entrada idêntica: diário main, commit b7ac981, plano e mensagem de aceite do Dot/autorização. | Consultar diário completo, revisão e etapa pertinente, reconciliar decisão mais recente. | Consultar checkpoint final, conferir a fonte fresca e commit, abrir só seção 2 do plano, reconciliar decisão. | Checagem programática dos três estados no diário integral e no checkpoint deu igualdade; blob da main corresponde ao arquivo no commit b7ac981 (5248f3dd02b6aef032234fea5bf247cb52c61fb1). Registro anterior dizia aceite pendente; mensagem atual informa aceite e autoriza etapa 2. Sem repetir inventário. Retomada do plano, não de VD/SH; não executado resume.py nem verificação de produção/Drive. |

- **Verificação e limites:** três ensaios documentais com mesma entrada e critérios por par; não há telemetria de tokens, comparação de tempo independente, delegação ou seleção de modelos. Na pesquisa, as 3 leituras foram compartilhadas pelas duas rotas, não são economia por rota. Na cena foram conferidas 2 cenas na rota A e 1 alvo + invariantes na B; não equivale a tempo economizado. Na retomada foram 3 consultas de fonte/commit/plano compartilhadas, sem afirmar economia de chamadas. Não medi retrabalho além da tentativa de JS que falhou e foi corrigida. O piloto não comprova ganho real nem autoriza propagação. O padrão atual já contém parte do método proposto.
- **Performance:** Dot relata que diazverso-analise-performance v1.1 tem diagnóstico por superfície, cautela de amostra e hipóteses/testes. Chat verificou na main o utilitário analyze_metrics.py (observações verificadas, CTR/duração derivados, hipótese antes de registrar ideia), não a skill v1.1. Comparar responsabilidades antes de incorporar na etapa pertinente; não importar agora.
- **Pendência / próxima ação:** Dot conferir aceite documental da Etapa 2; teste funcional de cena com artefato real, ensaio com executor leve/delegação real e retomada de produção com revisão fresca, mantendo aceites e medindo custo total quando disponível. Não bloquear as frentes documentais por essas limitações; não declarar aceite integral de ganho nem replicar para Underturn/Engineering Kit sem evidência. Nenhuma decisão bloqueante adicional de Daniel nesta rodada. Parar antes da Etapa 3. Única escrita: diário, preservando entradas anteriores; commit e leitura da main serão conferidos na resposta do Chat. Sem Work/Codex, instalação, modificação de skill/app/outros plugins ou publicação.


### 2026-11-30 | Etapa 2 — complemento Graphify | Chat

- **Sessão:** Inventário de Skills. **Estado:** triagem documental e planejamento concluídos; execução local e medição pendentes. Daniel autorizou seguir o plano e reforçou commits na main.
- **Problema:** reconstrução repetida de contexto de skills e código em sessões Claude Code/Codex.
- **Feito:** identificado [Graphify](https://github.com/Graphify-Labs/graphify), distinto de GraphQL; documentação indica AST local, consultas por símbolo/subgrafo, atualização incremental, integração Claude/Codex e extração semântica de docs com modelo. Custo inicial e atualização precisam entrar na medição; licenças MIT/Apache-2.0 por material, privacidade e configuração a confirmar antes de adotar. Não instalado.
- **Decisão/evidência:** [plano Etapa 2](README_temp.md#piloto-complementar-graphify-grafo-técnico-de-código-e-documentação) ampliado no [commit 4b02ef5](https://github.com/DanielHABDias/DiazVerso-Plugin/commit/4b02ef5941e82a5e7af2d2fb7afe9ba102354037). Manter índice editorial de intenções e grafo técnico gerado separados; consultar o menor subgrafo, abrir fonte real, invalidar índice obsoleto e proteger dados. Comparar contra busca dirigida atual, mesmo modelo/revisão/aceite, contabilizar construção, atualização e uso repetido. Content Lab e Engineering Kit são candidatos futuros, não alterados.
- **Próximo:** piloto local autorizado quando houver ambiente; não afirmar economia nem replicar antes de medir. A autorização para avançar à Etapa 3 não transforma a pendência de ganho operacional da Etapa 2 em resultado verificado.

### 2026-11-30 | Etapa 3 — pesquisa comparativa e triagem de pautas | Chat

- **Estado:** em andamento; método incorporado, triagem inicial documentada; amostra comparável e candidata editorial final ainda não aceitas.
- **Problema:** a pesquisa já cobria tese e fontes, mas não um protocolo explícito de seleção de controles, mediana por canal, separação tema/recorte/embalagem/execução e janela de interesse.
- **Feito:** 1. Acrescentada [referência de pautas comparativas](skills/diazverso-pesquisa/references/pautas-comparativas.md), acionada apenas quando pertinente pela skill de pesquisa, sem nova skill; versões portátil e Claude sincronizadas em 1.29.5. 2. Consultadas fontes públicas em português/inglês e nichos próximos (Doom, X-Men, Spider-Man); consultados READMEs de [YouTube Agent Skill](https://github.com/jakeschincariol/youtube-agent-skill) e [Higgsfield](https://github.com/higgsfield-ai/skills) como referências opcionais; sem executar scores, instalar ou enviar mídia. 3. Tentadas duas buscas de outliers vidIQ (PT/EN); créditos insuficientes, zero cobrados, renovação informada 06/12; não repetir chamadas pagas sem confirmação de créditos. 4. Triagem via fontes públicas, sem acesso a playback/transcrições ou métricas próprias.
- **Evidência:** [commit 4b02ef5](https://github.com/DanielHABDias/DiazVerso-Plugin/commit/4b02ef5941e82a5e7af2d2fb7afe9ba102354037). Método: controles do mesmo canal/idade/formato; mediana excluindo candidato; sem denominador adequado não calcular índice. Preferir cinco ou mais controles quando disponíveis. Não confundir views absolutas e desempenho de estreia.

**Triagem inicial consultada em 30/11/2026 (contagens exibidas por indexador, rastreio indicado como mês anterior, data exata da medição desconhecida; não são views atuais nem de uma janela fixa. Idade abaixo é na consulta, não na medição).**

| Canal / idioma | Vídeo | Publicação | Idade aproximada | Duração / formato | Views exibidas | Inclusão |
| --- | --- | --- | --- | --- | ---: | --- |
| Marvel Brasil / PT-BR | [Quem é o Doutor Destino?](https://www.youtube.com/watch?v=ibczMiqvyBA) | 12/07/2026 | 141 dias | capítulo listado em 1h09m27s, duração exata não verificada | 226.271 | referência local oficial; origem/rivalidades, divulgação de estúdio, não controle de canal independente |
| Comics Explained / EN | [Marvel just retconned Dr. Doom’s origin](https://www.youtube.com/watch?v=elkHwF5waCw) | 25/09/2026 | 66 dias | não verificada | 463.402 | mudança na origem; candidato a destaque, não outlier provado |
| Comics Explained / EN | [Marvel just retconned Spider Man & Dr. Doom](https://www.youtube.com/watch?v=Fz2U_xlDQMo) | 09/09/2026 | 82 dias | não verificada | 574.507 | recorte de dois personagens reconhecíveis, candidato a destaque |
| Comics Explained / EN | [One World Under Doom Full Story](https://www.youtube.com/watch?v=Me9M-NFMYxw) | 21/07/2026 | 132 dias | não verificada | 187.072 | narrativa completa; idade/estrutura diferente, não controle equivalente |
| Comics Explained / EN | [Marvel's Absolute Universe X-Men](https://www.youtube.com/watch?v=gNJlomg_2EA) | 08/10/2026 | 53 dias | não verificada | 135.134 | referência adjacente, candidato a controle |
| Comics Explained / EN | [Spider-Man’s New Villain](https://www.youtube.com/watch?v=E6TFw2z2vY4) | 04/10/2026 | 57 dias | não verificada | 181.301 | referência adjacente, candidato a controle |
| Thragg Loves Marvel / EN | [Secret Wars Explained: How Doctor Doom Became God](https://www.youtube.com/watch?v=jkhWxYA3sFw) | 06/10/2026 | 55 dias | capítulo em 12m09s, duração exata não verificada | 6.859 | canal pequeno (128 inscritos exibidos), recorte de saga; sem mediana do canal |

- **Limite:** não há amostra representativa de longos por canal, duração/idade na medição não confirmadas, nem controles suficientes em PT-BR. Não calcular outlier nem atribuir causalidade a tema/embalagem. Só títulos/descrições/chapter lists examinados: promessa inferida da embalagem, primeira prova/progressão/payoff reais não verificados. Reels próprios, dados por superfície e CTR indisponíveis nesta rodada.

**Lista curta preliminar (fontes primárias da editora; ainda não é escolha de estreia):**

| Candidata | Diferencial e prova possível | Limite |
| --- | --- | --- |
| Doutor Destino: quando salvar alguém vira motivo para controlar tudo | Contrastar a missão de salvar a mãe em [Triumph and Torment (1989)](https://share.marvel.com/comics/discover/1444/self-contained-stories) e a ascensão após salvar o mundo em [One World Under Doom](https://share.marvel.com/comics/discover/2493/one-world-under-doom), com a [declaração de imperador em #1](https://www.marvel.com/comics/issue/123518/one_world_under_doom_2025_1_variant/variant). Tese interpretativa, não causalidade canônica entre histórias. | Ler HQs/edições e conferir painéis, direitos, contraponto; sem assumir trama do filme. |
| Como Doom reconstruiu o multiverso e por que o poder não resolveu tudo | [Secret Wars (2015)](https://share.marvel.com/comics/discover/508/secret-wars), [Marvel Avengers](https://www.marvel.com/teams-and-groups/avengers/in-comics); prova: Battleworld, Reed e conflito. | Explicação concorrida, cuidado com spoilers; história completa exige mais mídia/tempo. |
| O novo vilão do Homem-Aranha / o que torna uma ameaça nova interessante | Sinal preliminar de recorte de personagem em [vídeo sobre ASM #1000](https://www.youtube.com/watch?v=E6TFw2z2vY4); alternativa evergreen/atual. | Fonte primária da edição e recorte ainda não verificados, não sustentar tese agora. |
| X-Men: por que uma releitura muda a identidade da equipe | Sinal preliminar em [Midnight X-Men](https://www.youtube.com/watch?v=gNJlomg_2EA); possibilidade de comparação sem depender de Doom. | Fonte primária e diferencial por confirmar. |

- **Recomendação preliminar:** primeira candidata. Promessa: compreender a contradição entre salvar e dominar em Victor, por dois casos de HQ; contraponto: a missão de resgate não é automaticamente egoísmo nem prova de continuidade causal; concluir com distinção entre intenção e exercício de poder. Gancho hipotético: Doom já salvou pessoas; por que isso não o transforma automaticamente em herói? Provas: edição de 1989 e One World Under Doom #1, contexto Blood Hunt; confirmar painéis e disponibilidade/direitos antes de escrever. Janela sugerida 7–13/12/2026, se pesquisa/produção/gates permitirem, antes de estreia brasileira em 16/12 anunciada pela [imprensa Disney Brasil](https://imprensa.disney.com.br/novidades/vingadores-doutor-destino-o-que-se-sabe-at%C3%A9-agora-sobre-o-filme-mais-esperado-do-ano); outras páginas oficiais antigas divergem, rever perto da publicação. Não publicar nem prometer estreia. Hipótese futura: com mesmo título, testar capa com Doom sozinho versus Doom em oposição visual à pessoa que pretende salvar, medir CTR em Sugeridos com idade/impressões comparáveis; sem ID de produção, ainda não registrar hipótese como experimento ativo.
- **Próximo:** completar amostra com controles BR/EN de formato/duração e idade verificadas, checar origem das contagens, observar vídeos/transcrições, confirmar HQs e mídia; comparar as candidatas sem priorizar só calor de lançamento. Só então fechar Etapa 3 e solicitar escolha editorial quando necessária. Não avançar a roteiro, edição ou segundo canal. Sem alteração do app, outros plugins, Work/Codex, instalação, backups ou publicação.


### 2026-11-30 | Etapa 3 — amostra relativa BR/EN e candidata sustentada | Chat

- **Sessão:** Inventário de Skills (continuação). **Estado:** amostra exploratória com denominadores calculados e candidata editorial recomendada; aceite integral parcial (sem playback, histórico na mesma idade e leitura integral das HQs).
- **Problema:** a triagem anterior tinha views isoladas sem controles e duração confirmada. VidIQ MCP continua sem créditos conforme retorno anterior; não foram repetidas chamadas pagas.
- **Feito:** recuperados plano e checkpoint; consultadas tabelas públicas [Comics Explained](https://digitalcreators.jp/en/channel/en/UCKxQmKgrkUv4S7P5w0pLayw/videos/) (Digital Creators, atualizado 28/11/2026; datas como exibidas pelo indexador, possível diferença de fuso com YouTube) e [Gustavo Cunha](https://vidiq.com/youtube-stats/channel/@gustavocunhavideos/videos/) (página pública vidIQ, views acumuladas de 27/11/2026 UTC). Também examinados [Ei Nerd](https://vidiq.com/youtube-stats/channel/@einerdtv/videos/), [ComicTropes](https://vidiq.com/youtube-stats/channel/@comictropes/videos/) e [OFICINE](https://vidiq.com/youtube-stats/channel/@oficine/videos/) como contexto. OFICINE só tinha Shorts na amostra e não entra no cálculo. Páginas individuais dos indexadores e dois watch URLs tentados não abriram; links abaixo derivados dos IDs expostos nos links das tabelas, não vídeos assistidos. Títulos abreviados por assunto. Não usar títulos especulativos como prova de vazamentos ou trama.
- **Método:** mediana de controles por canal, candidato excluído; views acumuladas em snapshot comum por grupo, não views de 7/28 dias. Sem combinar canais ou gêneros. Grupos exploratórios não aleatórios: EN, todos os nove longos de HQ exibidos entre 7 e 18/10 além do candidato (17–32 min); BR, seis vídeos de discussão/explicação de produções futuras entre 24/09 e 20/10, duração 11–20 min, excluindo reviews de episódio/filme, Shorts, listas e notícia não relacionada. O controle inclui concorrentes e pauta do mesmo evento; diferença de idade e contexto ainda pode distorcer a razão. Não afirmar causalidade.

**Amostra EN — Comics Explained; snapshot 28/11/2026; idioma inglês, longos, referência de HQ.**

| Vídeo (rótulo abreviado) | Publicação (fonte) | Idade aprox. | Duração | Views | Inclusão |
| --- | --- | --- | --- | ---: | --- |
| [HQ como chave para Doomsday](https://www.youtube.com/watch?v=lk8NcAQqRg8) | 2026-10-15 | 44 d | 21:13 | 1294662 | candidato |
| [Retorno de Nova](https://www.youtube.com/watch?v=P0C1wrY5ucU) | 2026-10-18 | 41 d | 17:52 | 124026 | controle |
| [Hulk vs Quarteto Fantástico](https://www.youtube.com/watch?v=qPu6Qz4P8VQ) | 2026-10-17 | 42 d | 22:51 | 266898 | controle |
| [Eddie Brock volta a ser Venom](https://www.youtube.com/watch?v=cPPaixSgPoQ) | 2026-10-16 | 43 d | 21:37 | 276922 | controle |
| [Absolute Green Lantern](https://www.youtube.com/watch?v=q1e82qoMVmM) | 2026-10-14 | 45 d | 31:35 | 214510 | controle |
| [Absolute Superman / Brainiac](https://www.youtube.com/watch?v=k8Yx2-CRNmA) | 2026-10-12 | 47 d | 28:57 | 337192 | controle |
| [Midnight Fantastic Four](https://www.youtube.com/watch?v=OmkqyvEQK5c) | 2026-10-10 | 49 d | 21:28 | 448463 | controle |
| [Midnight X-Men](https://www.youtube.com/watch?v=gNJlomg_2EA) | 2026-10-09 | 50 d | 28:40 | 507487 | controle |
| [Resposta da Marvel ao universo Absolute](https://www.youtube.com/watch?v=znI1d8KVRVg) | 2026-10-08 | 51 d | 30:36 | 1252625 | controle |
| [Guerra dos Lanternas Verdes](https://www.youtube.com/watch?v=QW_pYL9EjBQ) | 2026-10-07 | 52 d | 29:15 | 210226 | controle |

Mediana dos 9 controles = 276922; candidato = 1294662; razão = 4.68×. A idade varia 41–52 dias; candidato 44 dias. Outro controle, resposta da Marvel ao Absolute, também tem ~1,25M; sinal de que não só Doom merece atenção. A promessa observável no título do candidato aproxima uma HQ do filme, mas a primeira prova, a progressão e o fechamento não foram vistos. O título não confirma que o filme adapte aquela HQ.

**Amostra BR — Gustavo Cunha; snapshot 27/11/2026; português, longos, discussões de adaptações e lançamentos.**

| Vídeo (rótulo abreviado) | Publicação UTC | Idade aprox. | Duração | Views | Inclusão |
| --- | --- | --- | --- | ---: | --- |
| [Doomsday: imagens e teorias sobre Latvéria](https://www.youtube.com/watch?v=J8T1ojW8yvQ) | 2026-10-07 | 51 d | 19:58 | 166374 | candidato |
| [Doomsday: Ultron e Doom](https://www.youtube.com/watch?v=pWQ_dGEIkMM) | 2026-10-08 | 50 d | 11:15 | 97265 | controle |
| [Zodíaco: série Marvel](https://www.youtube.com/watch?v=DOKRAplhw40) | 2026-10-13 | 45 d | 14:47 | 111162 | controle |
| [Game of Thrones: conquista de Aegon](https://www.youtube.com/watch?v=2-3NqXMNPL8) | 2026-10-02 | 56 d | 12:35 | 68118 | controle |
| [Novo filme Star Wars](https://www.youtube.com/watch?v=16FchYP6n6U) | 2026-09-30 | 58 d | 11:57 | 107497 | controle |
| [Doomsday: cenas vazadas e prólogo](https://www.youtube.com/watch?v=7FDdEmt61fc) | 2026-09-24 | 64 d | 13:51 | 168573 | controle |
| [Duna 3: história do filme](https://www.youtube.com/watch?v=VWJQrI6Car8) | 2026-10-20 | 38 d | 13:54 | 102368 | controle |

Mediana dos 6 controles = 104932.5; candidato = 166374; razão = 1.59×. Idades 38–64 dias, candidato 51 dias; outros vídeos sobre Doom variam de 97.265 a 168.573 no mesmo grupo. Sinal moderado, não prova de demanda pela tese do Diazverso. Contexto adicional: Ei Nerd tem react do trailer final (23/11, 11:23, 1.966.858 views no snapshot de 27/11); não incluir no denominador de HQ/ensaio, pois é react imediato de lançamento. ComicTropes tem ensaios de histórias dos Vingadores e de outros quadrinhos; não inferir outliers a partir de idades distintas. Nenhuma métrica própria de Reels/Shorts foi obtida.

**Lista curta atualizada:**
- **P1 — Por que o Doutor Destino quer salvar o mundo dominando-o?** Tese interpretativa: salvar alguém e impor controle são ações distintas; a proteção pode ser usada como justificativa para governar. [Marvel, lista Mephisto](https://share.marvel.com/comics/discover/2503/mephistos-most-impactful-deals) confirma missão de Doom e Strange para libertar a mãe em Triumph and Torment (1989); [Marvel, One World Under Doom](https://share.marvel.com/comics/discover/2493/one-world-under-doom) confirma Strange entregando o manto em Blood Hunt, promessa de devolução e projeto de unificação mundial sob Doom. Provas-alvo: resgate/decisão na HQ de 1989, transferência do manto e proclamação em One World Under Doom #1 (2025); a leitura integral e os painéis ainda não foram conferidos. Contraponto: a missão pela mãe não é necessariamente dominação; não afirmar causalidade entre as duas obras nem que o filme as adapta.
- **P2 — O que acontece quando Doom tenta reconstruir o universo?** [Secret Wars (2015)](https://share.marvel.com/comics/discover/508/secret-wars) confirma incursões e Battleworld; [Marvel, saga de Thor](https://www.marvel.com/articles/comics/the-full-reading-order-of-jason-aaron-s-thor) contextualiza Doom, Strange e Molecule Man construindo esse mundo. Tema mais concorrido, requer mais pesquisa e cuidado com spoilers.
- **P3 — O que muda quando a Marvel transforma seus heróis em terror?** Refinamento das hipóteses anteriores de X-Men e Aranha: [trailer oficial de Midnight](https://www.youtube.com/watch?v=gXA43tBXy_o) anuncia a linha e a estreia de X-Men, Fantastic Four e Spider-Man em 07/10/2026; [prévia editorial noticiada](https://aiptcomics.com/2026/08/27/midnight-spider-man-x-men-fantastic-four-3/) indica páginas disponíveis para investigar. Sinal EN forte para o universo alternativo; interesse BR específico e leitura das edições ainda não comprovados. Alternativa fora da dependência do filme, embora ligada a lançamento de HQ; não é evergreen comprovado.

**Recomendação:** P1. Público BR interessado em Marvel e comportamento de personagens; promessa: explicar, por duas histórias, a diferença entre querer proteger e querer decidir pelo mundo. A prova inicial deve ser o resgate, seguida da promessa do manto e da decisão de unificar a Terra; payoff distingue intenção e poder, sem atribuir motivo psicológico como fato. [Disney Brasil, comunicado de 23/11](https://imprensa.disney.com.br/novidades/a-marvel-studios-apresenta-o-trailer-e-o-p%C3%B4ster-finais-de-vingadores-doutor-destino) confirma estreia brasileira em 16/12/2026. Janela pré-estreia 07–13/12 é hipótese condicionada a todos os gates, não prazo garantido; se não houver tempo, manter tese de HQ após lançamento, sem prometer conteúdo do filme. Hipótese de embalagem: manter título de trabalho e composição limpa, mudar apenas a presença de uma segunda figura (Doom só vs Doom e pessoa que pretende proteger), avaliar CTR em Sugeridos com impressões/idade comparáveis quando existir produção. Não gerar thumbnail nem registrar experimento ativo sem ID.

- **Limites/pendências:** pesquisa pública validou dados de amostra e fontes editoriais primárias, mas não playback, retenção, histórico de views em idade fixa, nem páginas completas das HQs e direitos de cada mídia. Não confundir tese sustentada preliminarmente com roteiro aprovado. Falha de acesso a páginas individuais registrada; sem novo gasto vidIQ, sem acesso às contas. 
- **Próximo:** Dot pode conferir aceite documental da Etapa 3 e decidir se a pendência de playback/contagens históricas impede avanço; Daniel deve aprovar a pauta antes da Etapa 4. Se possível, confirmar HQs/painéis autorizados e trechos de referência antes de escrever; não avançar automaticamente. Única escrita desta rodada: diário, na main; sem alterar skills, versão, app, outros plugins ou canais, sem Work/Codex, instalação, backup ou publicação.

### 2026-11-30 | Alinhamento de escopo — evolução de ferramentas, não produção | Chat

- **Sessão:** Inventário de Skills. **Problema:** o plano confundia a melhoria das skills e do Content Lab com a preparação de um vídeo de estreia; a saída anterior da Etapa 3 exigia aprovação de pauta e a Etapa 4 previa roteiro completo.
- **Feito:** relido o plano; corrigidos objetivo, Comece aqui, tabela de etapas, entregáveis/aceites das Etapas 3–6 e delimitação da Etapa 7. Pesquisas, trechos, capas e cenas servem como pilotos de métodos reutilizáveis, não como produções. Preservados critérios e referências técnicas; proposta de segundo canal mantida como projeto futuro separado, sem execução obrigatória. O escopo de escrita deste chat continua sendo o plugin; melhorias do Content Lab devem ser implementadas na frente autorizada, não presumidas concluídas.
- **Decisão:** a amostra BR/EN do commit [a4afd44](https://github.com/DanielHABDias/DiazVerso-Plugin/commit/a4afd4440d5c6877a6bc9ad94c3f8e0c60a34a89) é evidência de teste da referência de pesquisa já incorporada, não escolha de pauta. Não exigir aprovação de Doom, leitura integral de HQ para produção ou data de estreia para seguir melhorando skills. Manter limites de playback e métricas como pendências de validação do método. Não repetir pesquisa de pauta para produzir um vídeo. Nenhuma produção iniciada.
- **Evidência:** [README_temp.md](README_temp.md), objetivo e critérios revisados; histórico deste diário mantido. Só documentos alterados, sem nova versão do plugin, skill/app/canal ou instalação.
- **Próximo:** conferir o aceite da melhoria de pesquisa com o Dot, registrar validações parciais e seguir para a Etapa 4 como melhoria das skills de roteiro/revisão/voz (prioridade: conflito frase por beat), usando trechos curtos de teste, sem pauta aprovada nem roteiro novo. Depois, aprimorar edição e encaminhar/implementar melhorias do Content Lab na frente autorizada. Retorno sempre problema, feito e pendências; commits na main.

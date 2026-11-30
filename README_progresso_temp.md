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

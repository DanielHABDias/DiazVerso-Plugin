---
name: diazverso-roteiro
description: "Use para escrever ou editar roteiro longo ou Short na voz do Diazverso, no Content Lab ou em Google Doc nativo com template e vínculo à produção quando o Drive estiver conectado."
---

# Diazverso — Roteiro nativo, formatado e vinculado

**Objetivo:** produzir **um Google Doc nativo por vídeo**, no local certo, e atualizar **somente** a linha correspondente da aba `Produções`, com verificação após cada escrita. Esta skill não concede conexão ao Drive ou Sheets.

## Pré-condições

1. Consultar a linha da produção em `Produções`: ID estável `VD_####` ou `SH_####` (o `productionId` do Content Lab; sequência única, nunca inventado), tipo LONGO/SHORT, tese/contexto e links atuais. Se a produção ainda não existir, **não criar silenciosamente** uma linha; ativar a etapa de promoção de ideia apropriada.
2. Verificar conta conectada, permissões, raiz `Diazverso`, `Roteiros`, ID da planilha e aba real. **Nenhum ID de Drive/Sheets é universal**.
3. Descobrir se a linha já tem roteiro ou há Doc com o ID na pasta. Se houver, **reutilizar/editar de forma controlada** após ler sua estrutura. Não duplicar por repetição.
4. Carregar `templates/roteiro-longo-v1.json` ou `templates/roteiro-short-v1.json` a partir do pacote. Não depender da conta Google do autor para obter o template.

## Direção editorial

**Obrigatório ao escrever ou editar narração:** consultar a [voz e o humor do Daniel](references/escrita.md#voz-e-humor-do-daniel). Aplicar o tom ao texto, sem cota de gírias ou piadas. Antes de entregar um roteiro completo, conferir a distribuição na [revisão de voz](../diazverso-revisao/references/voz.md); em ajuste pontual, conferir o trecho e as falas vizinhas sem reescrever o restante.

O texto segue [escrever o roteiro](references/escrita.md): embalagem antes, gancho nos primeiros segundos, raciocínio ligado por relações naturais, novos ganchos quando a narrativa pedir, fala conversacional em períodos independentes das trocas visuais e direção visual separada da narração. Pelo Content Lab, o roteiro vai em `creative_write` com `script.chapters` e blocos `narration`, `scene` e `direction`, na organização audiovisual do VD_0008; ajustes pontuais usam `script_get` e `script_edit` com revisão e IDs estáveis. Só o texto de `narration` é lido pela voz; títulos, cenas, direção e fontes ficam fora. O Google Doc é opcional quando o Drive estiver conectado. Sem acesso ao Drive, o roteiro fica no Content Lab (ou num arquivo local) e entra no pacote de registro manual para o criador subir ([modo manual](../diazverso-drive-setup/references/modo-manual.md)).

Antes de preencher o roteiro, escolher o formato e a entrega em [formatos editoriais](../diazverso-core/references/formatos-editoriais.md). Desenvolver a proposta escolhida — história, análise, acontecimento ou ensino — com tese/pergunta, questões que criam curiosidade, exemplos e evidências que as resolvem e fazem o argumento avançar até o payoff. Comparações, críticas e explicações podem conduzir o vídeo quando sustentam essa entrega. Em ensino através de personagens, conectar situação da obra → escolha/consequência → princípio → aplicação ou reflexão específica, distinguindo fato, interpretação e analogia. Não obrigar uma moral em histórias nem prometer mudança garantida ao espectador. Para o uso das referências de linguagem, consultar [vídeos e princípios](../diazverso-motion/references/linguagem.md) apenas quando necessário.

## Criação e preenchimento

- Para um Doc novo, usar ferramenta Google Drive para **criar um arquivo nativo** `application/vnd.google-apps.document`, com nome `VD_#### — [tema] — Roteiro` ou `SH_#### — [tema] — Roteiro`; mover ao destino correspondente.
- Usar `scripts/build_requests.py` desta skill **se houver executor Python**, ou aplicar a mesma lógica de maneira direta: inserir o texto dos parágrafos do template, aplicar `namedStyleType` `TITLE`, `SUBTITLE`, `HEADING_1`, `HEADING_2`, marcar etiquetas de `NARRAÇÃO` / `SOM DA CENA` em negrito. **Google Docs usa índices UTF-16**. Não formatar um texto plano só no chat e chamá-lo de Doc formatado.
- Se o editor permitir **cópia nativa de um modelo compatível**, copiar e preencher sem perder estilos; nunca presumir que ID de modelo de outra conta é válido.
- Substituir placeholders pelas informações **realmente aprovadas**; campos pendentes continuam identificados como tal. Distinguir fala da narração, áudio original autorizado de cena e direção visual **não narrada**. Preservar fontes, gate de revisão e `Kit de publicação — NÃO NARRAR`.
- Ler o Doc de volta e conferir pelo menos: título, hierarquia de parágrafos nativa, seções principais, texto, ID de vídeo, pasta correta e ausência de erros de conteúdo/posição. **Não declarar revisão audiovisual sem render.**

## Sincronizar a planilha com segurança

1. Reconsultar a aba `Produções` imediatamente antes de escrever; localizar a linha **pelo ID único**, não por índice antigo. Confirmar `TIPO`, tema e estado esperado.
2. Se a célula `ROTEIRO` já aponta ao mesmo Doc, operação é idempotente. Se aponta a outro Doc, **não substituir sem análise**.
3. Gravar a URL **do documento nativo**, não de uma pasta, usando a ação Google Sheets autorizada. Não sobrescrever títulos, observações, link YouTube ou estados de aprovação.
4. Ler a célula de volta, conferir ID/URL e verificar que há exatamente um vínculo ativo da produção. Se a escrita na planilha falhar após criar o Doc, **preservá-lo**, registrar `VÍNCULO PENDENTE` e retomar sem gerar cópia.
5. Atualizar status somente quando a etapa correspondente foi realmente executada; `PUBLICADO` exige publicação real e `REVISÃO APROVADA` exige evidência.

## Gate para próxima tarefa

**Roteiro criado na pasta certa + estilos/estrutura verificados + URL de roteiro sincronizada e relida na linha correta da planilha.** Quando algum destes passos não puder ser executado, marcar **PARCIAL/BLOQUEADO**, com evidência do Doc e pendência de sincronização. Não prosseguir como se tivesse concluído.

Para decisões editoriais carregar `diazverso-core` apenas quando necessário; para escolha de ferramentas consultar `diazverso-contentlab`, evitando carregar toda a documentação do projeto.

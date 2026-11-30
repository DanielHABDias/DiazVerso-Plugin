# Consolidação: grafo de roteamento, orquestração barata e grafo de código

Especificação para executores (Haiku). Piloto feito no DiazVerso-Plugin; replicar nos demais sem commit/push até Daniel aprovar.

## Estado encontrado

| Repo | Já consolidado | Falta |
| --- | --- | --- |
| DiazVerso-Plugin | Entrada `skills/diazverso/SKILL.md` (injetada pelo hook) com "contexto enxuto", tabela "Qual skill abrir", checkpoint. **Piloto:** `scripts/build_skill_graph.py` gera `skills/GRAFO.md`; `--check` e `validate_plugin.py` falham se desatualizado; entrada e manutenção apontam para ele. | Regras de orquestração por modelo; bloco comum no AGENTS.md; referência de protocolo. |
| ContentLab | AGENTS.md (operação do app), skills `contentlab-control`, `contentlab-packages`; `npm run check`. | Nada sobre economia de contexto, orquestração ou grafo de código para desenvolver o app. |
| underturn-games-studio | Mais maduro: `underturn-context-engine` (preflight, `skill-map.json`, `context_map.py --format compact`, `route_request.py`), `references/roteamento.md`, `compactacao.md`, testes `test_routing/test_context_graph/test_context_metrics`. AGENTS raiz e do plugin exigem o preflight. | Orquestração por modelo (Haiku/Opus); regra de grafo de código para `scripts/`. Não criar GRAFO.md: o grafo é `skill-map.json`. |
| engineering-kit | `engineering-context` (busca dirigida por caminho/símbolo, diff antes de hunks, checkpoint, ficha de projeto). Validador com links, órfãos e ciclos. | Sem AGENTS.md, sem índice de intenções, sem orquestração por modelo. Codex-first: modelo só quando o host permitir. |

## A. Bloco comum (colar como está)

```markdown
## Contexto e orquestração (regras comuns)

**Entrada da sessão.** Na primeira tarefa: identificar projeto, entrega observável, permissões/gates e checkpoint vigente. Carregar uma vez esta seção e a entrada do plugin; não recarregar a cada pedido. Na retomada, ler o checkpoint e reler só o que mudou (`git status`, `git diff --stat`).

**Orçamento de contexto.** Uma skill principal por etapa e só a referência da próxima ação. Não reler o que segue válido. Ler trechos (offset/limit, `grep -n`), não arquivos inteiros, salvo arquivo curto ou edição ampla. Filtrar logs e saídas na origem (`| tail -20`, `grep -E 'FAIL|Error'`); nunca colar log inteiro.

**Roteamento pelo grafo.** Rota evidente: ir direto. Dúvida: consultar o grafo do plugin (só a linha pertinente) e abrir a skill e a referência indicadas. O grafo orienta; o arquivo real decide. Grafo ausente ou desatualizado: regenerar ou usar a tabela de entrada.

**Orquestração.** O modelo principal (Sonnet) coordena: decide a rota, divide o trabalho, confere o resultado e responde.
- **Haiku** para execução mecânica e leitura: aplicar edição especificada, renomear, gerar/atualizar índices, rodar validadores, localizar arquivos/símbolos, resumir um arquivo ou comparar dois. Prompt com caminhos exatos, critério de pronto e formato de retorno.
- **Opus** só como analista pontual: decisão difícil, arquitetura, conflito de requisitos, investigação que não converge. Uma pergunta específica, contexto mínimo, retorno curto (recomendação + motivo + risco). Nunca vários Opus em paralelo sem necessidade; não delegar a ele execução mecânica.
- Delegar só quando abrir/explicar/revisar a tarefa custa menos que fazê-la. Ajuste único com caminho conhecido: fazer direto.
- Paralelizar Haikus apenas em partes independentes (uma área cada, só leitura ou arquivos disjuntos). Conferir no arquivo real todo achado antes de agir.

**Retorno curto.** Subagente devolve até ~10 linhas: feito, arquivos, evidência (comando + resultado), pendências. Sem prosa, sem colar código lido.

**Validação enxuta.** Rodar o validador/teste mais estreito que cobre a mudança; o completo só antes de entregar. Reportar comando e resultado; distinguir executado de não executado. Não declarar pronto sem artefato real.

**Checkpoint.** Ao trocar de etapa ou com histórico longo, substituir (não empilhar) por: objetivo, decisões, arquivos/artefatos, evidência, bloqueios, próximo passo.

**Grafo de código.** Em código, orientar-se por índice, não por releitura: `git ls-files | grep <termo>` (caminho), `git grep -n '<símbolo>'` ou a ferramenta Grep do host (definição e chamadores), `git diff --stat` e depois só os hunks pertinentes (diff), `git log --oneline -5 -- <arquivo>` (histórico). Ler a definição, um chamador e um teste; expandir só se faltar evidência. Índice gerado (ex.: Graphify) é opcional e auxiliar: consultar subgrafo pequeno, abrir o arquivo real antes de editar, nunca carregar o grafo inteiro, não instalar sem autorização.
```

## B/C. Por repositório

Regras gerais para o executor: editar só os arquivos listados; não commitar, não dar push, não instalar dependências; preservar alterações alheias no working tree (`git status` antes e depois); retornar no formato curto do bloco.

### DiazVerso-Plugin (`/home/daniel/Documentos/Projects/DiazVerso-Plugin`)

**Onde colar:** `AGENTS.md` (fim do arquivo) — o bloco A inteiro. Para quem usa o plugin, criar `skills/diazverso/references/contexto-e-orquestracao.md` com o bloco A (sem o título `##`, com `# Contexto e orquestração`). Não colar o bloco na entrada `skills/diazverso/SKILL.md` (injetada em toda sessão).

**Texto específico (acrescentar após o bloco, em AGENTS.md e na referência):**
```markdown
- Grafo deste plugin: `skills/GRAFO.md`, gerado por `scripts/build_skill_graph.py` a partir da tabela "Qual skill abrir" da entrada, do frontmatter e dos links de cada SKILL.md. Não editar à mão; regenerar após mudar skills, a tabela ou referências.
- Validar: `python3 scripts/build_skill_graph.py --check` e `python3 scripts/validate_plugin.py`.
- Não tocar: `assets/brand/nox/` (Nox canônico), `assets/manifest.json` (hashes), `hooks/hooks.json`, `README_temp.md`/`README_progresso_temp.md` (do criador).
```

**Passos (Haiku):**
1. Colar bloco A + texto específico no fim de `AGENTS.md`.
2. Criar `skills/diazverso/references/contexto-e-orquestracao.md` (mesmo conteúdo, título `#`).
3. Em `skills/diazverso/SKILL.md`, regra 1 "Contexto enxuto": acrescentar ao fim uma frase: `Orquestração e economia de contexto: [protocolo](references/contexto-e-orquestracao.md).` Nada mais na entrada.
4. Rodar `python3 scripts/build_skill_graph.py` (a nova referência não muda o grafo da entrada; se mudar, aceitar) e depois `--check`.
5. Rodar `python3 scripts/validate_plugin.py` → esperar `"status": "VALID"`. Falhas comuns: link quebrado, padrão de "histórico" (`[A-M]\d{2}`, datas com "altera/atualiza") no texto novo.

**Validação do repo:** `python3 scripts/build_skill_graph.py --check`; `python3 scripts/validate_plugin.py`; pacote opcional `python3 scripts/build_plugin.py --output /tmp/<dir>/diazverso.zip` (fora do repo).

### ContentLab (`/home/daniel/Documentos/Projects/ContentLab`)

**Onde colar:** `AGENTS.md`, nova seção ao fim `## Desenvolvimento do app` contendo o bloco A + texto abaixo. Não tocar `skills/contentlab-control/SKILL.md` nem `skills/contentlab-packages/SKILL.md` (operação do app, carregadas por usuários; só 2 skills, sem grafo de skills).

**Texto específico — grafo de projeto:**
```markdown
### Grafo de projeto (onde procurar)

| Área | Código | Documento | Teste estreito |
| --- | --- | --- | --- |
| MCP/CLI | `src/adapters/` | `docs/MCP.md`, `docs/MCP-MEDIA.md` | `npx vitest run src/adapters` |
| Motion/kit | `src/motion/` | `docs/MOTION.md`, `docs/MOTION-NARRATIVE.md`, `docs/MOTION-EDITORIAL.md`, `docs/ESTILO_HQ.md` | `npx vitest run src/motion`; `npm run qa:motion` |
| Render/prévia | `src/render/` | `docs/RENDER_E_PREVIEW.md` | `npx vitest run src/render` |
| Narração/voz/áudio | `src/audio/` | `docs/NARRACAO_E_VOZ.md` | `npx vitest run src/audio` |
| Mídia/transcrição | `src/media/` | `docs/MIDIA_E_TRANSCRICAO.md` | `npx vitest run src/media` |
| Timeline | `src/timeline/` | `docs/TIMELINE_E_COMPONENTES.md` | `npx vitest run src/timeline` |
| Roteiro/projeto/fila | `src/core/` | `docs/ROTEIRO.md`, `docs/FORMATO_CONTENTLAB.md` | `npx vitest run src/core` |
| Drive/Sheets | `src/integrations/` | `docs/GOOGLE-DRIVE.md` | `npx vitest run src/integrations` |
| Pacotes | `src/package/` | `docs/FORMATO_CONTENTLAB.md` | `npx vitest run src/package` |
| Troca de rosto | `src/face-swap/` | `docs/TROCA_DE_ROSTO.md` | `npm run qa:face-swap` |
| UI | `src/ui/`, `src/main.jsx` | — | `npm run build` |
| Servidor/setup/update | `src/server/`, `src/setup/`, `src/update/`, `scripts/` | `docs/DISTRIBUICAO.md`, `docs/SEGURANCA_E_PRIVACIDADE.md` | `npx vitest run src/server` |

- Localizar: `git ls-files src | grep <termo>`; símbolo: `git grep -n "export .*<nome>\|function <nome>"`; chamadores: `git grep -n "<nome>("`; mudança: `git diff --stat` e depois `git diff -- <arquivo>`.
- Não abrir `node_modules/`, `dist/`, `output/`, `release/`, `data/projects/` nem mídia em `assets/` por rotina.
- Validar: teste estreito da área; antes de entregar `npm run check` (vitest + build), filtrando a saída (`npm run check 2>&1 | tail -30`).
- Não tocar: `project.json` de projetos, `licenses/`, chaves de release (`scripts/release-keys.mjs`), `data/`.
```

**Passos (Haiku):**
1. Conferir a tabela: `ls src` e `ls docs`; remover linhas cujo diretório não exista; conferir que testes existem na área (`git ls-files src/<área> | grep -c test`) — se zero, trocar a coluna por `npm run test`.
2. Colar bloco A + texto específico no fim de `AGENTS.md`, sob `## Desenvolvimento do app`.
3. Rodar `npx vitest run src/adapters 2>&1 | tail -5` só para confirmar que o comando estreito funciona (não é exigido verde para doc).
4. Retornar: linhas removidas/ajustadas, resultado do comando.

**Validação do repo:** `npm run test`; `npm run build`; `npm run check`; QA opcionais `npm run qa:mcp|qa:motion|qa:hq` (exigem app/dependências; não rodar sem pedido).

### underturn-games-studio (`/home/daniel/Documentos/Projects/underturn-games-studio`)

**Onde colar:** criar `plugins/underturn-roblox/references/orquestracao.md` com o bloco A (título `#`), menos o parágrafo "Roteamento pelo grafo" — substituir por: "Roteamento: seguir o preflight de `underturn-context-engine`; grafo = `skills/underturn-context-engine/references/skill-map.json`, consulta `python skills/underturn-context-engine/scripts/context_map.py --root . --query \"...\" --format compact` (até 3 caminhos)." Ligar em `skills/underturn-context-engine/SKILL.md` (última linha: acrescentar `references/orquestracao.md` à lista "sob demanda", no mesmo formato das existentes). No `AGENTS.md` raiz, bullet "Contexto obrigatório": acrescentar `Delegação por modelo: plugins/underturn-roblox/references/orquestracao.md.` No `plugins/underturn-roblox/AGENTS.md`: uma frase equivalente após o primeiro parágrafo.

**Texto específico (fim de `orquestracao.md`):**
```markdown
- Haiku típico aqui: atualizar `skill-map.json` e `references/roteamento.md` após mudar skills; rodar os testes do plugin; ler um GDD de `ideias/<jogo>/` e resumir só o assunto pedido.
- Opus típico: arquitetura Luau cliente/servidor, segurança de economia/DataStore, decisão de direitos de asset.
- Grafo de código: Luau vive no Studio Cloud (sem Git); usar Script History/Output e busca no Studio. No repositório, só `scripts/` do plugin: `git grep -n`.
- Não tocar: `ideias/` de outros jogos, `.github/workflows/`, `THIRD_PARTY_NOTICES.md`, nome legado `underturn-studio-git-sync`.
```

**Passos (Haiku):** 1. Criar `references/orquestracao.md`. 2. Editar as 3 linhas citadas. 3. Se `validate_plugin.py` exigir que referências estejam no `skill-map.json` (`depends_on` da context-engine), acrescentar o caminho lá. 4. Rodar validação abaixo, na pasta `plugins/underturn-roblox`. 5. Não criar `GRAFO.md`.

**Validação do repo** (em `plugins/underturn-roblox`): `python scripts/validate_plugin.py`; `python scripts/test_routing.py`; `python scripts/test_context_graph.py`; `python scripts/test_context_metrics.py`; `python scripts/test_setup_contract.py`. CI: `.github/workflows/validate-underturn-plugin.yml`.

### engineering-kit (`/home/daniel/Documentos/Projects/engineering-kit`)

**Onde colar:** criar `skills/engineering-context/references/orquestracao.md` com o bloco A (título `#`; no parágrafo Orquestração acrescentar "quando o host permitir escolher modelo; no Codex, aplicar a mesma divisão por etapa"). Ligar em `skills/engineering-context/SKILL.md` com uma linha final: `Para delegação por modelo e grafo de código, consulte [orquestração](references/orquestracao.md).` (obrigatório: o validador acusa referência órfã). Criar `AGENTS.md` na raiz (só desenvolvimento do kit; `package.py` empacota apenas `plugin.json` e `skills/`) com o bloco A + texto abaixo.

**Grafo de skills:** portar `DiazVerso-Plugin/scripts/build_skill_graph.py` para `scripts/build_skill_graph.py` com estas diferenças: sem tabela de entrada — intenção = primeira frase da `description`; `ENTRY=None`; título "Grafo de roteamento do Engineering Kit"; incluir também links para outros `SKILL.md` como subskills (ex.: `engineering-java` → `java-design`, `java-spring`, `java-validation`). Saída `skills/GRAFO.md` (entra no pacote). Ligar `--check` em `scripts/validate.py` (`errors.append` se diferente) e adicionar teste `test_graph_current` em `tests/test_structure.py` (copiar root, alterar uma description, esperar erro).

**Texto específico (AGENTS.md):**
```markdown
- Grafo: `skills/GRAFO.md`, gerado por `python scripts/build_skill_graph.py`; não editar à mão.
- Grafo de projeto (para os projetos onde o kit é usado): seguir `engineering-context` — diff antes de hunks, busca por caminho/símbolo, ficha de projeto fora do kit. Graphify só como piloto autorizado.
- Validar: `python scripts/validate.py`; `python -m unittest discover -s tests -p 'test_*.py'`; pacote `python scripts/package.py /tmp/engineering-kit-candidate.zip`.
- Não tocar: `tests/plugin.schema.json`, `tests/Apache-2.0.txt`, `docs/*-results.json`, versão em `plugin.json`/`CHANGELOG.md` sem pedido. Nada corporativo no repositório.
```

**Passos (Haiku):** 1. Criar referência e linha de ligação. 2. Criar `AGENTS.md`. 3. Portar o script e gerar `skills/GRAFO.md`. 4. Integrar `--check` ao `validate.py` e o teste. 5. Rodar a validação (requer `pip install -r requirements-dev.txt` já instalado; se faltar PyYAML/jsonschema, parar e reportar, não instalar).

**Validação do repo:** `python scripts/validate.py` → `PASS: ...`; `python -m unittest discover -s tests -p 'test_*.py'`; `python scripts/build_skill_graph.py --check`.

## Aceite comum

- Validadores e testes do repo verdes, com comando e resultado no retorno.
- Entrada de cada plugin cresce no máximo 1–2 linhas; o bloco fica em referência ou AGENTS.md.
- Nenhum commit/push; `git status --short` no retorno.

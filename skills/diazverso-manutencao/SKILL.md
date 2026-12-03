---
name: diazverso-manutencao
description: "Use ao criar ou alterar skills, scripts, assets, estrutura e documentação do plugin Diazverso, mantendo conteúdo atual, enxuto e com referências íntegras."
---

# Manutenção do plugin e das skills

Trabalhar sempre na `main` da fonte autorizada, verificar a versão corrente e preservar alterações do usuário.

## Escrever o estado atual

- Substituir diretamente a instrução ou implementação pelo comportamento vigente. O conteúdo distribuído deve ensinar apenas como o produto funciona.
- Não adicionar datas de alteração, cronologia, changelog, números de tarefas, relatórios de construção, comparações de versões ou cópias paralelas. Registrar a versão em `plugin.json`.
- Preservar dados de negócio necessários, como data real de publicação, timestamps de mídia, revisões de fonte e copyright/licenças. Eles não são histórico de implementação.
- Remover arquivos e referências sem uso. Renomear componentes pelo propósito atual; não manter aliases ou adaptadores de compatibilidade sem requisito do produto.

## Criar uma skill útil

1. Reutilizar uma skill existente quando atender ao mesmo resultado. Criar outra somente se houver responsabilidade distinta.
2. Usar pasta e frontmatter `name` coincidentes, em kebab-case, e `description` com resultado e gatilhos concretos.
3. A `description` é carregada em toda sessão: no máximo 60 palavras (o validador confere). As regras gerais ficam só na skill `diazverso`; não repeti-las em cada skill.
4. Manter o corpo curto: entrada, ação, saída e limites. Separar detalhe condicional em referências indicadas por quando consultá-las.
5. Scripts devem executar uma função necessária, sem instalação, publicação, acesso ou sucesso presumidos. Preservar direitos e consentimento para serviços externos.
6. Manter uma fonte por decisão e registrar dependências por caminhos reais. Pôr a nova skill na tabela "Qual skill abrir" da skill `diazverso`.
7. Executar validação proporcional em ambiente isolado; entregar somente recursos operacionais e ferramentas de manutenção necessárias, sem fixtures, renders de demonstração ou relatórios de execução.
8. Atualizar a versão em `plugin.json` e no manifesto Claude. Regenerar referências afetadas e validar antes de criar o commit.
9. Para uma atualização concluída do plugin, criar um commit só com os arquivos da tarefa e enviar à `main` da origem autorizada (`git push origin main`). Conferir o commit remoto. Se a origem avançou, reconciliar sem force-push. Pedidos de auditoria, proposta ou alteração local seguem o escopo solicitado.
10. Recarregar no cliente em uso após o push e verificar a versão instalada e habilitada. Codex: `codex plugin add diazverso@diazverso` e `codex plugin list --marketplace diazverso`. Claude Code: atualizar o marketplace diazverso, atualizar `diazverso@diazverso` e verificar o inventário; a sessão em execução pode pedir recarga ou reinício. Em workspace remoto, confirme a versão nesse workspace separadamente. Se algum destino falhar, informe qual e a causa.

Com a fonte local disponível, `scripts/build_kit_reference.py` regenera `skills/diazverso-motion/references/catalogo-kit.md` a partir do catálogo do Content Lab (quando o kit mudar); `scripts/build_skill_graph.py` regenera `skills/GRAFO.md` após mudar skills, tabela de entrada ou referências; `scripts/validate_plugin.py` valida o pacote (incluindo o grafo atualizado) e `scripts/build_plugin.py` o constrói. Esses utilitários ficam na raiz do repositório. Respeitar as instruções do host e do criador acima desta política.

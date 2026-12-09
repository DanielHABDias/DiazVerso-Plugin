---
name: diazverso-criacao-video
description: "Use para iniciar, coordenar ou retomar uma produção Diazverso entre ideia, roteiro, artes, edição, QA e kit de publicação manual."
---

# Coordenação de produção

Com o Content Lab conectado, a produção corre por `../diazverso-contentlab/SKILL.md`, que combina o fluxo com o criador e opera o app. Esta skill vale sem ele e para retomada, kit e métricas.

## Iniciar ou retomar

1. Aplicar o protocolo de contexto e selecionar a próxima entrega observável. Não carregar todo o pipeline.
2. Localizar produção e fontes atuais antes de criar algo: linha em Produções, Doc e artefatos vinculados. IDs TF_#### identificam ideias; `VD_####` longos e `SH_####` Shorts, numa sequência única (o número nunca se repete). Usar o `productionId` do projeto no Content Lab (`project_get`) e o mesmo ID na planilha, no Drive e nas thumbnails (`TH_0001_A`/`TH_0001_B` no longo, `TH_0001` no Short).
3. Pedir apenas a decisão editorial ausente que impeça avançar. Reutilizar respostas, revisões e links ainda válidos.
4. Conferir ferramentas e permissões necessárias. `scripts/capability_fallback.py` classifica limitações sem inventar integração, render ou persistência.
5. Executar a skill da etapa. Corrigir falhas antes de considerar a entrega concluída e avançar nas ações autorizadas.

## Escolher a etapa

| Resultado | Skill responsável |
| --- | --- |
| Pesquisa e tese | diazverso-pesquisa |
| Títulos e promessa visual | diazverso-titulos |
| Doc nativo formatado | diazverso-roteiro |
| Revisões (embalagem, fatos, estrutura, voz) e aprovação do roteiro | diazverso-revisao |
| Arte e mascote | diazverso-thumbnail e diazverso-nox |
| Montagem do vídeo em motion (beats, kit, Nox, som) | diazverso-motion |
| Decupagem em beats e QA do render | diazverso-decupagem |
| Vertical e legendas | diazverso-shorts |
| Arquivos e registros Google | diazverso-drive-setup |

Acionar apenas a responsável pela próxima ação. `../diazverso-core/SKILL.md` fornece identidade quando houver decisão criativa.

## Retomada verificável

`scripts/resume.py` oferece `checkpoint(source)` e `recover(saved, latest)`. O estado contém `production_id`, revisão inteira monotônica, `next_task`, `completed` em ordem e `source_ref`. Etapas são nomes semânticos como `facts`, `script-approval` e `visual`.

Persistir o checkpoint com hash em armazenamento autorizado. Ao retomar, reler as fontes reais e acrescentar `fresh_read=true` somente depois dessa conferência. Divergência de produção, fonte, revisão ou histórico bloqueia continuidade até reconciliação. A revisão atual prevalece; não recriar itens nem repetir etapas concluídas.

O esquema `../../schemas/estado-producao-v1.schema.json` descreve o intercâmbio de informações da produção. Sheets/Docs e arquivos vinculados são a fonte de verdade; o checkpoint ajuda a retomada, sem criar banco paralelo ou guardar credenciais.

## Kit para publicação manual

Entradas: roteiro aprovado, título escolhido, thumbnail e vídeo finais conferidos, fontes, QA, decisão real do criador e afiliados pertinentes.

A descrição segue sempre a [estrutura do canal](references/descricao.md): completa no vídeo longo e curta no Short. Usar `scripts/build_publication_kit.py <entrada.json>` para montá-la a partir dos campos (vídeo longo: abertura, resumo, capítulos, vídeos relacionados, afiliados, obras, fontes oficiais, trilha e hashtags; Short, com ID `SH_`: título A, explicação, chamada para o canal e hashtags) e compor título, [tags](references/descricao.md#tags) e comentário. Capítulos só com os tempos conferidos no render. O gerador valida os dados recebidos; não autentica arquivos ou aprovações.

Para afiliados, `../diazverso-drive-setup/scripts/affiliate_selection.py` seleciona apenas registros ATIVO pertinentes, com destino e condições verificados nesta produção. O gerador acrescenta o aviso de afiliado do canal; se nenhum servir, a seção sai.

Antes de entregar como final, executar `scripts/approval_gate.py <revisao.json>`: nove gates — roteiro, fatos_fontes, titulo_thumbnail, direitos_midias, video_render, qa_visual, qa_audio, legendas, kit_textual — precisam de status e evidência, além de `creator_decision`. Um campo preenchido não prova aprovação. Pendências produzem kit parcial e próxima ação concreta.

Sem acesso ao Drive e à planilha, o kit ganha a seção **Registro manual**: arquivos para subir com a pasta de destino e as linhas prontas de Produções e Ideias ([modo manual](../diazverso-drive-setup/references/modo-manual.md)).

O criador publica e agenda pessoalmente no YouTube. Não executar nem ensinar envio, upload, agendamento ou postagem. Se ele informar que agendou, registrar via skill Drive: STATUS AGENDADO com a data futura (e o link, se ele tiver). Ao chegar a data, PUBLICADO com a URL e a data reais. O kit traz o `posting_mode` e lembra de pedir ao criador a data e o link do agendamento.

## Corrigir e acompanhar

Usar `../diazverso-decupagem/scripts/correction_loop.py` para tratar um achado por vez: alteração → novo render → revisão do mesmo achado → fechamento se passar. Preservar evidência de arquivos e hashes; não inferir aprovação.

Depois da publicação manual, `scripts/analyze_metrics.py` resume métricas agregadas reais com fonte, período e ID; não interpreta curva nem separa superfícies sozinho. Para diagnóstico, obter dados autorizados do próprio canal, com formato, duração, idade, período, impressões e superfície de tráfego (Página inicial, Sugeridos, Pesquisa, conforme disponível). Separar alcance/embalagem (impressões e CTR por superfície, quando aplicável) de consumo (retenção inicial, duração média, porcentagem vista, picos/quedas). Não misturar longos, Shorts ou métricas de outras plataformas.

Para o método completo de diagnóstico (ordem, amostra mínima, confiança e entradas do utilitário), abrir [performance](references/performance.md). Para cada achado, registrar **observação e amostra** → **hipóteses concorrentes** → **trecho/embalagem a conferir** → **um ajuste testável e sinal esperado**. Ex.: queda no início pode envolver promessa, origem do tráfego ou demora da primeira prova; consultar o trecho e contexto antes de atribuí-la à narração. Picos podem representar interesse ou dificuldade de compreensão; não inferir motivação pelo gráfico. Comparar idades, formatos e superfícies compatíveis, explicitar denominador pequeno ou dado ausente; sem dados, marcar hipótese, não diagnóstico. Não calcular métricas não suportadas pelo utilitário nem prometer resultado. Encaminhar problema textual para [revisão estrutural](../diazverso-revisao/references/estrutura.md); alteração editorial ou registro de ideia requer o gate apropriado.

Detalhes de organização: `../diazverso-drive-setup/references/estrutura.md`.

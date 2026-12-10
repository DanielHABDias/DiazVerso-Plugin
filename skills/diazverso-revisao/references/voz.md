# Diazverso — Revisão de voz e naturalidade (voice)

**Objetivo:** editar um roteiro para soar como uma fala natural do criador, preservando tese, evidências, referências da obra e personalidade. **Não imitar literalmente** outros criadores; FALL, Um Nerd e RunnyIA são referências de função, não vozes para copiar.

## Entradas

Roteiro `VD_####` ou `SH_####` identificado por versão, tese, contexto da cena e, quando houver, trechos de voz ou correções **aprovadas pelo criador**. Sem amostra autorizada, usar apenas diretrizes editoriais do Diazverso, **não inventar uma transcrição do Daniel**. Carregar `diazverso-core` somente quando houver dúvida; separar colunas `NARRAÇÃO` de `SOM DA CENA`, instruções visuais e kit não narrado.

## Método em seis passagens

Antes de começar, consultar obrigatoriamente a [voz e o humor do Daniel](../../diazverso-roteiro/references/escrita.md#voz-e-humor-do-daniel).

1. **Sentido antes do estilo:** identificar o que cada bloco realmente afirma e o papel dele na história. Não mudar fatos, conclusão, opinião, nível de certeza, nome de personagem nem promessa ao ajustar a voz. Quando detectar erro ou alegação sem fonte, sinalizar facts, sem “corrigir” por palpite.
2. **Fala natural editada:** preferir períodos de tamanho médio, frequentemente com orações conectadas por causa e consequência. A fala deve desenvolver o raciocínio, não virar sequência de slogans curtos, máximas “profundas” ou frases de trailer. Variar comprimento de períodos conforme a ideia; não impor contagem de palavras, conectivos ou pausas para igualar os beats. Manter os pontos de evidência e a direção visual fora da fala.
3. **Marcas de personalidade com medida:** conferir se os termos e cacoetes soam como o Daniel. Cortar empilhamento e repetição mecânica. Diminutivo ou aumentativo só fica se der para perceber o deboche na cena.
4. **Humor e distribuição:** leia só a narração do começo ao fim. Marque preparação, reação e alvo de cada piada ou farpa. Se o detalhe da cena ainda não apareceu, mude a piada de lugar; se ela só repete a anterior, interrompe a prova ou estraga um momento sério, corte. Se couber um respiro em trecho denso, experimente uma observação curta, sem inventar uma piada para preencher capítulo. Confira também as bordas entre blocos e a distância entre repetições.
5. **Cortar artificialidade:** identificar explicação escolar, linguagem de release publicitário, narração épica, repetição de “e é aí que tudo muda”, “no fim das contas”, “isso diz muito sobre”, perguntas retóricas sem função e reflexão genérica. Reescrever com detalhes da obra, não com enfeites.
6. **Ler em voz alta quando houver recurso humano/áudio real:** testar respiração, ênfase e inteligibilidade; **sem áudio disponível**, avaliar somente o texto, marcar `FLUIDEZ TEXTUAL AVALIADA` e não alegar ensaio ou análise vocal executada. Preservar pausas e picos seletivos de energia, sem aumentar dramatização em toda sentença. Quando houver amostra autorizada, comparar com correções aprovadas e aplicar a [direção de narração](../../diazverso-core/references/narracao.md). Avaliar naturalidade e clareza, nunca nota de detector de IA.

## Entrega

Para cada trecho problemático, mostrar `ANTES`, `DEPOIS` e `MOTIVO` de modo breve. Preservar a estrutura do arquivo, cabeçalhos e campos não narrados. Não reescrever o roteiro inteiro se ajustes pontuais bastarem. Relatar:
- Quais vícios de voz foram removidos, com exemplos.
- Onde a opinião foi preservada; que piadas ou marcas de fala ficaram, foram espaçadas ou saíram, com motivo. Se nenhum encaixe ficou bom, registre isso sem acrescentar humor por cota.
- Qualquer alteração que precise de nova revisão factual (facts), estrutural (structure) ou confirmação explícita do criador.
- Estado: `REVISÃO DE VOZ CONCLUÍDA`, `REVISAR COM CRIADOR` ou `BLOQUEADO`, com motivos.

## Gate

Uma revisão de voz só fica concluída quando o texto revisado preserva **fatos e hipóteses marcados**, mantém a promessa narrativa, soa conversado em PT-BR e não introduz persona artificial. Reabrir facts/structure se as modificações alterarem evidência, ritmo ou payoff. Não marcar `REVISÃO=APROVADO` em Sheets: voice aprova no máximo a **qualidade textual da voz**, não o roteiro inteiro; script-approval exige gate editorial/humano. Não escrever em Docs/Sheets sem conexão, autorização e leitura de retorno.

## Experiência pessoal

Não escrever primeira pessoa de experiência ("quando eu joguei", "na minha primeira leitura", "eu senti") sem confirmação do criador. Sem ela, usar formulação neutra, como "a obra mostra…".

## Vícios a barrar na revisão (regras do criador)

- **Fonte na fala:** nenhuma menção a sinopse, resenha, "segundo", "as fontes divergem", "até onde a HQ mostra" ou "eu li". A narração conta o fato direto; a prova fica em `script.sources` e nas notas de direção.
- **Texto de IA:** "não é X, é Y", frase-fecho que repete, aforismo solene, tríade por reflexo, pergunta retórica vazia (lista completa em [escrever o roteiro](../../diazverso-roteiro/references/escrita.md#texto-que-não-soa-como-ia)).
- **Palavra que o criador não usa:** regionalismo ou gíria que ele não fala ("pender pra", "pendeu") sai. Escrever do jeito que ele fala no dia a dia, em português comum.
- **Nome de filme na fala:** usar o nome pelo qual o criador o chama, e não a tradução oficial quando ele prefere outra. Para o filme dos Russo: "Vingadores Doomsday".
- **Brincadeira falada de propósito:** quando o criador pronuncia um nome errado de brincadeira (ex.: "Kevin Fight" para Kevin Feige), escrever como ele fala e pedir na direção um meme curto na tela (imagem de luta de karatê que pula e some), sem explicar a piada.
- **Logo do filme:** ao citar o filme, mostrar logo, banner ou trecho do trailer por um instante.

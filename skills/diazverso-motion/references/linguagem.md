# Linguagem de edição das referências

Medições feitas nos vídeos de referência com FFmpeg (trocas de imagem detectadas) e frames amostrados. São pontos de partida, não regra fixa por segundo.

| Referência | Intervalo médio entre trocas | Papel no Diazverso |
| --- | --- | --- |
| RunnyIA | 1,3 s | Explicação visual e motion: o padrão de ritmo do canal |
| FALL | 1,7 s | Tempo de reação: preparação → acontecimento → reação |
| Um Nerd | 3,4 s | Imagem da obra sustentada enquanto o argumento se completa |

Vídeos: [FALL](https://www.youtube.com/watch?v=Km8uHqIjNzA), [RunnyIA](https://www.youtube.com/watch?v=qfuCXMMeddc), [Um Nerd](https://www.youtube.com/watch?v=lVvEMBWguVs). Usar a função de cada um, sem copiar a identidade.

## O que aplicar de cada um

- **FALL (humor e reação):** preparação → acontecimento → reação → piada. Cortar quando a informação ou o timing pedem, sem interromper uma explicação. Bordões e gritos não viram fórmula.
- **RunnyIA (explicação visual):** composição legível que se revela junto da fala, câmera indo de um elemento a outro, volta a um mapa visual quando orienta. Destacar só as palavras decisivas; texto nunca some antes de ser lido.
- **Um Nerd (argumento por casos):** pergunta concreta → definição → exemplos → padrão → contraponto → síntese. Cada personagem é um caso que revela o princípio, não uma lista. Opinião do vídeo não vira fato sem checagem.

## Técnicas que o kit implementa

| Técnica (referência) | Cena ou efeito do kit |
| --- | --- |
| Palavras gigantes em cortes secos, com bordas vermelha e azul, e zoom contínuo (RunnyIA) | `titulo` |
| Frases "pensadas" em fonte arredondada sobre fundo de estrelas, como respiro (RunnyIA) | `frase` |
| Avatar âncora cuja expressão está nos olhos (RunnyIA) | Nox em poses (personagem do projeto no Content Lab) em `aparte`, `personagem`, `evidencia`, `lista`, `numero` e `cta` |
| Interface recriada como prova: painel, número, seta (RunnyIA) | `numero`, `ficha` |
| Lista como objeto: fichas em perspectiva às quais o vídeo volta (RunnyIA) | `lista` |
| Mangá e HQ com linhas de velocidade atrás (RunnyIA) | Fundo `espiral`, `pagina` com onomatopeia |
| Arte da obra sustentada com aproximação lenta (Um Nerd) | `evidencia` com `movimento` |
| Personagens frente a frente na comparação (Um Nerd) | `comparacao` |
| Título condensado sobre a cena escurecida e congelamento na piada (FALL) | `evidencia` com `legenda`, `titulo` |
| Personagem 3D e câmera voando pelo espaço (vídeos feitos com IA e Three.js) | `personagemDestaque` (personagem em PNG, sem 3D) e `paineis3d` (painéis da obra no espaço) |
| Textura constante: grão, linhas de scan, vinheta | Sempre ativa na composição |
| Som em eventos relevantes, pausa da música antes da virada quando útil | SFX por beat; ducking sob a voz |

## Aberturas observadas

- **RunnyIA:** "Imagina só…", uma situação dolorosa contada na segunda pessoa, seguida de prova e promessa.
- **FALL:** a premissa absurda, depois a reação e o CTA logo no início.
- **Um Nerd:** um teste direto ao espectador ("quem foi o segundo…?"), que vira a tese.

## Escolher por beat

- **Humor e reação:** corte rápido e Nox.
- **Ensino:** demonstração e progresso, com `formula` e `lista`.
- **Argumento:** a imagem da obra sustentada por 3–5 s com câmera lenta.

Combinar conforme a função. A cena muda quando a informação muda; sustentar quadro deliberadamente quando ajuda. Não manter plano por falta de material. Descobrir novas referências quando a demanda pedir e confirmar o trecho antes de atribuir técnica.

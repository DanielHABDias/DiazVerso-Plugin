# Pendências em aberto

Cada item sai desta lista quando for feito. Os que dependem de áudio, vídeo ou decisão do criador não podem ser fechados só com quadros renderizados.

## Precisa de vídeo ou áudio reais
- Render real em vídeo com narração montada: `falaFlutuante` e `lanterna.fala` seguindo a transcrição real, `ondaSonora`/`vozNarrador`, split text, moldura e espelhamento, `tela: "forte"` em trecho de filme.
- Escutar os sons novos (17 sintetizados e os cinco `-sintetico`) na mesma cena que os atuais e escolher o timbre.
- Medir o mix com escuta e LUFS reais (voz +4 dB, trilha −11 dB, ducking, ~−17 LUFS) e confirmar o mapeamento com `music.volume`/`music.duck` do Content Lab.
- `silhueta` com `pose` de um pacote importado diferente do Nox; prévias das cenas na aba Documentação do app.
- Cenas WebGL/3D não verificáveis no navegador embutido: conferir no navegador do criador.
- Custo do filtro da transição `pixel` num render de vídeo completo, e `pixel` em 9:16.

## Defeitos conhecidos nas cenas (conferidos em quadros)
- `hudGame` em 9:16: os ombros dos dois lutadores ainda encostam na borda por poucos pixels e o "VS" fica parcialmente atrás do Steve na entrada.
- `apresentacaoPersonagem` em atos: o título, agora à frente do herói, cobre queixo e boca; o "1941" encosta em "STEVE" em +4,2 s. O efeito de título atrás do herói foi perdido.
- Textura `papel` em tela cheia está ligada, mas quase imperceptível (diferença média de 1,6 níveis de cinza).
- `janelaLenta` (2 s) deixa um resíduo leve do contorno em +1,7 s; `transicaoLiquida` em 9:16 deixa resíduo amarelo nos cantos; `transicaoOnda` quase não mostra a água azul atrás da espuma.
- `titulo` com palavra de 7 letras em 9:16 (fundo `espiral`) sai cortado nos dois lados.
- `tela: "forte"` em 9:16 corta o rosto na borda direita sem `foco`.

## Thumbnail
- O preview ao vivo do editor (`thumbnail-preview-inputs.js`) monta os assets sem `alfa` e usa a regra antiga por extensão em `capaQuadrinho`; a imagem gerada no servidor usa a transparência real.
- A gravação de `renderedMediaId` ao gerar não tem teste automatizado; conferir ao gerar a primeira thumbnail num projeto editável.
- O filtro `grade` ainda não foi conferido gerando um PNG real num projeto editável.

## Cenas (decisão do criador)
- Cortar ou manter as cenas parecidas: `memoria` × `lupaEvidencia` × `evidencia` com `camera`; `montagemEncaixe`; `bifurcacao` × `divisaoResolvida`; `duplaVida` × `comparacao` × `vinculo`; `convergencia` × `cronologiaRamos`; `dossie` × `efeitoDomino`; `personagemClose` × `aparte` × `pensamentoVivo`; `enquadramentoAlternado` × `faixasSequenciais`.
- `lista`, `ficha` e `cta` seguem na faixa "ok-fraca" da auditoria: elevar ao nível de `numero`/`elencoCinema` ou remover.
- Aplicar 2.5D de primeiro plano nas cenas de `scenes.tsx` (além do parallax do fundo, já universal).

## Produção e integrações
- Base de referências: coletar de 5 a 6 controles por canal para os que ainda não têm índice relativo (Nerd All Stars, Quadrinhos na Sarjeta, Um Nerd, FALL, RunnyIA); hoje só 4 dos 52 vídeos têm.
- Contador único de ID no conector, na planilha (`sheets_batch.py`) e no app; testar o Drive em pasta isolada (nomes `TH_####`, pastas planas).
- Avaliar a biblioteca builtin de 54 sons (memes e jogos) um a um, e só importar o que tiver licença clara.
- Identificar o pacote "ClipDrop".
- Pilotos: raea/HyperFrames, SQLite com sincronização e rollback, Graphify (grafo técnico de código, opcional), posts para Comunidade, Instagram e Facebook (falta testar `post_generate` ponta a ponta com o app e confirmar 1:1 no Facebook).
- Etapa 7 (segundo canal): futura.

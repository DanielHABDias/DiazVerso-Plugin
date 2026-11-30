# Pendências em aberto (guardadas antes de apagar os README temporários)

Pendências que existiam só nos arquivos temporários do plano de evolução (novembro de 2026). Cada item sai desta lista quando for feito.

## Verificações com mídia real
- Escutar os sons novos (17 sintetizados e os cinco `-sintetico`) na mesma cena que os atuais e escolher o timbre.
- Medir o mix com escuta e LUFS reais (voz +4 dB, trilha −11 dB, ducking, ~−17 LUFS) e confirmar o mapeamento com `music.volume`/`music.duck` do Content Lab.
- Ver em prévia com mídia real: transições líquida e onda (`clip-path`), espiral, cenas de PNG (`personagemDestaque`, `apresentacaoPersonagem` em atos e em cartaz, `elencoCinema`, `capaQuadrinho`, `mesaPolaroid`) e a `falaFlutuante` sobre clipe real e `tela: "forte"` em trecho de filme.
- Aplicar 2.5D de primeiro plano nas cenas de `scenes.tsx` (além do parallax do fundo, já universal).

## Cenas
- Daniel decide o corte das cenas parecidas: `memoria` × `lupaEvidencia` × `evidencia` com `camera`; `montagemEncaixe`; `bifurcacao` × `divisaoResolvida`; `duplaVida` × `comparacao` × `vinculo`; `convergencia` × `cronologiaRamos`; `dossie` × `efeitoDomino`; `personagemClose` × `aparte` × `pensamentoVivo`; `enquadramentoAlternado` × `faixasSequenciais`. (`quadrosProfundidade`, `retornoImagem` e `fotogramasMudanca` já foram removidas.)

- Da referência SBJRUVkdHyA, ainda não implementados: `transicao: "pixel"`, cena `hudGame`, extra `inserto` (cartão sobre fundo desfocado, flashback, vídeo vertical), saída `mergulho` do título, `recorte` com `saida: "voar"`, `fundoTroca` no `elencoCinema`.
- Avaliar se `numero`, `formula`, `lista` e `cta` parecem infantis perto da referência (fonte arredondada, ✓, cartas).

## Produção e integrações
- Contador único de ID no conector, na planilha (`sheets_batch.py`) e no app; testar o Drive em pasta isolada (nomes `TH_####`, pastas planas).
- Avaliar a biblioteca builtin de 54 sons (memes e jogos) um a um, e só importar o que tiver licença clara.
- Identificar o pacote "ClipDrop".
- Pilotos: raea/HyperFrames, SQLite com sincronização e rollback, Graphify (grafo técnico de código, opcional), posts para Comunidade e Instagram.
- Etapa 7 (segundo canal): futura.

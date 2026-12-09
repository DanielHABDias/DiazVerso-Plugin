# Pendências em aberto (guardadas antes de apagar os README temporários)

Pendências que existiam só nos arquivos temporários do plano de evolução (novembro de 2026). Cada item sai desta lista quando for feito.

## Verificações com mídia real
- Escutar os sons novos (17 sintetizados e os cinco `-sintetico`) na mesma cena que os atuais e escolher o timbre.
- Medir o mix com escuta e LUFS reais (voz +4 dB, trilha −11 dB, ducking, ~−17 LUFS) e confirmar o mapeamento com `music.volume`/`music.duck` do Content Lab.
- Ver em prévia com mídia real: transições líquida e onda (`clip-path`), espiral, cenas de PNG (`personagemDestaque`, `apresentacaoPersonagem` em atos e em cartaz, `elencoCinema`, `capaQuadrinho`, `mesaPolaroid`) e a `falaFlutuante` sobre clipe real e `tela: "forte"` em trecho de filme.
- Aplicar 2.5D de primeiro plano nas cenas de `scenes.tsx` (além do parallax do fundo, já universal).

## Cenas
- Daniel decide o corte das cenas parecidas: `memoria` × `lupaEvidencia` × `evidencia` com `camera`; `montagemEncaixe`; `bifurcacao` × `divisaoResolvida`; `duplaVida` × `comparacao` × `vinculo`; `convergencia` × `cronologiaRamos`; `dossie` × `efeitoDomino`; `personagemClose` × `aparte` × `pensamentoVivo`; `enquadramentoAlternado` × `faixasSequenciais`. (`quadrosProfundidade`, `retornoImagem` e `fotogramasMudanca` já foram removidas.)

- Ainda não implementado da referência SBJRUVkdHyA: `transicao: "pixel"` (degraus de pixel entre beats).
- `lista`, `ficha` e `cta` seguem na faixa "ok-fraca" da auditoria: elevar ao nível de `numero`/`elencoCinema` ou remover.
- Conferir variações de câmera/enquadramento nas cenas do palco editorial e de personagem.

## Verificações abertas (render e mídia real)
- Render real em vídeo com narração montada: `falaFlutuante`, capas, cartaz, `ondaSonora`/`vozNarrador` (áudio real), split text com transcrição real, moldura e espelhamento.
- Quadros do `hudGame` e do `confronto` com rastro; textura `papel` em tela cheia; 9:16 de todas as cenas alteradas.
- Cenas de luz e sombra (1.36.1): conferidas só em quadros de render com as imagens de demonstração (SVG chapado) e o PNG do personagem; falta ver com trecho real de desenho e de filme, com `fala` seguindo a transcrição real na `lanterna`, a `silhueta` com `pose` de um pacote importado e as prévias na aba Documentação do app.
- `duracaoTransicao` e a janela de 1,3 s: conferidas em quadros em sequência (janela de 1,3 s e de 2 s, 16:9 e 9:16); `fluida`, `empurrar` e `glitch` com duração alterada só nos testes, sem render.
- Cenas WebGL/3D não verificáveis no navegador embutido: conferir no navegador do criador.

## Produção e integrações
- Thumbnail C (caixinhas de HQ): o Content Lab ainda não monta as caixinhas nem faz realce cinematográfico (curvas, color grading, nitidez) em thumbnail; hoje a arte é feita fora do app e importada.
- Base de referências (`base-referencias-diazverso.json`): só 4 dos 52 vídeos têm índice relativo e mediana de controle; `ageDays`, `relativeIndex` e `baselineMedian` são texto, não número; `tags` e `controlRefs` são JSON dentro de texto; 10 vídeos de três canais (RunnyIA, Um Nerd, FALL) não têm `status`, `angle` nem controles. Normalizar e completar os controles antes de usar a base para estatística.
- Contador único de ID no conector, na planilha (`sheets_batch.py`) e no app; testar o Drive em pasta isolada (nomes `TH_####`, pastas planas).
- Avaliar a biblioteca builtin de 54 sons (memes e jogos) um a um, e só importar o que tiver licença clara.
- Identificar o pacote "ClipDrop".
- Pilotos: raea/HyperFrames, SQLite com sincronização e rollback, Graphify (grafo técnico de código, opcional), posts para Comunidade, Instagram e Facebook (feito na 1.35.0; falta testar `post_generate` ponta a ponta com o app e confirmar 1:1 no Facebook).
- Etapa 7 (segundo canal): futura.

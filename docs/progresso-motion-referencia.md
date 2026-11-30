# Progresso: motion no nível da referência SBJRUVkdHyA

Base: `docs/analise-referencia-SBJRUVkdHyA.md`. Atualizar após cada entrega.

## Feito (ContentLab, commit dd00877, sem push)
- `falaFlutuante` (extra + prop `fala` da `evidencia`), fonte Inter Black via @fontsource (src/motion/kit/cinema.tsx)
- `camera` na `evidencia` (zoomRosto/fecharRosto, marca, faixas); `detalheContexto` removida (variante `evidencia:detalhe`)
- Campo de beat `faixas` (cinema/ornamento); fundos `gradiente` e `grade-neon`
- `apresentacaoPersonagem` modo `cartaz` (src/motion/kit/cartaz.tsx); props legadas de ato único removidas
- Novas cenas `capaQuadrinho` e `mesaPolaroid` (src/motion/kit/capas.tsx)
- `titulo` com `modo: empilhar` (ex-tituloMutante) e `entrada: queda`
- Removidas: detalheContexto, tituloMutante, palavraRecortada, elencoProfundo, gradeCrescente
- elencoCinema: texto da frente mantido no quadro (rótulo ZOOM)
- Catálogo: todas as cenas com `previa`; `variantes` aparecem como `cena:variante` na Documentação
- npm run check: 476 testes ok; prévias conferidas no navegador (cartaz, evidencia, capaQuadrinho, mesaPolaroid, elencoCinema 13 s)

## Em andamento
- (nada)

## Feito (Plugin 1.31.0)
- catalogo-kit.md regenerado (54 cenas, 10 fundos), GRAFO.md, validate VALID
- SKILL motion: seção "Nível de edição", falaFlutuante, faixas, fundos novos; cenas-narrativas e montagens-2d sem cenas removidas

## Próximos / pendentes
- `transicao: "pixel"`, cena `hudGame`, extra `inserto`, saída `mergulho` do título, `recorte` com `saida: voar`, `fundoTroca` no elencoCinema
- Revisão visual do Daniel para decidir outras cenas "bregas" (candidatas: numero, formula, lista, cta)

## Commits
- ContentLab: dd00877
- Plugin: ver git log (commit desta entrega)

#!/usr/bin/env python3
"""Gera skills/diazverso-motion/references/catalogo-kit.md a partir do kit de motion do Content Lab.

Fontes, somente leitura:
- src/motion/kit/catalog.json: cenas (uso, props, exemplo, som, previa), fundos, sfx, regras, humores, extras;
- src/server/brand-docs.js: SFX_USE (uso de cada som), SFX_ORIGIN, SFX_CREATOR (origem), CAPTION_RULES, colors.

Por padrão a pasta src do Content Lab é ../ContentLab/src ao lado deste repositório
(ou a variável CONTENTLAB_SRC). Uso:
  python3 scripts/build_kit_reference.py [--catalog CAMINHO] [--brand-docs CAMINHO] [--out CAMINHO]
Falha se uma cena listada na seção de grupos não existir no catálogo, ou se uma cena do catálogo ficar sem grupo.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENTLAB_SRC = Path(os.environ.get('CONTENTLAB_SRC', ROOT.parent / 'ContentLab' / 'src'))
DEFAULT_CATALOG = CONTENTLAB_SRC / 'motion/kit/catalog.json'
DEFAULT_BRAND_DOCS = CONTENTLAB_SRC / 'server/brand-docs.js'
DEFAULT_OUT = ROOT / 'skills/diazverso-motion/references/catalogo-kit.md'

# Rótulos de origem: os mesmos de brand-docs.js (sfx).
ORIGEM_CC0 = 'CC0 (Freesound)'
ORIGEM_CRIADOR = 'Pixabay / acervo do criador'
ORIGEM_PROCEDURAL = 'Original (procedural)'

# Cenas por função. Cada cena do catálogo deve aparecer aqui uma única vez.
GRUPOS = [
    ('Gancho e título', 'Palavras gigantes (corte, empilhar; entradas queda, escrito, abrir, pular; saída mergulho) e viradas de tese.', [
        'titulo']),
    ('Evidência da obra', 'Cena da obra (`media:<id>`) como base visual; a fala decide o recorte e o tempo.', [
        'evidencia', 'paginaDeitada', 'lupaEvidencia', 'anotacaoCena', 'capaQuadrinho', 'mesaPolaroid', 'mesaQuadrinhos', 'inserto']),
    ('Personagem (PNG livre e personagem do projeto)', 'Personagem do projeto (`character_import`) em poses, ou PNG livre de personagem citado. Sem o pacote importado, não use as cenas de personagem nem `aparte`.', [
        'personagem', 'aparte', 'personagemClose', 'pensamentoVivo', 'personagemPrimeiroPlano',
        'personagemReacao', 'personagemAlternado', 'personagemDestaque',
        'elencoCinema', 'apresentacaoPersonagem', 'confronto', 'vozNarrador', 'cta']),
    ('Conceitos narrativos', 'Relações, causas, hipóteses e percursos sobre a obra. Orientação editorial de quando usar: [cenas narrativas](cenas-narrativas.md).', [
        'dossie', 'cronologiaRamos', 'revelacaoCamadas', 'contradicao', 'efeitoDomino', 'constelacao',
        'bifurcacao', 'limiar', 'balancaCusto', 'ecoVisual', 'pecaAusente', 'convergencia',
        'vinculo', 'memoria', 'duplaVida', 'trilhaViva']),
    ('Montagens 2D', 'Recortes, faixas, enquadramentos, páginas e fichas sobre imagens planas. Orientação: [montagens e transições 2D](montagens-2d.md).', [
        'pagina', 'comparacao', 'ficha', 'formula', 'lista', 'montagemEncaixe', 'enquadramentoAlternado',
        'faixasSequenciais', 'divisaoResolvida', 'legendaVirada', 'telafinal']),
    ('Profundidade 3D', 'Câmera virtual sobre painéis e quadros. Exige WebGL no render; é destaque (no máximo 1 a cada ~30 s).', [
        'paineis3d', 'carrossel3d', 'tunelQuadros', 'palavraProfunda']),
    ('Motion design', 'Número neon, frase, símbolos, ranking, abertura de capítulo e confronto de jogo de luta sobre fundos do kit.', [
        'frase', 'numero', 'cuboRevelacao', 'hudGame', 'ranking', 'capitulo']),
    ('Luz e sombra', 'Contraste preto × luz: o preto fica em volta da mídia da obra e a luz revela, sem escurecer nem tingir a obra. Vinheta mais suave em desenho. Orientação: [cenas narrativas](cenas-narrativas.md#luz-e-sombra).', [
        'lanterna', 'revelacao', 'silhueta', 'persianas']),
    ('Transições entre mídias', 'Passagem orgânica de uma mídia para outra. Não encadear duas transições orgânicas seguidas.', [
        'transicaoLiquida', 'transicaoOnda']),
]

# Quando usar cada fundo (editorial). Os nomes vêm do catálogo; a descrição é conferida contra ele.
FUNDOS_USO = {
    'estrelas': 'Fundo padrão de `titulo`; também uma das opções de `frase`, sem disputar a palavra gigante.',
    'espiral': 'Padrão de `personagem`: giro hipnótico nas cores de destaque, para reação, humor e opinião.',
    'meio-tom': 'Pontilhado de HQ em grade regular; alterna com `halftone` e `estrelas` para não repetir a mesma base.',
    'gradiente': 'Degradê vertical de cinema (vermelho → preto por padrão; `tom` muda a cor do alto): abertura em cartaz, títulos de capítulo e letras em queda.',
    'grade-neon': 'Piso em perspectiva com linhas neon (estilo Tron; `tom` muda a cor): título de capítulo ou tema de jogo/tecnologia, com moderação.',
    'solido': 'Cor sólida; `tom` escolhe a cor (preto por padrão em `frase`). Em `titulo`, `tom` branco deixa as letras vermelhas.',
    'papel': 'Papel amassado de facetas, para quando o suporte de papel faz parte do assunto. Não é a base estética do canal.',
    'papel-dobras': 'Papel com vincos mais realistas; mesma regra de `papel`, quando o vinco serve à ideia.',
    'halftone': 'Pontilhado quente em tom de papel (antigo nome "papel" do canal) e padrão de `evidencia`; base estética preferida.',
    'quadrinhos': 'Colagem grande de painéis de HQ, sem emendas, desfocada e com vinheta; ambienta sem roubar a atenção.',
}

# Campos de beat (contrato contentlab-motion-v1, src/core/contracts.js), resumidos para o canal.
BEAT_PRESETS_CAIXINHA = 'inscricao, inscricaoClara, instagram, like, sininho, comenta, produto, curso, opiniao, spoiler, fonte, livre'
BEAT_CANTOS = 'superior-esquerdo, superior-direito, inferior-esquerdo, inferior-direito'

NOTAS = {
    'apresentacaoPersonagem': 'Entrada atual do catálogo do Content Lab. O catálogo é a referência final: esta cena está sendo reescrita em outra sessão, então confira `motion_kit` antes de usar.',
}


def ler_brand_docs(path: Path) -> dict:
    text = path.read_text('utf-8')

    def bloco(nome: str) -> str:
        m = re.search(r'const ' + nome + r' = new Set\(\[(.*?)\]\)', text, re.S)
        if not m:
            raise SystemExit(f'{path}: conjunto {nome} não encontrado')
        return m.group(1)

    m = re.search(r'const SFX_USE = \{(.*?)\n\};', text, re.S)
    if not m:
        raise SystemExit(f'{path}: objeto SFX_USE não encontrado')
    uso = {}
    for entrada in re.finditer(r"(?m)^\s*(?:'([^']+)'|(\w+))\s*:\s*'([^']*)',?\s*$", m.group(1)):
        uso[entrada.group(1) or entrada.group(2)] = entrada.group(3)
    origem_cc0 = set(re.findall(r"'([^']+)'", bloco('SFX_ORIGIN')))
    origem_criador = set(re.findall(r"'([^']+)'", bloco('SFX_CREATOR')))
    captions = re.search(r'CAPTION_RULES = \[(.*?)\];', text, re.S)
    colors = re.search(r'colors:\s*\[(.*?)\]', text, re.S)
    return {
        'uso': uso,
        'cc0': origem_cc0,
        'criador': origem_criador,
        'captions': re.findall(r"'([^']+)'", captions.group(1)) if captions else [],
        'colors': re.findall(r"'([^']+)'", colors.group(1)) if colors else [],
    }


def origem(nome: str, brand: dict) -> str:
    if nome in brand['cc0']:
        return ORIGEM_CC0
    if nome in brand['criador']:
        return ORIGEM_CRIADOR
    return ORIGEM_PROCEDURAL


def som_da_cena(cena: dict, sfx_nomes: list[str]) -> str:
    som = cena.get('som')
    if som is None:
        return '—'
    if isinstance(som, str):
        texto = som
        for nome in sorted(sfx_nomes, key=len, reverse=True):
            texto = re.sub(r'(?<![\w`-])' + re.escape(nome) + r'(?![\w-])', f'`{nome}`', texto)
        return texto
    nomes = []
    for evento in som.get('eventos', []):
        if evento['name'] not in nomes:
            nomes.append(evento['name'])
    return ', '.join(f'`{n}`' for n in nomes) + ' (eventos do exemplo; recalcular com narrativeEvents)'


def linha_cena(nome: str, cena: dict, sfx_nomes: list[str]) -> str:
    props = ', '.join(f'`{p}`' for p in (cena.get('props') or {})) or '—'
    uso = cena['uso'].strip().rstrip('.')
    linha = f'- **`{nome}`**. Quando: {uso}. Props: {props}. Som: {som_da_cena(cena, sfx_nomes)}.'
    if nome in NOTAS:
        linha += f' *{NOTAS[nome]}*'
    return linha


def gerar(catalog_path: Path, brand_path: Path) -> str:
    kit = json.loads(catalog_path.read_text('utf-8'))
    brand = ler_brand_docs(brand_path)
    cenas = kit['cenas']
    sfx = kit['sfx']
    fundos = kit['fundos']

    # Conferências de consistência entre catálogo e documento.
    agrupadas = [n for _, _, nomes in GRUPOS for n in nomes]
    desconhecidas = sorted(set(agrupadas) - set(cenas))
    if desconhecidas:
        raise SystemExit('Cenas em GRUPOS que não existem no catálogo: ' + ', '.join(desconhecidas))
    repetidas = sorted({n for n in agrupadas if agrupadas.count(n) > 1})
    if repetidas:
        raise SystemExit('Cenas repetidas em GRUPOS: ' + ', '.join(repetidas))
    sem_grupo = [n for n in cenas if n not in agrupadas]
    if sem_grupo:
        raise SystemExit('Cenas do catálogo sem grupo em GRUPOS: ' + ', '.join(sem_grupo))
    fundos_sem_uso = [f for f in fundos if f not in FUNDOS_USO]
    if fundos_sem_uso:
        raise SystemExit('Fundos sem texto de uso: ' + ', '.join(fundos_sem_uso))
    sfx_sem_uso = [s for s in sfx if s not in brand['uso']]
    if sfx_sem_uso:
        raise SystemExit('Sons sem SFX_USE em brand-docs.js: ' + ', '.join(sfx_sem_uso))

    out = []
    out.append('<!-- GERADO por scripts/build_kit_reference.py a partir de ContentLab/src/motion/kit/catalog.json '
               'e ContentLab/src/server/brand-docs.js. Não editar à mão.')
    out.append('     Regenerar na raiz do plugin: python3 scripts/build_kit_reference.py -->')
    out.append('')
    out.append('# Catálogo do kit de motion (Content Lab)')
    out.append('')
    out.append('Lista completa de cenas, fundos e sons do kit de motion que o Content Lab entrega ao Diazverso. '
               'A fonte da verdade é o próprio kit: `motion_kit` (catálogo e regras) e `kit_docs` (prévias). '
               'Quando este arquivo e o catálogo divergirem, vale o catálogo. '
               f'Contagem: {len(cenas)} cenas, {len(fundos)} fundos, {len(sfx)} sons. '
               'Orientação editorial de quando usar cada cena está em [cenas narrativas](cenas-narrativas.md) e [montagens e transições 2D](montagens-2d.md).')
    out.append('')
    out.append('## Cenas')
    out.append('')
    out.append('Cada linha traz o uso do catálogo, as props principais (nomes; os tipos e exemplos estão em `motion_kit`) '
               'e o som sugerido. Sons marcados como eventos vêm do exemplo de 4 s a 30 fps: recalcular com `narrativeEvents` '
               'conforme duração, props e fps reais, e gravar a saída em `sfx` do beat.')
    out.append('')
    for titulo, intro, nomes in GRUPOS:
        out.append(f'### {titulo} ({len(nomes)})')
        out.append('')
        out.append(intro)
        out.append('')
        for nome in nomes:
            out.append(linha_cena(nome, cenas[nome], sfx))
        out.append('')

    out.append('## Fundos')
    out.append('')
    out.append('Escolha o fundo entre as opções aceitas pela cena (`motion_kit`). Os nomes e a ordem vêm do catálogo.')
    out.append('')
    for fundo in fundos:
        out.append(f'- **`{fundo}`**. Quando usar: {FUNDOS_USO[fundo]}')
    out.append('')
    out.append('Paleta de tons (`tom` e `cores`): ' + ', '.join(f'`{c}`' for c in brand['colors']) + '. '
               '`cores` aceita também `#RRGGBB`.')
    out.append('')

    out.append('## Sons')
    out.append('')
    out.append('Nomes válidos em `beat.sfx[].name`. Origem como registrada em brand-docs.js: CC0 (Freesound), '
               'Pixabay / acervo do criador, ou original procedural (síntese própria, sem amostra de terceiros). '
               'Conferir a licença por arquivo no registro do Content Lab antes de publicar.')
    out.append('')
    for nome in sfx:
        out.append(f'- **`{nome}`**. Quando: {brand["uso"][nome]}. Origem: {origem(nome, brand)}.')
    out.append('')

    out.append('## Beat')
    out.append('')
    out.append('Campos de cada beat (contrato `contentlab-motion-v1`). Os beats ficam em ordem e contíguos: '
               'o `at` do próximo é o `at` mais o `duration` do anterior.')
    out.append('')
    out.append('- **`scene`**: um nome da seção Cenas. **`at`** e **`duration`** em segundos; **`props`** conforme a cena.')
    out.append('- **`sfx`**: até 16 itens `{ name, at, volume }`; `name` da seção Sons, `at` em segundos relativos ao beat (de -2 a 120), `volume` de 0 a 1 (padrão 0,5). Um som por evento; no máximo dois em camada.')
    trans = kit.get('transicoes', {})
    out.append('- **`transicao`** (como o beat entra): ' + '; '.join(f'`{nome}`: {t["uso"]}' for nome, t in trans.get('tipos', {}).items()) + '. **`direcao`** (no `empurrar`): ' + trans.get('tipos', {}).get('empurrar', {}).get('props', {}).get('direcao', '') + '. **`janela`** (na `janela`): ' + trans.get('tipos', {}).get('janela', {}).get('props', {}).get('janela', '') + (f'. **`{trans["duracao"]["campo"]}`** ({str(trans["duracao"]["min"]).replace(".", ",")}–{str(trans["duracao"]["max"]).replace(".", ",")} s): ' + trans['duracao']['uso'] if trans.get('duracao') else '') + '. Regra: ' + trans.get('regra', '') + '. Prévias na Documentação: ' + ', '.join(f'`transicao:{v}`' for t in trans.get('tipos', {}).values() for v in t.get('variantes', {})) + '. Guia: [transições e movimento](transicoes-e-movimento.md).')
    out.append('- **`flash`** (padrão `true`): clarão que acompanha a troca seca; o canal o usa junto de `transicao: corte`.')
    out.append('- **`legenda`** (opcional): ' + ' '.join(brand['captions']) + ' Nos demais beats, `legenda: false`.')
    out.append(f'- **`extras`** (até 6, por cima da cena; tempos relativos ao beat): `tipo: "caixinha"` com `preset` ({BEAT_PRESETS_CAIXINHA}), `texto`, `canto` ({BEAT_CANTOS}), `at`, `duracao`; ou `tipo: "recorte"` com `midia: "media:<id>"` (PNG transparente), `lado`, `tamanho`, `at`, `duracao`, `giro`; ou `tipo: "falaFlutuante"` com ' + ', '.join(f'`{k}`' for k in kit['extras'].get('falaFlutuante', {}).get('props', {})) + f' ({kit["extras"].get("falaFlutuante", {}).get("regra", "")}); ou `tipo: "ondaSonora"` com ' + ', '.join(f'`{k}`' for k in kit['extras'].get('ondaSonora', {}).get('props', {})) + f' ({kit["extras"].get("ondaSonora", {}).get("regra", "")}). Caixinha: {kit["extras"].get("caixinha", {}).get("regra", "")}. Recorte: `saida` {kit["extras"].get("recorte", {}).get("props", {}).get("saida", "")}. Extras com variantes aparecem na Documentação como ' + ', '.join(f'`{t}:{v}`' for t, e in kit['extras'].items() if isinstance(e, dict) for v in e.get('variantes', {})) + '.')
    out.append('- **`obra`** (opcional): `filme`, `desenho`, `serie`, `jogo`, `hq` ou `outro`; filme, desenho e série saem espelhados em qualquer cena e com TV forte na evidência. **`espelhar`** (opcional) força ou desliga o espelhamento. **`moldura`** (opcional): `{ obra, subtitulo, estilo: hq|cinema|cantos, marca }`, `true` ou `false`; ligada por padrão na cena crua da obra (evidencia cheia sem câmera, fala ou reação).')
    out.append('- **`textura`** (campo do plano, não do beat): `filme` (padrão), `papel` ou `nenhuma`; ver regras abaixo.')
    out.append('- **`faixas`** (opcional): `cinema` (letterbox preto que entra em 0,25 s) ou `ornamento` (faixas finas decoradas, trechos de filme) durante o beat inteiro.')
    out.append('- **`variantes`** (campo de cena no catálogo): outros modos da mesma cena com exemplo próprio, mostrados na Documentação como `cena:variante`.')
    out.append(f'- **`tela`** na cena `evidencia`: {cenas["evidencia"]["props"]["tela"]}.')
    out.append('- **`previa`** (campo de cena no catálogo, `previa.segundos`): duração da prévia de referência. ' +
               ('Hoje: ' + ', '.join(f'`{n}` ({c["previa"]["segundos"]} s)' for n, c in cenas.items() if c.get('previa')) + '.'
                if any(c.get('previa') for c in cenas.values()) else 'Nenhuma cena tem prévia de referência.'))
    out.append('- **`humor`** (props de cenas com personagem): ' + ', '.join(f'`{h}`' for h in kit['humores']) + '. Escolhe a pose pelo tom; a expressão vem do PNG.')
    out.append('')
    out.append('Regras do kit (catálogo `regras`):')
    out.append('')
    for regra in kit['regras']:
        out.append(f'- {regra}')
    out.append('')
    return '\n'.join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--catalog', type=Path, default=DEFAULT_CATALOG, help='caminho do catalog.json do kit')
    parser.add_argument('--brand-docs', type=Path, default=DEFAULT_BRAND_DOCS, help='caminho do brand-docs.js')
    parser.add_argument('--out', type=Path, default=DEFAULT_OUT, help='arquivo Markdown de saída')
    args = parser.parse_args()
    for alvo in (args.catalog, args.brand_docs):
        if not alvo.is_file():
            print(f'Arquivo não encontrado: {alvo}', file=sys.stderr)
            return 1
    texto = gerar(args.catalog, args.brand_docs)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(texto, encoding='utf-8')
    kit = json.loads(args.catalog.read_text('utf-8'))
    print(json.dumps({'out': str(args.out), 'cenas': len(kit['cenas']), 'fundos': len(kit['fundos']),
                      'sons': len(kit['sfx'])}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

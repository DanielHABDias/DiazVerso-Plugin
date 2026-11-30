#!/usr/bin/env python3
"""Gera skills/GRAFO.md (intenção -> skill -> referências-chave) a partir das skills.

Fontes: tabela "Qual skill abrir" da skill de entrada, frontmatter (name, description)
de cada SKILL.md e links relativos de cada SKILL.md para arquivos da própria pasta.
Uso: python3 scripts/build_skill_graph.py [--check]
"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'
ENTRY = 'diazverso'
OUTPUT = SKILLS / 'GRAFO.md'
HEADER = '<!-- Gerado por scripts/build_skill_graph.py; não editar à mão. -->'


def frontmatter(text: str) -> dict[str, str]:
    block = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    meta = {}
    for line in (block[1].splitlines() if block else []):
        key, _, value = line.partition(':')
        if value:
            meta[key.strip()] = value.strip().strip('"')
    return meta


def local_refs(skill_dir: Path, text: str) -> list[str]:
    """Arquivos da própria skill citados no SKILL.md, na ordem, mais references/ não citadas."""
    found: list[str] = []
    targets = re.findall(r'\]\(([^)\s#]+)(?:#[^)]*)?\)', text) + re.findall(r'`([\w./-]+\.\w+)`', text)
    for target in targets:
        if re.match(r'^[a-z]+:', target):
            continue
        dest = (skill_dir / target).resolve()
        if dest.is_file() and dest.is_relative_to(skill_dir.resolve()) and dest.name != 'SKILL.md':
            rel = dest.relative_to(SKILLS).as_posix()
            if rel not in found:
                found.append(rel)
    for extra in sorted((skill_dir / 'references').glob('*.md')):
        rel = extra.relative_to(SKILLS).as_posix()
        if rel not in found:
            found.append(rel)
    return found


def load_skills() -> dict[str, dict]:
    skills = {}
    for path in sorted(SKILLS.glob('*/SKILL.md')):
        text = path.read_text('utf-8')
        meta = frontmatter(text)
        name = meta.get('name', path.parent.name)
        skills[name] = {'dir': path.parent, 'description': meta.get('description', ''),
                        'refs': local_refs(path.parent, text)}
    return skills


def routing_rows(skills: dict[str, dict]) -> list[tuple[str, list[str]]]:
    text = (SKILLS / ENTRY / 'SKILL.md').read_text('utf-8')
    section = text.split('## Qual skill abrir', 1)[-1]
    names = sorted(skills, key=len, reverse=True)
    rows = []
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) != 2 or cells[0] in {'Pedido', ''} or set(cells[0]) <= {'-', ' '}:
            continue
        hits = []
        for name in names:
            for m in re.finditer(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', cells[1]):
                hits.append((m.start(), name))
        rows.append((cells[0], [n for _, n in sorted(hits)]))
    return rows


def short(description: str, words: int = 14) -> str:
    first = re.split(r'(?<=[.:])\s', description)[0].removeprefix('Use para ').removeprefix('Use ')
    parts = first.rstrip('.').split()
    return ' '.join(parts[:words]) + ('…' if len(parts) > words else '')


def link(rel: str) -> str:
    label = Path(rel).stem if not rel.endswith('SKILL.md') else rel.split('/')[0]
    return f'[{label}]({rel})'


def render() -> str:
    skills = load_skills()
    rows = routing_rows(skills)
    routed = {n for _, ns in rows for n in ns}
    rows += [(short(s['description']), [n]) for n, s in skills.items() if n not in routed and n != ENTRY]
    out = [HEADER, '# Grafo de roteamento do Diazverso', '',
           'Ache a intenção, abra só a skill indicada e, dela, só a referência da próxima ação. '
           f'A regra e a ordem vêm da [entrada]({ENTRY}/SKILL.md); este índice não a substitui. '
           'Regerar: `scripts/build_skill_graph.py`.', '',
           '| Intenção | Skill | Referências-chave |', '| --- | --- | --- |']
    for intent, names in rows:
        skill_cells = ' ou '.join(link(f'{n}/SKILL.md') for n in names) or '—'
        refs = '; '.join(', '.join(link(r) for r in skills[n]['refs']) for n in names if skills[n]['refs']) or '—'
        out.append(f'| {intent} | {skill_cells} | {refs} |')
    return '\n'.join(out) + '\n'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--check', action='store_true', help='falha se skills/GRAFO.md estiver desatualizado')
    args = parser.parse_args()
    content = render()
    current = OUTPUT.read_text('utf-8') if OUTPUT.exists() else ''
    if args.check:
        if current != content:
            print('skills/GRAFO.md desatualizado: rode python3 scripts/build_skill_graph.py', file=sys.stderr)
            return 1
        print('GRAFO OK')
        return 0
    if current != content:
        OUTPUT.write_text(content, 'utf-8')
    print(f'skills/GRAFO.md: {content.count(chr(10)) - 6} linhas de intenção')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

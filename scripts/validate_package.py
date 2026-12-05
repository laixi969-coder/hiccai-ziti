#!/usr/bin/env python3
"""Validate the portable library (V0.6) using Python 3 standard library only."""
from pathlib import Path, PurePosixPath
import argparse
import collections
import hashlib
import json
import re
import sys
import zipfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def validate(root, archive=None, source=None):
    checks = []

    def check(ok, message):
        if not ok:
            raise ValueError(message)
        checks.append(message)

    root = root.resolve()
    m = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
    expected_v05 = [f'C{i:03d}' for i in range(1, 18) if i != 12]
    expected_v06 = [f'C{i:03d}' for i in range(18, 25)]
    expected = expected_v05 + expected_v06
    actual = [c['id'] for c in m['cases']]
    check(m['version'] == '0.6' and m['case_count'] == 23 and actual == expected,
          '23 unique cases (16 V0.5 preserved + 7 V0.6 added)')
    check(sorted(p.name for p in (root / 'cases').iterdir()) == expected,
          'Case directories match registry')

    expected_images = sorted(c['id'] for c in m['cases'] if c.get('image'))
    actual_images = sorted(p.stem for p in (root / 'assets').iterdir() if p.is_file())
    check(actual_images == expected_images and set(expected_v05).issubset(set(actual_images)),
          f'{len(actual_images)} images match registered image entries (all 16 V0.5 images preserved)')

    bodies = []
    source_text = source.read_text(encoding='utf-8') if source else None
    for c in m['cases']:
        for field in ['prompt', 'profile', 'audit']:
            p = (root / c[field]).resolve()
            check(root in p.parents and p.is_file(), f'{c["id"]} {field} exists')
        if c.get('image'):
            img_p = (root / c['image']).resolve()
            check(root in img_p.parents and img_p.is_file(), f'{c["id"]} image exists')
        else:
            check(c['id'] in expected_v06, f'{c["id"]} pending image allowed only for V0.6 authored cases')

        text = (root / c['prompt']).read_text(encoding='utf-8')
        body = text.split('<!-- EXCERPT START -->\n', 1)[1].split('\n<!-- EXCERPT END -->', 1)[0]
        a = json.loads((root / c['audit']).read_text(encoding='utf-8'))
        check(digest(body.encode()) == c['excerpt_sha256'] == a['excerpt_sha256']
              and len(body) == c['excerpt_characters'], f'{c["id"]} excerpt hash matches')
        cursor = 0
        previous_end = -1
        for i, seg in enumerate(a['segments']):
            sep = '' if i == 0 else seg['separator_before']
            check(body[cursor:cursor + len(sep)] == sep, f'{c["id"]} segment separator {i}')
            cursor += len(sep)
            n = seg['end'] - seg['start']
            s = body[cursor:cursor + n]
            check(seg['start'] >= previous_end and n > 0 and digest(s.encode()) == seg['sha256'],
                  f'{c["id"]} retained segment {i} intact and ordered')
            if source_text is not None and c['id'] in expected_v05:
                check(s == source_text[seg['start']:seg['end']], f'{c["id"]} source segment {i} verbatim')
            previous_end = seg['end']
            cursor += n
        check(cursor == len(body), f'{c["id"]} all excerpt characters accounted for')
        if source_text is not None and c['id'] in expected_v05:
            check(digest(source_text.encode()) == a['source_sha256'], f'{c["id"]} complete source hash matches')
        check(not re.search(r'2\s*版|3\s*[:：]\s*4|摄影|胶片|失焦|FRAGMENTS OF POETRY|MIDSUMMER CHAPTER|篆刻印章', body),
              f'{c["id"]} removed non-typography directives absent')
        bodies.append(body)
    check(len(set(bodies)) == 23, '23 distinct typography excerpts')

    styles = json.loads((root / 'references/styles.json').read_text(encoding='utf-8'))
    expected_styles = [
        'S001-A', 'S001-B', 'S001-C', 'S002', 'S003-A', 'S003-B',
        'S004', 'S005', 'S006', 'S007', 'S008',
        'S009-A', 'S009-B', 'S009-C', 'S010-A', 'S010-B', 'S011-A', 'S011-B',
    ]
    check(styles['version'] == '0.6' and styles['style_count'] == 18
          and [s['id'] for s in styles['styles']] == expected_styles,
          '18 style IDs preserved and extended')
    pairs = [(cid, s['id']) for s in styles['styles'] for cid in s['cases']]
    check(collections.Counter(cid for cid, _ in pairs) == collections.Counter(expected),
          'All 23 cases assigned exactly once in primary style index')
    check(dict(pairs) == {c['id']: c['style'] for c in m['cases']}, 'Style and case machine indices agree')

    human_case_table = (root / 'references/cases.md').read_text(encoding='utf-8')
    human_style_table = (root / 'references/styles.md').read_text(encoding='utf-8')
    case_rows = re.findall(r'^\| (C\d{3}) \|', human_case_table, re.M)
    style_rows = re.findall(r'^\| (S\d{3}(?:-[A-Z])?) \|', human_style_table, re.M)
    check(case_rows == expected and style_rows == expected_styles, 'Human indices agree with machine indices')

    for c in m['cases']:
        row = next(line for line in human_case_table.splitlines() if line.startswith('| ' + c['id'] + ' |'))
        image_ok = (c['image'] in row) if c.get('image') else ('待补齐' in row)
        check(f'| {c["style"]} |' in row and c['prompt'] in row and image_ok,
              f'{c["id"]} human case row agrees')
    for s in styles['styles']:
        row = next(line for line in human_style_table.splitlines() if line.startswith('| ' + s['id'] + ' |'))
        check(re.findall(r'\[(C\d{3})\]', row) == s['cases'], f'{s["id"]} human style row agrees')

    for p in root.rglob('*'):
        if '.git' in p.relative_to(root).parts:
            continue
        check(not p.is_symlink(), 'No symlink: ' + p.relative_to(root).as_posix())
        if not p.is_file() or p.suffix not in {'.md', '.json', '.py'}:
            continue
        text = p.read_text(encoding='utf-8')
        check(not (set(re.findall(r'\bC\d{3}\b', text)) - set(expected)),
              'Only active case IDs in ' + p.relative_to(root).as_posix())
        if p.suffix == '.md':
            for target in re.findall(r'\]\(([^)]+)\)', text):
                if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('#'):
                    continue
                target = target.split('#', 1)[0]
                path = (p.parent / target).resolve()
                check((root == path or root in path.parents) and path.exists(),
                      f'Local link resolves: {p.relative_to(root).as_posix()} -> {target}')

    provenance = json.loads((root / 'provenance.json').read_text(encoding='utf-8'))
    check(provenance['version'] == '0.6', 'Provenance version is 0.6')
    for name, h in provenance['v03_review_files_sha256'].items():
        check(digest((root / 'references' / name).read_bytes()) == h, f'V0.3 review preserved: {name}')
    for name, h in provenance['images'].items():
        check(digest((root / name).read_bytes()) == h, f'V0.4 image preserved: {name}')
    check(provenance['deduplication']['source_occurrences'] == 2
          and provenance['deduplication']['retained_occurrences'] == 1,
          'Duplicate source occurrence resolved to one registered case')

    result = {
        'version': '0.6',
        'status': 'passed',
        'case_count': len(expected),
        'image_count': len(actual_images),
        'pending_image_count': len(expected) - len(actual_images),
        'style_count': len(expected_styles),
        'checks_passed': len(checks),
        'source_verbatim_checked': source_text is not None,
        'image_generation_tested': False,
    }
    if archive:
        check(archive.stat().st_size < 20_000_000, 'ZIP strictly below 20 MB decimal')
        with zipfile.ZipFile(archive) as z:
            check(z.testzip() is None, 'ZIP CRC integrity passed')
            names = z.namelist()
            check(len(names) == len(set(names)), 'ZIP contains no duplicate member names')
            flat_layout = 'SKILL.md' in names
            prefix = '' if flat_layout else root.name + '/'
            expected_names = sorted(prefix + p.relative_to(root).as_posix()
                                    for p in root.rglob('*') if p.is_file())
            check(sorted(names) == expected_names, 'ZIP contains exactly release files')
            for name in names:
                check(not PurePosixPath(name).is_absolute() and '..' not in PurePosixPath(name).parts,
                      'ZIP member path safe: ' + name)
                rel = PurePosixPath(name) if flat_layout else PurePosixPath(name).relative_to(root.name)
                check(z.read(name) == (root / str(rel)).read_bytes(), 'ZIP bytes match: ' + name)
        result.update(zip_bytes=archive.stat().st_size, zip_sha256=digest(archive.read_bytes()),
                      zip_members=len(names), checks_passed=len(checks))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--zip', type=Path, dest='archive')
    parser.add_argument('--source', type=Path, help='Optional original user source for verbatim comparison')
    args = parser.parse_args()
    try:
        print(json.dumps(validate(args.root, args.archive, args.source), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, IndexError, OSError, zipfile.BadZipFile) as exc:
        print('Validation failed: ' + str(exc), file=sys.stderr)
        sys.exit(1)

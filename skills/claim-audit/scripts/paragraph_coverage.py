#!/usr/bin/env python3
"""Check a manuscript inventory independently of an existing claim audit."""
import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from claim_audit import digest, read_record, validate


def units(path):
    """One item per Markdown source line. Preserve code and table cells verbatim."""
    fenced = False
    for n, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if line.startswith('```'):
            fenced = not fenced
        elif line.strip() and (fenced or not re.fullmatch(r'---|>|\|[ :|\-]+\|', line)):
            yield n, line
    if fenced:
        raise ValueError('unclosed code fence')


def inventory(path):
    return {'sha256': digest(path), 'items': [
        {'id': f'P{i:04d}', 'line': n, 'text': text, 'expected': [], 'links': [],
         'reason': '', 'reviewed': False, 'decision': ''}
        for i, (n, text) in enumerate(units(path), 1)]}


def keyed(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError('empty inventory')
    out = {}
    for row in rows:
        key = row['id']
        if not isinstance(key, str) or not key.strip() or key in out:
            raise ValueError('missing or duplicate ID')
        out[key] = row
    return out


def check(path, ledger, audit=None):
    if ledger['sha256'] != digest(path):
        raise ValueError('inventory is stale')
    actual = dict(units(path))
    items = keyed(ledger['items'])
    expected, incomplete, pending = set(), [], []
    if len(items) != len(actual):
        raise ValueError('incomplete inventory')
    for key, row in items.items():
        n = row['line']
        if type(n) is not int or n not in actual or actual.pop(n) != row['text']:
            raise ValueError(f'line mismatch at {key}')
        ids = row['expected']
        if not isinstance(ids, list) or not isinstance(row['links'], list):
            raise ValueError('expected and links must be arrays')
        for cid in ids:
            if cid in expected or not cid.startswith(key + '.') or cid == key + '.':
                raise ValueError(f'bad claim ID {cid}')
            expected.add(cid)
        if set(row['links']) - items.keys():
            raise ValueError(f'unknown link at {key}')
        if row['reviewed'] is not True or not (ids or row['reason'].strip()):
            incomplete.append(key)
        if not row['decision'].strip():
            pending.append(key)
    claims = {}
    if audit is not None:
        problems = validate(audit)
        if problems:
            raise ValueError(str(problems))
        if audit['document']['sha256'] != ledger['sha256']:
            raise ValueError('audit is stale')
        claims = {r['id']: r for r in audit['claims']}
    missing = sorted(expected - claims.keys())
    outside = sorted(claims.keys() - expected)
    counts = Counter(claims[c]['verdict'] for c in expected & claims.keys())
    status = 'review' if incomplete or missing or outside or counts['supported'] != len(expected) else 'covered'
    if any(c['verdict'] in ('distorted', 'unsupported') for c in claims.values()):
        status = 'block'
    return {'coverage': status, 'items': len(items), 'reviewed': len(items)-len(incomplete),
            'unreviewed': incomplete, 'expected': len(expected), 'registered': sum(counts.values()),
            'verdicts': dict(counts), 'missing': missing, 'unmapped': outside, 'author_pending': pending}


def reindex(path, previous):
    """Carry only unambiguous identifiers. Repeated and edited lines need a map."""
    old = keyed(previous['items'])
    fresh = inventory(path)
    if fresh['sha256'] == previous['sha256']:
        check(path, previous)
        return previous
    candidates = defaultdict(list)
    for key, item in old.items():
        candidates[item['text']].append(key)
    counts = Counter(row['text'] for row in fresh['items'])
    reserved = set(old) | set(previous.get('retired', []))
    serial = 0
    for row in fresh['items']:
        match = candidates[row['text']]
        if len(match) == counts[row['text']] == 1:
            key = row['id'] = match[0]
            row['expected'] = old[key]['expected']
            row['links'] = old[key]['links']
        else:
            serial += 1
            while f'NEW{serial:05d}' in reserved:
                serial += 1
            row['id'] = f'NEW{serial:05d}'
            row['candidates'] = match
    current = set(keyed(fresh['items']))
    for row in fresh['items']:
        row['links'] = [key for key in row['links'] if key in current]
    fresh['retired'] = sorted(reserved - current)
    return fresh


def changes(before, after):
    """Compare stable IDs supplied by the editor. Never transfer decisions by position."""
    old, new = (keyed(x['items']) for x in (before, after))
    edges = defaultdict(set)
    for rows in (old, new):
        for key, r in rows.items():
            for ref in r['links']:
                if ref not in rows:
                    raise ValueError(f'unknown link at {key}')
                edges[key].add(ref)
                edges[ref].add(key)
    added, removed = new.keys()-old.keys(), old.keys()-new.keys()
    altered = {k for k in old.keys() & new.keys() if any(
        old[k].get(field) != new[k].get(field) for field in ('text', 'translation', 'expected', 'links'))}
    dirty = added | removed | altered
    queue = list(dirty)
    while queue:
        for k in edges[queue.pop()] - dirty:
            dirty.add(k)
            queue.append(k)
    return {'added': sorted(added), 'removed': sorted(removed), 'changed': sorted(altered),
            'recheck': sorted(dirty & new.keys()), 'related': sorted(dirty - added - removed - altered)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest='action', required=True)
    create = modes.add_parser('index')
    create.add_argument('document', type=Path)
    create.add_argument('output', type=Path)
    create.add_argument('--previous', type=Path)
    report = modes.add_parser('check')
    report.add_argument('document', type=Path)
    report.add_argument('inventory', type=Path)
    report.add_argument('--audit', type=Path)
    diff = modes.add_parser('diff')
    diff.add_argument('old', type=Path)
    diff.add_argument('new', type=Path)
    args = parser.parse_args()
    try:
        if args.action == 'index':
            data = reindex(args.document, read_record(args.previous)) if args.previous else inventory(args.document)
            with args.output.open('x', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=2)
            return 0
        if args.action == 'diff':
            result = changes(read_record(args.old), read_record(args.new))
        else:
            result = check(args.document, read_record(args.inventory),
                           read_record(args.audit) if args.audit else None)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return int(bool(result.get('recheck') or result.get('removed') or result.get('coverage', 'covered') != 'covered'))
    except (ValueError, TypeError, AttributeError, KeyError, OSError) as e:
        parser.error(str(e))


if __name__ == '__main__':
    raise SystemExit(main())

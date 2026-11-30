"""Застосувати доказові заміни, передані як JSON у stdin, і записати журнал."""
from collections import Counter
from pathlib import Path
import csv
import io
import json
import re
import sys
import tempfile

import yaml

AUDIT = Path(__file__).resolve().parents[1]
ROOT = AUDIT.parents[1]
KINDS = 'fact rule entity number link false-mechanic missing-mechanic unsure-resolved'.split()


def atomic(path, data):
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    Path(tmp.name).chmod(path.stat().st_mode & 0o777 if path.exists() else 0o644)
    Path(tmp.name).replace(path)


def record(job):
    path = next((ROOT / 'games').glob('*/' + job['slug'] + '.md'))
    original = path.read_text()
    body = original
    ledger = AUDIT / 'ledger.tsv'
    head = ['slug', 'verdict', *KINDS, 'minutes', 'sources']
    prev = ledger.read_text() if ledger.exists() else '\t'.join(head) + '\n'
    assert job['slug'] not in {r['slug'] for r in csv.DictReader(io.StringIO(prev), delimiter='\t')}
    notes = [f"## {job['slug']}", '']
    counts = Counter()
    for kind, reason, source, replacements in job.get('items', []):
        assert kind in KINDS and source in job['sources']
        section_names = []
        for old, new in replacements:
            assert old and body.count(old) == 1, (job['slug'], old, body.count(old))
            pos = body.index(old)
            sections = re.findall(r'^## (.+)$', body[:pos], re.M)
            section_names.append(sections[-1] if sections else 'Шапка')
            body = body.replace(old, new, 1)
        counts[kind] += 1
        sections = ', '.join(dict.fromkeys(section_names)) or 'Спостереження'
        notes.append(f'- {kind} · {sections} · {reason} · {source}')
    for note in job.get('notes', []):
        notes.append('- ' + note)
    if body != original:
        assert job['verdict'] == 'fixed'
        before, after = [yaml.safe_load(t.split('---\n')[1]) for t in [original,body]]
        for k in 'slug family also klass stage coverage author date proposes'.split():
            assert before.get(k) == after.get(k)
        assert sum(bool(l.get('best')) for l in after['links']) == 1
        assert re.findall('^## (.+)$', original,re.M) == re.findall('^## (.+)$',body,re.M)
    elif job['verdict'] == 'fixed':
        raise ValueError('Нема змін')
    log = AUDIT / 'log' / (path.parent.name + '.md')
    old_log = log.read_text() if log.exists() else '# ' + path.parent.name + '\n'
    row = [job['slug'],job['verdict'],*(str(counts[k]) for k in KINDS),str(job['minutes']), ' '.join(job['sources'])]
    assert path.read_text() == original
    if body != original:
        atomic(path,body)
    atomic(log, old_log.rstrip() + '\n\n' + '\n'.join(notes) + '\n')
    atomic(ledger, prev + '\t'.join(row) + '\n')


if __name__ == '__main__':
    record(json.load(sys.stdin))

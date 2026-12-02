"""Audit coverage of the reading queue and append a batch only after all tags have decisions."""
import csv
import sys
from collections import Counter, defaultdict

from corpus import ASTRA, ROOT, catalog, now, read_yaml


def table(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


def check(batch, log=False):
    directory = ASTRA / 'tail-review'
    clusters = read_yaml(ASTRA / 'clusters.yaml')
    baseline = {t for c in clusters if c['kind']=='card' and c['verdict'] in ('rare','new') for t in c['members']}
    queue = table(directory / 'queue.tsv')
    assert len(queue)==len(baseline) and {r['тег'] for r in queue}==baseline
    counts = Counter(r['купка'] for r in queue)
    assert all(150<=count<=300 for count in counts.values())
    evidence = {r['тег']:list(r.values()) for r in table(ASTRA/'mechanic-evidence.tsv')}
    assert all(list(r.values())[2:]==evidence[r['тег']] for r in queue)
    rows = {int(r['номер']):r for r in queue if r['купка']==batch}
    results = {}
    catalog_ids = set(catalog(ROOT/'data/catalog/tasks.yaml'))
    valid_parents = catalog_ids | {c['id'] for c in clusters}
    decisions = table(directory / (batch+'.tsv'))
    for signed in table(ASTRA/'tail-batches.tsv'):
        valid_parents.update(r['id кластера'] for r in table(directory/(signed['купка']+'.tsv')))
    valid_parents.update(r['id кластера'] for r in decisions)
    for r in decisions:
        nums = [int(n) for n in r['номери тегів'].split()]
        action = r['рішення']
        assert r['певність'] in ('так','ні') and len(r['визначення'])>35
        if ':' in action:
            kind,parent = action.split(':')
            assert (kind=='same-as' and parent in catalog_ids and parent==r['id кластера']) or (kind=='variant-of' and parent in valid_parents),r
        else:
            assert action in ('independent','noise')
        for n in nums:
            assert n in rows and n not in results,n
            results[n] = r
    missing = sorted(set(rows)-set(results))
    unique = len({r['id кластера'] for r in results.values()})
    same = sum(r['рішення'].startswith('same-as:') for r in results.values())
    print(batch,len(results),'/',len(rows),'clusters',unique,'catalog tags',same,'missing',missing)
    if not log:
        return
    assert not missing
    journal = ASTRA/'tail-batches.tsv'
    if not journal.exists():
        journal.write_text('купка\tтегів\tстало кластерів\tтегів злито в наявні картки\tдата й час\n')
    recorded = {r['купка']:r for r in table(journal)}
    stats = [batch,str(len(rows)),str(unique),str(same)]
    if batch in recorded:
        assert list(recorded[batch].values())[:4] == stats
    else:
        with journal.open('a') as f:
            print(*stats,now(),sep='\t',file=f)


if __name__=='__main__':
    check(sys.argv[1], '--log' in sys.argv[2:])

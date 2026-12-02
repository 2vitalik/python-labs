"""Verify hand articles against local evidence, the ledger and actual source-link checks."""
import csv
from collections import Counter, defaultdict
from corpus import ASTRA, ROOT, LOADER, COIN_EMOJI, by_tag, catalog, games, read_yaml, yaml
from hand_claims import claims
from evidence import COIN
from source_check import load_sources
from validate import EXAMPLE, SECTIONS


def records(path):
    return list(csv.reader(path.open(),delimiter='\t'))[1:]


def check():
    gs = games()
    idx = by_tag(gs)
    cs = read_yaml(ASTRA/'clusters.yaml')
    cat = catalog(ROOT/'data/catalog/tasks.yaml')
    meta,opened,_ = load_sources()
    expected = {k:set(idx[k]) for k in cat}
    for c in cs:
        if c['kind']=='card' and c['verdict'].startswith('same-as:'):
            expected[c['verdict'].split(':',1)[1]].update(set().union(*(idx[t] for t in c['members'])))
    for c in cs:
        if c['kind']=='card' and c['verdict']=='new':
            expected[c['id']] = set().union(*(idx[t] for t in c['members']))
    prices = defaultdict(lambda:defaultdict(set))
    for k,g,c,line in records(ASTRA/'hand-prices.tsv'):
        assert line in gs[g]['sections']['course'] and COIN_EMOJI[c] in line,(k,g,c,line)
        prices[k][c].add(g)
    candidates = defaultdict(set)
    for k,g in records(ASTRA/'hand-candidates.tsv'):
        assert g in gs and g not in candidates[k]
        candidates[k].add(g)
    ledger = {k:int(n) for k,step,st,n,tm in records(ASTRA/'ledger.tsv') if st=='вручну'}
    full = set((ASTRA/'scripts/hand-read.txt').read_text().splitlines())
    body_evidence = defaultdict(set)
    confirmed = defaultdict(set)
    for k,g,quote,*target in records(ASTRA/'hand-body-evidence.tsv'):
        assert quote.strip() and len(target) <= 1, (k,g)
        if target and target[0]:
            confirmed[k].add((g,target[0]))
        assert quote in (ROOT/'data/ludopedia/games'/(g+'.md')).read_text().split('---\n',2)[2]
        body_evidence[k].add(g)
    fixes = {(g,url) for g,reason,url in records(ASTRA/'found-errors.tsv')}
    legacy = set((ASTRA/'scripts/hand-b1.txt').read_text().splitlines())
    hands=set()
    templates=0
    for p in (ASTRA/'atlas').glob('*.md'):
        raw=p.read_text()
        _,front,body=raw.split('---\n',2)
        h=yaml.load(front,Loader=LOADER)
        if h['written']=='template':
            templates+=1
            continue
        k=p.stem
        assert h['written']=='hand' and h['id']==k and min(10,len(expected[k]))<=len(candidates[k])==ledger[k]<=15 and candidates[k]<=full
        assert (len(expected[k])<5 or 30<=len(raw.splitlines())) and len(raw.splitlines())<=60 and all('## '+s+'\n' in body for s in SECTIONS)
        axes=body.split('## Як це буває\n',1)[1].split('## Приклади',1)[0]
        assert 2<=sum(line.startswith('|') for line in axes.splitlines())-2<=5
        rows=EXAMPLE.findall(body)
        assert len(rows)==len({g for g,u in rows})==min(5,len(expected[k]))
        if k not in legacy:
            assert candidates[k] <= expected[k], (k, candidates[k] - expected[k])
            if h['kind'] == 'catalog':
                assert cat[k].get('status','active') == 'active', k
            else:
                draft = body.split('## Чернетка картки\n```yaml\n', 1)[1].removesuffix('\n```\n')
                row, = yaml.load(draft, Loader=LOADER)
                assert set(row) == {k} and '✍️ — ' in row[k], k
            needed = set(claims(body))
            assert needed <= confirmed[k], (k, needed-confirmed[k])
        for g,u in rows:
            assert g in candidates[k] and g in expected.get(k,set())|body_evidence[k], (k,g)
            assert opened[u][1] and (any(x.get('best') and x['url']==u for x in meta[g]['links']) or (g,u) in fixes), (k,g,u)
        assert h['coin_seen']=={coin:len(gids) for coin,gids in prices[k].items()},k
        hands.add(k)
    assert set(ledger)==set(candidates)==hands
    b1=(ASTRA/'scripts/hand-b1.txt').read_text().splitlines()
    assert set(b1)==set(sorted(expected,key=lambda k:(-len(expected[k]),k))[:20])
    print('Hand',len(hands),'template',templates,'reads',sum(map(len,candidates.values())),'unique',len(set.union(*candidates.values())),'examples',sum(min(5,len(expected[k])) for k in hands),'price lines',sum(1 for _ in records(ASTRA/'hand-prices.tsv')))
    print('Live frequency differences',[(c['id'],c['games'],len(set().union(*(idx[t] for t in c['members'])))) for c in cs if c['kind']=='card' and c['games']!=len(set().union(*(idx[t] for t in c['members'])))])
if __name__=='__main__':
    check()

"""Check article scope, local provenance, price metadata, links and the two alias namespaces."""
import json
import re
from collections import Counter, defaultdict
from corpus import ASTRA, ROOT, LOADER, COIN_EMOJI, by_tag, catalog, games, read_yaml, yaml
from source_check import load_sources
from words import TOKEN, FIELDS

SECTIONS = ['Суть', 'Як це буває', 'Приклади', 'Ціна', 'Сусіди', 'Непевне']
EXAMPLE = re.compile(r'^\d+\. .*?\(`([a-z0-9/-]+)`\) — .+?\[Джерело\]\(<(https?://.+?)>\)\s*$', re.M)

def validate():
    gs = games()
    tasks = catalog(ROOT / 'data/catalog/tasks.yaml')
    idx = by_tag(gs)
    tags = {tag:ids for tag,ids in idx.items() if tag.startswith('+')}
    live_mechanics = len(tags)
    for line in (ASTRA/'scripts/snapshot-removed.tsv').read_text().splitlines()[1:]:
        tag,gid,gloss=line.split('\t',2)
        assert gid in gs and gloss
        tags.setdefault(tag,set()).add(gid)
    raw = dict(tags)
    proposed = defaultdict(set)
    for gid, game in gs.items():
        for tag in game.get('proposes', []):
            if TOKEN.match(tag):
                proposed[tag].add(gid)
        for match in TOKEN.finditer(game['sections'].get('proposals','')):
            proposed[match[0]].add(gid)
    raw.update(proposed)
    clusters = read_yaml(ASTRA / 'clusters.yaml')
    aliases = read_yaml(ASTRA / 'aliases.yaml')
    assert len(aliases) == len((ASTRA / 'aliases.yaml').read_text().splitlines())
    assert set(aliases) == set(raw), set(raw) ^ set(aliases)
    by_id = {c['id']:c for c in clusters}
    assert len(by_id) == len(clusters)
    assert len(aliases) == sum(len(c['members']) for c in clusters)
    proof = [row.split('\t', 5) for row in (ASTRA/'mechanic-evidence.tsv').read_text().splitlines()[1:]]
    assert {row[0] for row in proof} == set(tags)
    for tag, cid, gid, *_ in proof:
        assert cid == aliases[tag] and gid in tags[tag], (tag, cid, gid)
    expected = {key:set(ids) for key,ids in idx.items() if key in tasks}
    for c in clusters:
        k = c['id']
        assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', k), k
        assert all(aliases[t] == k for t in c['members'])
        matches = set().union(*(raw[t] for t in c['members']))
        assert len(matches) == c['games'] and set(c['examples']) <= matches, (k, c['games'], len(matches))
        v = c['verdict']
        if c['kind']=='card':
            assert all(t in tags for t in c['members'])
            if v.startswith('same-as:'):
                parent = v.split(':', 1)[1]
                assert parent in tasks, parent
                expected.setdefault(parent, set()).update(matches)
            if v.startswith('variant-of:'):
                parent = v.split(':', 1)[1]
                assert parent in tasks or parent in by_id, parent
            if v=='new' and c['games']>=5:
                assert k not in tasks
                expected[k] = matches
        else:
            assert c['kind'] in FIELDS
    metadata, opened, preferred = load_sources()
    fixes = {(fields[0], fields[2]) for row in (ASTRA/'found-errors.tsv').read_text().splitlines()[1:] if (fields:=row.split('\t'))}
    paths = {p.stem:p for p in (ASTRA/'atlas').glob('*.md')}
    assert set(paths) == set(expected), set(paths) ^ set(expected)
    index = re.findall(r'\]\(atlas/([a-z0-9-]+)\.md\)', (ASTRA/'ATLAS.md').read_text())
    assert index == sorted(expected, key=lambda k:(k not in tasks, -len(expected[k]), k))
    examples_by_count = Counter()
    used = set()
    no_price = Counter()
    lengths = []
    gaps = []
    body_support = defaultdict(set)
    for line in (ASTRA/'hand-body-evidence.tsv').read_text().splitlines()[1:]:
        card, gid, quote = line.split('\t', 2)
        assert quote in (ROOT/'data/ludopedia/games'/(gid+'.md')).read_text().split('---\n', 2)[2], (card,gid,quote)
        body_support[card].add(gid)
    for k,p in paths.items():
        text = p.read_text()
        length = len(text.splitlines())
        lengths.append(length)
        assert 30<=length<=60, (k, length)
        _, front, body = text.split('---\n',2)
        fm = yaml.load(front, Loader=LOADER)
        assert fm['id']==k and fm['games']==len(expected[k]), k
        kind = 'catalog' if k in tasks else 'new'
        assert fm['kind']==kind and fm['coin'] in COIN_EMOJI and fm['zone'] in {v['zone'] for v in tasks.values()}, k
        if kind=='catalog':
            assert (tasks[k]['title'],tasks[k]['zone'],tasks[k]['coin'])==(fm['name_ua'],fm['zone'],fm['coin']), k
        else:
            draft=re.search(r'^## Чернетка картки\n```yaml\n(.*?)\n```$',body,re.M|re.S)
            assert draft and set(yaml.load(draft[1],Loader=LOADER)[0])=={k}, k
        assert all('## '+s+'\n' in body for s in SECTIONS), k
        assert all(c in COIN_EMOJI and isinstance(n,int) and n>0 for c,n in fm['coin_seen'].items()), k
        if not fm['coin_seen']:no_price[kind]+=1
        section=body.split('## Приклади\n')[1].split('## Ціна\n')[0]
        rows=EXAMPLE.findall(section)
        assert len(rows)==len(re.findall(r'^\d+\. ',section,re.M)), k
        ids={gid for gid,url in rows}
        allowed = expected[k] | (body_support[k] if fm.get('written')=='hand' else set())
        assert ids<=allowed and len(ids)==len(rows), (k,ids-allowed)
        for gid in re.findall(r'`([a-z0-9-]+/[a-z0-9-]+)`',body):
            assert gid in gs, (k,gid)
        for gid,url in rows:
            assert url in opened and opened[url][1], (k,gid,url)
            current_best = {link['url'] for link in metadata[gid]['links'] if link.get('best')}
            assert url in current_best or (gid,url) in fixes, (k,gid,url,'заміна поза журналом')
            used.add((gid,url))
        examples_by_count[len(rows)]+=1
        if len(rows)!=min(5,len(expected[k])):gaps.append((k,len(rows),len(expected[k])))
    stats=dict(games=len(gs),catalog=len(tasks),catalog_direct=len(set(idx)&set(tasks)),catalog_articles=len(set(tasks)&set(expected)),
               new_articles=len(set(expected)-set(tasks)),mechanic_tags=len(tags),live_mechanic_tags=live_mechanics,typed_tags=len(proposed),aliases=len(aliases),clusters=len(clusters),
               mechanic_unsure=sum(not c['sure'] for c in clusters if c['kind']=='card'),
               word_unsure=sum(not c['sure'] for c in clusters if c['kind']!='card'),examples=dict(examples_by_count),
               total_examples=sum(n*v for n,v in examples_by_count.items()),unique_games=len({g for g,u in used}),unique_urls=len({u for g,u in used}),
               limitations=gaps,short_corpus=sum(len(ids)<5 for ids in expected.values()),no_price=no_price,
               range_lines=[min(lengths),max(lengths)],source_replacements=len(fixes),source_checks=len(opened))
    print(json.dumps(stats,ensure_ascii=False,indent=2))
    assert gaps==[('death-countdown',4,5)], gaps

if __name__=='__main__':
    validate()

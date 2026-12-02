"""Project the signed manual batch decisions without modifying the first-pass atlas."""
from collections import defaultdict
import json

from check_tail_review import table
from corpus import ASTRA, by_tag, games, read_yaml

DIR = ASTRA/'tail-review'


def project():
    verified = {r['купка']:int(r['тегів']) for r in table(ASTRA/'tail-batches.tsv')}
    queue = {(r['купка'],int(r['номер'])):r for r in table(DIR/'queue.tsv')}
    idx = by_tag(games())
    for r in table(ASTRA/'scripts/snapshot-removed.tsv'):
        idx[r['тег']].add(r['гра'])
    grouped = defaultdict(list)
    aliases = {}
    for batch,size in verified.items():
        processed = set()
        for decision in table(DIR/(batch+'.tsv')):
            ids = [int(n) for n in decision['номери тегів'].split()]
            for n in ids:
                row = queue[batch,n]
                tag = row['тег']
                key = decision['id кластера']
                assert tag not in aliases and n not in processed
                aliases[tag] = key
                processed.add(n)
                grouped[key].append((decision,tag,row['гра']))
        assert processed==set(range(1,size+1)),batch
    items = []
    for key,rows in grouped.items():
        first = rows[0][0]
        assert len({r['рішення'] for r,_,_ in rows})==1,key
        members = sorted({t for _,t,_ in rows})
        gids = set().union(*(idx[t] for t in members))
        examples = list(dict.fromkeys(g for _,_,g in rows))
        assert set(examples)<=gids,(key,set(examples)-gids)
        examples = list(dict.fromkeys(examples+sorted(gids)))[:3]
        verdict = first['рішення']
        if verdict=='independent':
            verdict = 'new' if len(gids)>=3 else 'rare'
        texts = {r['визначення'] for r,_,_ in rows}
        if len(texts)==1:
            definition = texts.pop()
        else:
            definitions = {r['id']:r['визначення'] for r in table(DIR/'shared-definitions.tsv')}
            assert key in definitions, ('Потрібне спільне ручне визначення',key)
            definition = definitions[key]
        items.append(dict(id=key,kind='card',name_ua=first['назва'],definition=definition,verdict=verdict,
                          sure=all(r['певність']=='так' for r,_,_ in rows),games=len(gids),members=members,examples=examples))
    def dump(value):
        return json.dumps(value,ensure_ascii=False)
    items.sort(key=lambda c:(-c['games'],c['id']))
    cluster_lines = [('- ' if i==0 else '  ')+k+': '+dump(v) for r in items for i,(k,v) in enumerate(r.items())]
    (DIR/'reviewed-clusters.yaml').write_text('\n'.join(cluster_lines)+'\n')
    (DIR/'reviewed-aliases.yaml').write_text(''.join(dump(tag)+': '+dump(key)+'\n' for tag,key in sorted(aliases.items())))
    assert read_yaml(DIR/'reviewed-clusters.yaml')==items
    assert read_yaml(DIR/'reviewed-aliases.yaml')==aliases
    print(len(aliases),'tags',len(items),'ids',len(verified),'complete batches')
if __name__=='__main__':
    project()

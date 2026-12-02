"""Publish a manually composed article with claim-specific quotations from live files."""
import json
import sys
from collections import defaultdict
from corpus import ASTRA, LUDO, COIN_EMOJI, LOADER, by_tag, games, read_yaml, yaml, ledger
from hand_claims import claims
from source_check import load_sources

def replace_rows(name, key, rows):
    path = ASTRA / name
    keep = [line for line in path.read_text().splitlines() if not line.startswith(key+'\t')]
    path.write_text('\n'.join(keep + ['\t'.join(row) for row in rows])+'\n')

def publish(draft):
    key = draft['id']
    path = ASTRA/'atlas'/(key+'.md')
    original = path.read_text()
    _, header, _ = original.split('---\n', 2)
    fields = yaml.load(header, Loader=LOADER)
    evidence, prices = [], []
    source_lines = {}
    metadata, _, verified = load_sources()
    candidates = draft['candidates']
    candidates_by_slug = {g.split('/')[1]:g for g in candidates}
    assert len(candidates_by_slug) == len(candidates)

    def quote(slug, fragment):
        game = candidates_by_slug.get(slug, slug)
        if game not in source_lines:
            source_lines[game] = (LUDO/'games'/(game+'.md')).read_text().split('---\n',2)[2].splitlines()
        matches = [line for line in source_lines[game] if fragment in line]
        assert len(matches)==1, (game, fragment, matches)
        return matches[0]

    def cite(slug, claim, fragments):
        for fragment in fragments:
            evidence.append((key, candidates_by_slug[slug], quote(slug, fragment), claim))

    parts = ['# '+fields['name_ua'], '## Суть\n'+draft['core']]
    table = ['| Вісь | Значення | Ігри |','|---|---|---|']
    for axis, variants in draft['axes']:
        values, ids = [], []
        for slug, value, *refs in variants:
            values.append(value)
            ids.append('`'+candidates_by_slug[slug]+'`')
            cite(slug, axis+' | '+value, refs)
        table.append('| '+axis+' | '+' · '.join(values)+' | '+' · '.join(ids)+' |')
    parts.append('## Як це буває\n'+'\n'.join(table)+'\n\n'+draft['slots'])
    examples = []
    for i,(slug,label,sentences) in enumerate(draft['examples'],1):
        game = candidates_by_slug[slug]
        url = verified[game]
        best = next((r['url'] for r in metadata[game]['links'] if r.get('best')),None)
        if url != best:
            assert any(line.startswith(game+'\t') and line.endswith('\t'+url) for line in (ASTRA/'found-errors.tsv').read_text().splitlines()), game
        for sentence, *refs in sentences:
            cite(slug,sentence,refs)
        examples.append(f'{i}. **{label}** (`{game}`) — ' + ' '.join(s[0] for s in sentences) + f' [Джерело](<{url}>)')
    parts.append('## Приклади\n'+'\n'.join(examples))
    counts = defaultdict(set)
    for game, coin, fragment in draft['prices']:
        line = quote(game,fragment)
        assert COIN_EMOJI[coin] in line
        prices.append((key,game,coin,line))
        counts[coin].add(game)
    hist = {coin:len(counts[coin]) for coin in COIN_EMOJI if counts[coin]}
    price_text=draft['price_text'].replace('{ціни}', ' · '.join(COIN_EMOJI[k]+' '+str(v) for k,v in hist.items()))
    parts.extend(['## Ціна\n'+price_text,'## Сусіди\n'+draft['neighbors'],'## Непевне\n'+draft['uncertain']])
    if fields['kind'] == 'new':
        card = COIN_EMOJI[fields['coin']]+' '+fields['name_ua']+' ✍️ — '+draft['card']
        row = '- '+key+': '+json.dumps(card, ensure_ascii=False)
        parts.append('## Чернетка картки\n```yaml\n'+row+'\n```')
    body='\n\n'.join(parts)+'\n'
    assert set(claims(body))=={(g,claim) for k,g,q,claim in evidence}
    index = by_tag(games())
    tagged = set(index[key]) if fields['kind'] == 'catalog' else set()
    for cluster in read_yaml(ASTRA/'clusters.yaml'):
        if cluster['kind'] != 'card':
            continue
        matches = (cluster['verdict'] == 'same-as:'+key if fields['kind'] == 'catalog'
                   else cluster['id'] == key and cluster['verdict'] == 'new')
        if matches:
            for member in cluster['members']:
                tagged.update(index[member])
    assert set(candidates) <= tagged, key
    fields.update(written='hand',coin_seen=hist,games=len(tagged))
    out='---\n'+yaml.safe_dump(fields,sort_keys=False,allow_unicode=True)+'---\n'+body
    assert len(out.splitlines())<=60
    replace_rows('hand-body-evidence.tsv',key,evidence)
    replace_rows('hand-prices.tsv',key,prices)
    replace_rows('hand-candidates.tsv',key,[(key,g) for g in candidates])
    read_path=ASTRA/'scripts/hand-read.txt'
    reads=read_path.read_text().splitlines()
    read_path.write_text('\n'.join(dict.fromkeys(reads+candidates))+'\n')
    path.write_text(out)
    if original!=out:
        ledger(key,'3.1' if fields['kind']=='catalog' else '3.2','вручну',len(candidates))

if __name__=='__main__':
    publish(json.load(sys.stdin))

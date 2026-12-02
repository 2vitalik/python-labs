"""Publish only supplied editorial text; fill known links and audit selected course prices."""
import re,json,sys
from pathlib import Path
from collections import defaultdict,Counter
from corpus import ASTRA,LUDO,COIN_EMOJI,EMOJI_COIN,ledger,read_yaml
from evidence import COIN
from source_check import load_sources
def publish(k, body, choices, candidates):
    path=ASTRA/'atlas'/(k+'.md')
    _,header,old=path.read_text().split('---\n',2)
    original=path.read_text()
    read=set((ASTRA/'scripts/hand-read.txt').read_text().splitlines())
    by_slug={g.split('/')[1]:g for g in read}
    selected=[by_slug[c] for c in candidates.split()]
    assert 10<=len(set(selected))<=15
    metadata, _, verified = load_sources()
    substitutions = {}

    def link(m):
        slug=m[1];gid=by_slug[slug]
        assert gid in selected and gid in verified,(k,gid)
        best = next((row['url'] for row in metadata[gid]['links'] if row.get('best')), '')
        if verified[gid] != best:
            substitutions[gid] = (best, verified[gid])
        return '(`'+gid+'`) — '+m[2]+' [Джерело](<'+verified[gid]+'>)'
    body=re.sub(r'\{([a-z0-9-]+)\} — ([^\n]+)',link,body.strip())
    assert len(re.findall(r'^\d+\. ', body,re.M))==5
    raw=[s.split('\t',3) for s in (ASTRA/'scripts/hand-price-candidates.tsv').read_text().splitlines()]
    choice={int(s.split('/')[0]):s.split('/')[1:] for s in choices.split()}
    seen=defaultdict(set);evidence=[]
    for card,index,gid,line in raw:
        if card!=k or int(index) not in choice:continue
        picked=choice[int(index)] or list(dict.fromkeys(EMOJI_COIN[v] for v in COIN.findall(line)))
        assert picked and set(picked) <= {EMOJI_COIN[v] for v in COIN.findall(line)},(k,index)
        for coin in picked:
            seen[gid].add(coin)
            evidence.append((k,gid,coin,line))
    hist=Counter(v for values in seen.values() for v in values)
    price=' · '.join(COIN_EMOJI[coin]+' '+str(hist[coin]) for coin in COIN_EMOJI if hist[coin])
    body=body.replace('{ціни}',price or 'окремої оцінки не знайдено')
    header=re.sub('written: .*','written: hand',header)
    header=re.sub('coin_seen: .*','coin_seen: '+json.dumps({c:hist[c] for c in COIN_EMOJI if hist[c]}),header)
    new='---\n'+header+'---\n'+body+'\n'
    assert 30 <= len(new.splitlines()) <=60,(k,len(new.splitlines()))
    for file,columns,rows in [('hand-prices.tsv','картка\tгра\tмонетка\tречення з Цікавинок',evidence),
                              ('hand-candidates.tsv','картка\tпрочитано повністю',[(k,g) for g in selected])]:
        dst=ASTRA/file; lines=dst.read_text().splitlines() if dst.exists() else [columns]
        lines=[s for s in lines if not s.startswith(k+'\t')]+['\t'.join(row) for row in rows]
        dst.write_text('\n'.join(lines)+'\n')
    errors = ASTRA/'found-errors.tsv'
    lines = errors.read_text().splitlines()
    seen_fixes = {(f[0], f[2]) for line in lines[1:] if len(f := line.split('\t')) == 3}
    for gid, (best, url) in sorted(substitutions.items()):
        if (gid, url) not in seen_fixes:
            lines.append(f'{gid}\tПозначену best сторінку ({best}) не вдалося підтвердити під час перевірки. Перевірена заміна праворуч.\t{url}')
    errors.write_text('\n'.join(lines)+'\n')
    path.write_text(new)
    if new!=original:ledger(k,'Б1' if k in (ASTRA/'scripts/hand-b1.txt').read_text().splitlines() else 'Б2','вручну',len(selected))

if __name__=='__main__':publish(sys.argv[1],sys.stdin.read(),sys.argv[2],sys.argv[3])

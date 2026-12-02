"""Attribute a map gloss or a price to its own tag, never to a neighbouring bullet."""
import re
from collections import defaultdict,Counter
from corpus import EMOJI_COIN, COIN_EMOJI

TAG=re.compile(r'`(\+?[a-z0-9][a-z0-9_-]*)`')
COIN=re.compile('|'.join(map(re.escape,sorted(EMOJI_COIN,key=len,reverse=True))))
ZONE=re.compile(r'\b([a-z][-a-z]+/[a-z][-a-z]+)\b')
UA=re.compile('[А-Яа-яІіЇїЄєҐґ]')
def norm(s):
    return ' '.join(re.findall(r"[a-zа-яіїєґ0-9]+",s.lower()))
def parts(line):
    # A middle dot can introduce either another mechanic or a price/zone.
    return re.split(r'\s*[;；]\s*|\s+·\s+(?=`\+?[a-z])',line.strip())
def clean(s):
    return s.strip(' *:↔—→·-\t.,')
def map_records(g):
    out=defaultdict(list)
    for key in ['catalog_map','proposals','course','features','ui','controls','field']:
        for line in g['sections'].get(key,'').splitlines():
            if not line.strip() or re.search(r'\(\?\)|\bнятно|під питанням',line): continue
            for part in parts(re.sub(r'\+card:([a-z0-9_-]+)',r'+\1',line)):
                tags=list(TAG.finditer(part))
                for i,m in enumerate(tags):
                    t=m[1]
                    if t not in g['mechanics']:continue
                    after=part[m.end():tags[i+1].start() if i+1<len(tags) else len(part)].strip()
                    after=re.sub(r'^\((?:вже|уже|з |див\.)[^)]*\)\s*','',after,flags=re.I)
                    title=re.search(r'^[^«]{0,28}«([^»]{3,210})»',after)
                    label=title[1] if title else ''
                    gloss=after.split(' · ')[0]
                    if title:gloss=label
                    elif gloss.startswith('(') and ')' in gloss:gloss=gloss[1:gloss.index(')')]
                    else:gloss=clean(gloss)
                    if not UA.search(gloss) or len(gloss)>260 or gloss.lower().startswith(('як у ','див.','слот {','уже пропон','вже пропон','дитина ')):gloss=''
                    coins=set(EMOJI_COIN[c] for c in COIN.findall(after))
                    if len(tags)==1 and not coins:coins=set(EMOJI_COIN[c] for c in COIN.findall(part))
                    zone=ZONE.search(after)
                    out[t].append((key,label,gloss,zone[1] if zone else '',next(iter(coins)) if len(coins)==1 else '',line.strip()))
    return out
def prices(records, keys, gids):
    seen=Counter()
    for gid in gids:
        prices={r[4] for t in keys for r in records[gid].get(t,[]) if r[4] and r[0] in {'catalog_map','course'}}
        if len(prices)==1:seen.update(prices)
    return dict((k,seen[k]) for k in COIN_EMOJI if seen[k])
def price_line(p):
    return ' · '.join(f'{COIN_EMOJI[k]} {n}' for k,n in p.items()) if p else 'У файлах немає однозначно прив’язаної окремої оцінки'


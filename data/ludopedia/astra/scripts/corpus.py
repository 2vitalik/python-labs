"""Read the game files and task rows without importing database or index writers."""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import yaml

ASTRA = Path(__file__).resolve().parents[1]
LUDO = ASTRA.parent
ROOT = LUDO.parents[1]
sys.path.insert(0, str(ROOT / 'app/api'))
from ludoparse import HEAD, split
from taskline import parse_line, COIN_EMOJI, EMOJI_COIN
LOADER = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
def read_yaml(path):
    return yaml.load(path.read_text(), Loader=LOADER)
def now():
    return datetime.now(ZoneInfo('Europe/Kyiv')).isoformat(timespec='seconds')
def ledger(key, step, state, files):
    path = ASTRA / 'ledger.tsv'
    if not path.exists():
        path.write_text('id\tкрок\tстан\tфайлів_ігор\tчас\n')
    with path.open('a') as f:
        print(key,step,state,files,now(),sep='\t',file=f)
def catalog(path):
    rows = {}
    def add(nodes, zone, sub, parent=''):
        for i,node in enumerate(nodes):
            slug,value=next(iter(node.items()))
            row = dict(value) if isinstance(value,dict) else parse_line(slug,value,zone,sub,i)
            rows[slug]=row | {'zone': zone+'/'+sub,'parent':parent}
            add(node.get('children',[]),zone,sub,slug)
    for zone,subs in read_yaml(path).items():
        for sub,nodes in subs.items():
            add(nodes,zone,sub)
    return rows
def games():
    result={}
    for p in sorted((LUDO/'games').glob('*/*.md')):
        m=HEAD.match(p.read_text())
        if not m: raise ValueError(p)
        fm=yaml.load(m[1],Loader=LOADER)
        gid=str(p.relative_to(LUDO/'games').with_suffix(''))
        result[gid]=fm | {'sections':split(m[2]),'gid':gid}
    return result
def by_tag(gs,field='mechanics'):
    idx=defaultdict(set)
    for gid,g in gs.items():
        for t in g.get(field,[]): idx[t].add(gid)
    return idx
def shortlist(tags,idx,gs):
    return set().union(*(idx.get(t,set()) for t in tags))
if __name__=='__main__':
    g=games(); idx=by_tag(g); c=catalog(ROOT/'data/catalog/tasks.yaml')
    print(len(g),len(c),len(set(c)&set(idx)),sum(t.startswith('+') for t in idx))
    for t in sorted(set(c)&set(idx),key=lambda x:(-len(idx[x]),x))[:8]:
        print(t,len(idx[t]),c[t]['title'],c[t].get('slots'),c[t]['description'][:150])
    print('Колишні картки:',sorted(t for t in idx if not t.startswith('+') and t not in c))

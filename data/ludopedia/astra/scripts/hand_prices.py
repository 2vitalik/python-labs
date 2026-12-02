"""Prepare priced course lines for an editor. No price is assigned by the search."""
from corpus import ASTRA, by_tag, games, shortlist
from source_check import load_json
from evidence import COIN
import re,sys
def candidates():
    gs=games();idx=by_tag(gs);scope=load_json('article-pool.json')
    patterns=dict(l.split('\t') for l in (ASTRA/'scripts/hand-price-patterns.tsv').read_text().splitlines())
    for k,pattern in patterns.items():
        if len(sys.argv)>1 and k not in sys.argv[1:]:continue
        i=0
        for gid in sorted(shortlist(scope[k]['keys'],idx,gs)):
            for line in gs[gid]['sections'].get('course','').splitlines():
                if not COIN.search(line) or not re.search(pattern,line,re.I):continue
                i+=1
                print(k,i,gid,line.strip(),sep='\t')
if __name__=='__main__':candidates()

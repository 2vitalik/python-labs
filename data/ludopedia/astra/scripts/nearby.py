"""Rank possible equivalents for reading side by side. This script makes no alias decisions."""
from corpus import *
from evidence import norm, UA
from language import tokens,words
from collections import defaultdict,Counter
from math import log
import sys
def main():
    cs=read_yaml(ASTRA/'clusters.yaml'); catalog_rows=catalog(ROOT/'data/catalog/tasks.yaml')
    items={c['id']:(c['name_ua'],c['games']) for c in cs}
    for k,c in catalog_rows.items():items[k]=(c['title'],items.get(k,('',0))[1])
    inv=defaultdict(list); freq=Counter();sig={}
    for t,(label,n) in items.items():
        base={w for w in tokens(label) if w[0].isalpha()}; en=words(t)-{'and','no','move','block','win','lose','end','turn'}
        s={w[:max(4,len(w)-2)] for w in base if UA.search(w)}|en
        sig[t]=s
        for w in s:inv[w].append(t)
        freq.update(s)
    pairs=[]
    for t,s in sig.items():
        if not s:continue
        pool=set(x for w in sorted(s,key=lambda w:freq[w])[:4] if freq[w]<=170 for x in inv[w] if x<t)
        for x in pool:
            a=s&sig[x]
            if len(a)<2:continue
            b=s|sig[x];weight=lambda q:sum(log(1+len(sig)/freq[w]) for w in q)
            match=weight(a)/weight(b)
            if match>=.43:pairs.append((match+.012*min(12,items[x][1]+items[t][1]),t,x))
    for score,t,x in sorted(pairs,reverse=True):
        print(f'{score:.2f}',t,x,items[t][0][:57],items[x][0][:57],sep='\t')
if __name__=='__main__':main()


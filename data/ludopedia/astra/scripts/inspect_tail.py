"""Print source glosses to compare behaviour before adding editorial decisions."""
from corpus import *
from evidence import *
import sys

def quality(r):
    k,title,gloss,zone,coin,line=r
    val=title or gloss
    score=5*bool(title)+2*bool(zone)+2*bool(coin)+int(14<=len(val)<=155)+int(k=='catalog_map')
    if re.search(r'^(?:той сам|повтор|вже|уже|див|спільн|як у|дрібні|аналог|використан)|\.md|[{}\[\]`]|^слот\b',val,re.I):score-=12
    if re.search(r'мап[ауі] на каталог|цікавинки|^по [☘🌳🥉🥈🥇]|^підтвердження|див\.|дрібні|як у корпусі|в корпусі|у корпусі',val,re.I):score-=30
    if not UA.search(val):score-=15
    return score

def summaries(gs,idx,rec):
    out={}
    for t,ids in idx.items():
        if not t.startswith('+'):continue
        rr=[(r,k) for k in sorted(ids) for r in rec[k].get(t,[]) if r[1] or r[2]]
        rr.sort(key=lambda a:(-quality(a[0]),len(a[0][1] or a[0][2]),a[1]))
        out[t]=(rr[0][0][1] or rr[0][0][2],rr[0][1],quality(rr[0][0])) if rr else ('',sorted(ids)[0],-20)
    return out
if __name__=='__main__':
    g=games();idx=by_tag(g);rs={k:map_records(v) for k,v in g.items()}; sm=summaries(g,idx,rs)
    pat=re.compile(sys.argv[1] if len(sys.argv)>1 else '.')
    for t in sorted(sm,key=lambda t:(-len(idx[t]),t)):
        if pat.search(t):print(t[1:],len(idx[t]),sm[t][0][:105],sep='\t')


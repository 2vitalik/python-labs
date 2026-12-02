from corpus import *
from source_check import load_json,load_sources
from source_pool import ANCHORS
from language import tokens
def cases():
    scope=load_json('article-pool.json');gs=games();idx=by_tag(gs);meta,logs,available=load_sources()
    for k,r in scope.items():
        text=(ASTRA/'atlas'/(k+'.md')).read_text()
        selected=set(re.findall(r'^\d+\..*?\(`([\w/-]+)`\) — ',text,re.M))
        if len(selected)>=min(5,r['count']):continue
        options=shortlist(r['keys'],idx,gs)-selected
        for gid in sorted(options):
            pat=[w.replace('_',' ') for w in ANCHORS.get(k,[])]+[w for w in k.split('-') if len(w)>=4]
            ss=gs[gid]['sections'];out=[]
            for sec in ('rules','course','features','ui','entities','field','essence','catalog_map'):
                for line in ss.get(sec,'').splitlines():
                    txt=line.lower()
                    score=sum(w in txt for w in pat)+len(tokens(r['title']) & tokens(txt))
                    if score:out.append((score,sec,line))
            out.sort(key=lambda x:(-x[0],x[1]=='catalog_map',len(x[2])))
            yield k,gid,gid in available,out[:3]
if __name__=='__main__':
    import sys
    for k,g,ok,ls in list(cases())[int(sys.argv[1]):int(sys.argv[2])]:
        print(k,g,'URL+' if ok else 'URL-')
        for score,sec,line in ls[:2]:print(' ',line[:320])


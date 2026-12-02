"""Shortlist up to 15 files per article and retain the sections supporting its examples."""
from corpus import *
from evidence import map_records, prices, UA, norm
from inspect_tail import summaries,quality
from language import Lexicon,parts_game,natural,tokens
from tail_report import estimates
from collections import defaultdict
from functools import lru_cache
import json,re
FAMOUS=set('2048 minesweeper pac-man snake frogger tetris super-mario-bros chess reversi checkers go tic-tac-toe sudoku sokoban breakout qbert pong battleship kwirk wordle slitherlink boulder-dash lemmings lightbot plants-vs-zombies advance-wars into-the-breach dark-chess descent baba-is-you carcassonne catan scrabble connect-four backgammon shogi xiangqi doom net karel pipe-mania lumines angry-birds nethack civilization xcom peggle bejeweled puyo-puyo cut-the-rope candy-crush-saga slay-the-spire the-battle-for-wesnoth railway-empire space-invaders agar-io gauntlet bomberman dr-mario diablo dungeon-master chu-chu-rocket dicey-dungeons battleships checkio a-monsters-expedition stephens-sausage-roll'.split())
BAD=re.compile(r'мап[ауі] на каталог|цікавинки|^уже|^вже|^як у|^див\.|^також|^повтор|^спільн[еі] з|^підтвердження|^слот\b|корпус|\.md|^перевикорист|як картка|^по [☘🌳🥉]|пропонован|^діти ',re.I)
ANCHORS={l.split()[0]:l.lower().split()[1:] for l in (ASTRA/'scripts/anchors.tsv').read_text().splitlines()}
for l in (ASTRA/'scripts/topic-anchors.tsv').read_text().splitlines():
    k,*a=l.lower().split();ANCHORS.setdefault(k,[]).extend(a)
def titled(s,g):
    v=norm(s)
    return v and (v in norm(str(g['title'])) or v in norm(g['gid'].split('/')[-1])) and len(v)>2
def good(s):
    return 3<len(s)<=260 and UA.search(s) and not BAD.search(s) and not s.startswith(('+','—','→')) and not re.search(r'https?:|\(\?\)|⚠|\?\)|[|]|\bдитина `|\{[^}]*$',s)
def clean_excerpt(s):
    s=natural(s).strip(' `"')
    s=re.sub(r'^\+?(?:effect|cond|trigger|role|ui|window|feature|card):[^—]*?\s+—\s+','',s)
    s=re.sub(r'^\([^)]{1,70}\.md\)\s*','',s)
    s=re.sub(r'^\(?цифрова версія\)?\s*[:—]?\s*','У цифровій версії ',s,flags=re.I)
    s=re.sub(r'\s*·\s*[a-z]+/[a-z-]+.*$','',s)
    s=re.sub(r'\s+—?\s*\([^)]*\b(?:картка|слот)[^)]*\)\s*$','',s)
    s=re.sub(r'\x60([^\x60]+)\x60',r'\1',s).replace('\x60','')
    s=re.sub(r'\s*—\s*[:,—]\s*',' — ',s)
    return s.strip(' —:.,;')
def find_evidence(t,keys,gid,g,records,opts,lex,title,desc):
    rs=[r for k in keys for r in records.get(k,[]) if r[0] in ('catalog_map','course','ui','features','field','controls','proposals')]
    rr=[]
    for r in rs:
        for s in [r[2] or r[1]]:
            s=clean_excerpt(s)
            if not good(s) or titled(s,g):continue
            spec=int(norm(s)!=norm(title))
            rr.append((spec*4+int(r[0]=='catalog_map')+min(5,len(s)/20),s))
    rr.sort(reverse=True)
    gloss=rr[0][1] if rr else ''
    base=lex.query(t,title,gloss)
    if not base:return None
    # Descriptions in tasks.yaml often name adjacent cards. Only the first clause defines this card.
    for w in tokens(re.split('[.;]',desc)[0][:130]):base.setdefault(w,.55)
    anchors=[w.replace('_',' ') for w in ANCHORS.get(t,[])]
    matches=[]
    for sec,s,ts in opts:
        if sec=='variations' or not good(clean_excerpt(s)) or s.count('`')>6:continue
        if sec=='ui' and t not in s and s.count('`')>=6 and not any(w in s.lower() for w in anchors):continue
        if ' — ' in s and len(s)>225 and sec=='course':s=s.split(' — ')[0]
        common=ts&base.keys()
        strength=sum(lex.weight(w)*base[w] for w in common)/max(1,len(ts)/18)**.5
        anchor_hit=any(w in s.lower() for w in anchors)
        if t in s:strength+=10
        if anchor_hit:strength+=22
        if gloss:
            tw=tokens(gloss)&ts
            strength+=sum(lex.weight(w) for w in tw)*.7
        if sec=='proposals' and not anchor_hit and t not in s:strength*=.6
        if sec=='course':strength+=.5
        if not common and t not in s and not anchor_hit:continue
        if not anchor_hit and (strength<6 or (len(common)<2 and t not in s and not (gloss and norm(gloss) in norm(s)) and not any(len(w)>=5 and lex.weight(w)>5 and w in tokens(title) for w in common))):continue
        s=clean_excerpt(s)
        if not good(s):continue
        matches.append((strength,sec,s))
    matches.sort(reverse=True)
    options=[s for sc,sec,s in matches[:4]]
    quality_score=0
    if gloss:quality_score+=4+min(len(gloss),100)/35
    if matches:quality_score+=min(34,matches[0][0])*.36
    if not gloss and not matches:return None
    return dict(g=gid,gloss=gloss,lines=options,score=round(quality_score,2))
def member_meta(cs,gs,idx,cards):
    cs=[c for c in cs if c['kind']=='card']
    out={}; es=estimates(); plus=defaultdict(list)
    for c in cs:
        if c['verdict'].startswith('same-as:'):plus[c['verdict'].split(':')[1]]+=c['members']
    for k,row in cards.items():
        keys=[k]+plus[k];ids=shortlist(keys,idx,gs)
        if not ids:continue
        out[k]={'kind':'catalog','title':row['title'],'description':row.get('description') or row['title'],'zone':row['zone'],'coin':row.get('coin') or 'wood','keys':keys,'slots':row.get('slots',[]),'status':row.get('status','active'),'parent':row.get('parent','')}
    for c in cs:
        if c['verdict']=='new' and c['games']>=5:
            k=c['id'];z,price=es[k];out[k]={'kind':'new','title':c['name_ua'],'description':c['definition'],'zone':z,'coin':price,'keys':c['members'],'slots':[],'status':'draft','parent':''}
    return out
def choose(rows,limit=15):
    ordered=sorted(rows,key=lambda r:(-r['score'],r['g']))
    if len(ordered)<=limit:return ordered
    by_fame=[r for r in ordered if r['g'].split('/')[-1] in FAMOUS]
    picked=[];used=set()
    def add(arr,amt):
        for r in arr:
            if r['g'] in used:continue
            used.add(r['g']);picked.append(r);amt-=1
            if amt==0:break
    add(by_fame,3);add(ordered,3)
    for family in dict.fromkeys(r['g'].split('/')[0] for r in ordered):
        if len(picked)>=10:break
        add([r for r in ordered if r['g'].startswith(family+'/')],1)
    if len(picked)<limit:add(ordered,limit-len(picked))
    return picked
def make():
    gs=games();idx=by_tag(gs);cards=catalog(ROOT/'data/catalog/tasks.yaml');cs=read_yaml(ASTRA/'clusters.yaml')
    records={k:map_records(g) for k,g in gs.items()};sm=summaries(gs,idx,records);lex=Lexicon(sm,cards);opts={k:parts_game(g) for k,g in gs.items()}
    scope=member_meta(cs,gs,idx,cards);used=set()
    for k,r in scope.items():
        keys=r['keys'];gids=shortlist(keys,idx,gs)
        r['count']=len(gids);r['prices']=prices(records,keys,gids)
        arr=[]
        for gid in sorted(gids):
            proof=find_evidence(k,keys,gid,gs[gid],records[gid],opts[gid],lex,r['title'],r['description'])
            if proof:arr.append(proof)
        pool=choose(arr);r['pool']=pool
        for item in pool:
            gid=item['g'];used.add(gid);(LUDO/'games'/(gid+'.md')).read_text()
    (ASTRA/'scripts/article-pool.json').write_text(json.dumps(scope,ensure_ascii=False,separators=(',',':')))
    meta={}
    for gid in sorted(gs):
        g=gs[gid]
        meta[gid]={'title':str(g['title']),'aka':[str(v) for v in g.get('aka',[])],'links':[{'url':str(l['url']),'best':bool(l.get('best')),'kind':l.get('kind','')} for l in g['links'] if l.get('url')]}
    (ASTRA/'scripts/source-links.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':')))
    print(len(scope),len(used),'fewer than five evidence sources',sum(len(r['pool'])<min(5,r['count']) for r in scope.values()))
if __name__=='__main__':make()


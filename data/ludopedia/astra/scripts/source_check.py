"""Identity-check opened pages and choose replacement URLs from the game, if needed."""
import gzip,json,re,sys,unicodedata
from collections import defaultdict
from urllib.parse import urlsplit,unquote
from corpus import ASTRA
HERE=ASTRA/'scripts'
def load_json(name):
    path=HERE/name
    if path.exists():return json.loads(path.read_text())
    with gzip.open(str(path)+'.gz','rt',encoding='utf-8') as f:return json.load(f)
def checks():
    r={}
    for l in (HERE/'link-checks.jsonl').read_text().splitlines():
        if l:
            a=json.loads(l);r[a[0]]=a
    return r
def norm(s):
    s=unicodedata.normalize('NFKD',str(s).lower()).replace('_',' ').replace('&',' and ')
    return ' '.join(re.findall(r'[\w]+',re.sub(r'[\u0300-\u036f]','',s).replace('_',' ')))
def eligible(url):
    return url.startswith(('https://','http://')) and not re.search(r'/search[/?]|search_query=|[?&]search=|/results\?|/wiki/(?:special:search|category:)|/geeksearch|google\.[^/]+/search|duckduckgo',url,re.I)
STOP=set('the a and of in on game games video edition series online play free official wiki wikipedia steam videogame web puzzle puzzles digital board app plus original collection for by with at ii ios windows android family'.split())
def identity(gid,g,page):
    url,ok,title=page[:3]
    if not ok or not eligible(url):return False
    if re.search(r'verification$|captcha|sign in to|verify you are human|domain for sale|access denied|checking your browser|just a moment|blocked|403 forbidden|error 404|page not found|no such app|buy this domain|steam community :: error|steam error',title,re.I):return False
    if len(page)>4 and gid in page[4]:return True
    aliases=[gid.split('/')[-1],g['title'],*g['aka']]
    aliases+=[part for a in aliases[1:] for part in re.split(r'\s+\+\s+|\s+і\s+|\s+/\s+|\s+—\s+|\s*\(|\s*\)|\s*:\s+',a) if len(part)>2]
    approved={'ice-sliding-puzzles':['Inertia'],'line-games':['Tic-tac-toe'],'chess-rule-twists':['Duck Chess'],'dark-chess-kriegspiel':['Fog Of War - Chess'],'panel-de-pon':['Puzzle League'],'water-sort':['Sorting Balls and Water'],'geister':['Good & Bad Ghosts'],'tron-light-cycles':['Tron (video game)'],'rpg-dungeon-puzzle-rooms':['Lufia II'],'sliding-tile-permutation':['15 puzzle'],'taiji-witness-panels':['The Witness'],'heroquest-space-hulk':['HeroQuest'],'cascadia-calico':['Cascadia'],'codingame-soak-overflow':['SoakOverflow']}
    aliases+=approved.get(gid.split('/')[-1],[])
    title_=' '+norm(title)+' '; body=' '+norm(page[3] if len(page)>3 else '')+' '
    for alias in aliases:
        a=norm(alias)
        if a and len(a)>=2 and (' '+a+' ' in title_ or (len(a)>=4 and ' '+a+' ' in body)):return True
        words=set(a.split())-STOP
        if len(words)>=2 and len(words & set(title_.split()))/len(words)>=.8:return True
    return False
def load_sources():
    data=load_json('source-links.json');logs=checks()
    overrides=HERE/'replacement-links.tsv'
    if overrides.exists():
        for l in overrides.read_text().splitlines():
            gid,u=l.split('\t')
            if gid in data:data[gid]['links'].append({'url':u,'kind':'editorial'})
    reviewed=dict(l.split('\t') for l in (HERE/'reviewed-links.tsv').read_text().splitlines())
    reject_external={'hidden-deduction/depth-charge','pencil-logic/mirror-block','pencil-logic/rectangle-slider','dig-gravity/pixel-miner','grid-platformer/midas','word-number/griddle-words','push-slide/watch-your-step-steed','falling-match/just-get-10','roguelike/harmless-7drl'}
    found={}
    for k,g in data.items():
        for l in sorted(g['links'],key=lambda l:not l.get('best')):
            u=l['url']
            if k in reject_external and l.get('kind')=='editorial':continue
            if u in logs and identity(k,g,logs[u]):
                found[k]=u;break
    for k,u in reviewed.items():
        if k in data and u in logs and logs[u][1]:found[k]=u
    return data,logs,found
def queue(mode='best'):
    data,logs,found=load_sources()
    ranked={}
    for k,g in data.items():
        if k in found:continue
        links=g['links']
        if mode=='best':links=[l for l in links if l.get('best')]
        else:
            links=sorted(links,key=lambda l:({'steam':0,'wiki':1,'official':2,'play':3}.get(l.get('kind'),4)))
        for l in links:
            u=l['url']
            if u not in logs and eligible(u):
                ranked[u]=None
                break
    return list(ranked)
if __name__=='__main__':
    if sys.argv[1]=='stats':
        data,logs,found=load_sources();print(len(data),len(logs),len(found))
    else:print(json.dumps(queue(sys.argv[1])))


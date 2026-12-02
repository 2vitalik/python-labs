"""Retrieve in-game evidence using glosses and a corpus-trained bilingual word index."""
from collections import Counter,defaultdict
import math,re,unicodedata
from evidence import UA, COIN, norm
from inspect_tail import quality
STOP=set('після перед один одна якщо коли тоді цього через лише усі інші ігор гра гравець гравця гри ігри його свій свою має між щоб для під або при від без про над так це поле поля клітина клітину клітини ігровий'.split())
ENGSTOP=set('on to by the a in with of for from at as per and or auto system mode item cell tile game player state one single multi'.split())
def stem(word):
    if len(word)<5 or word.isascii():return word
    for suf in ('еннями','аннями','ування','енням','анням','ового','еного','ення','ання','ість','ями','ами','ові','ого','ому','ими','ією','ою','ає','ує','ів','ах','их','ої','ій','на','ий','ий','я','а','о','у','ю','и','і','е'):
        if word.endswith(suf) and len(word)-len(suf)>=4:return word[:-len(suf)]
    return word
def tokens(text):
    return {stem(w) for w in norm(text).split() if len(w)>2 and w not in STOP and w not in ENGSTOP}
def words(t):
    return set(t.lstrip('+').replace('_','-').split('-'))-ENGSTOP
def natural(s):
    s=re.sub(r'\[([^\]]+)\]\((?:[^()]|\([^()]*\))*\)',r'\1',s)
    s=re.sub(r'\*\*|__','',s).strip(' |*-\t')
    s=COIN.sub('',s)
    return s.strip(' ·—:.')
def parts_game(g):
    ss=g['sections']; out=[]
    for sec in ('course','entities','controls','features','ui','rules','field','essence','variations','proposals'):
        for line in ss.get(sec,'').splitlines():
            if not line or '(?)' in line or line.startswith(('#','|---','| ---')): continue
            if sec=='entities':
                cols=[v.strip() for v in line.strip('|').split('|')]
                if len(cols)<3:continue
                line=cols[0]+' — '+cols[-1]
            if sec=='rules':
                if 'custom' in line:
                    tips=re.findall(r'custom\s*:\s*«([^»]+)»',line)
                else:tips=[]
                tips+=re.findall(r'\s[—–]\s([^\n]{8,})',line)
                tips += [text for text in re.split(r'[;·]',line) if len(re.findall(r'[а-яіїєґ]{3,}',text,re.I))>=3 and not any(k in text for k in ('КОЛИ','ЯКЩО','ТО ','custom:'))]
                if not tips:continue
                items=tips
            else:
                items=re.split(r'(?<=[.!?])\s+(?=[А-ЯІЄЇA-Z])|;\s+(?=[А-ЯІЄЇ])',line)
            for item in items:
                s=natural(item)
                if not 6<=len(s)<=430 or not UA.search(s) or s.count('`')>8:continue
                if s.lower().startswith(('вісь ','вісь:','осі варіацій','родичі','переходи:','нема ','не перевір','як у ')):continue
                out.append((sec,s,tokens(s)))
    return out
class Lexicon:
    def __init__(self,summaries,cards):
        pairs=[(t,summary) for t,(summary,_,q) in summaries.items() if q>=5]
        pairs.extend((t,r['title']+' '+r.get('description','')[:160]) for t,r in cards.items())
        self.idf=Counter();eng=defaultdict(Counter); freq=Counter()
        for t,s in pairs:
            ts=tokens(s);self.idf.update(ts)
            for en in words(t):
                eng[en].update(ts);freq[en]+=1
        self.total=len(pairs);self.trans={}
        for en,co in eng.items():
            self.trans[en]=[w for w,n in sorted(co.items(),key=lambda p:-p[1]*self.weight(p[0])) if n>=2 and n/freq[en]>=.08 and UA.search(w)][:5]
    def weight(self,t):return math.log((self.total+1)/(self.idf[t]+1))
    def query(self,t,definition='',extra=''):
        raw=words(t)
        a={w:1 for w in tokens(definition)}
        for word in raw:
            if len(word)>2:a[word]=1.1
            for w in self.trans.get(word,[]):a.setdefault(w,.7)
        for w in tokens(extra):a[w]=max(1.3,a.get(w,0))
        return a
    def retrieve(self,options,query):
        best=None
        for sec,s,ts in options:
            joint=ts&query.keys()
            if not joint:continue
            score=sum(self.weight(w)*query[w] for w in joint)/max(1,len(ts)/15)**.5
            if sec in ('course','entities'): score*=1.10
            if sec in ('proposals','variations'):score*=.88
            if not best or score>best[0]:best=(score,sec,s)
        return best or (0,'','')


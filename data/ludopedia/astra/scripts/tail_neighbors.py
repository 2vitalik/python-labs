"""Rank whole-tail and active-catalog candidates without assigning editorial decisions."""
import csv
import math
import re
from collections import Counter, defaultdict
from functools import lru_cache
from heapq import nlargest

from check_tail_review import table
from corpus import ASTRA, ROOT, catalog, games, read_yaml
from language import Lexicon, parts_game, tokens

DIR = ASTRA / 'tail-review'
# Vocabulary shared by the game files, the raw labels and the reviewed descriptions.
CONCEPTS = {
    'push': 'push shove displace knockback штовх вштовх витісн зсув зсува посува просува',
    'insert': 'insert insertion вводить встав внос заходить входить входять',
    'lane': 'lane row column line смуг ряд стовп ліні',
    'edge': 'edge border край краю ребр меж кінця кінця країв крайнь',
    'drag': 'drag stroke протяг перетяг мазок штрих жест',
    'paint': 'paint mark fill shade зафарб познач фарбу мітку',
    'copy': 'copy same repeat однаков копію тойсам повтор',
    'bonus': 'optional bonus accolade необов додатков бонус відзнак другоряд',
    'objective': 'objective objectives goal goals mission завдан задач мета умова цілі',
    'hit': 'hit damage strike wound влуч удар пошкод ушкод поран',
    'location': 'allocation location coverage subsystem component частин системам відсік ділянк зоні',
    'table': 'table chart roll таблиц кидок кидка кубик',
    'reveal': 'reveal uncover expose відкрив розкр показ',
    'remove': 'erase remove clear delete зник вилуч прибир видал',
    'draw': 'draw deal добір добира тягн витяг',
    'rotate': 'rotate rotation оберт поворот',
    'route': 'route path шлях маршрут',
    'score': 'score points очки очок балів',
    'health': 'health hp здоров житт',
    'timer': 'timer countdown лічильник таймер відлік',
    'target': 'target ціль мішень',
    'adjacent': 'adjacent neighbor neighbour сусід прилег дотик',
}
NOISE = {'механіка','трапляється','варіант','файлах','зокрема','іграх','пропозиція','окремий','опис'}
PREFIXES = [(stem,group) for group,items in CONCEPTS.items() for stem in items.split()]

@lru_cache(maxsize=None)
def concepts(word):
    return [group for prefix,group in PREFIXES if word==prefix or
            (len(prefix)>=4 and word.startswith(prefix))]

def profile(fields):
    weights = {}
    for value,weight in fields:
        for word in tokens(value)-NOISE:
            weights[word] = max(weight, weights.get(word,0))
            for group in concepts(word):
                term=':'+group
                weights[term]=max(weight*.85,weights.get(term,0))
    terms=set(weights)
    for a,b in [('push','insert'),('push','edge'),('drag','paint'),('bonus','objective'),('hit','table')]:
        if ':'+a in terms and ':'+b in terms:
            weights[a+'~'+b]=5
    return weights

def collect():
    rows=table(DIR/'queue.tsv')
    clusters={c['id']:c for c in read_yaml(ASTRA/'clusters.yaml') if c['kind']=='card'}
    reviewed=read_yaml(DIR/'reviewed-aliases.yaml')
    signed={c['id']:c for c in read_yaml(DIR/'reviewed-clusters.yaml')}
    catalog_rows=catalog(ROOT/'data/catalog/tasks.yaml')
    gs=games()
    lex=Lexicon({r['тег']:(r['рядок із гри'],r['гра'],5) for r in rows if 'Пропозиція «' not in r['рядок із гри']},catalog_rows)
    @lru_cache(maxsize=None)
    def passages(gid):
        return parts_game(gs[gid])
    names={}
    documents={}
    excerpts={}
    for r in rows:
        key=r['тег']
        base=clusters[r['початковий кластер']]
        desc=r['рядок із гри']
        gid=r['гра']
        body_fields=[]
        if not desc or 'Пропозиція «' in desc:
            label=re.compile(re.escape(chr(96)+key+chr(96))+r'\s*[:—-]?\s*«([^»\n]+)»')
            for section,body in gs[gid]['sections'].items():
                match=label.search(body)
                if match:
                    source=match.group(1)
                    score=1
                    break
            else:
                score,section,source=lex.retrieve(passages(gid),lex.query(key))
            excerpts[key]=(gid,section,source)
            desc=source if score>0 else ''
        else:
            score,_,source=lex.retrieve(passages(gid),lex.query(key,desc))
            if score>0:body_fields.append((source,1.6))
        canonical=reviewed.get(key,base['id'])
        corr=signed.get(canonical,base)
        names[key]=canonical
        documents[key]=profile(body_fields+[(key,3.5),(canonical,3.0),(desc,2.8),(corr['name_ua'],2.5),(corr['definition'],1.2)])
    for key,card in catalog_rows.items():
        if card.get('status','active')!='active':continue
        names[key]=key
        documents[key]=profile([(key,3.5),(card['title'],3),(card.get('description') or '',2)])
    return rows,documents,names,excerpts

def build():
    rows,docs,names,excerpts=collect()
    frequency=Counter(t for words in docs.values() for t in words)
    postings=defaultdict(list)
    for key,words in docs.items():
        vector={t:w*math.log1p(len(docs)/(1+frequency[t])) for t,w in words.items() if frequency[t]<len(docs)*.22}
        length=math.sqrt(sum(w*w for w in vector.values())) or 1
        docs[key]={t:w/length for t,w in vector.items()}
        for t,w in docs[key].items():postings[t].append((key,w))
    local=defaultdict(set)
    for r in rows:local[r['гра']].add(r['тег'])
    temp=DIR/'neighbors.tmp'
    with temp.open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['купка','номер','тег','кандидати за подібністю'])
        for r in rows:
            key=r['тег'];scores=defaultdict(float)
            for t,w in docs[key].items():
                for other,v in postings[t]:scores[other]+=v*w
            for related in local[r['гра']]:scores[related]+=.012
            pool=nlargest(220,scores,key=lambda k:(scores[k],k))
            pool.extend(nlargest(4,(k for k in scores if not k.startswith('+')),key=scores.get))
            chosen=[]
            used={names[key]}
            for catalog_only,limit in [(False,8),(True,10),(False,10)]:
                for k in pool:
                    if len(chosen)>=limit:break
                    if names[k] in used or (catalog_only and k.startswith('+')):continue
                    chosen.append(k);used.add(names[k])
            assert 5<=len(chosen)<=10,(key,chosen)
            writer.writerow([r['купка'],r['номер'],key,' '.join(chosen)])
    temp.replace(DIR/'neighbors.tsv')
    with (DIR/'neighbors-source.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['тег','гра','секція для читання','уривок із гри'])
        for key,record in excerpts.items():writer.writerow([key,*record])

if __name__=='__main__':build()

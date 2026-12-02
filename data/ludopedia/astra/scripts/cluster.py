"""Conservative canonicalization from local descriptions, with traceable decisions."""
import json,re
from collections import defaultdict,Counter
from corpus import *
from evidence import *
from inspect_tail import summaries,quality
from language import *
from difflib import SequenceMatcher

def canon(t):return re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
def decision_table():
    decisions={};titles={};verdicts={}
    for line in (ASTRA/'scripts/decisions.tsv').read_text().splitlines():
        if not line or line.startswith('#'):continue
        key,v,alts,title=line.split('|');titles[key]=title
        verdicts[key]=('same-as:'+key if v=='same' else v)
        for member in {key,*alts.split()}:decisions['+'+member]=key
    for line in (ASTRA/'scripts/equivalents.txt').read_text().splitlines():
        key,*members=line.split()
        for member in [key]+members:decisions['+'+member]=key
    return decisions,titles,verdicts

def bid(s):
    return re.sub(r'(?<=\w)[’ʼ\'](?=\w)','',s.lower())
def headname(s):
    return re.sub(r'\s+',' ',s).strip(' .—·:;')
def sentence(s):
    s=headname(s)
    return s[:1].upper()+s[1:]+('.' if s and s[-1] not in '.!?»' else '')
def evidence_name(t, sm, cards, idx, rec, gs, lex, options):
    title,gid,q=sm[t]
    if q>=2 and UA.search(title):return headname(title),gid,'мапа',q
    # Another typed vocabulary entry in the same file often has the missing gloss.
    for gid in sorted(idx[t]):
        for line in gs[gid]['sections'].get('proposals','').splitlines():
            if re.search(r'\+(?:card|feature|role|ui|window|effect|trigger|cond):'+re.escape(t[1:])+r'\b',line) and ' — ' in line:
                label=natural(line.split(' — ',1)[1])
                if UA.search(label) and 4<len(label)<190 and line.count('\x60')<=3 and not re.search(r'мап[ауі] на каталог|див\.|у корпусі|в корпусі|цікавинки',label,re.I) and '(?)' not in line:return label,gid,'пропозиція',4
    best=(0,'','','')
    for gid in sorted(idx[t]):
        score,sec,s=lex.retrieve(options[gid],lex.query(t,title if q>0 else ''))
        if score>best[0]:best=(score,sec,s,gid)
    if best[0]>10 and not re.search(r'мап[ауі] на каталог|див\.|^\+|\.md|у корпусі|в корпусі', best[2],re.I):
        val=re.sub(r'^\+?\w*:[a-z_-]+[^( ]*\s*—\s*','',best[2].strip('`'))
        return val,best[3],'контекст',0
    if t[1:] in cards:return cards[t[1:]]['title'],gid,'каталог',0
    if title and q>0 and UA.search(title):return title,gid,'контекст',0
    return f'Пропозиція «{t[1:]}»',gid,'шапка',-1

def pick_zone(raw, known):
    aliases={'board/field':'field/grid','field/terrain':'entities/interact','field/topology':'field/grid','game-logic/modes':'game-logic/difficulty','interface/ui':'interface/hud','interface/windows':'interface/menus','field/render':'interface/render','levels/map':'levels/progression','board/geometry':'field/grid','game-logic/turn':'game-logic/opponent'}
    return raw if raw in known else aliases.get(raw,'')
def build():
    gs=games();idx=by_tag(gs);cards=catalog(ROOT/'data/catalog/tasks.yaml')
    rs={k:map_records(v) for k,v in gs.items()}; opts={k:parts_game(v) for k,v in gs.items()}
    sm=summaries(gs,idx,rs);lex=Lexicon(sm,cards)
    tags=sorted(sm,key=lambda t:(-len(idx[t]),t)); d,titles,verdicts=decision_table()
    extra_labels=dict(line.split('\t',1) for f in ('labels.tsv','frequent-names.tsv') for line in (ASTRA/'scripts'/f).read_text().splitlines())
    names={t:evidence_name(t,sm,cards,idx,rs,gs,lex,opts) for t in tags}
    groups=defaultdict(list); aliases={}; evidence={}; prior=defaultdict(list)
    signatures={}
    labels=defaultdict(set)
    for key,c in cards.items():
        labels[norm(c['title'])].add(key)
    for t in tags:
        label,gid,origin,q=names[t]; normalized=norm(bid(label))
        raw=canon(t); key=d.get(t,raw); reason='окремий опис'
        if t in d:reason='редакторське зіставлення'
        elif raw in cards:reason='ідентифікатор каталогу'
        elif q>=5 and len(normalized)>=12 and len(labels[normalized])==1:
            key=next(iter(labels[normalized]));reason='точна українська назва картки'
        elif q>=5:
            # Compare explicit Ukrainian glosses. Lexical resemblance of IDs alone never merges tags.
            if normalized in signatures and len(normalized)>=14 and len(normalized.split())>=3:
                key=signatures[normalized];reason='тотожний український опис'
            else:
                sig=tokens(bid(label)); en=words(t)
                possibles=set(x for w in sorted(sig,key=lambda w:-lex.weight(w))[:2] for x in prior[w]) if len(sig)>=3 else set()
                for other in sorted(possibles,key=lambda x:(-len(idx[x]),x)):
                    otherlabel=names[other][0]; os=tokens(bid(otherlabel))
                    if (len(sig&os)>=3 and len(sig&os)/len(sig|os)>=.8 and
                        (en&words(other) or len(sig&os)>=5) and
                        SequenceMatcher(None,normalized,norm(bid(otherlabel))).ratio()>=.87):
                        key=aliases[other];reason='збіг дії та формулювання у двох мапах';break
        # Preserve a rare non-kebab raw spelling as an independent ID if its context differs.
        if raw!=t[1:] and key in groups and reason=='окремий опис' and names[groups[key][0]][0]!=label:
            key+='-alternative'
        groups[key].append(t);aliases[t]=key;evidence[t]=(gid,origin,reason,label)
        if q>=5:
            signatures.setdefault(normalized,key)
            for w in tokens(bid(label)):prior[w].append(t)
    known={c['zone'] for c in cards.values()}
    clusters=[];props={};rows_by_id={}
    drafts=catalog(LUDO/'analysis/03-cards-draft.yaml')
    zone_vocab=[(tokens(c['title']),k,c['zone']) for k,c in cards.items() if c['zone'].split('/')[0] in {'entities','game-logic','field','levels','interface'}]
    for key,ts in sorted(groups.items(),key=lambda p:(-len(shortlist(p[1],idx,gs)),p[0])):
        gids=shortlist(ts,idx,gs); rr=[r for t in ts for k in idx[t] for r in rs[k].get(t,[]) if r[0] in ('catalog_map','course')]
        tag=max(ts,key=lambda t:(names[t][3]>=5,len(idx[t]),names[t][3]))
        src=names[tag];name=extra_labels.get(key) or titles.get(key) or src[0]; verdict=verdicts.get(key)
        if key in cards and not verdict:verdict='same-as:'+key
        if not verdict:
            # A directly stated parameter of a named card is stronger evidence than a related title.
            parents=set()
            for r in rr:
                if len(re.findall(r'\x60\+[a-z0-9-]+\x60',r[5]))!=1:continue
                m=re.search(r'(?:дитина|варіант)\s+\x60([a-z][a-z0-9-]+)\x60',r[5])
                if m and m[1] in cards and re.search(r'слот.{0,3}\{',r[5]):parents.add(m[1])
            if len(parents)==1:verdict='variant-of:'+parents.pop()
        if not verdict or verdict=='new':verdict='new' if len(gids)>=3 else 'rare'
        if verdict.startswith('same-as:'):
            base=cards[verdict.split(':',1)[1]];name=base['title'];definition=base.get('description') or name
        else:
            definition=name
            preferred=sorted((r for r in rr if r[1] and r[1]!=name and UA.search(r[1]) and quality(r)>=8),key=lambda r:-quality(r))
            if key in drafts and drafts[key].get('description') and src[3]<5:definition=drafts[key]['description']
            elif preferred and (key in titles or src[2]=='мапа'):
                definition=sentence(name)+' У файлах ігор трапляється, зокрема, такий варіант — «'+preferred[0][1]+'».'
            if src[2]=='шапка' and key not in titles:definition=sentence(name)+' У шапці гри стоїть цей тег. Окремого пояснення автор не залишив.'
        if len(name)>120:name=re.split(r'\s[—·]\s|;|\. ',name)[0]
        if len(name)>120:name=' '.join(name[:116].split()[:-1])+'…'
        zones=Counter(z for r in rr if (z:=pick_zone(r[3],known)))
        coins=Counter({k:v for k,v in prices(rs,ts,gids).items()})
        zone=zones.most_common(1)[0][0] if zones else drafts.get(key,{}).get('zone','')
        if not zone: # Use a known subzone of a card with a gloss in the same semantic field.
            name_words=tokens(name)
            overlaps=[(sum(lex.weight(w) for w in name_words&ws),k,z) for ws,k,z in zone_vocab]
            zone=max(overlaps)[2] if max(overlaps)[0]>0 else 'entities/interact'
        coin=coins.most_common(1)[0][0] if coins else drafts.get(key,{}).get('coin','') or 'tin'
        props[key]=(zone,coin,bool(zones),bool(coins))
        # Proof example first, followed by games from other families.
        ordered=list(dict.fromkeys([src[1]]+sorted(gids)))
        selected=list({k.split('/')[0]:k for k in reversed(ordered)}.values())[::-1]
        examples=list(dict.fromkeys([src[1]]+selected+ordered))[:3]
        obj={'id':key,'kind':'card','name_ua':name,'definition':sentence(definition),'verdict':verdict,'sure':bool((key in titles or src[3]>=5) and src[2]!='шапка' and (len(ts)==1 or all(names[t][3]>=5 or t in d for t in ts))),'games':len(gids),'members':sorted(ts),'examples':examples}
        if key == "phase-transition":
            obj.update(name_ua="Перехід між фазами", definition="Тег позначає фазовий перехід матеріалу в сімох симуляторах і зміну дозволених ходів між фазами партії у трьох настільних іграх.", sure=False)
        if key == "town-builder":
            obj.update(name_ua='Розбудова міста або бази', definition='Гравець додає постійні будівлі. У містобудівних іграх це основна дія, а в іграх із походами базу розширюють між забігами.', sure=False)
        clusters.append(obj);rows_by_id[key]=obj
    assert set(aliases)=={t for t in idx if t.startswith('+')}
    assert all(set(c['examples'])<=shortlist(c['members'],idx,gs) for c in clusters)
    output_clusters(clusters,aliases,evidence,props)
    return clusters,aliases,props
def output_clusters(clusters,aliases,evidence,props):
    def j(x):return json.dumps(x,ensure_ascii=False)
    # JSON scalars and flow collections are a subset of YAML; quote arbitrary game text.
    old={c['id']:c for c in read_yaml(ASTRA/'clusters.yaml')} if (ASTRA/'clusters.yaml').exists() else {}
    with (ASTRA/'clusters.yaml').open('w') as f:
        for c in clusters:
            for i,(k,v) in enumerate(c.items()):print(('- ' if i==0 else '  ')+k+': '+j(v),file=f)
            if old.get(c['id'])!=c:ledger(c['id'],'2','кластер',c['games'])
    (ASTRA/'aliases.yaml').write_text(''.join(f'{j(t)}: {key}\n' for t,key in sorted(aliases.items())))
    with (ASTRA/'mechanic-evidence.tsv').open('w') as f:
        print('тег','кластер','гра','секція','підстава','опис із гри',sep='\t',file=f)
        for t,k in sorted(aliases.items()):print(t,k,*[str(s).replace('\t',' ').replace('\n',' ') for s in evidence[t]],sep='\t',file=f)
    (ASTRA/'scripts/estimates.tsv').write_text(''.join(f'{k}\t{z}\t{c}\t{int(ze)}\t{int(ce)}\n' for k,(z,c,ze,ce) in props.items()))
if __name__=='__main__':build()


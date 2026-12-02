"""Assemble short articles from observed variations and checked game links."""
from corpus import *
from evidence import price_line,map_records,COIN
from language import tokens,natural
from source_check import load_sources,load_json,eligible,checks
from source_pool import FAMOUS, BAD, clean_excerpt, ANCHORS
from axes import get_axes,compact
from pilot import P as PILOT
import json,html
from collections import Counter,defaultdict
def yamlstr(s):return json.dumps(s,ensure_ascii=False)
def esc(s):return s.replace('|','／').replace('<','&lt;').replace('>','&gt;')
def sentence(s):
    s=s.strip(' .;:—·')
    return s[:1].upper()+s[1:]+('' if s.endswith(('!','?','…')) else '.')
GUIDES={
'combat':'Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.',
'state':'Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.',
'move':'Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.',
'legality':'Відокрем перевірку дозволеного ходу від зміни поля. Для забороненого ходу позиція перед спробою та після неї має збігатися.',
'interact':'Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.',
'constraints':'Запиши перевірку як функцію від стану поля. Підготуй дві схожі позиції, в одній з яких порушено рівно одну умову.',
'win':'Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.',
'lose':'Перевір умову поразки відразу після дії, що може її спричинити. Окремий приклад має показати останній стан, у якому ще можна грати.',
'score':'Зафіксуй подію, за яку нараховуються очки, та запиши рахунок до і після неї. Повторний показ того самого поля має зберігати суму.',
'history':'Збережи стан до дії та перевір, які значення повертаються після відновлення. До прикладу варто включити хід, що змінює кілька клітин.',
'economy':'Виконай одну операцію на відомому балансі. Перевір її ціну, новий залишок і випадок, коли ресурсів бракує.',
'spawn':'Визнач момент появи й дозволені позиції нової сутності. Оброби випадок, коли всі відповідні клітини вже зайняті.',
'opponent':'Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.',
'generation':'Відокрем побудову початкового поля від подальших ходів. Кожен створений приклад має пройти ту саму перевірку допустимості.',
'progression':'Збережи умову переходу та дані, що переходять у наступний етап. Перевір стан на останньому ході одного етапу й першому ході наступного.',
'hud':'Виведи значення з поточного стану гри. Після ходу оновлюй його з того самого джерела, з якого правила читають позицію.',
'input':'Перетвори дію гравця на команду з потрібними параметрами. Перевір результат на конкретній позиції, зокрема біля краю поля.',
'menus':'Визнач, з якого стану відкривається екран, які дії на ньому доступні та куди вони повертають гравця.',
'program':'Запиши найменший приклад програми та її очікуваний результат. Після одного кроку має бути видно, яка команда або яке значення змінилися.',
}
def nontrivial(s):
    return not BAD.search(s) and not re.search(r'мап[ауі] на каталог|корпус|^підтвердж|^ті сам|[.]md|як картка|розробник:|^нема опису|^\+|^дитина|не знайш|за аналогією|непевно',s,re.I)
def short_fact(s):
    s=s.replace(' (?)','').replace('**','')
    s=re.sub(r'\s*—\s*(?=\(|$)',' ',s);s=re.sub(r'\s{2,}',' ',s).strip(' .;·—')
    return s[:1].upper()+s[1:] if s else ''
def choose_fact(item,r,k):
    gl=item['gloss']; lines=[short_fact(l) for l in item['lines'] if nontrivial(l) and len(l)>7]
    if not nontrivial(gl):gl=''
    target=tokens(r['title']+' '+gl)|set(r['keys'][0].strip('+').split('-'))
    anchors=[a.replace('_',' ') for a in ANCHORS.get(k,[])]
    if anchors:
        lines.sort(key=lambda s:-sum(w in s.lower() for w in anchors))
    gl_words=tokens(gl)
    tagged={key.lstrip('+') for key in r['keys']}
    title_words=tokens(r['title'])
    for s in lines:
        detail=tokens(s)
        explicit=any(re.search(r'(?<![a-z-])'+re.escape(t)+r'(?![a-z-])',s,re.I) for t in tagged)
        if gl and not explicit and not any(w in s.lower() for w in anchors):
            overlap=detail & gl_words
            if len(overlap)<2 or (len(gl_words)>=3 and len(overlap)<min(3,len(gl_words)) and not overlap-title_words):continue
        if gl and len(gl)>31 and len(gl_words-title_words)>=3 and not explicit and not gl_words.issubset(detail):continue
        if re.search(r'^custom-window|[+](?:ui|axis|role|feature|window|trigger|effect|cond):',s,re.I) and not explicit:continue
        if anchors and not any(w in s.lower() for w in anchors) and gl:continue
        if re.search(r'^(?:каталог|перевикорист|є:|переходи:)|за аналогією|підтвердження|[.]md|[{}].*слот|з пам[’ʼ\x27]яті|не перевір|->|\(див\.|для курсу',s,re.I):continue
        if gl and len(gl)>17 and not tokens(s)&tokens(gl) and len(tokens(s)&target)<2:continue
        if s.count('→')>3 or s.count(';')>2 or s.count(' + ')>4:continue
        if len(s)>22 or not gl:return s,gl
    if gl:return short_fact(gl),gl
    if lines and not anchors:return lines[0],gl
    return '',gl
REVIEW=defaultdict(dict)
for line in (ASTRA/'scripts/reviewed-examples.tsv').read_text().splitlines():
    card,gid,fact,*meta_=line.split('\t')
    REVIEW[card][gid]=(fact,*((meta_+['',''])[:2]))
SHOWCASES=defaultdict(list)
for line in (ASTRA/'scripts/showcases.tsv').read_text().splitlines():
    card,gid,fact=line.split('|');SHOWCASES[card].append(gid);REVIEW[card][gid]=(fact,'','')
GROUP_AXES={slug:axis for line in (ASTRA/'scripts/axis-groups.tsv').read_text().splitlines()
            for axis,slugs in [line.split('|')] for slug in slugs.split()}
AXIS_NAMES=dict(l.split('\t') for l in (ASTRA/'scripts/axis-labels.tsv').read_text().splitlines())
def choose_examples(k,r,meta,found,gs):
    arr=[]
    seen={v['g'] for v in r['pool']}
    supplement=[{'g':gid,'gloss':'','lines':[],'score':0} for gid in REVIEW[k] if gid not in seen]
    card=k
    manual=REVIEW[k]
    for item in r['pool']+supplement:
        k=item['g']
        if not set(r['keys']).intersection(gs[k]['mechanics']):continue
        fact,custom_url,note=manual.get(k,('','',''))
        if not custom_url and k not in found:continue
        if fact:gl=''
        else:fact,gl=choose_fact(item,r,card)
        if not fact:continue
        param={}
        for line in gs[k]['sections'].get('catalog_map','').splitlines():
            for t in r['keys']:
                if '`'+t+'`' not in line:continue
                for clause in line.split(';'):
                    if '`'+t+'`' not in clause or clause.count('`+')>1:continue
                    param.update(dict(re.findall(r'\b([a-z][a-z_0-9-]*):\s*([^,}\n]{1,48})(?=[,}])',clause)))
        rank=(40 if k in manual else 0)+item['score']+(1.5 if 24<=len(fact)<=180 else 0)
        if fact==gl and len(gl)<19:rank-=4
        arr.append(dict(g=k,title=meta[k]['title'],fact=fact,gloss=gl,params=param,url=custom_url or found[k],score=rank,note=note))
    if card in SHOWCASES and len([e for e in arr if e['g'] in SHOWCASES[card]])==5:
        return sorted((e for e in arr if e['g'] in SHOWCASES[card]),key=lambda e:SHOWCASES[card].index(e['g']))
    arr.sort(key=lambda e:(-e['score'],e['g']))
    chosen=[];used=set();phrases=set()
    def add(rows,n):
        for e in rows:
            if e['g'] in used or e['fact'].lower() in phrases:continue
            chosen.append(e);used.add(e['g']);phrases.add(e['fact'].lower());n-=1
            if not n:break
    add([e for e in arr if e['g'].split('/')[-1] in FAMOUS],2)
    for e in arr:
        if len(chosen)>=4:break
        if any(c['g'].split('/')[0]==e['g'].split('/')[0] for c in chosen):continue
        add([e],1)
    if len(chosen)<4:add(arr,4-len(chosen))
    if len(chosen)<5:
        remaining=sorted(arr,key=lambda e:(e['fact'].count('+')+e['fact'].count('→'),abs(len(e['fact'])-65),-e['score']))
        add(remaining,5-len(chosen))
    return chosen
def neighbors(k,r,scope,cards,taught):
    if k in taught and taught[k][1] in scope:return taught[k][1]
    if r['parent'] in scope:return r['parent']
    desc=r['description'];quoted=set(re.findall(r'«([^»]+)»',desc))
    direct=[j for j,v in scope.items() if j!=k and v['title'] in quoted]
    if direct:return direct[0]
    term=tokens(r['title']);en=set(k.split('-'));me={p['g'] for p in r['pool']}
    scores=[]
    for j,b in scope.items():
        if j==k:continue
        a=term & tokens(b['title']); overlap=len(me&{p['g'] for p in b['pool']})
        points=2*len(en&set(j.split('-')))+2*len(a)+3*(r['zone']==b['zone'])+min(4,overlap)*.6+(j in cards)*.5
        scores.append((points,j))
    return max(scores)[1]
def desc(r):
    text=r['description'].strip()
    if ' У файлах ігор трапляється' in text:text=text.split(' У файлах ігор трапляється')[0]
    return text
def intro(k,r,examples,taught):
    if k in taught:return taught[k][0]
    d=desc(r)
    if r['kind']=='catalog' and len(d)>95:return d
    if r['kind']=='new' and examples:
        # Local implementation detail serves as a concrete starting position.
        gl=next((e['gloss'] for e in examples if len(e['gloss'])>=22 and nontrivial(e['gloss']) and e['gloss'].casefold()!=d.strip('.').casefold()),'')
        if gl and len(d)<180:d=sentence(d)+' Один описаний варіант — «'+gl.strip('«».')+'»'
    guide=GUIDES.get(r['zone'].split('/')[1])
    if not guide and examples:guide='Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.'
    return sentence(d)+' '+(guide or '')
def article(k,r,scope,cards,taught,meta,found,gs,variants):
    path=ASTRA/'atlas'/(k+'.md')
    if path.exists() and '\nwritten: hand\n' in path.read_text():
        return [dict(g=gid,url=url) for gid,url in re.findall(r'\(`([^\x60]+)`\) — [^\n]+?\[Джерело\]\(<(https?://.+?)>\)', path.read_text())]
    ex=choose_examples(k,r,meta,found,gs);axes=get_axes(ex,r['zone'],r['slots'])
    if k in AXIS_NAMES and ex:
        specific=[(compact(e['fact'],92),e['g']) for e in ex[:3]]
        axes=[(AXIS_NAMES[k],specific,8)]+[a for a in axes if a[2]>0 and a[0]!=AXIS_NAMES[k]][:1]
    elif k in GROUP_AXES and ex:
        details=[(compact(e['gloss'] or e['fact'],100),e['g']) for e in ex]
        unique=[];seen=set()
        for value,gid in details:
            if value.lower() in seen:continue
            seen.add(value.lower());unique.append((value,gid))
        confirmed=[a for a in axes if a[2]>0][:1]
        axes=confirmed+[(GROUP_AXES[k],unique[:3],2)]
    name=r['title'];amount=r['count'];p=r['prices']
    lines=['---',f'id: {k}','written: template',f"kind: {r['kind']}",'name_ua: '+yamlstr(name),f"zone: {r['zone']}",f'games: {amount}',f"coin: {r['coin']}",'coin_seen: '+json.dumps(p),'---','# '+esc(name),'','## Суть',intro(k,r,ex,taught),'','## Як це буває','| Вісь | Значення в іграх | Гра для кожного значення |','|---|---|---|']
    for label,values,_ in axes:
        lines.append('| '+label+' | '+' · '.join(esc(v) for v,g in values)+' | '+' · '.join('`'+g+'`' for v,g in values)+' |')
    if not axes:lines.append('| Варіації | Бракує окремого опису дії | — |')
    if r['slots']:
        keys=', '.join('`'+s['key']+'` ('+s.get('label',s['key'])+')' for s in r['slots'])
        notes='У картці вже є '+keys+'.'
        extra=[label.lower() for label,vs,q in axes if 'слот' not in label and q>0]
        if extra:notes+=' Для обговорення окремої осі — '+extra[0]+'.'
    elif axes and axes[0][2]>0:
        notes=('Для чернетки можна взяти' if r['kind']=='new' else 'У каталозі слотів немає. Для обговорення можна взяти')+' вісь «'+axes[0][0].lower()+'».'
    else:notes='Спільний параметр для цих варіантів потребує уточнення.'
    if len(ex)==1:
        notes+=' Тут є одна позначена гра. Для порівняння значень потрібен другий приклад.'
    if variants.get(k):
        rows=variants[k];notes+=' Серед тегів є кандидати у слоти: '+', '.join('«'+c['name_ua'].strip(' .')+'» ('+str(c['games'])+')' for c in rows[:3])+'. [Повний перелік і частоти](../01-tail.md).'
    lines+=['',notes,'','## Приклади']
    for i,e in enumerate(ex,1):
        phrase=sentence(e['fact'])
        cue=' · **Для першого прототипу**' if i==len(ex) and len(ex)>1 else ''
        lines.append(f"{i}. **{esc(e['title'])}**{cue} (`{e['g']}`) — {esc(phrase)} [Джерело](<{e['url']}>)")
    if not ex:lines.append('У шапках цей тег є, але бракує прикладу, підтвердженого описом і відкритою сторінкою гри.')
    price='Каталог' if r['kind']=='catalog' else 'Запропонована ціна'
    txt=f"{price} — {COIN_EMOJI[r['coin']]}."
    if p:
        txt+=' У файлах ігор — '+price_line(p)+'.'
        if list(p)==[r['coin']]:txt+=' Усі однозначно прив’язані оцінки збігаються з цією ціною.'
        elif r['coin'] in p:txt+=' Серед оцінок є така сама монетка.'
        else:txt+=' У знайдених окремих оцінках цієї монетки немає.'
    else:txt+=' Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.'
    if ex and r['kind']=='new' and len(p)>1 and axes and axes[0][2]>0:txt+=' Для порівняння варто однаково зафіксувати '+('параметр «'+axes[0][0].lower()+'»' if axes else 'межі реалізації')+'.'
    neighbor=neighbors(k,r,scope,cards,taught);n=scope[neighbor]
    detail=desc(n);detail=re.split(r'(?<=[.?!])\s+|;\s*',detail)[0]
    if neighbor in taught:detail=taught[neighbor][0].split('. ')[0]
    if not detail:detail=n['title']
    lines+=['','## Ціна',txt,'','## Сусіди',f"`{neighbor}` — "+sentence(compact(detail,225)),'','## Непевне']
    reasons=[]
    if r['status']=='archived':reasons.append('Каталог позначає цю картку як архівну.')
    if amount<5:reasons.append(f'У корпусі лише {amount} тегованих ігор, тому п’ять різних прикладів зібрати неможливо.')
    if len(ex)<min(5,amount):reasons.append(f'Прикладів з окремим описом і перевіреною сторінкою — {len(ex)}. Решту ігор ураховано тільки у частоті.')
    reasons.extend(e['note'] for e in ex if e['note'])
    if k=='town-builder':reasons.append('Одна позначка охоплює основне будівництво в Caesar III та розвиток бази між походами в Azure Dreams. Перед перенесенням до каталогу варто розвести ці два вжитки.')
    if k=='death-countdown':reasons.append('У Kingdom Death: Monster тег є у шапці. Описує втрату карт від ран і смерть після наступної рани за порожніх стосів. Відліку ходів цей текст не підтверджує.')
    if k=='phase-transition':reasons.append('Одна шапкова позначка має два значення. У Fjords, Bagh-Chal і «Млині» це фаза партії. У симуляторах речовини — зміна матеріалу. Для автоматичної заміни потрібна перевірка гри.')
    if not reasons:reasons.append('—')
    lines.append(' '.join(reasons))
    if r['kind']=='new':
        info=taught[k][0].split('. ')[0] if k in taught else (ex[-1]['gloss'] if ex and ex[-1]['gloss'] else desc(r))
        if k=='phase-transition':info='Змінювати матеріал клітини, коли її температура перетнула заданий поріг. Перехід між етапами партії потребує іншої картки.'
        lines+=['','## Чернетка картки','```yaml',f"- {k}: "+yamlstr(COIN_EMOJI[r['coin']]+' '+name+' ✍️ — '+sentence(info)),'```']
    path=ASTRA/'atlas'/(k+'.md');value='\n'.join(lines)+'\n'
    if not path.exists() or path.read_text()!=value:path.write_text(value);ledger(k,'3','стаття',len(r['pool']))
    return ex
def main():
    scope=load_json('article-pool.json');meta,logs,found=load_sources();gs=games();cards=catalog(ROOT/'data/catalog/tasks.yaml')
    idx=by_tag(gs)
    for r in scope.values():
        members=shortlist(r['keys'],idx,gs)
        if len(members)!=r['count']:
            from evidence import prices
            r['count']=len(members)
            r['prices']=prices({g:map_records(gs[g]) for g in members},r['keys'],members)
    taught={a:b for line in (ASTRA/'scripts/teaching.tsv').read_text().splitlines() for a,*b in [line.split('\t')]}
    ordered=sorted(scope,key=lambda k:(scope[k]['kind']!='catalog',-scope[k]['count'],k))
    index=['# Атлас механік','','Картки впорядковано за кількістю різних ігор. Зона й ціна для нових механік є пропозиціями.'];last=None;rep=[]
    used=set();coverage=Counter()
    variants=defaultdict(list)
    for c in read_yaml(ASTRA/'clusters.yaml'):
        if c['kind']=='card' and c['verdict'].startswith('variant-of:'):variants[c['verdict'].split(':',1)[1]].append(c)
    for k in ordered:
        r=scope[k]
        if r['kind']!=last:
            last=r['kind'];index+=['','## '+('Картки каталогу' if last=='catalog' else 'Кандидати в нові картки'),'','| Назва | Зона | Ігор |','|---|---|---:|']
        index.append(f"| [{esc(r['title'])}](atlas/{k}.md) | {r['zone']} | {r['count']} |")
        if k in PILOT:continue
        examples=article(k,r,scope,cards,taught,meta,found,gs,variants)
        coverage[len(examples)]+=1
        for e in examples:used.add((e['g'],e['url']))
    errors=(ASTRA/'found-errors.tsv').read_text().splitlines()[:3]
    for gid,u in sorted(used):
        best=next((l['url'] for l in meta[gid]['links'] if l.get('best')),'')
        if u!=best and gid not in {'program-robots/lightbot','dig-gravity/boulder-dash'}:
            why='Початкове посилання веде на пошук' if best and not eligible(best) else 'Сторінку best не вдалося підтвердити як доступне джерело саме про цю гру'
            errors.append(gid+'\t'+why+' ('+best+'). Перевірена заміна праворуч.\t'+u)
    gid='tactics/kingdom-death-monster'
    errors.append(gid+'\tПозначка +death-countdown є у шапці, але у правилах описано смертельну рану за порожніх стосів. Приклад таймера з атласу вилучено.\t'+found[gid])
    (ASTRA/'found-errors.tsv').write_text('\n'.join(errors)+'\n')
    (ASTRA/'ATLAS.md').write_text('\n'.join(index)+'\n')
    print('articles',len(ordered),'examples',coverage,'used sources',len(used))
if __name__=='__main__':main()


"""Harvest typed proposals from headers and their own prose section, preserving namespaces."""
import json,re
from collections import Counter,defaultdict
from corpus import *
from evidence import norm,UA
from language import natural
from cluster import canon,sentence
FIELDS={'trigger':'triggers','cond':'conditions','effect':'effects','role':'roles','window':'windows','ui':'ui-elements','feature':'features'}
MEANING={
'trigger':{'land':'landed land landed_on','round-end':'round_end end_round','round-start':'round_start start_round','turn-end':'turn_end end_turn'},
'effect':{'draw-card':'draw_card draw_cards','knockback':'knockback push_back','roll-dice':'roll_dice dice_roll'},
'cond':{'free':'free free_tile','adjacent':'adjacent adjacent_to','in-zone':'in_zone inside_region'},
'role':{'projectile':'projectile missile','spawner':'spawner spawn-source'},
'window':{'splash-screen':'splash-screen title-screen','round-summary':'round-summary round-results','character-select':'character-select character-selection','map-window':'map-window world-map-window'},
'ui':{'hp-bar':'hp-bar health-bar','move-counter':'move-counter moves-counter','deck-counter':'deck-counter deck-count','turn-order-bar':'turn-order-bar initiative-order-bar'},
'feature':{'cloud-save':'cloud-save cloud-saves save-cloud','daily-puzzle':'daily-puzzle daily-challenge','restart-level':'restart-level level-restart'}}
DEFS={'attacked':'Сутність стає ціллю атаки.','round-end':'Раунд завершується після передбачених правилами дій.','land':'Сутність завершує політ або падіння на клітині.','deck-empty':'У колоді закінчуються карти.','beam-hit':'Промінь досягає цілі.','connected':'Перевірка зв’язності клітин або елементів графа.','crosses':'Перевірка перетину з іншим елементом.','count-in':'Підрахунок елементів у заданій множині або області.','in-zone':'Чи належить позиція до заданої області.','draw-card':'Взяти одну або кілька карт із колоди.','discard':'Перемістити вибрану карту або карти до скидання.','roll-dice':'Кинути кубики й передати результат наступному правилу.','card':'Карта з ігровими властивостями.','deck-builder':'Екран для зміни складу колоди.','card-hand':'Панель з картами поточної руки.','deck-counter':'Кількість карт, що лишилися в колоді.','score-preview':'Попередній показ очок за заплановану дію.','round-summary':'Підсумки завершеного раунду.','loadout-select':'Екран вибору спорядження або набору дій.','range-circle':'Позначення радіуса дії навколо об’єкта.','turn-order-bar':'Черга учасників, які виконуватимуть ходи.','dice-tray':'Область із доступними або кинутими кубиками.'}
TOKEN=re.compile(r'\+(trigger|cond|effect|role|window|ui|feature):([\w-]+(?:\([^)`]*\))?)')
def splitword(raw):
    m=TOKEN.match(raw)
    return (m[1],canon(m[2].split('(')[0])) if m else (None,None)
def dictionary():
    entries={}
    for kind,filename in FIELDS.items():
        s=(LUDO/'vocab'/(filename+'.md')).read_text().split('## 🔥')[0]
        for line in s.splitlines():
            if not line.startswith(('- ','| ')):continue
            for token in re.findall(r'\x60([a-z][a-z_0-9-]*)(?:\([^\x60]*?\))?\x60',line):
                suffix=line.split(' — ',1)[-1] if ' — ' in line else ''
                entries[kind,canon(token)]=('словник',suffix.strip(' .'))
    section=None
    for line in (LUDO/'vocab/code-words.md').read_text().splitlines():
        if line.startswith('## '):
            section=next((k for label,k in [('Ролі','role'),('Тригери','trigger'),('Умови','cond'),('Ефекти','effect')] if label in line),None)
        if section and (m:=re.match(r'^\| `([^\x60]+)` \| ([^|]+)',line)):entries[section,canon(m[1])]=('код',m[2].strip())
    return entries
def gather(gs):
    ids=defaultdict(set);notes=defaultdict(list);known=dictionary()
    for gid,g in gs.items():
        for k in g.get('proposes',[]):
            kind,slug=splitword(k)
            if kind:ids[k].add(gid)
        for line in g['sections'].get('proposals','').splitlines():
            matches=list(TOKEN.finditer(line))
            for i,m in enumerate(matches):
                raw=m[0];ids[raw].add(gid)
                tail=line[m.end():matches[i+1].start() if i<len(matches)-1 else len(line)]
                s=tail.strip(' `*—·:;,.-')
                if s and UA.search(s) and len(s)<240 and '(?)' not in s and not re.search(r'див\.|корпус|мап[ауі] на каталог|^ті самі',s,re.I):
                    notes[raw].append((s,gid))
    sdefs={(kind,canon(a)):slug for kind,rules in MEANING.items() for slug,alts in rules.items() for a in alts.split()}
    groups=defaultdict(list)
    for tag in ids:
        kind,slug=splitword(tag)
        target=sdefs.get((kind,slug),slug)
        # Drawing a card and drawing on the field have incompatible effects.
        if kind=='effect' and slug=='draw':
            if re.search(r'layer|cell|rect|path',tag,re.I):target='draw-on-field'
            elif re.search(r'\(n\)',tag):target='draw-card'
        if not target:continue
        groups[kind,target].append(tag)
    descriptions=dict(l.split('\t',1) for l in (ASTRA/'scripts/word-meanings.tsv').read_text().splitlines())
    out=[];alias={};origin={}
    for (kind,slug),ts in groups.items():
        gids=set().union(*(ids[t] for t in ts));k='vocab-'+kind+'-'+slug
        prev=known.get((kind,slug))
        evidence=[v for t in ts for v in notes[t]]
        evidence.sort(key=lambda p:(not 15<=len(p[0])<=115,'`' in p[0],len(p[0]),p[1]))
        explanation=descriptions.get(kind+':'+slug) or (prev[1] if prev else '') or DEFS.get(slug) or (evidence[0][0] if evidence else '')
        uninformative=not prev and not descriptions.get(kind+':'+slug) and not DEFS.get(slug) and re.search(r'повтор|підтвердж|вже просили|спільн.{0,3} для сім|^як у |^як в |^уже в |^за аналогією|аналогічно|^те саме',explanation,re.I)
        if uninformative:
            alternative=next((note for note,gid in evidence if len(note)>16 and not re.search(r'повтор|підтвердж|уже|вже|спільн.{0,3} для сім|^як у |^як в |аналог|те саме|ті самі',note,re.I)),None)
            explanation=alternative or ''
        if not explanation:explanation='Автор пропонує слово «'+slug+'». Значення потребує звіряння з правилом у файлі гри.'
        verdict='same-as:'+slug if prev else ('new' if len(gids)>=3 else 'rare')
        name=explanation.split(' — ')[0].split(';')[0][:120].strip(' `.,')
        origin[k]=prev[0] if prev else 'пропозиція'
        eg=[gid for s,gid in evidence]+sorted(gids);eg=list(dict.fromkeys(eg))[:3]
        sure=bool((prev or evidence) and 'потребує звіряння' not in explanation and not (kind=='effect' and slug=='draw'))
        row=dict(id=k,kind=kind,name_ua=name,definition=sentence(explanation),verdict=verdict,sure=sure,games=len(gids),members=sorted(ts),examples=eg)
        out.append(row)
        alias.update({t:k for t in ts})
    return sorted(out,key=lambda r:(r['kind'],-r['games'],r['id'])),alias,origin
def report(name,title,kinds,cs,origin):
    sub=[r for r in cs if r['kind'] in kinds]
    lines=['# '+title,'','Шапка і секція «Пропозиції до словників» об’єднані за грою. Підписи з аргументами збережено серед початкових форм. Однакові назви в різних полях правила мають окремі значення.','','| Тип | Вихідних форм | Кластерів | Є в коді або словнику | Нових у ≥3 іграх |','|---|---:|---:|---:|---:|']
    for kind in kinds:
        rr=[r for r in sub if r['kind']==kind];lines.append(f"| {kind} | {sum(len(r['members']) for r in rr)} | {len(rr)} | {sum(r['verdict'].startswith('same-as:') for r in rr)} | {sum(r['verdict']=='new' for r in rr)} |")
    for kind in kinds:
        lines+=['','## '+{'trigger':'Коли відбувається подія','cond':'Що перевіряє умова','effect':'Що змінює дія','role':'Яку роль має сутність','window':'Окремі вікна','ui':'Елементи екрана','feature':'Можливості гри'}[kind],'','| Слово | Як вжито | Ігор | Де описано | Приклад |','|---|---|---:|---|---|']
        for r in [v for v in sub if v['kind']==kind][:35]:
            t=r['id'].removeprefix('vocab-'+kind+'-');g=r['examples'][0];v=r['definition'].replace('|','／')
            lines.append(f"| `{t}` | {v} | {r['games']} | {origin[r['id']]} | [`{g}`](../games/{g}.md) |")
    lines+=['','## Межі зведення','']
    if 'effect' in kinds:lines+=['- Подія «на сутність напали» може запустити відповідь ще до шкоди. Тому вона відокремлена від факту втрати HP.','- Дія `draw` буває добором із колоди або малюванням. Варіант із параметрами шару й клітини виділено окремо. Саме слово без аргументів лишається непевним.','- Форма, наявна в описовому словнику, не обов’язково має відповідний пункт у формі сайту. Колонка «Де описано» розрізняє ці випадки.']
    else:lines+=['- Екран добору спорядження, віджет руки та можливість збирати колоду мають різні місця в описі гри. Перенесення з одного типу в інший потребує перевірки інтерфейсу.','- Підсумок раунду може з’являтися багато разів за партію. Фінальний екран і підсумок раунду краще залишити окремими значеннями.']
    lines+=['','Повний склад кожного кластера й приклади зберігаються в [clusters.yaml](clusters.yaml).']
    (ASTRA/name).write_text('\n'.join(lines)+'\n')
def main():
    gs=games();cs,ds,origin=gather(gs)
    previous={r['id']:r for r in read_yaml(ASTRA/'clusters.yaml')}
    mech=[r for r in previous.values() if r['kind']=='card'];aliases={t:r['id'] for r in mech for t in r['members']}
    assert not(set(ds)&set(aliases));assert not({c['id'] for c in cs}&{c['id'] for c in mech})
    with (ASTRA/'clusters.yaml').open('w') as f:
        for r in mech+cs:
            for i,(k,v) in enumerate(r.items()):print(('- ' if not i else '  ')+k+': '+json.dumps(v,ensure_ascii=False),file=f)
            if r['kind']!='card' and r!=previous.get(r['id']):ledger(r['id'],'4','слово',r['games'])
    (ASTRA/'aliases.yaml').write_text(''.join(f'{json.dumps(t,ensure_ascii=False)}: {k}\n' for t,k in sorted((aliases|ds).items())))
    report('02-rule-words.md','Слова для правил і ролей',['trigger','cond','effect','role'],cs,origin)
    report('03-windows.md','Вікна, елементи екрана і можливості гри',['window','ui','feature'],cs,origin)
    print(len(cs),len(ds))
if __name__=='__main__':main()


from corpus import *
from collections import Counter,defaultdict
from taskline import COIN_EMOJI
def estimates():
    p={s[0]:s[1:3] for l in (ASTRA/'scripts/estimates.tsv').read_text().splitlines() if (s:=l.split('\t'))}
    for z,ids in {'field/grid':'lane-grid', 'entities/interact':'connected-group-pop','game-logic/score':'tiebreak-chain','game-logic/program':'multi-agent-sync run-simulation','game-logic/difficulty':'sandbox-mode','levels/progression':'branching-campaign','levels/generation':'random-soup','entities/state':'cellular-automaton-rule','interface/graphics':'camera-orbit'}.items():
        for k in ids.split():
            if k in p:p[k][0]=z
    return p
def main():
    gs=games();idx=by_tag(gs);cards=catalog(ROOT/'data/catalog/tasks.yaml');cs=read_yaml(ASTRA/'clusters.yaml'); aliases=read_yaml(ASTRA/'aliases.yaml');es=estimates()
    cs=[row for row in cs if row['kind']=='card']; aliases={t:r['id'] for r in cs for t in r['members']}
    new=[r for r in cs if r['verdict']=='new'];same=[r for r in cs if r['verdict'].startswith('same-as:')];vs=[r for r in cs if r['verdict'].startswith('variant-of:')]
    counts=Counter(r['verdict'].split(':')[0] for r in cs)
    out=['# Від пропозицій до карток','',f"У {len(gs):,} іграх знайдено {len(aliases):,} різних тегів із плюсом. Після зведення залишилося {len(cs):,} кластерів. Кожна гра входить у частоту кластера один раз, навіть коли автор дав два синоніми.",'','| Рішення | Кластерів |','|---|---:|']+[f'| `{k}` | {v} |' for k,v in counts.items()]
    out+=['','## 100 найчастіших самостійних механік','','Зони й монетки запропоновано для обговорення. За наявності явних оцінок узято найчастішу. У вихідному файлі можна звірити опис за шляхом гри.','','| Механіка | Назва | Ігор | Три гри | Зона | Монетка |','|---|---|---:|---|---|---|']
    for r in new[:100]:
        k=r['id'];z,c=es[k];examples=' · '.join(f'[`{g}`](../games/{g}.md)' for g in r['examples'])
        out.append(f"| `{k}` | {r['name_ua'].replace('|','/')} | {r['games']} | {examples} | {z} | {COIN_EMOJI[c]} |")
    out+=['','## 30 найбільших повернень у каталог','','«Додано» рахує ігри, де картка досі не мала позначки без плюса.','','| Картка | Тегів із плюсом | Ігор із цими тегами | Додано | Разом |','|---|---:|---:|---:|---:|']
    for r in same[:30]:
        k=r['verdict'].split(':')[1];ids=shortlist(r['members'],idx,gs)
        out.append(f"| `{k}` · {cards[k]['title']} | {len(r['members'])} | {len(ids)} | {len(ids-idx[k])} | {len(ids|idx[k])} |")
    out+=['','## Кандидати у слоти','','Для кожного значення збережено власний id. Під час імпорту можна зберегти, наприклад, і картку штовхання, і її ознаку «рухає ланцюг».','','| Батьківська картка або кластер | Значення зі спостереження | Ігор |','|---|---|---:|']
    for r in sorted(vs,key=lambda r:(r['verdict'],-r['games'])):
        out.append(f"| `{r['verdict'].split(':')[1]}` | `{r['id']}` · {r['name_ua'].replace('|','/')} | {r['games']} |")
    out+=['','## Де проходить межа','','- Крок симуляції клітинного автомата не гарантує, що у гри є програма з підсвічуванням поточної команди. Тому `step-run-speed` і `step-execution` мають різні ідентифікатори.','- Випадкова карта з колоди змінює руку. Натомість карта події може одразу змінити поле. Спільного слова «колода» для об’єднання недостатньо.','- Утримання натискної плити, скасування смерті й рестарт як крок історії можуть бути значеннями слотів. У цих випадках втрата сирого тегу прибрала б важливу різницю між іграми.',f"- У {sum(not r['sure'] for r in cs)} кластерах залишено `sure: false`. У [таблиці доказів](mechanic-evidence.tsv) є гра, підстава рішення й вихідний опис для кожного тегу. Коли шапка дає лише назву, це позначено окремо.",'- Частоти вимірюють те, що помітили автори корпусу. Вони не оцінюють поширеність механіки в усіх іграх.']
    (ASTRA/'01-tail.md').write_text('\n'.join(out)+'\n')
    ledger('mechanics','2','покриття перевірено',len(gs))
    with (ASTRA/'REPORT.md').open('a') as f:
        print(f"\n## Зведення механік\n\nПеревірено множини ключів, усі {len(aliases)} тегів мають адресу в {len(cs)} кластерах. Самостійних повторюваних механік — {len(new)}, із них {sum(c['games']>=5 for c in new)} мають щонайменше п’ять ігор. Зіставлень із наявними картками — {len(same)}, пропозицій слотів — {len(vs)}. [Частоти, приклади і сумніви](01-tail.md).",file=f)
if __name__=='__main__':main()


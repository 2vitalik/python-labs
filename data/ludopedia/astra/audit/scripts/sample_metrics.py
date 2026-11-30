"""Побудувати числові таблиці вибірки з первісних адрес, журналу й вердиктів."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import re
import subprocess
from urllib.parse import urlsplit

AUDIT = Path(__file__).resolve().parents[1]
ROOT = AUDIT.parents[1]
GIT = ROOT.parents[1]
TYPES = 'fact rule entity number link false-mechanic missing-mechanic unsure-resolved'.split()
ERRORS = {'fact','rule','entity','number','false-mechanic','missing-mechanic'}
MAJOR = {
    'geister': ['Шапка', 'Поле і час', 'Мапа на каталог', 'Вікна, меню, HUD'],
    'magic-tower': ['Шапка', 'Правила', 'Цікавинки для курсу', 'Мапа на каталог'],
    'joshua-battle-of-jericho': ['Суть','Сутності','Правила','Керування і ввід','Вікна, меню, HUD'],
    'a-feast-for-odin-polyomino': ['Шапка','Правила','Цікавинки для курсу','Мапа на каталог'],
    'hook': ['Суть','Сутності','Правила','Мапа на каталог'],
    'barrelbots': ['Шапка','Суть','Сутності','Правила','Мапа на каталог'],
    'graveyard-keeper': ['Суть','Сутності','Правила','Цікавинки для курсу'],
    'bosk': ['Шапка','Керування і ввід','Вікна, меню, HUD','Мапа на каталог'],
}
URLS = re.compile(r'https?://[^\s<>"\]]+')
def searches(body):
    result = set()
    for candidate in URLS.findall(body):
        url = candidate.rstrip(').,;}')
        path = urlsplit(url).path.rstrip('/')
        if path in {'/results','/geeksearch.php','/search','/wiki/Special:Search'} or (path == '/w/index.php' and 'search=' in url):
            result.add(url)
    return result

def partitions(text):
    lines = re.split(r'^## (.+)\n',text,flags=re.M)
    sections = {'Шапка':lines[0]}
    sections.update(zip(lines[1::2],lines[2::2]))
    return sections

def count_into(target, count, fake, bad, major, unknown):
    target.update({'n':1,'bad':int(bad),'edits':sum(count[k] for k in TYPES if k!='missing-mechanic'),'false':count['false-mechanic'],'fake':len(fake),'major':int(major),'unknown':int(unknown)})

def normalized(section):
    return 'Правила' if section.startswith('Правила') else section

def collect():
    records = {r['slug']:r for r in csv.DictReader((AUDIT/'ledger.tsv').open(), delimiter='\t')}
    waves, families, sections = (defaultdict(Counter) for _ in range(3))
    total, diagnostics = Counter(), Counter()
    for rel in (AUDIT/'sample.txt').read_text().splitlines():
        path=ROOT/rel
        slug, family=path.stem, path.parent.name
        row=records[slug]
        baseline=subprocess.check_output(['git','show','HEAD:'+path.relative_to(GIT).as_posix()],cwd=GIT,text=True)
        current=path.read_text()
        wave=re.search(r'^date: (.+)$',baseline,re.M)[1]
        original=partitions(baseline)
        broken=searches(baseline)
        major=row['verdict']=='major'
        unknown=row['verdict']=='no-sources'
        counts=Counter({key:int(row[key]) for key in TYPES})
        bad=major or bool(broken) or any(counts[t] for t in ERRORS)
        for target in [total,waves[wave],families[family]]:
            count_into(target,counts,broken,bad,major,unknown)
        substantive=major or any(counts[t] for t in ERRORS)
        diagnostics.update({'substantive':int(substantive),'only_search': int(bool(broken) and not substantive),'removed':len(broken-searches(current)), 'fixed_search_left':len(searches(current)) if row['verdict']=='fixed' else 0})
        log=(AUDIT/'log'/f'{family}.md').read_text().split('## '+slug+'\n',1)[1].split('\n## ',1)[0]
        section_types=defaultdict(Counter)
        seen=Counter()
        for line in log.splitlines():
            m=re.match(r'^- ([a-z-]+) · (.*?) · ',line)
            if not m or m[1] not in TYPES:
                continue
            seen[m[1]]+=1
            for section in original:
                if section in m[2]:
                    section_types[section][m[1]]+=1
        assert counts==seen,(slug,counts,seen)
        for sec,part in original.items():
            label=normalized(sec)
            specific=section_types[sec]
            confirmed=major and label in MAJOR[slug]
            fake=searches(part)
            affected=confirmed or bool(fake) or any(specific[t] for t in ERRORS)
            count_into(sections[label],specific,fake,affected,confirmed,unknown)
    return waves,families,sections,total,diagnostics

def table(label,rows):
    lines=[f'| {label} | Ігор | З помилками | Правок/гру | false-mechanic | Несправжніх URL | major | no-sources |',
           '|---|---:|---:|---:|---:|---:|---:|---:|']
    for name,t in rows:
        rate=f"{t['edits']/t['n']:.2f}".replace('.',',')
        lines.append(f"| {name} | {t['n']} | {t['bad']} | {rate} | {t['false']} | {t['fake']} | {t['major']} | {t['unknown']} |")
    return '\n'.join(lines)

if __name__=='__main__':
    waves,families,sections,total,diagnostics=collect()
    print(table('Хвиля', [*sorted(waves.items()),('**Усього**',total)]))
    print('\n'+table('Сім’я',sorted(families.items())))
    print('\n'+table('Секція',sections.items()))
    print('\n',dict(diagnostics),dict(total))

"""Organize the first-pass evidence for reading. This file assigns no verdicts."""
import csv
import re
from collections import defaultdict
from math import ceil

from corpus import ASTRA, read_yaml

OUT = ASTRA / 'tail-review'
SHELVES = [
    ('01-displacement', r'push|shov|knockback|recoil|tug|pull|magnet|tractor-beam|drag-crate|drag-line|crate|boulder|ramming|bulldoz|impulse|displac|sokoban'),
    ('02-cards', r'(?:^|-)card(?:s|-|$)|deck|(?:^|-)hand(?:-|$)|discard'),
    ('03-field', r'grid|tile|wall|floor|terrain|cell|board|edge|wrap|hex|map|region|boundary|island|bridge'),
    ('04-motion', r'move|slide|step|jump|fall|walk|fly|flight|gravity|rotation|rotate|teleport|portal|warp|direction|turn-left|turn-right|path|route|travel|transport'),
    ('05-combat', r'attack|damage|hit-|weapon|shoot|fire|bullet|shot|strike|combat|armor|armour|wound|heal|health|defen|shield|battle|kill|death|enemy|boss|monster|creature'),
    ('06-resources',r'resource|storage|inventory|item|collect|pickup|currency|coin|shop|gold|buy|sell|pay|trade|cost|price|budget|energy|supply|craft|fuel|food|harvest|income'),
    ('07-scoring',r'score|scoring|streak|combo|points|victory|win-|goal|objective|bonus|award|medal|star-|reward|quest|mission|loss|lose|survival'),
    ('08-turns',r'turn|phase|timer|time-|countdown|cooldown|delay|clock|pause|speed|wave|round|tick|rhythm|tempo|sequence'),
    ('09-build',r'build|place|tower|construction|spawn|piece|draft|layout|generat|position|arrange|fit-|drop|growth|grow|stack'),
    ('10-knowledge',r'hidden|hint|reveal|clue|guess|deduc|vision|visible|visibility|fog-|memory|scout|detect|preview|predict|inspect|range|line-of-sight|peek'),
    ('11-input',r'click|input|cursor|button|screen|select|menu|mouse|keyboard|interface|dialog|hud|editor|display|highlight|tooltip|hotkey|pointer|drag|control|sound|audio'),
    ('12-puzzles',r'match|merge|connect|link|chain|color|colour|pattern|word|letter|number|digit|equation|sum-|line-|block|beam|laser|wire|circuit|switch|toggle|lock|gate|door|key-|key$'),
]
FALLBACK = {'entities':'13-other-entity','levels':'14-other-level','game-logic':'15-other-rule','interface':'16-other-interface','field':'17-other-board'}
def make_queue():
    path = OUT / 'queue.tsv'
    if path.exists():
        raise SystemExit('Черга вже існує. Номери прив’язані до рукописних рішень.')
    clusters = {r['id'] for r in read_yaml(ASTRA/'clusters.yaml') if r['kind']=='card' and r['verdict'] in ('new','rare')}
    zone = {a:b for a,b,*_ in (line.split('\t') for line in (ASTRA/'scripts/estimates.tsv').read_text().splitlines())}
    shelves = defaultdict(list)
    with (ASTRA/'mechanic-evidence.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            cid = row['кластер']
            if cid in clusters:
                tag = row['тег'][1:]
                shelf = next((s for s,p in SHELVES if re.search(p, tag)), FALLBACK.get(zone[cid].split('/')[0],'18-other'))
                shelves[shelf].append((zone[cid],tag,row))
    groups = []
    pending = []
    for shelf,rows in sorted(shelves.items()):
        ordered = sorted(rows,key=lambda i:(i[2]['гра'].split('/')[0],i[0],i[1]))
        if len(ordered)<150:
            pending.extend(ordered)
            continue
        if shelf=='01-displacement':
            ordered.sort(key=lambda i:i[1])
        groups.append((shelf,ordered))
    if len(pending)<150 and pending:
        groups[-1][1].extend(pending)
    elif pending:
        groups.append(('19-other',pending))
    OUT.mkdir(exist_ok=True)
    with path.open('w') as f:
        writer = csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['купка','номер','тег','початковий кластер','гра','секція','підстава','рядок із гри'])
        for shelf,rows in groups:
            count = ceil(len(rows)/250)
            if len(rows)//count<150:
                count -= 1
            for b in range(count):
                part = rows[len(rows)*b//count:len(rows)*(b+1)//count]
                assert 150<=len(part)<=300
                for n,(_,_,r) in enumerate(part,1):
                    writer.writerow([f'{shelf}-{b+1:02}',n,*r.values()])
if __name__=='__main__':
    make_queue()

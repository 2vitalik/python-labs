"""Зафіксувати чергу після вибірки, починаючи з найуживаніших карток."""
from pathlib import Path
import re

AUDIT = Path(__file__).resolve().parents[1]
ROOT = AUDIT.parents[1]

def remaining():
    sample = set((AUDIT/'sample.txt').read_text().splitlines())
    result = []
    for path in (ROOT/'games').glob('*/*.md'):
        rel = path.relative_to(ROOT).as_posix()
        if rel in sample:
            continue
        match = re.search(r'^mechanics: \[(.*)\]\s*$',path.read_text(),re.M)
        if match is None:
            raise ValueError(rel)
        tags = [tag.strip().strip("'\"") for tag in match[1].split(',') if tag.strip()]
        result.append((-sum(not tag.startswith('+') for tag in tags),rel))
    assert len(result)==1805
    return [rel for _,rel in sorted(result)]

if __name__=='__main__':
    out=AUDIT/'order.txt'
    if out.exists():
        raise SystemExit('Чергу зафіксовано до першої правки решти корпусу.')
    out.write_text('\n'.join(remaining())+'\n')

"""Відтворити вибірку з незміненої версії корпусу. Запуск з будь-якої теки."""
from collections import defaultdict
from pathlib import Path
from random import Random
import re

AUDIT = Path(__file__).resolve().parents[1]
ROOT = AUDIT.parents[1]
SEED = 20261130


def choose():
    rng = Random(SEED)
    waves = defaultdict(lambda: defaultdict(list))
    for path in sorted((ROOT / 'games').glob('*/*.md')):
        date = re.search(r'^date: (\d{4}-\d{2}-\d{2})$', path.read_text(), re.M)[1]
        waves[date][path.parent.name].append(path.relative_to(ROOT).as_posix())
    dates = sorted(waves)
    sizes = {d: sum(map(len, waves[d].values())) for d in dates[1:]}
    total = sum(sizes.values())
    quotas = {d: 110 * size // total for d, size in sizes.items()}
    for d in sorted(sizes, key=lambda d: -(110 * sizes[d] % total))[:110-sum(quotas.values())]:
        quotas[d] += 1
    quotas[dates[0]] = 40
    result = []
    for date in dates:
        pool = []
        for family in sorted(waves[date]):
            games = waves[date][family]
            rng.shuffle(games)
            pool.extend(games)
        offset = rng.randrange(len(pool))
        for i in range(quotas[date]):
            result.append(pool[(i * len(pool) + offset) // quotas[date]])
    rng.shuffle(result)
    return result


if __name__ == '__main__':
    sample = choose()
    assert len(set(sample)) == len(sample) == 150
    path = AUDIT / 'sample.txt'
    body = '\n'.join(sample) + '\n'
    if path.exists() and path.read_text() != body:
        raise SystemExit('Уже існує інша вибірка')
    path.write_text(body)

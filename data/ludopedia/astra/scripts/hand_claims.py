"""Map each factual comparison and each example sentence to its own game quotation."""
import re

def claims(body):
    table = body.split('## Як це буває\n', 1)[1].split('\n## ', 1)[0]
    for row in [line for line in table.splitlines() if line.startswith('|')][2:]:
        axis, values, games = [cell.strip() for cell in row.strip('|').split('|')]
        values = values.split(' · ')
        games = games.split(' · ')
        assert len(values) == len(games), row
        for value, game in zip(values, games):
            assert re.fullmatch(r'`[\w-]+/[\w-]+`', game), game
            yield game.strip('`'), axis + ' | ' + value
    examples = body.split('## Приклади\n', 1)[1].split('\n## ', 1)[0]
    for line in examples.splitlines():
        if not line.strip():
            continue
        m = re.fullmatch(r'\d+\. .*?\(`([\w/-]+)`\) — (.+?) \[Джерело\].+', line)
        assert m, line
        for sentence in re.split(r'(?<=[.!?])\s+', m[2]):
            yield m[1], sentence

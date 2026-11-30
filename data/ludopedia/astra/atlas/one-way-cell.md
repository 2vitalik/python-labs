---
id: one-way-cell
written: template
kind: catalog
name_ua: "Одностороння клітина"
zone: entities/legality
games: 42
coin: wood
coin_seen: {"wood": 3, "tin": 1}
---
# Одностороння клітина

## Суть
Клітину-стрілку можна пройти лише в одному напрямку, з інших боків вона — стіна (порти Supaplex, стрілки в Lolo).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що дозволяє рух через клітину або над нею | одностороння стіна (тут — для копання, не для ходи) · Одностороння клітина · стрілки й вітер (прохід лише в напрямку) | `dig-gravity/lemmings` · `connect-rotate/pipe-mania` · `pencil-logic/nagareru-loop` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що дозволяє рух через клітину або над нею». Серед тегів є кандидати у слоти: «Односторонній тунель крізь стіну» (1). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Одностороння стіна (тут — для копання, не для ходи). [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Pipe Mania (Pipe Dream)** (`connect-rotate/pipe-mania`) — Одностороння клітина. [Джерело](<https://en.wikipedia.org/wiki/Pipe_Mania>)
3. **Nagareru-Loop** (`pencil-logic/nagareru-loop`) — Стрілки й вітер (прохід лише в напрямку). [Джерело](<https://www.nikoli.co.jp/en/puzzles/nagareru/>)
4. **Beneath Apple Manor** (`roguelike/beneath-apple-manor`) — Двері, що зачиняються за героєм і не пропускають монстрів: двері як щит. [Джерело](<https://en.wikipedia.org/wiki/Beneath_Apple_Manor>)
5. **Marvin's Maze** · **Для першого прототипу** (`maze-arcade/marvins-maze`) — Односторонні мости (огляд The Logbook) пропускають лише в один бік. [Джерело](<https://en.wikipedia.org/wiki/Marvin%27s_Maze>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 3 · 🌳 1. Серед оцінок є така сама монетка.

## Сусіди
`teleport-one-way` — Портал переносить лише в один бік — із входу на вихід на тому самому полі, а з виходу назад не веде (змії й драбини в однойменній настільній грі, люк, що скидає в інший кінець лабіринту).

## Непевне
—

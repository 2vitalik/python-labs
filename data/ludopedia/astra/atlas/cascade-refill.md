---
id: cascade-refill
written: template
kind: new
name_ua: "Осідання + поповнення згори"
zone: entities/spawn
games: 6
coin: tin
coin_seen: {"tin": 3}
---
# Осідання + поповнення згори

## Суть
Осідання + поповнення згори. Один описаний варіант — «спільна з Bejeweled/PQ». Визнач момент появи й дозволені позиції нової сутності. Оброби випадок, коли всі відповідні клітини вже зайняті.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що виникає після події і де саме | Осідання + поповнення згори · Після збігу звільнені місця заповнюються згори за тим самим правилом каскаду, що й у Bejeweled. · спільна з Bejeweled/PQ | `falling-match/bejeweled` · `falling-match/puzzle-quest` · `falling-match/zoo-keeper` |

Для чернетки можна взяти вісь «що виникає після події і де саме».

## Приклади
1. **Bejeweled (1–3, Twist)** (`falling-match/bejeweled`) — Пошук усіх ліній 3+ і «зріз» колонок з поповненням згори. [Джерело](<https://en.wikipedia.org/wiki/Bejeweled_3>)
2. **Puzzle Quest: Challenge of the Warlords** (`falling-match/puzzle-quest`) — Після збігу звільнені місця заповнюються згори за тим самим правилом каскаду, що й у Bejeweled. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Quest:_Challenge_of_the_Warlords>)
3. **Zoo Keeper** (`falling-match/zoo-keeper`) — Спільна з Bejeweled/PQ. [Джерело](<https://en.wikipedia.org/wiki/Zoo_Keeper_(2003_video_game)>)
4. **Candy Crush Saga** (`falling-match/candy-crush`) — Механіка поля — класичний match-3 (обмін двох сусідів лише зі збігом, каскади, поповнення згори), успадкований від Bejeweled. [Джерело](<https://en.wikipedia.org/wiki/Candy_Crush_Saga>)
5. **Hexic (Hexic HD, Hexic 2)** · **Для першого прототипу** (`falling-match/hexic`) — Нова срібна зірка падає згори. [Джерело](<https://en.wikipedia.org/wiki/Hexic>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`spawn-random-cell` — Одна сутність зʼявляється у випадковій вільній клітині за правилом гри — після кожного ходу (нова плитка в 2048) чи коли попередню зʼїли (їжа в Snake).

## Непевне
—

## Чернетка картки
```yaml
- cascade-refill: "🌳 Осідання + поповнення згори ✍️ — Осідання + поповнення згори."
```

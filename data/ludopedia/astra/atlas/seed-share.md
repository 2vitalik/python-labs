---
id: seed-share
written: template
kind: catalog
name_ua: "Показати/ввести seed рівня"
zone: levels/generation
games: 55
coin: tin
coin_seen: {"tin": 1}
---
# Показати/ввести seed рівня

## Суть
Згенерований рівень має seed, який видно й можна ввести, — той самий рівень зʼявиться в друга (Hexcells Infinite, роглайки). Передача seed двіжку в коді — «Випадковість через seed», seed із дати — «Щоденний пазл»; ключ --seed при запуску — ще й прийом «Аргументи запуску гри».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що обирає генератор і які межі має цей вибір | ручний seed: те саме підземелля в друга · ID пазла / Specific puzzle · seed світу | `roguelike/dungeon-hack` · `pencil-logic/kakuro` · `dig-gravity/sandustry` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що обирає генератор і які межі має цей вибір».

## Приклади
1. **Dungeon Hack** (`roguelike/dungeon-hack`) — Ручний seed: те саме підземелля в друга. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Hack>)
2. **Kakuro (Cross Sums, Какуро)** (`pencil-logic/kakuro`) — Share-code: ID пазла і «permalink прогресу»; «Specific puzzle» — відкрити за ID; друк і масовий друк. [Джерело](<https://en.wikipedia.org/wiki/Kakuro>)
3. **Sandustry** (`dig-gravity/sandustry`) — Seed-input: процедурний світ з seed, який можна змінити. [Джерело](<https://store.steampowered.com/app/2764460/Sandustry/>)
4. **The Search for Planet X** (`hidden-deduction/the-search-for-planet-x`) — Код гри. [Джерело](<https://foxtrotgames.com/planetx/>)
5. **Kuromasu (Kurodoko, Range) + Cave (Bag)** · **Для першого прототипу** (`pencil-logic/kuromasu`) — Seed-input / share-code (game ID, seed), save-slots через файл. [Джерело](<https://en.wikipedia.org/wiki/Kuromasu>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`daily-puzzle` — Щодня — новий пазл, однаковий для всіх, бо генерується з дати як seed.

## Непевне
—

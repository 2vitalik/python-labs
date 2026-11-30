---
id: boss-fight
written: template
kind: new
name_ua: "Бій із босом за окремими правилами"
zone: game-logic/waves
games: 35
coin: bronze
coin_seen: {"bronze": 3}
---
# Бій із босом за окремими правилами

## Суть
Дай окремому супернику власне правило вибору атаки. Якщо бій поділено на фази, зберігай поточну фазу разом зі станом боса.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Чим сутичка з босом відрізняється від звичайної | Levels-sequential: 5 секцій замку, у кожній звичайні рівні й бос наприкінці · Забіг — 3 зони (від Cerulean Tides до WraithSea) · Великий монстр | `grid-platformer/majokko-princess-mefi` · `tactics/sunken-stones` · `connect-rotate/feed-all-monsters` |

Для чернетки можна взяти вісь «чим сутичка з босом відрізняється від звичайної».

## Приклади
1. **Majokko Princess: Mefi (魔城っ娘プリンセス)** (`grid-platformer/majokko-princess-mefi`) — Levels-sequential: 5 секцій замку, у кожній звичайні рівні й бос наприкінці; є проміжний бос (nextquest). [Джерело](<https://ja.wikipedia.org/wiki/%E9%AD%94%E5%9F%8E%E3%81%A3%E5%A8%98%E3%83%97%E3%83%AA%E3%83%B3%E3%82%BB%E3%82%B9_-%E3%83%A1%E3%83%95%E3%82%A3%E3%81%AE%E3%81%8A%E5%9F%8E%E5%A5%AA%E9%82%84%E5%A4%A7%E4%BD%9C%E6%88%A6->)
2. **Sunken Stones** (`tactics/sunken-stones`) — Забіг — 3 зони (від Cerulean Tides до WraithSea); кожна зона — своя сімʼя монстрів і бос (бос зони 1 — Kraken). [Джерело](<https://store.steampowered.com/app/2601810/Sunken_Stones/>)
3. **Feed All Monsters** (`connect-rotate/feed-all-monsters`) — Великий монстр. [Джерело](<https://store.steampowered.com/app/1597720/Feed_All_Monsters/>)
4. **Crazy Arcade BnB (Bomb and Bubbles)** (`maze-arcade/crazy-arcade-bnb`) — Монстри, бос, Boss Turtle — кооп-режими. [Джерело](<https://en.wikipedia.org/wiki/Crazy_Arcade>)
5. **CiniCross** · **Для першого прототипу** (`pencil-logic/cinicross`) — Бос — зафарбовані клітини шкодять йому; правило діє весь бій. [Джерело](<https://store.steampowered.com/app/3933120/CiniCross/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`enemy-waves` — Вороги йдуть хвилями за розкладом рівня: у кожної хвилі свій склад і пауза перед нею, остання — велика фінальна.

## Непевне
—

## Чернетка картки
```yaml
- boss-fight: "🥉 Бій із босом за окремими правилами ✍️ — Дай окремому супернику власне правило вибору атаки."
```

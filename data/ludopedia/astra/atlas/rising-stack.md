---
id: rising-stack
written: template
kind: new
name_ua: "Стек росте знизу"
zone: game-logic/waves
games: 8
coin: tin
coin_seen: {"tin": 1}
---
# Стек росте знизу

## Суть
Стек росте знизу. Один описаний варіант — «спільна з Panel de Pon». Для першої реалізації відтвори дію з останнього прикладу й перевір результат на одному ході.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що запускає чергову хвилю або зміну темпу | спільна з Panel de Pon · Стек росте знизу · тут — ряди згори | `falling-match/megapanel` · `falling-match/panel-de-pon` · `falling-match/puzzle-scape` |

Для чернетки можна взяти вісь «що запускає чергову хвилю або зміну темпу».

## Приклади
1. **Megapanel (メガパネル)** (`falling-match/megapanel`) — Стек на ряд угору з новим рядом знизу (повтор з Panel de Pon). [Джерело](<https://ja.wikipedia.org/wiki/メガパネル>)
2. **Panel de Pon (Tetris Attack, Puzzle League)** (`falling-match/panel-de-pon`) — Стек, що росте знизу, з неактивним рядом-превʼю і ручним підйомом. [Джерело](<https://en.wikipedia.org/wiki/Panel_de_Pon>)
3. **Puzzle Scape** (`falling-match/puzzle-scape`) — Тут — ряди згори. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Scape>)
4. **Poker Smash** (`falling-match/poker-smash`) — Raise_stack — стек угору, новий ряд знизу. [Джерело](<https://en.wikipedia.org/wiki/Poker_Smash>)
5. **Kirby's Star Stacker** · **Для першого прототипу** (`falling-match/kirbys-star-stacker`) — Raise_stack — новий ряд знизу піднімає стос. [Джерело](<https://en.wikipedia.org/wiki/Kirby%27s_Star_Stacker>)

## Ціна
Запропонована ціна — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`manual-row-add` — Гравець сам прискорює подачу.

## Непевне
—

## Чернетка картки
```yaml
- rising-stack: "🌳 Стек росте знизу ✍️ — Стек росте знизу."
```

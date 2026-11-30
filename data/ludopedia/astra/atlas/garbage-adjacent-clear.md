---
id: garbage-adjacent-clear
written: template
kind: new
name_ua: "Сміття зникає від сусіднього збігу"
zone: entities/interact
games: 10
coin: wood
coin_seen: {"wood": 2, "tin": 1}
---
# Сміття зникає від сусіднього збігу

## Суть
Сміття зникає від сусіднього збігу. Один описаний варіант — «бетонний поверх зникає від сусіднього збігу». Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Скільки клітин очищає одна дія | Сміття зникає від сусіднього збігу · бетонний поверх зникає від сусіднього збігу · Сміття зникає лише від зачистки поруч | `falling-match/puyo-puyo` · `falling-match/monsters-ate-my-condo` · `falling-match/petal-crash` |

Для чернетки можна взяти вісь «скільки клітин очищає одна дія».

## Приклади
1. **Puyo Puyo (Пуйо Пуйо)** (`falling-match/puyo-puyo`) — Сміття зникає від сусіднього збігу. [Джерело](<https://en.wikipedia.org/wiki/Puyo_Puyo>)
2. **Monsters Ate My Condo** (`falling-match/monsters-ate-my-condo`) — Збіг поруч / довкола бетонного поверху. [Джерело](<https://en.wikipedia.org/wiki/Monsters_Ate_My_Condo>)
3. **Petal Crash** (`falling-match/petal-crash`) — Сміття, яке не штовхається і зникає лише від вибуху поруч, + offset. [Джерело](<https://store.steampowered.com/app/1211110/Petal_Crash/>)
4. **Poker Smash** (`falling-match/poker-smash`) — Гравець курсором переставляє сусідні карти по горизонталі (як у Tetris Attack / Panel de Pon) і складає в ряд або стовпець 3+ карти, що утворюють покерну комбінацію: сет, каре, фул-хаус, стрит, флеш (до 9 карт), роял-флеш. [Джерело](<https://en.wikipedia.org/wiki/Poker_Smash>)
5. **Super Puzzle Platformer Deluxe** · **Для першого прототипу** (`falling-match/super-puzzle-platformer-deluxe`) — Пастки-«сміття», що знімаються лише через сусідній блок. [Джерело](<https://store.steampowered.com/app/238530/Super_Puzzle_Platformer_Deluxe/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «скільки клітин очищає одна дія».

## Сусіди
`line-match-clear` — Після кожного ходу гра шукає ряди з N однакових — по горизонталі, вертикалі, за потреби й діагоналі — і прибирає їх (Lines — 5 кульок, Dr.

## Непевне
—

## Чернетка картки
```yaml
- garbage-adjacent-clear: "☘️ Сміття зникає від сусіднього збігу ✍️ — Сміття зникає від сусіднього збігу."
```

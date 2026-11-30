---
id: reach-row-win
written: template
kind: new
name_ua: "Дійти до протилежного краю"
zone: game-logic/win
games: 13
coin: wood
coin_seen: {"wood": 1}
---
# Дійти до протилежного краю

## Суть
Дійти до протилежного краю. Один описаний варіант — «доставити мʼяч/фігуру на крайній ряд (споріднено з». Після дії, здатної завершити гру, перевір умову на оновленому полі. Для тесту візьми позицію за один хід до перемоги.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які фігури та куди треба доставити | Breakthrough-варіант · Перемога: першим дійти до свого краю · Поле — прямокутна сітка, поділена на смуги | `chess-abstract/checkers` · `program-robots/codingame-great-escape` · `tower-lanes/ironclad-tactics` |

Для чернетки можна взяти вісь «які фігури та куди треба доставити».

## Приклади
1. **Draughts / Checkers (Шашки)** (`chess-abstract/checkers`) — Breakthrough-варіант. [Джерело](<https://en.wikipedia.org/wiki/Draughts>)
2. **CodinGame: The Great Escape** (`program-robots/codingame-great-escape`) — Перемога: першим дійти до свого краю. [Джерело](<https://www.codingame.com/multiplayer/bot-programming/great-escape>)
3. **Ironclad Tactics** (`tower-lanes/ironclad-tactics`) — Поле — прямокутна сітка, поділена на смуги; кожна сторона розгортає загони на своєму краї, мета — протилежний край. [Джерело](<https://en.wikipedia.org/wiki/Ironclad_Tactics>)
4. **Diaballik (Діабалік)** (`chess-abstract/diaballik`) — Доставити мʼяч/фігуру на крайній ряд (споріднено з. [Джерело](<https://en.wikipedia.org/wiki/Diaballik>)
5. **Hexapawn (гексапішак) і машина, що вчиться на сірникових коробках** · **Для першого прототипу** (`chess-abstract/hexapawn`) — Перемога: пішак на протилежному ряду або суперник без ходів. [Джерело](<https://en.wikipedia.org/wiki/Hexapawn>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`reach-exit` — Гравець дійшов до клітини виходу — перемога чи наступний рівень.

## Непевне
—

## Чернетка картки
```yaml
- reach-row-win: "☘️ Дійти до протилежного краю ✍️ — Дійти до протилежного краю."
```

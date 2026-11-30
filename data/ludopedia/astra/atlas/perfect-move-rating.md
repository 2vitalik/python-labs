---
id: perfect-move-rating
written: template
kind: new
name_ua: "Оцінка perfect за мінімум ходів"
zone: game-logic/score
games: 6
coin: wood
coin_seen: {"wood": 1, "tin": 1}
---
# Оцінка perfect за мінімум ходів

## Суть
Оцінка perfect за мінімум ходів. Один описаний варіант — «Позначка perfect за мінімум ходів». Зафіксуй подію, за яку нараховуються очки, та запиши рахунок до і після неї. Повторний показ того самого поля має зберігати суму.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані порівнюють наприкінці спроби | Позначка perfect за мінімум ходів · ідеальний гол за мінімумом ударів · Оцінка perfect за мінімум ходів | `push-slide/quell` · `thinky/kickoff-league` · `connect-rotate/flow-free` |

Для чернетки можна взяти вісь «які дані порівнюють наприкінці спроби».

## Приклади
1. **Quell** (`push-slide/quell`) — Perfect-рейтинг: BFS по станах (позиція краплі + множина зібраних перлів) дає мінімум ходів для par (стан = бітова маска перлів). [Джерело](<https://en.wikipedia.org/wiki/Quell_(video_game)>)
2. **Kickoff League** (`thinky/kickoff-league`) — Ідеальний гол за мінімумом ударів. [Джерело](<https://www.producthunt.com/products/kickoff-league>)
3. **Flow Free** (`connect-rotate/flow-free`) — Оцінка perfect за мінімум ходів. [Джерело](<https://www.bigduckgames.com/flowfree>)
4. **Gabbuchi** (`grid-platformer/gabbuchi`) — Stars-rating-подібна оцінка Perfect і achievements (Steam; рецензія — досягнення за обмежену кількість змін кольору й повну ситість). [Джерело](<https://ja.wikipedia.org/wiki/%E3%82%AC%E3%83%96%E3%83%83%E3%83%81>)
5. **Strata** · **Для першого прототипу** (`connect-rotate/strata`) — Undo по одному кроку, restart-level; par-target-подібне Perfect (0 відкликань). [Джерело](<https://store.steampowered.com/app/286380/Strata/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 1 · 🌳 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «які дані порівнюють наприкінці спроби».

## Сусіди
`piece-move-patterns` — Кожна фігура ходить за своїм візерунком: кінь буквою Г через фігури, тура й слон по лінії до першої перешкоди, пішак уперед.

## Непевне
—

## Чернетка картки
```yaml
- perfect-move-rating: "☘️ Оцінка perfect за мінімум ходів ✍️ — Оцінка perfect за мінімум ходів."
```

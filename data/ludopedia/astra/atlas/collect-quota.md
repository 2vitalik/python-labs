---
id: collect-quota
written: template
kind: catalog
name_ua: "Зібрати квоту"
zone: game-logic/win
games: 102
coin: wood
coin_seen: {}
---
# Зібрати квоту

## Суть
Зібрав потрібну кількість предметів — меншу, ніж лежить на рівні (12 алмазів у Boulder Dash, де їх більше), — відчиняється вихід чи рівень пройдено. Скільки — параметр заявки; «скільки ще» на екрані — «Лічильник цілей», зібрати все, що лежить, — «Зібрати все» (на одному правилі — одна з двох), набрати очки — «Набрати N очок».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Наслідок | поразка · зникнення з поля | `dig-gravity/boulder-dash` · `maze-arcade/chips-challenge` |
| Умова або наслідок правила | квота алмазів → вихід · % до виходу · квота вбивств/фей/золота/сфер | `dig-gravity/boulder-dash` · `dig-gravity/lemmings` · `roguelike/cave-noire` |

У картці вже є `quota` (Квота). Для обговорення окремої осі — наслідок. Серед тегів є кандидати у слоти: «Квота кількох видів ресурсів» (1). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Boulder Dash** (`dig-gravity/boulder-dash`) — Перемога (печера): квота алмазів + вихід до кінця часу. Поразка: падаючий камінь/алмаз, вибух, дотик ворога, кінець часу → −1 життя. [Джерело](<https://en.wikipedia.org/wiki/Boulder_Dash_(video_game)>)
2. **Lemmings** (`dig-gravity/lemmings`) — % до виходу. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
3. **Cave Noire** (`roguelike/cave-noire`) — Гільдія шукачів пригод у селі Карузу видає квест одного з чотирьох типів: убити N монстрів, визволити фей із кліток, зібрати золото або зібрати сфери. [Джерело](<https://en.wikipedia.org/wiki/Cave_Noire>)
4. **Pac-Man Championship Edition / DX (Пекмен: чемпіонське видання)** (`maze-arcade/pac-man-championship-edition`) — Режими: mode-time-attack (5/10 хв — Score Attack; Time Trial — квота фруктів на швидкість), Ghost Combo, Challenge-режими CE (більше енерджайзерів, лабіринт у темряві). [Джерело](<https://en.wikipedia.org/wiki/Pac-Man_Championship_Edition>)
5. **Chip's Challenge** · **Для першого прототипу** (`maze-arcade/chips-challenge`) — Розетка (socket) — пропускає лише коли всі чипи зібрані; зникає. [Джерело](<https://store.steampowered.com/app/346850/Chips_Challenge_1/>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`collect-all` — Зібрано все, що лежало на рівні — точки в Pac-Man, золото в Lode Runner, призи, — і далі перемога, наступний рівень або відчиняється вихід (тоді сам вихід — «Дійти до фінішу»).

## Непевне
—

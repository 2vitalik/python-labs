---
id: difficulty-select
written: template
kind: catalog
name_ua: "Вибір складності"
zone: interface/menus
games: 21
coin: wood
coin_seen: {}
---
# Вибір складності

## Суть
Вибір складності. Визнач, з якого стану відкривається екран, які дії на ньому доступні та куди вони повертають гравця.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | через OPTION (Novice / Tough / Super) · три складності (у т. ч. Easy/Normal) · 3 рівні: старт з пізнішого поля | `maze-arcade/drelbs` · `roguelike/soulestination` · `falling-match/alchemy-popcap` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **Drelbs** (`maze-arcade/drelbs`) — Splash-screen — титул; difficulty-select через OPTION (Novice / Tough / Super); вибір стартового рівня через SELECT. [Джерело](<https://en.wikipedia.org/wiki/Drelbs>)
2. **Soulestination (魂之归宿)** (`roguelike/soulestination`) — Difficulty-select — три складності (у т. ч. [Джерело](<https://store.steampowered.com/app/1477330/Soulestination/>)
3. **Alchemy (PopCap)** (`falling-match/alchemy-popcap`) — Main-menu → mode-select (звичайний / time attack) → difficulty-select (3 рівні: старт з пізнішого поля). [Джерело](<https://www.game-developer.com/games/classic-popcap-games/>)
4. **Балда (Balda)** (`word-number/balda`) — Difficulty-select: бот чотирьох рівнів «від новачка до сенсея» («Балда Онлайн»); у NEVACODE сила робота змінюється в грі. [Джерело](<https://ru.wikipedia.org/wiki/Балда_(игра)>)
5. **Age of War / Stick War** · **Для першого прототипу** (`tower-lanes/age-of-war-stick-war`) — Difficulty-select (AoW; у Stick War Legacy — Normal, Hard, Insane). [Джерело](<https://www.crazygames.com/game/age-of-war>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`mode-select` — Екран-список варіантів перед грою: класика / на час / нескінченний / versus, легко–важко.

## Непевне
Каталог позначає цю картку як архівну.

---
id: projectile-collision
written: template
kind: catalog
name_ua: "Зіткнення снарядів"
zone: entities/combat
games: 5
coin: tin
coin_seen: {}
---
# Зіткнення снарядів

## Суть
Два снаряди зустрілись — обидва зникають (кулі Battle City гасять одна одну) або сильніший гасить слабшого; зустрічні ловляться й тоді, коли за тік помінялися клітинами, а не проскакують один крізь одного. Снаряди, що просто пролітають один крізь одного, — ще не ця картка.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які клітини або об’єкти зачіпає постріл | Постріл і бомби · ракети в midrow · Постріл гравця летить углиб смуги й може збити ворожий постріл. | `maze-arcade/space-invaders` · `tower-lanes/cobalt-core` · `maze-arcade/tempest` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які клітини або об’єкти зачіпає постріл».

## Приклади
1. **Space Invaders (Космічні загарбники)** (`maze-arcade/space-invaders`) — Постріл і бомби. [Джерело](<https://www.computerarcheology.com/Arcade/SpaceInvaders/>)
2. **Cobalt Core** (`tower-lanes/cobalt-core`) — Ракети в midrow. [Джерело](<https://store.steampowered.com/app/2179850/Cobalt_Core>)
3. **Tempest** (`maze-arcade/tempest`) — Постріл гравця летить углиб смуги й може збити ворожий постріл. [Джерело](<https://en.wikipedia.org/wiki/Tempest_(video_game)>)
4. **Battle City (Танчики) і Tank Battalion** (`maze-arcade/battle-city`) — Снаряд — летить прямо до перешкоди; знищує цеглу, танк, базу; зустрічний снаряд — обидва зникають. [Джерело](<https://en.wikipedia.org/wiki/Battle_City>)
5. **ZZT** · **Для першого прототипу** (`maze-arcade/zzt`) — Куля — летить прямо; шкодить гравцю або вбиває істоту; розбиває ламкі стіни. [Джерело](<https://en.wikipedia.org/wiki/ZZT>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`projectile-shot` — Стрілець породжує снаряд у бік погляду.

## Непевне
—

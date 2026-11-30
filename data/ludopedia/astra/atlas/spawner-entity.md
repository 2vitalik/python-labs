---
id: spawner-entity
written: template
kind: catalog
name_ua: "Сутність-генератор"
zone: entities/spawn
games: 48
coin: bronze
coin_seen: {}
---
# Сутність-генератор

## Суть
Gauntlet, Chip's Challenge (клон-машина), Rogue: породжує ворогів, доки її не знищено/не натиснуто.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що виникає після події і де саме | служба випускає ходока · материнські кораблі · Yoyo-kun з блоків | `build-sim/caesar-3` · `tower-lanes/unstoppable-gorg` · `dig-gravity/gussun-oyoyo` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що виникає після події і де саме».

## Приклади
1. **Caesar III** (`build-sim/caesar-3`) — Будівля-служба (префектура, інженерний пост, храм, школа, лікар, баня, театр, ринок…) — випускає ходока, лише якщо має працівників і торкається дороги. [Джерело](<https://en.wikipedia.org/wiki/Caesar_III>)
2. **Unstoppable Gorg** (`tower-lanes/unstoppable-gorg`) — Вороги вилітають із материнських кораблів на краях екрана маршрутами, що змінюються між хвилями. [Джерело](<https://en.wikipedia.org/wiki/Unstoppable_Gorg>)
3. **Gussun Oyoyo (ぐっすんおよよ)** (`dig-gravity/gussun-oyoyo`) — Yoyo-kun — вилазить із поставлених блоків, іноді просто під ногами героя. [Джерело](<https://ja.wikipedia.org/wiki/ぐっすんおよよ>)
4. **Temple of Snek** (`thinky/temple-of-snek`) — Двері-спавнер — безкінечно випускають NPC у кімнату. [Джерело](<https://store.steampowered.com/app/1208590/Temple_Of_Snek/>)
5. **Dot Valley** · **Для першого прототипу** (`dig-gravity/dot-valley`) — Генератор алмазів — породжує алмази; на деяких рівнях треба знищити або заткнути. [Джерело](<http://www.onlinespiele.de/ANLEIT3.HTM>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`drop-on-death` — Знищений ворог лишає по собі предмет — завжди чи з шансом (бонус з «червоного» танка в Battle City, лут у роглайках).

## Непевне
Каталог позначає цю картку як архівну.

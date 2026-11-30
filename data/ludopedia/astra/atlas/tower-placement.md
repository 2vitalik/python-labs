---
id: tower-placement
written: template
kind: catalog
name_ua: "Розстановка веж на сітці"
zone: entities/combat
games: 44
coin: bronze
coin_seen: {"bronze": 1}
---
# Розстановка веж на сітці

## Суть
Вежа займає клітини, має вартість, часом формує лабіринт (Fieldrunners). Спершу задай позиції учасників і відтвори один удар. Перевір його наслідок окремо для цілі в зоні дії та поза нею.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Чим обмежено місце викладання | будівлі біля шахт · турелі Armoury · бійці на сітці смуги | `dig-gravity/wall-world` · `build-sim/steamworld-build` · `tower-lanes/legion-td` |

У каталозі слотів немає. Для обговорення можна взяти вісь «чим обмежено місце викладання».

## Приклади
1. **Wall World** (`dig-gravity/wall-world`) — Будівлі: турель, ремонтна станція, комбайн — ставляться біля шахт; автоматично стріляють / лікують / добувають. [Джерело](<https://store.steampowered.com/app/2187290/Wall_World/>)
2. **SteamWorld Build** (`build-sim/steamworld-build`) — Armoury: Thumper, Grenade / Flame / Lightning Turret — пастки й турелі проти монстрів. [Джерело](<https://en.wikipedia.org/wiki/SteamWorld_Build>)
3. **Legion TD / Legion TD 2** (`tower-lanes/legion-td`) — Кожен гравець має свою смугу: у фазі будування ставить бійців (юнітів-«веж») на сітку смуги, у фазі бою хвиля монстрів іде смугою, а бійці самі бʼються з нею (гравець не керує). [Джерело](<https://en.wikipedia.org/wiki/Legion_TD>)
4. **The Last Spell** (`tactics/the-last-spell`) — Гра чергує дві фази: день — економіка й будування (гроші, матеріали, робітники, стіни, вежі, найм), ніч — покрокова битва на квадратній сітці проти сотень нежиті, що суне до кола. [Джерело](<https://en.wikipedia.org/wiki/The_Last_Spell>)
5. **Unstoppable Gorg** · **Для першого прототипу** (`tower-lanes/unstoppable-gorg`) — Ресурсний і дослідницький супутник займають бойові слоти: економіка проти оборони. [Джерело](<https://en.wikipedia.org/wiki/Unstoppable_Gorg>)

## Ціна
Каталог — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`tower-range` — Радіус/форма дії вежі.

## Непевне
Каталог позначає цю картку як архівну.

---
id: mimic-copy
written: template
kind: new
name_ua: "Двійник повторює ввід"
zone: entities/move
games: 10
coin: bronze
coin_seen: {"bronze": 3}
---
# Двійник повторює ввід

## Суть
Двійник повторює ввід. Один описаний варіант — «мавпа повторює рухи свого цуценяти». Побудуй маленьке поле з краєм і перешкодою. Один виклик правила має повертати наступну позицію сутності для кожного з цих випадків.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як перетворюються команди руху | мавпа повторює рухи свого цуценяти · голем · робопес | `thinky/pup-champs` · `dig-gravity/sub-terra-draconis` · `roguelike/fidel-dungeon-rescue` |

Для чернетки можна взяти вісь «як перетворюються команди руху».

## Приклади
1. **Pup Champs** (`thinky/pup-champs`) — Мавпа повторює рухи свого цуценяти. [Джерело](<https://store.steampowered.com/app/2848800/Pup_Champs/>)
2. **Sub Terra Draconis** (`dig-gravity/sub-terra-draconis`) — Голем. [Джерело](<https://store.steampowered.com/app/781840/Sub_Terra_Draconis/>)
3. **Fidel Dungeon Rescue** (`roguelike/fidel-dungeon-rescue`) — Робопес. [Джерело](<https://store.steampowered.com/app/573170/Fidel_Dungeon_Rescue/>)
4. **Treasure 'n Trio** (`push-slide/treasure-n-trio`) — Двійник повторює рухи героя із затримкою. [Джерело](<https://tntstudio.itch.io/treasure-n-trio-demo>)
5. **The Bugs Bunny Crazy Castle** · **Для першого прототипу** (`grid-platformer/bugs-bunny-crazy-castle`) — Сутність повторює наступний напрямок гравця (рожевий Сильвестр, Даффі). [Джерело](<https://en.wikipedia.org/wiki/The_Bugs_Bunny_Crazy_Castle>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`sync-avatars` — Один ввід рухає кілька аватарів.

## Непевне
—

## Чернетка картки
```yaml
- mimic-copy: "🥉 Двійник повторює ввід ✍️ — Двійник повторює ввід."
```

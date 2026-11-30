---
id: stat-gems
written: template
kind: new
name_ua: "Постійні +ATK/+DEF/+HP предмети"
zone: entities/state
games: 7
coin: wood
coin_seen: {"wood": 2}
---
# Постійні +ATK/+DEF/+HP предмети

## Суть
Постійні +ATK/+DEF/+HP предмети. Запиши початкове значення властивості й подію, після якої воно змінюється. Для перевірки порівняй стан сутності до і після цієї події.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які властивості дає розвиток персонажа | Постійні +ATK/+DEF/+HP предмети · Кристал ATK / DEF — постійно · Самоцвіт ATK / DEF — постійне посилення | `roguelike/magic-tower` · `roguelike/drod-rpg` · `roguelike/dungeonup` |

Для чернетки можна взяти вісь «які властивості дає розвиток персонажа».

## Приклади
1. **Tower of the Sorcerer / Magic Tower (魔塔)** (`roguelike/magic-tower`) — Постійні +ATK/+DEF/+HP предмети. [Джерело](<https://thinkygames.com/games/tower-of-the-sorcerer/>)
2. **DROD RPG: Tendry's Tale (+ DROD RPG 2)** (`roguelike/drod-rpg`) — Кристал ATK / DEF — постійно. [Джерело](<https://store.steampowered.com/app/351330/>)
3. **DungeonUp** (`roguelike/dungeonup`) — Самоцвіт ATK / DEF — постійне посилення. [Джерело](<https://store.steampowered.com/app/388620/DungeonUp/>)
4. **Achronal Dungeon** (`roguelike/achronal-dungeon`) — Наведення миші — інспекція клітини (назва, стати, «You would lose N HP», «+N ATK or +1 DEF would help!»). [Джерело](<https://patashu.itch.io/achronal-dungeon>)
5. **Requiem of Reuinis (列乌尼斯的挽歌)** · **Для першого прототипу** (`roguelike/requiem-of-reuinis`) — Постійний +ATK / +DEF. [Джерело](<https://store.steampowered.com/app/3371260/Requiem_of_Reuinis/>)

## Ціна
Запропонована ціна — ☘️. У файлах ігор — ☘️ 2. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`inventory-items` — Ввід — клавіша чи вибір у вікні інвентаря — застосовує предмет із запасу: він діє (зілля лікує, сувій відкриває мапу) і витрачається.

## Непевне
—

## Чернетка картки
```yaml
- stat-gems: "☘️ Постійні +ATK/+DEF/+HP предмети ✍️ — Постійні +ATK/+DEF/+HP предмети."
```

---
id: spawn-schedule
written: template
kind: catalog
name_ua: "Спавн за розкладом"
zone: entities/spawn
games: 75
coin: tin
coin_seen: {"tin": 1}
---
# Спавн за розкладом

## Суть
Нові вороги чи предмети зʼявляються кожні N тіків, доки на полі менше ліміту (ворожі танки в Battle City, кажани з гнізда). Поява за подією (знищив — прийшов новий) — «Підкріплення»; хвилями з паузами й фінальною хвилею — «Хвилі ворогів».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Об’єкт і його поведінка | люк і release rate · хвилі з прапорцями · Crazy Train за таймером станції | `dig-gravity/lemmings` · `tower-lanes/plants-vs-zombies` · `maze-arcade/loco-motion` |

У картці вже є `every` (Кожні), `max_alive` (Макс. на полі).

## Приклади
1. **Lemmings** (`dig-gravity/lemmings`) — Люк (entrance) — випускає лемінгів по одному з інтервалом за release rate. [Джерело](<https://en.wikipedia.org/wiki/Lemmings_(video_game)>)
2. **Plants vs. Zombies (Рослини проти зомбі)** (`tower-lanes/plants-vs-zombies`) — Хвилі з прапорцями. [Джерело](<https://en.wikipedia.org/wiki/Plants_vs._Zombies_(video_game)>)
3. **Loco-Motion (Guttang Gottong)** (`maze-arcade/loco-motion`) — Бонус-таймер станції — залишок → очки; 0 → Crazy Train або вибух станції. [Джерело](<https://archive.org/details/arcade_locomotn>)
4. **Rail Route** (`connect-rotate/rail-route`) — Границі мапи — sink-станції: тут поїзди зʼявляються і зникають. [Джерело](<https://store.steampowered.com/app/1124180/Rail_Route/>)
5. **Inscryption (Act 1)** · **Для першого прототипу** (`tower-lanes/inscryption`) — AI Leshy як сценарій черги за ходами (spawn-schedule) — ; справжній AI. [Джерело](<https://en.wikipedia.org/wiki/Inscryption>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`enemy-waves` — Вороги йдуть хвилями за розкладом рівня: у кожної хвилі свій склад і пауза перед нею, остання — велика фінальна.

## Непевне
—

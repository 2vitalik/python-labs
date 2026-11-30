---
id: splitter-balance
written: template
kind: new
name_ua: "Розгалужувач 1:1 з пріоритетом/фільтром"
zone: entities/interact
games: 5
coin: bronze
coin_seen: {"bronze": 1}
---
# Розгалужувач 1:1 з пріоритетом/фільтром

## Суть
Розгалужувач 1:1 з пріоритетом/фільтром. Задай дві сутності на малому полі й перевір, що після їхньої взаємодії змінилися саме передбачені властивості.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| За якою ознакою обирають об’єкт із потоку | Розгалужувач 1:1 з пріоритетом/фільтром · сплітер по черзі · роутер | `build-sim/factorio-belts` · `dig-gravity/3d-lemmings` · `build-sim/mindustry` |

Для чернетки можна взяти вісь «за якою ознакою обирають об’єкт із потоку».

## Приклади
1. **Factorio — клітинна логістика (конвеєри, маніпулятори, мережі)** (`build-sim/factorio-belts`) — Розгалужувач 1:1 з пріоритетом/фільтром. [Джерело](<https://wiki.factorio.com/Belt_transport_system>)
2. **3D Lemmings** (`dig-gravity/3d-lemmings`) — Сімʼя «поворот при контакті»: Turner (вибір ліво/право), дефлектор (90° / 180° за гранню), сплітер (по черзі) — кожен, сімʼя. [Джерело](<https://en.wikipedia.org/wiki/3D_Lemmings>)
3. **Mindustry — клітинна логістика й оборона** (`build-sim/mindustry`) — Роутер. [Джерело](<https://mindustrygame.github.io/wiki/>)
4. **Factory Town** (`build-sim/factory-town`) — Splitter з Output Ratio і Overflow Hold/Bypass (балансування потоків). [Джерело](<https://store.steampowered.com/app/860890/Factory_Town/>)
5. **shapez** · **Для першого прототипу** (`build-sim/shapez`) — Склад (storage) — тримає надлишок; віддає з пріоритетом лівого виходу — працює як overflow-gate. [Джерело](<https://store.steampowered.com/app/1318690>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`beam-splitter` — Дільник променя.

## Непевне
—

## Чернетка картки
```yaml
- splitter-balance: "🥉 Розгалужувач 1:1 з пріоритетом/фільтром ✍️ — Розгалужувач 1:1 з пріоритетом/фільтром."
```

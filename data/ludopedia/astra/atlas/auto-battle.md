---
id: auto-battle
written: template
kind: new
name_ua: "Автобій без участі гравця"
zone: game-logic/opponent
games: 15
coin: bronze
coin_seen: {"bronze": 1, "silver": 1}
---
# Автобій без участі гравця

## Суть
Автобій без участі гравця. Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як вибирається наступна дія суперника | Автобій без участі гравця · Бій веде CPU · Автоматичний бій: обидва бʼють без участі гравця | `tower-lanes/teamfight-tactics` · `tactics/dynasty-tactics` · `roguelike/sword-of-fargoal` |

Для чернетки можна взяти вісь «як вибирається наступна дія суперника».

## Приклади
1. **Teamfight Tactics (TFT)** (`tower-lanes/teamfight-tactics`) — Автобій без участі гравця. [Джерело](<https://en.wikipedia.org/wiki/Teamfight_Tactics>)
2. **Dynasty Tactics** (`tactics/dynasty-tactics`) — Бій веде CPU. [Джерело](<https://en.wikipedia.org/wiki/Dynasty_Tactics>)
3. **Sword of Fargoal** (`roguelike/sword-of-fargoal`) — Автоматичний бій: обидва бʼють без участі гравця. [Джерело](<https://en.wikipedia.org/wiki/Sword_of_Fargoal>)
4. **The King Is Watching** (`build-sim/the-king-is-watching`) — Юніт — сам іде в бій і атакує ворогів. [Джерело](<https://store.steampowered.com/app/2753900/The_King_is_Watching/>)
5. **Maze Keeper** · **Для першого прототипу** (`tower-lanes/maze-keeper`) — Автобій з ініціативою за Agility і енергією, що дорожчає без шкоди. [Джерело](<https://store.steampowered.com/app/2940990/Maze_Keeper/>)

## Ціна
Запропонована ціна — 🥉. У файлах ігор — 🥉 1 · 🥈 1. Серед оцінок є така сама монетка. Для порівняння варто однаково зафіксувати параметр «як вибирається наступна дія суперника».

## Сусіди
`online-multiplayer` — Двоє грають одну партію з різних компʼютерів: ходи йдуть через сервер чи сокет, стан в обох однаковий — живо або заочно, коли партія лежить на сервері й суперник ходить, щойно зайде.

## Непевне
—

## Чернетка картки
```yaml
- auto-battle: "🥉 Автобій без участі гравця ✍️ — Автобій без участі гравця."
```

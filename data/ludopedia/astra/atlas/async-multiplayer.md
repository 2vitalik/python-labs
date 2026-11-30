---
id: async-multiplayer
written: template
kind: catalog
name_ua: "Хід поштою"
zone: game-logic/opponent
games: 28
coin: silver
coin_seen: {"silver": 1}
---
# Хід поштою

## Суть
Letterpress, Words With Friends: партія триває днями, нотифікації про хід. Визнач, які дії може подати кожен учасник і в якій черзі їх застосовують до спільної позиції.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як гравці передають або узгоджують свої ходи | партії ходами через сервер розробника, можна повернутися за кілька днів · ) — партії короткі за кількістю ходів · партії днями | `tactics/unity-of-command` · `chess-abstract/multi-move-chess` · `word-number/yushino` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як гравці передають або узгоджують свої ходи».

## Приклади
1. **Unity of Command: Stalingrad Campaign** (`tactics/unity-of-command`) — Async-multiplayer: партії ходами через сервер розробника, можна повернутися за кілька днів; replay (History Mode); редактор і community scenarios. [Джерело](<https://store.steampowered.com/app/218090/Unity_of_Command_Stalingrad_Campaign/>)
2. **Шахи з серіями ходів (Marseillais, Progressive)** (`chess-abstract/multi-move-chess`) — Online-multiplayer / гра поштою (async-multiplayer) — партії короткі за кількістю ходів. [Джерело](<https://en.wikipedia.org/wiki/Marseillais_chess>)
3. **Yushino** (`word-number/yushino`) — Async-multiplayer: push-сповіщення «твій хід», кілька партій паралельно, нагадування (turn-reminder), авто-резиґнація неактивних. [Джерело](<https://www.148apps.com/words-with-friends/yushino-review/>)
4. **Super Auto Pets** (`tower-lanes/super-auto-pets`) — Async-multiplayer (Arena) і синхронний/асинхронний Versus 1v1 або 8; leaderboard-online тижневий. [Джерело](<https://en.wikipedia.org/wiki/Super_Auto_Pets>)
5. **Ticket to Ride** · **Для першого прототипу** (`board-digital/ticket-to-ride`) — Lobby-window: онлайн-партії, асинхронні ігри. [Джерело](<https://en.wikipedia.org/wiki/Ticket_to_Ride_(board_game)>)

## Ціна
Каталог — 🥈. У файлах ігор — 🥈 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`online-multiplayer` — Двоє грають одну партію з різних компʼютерів: ходи йдуть через сервер чи сокет, стан в обох однаковий — живо або заочно, коли партія лежить на сервері й суперник ходить, щойно зайде.

## Непевне
Каталог позначає цю картку як архівну.

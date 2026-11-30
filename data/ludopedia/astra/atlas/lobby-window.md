---
id: lobby-window
written: template
kind: catalog
name_ua: "Лобі мультиплеєра"
zone: interface/menus
games: 34
coin: tin
coin_seen: {}
---
# Лобі мультиплеєра

## Суть
Вікно перед мережевою грою: список гравців чи кімнат, хто готовий, кнопка «Почати» — партія стартує, коли всі зібрались. Сама мережева гра — «Онлайн-партія».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | онлайн: підбір суперника, запрошення друга, вибір з 5 мап, швидкість відновлення AP, туман,… · ) — чат, список гравців з номерами й командами, кнопка «Start game» (лише модератор каналу) · Massive Assault Network 2: підбір суперника, рейтинги, турніри, кланові війни | `chess-abstract/hyper-chinese-chess` · `falling-match/tetrinet` · `tactics/massive-assault` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **Hyper Chinese Chess (即时象棋：旧棋新弈, сянці в реальному часі)** (`chess-abstract/hyper-chinese-chess`) — Match-setup / lobby-window онлайн: підбір суперника, запрошення друга, вибір з 5 мап, швидкість відновлення AP, туман, фракція шахів; loading-screen при зʼєднанні. [Джерело](<https://store.steampowered.com/app/4059530/>)
2. **TetriNET** (`falling-match/tetrinet`) — Custom: «partyline» (lobby-window) — чат, список гравців з номерами й командами, кнопка «Start game» (лише модератор каналу). [Джерело](<https://en.wikipedia.org/wiki/TetriNET>)
3. **Massive Assault** (`tactics/massive-assault`) — Lobby-window — Massive Assault Network 2: підбір суперника, рейтинги, турніри, кланові війни. [Джерело](<https://ru.wikipedia.org/wiki/Massive_Assault>)
4. **Infiniminer** (`dig-gravity/infiniminer`) — Lobby-window — браузер серверів (публічний список, повні сервери притемнені, «Connecting…»). [Джерело](<https://en.wikipedia.org/wiki/Infiniminer>)
5. **Cottage Garden (Сільський сад)** · **Для першого прототипу** (`board-digital/cottage-garden`) — Lobby-window: рейтингова / звичайна онлайн-гра, крос-платформа. [Джерело](<https://www.ultraboardgames.com/cottage-garden/game-rules.php>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`online-multiplayer` — Двоє грають одну партію з різних компʼютерів: ходи йдуть через сервер чи сокет, стан в обох однаковий — живо або заочно, коли партія лежить на сервері й суперник ходить, щойно зайде.

## Непевне
—

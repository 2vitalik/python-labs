---
id: online-multiplayer
written: template
kind: catalog
name_ua: "Онлайн-партія"
zone: game-logic/opponent
games: 199
coin: gold
coin_seen: {"gold": 3}
---
# Онлайн-партія

## Суть
Двоє грають одну партію з різних компʼютерів: ходи йдуть через сервер чи сокет, стан в обох однаковий — живо або заочно, коли партія лежить на сервері й суперник ходить, щойно зайде. Лобі — вікно «Лобі мультиплеєра»; переслати позицію рядком без сервера — «Стан гри як рядок-код».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Як гравці передають або узгоджують свої ходи | Ai-opponent-levels, online-multiplayer, hotseat · до 8 гостей: відвідувачі-поливальники підіймають шанс з 5% до 80% · ranked і casual, live і кореспонденція, турніри | `board-digital/catan` · `build-sim/acnh-flowers` · `chess-abstract/quantum-chess` |

У каталозі слотів немає. Для обговорення можна взяти вісь «як гравці передають або узгоджують свої ходи».

## Приклади
1. **Catan** (`board-digital/catan`) — Ai-opponent-levels, online-multiplayer, hotseat — у цифрових версіях: MSN Catan Online (2005), Xbox Live Arcade (2007), PS3 (2008), DS (2009), iOS (2009), Android (2011), Creators Edition на Steam (2013), Catan Universe (2017), Switch (2019). [Джерело](<https://en.wikipedia.org/wiki/Catan>)
2. **Animal Crossing — New Horizons (схрещування квітів)** (`build-sim/acnh-flowers`) — Online-multiplayer до 8 гостей: відвідувачі-поливальники підіймають шанс з 5% до 80% — соціальна механіка всередині генетики. [Джерело](<https://joeyparrish.github.io/acnh-flowers/>)
3. **Quantum Chess (Квантові шахи, Cantwell)** (`chess-abstract/quantum-chess`) — Online-multiplayer: ranked і casual, live і кореспонденція, турніри (Swiss, round robin, knockout, arena), кросплей з браузером; spectator з годинниками; turn notifications. [Джерело](<https://store.steampowered.com/app/453870/Quantum_Chess/>)
4. **Teardown** (`dig-gravity/teardown`) — Online-multiplayer до 12 гравців: кооп-кампанія, sandbox, deathmatch, team deathmatch, capture the flag. [Джерело](<https://en.wikipedia.org/wiki/Teardown_(video_game)>)
5. **Сучасні mazing-TD (Electromaze, Tower Maze Defense, Thornline TD, Maul Tactics, Back to the Roots 2)** · **Для першого прототипу** (`tower-lanes/mazing-td-modern`) — До 8 гравців (Thornline), 1v1 і FFA 2–4 (Maul), 1v1 (BttR2). [Джерело](<https://store.steampowered.com/app/5300580/Thornline_TD_Maze_Tower_Defense/>)

## Ціна
Каталог — 🥇. У файлах ігор — 🥇 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`state-string` — Поточну позицію можна скопіювати рядком (Sokoban RLE, 36 символів Rush Hour) і вставити назад — гра відновлюється.

## Непевне
—

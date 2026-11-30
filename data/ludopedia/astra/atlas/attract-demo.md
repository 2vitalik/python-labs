---
id: attract-demo
written: template
kind: catalog
name_ua: "Демо-режим: гра грає сама"
zone: interface/menus
games: 24
coin: tin
coin_seen: {}
---
# Демо-режим: гра грає сама

## Суть
Поки ніхто не натискає, гра грає сама — записані ходи чи простий бот — і показує, як у неї грати; будь-яка клавіша повертає в меню (аркади Pac-Man, Lode Runner). Запис і програвання ходів — «Запис партії й повтор», бот-суперник — «AI-суперник»; тут — запуск після простою й вихід з клавіші.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які дані показано і що можна зробити з цього екрана | квадрат і плюс відскакують по діагоналі в лабіринті, що змінюється · демо переходу до наступної піраміди після кожної 10-ї стадії · A показує титульний екран: Start | `maze-arcade/gotcha` · `grid-platformer/kings-valley-2` · `falling-match/puzzle-link` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які дані показано і що можна зробити з цього екрана».

## Приклади
1. **Gotcha (Atari, 1973)** (`maze-arcade/gotcha`) — Attract-demo — квадрат і плюс відскакують по діагоналі в лабіринті, що змінюється; рахунок обнулено. [Джерело](<https://en.wikipedia.org/wiki/Gotcha_(video_game)>)
2. **King's Valley II: The Seal of El Giza** (`grid-platformer/kings-valley-2`) — Attract-demo — демо переходу до наступної піраміди після кожної 10-ї стадії. [Джерело](<https://ja.wikipedia.org/wiki/王家の谷_エルギーザの封印>)
3. **Puzzle Link (Renketsu Puzzle Tsunagete Pon!)** (`falling-match/puzzle-link`) — Attract-demo → A показує титульний екран: Start · Opt. [Джерело](<https://en.wikipedia.org/wiki/Puzzle_Link>)
4. **Hyper Chinese Chess (即时象棋：旧棋新弈, сянці в реальному часі)** (`chess-abstract/hyper-chinese-chess`) — Main-menu: фоном програються демонстрації розвʼязків ендшпілів (attract-demo, v2.0.0). [Джерело](<https://store.steampowered.com/app/4059530/>)
5. **Miner 2049er** · **Для першого прототипу** (`grid-platformer/miner-2049er`) — Attract-demo — по колу титул, рекорди й зразок гри на станції 1. [Джерело](<https://en.wikipedia.org/wiki/Miner_2049er>)

## Ціна
Каталог — 🌳. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`ai-opponent` — Компʼютер грає за цілу сторону в покроковій грі — шахи, шашки, хрестики-нулики, реверсі: щоходу обирає один хід серед усіх дозволених.

## Непевне
—

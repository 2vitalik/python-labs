---
id: fill-hole
written: template
kind: catalog
name_ua: "Блок засипає дірку"
zone: entities/interact
games: 45
coin: tin
coin_seen: {"wood": 3, "tin": 5}
---
# Блок засипає дірку

## Суть
Обʼєкт, заштовхнутий у яму, зникає разом з нею — клітина стає звичайною підлогою, по якій можна пройти (Kwirk, A Monster's Expedition).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Який стан має клітина після взаємодії | Блок засипає дірку · Обʼєкт заповнює яму/воду · дерев'яний камінь і мости | `push-slide/kwirk` · `thinky/a-monsters-expedition` · `connect-rotate/oxyd` |

У каталозі слотів немає. Для обговорення можна взяти вісь «який стан має клітина після взаємодії». Серед тегів є кандидати у слоти: «Тип заповнювача ↔ тип ями» (1). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Kwirk (Puzzle Boy)** (`push-slide/kwirk`) — Дірка — непрохідна для персонажа; блок над діркою падає й засипає її. [Джерело](<https://en.wikipedia.org/wiki/Kwirk>)
2. **A Monster's Expedition** (`thinky/a-monsters-expedition`) — Обʼєкт заповнює яму/воду. [Джерело](<https://en.wikipedia.org/wiki/A_Monster%27s_Expedition>)
3. **Oxyd (+ Enigma)** (`connect-rotate/oxyd`) — Дерев'яний камінь (box) — штовхається; у воді/прірві/болоті стає мостом. [Джерело](<https://en.wikipedia.org/wiki/Oxyd>)
4. **Ms. Pac-Man Maze Madness** (`maze-arcade/ms-pac-man-maze-madness`) — Дорогу перекривають рухомі блоки (штовхати в ями — вийде місток), вибухові ящики, замкнені двері з ключами, перемикачі в певному порядку, пружини, що перекидають через стіни. [Джерело](<https://en.wikipedia.org/wiki/Ms._Pac-Man_Maze_Madness>)
5. **Mole Mania** · **Для першого прототипу** (`dig-gravity/mole-mania`) — Засипати яму бочкою/капустою: обʼєкт зникає, клітина змінює тип. [Джерело](<https://en.wikipedia.org/wiki/Mole_Mania>)

## Ціна
Каталог — 🌳. У файлах ігор — ☘️ 3 · 🌳 5. Серед оцінок є така сама монетка.

## Сусіди
`dig-hole` — Ввід риє яму в цеглі збоку-знизу від аватара: клітина на час стає порожньою, і ворог у неї провалюється (Lode Runner).

## Непевне
—

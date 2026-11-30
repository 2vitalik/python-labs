---
id: pass-turn
written: template
kind: catalog
name_ua: "Пас, коли нема ходів"
zone: game-logic/opponent
games: 38
coin: wood
coin_seen: {"wood": 3}
---
# Пас, коли нема ходів

## Суть
Сторона, якій нема куди ходити, пропускає хід — і хід переходить до суперника, гра не зависає (Reversi, Ataxx, го).

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Чиї дії відбуваються під час пропуску | Пас без ходів · пропуск без форми · вимушений пас | `chess-abstract/reversi` · `board-digital/tetris-link` · `word-number/triolet` |

У каталозі слотів немає. Для обговорення можна взяти вісь «чиї дії відбуваються під час пропуску».

## Приклади
1. **Reversi / Othello (Реверсі)** (`chess-abstract/reversi`) — Confirm-dialog / toast: «Нема ходів — пас». [Джерело](<https://en.wikipedia.org/wiki/Reversi>)
2. **Tetris Link** (`board-digital/tetris-link`) — Кубик з wild-гранню, пропуск ходу при відсутній формі або коли нема місця. [Джерело](<https://www.ultraboardgames.com/tetris-link/game-rules.php>)
3. **Triolet** (`word-number/triolet`) — Альтернативи: обмін 1–3 плиток (мішок ≥ 5) або вимушений пас. [Джерело](<https://en.gigamic.com/family-games/1214-triolet.html>)
4. **Bomb Busters** (`hidden-deduction/bomb-busters`) — Без дротів. [Джерело](<https://rulespal.com/bomb-busters/rulebook>)
5. **Onitama** · **Для першого прототипу** (`chess-abstract/onitama`) — Пас картою без ходу — але легко забути при генерації ходів. [Джерело](<https://en.wikipedia.org/wiki/Onitama>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 3. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`speed-turn-order` — Черга ходів юнітів за швидкістю.

## Непевне
—

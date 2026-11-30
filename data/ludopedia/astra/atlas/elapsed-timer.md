---
id: elapsed-timer
written: template
kind: catalog
name_ua: "Секундомір партії"
zone: game-logic/score
games: 7
coin: wood
coin_seen: {"wood": 1}
---
# Секундомір партії

## Суть
Гра міряє час від першого ходу до перемоги чи поразки: секундомір видно на екрані, на паузі він стоїть, на фініші зупиняється, а результат іде в підсумок і рекорд. Відлік до нуля — «Вичерпано час», залишок часу в очки — «Бонус за час».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яку величину показують і коли вона змінюється | Секундомір від першого кліку · HUD Janko: timer-elapsed у двох видах · секундомір стадії | `hidden-deduction/sudo-sweep` · `pencil-logic/stitches` · `push-slide/pygmalion` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яку величину показують і коли вона змінюється».

## Приклади
1. **Sudo Sweep** (`hidden-deduction/sudo-sweep`) — Статичний пазл; секундомір стартує з першого кліку і показується в кінці. [Джерело](<https://gamesforcrows.itch.io/sudo-sweep>)
2. **Stitches (Стібки)** (`pencil-logic/stitches`) — HUD Janko: timer-elapsed у двох видах — Brutto (з відкриття сторінки) і Netto (оцінка активного часу без пауз). [Джерело](<https://www.puzzle-stitches.com/>)
3. **Pygmalion** (`push-slide/pygmalion`) — Секундомір стадії. [Джерело](<https://store.steampowered.com/app/2234960/Pygmalion/>)
4. **Türen (Doors, Seethrough)** (`pencil-logic/tueren`) — Game-screen (Janko): діаграма, панель іконок (undo/redo, перевірка, підказка, розвʼязок, зум), timer-elapsed Brutto / Netto, навігація «Rätsel wählen · Zurück · Weiter». [Джерело](<https://www.janko.at/Raetsel/Tueren/index.htm>)
5. **Loopy River (Inkwell Games)** · **Для першого прототипу** (`pencil-logic/inkwell-loopy-river`) — Статичний пазл; таймер лише рахує час (пауза без фокуса вікна — налаштовується). [Джерело](<https://dailygamestoplay.com/games/loopy-river-inkwell-games>)

## Ціна
Каталог — ☘️. У файлах ігор — ☘️ 1. Усі однозначно прив’язані оцінки збігаються з цією ціною.

## Сусіди
`time-out` — Час рівня вийшов (лічильник «час» дійшов до 0) — мінус життя чи поразка (Frogger, Boulder Dash).

## Непевне
—

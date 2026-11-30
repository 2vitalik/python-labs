---
id: selection-highlight
written: template
kind: catalog
name_ua: "Виділена клітина/фігура"
zone: interface/hud
games: 93
coin: wood
coin_seen: {}
---
# Виділена клітина/фігура

## Суть
Обрана фігура чи клітина виділена рамкою або кольором і лишається виділеною, коли мишка чи курсор ідуть далі, — доки не зробиш хід, не скасуєш вибір чи не обереш іншу. Клітина під мишкою — «Підсвітка клітини під курсором», рамка, яку водиш клавішами, — «Воджу курсор клавішами».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які клітини або фігури позначає індикатор | для каменів росту поточного ходу (+ui:growth-preview), кнопки Pass / End turn / Resign · режим info-blk: підсвітка ланцюга під курсором · вільних плиток верхнього поверху | `chess-abstract/sygo` · `pencil-logic/chained-block` · `board-digital/dragon-castle` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які клітини або фігури позначає індикатор».

## Приклади
1. **Sygo (Сіґо)** (`chess-abstract/sygo`) — Для каменів росту поточного ходу (+ui:growth-preview), кнопки Pass / End turn / Resign. [Джерело](<https://en.wikipedia.org/wiki/Sygo>)
2. **Chained Block** (`pencil-logic/chained-block`) — Selection-highlight — режим info-blk: підсвітка ланцюга під курсором. [Джерело](<https://www.nikoli.co.jp/en/puzzles/chained-block/>)
3. **Dragon Castle** (`board-digital/dragon-castle`) — Вільних плиток верхнього поверху. [Джерело](<https://www.ultraboardgames.com/dragon-castle/game-rules.php>)
4. **Bomb Busters** (`hidden-deduction/bomb-busters`) — У цифровій версії клік по чужій плитці → вибір числа з власної руки (selection-highlight), окремі кнопки Solo Cut і Reveal Red, активні лише коли умова виконана; картки спорядження — кнопки з галочкою. [Джерело](<https://rulespal.com/bomb-busters/rulebook>)
5. **Alien Cartographer** · **Для першого прототипу** (`hidden-deduction/alien-cartographer`) — Підсвітити поселення клітини і обвести її сусідів за її кольором. [Джерело](<https://store.steampowered.com/app/3134580/Alien_Cartographer/>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`highlights` — Сімʼя підсвіток на полі: виділена клітина, легальні ходи, конфлікти, останній хід, досяжні клітини, зона ураження, намір ворога, шлях.

## Непевне
—

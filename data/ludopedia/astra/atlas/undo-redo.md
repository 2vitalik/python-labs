---
id: undo-redo
written: template
kind: catalog
name_ua: "Undo/redo ходів гри"
zone: game-logic/history
games: 265
coin: tin
coin_seen: {"tin": 23, "bronze": 3}
---
# Undo/redo ходів гри

## Суть
Скасування ходів: «Один крок назад» або «Скасування ходів без ліміту», поверх них — «Повернути скасоване» чи «Безперервне перемотування часу». Почати рівень наново — «Рестарт рівня з початку», скасування дій у редакторі рівнів — «Undo/redo в редакторі».

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Які зміни можна відкотити | Undo/redo на стеку станів або ходів (LURD · Undo ходів у грі · Тут ∞ до старту сесії, restart — теж крок | `push-slide/sokoban` · `thinky/stephens-sausage-roll` · `pencil-logic/tatham-collection` |

У каталозі слотів немає. Для обговорення можна взяти вісь «які зміни можна відкотити». Серед тегів є кандидати у слоти: «Чи зберігається команда розв’язувача в історії» (16), «Чи входить рестарт до історії ходів» (13), «Чи доступне скасування після смерті» (4). [Повний перелік і частоти](../01-tail.md).

## Приклади
1. **Sokoban (Сокобан)** (`push-slide/sokoban`) — Undo/redo на стеку станів або ходів (LURD — мінімальний журнал: великий літера = поштовх, тож undo знає, чи тягнути ящик назад). [Джерело](<https://en.wikipedia.org/wiki/Sokoban>)
2. **Stephen's Sausage Roll** (`thinky/stephens-sausage-roll`) — Undo ходів у грі. [Джерело](<https://en.wikipedia.org/wiki/Stephen%27s_Sausage_Roll>)
3. **Simon Tatham's Portable Puzzle Collection** (`pencil-logic/tatham-collection`) — Тут ∞ до старту сесії, restart — теж крок. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/>)
4. **TRAILS (PurpleSloth)** (`connect-rotate/trails-purplesloth`) — Кнопка запуску (Y на Xbox-геймпаді), покроковий перегляд, швидка правка маршруту, рестарт. [Джерело](<https://store.steampowered.com/app/3605120/Trails/>)
5. **Corrypt** · **Для першого прототипу** (`thinky/corrypt`) — Undo в межах кімнати (стек на кімнату, скидання при виході). [Джерело](<https://smestorp.itch.io/corrypt>)

## Ціна
Каталог — 🌳. У файлах ігор — 🌳 23 · 🥉 3. Серед оцінок є така сама монетка.

## Сусіди
`undo-step` — Клавіша (Z, Backspace) скасовує останній хід — поле, рахунок і лічильник ходів повертаються на крок назад.

## Непевне
—

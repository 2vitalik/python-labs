---
id: editor-erase
written: template
kind: catalog
name_ua: "Гумка"
zone: levels/editor
games: 24
coin: wood
coin_seen: {}
---
# Гумка

## Суть
Правий клік чи окрема клавіша прибирає елемент із клітини — лишається порожня підлога, а обраний у палітрі елемент лишається тим самим. Порожня підлога як ще один пункт палітри — це вже «Палітра елементів», не гумка.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що користувач може змінити або перевірити в редакторі | Editor-window · режим програмування · малювання складів і зон у самій грі | `program-robots/karel` · `maze-arcade/kcs-krazy-chase` · `build-sim/dwarf-fortress-tiles` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що користувач може змінити або перевірити в редакторі».

## Приклади
1. **Karel the Robot (Reeborg's World)** (`program-robots/karel`) — Editor-window — палітра: орієнтація робота (N/E/S/W/випадкова), обʼєкти, плитки, заливка, тверді обʼєкти (паркан, міст), декор, фон-картинка; меню Set dimensions · Robot · World · Goal (robot/wall/objects). [Джерело](<https://reeborg.ca/reeborg.html>)
2. **K.C.'s Krazy Chase!** (`maze-arcade/kcs-krazy-chase`) — Editor-window (режим програмування): лабіринт з координатами A–G × 1–9; лінії додаються й стираються з клавіатури. [Джерело](<https://en.wikipedia.org/wiki/K.C.%27s_Krazy_Chase!>)
3. **Dwarf Fortress — призначення клітин і рідини** (`build-sim/dwarf-fortress-tiles`) — Малювання складів і зон у самій грі. [Джерело](<https://dwarffortresswiki.org/index.php/Water>)
4. **Catrap (Pitman)** (`grid-platformer/catrap`) — Редактор кімнат 10×8 з тестом (як у картки in-game-editor). [Джерело](<https://en.wikipedia.org/wiki/Catrap>)
5. **Conway's Game of Life (Гра «Життя»)** · **Для першого прототипу** (`build-sim/game-of-life`) — Level-editor фактично = гра: малювання, гумка, прямокутне виділення, paste з поворотом. [Джерело](<https://copy.sh/life/>)

## Ціна
Каталог — ☘️. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`editor-palette` — Поруч із полем редактора — панель з усіма елементами рівня (стіна, ящик, ворог…): клік чи цифра обирає, що ставити, а обраний підсвічено.

## Непевне
—

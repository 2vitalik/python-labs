---
id: editor-undo
written: template
kind: catalog
name_ua: "Undo/redo в редакторі"
zone: levels/editor
games: 7
coin: bronze
coin_seen: {}
---
# Undo/redo в редакторі

## Суть
Скасування й повернення дій у редакторі рівнів: поставив не те, стер чи залив — Ctrl+Z, повернути — Ctrl+Y. Скасування ходів у самій грі — сімʼя «Undo/redo ходів гри», окрема робота.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Що користувач може змінити або перевірити в редакторі | Editor-window · Редактор: ЛКМ · Ctrl-клік — «піпетка»: скопіювати обʼєкт з дому в палітру | `program-robots/hexahedra` · `thinky/snekburd` · `roguelike/castle-doctrine` |

У каталозі слотів немає. Для обговорення можна взяти вісь «що користувач може змінити або перевірити в редакторі».

## Приклади
1. **Hexahedra** (`program-robots/hexahedra`) — Editor-window — редактор пазлів (розмір фабрики, джерела, цілі, дозволені пристрої, закріплені налаштування; undo, туторіал); вибір рівня і Workshop-пазли. [Джерело](<https://store.steampowered.com/app/1248420/Hexahedra/>)
2. **Snekburd** (`thinky/snekburd`) — Редактор: ЛКМ — малювати плитку, ПКМ — стерти, коліщатко або 0–9 — тип плитки, Ctrl+ЛКМ — піпетка, пробіл — грати/стоп, Ctrl+Z/Y — undo/redo, Ctrl+C/V — код рівня в буфер / з буфера. [Джерело](<https://werxzy.itch.io/snekburd>)
3. **The Castle Doctrine** (`roguelike/castle-doctrine`) — Ctrl-клік — «піпетка»: скопіювати обʼєкт з дому в палітру; Ctrl-Z — undo в редакторі; Enter — підтвердити «небезпечний» хід. [Джерело](<https://en.wikipedia.org/wiki/The_Castle_Doctrine>)
4. **The Powder Toy** (`dig-gravity/the-powder-toy`) — Штампи: S — зберегти штамп, L — останній штамп, K — бібліотека штампів; Ctrl+C/V/X; R / Shift+R — поворот і дзеркало при вставці; Ctrl+Z/Y — undo/redo. [Джерело](<https://powdertoy.co.uk/>)
5. **Super Mario Maker 2** · **Для першого прототипу** (`grid-platformer/super-mario-maker`) — Clear Check: не дати зберегти/викласти рівень, поки автор його не пройшов (простий аналог — editor-map-check з BFS ). [Джерело](<https://www.mariowiki.com/Super_Mario_Maker_2>)

## Ціна
Каталог — 🥉. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`undo-redo` — Скасування ходів: «Один крок назад» або «Скасування ходів без ліміту», поверх них — «Повернути скасоване» чи «Безперервне перемотування часу».

## Непевне
—

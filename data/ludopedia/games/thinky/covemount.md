---
title: Covemount
slug: covemount
aka: []
family: thinky
also: [push-slide]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2024
platforms: [web]
links:
  - {kind: itch, url: "https://hempuli.itch.io/covemount", best: true, note: "грати в браузері (Clickteam HTML5), безкоштовно; скриншот рівня: стіни, три X, три ящики, прапорець"}
  - {kind: other, url: "https://hempuli.itch.io/covemount/comments", note: "коментарі: цифри лічильника штовхаються, клавіші I X L C M додають до лічильника, кнопка й двері, без undo, розклад рівнів"}
  - {kind: other, url: "https://hempuli.itch.io/gridmount", note: "сусідня гра серії «Covemount-like» (той самий базовий Sokoban: X, ящики, прапорець)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Covemount+Hempuli", note: "пошук; проходження"}
stage: v1
coverage: 35
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, all-on-targets, reach-exit, button-toggle, move-counter, sequential-levels, skip-level, +counter-as-object, +counter-input-keys, +flag-after-targets]
proposes: ["+trigger:counter_digit_added", "+role:ui-object", "+card:counter-as-object", "+card:counter-input-keys"]
author: opus
date: 2026-11-23
---

# Covemount — Sokoban, де лічильник ходів лежить на полі: його цифри — теж ящики

## Суть
Безкоштовна браузерна мініатюра Hempuli (Arvi Teikari, автор Baba Is You), з якої почалася його серія «Covemount-like» (Mayban, Circlemount, Gridmount). Основа — звичайний Sokoban: заштовхати ящики на хрестики X, тоді дійти до прапорця. Трюк у назві (за автором — «a simple twist on the word movecount»): **цифри лічильника ходів — фізичні блоки на полі**, їх можна штовхати, ставити на X і на кнопки. Ящиків часто менше, ніж X, і бракує саме цифр — а щоб зʼявилась цифра десятків чи сотень, лічильник треба «накрутити», зокрема прихованими клавішами римських цифр I, X, L, C, M.

## Поле і час
- Квадратна сітка, маленькі кімнати в цегляних стінах (на скриншоті — 7×7 з обрамленням); графіка — чорно-білі ескізи.
- Хід = натискання клавіші; поза вводом нічого не змінюється (`time: turn`).
- Лічильник ходів — не HUD, а ряд блоків-цифр у кімнаті (?): кожен хід змінює цифру одиниць, перехід через 9, 99, 999… додає новий розряд — новий блок.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Персонаж | player | — | рух 4 напрямки; штовхає ящики й цифри |
| Ящик | object | — | зсувається на 1, якщо за ним вільно |
| Блок-цифра | object | розряд (одиниці, десятки, сотні…), значення = цифра лічильника | штовхається як ящик; показує свою цифру поточного числа ходів |
| Хрестик X | zone | — | ціль: має бути накритий ящиком чи цифрою |
| Прапорець | static | активний / ні | активується, коли всі X накриті; дійти — рівень пройдено |
| Кнопка | switch | — | блок на ній відчиняє двері (?) |
| Двері | gate | відчинені / зачинені | прохідні, доки на кнопці щось стоїть (?) |
| Цегляна стіна | static | — | непрохідна |
| Блок-літера | object | — | у рівні 12, за коментарем, літери теж рахуються як блоки (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(player, dir)`, `counter(moves, +1)`.
- КОЛИ `contact(player, box|digit)` → ЯКЩО `free(cell_behind)` → ТО `push`, `move(player, dir)`, `counter(moves, +1)`; інакше `block`.
- КОЛИ `counter(moves, ≥, 10)` (100, 1000…) → ТО `spawn(digit)` — новий розряд зʼявляється як блок (?); цифри наявних блоків оновлюються щоходу.
- КОЛИ `input(I|X|L|C|M)` → ТО `counter(moves, +1|+10|+50|+100|+1000)` без руху; D і V не працюють (D зайнята WASD, V автор «забув»).
- КОЛИ `all_on(box|digit, x)` → ТО `set_state(flag, active)`.
- КОЛИ `enter(player, flag)` → ЯКЩО `state(flag, active)` → ТО `win`, `next_level`.
- КОЛИ `enter(box|digit, button)` → ТО `set_state(door, open)`; КОЛИ `leave(box|digit, button)` → ТО `set_state(door, closed)` (?) — розвʼязок з коментаря: «цифру одиниць провести крізь двері, а цифру десятків лишити на кнопці».
- Напис MAX:N у деяких рівнях — `custom: «обмеження на лічильник»` (?); гравці повідомляють, що «закидати» лічильник клавішею M у пізніх рівнях працює.
- Перемога: усі X накриті, персонаж на прапорці. · Поразка: формально нема; undo нема — глухий кут лише рестартом (?). · Рахунку нема; лічильник — ресурс пазла, а не оцінка.

## Керування і ввід
- Стрілки або WASD — крок.
- I / X / L / C / M — додати 1 / 10 / 50 / 100 / 1000 до лічильника (C — «щоб пожаліти пальці гравців», за автором).
- Ctrl+Q — пропуск рівня (хоткей розробника, за коментарями); undo нема; клавіша рестарту — (?).

## Вікна, меню, HUD
- `game-screen`: кімната; окремого HUD нема — лічильник живе на полі блоками-цифрами (?), десь видно напис MAX:N.
- `end-screen` — фінальний екран «winer!» (за коментарями).
- Титулу, меню й вибору рівнів не бачив (?).

## Фічі поза полем
- `levels-sequential`: 13 рівнів (розклад з коментаря), без збережень, як у всій серії.
- `skip-level` — Ctrl+Q.
- Нема undo, налаштувань, рахунку.

## Варіації й родичі
- Серія Hempuli: `thinky/gridmount` (склеєні ребра сітки), Mayban, Circlemount — та сама основа, кожна «ламає» одну річ. Інші ігри, де інтерфейс чи правила — обʼєкти на полі: `thinky/baba-is-you`.
- Осі варіацій:
  - **що штовхається**: ящики (Sokoban) / слова правил (Baba) / цифри лічильника ходів (тут);
  - **лічильник ходів**: HUD / ліміт ходів (`move-limit`) / ресурс, що створює нові обʼєкти (тут);
  - **як змінити лічильник**: лише ходити / ще й «вписати» числа клавішами римських цифр (тут).

## Цікавинки для курсу
- Лічильник як обʼєкти поля: число → розряди → блоки, що оновлюють свою цифру щоходу й зʼявляються при переході через 10ⁿ — 🥉.
- Клавіші римських цифр як другий канал вводу, що змінює стан без руху — ☘️.
- Прапорець, що оживає після покриття всіх X, + кнопка, що тримає двері, поки на ній блок — ☘️.
- Розвʼязувач: стан містить число ходів (цифри змінюються щоходу), тому BFS по позиціях не досить — 🥇.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object` ↔ ящики й цифри; `impassable-cells` ↔ стіни; `all-on-targets` ↔ X; `reach-exit` ↔ прапорець; `button-toggle` ↔ кнопка й двері; `move-counter` ↔ лічильник (тут на полі); `sequential-levels`; `skip-level` ↔ Ctrl+Q.
- **Нема** → пропозиції карток:
  - `+counter-as-object` «Лічильник ходів як блоки-цифри на полі» · entities/state · 🥉 · слоти {digits_pushable}.
  - `+counter-input-keys` «Клавіші, що додають до лічильника без руху» · interface/input · ☘️.
  - `+flag-after-targets` «Вихід оживає, коли всі цілі накриті» · game-logic/win · ☘️ (спільна для серії).

## Пропозиції до словників
- `+trigger:counter_digit_added` — лічильник перейшов через 10ⁿ, зʼявився новий розряд.
- `+role:ui-object` — елемент інтерфейсу, що живе на полі як обʼєкт (цифра лічильника; родич слів-правил Baba).
- `+card:counter-as-object` · `+card:counter-input-keys` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: Covemount](https://hempuli.itch.io/covemount) — гра в браузері; опис («use the arrow, or WASD keys… push items about and collide with walls»); теги clickteam, klik, Sokoban, thinky; скриншот рівня (X, ящики, прапорець); 4,8★ (117 оцінок).
- [Коментарі](https://hempuli.itch.io/covemount/comments) — Hempuli: назва — «twist on the word movecount», C додає 100, D і V пропущено; гравці: IXLCM, «push the tens digit», «push the ones digit through the door while leaving the tens digit on the button», MAX:3, «WHY DOESNT IT HAVE AN UNDO», розклад 13 рівнів, екран «winer!»; найраніші коментарі — 08.01.2024.
- [itch.io: Gridmount](https://hempuli.itch.io/gridmount) — сусідня гра серії; правило «cover every X with a box to activate the flag» описано у файлі `thinky/gridmount`.

## Непевне
- (?) Де саме на полі зʼявляються нові розряди і як рахуються ходи в стіну — з коментарів не видно; гру не проходив.
- (?) Значення напису MAX:N і що буває, коли лічильник його перевищує.
- (?) Чи двері зачиняються, коли блок сходить з кнопки; чи є кнопки окремо від X.
- (?) Чи є клавіша рестарту; кількість рівнів (13) — зі спискового коментаря, не з гри.
- (?) Сімʼя: у черзі `push-slide`, покладено в `thinky` поруч із `gridmount`, бо ядро — інтерфейс як обʼєкт на полі.

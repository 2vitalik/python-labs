---
title: Dino Sort
slug: dino-sort
aka: []
family: push-slide
also: [pencil-logic]
klass: figure
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: setup
  goal: constraints
year: 2025
platforms: [web, PICO-8]
links:
  - {kind: play, url: "https://adamatomic.itch.io/dino-sort", best: true, note: "Adam Saltsman (Adam Atomic); грати в браузері; керування X, C і стрілки або геймпад"}
  - {kind: play, url: "https://www.lexaloffle.com/bbs/?pid=169379", note: "тред PICO-8 (23.06.2025, v1.1 — 29.06.2025): авторські пазли, нескінченний і щоденний режими, коментарі автора про стада й хижаків"}
  - {kind: other, url: "https://www.lexaloffle.com/bbs/cposts/di/dino_sort-1.p8.png", note: "картридж v1.1: з нього розпаковано Lua-код усіх правил (check, herd, prey, generate)"}
  - {kind: other, url: "https://www.bontegames.com/2025/06/dino-sort-browser.html", note: "анонс з керуванням: утримувати X зі стрілками, щоб рухати динозавра"}
  - {kind: other, url: "https://thinkygames.com/games/dino-sort/", note: "Thinky Games пояснює клітинні вимоги на прикладі стегозавра"}
stage: v1
coverage: 85
mechanics: [move-4dir, keyboard-controls, impassable-cells, satisfy-constraints, completion-detection, selection-highlight, status-panel, goal-counter, move-counter, sequential-levels, save-progress, daily-puzzle, main-menu, game-screen, end-screen, sound-effects, +adjacency-need, +no-adjacent-check, +predator-prey, +herd-size-check, +sliding-tile-board, +hold-to-grab, +scramble-from-solved, +need-lines-panel, +exit-arrow-confirm, +elapsed-timer, +infinite-generated]
proposes: ["+cond:group_size", "+effect:set_mood", "+ui:need-lines", "+ui:mood-row", "+card:herd-size-check", "+card:scramble-from-solved", "+card:need-lines-panel"]
author: opus
date: 2026-11-23
---

# Dino Sort — пересувай динозаврів по тісній сітці, доки кожен вид не задоволений: стадо, їжа, хижаки й саговники

## Суть
PICO-8-головоломка Адама Солтсмена: на маленькій сітці зі скелями й саговниками стоять динозаври семи видів, і кожен вид має одну-дві потреби щодо сусідів. Курсор хапає динозавра й зсуває на одну клітину в порожнє місце; порожніх клітин мало, тож це ковзна головоломка в дусі пʼятнашок. Коли щасливі всі, курсор іде до стрілки праворуч — падає метеорит, і починається наступна «ніша».

Режими: 26 авторських ніш, нескінченний генератор і щоденний пазл з лічильником ходів і секунд.

## Поле і час
- Поле — 8 стовпців × 6 рядів великих клітин (кожна — спрайт 2×2), над ним рядок значків настрою, під ним панель виду.
- Клітина: порожня / скеля / саговник / динозавр; скелі й саговники нерухомі.
- Генерований рівень: рамка зі скель, усередині 4×4 або (з імовірністю ~55 %) 6×4 клітин, кілька скельних блоків, порожніх клітин 3–5 (широкий — до 6).
- Покроково: хід — зсув одного динозавра на 1; часу немає, крім секундоміра щоденного режиму.
- Сусідство — лише 4 сторони.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Курсор | player | клітина | ходить усім полем, зокрема по скелях; з X/C тягне динозавра |
| Стегозавр | piece | щасливий / сумний | «avoids other stegosaurs. always hungry for cycads.» — нема сусіда-стегозавра і є сусідній саговник |
| Тиранозавр | piece | щасливий / сумний | «avoids other tyrannosaurs. always hungry for prey.» — нема сусіда-тиранозавра і є сусід іншого виду (здобич, навіть яйця чи раптор) |
| Брахіозавр | piece | щасливий / сумний | «they do travel in herds.» — звʼязна група брахіозаврів ≥ 3 |
| Велоцираптор | piece | щасливий / сумний | «always hungry for prey. uses cycads for ambushes.» — є сусід іншого виду і сусідній саговник |
| Галімім | piece | щасливий / сумний | «always travel in herds. always avoid predators.» — група ≥ 3 і жодного сусіда-хижака (тиранозавр, раптор) |
| Компсогнат | piece | щасливий / сумний | «try to avoid predators, or hide by cycad patches.» — нема сусіда-хижака **або** є саговник |
| Яйце | piece | щасливе / сумне | «eggs are safest when no other dinos are around.» — жодного сусіда іншого виду (інші яйця можна) |
| Саговник (cycad) | static | — | нерухома рослина-їжа й укриття; непрохідний |
| Скеля | static | — | непрохідна для динозаврів |
| Стрілка виходу | switch | — | зʼявляється праворуч, коли всі щасливі |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(arrow)` → ТО `move(cursor, dir)` у межах 8×6 (курсор не блокують скелі).
- КОЛИ `input(hold_X + arrow)` → ЯКЩО `occupied(cursor, dino)` і `free(target)` (не динозавр, не саговник, не скеля) → ТО `move(dino, dir)` і курсор разом з ним; інакше `block`.
- Після кожного руху — перевірка всіх динозаврів: `set_state(dino, happy|sad)`, спрайт міняє вираз, значок у верхньому рядку — колір.
- Стегозавр: ЯКЩО `adjacent_count(d, stegosaurus, ==, 0)` і `adjacent_count(d, cycad, >=, 1)` → щасливий.
- Тиранозавр: ЯКЩО `adjacent_count(d, tyrannosaurus, ==, 0)` і `custom: «є сусід-динозавр іншого виду»` → щасливий.
- Брахіозавр: ЯКЩО `custom: «звʼязна по сторонах група свого виду ≥ 3»` → щасливий («any group of 3 counts as a herd», автор).
- Велоцираптор: ЯКЩО `custom: «є сусід іншого виду»` і `adjacent_count(d, cycad, >=, 1)` → щасливий.
- Галімім: ЯКЩО `custom: «група свого виду ≥ 3»` і `adjacent_count(d, predator, ==, 0)` → щасливий.
- Компсогнат: ЯКЩО `adjacent_count(d, predator, ==, 0)` або `adjacent_count(d, cycad, >=, 1)` → щасливий.
- Яйце: ЯКЩО `custom: «жодного сусіда-динозавра іншого виду»` → щасливе.
- КОЛИ `counter(happy, ==, total)` → ТО `spawn(exit_arrow)` праворуч і звук; КОЛИ `input(X|C)` → ЯКЩО `custom: «курсор у правому стовпці»` → ТО `win`: метеорит, спалах, динозаври стають скамʼянілостями, `next_level`.
- КОЛИ `win` у кампанії → ТО `counter(level, +1)` і збереження; після 26-ї ніші — «and that was that.» і скидання прогресу.
- Щоденний: КОЛИ `move(dino)` → ТО `counter(moves, +1)`; КОЛИ `win` → ТО `window(daily_result)` з датою, секундами й ходами; повтор — лише наступного дня.
- Генератор: `custom: «рамка скель, випадкові скельні блоки й майданчик 2×2; види «штампуються» вже щасливими (стада прямокутниками 1×3…3×2, рослиноїдні й раптори біля скель, що стають саговниками); 400 випадкових легальних зсувів розбирають розвʼязок; якщо щасливих > 40 % — ще раз»`.
- Перемога: усі динозаври щасливі й підтверджено стрілкою. · Поразки нема. · Рахунок: лише щоденний — ходи й секунди.

## Керування і ввід
- Стрілки — курсор; утримувати X або C і натиснути стрілку — зсунути динозавра під курсором; X/C у правому стовпці — далі.
- Геймпад PICO-8; миші, свайпів і перемикача «схопив/відпустив» немає (автор: «toggle isn't the easiest thing to add»).
- Undo й рестарту в коді немає; лише меню паузи самого PICO-8.

## Вікна, меню, HUD
- `main-menu`: v1.1 · New game · Continue (якщо є прогрес) · Infinite · Daily (або «new daily in ГГ:ХХ», якщо сьогодні вже зіграно).
- `splash-screen`-підпис між рівнями: «niche N of 26»; нескінченний — «generating NN».
- `game-screen`: поле; рядок значків настрою по одному на динозавра (`+ui:mood-row`); курсор — чотири кутики, що стискаються при затиснутій кнопці: білі над динозавром, темно-фіолетові над порожнім.
- `status-panel` унизу: спрайт і назва виду його кольором + два рядки потреб; виконана потреба світиться білим, невиконана — сіра (`+ui:need-lines`); коли всі щасливі — «advance to next niche» / «generate new niche» / «complete the daily».
- `end-screen` щоденного: «daily dino sort», дата, міні-мапа фінального поля, секунди, ходи.
- Перехід: всі щасливі → стрілка праворуч → курсор до неї → X → метеорит → наступна ніша.

## Фічі поза полем
- `levels-sequential`: 26 авторських ніш; прогрес у `cartdata` (Continue).
- `mode-endless` (Infinite): генератор, оновлений у v1.1, щоб «make fewer duds».
- `mode-daily`: однаковий для всіх пазл за датою, ходи й час, вікно результату.
- Звуки на щасливого/сумного й на «усі щасливі». Нема undo, підказок, налаштувань.

## Варіації й родичі
- Найближчий родич: [Animal Planner](animal-planner.md) — тварини-блоки з потребами сусідства; там умов більше й рух інакший.
- Ковзні: [Klotski](klotski.md), [Rush Hour](rush-hour.md), [Sliding-tile permutation](sliding-tile-permutation.md) — мало порожніх клітин, рух у вільну.
- Паперові розсаджування: [Is This Seat Taken?](../pencil-logic/is-this-seat-taken.md), [Tents](../pencil-logic/tents.md) — та сама логіка «хто з ким поруч», але без руху.
- **Осі варіацій**: рух — зсув на 1 у вільну (Dino Sort) / ковзання до упору / вільне перенесення (Is This Seat Taken?); умова — сусід виду / розмір групи / клітина підлоги; «хто здобич» — будь-який інший вид / за списком; підтвердження перемоги — автоматично / окремою дією.

## Цікавинки для курсу
- Перевірка настрою: лічильники сусідів за видом і розмір звʼязної групи (flood fill) — ☘️.
- Сім видів як таблиця правил (дві потреби, `and`/`or`) і панель, що підсвічує виконану потребу — 🌳.
- Зсув у вільну клітину з «утримай кнопку, щоб тягнути» — ☘️.
- Генератор «від розвʼязку»: штампи щасливих груп, потім N випадкових легальних зсувів назад; відсікання «майже розвʼязаних» (> 40 %) — 🥉.
- Щоденний пазл: сід із дати, лічильник ходів і секунд, міні-мапа результату — 🌳.
- Розвʼязувач BFS по позиціях динозаврів з мінімумом ходів (для щоденного «par») — 🥈.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `impassable-cells` ↔ скелі й саговники; `satisfy-constraints` + `completion-detection`; `selection-highlight` ↔ курсор; `status-panel` ↔ панель виду; `goal-counter` ↔ значки настрою; `move-counter` ↔ ходи щоденного; `sequential-levels` + `save-progress`; `daily-puzzle`; `main-menu`, `game-screen`, `end-screen`; `sound-effects`.
- Повтори з корпусу: `+adjacency-need`, `+no-adjacent-check`, `+predator-prey`, `+sliding-tile-board`, `+elapsed-timer`.
- **Нема** → пропозиції карток:
  - `+herd-size-check` «Сутність щаслива, коли її звʼязна група свого виду ≥ N» · game-logic/constraints · ☘️.
  - `+scramble-from-solved` «Генерація: зібрати розвʼязок і розібрати N випадковими легальними ходами» · levels/generation · 🥉.
  - `+need-lines-panel` «Панель вибраної сутності з її умовами, виконані світяться» · interface/hud · ☘️.
  - `+hold-to-grab` — тягнути лише з затиснутою кнопкою; `+exit-arrow-confirm` — після розвʼязку дійти до стрілки й підтвердити; `+infinite-generated` — нескінченні згенеровані рівні.

## Пропозиції до словників
- `+cond:group_size(a, op, n)` — розмір звʼязної групи свого виду порівняно з N (`region_size` має лише «дорівнює»).
- `+effect:set_mood(a, happy|sad)` — видимий стан задоволеності (окремий від `set_state`, бо його читає HUD).
- `+ui:need-lines` — рядки умов сутності з підсвіткою виконаних.
- `+ui:mood-row` — ряд значків «скільки задоволено» по одному на сутність.
- `+card:herd-size-check`, `+card:scramble-from-solved`, `+card:need-lines-panel`.

## Джерела
- ⭐ [itch.io: Dino Sort](https://adamatomic.itch.io/dino-sort) — грати; керування; коментарі (26 рівнів, метеорит, кольори видів).
- [Lexaloffle BBS](https://www.lexaloffle.com/bbs/?pid=169379) — автор: «There's a set of authored puzzles, an infinite-mode… and a daily challenge», «any group of 3 counts as a herd», хижак може бути здобиччю іншого хижака; оновлення генератора й результату щоденного.
- [Картридж dino_sort-1.p8.png](https://www.lexaloffle.com/bbs/cposts/di/dino_sort-1.p8.png) — розпакований Lua (~1200 рядків): `check()`, `herd()`, `prey()`, `carn()`, `danger()`, `move()`, `win()`, `generate()`, `unsolve()`, тексти видів, меню, щоденний сід.
- [Bontegames](https://www.bontegames.com/2025/06/dino-sort-browser.html) — керування «keep the X key pressed in combination with the cursor keys».
- [Thinky Games](https://thinkygames.com/games/dino-sort/) — приклад обмеження сусідства.

## Непевне
- (?) Точні розміри авторських ніш — у коді їх читає з мапи 8×8; чи всі мають рамку зі скель, не перевіряв.
- (?) Чи в браузерній версії на itch є щось понад PICO-8 (той самий картридж — схоже, так).
- (?) Чи легальна дія «X без стрілки» поза правим стовпцем щось робить — у коді ні.

---
title: Fields (Inkwell Games)
slug: inkwell-fields
aka: [Inkwell Fields, Light and Shadow, Lightshadow]
family: pencil-logic
also: []
klass: puzzle
axes:
  field: square
  time: static
  opponent: none
  info: full
  random: none
  goal: constraints
year: 2025
platforms: [web]
links:
  - {kind: play, url: "https://inkwellgames.com/games/fields/intro", best: true, note: "інтерактивне навчання: правила й покроковий розвʼязок зразка (сторінка рендериться JS)"}
  - {kind: other, url: "https://puzz.link/rules.html?lightshadow", note: "той самий жанр Light and Shadow у pzprjs: правила й редактор"}
  - {kind: other, url: "https://daverupert.com/2025/11/inkwell-games/", note: "огляд Inkwell (14.11.2025): щоденні Stars і Fields, складність росте за тиждень"}
  - {kind: other, url: "https://inkwellgames.com/faq", note: "FAQ (рендериться JS)"}
  - {kind: official, url: "https://blog.inkwellgames.com/posts/beginners-guide-to-fields-master-the-basics", note: "Авторський посібник із розвʼязання Fields"}
stage: v1
coverage: 70
mechanics: [satisfy-constraints, markup-validity, completion-detection, connectivity-check, cell-click, conflict-highlight, undo-step, daily-puzzle, tutorial-window, settings-window, game-screen, help-window, +cell-coloring, +two-color-partition, +region-size-check, +one-clue-per-region, +given-color-clue, +wildcard-clue, +mistake-check, +hint-reveal, +hold-to-restart, +elapsed-timer, +pause-on-blur, +auto-check-on-full, +weekly-difficulty-ramp, +weekly-challenge, +archive-subscription, +highlighter-tool]
proposes: ["+cond:one_clue_in_region", "+effect:paint_cycle", "+feature:pause-on-blur", "+feature:auto-check-on-full", "+feature:weekly-difficulty-ramp", "+card:two-color-partition", "+card:given-color-clue"]
author: opus
date: 2026-11-23
---

# Fields (Inkwell Games) — розфарбуй кожну клітину синім або зеленим, щоб кожне поле мало розмір свого числа

## Суть
Щоденний пазл сайту Inkwell Games («Daily puzzles worth thinking about») у жанрі Light and Shadow. Кожну клітину треба зафарбувати синім або зеленим; одноколірні звʼязні області — «поля». Кожне поле містить рівно одне число, і це число — його розмір; колір числа заданий. Поля одного кольору не можуть торкатися стороною, лише по діагоналі.

На сайті поруч — Stars (Star Battle), Mosaic (нонограм) і Loopy River (одна петля); пазли щотижня від легкого понеділка до складного кінця тижня.

## Поле і час
- Квадратна сітка; розміри залежать від завдання. На знімку щоденного поля за 06.10.2026 — 4×9 клітин.
- Клітина: порожня (біла) / зелена / синя; клітина з числом уже має колір — синій або зелений кружок-«зразок» із числом.
- Число `?` — «загадкове поле»: розмір невідомий, його визначає гравець.
- Статичний пазл; таймер лише рахує час (пауза, коли вікно втрачає фокус, — вимикається в налаштуваннях).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Клітина | mark | порожня / зелена / синя | клік перемикає колір по колу |
| Підказка-число | static | колір (синій / зелений), n або `?` | колір незмінний; поле, якому вона належить, має розмір n |
| Поле | zone | колір, розмір | максимальна звʼязна по сторонах група клітин одного кольору |
| Позначка маркера | mark | — | інструмент «highlighter» для акаунтів — допоміжна розмітка (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(click, c)` → ЯКЩО `not occupied(c, clue)` → ТО `custom: «колір по колу: порожня → зелена → синя → порожня»`.
- Обмеження: `cover_all(colored)` — кожна клітина синя або зелена.
- Обмеження: `custom: «у кожному полі рівно одна підказка»` (`count(clue_in_field, ==, 1)`).
- Обмеження: `region_size(field_of_clue, n)` — розмір поля дорівнює числу; для `?` — будь-який.
- Обмеження: `custom: «колір поля = колір його підказки»`.
- Обмеження: `custom: «два поля одного кольору не торкаються стороною»` — інакше вони були б одним полем; дотик по діагоналі дозволено.
- КОЛИ `custom: «усі клітини зафарбовано»` → ЯКЩО `mode(auto_check)` → ТО `custom: «автоматична перевірка»` (налаштуванням вимикається).
- КОЛИ `input(check)` → ЯКЩО `constraint_broken(any)` → ТО `message("You have at least one error on your board. Click Check again to reveal them.")`; повторний Check → `custom: «підсвітити помилки»`; порожня дошка → `message("There's nothing to check.")`.
- КОЛИ `input(hint)` → ТО `message(hint)` з підсвіченими клітинами; нема ходу → `message("No hints available.")`.
- КОЛИ `input(undo)` → ТО `undo(1)`; КОЛИ `input(hold_undo, 1 s)` → ТО `restart` і `message("Board reset. Press Undo to bring it back.")` — скидання теж відкочується.
- КОЛИ `all_constraints_met` → ТО `win`, `timer(stop)`.
- Перемога: усі обмеження виконано. · Поразки нема. · Рахунок: час розвʼязку (?).

## Керування і ввід
- Клік (тап) по клітині — колір по колу: порожня → зелена → синя → порожня.
- Кнопки Undo (утримання 1 с — скинути дошку), Check, Hint; маркер-highlighter для власних позначок — за підпискою.
- Навчання — покрокове: кожен крок підсвічує клітини й чекає саме цього ходу («Grow the blue cell down», «Mark both cells green»).

## Вікна, меню, HUD
- `tutorial-window` / intro «Welcome to Fields!»: правила, «Let's try a sample board together!», покроковий розвʼязок зразка з поясненням логіки кожного ходу.
- `game-screen`: сітка, таймер, Undo, Check, Hint; повідомлення-підказки над полем; `conflict-highlight` після другого Check.
- `help-window`: правила зі зразками кольорів; рядок про `?` зʼявляється лише в пазлах, де такі є.
- `settings-window` («helper settings» для акаунта): автоперевірка при заповненні, пауза таймера без фокуса, без коментарів на сторінках пазлів.
- `puzzle-select` «This Week Puzzles» (понеділок легкий → складніше до кінця тижня); архів і щотижневий челендж — за підпискою; коментарі під пазлом — для підписників.
- Модали акаунта: «Don't lose your solves», підписка на архів, ранкові сповіщення.

## Фічі поза полем
- `daily-puzzle` у кількох жанрах; пазли поточного тижня безкоштовні, пропущений день можна дограти до кінця тижня.
- `+weekly-difficulty-ramp`: «Every week, puzzles start easy on Monday and get more challenging as the week progresses».
- Акаунт: збереження розвʼязків, гра на кількох пристроях, helper settings; підписка — highlighter, архів «hundreds of puzzles», щотижневий складний пазл, коментарі.
- Сповіщення браузера щоранку, коли виходять нові пазли.
- `undo`, `hint`, `auto-check` (вимикається), ручний Check.

## Варіації й родичі
- Той самий жанр — Light and Shadow (pzprjs `lightshadow`: «Shade some cells… Each orthogonally connected area contains exactly one clue… The color of clued cells cannot be changed»).
- Родичі: [Fillomino](fillomino.md) — число = розмір області без кольорів; [Nurikabe](nurikabe.md) — острови з числами, море без чисел і без 2×2; [Yin-Yang](yin-yang.md) — два кольори, кожен одним шматком; [Double Choco](double-choco.md) — області з двох кольорів однакової форми.
- **Осі варіацій**: скільки кольорів (1 — Fillomino / 2 — Light and Shadow / більше); колір підказки — заданий / вільний; чи є `?`-підказки; чи можна поле без числа (тут ні); перевірка — авто при заповненні / кнопкою з двома кроками.

## Цікавинки для курсу
- Перевірка розвʼязку: компоненти звʼязності кожного кольору, рівно одна підказка, розмір і колір — 🌳.
- Клік по колу з трьох станів і незмінні клітини-підказки — ☘️.
- Двокрокова кнопка Check (спершу «є помилка», потім показ) і автоперевірка при повній дошці — ☘️.
- Undo з утриманням для скидання, яке саме теж відкочується, — 🌳.
- Покрокове навчання: кожен крок — перелік клітин з очікуваним кольором і текст пояснення — 🥉.
- Розвʼязувач / генератор з єдиним розвʼязком для двох кольорів і `?` — 🥇.
- Підказувач людської логіки («поле росте лише в один бік», «ця клітина зробила б поле завеликим») — 👑.

## Мапа на каталог
- Є: `satisfy-constraints`, `markup-validity`, `completion-detection`, `connectivity-check` ↔ поля як компоненти; `cell-click`; `conflict-highlight` ↔ другий Check; `undo-step`; `daily-puzzle`; `tutorial-window`, `settings-window`, `game-screen`, `help-window`.
- Повтори з корпусу: `+cell-coloring`, `+region-size-check`, `+one-clue-per-region`, `+wildcard-clue` (`?`), `+mistake-check`, `+hint-reveal`, `+hold-to-restart`, `+elapsed-timer`, `+weekly-challenge`.
- **Нема** → пропозиції карток:
  - `+two-color-partition` «Кожна клітина одного з двох кольорів; одноколірні області — обʼєкти перевірки» · game-logic/constraints · 🌳.
  - `+given-color-clue` «Підказка має колір, і її область — цього кольору» · game-logic/constraints · ☘️.
  - `+pause-on-blur`, `+auto-check-on-full`, `+weekly-difficulty-ramp`, `+archive-subscription`, `+highlighter-tool`.

## Пропозиції до словників
- `+cond:one_clue_in_region(region)` — в області рівно одна підказка (Fillomino, Nurikabe, Shikaku, Fields).
- `+effect:paint_cycle(cell, colors)` — клік перемикає колір клітини по колу.
- `+feature:pause-on-blur` — таймер на паузі, поки вікно без фокуса (налаштування).
- `+feature:auto-check-on-full` — автоперевірка, коли заповнено всі клітини (вимикається).
- `+feature:weekly-difficulty-ramp` — складність щоденних росте від понеділка до неділі.
- `+card:two-color-partition`, `+card:given-color-clue`.

## Джерела
- ⭐ [Inkwell Games: Fields — intro](https://inkwellgames.com/games/fields/intro) — навчання; сторінка — Next.js, текст правил, кроки навчання, цикл кольорів, повідомлення Check/Undo/Hint і налаштування прочитано з її JS-бандлів.
- [puzz.link: Light and Shadow](https://puzz.link/rules.html?lightshadow) — правила жанру в pzprjs (`js/pzpr-samples/lightshadow.js`).
- [Dave Rupert: Inkwell Games](https://daverupert.com/2025/11/inkwell-games/) — щоденні Stars і Fields, Snakes у планах, складність за тиждень.
- [Inkwell FAQ](https://inkwellgames.com/faq) — сторінка без тексту у фетчі.
- [Inkwell Games](https://blog.inkwellgames.com/posts/beginners-guide-to-fields-master-the-basics) — приклади міркувань у Fields.

## Непевне
- (?) Які ще бувають розміри щоденних сіток і чи трапляються непрямокутні.
- (?) Чи є в Fields власний підказувач (рушій підказок у бандлі бачив для Stars; для Fields — лише загальне «No hints available»).
- (?) Рік: огляд — листопад 2025; точна дата запуску Fields не знайдена.
- (?) Чи можна зафарбовувати перетягуванням.

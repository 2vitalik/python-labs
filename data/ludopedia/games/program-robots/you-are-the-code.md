---
title: You Are The Code
slug: you-are-the-code
aka: [YATC]
family: program-robots
also: [thinky, word-number]
klass: cursor
axes:
  field: 1d
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2025
platforms: [PC (Windows), Steam Deck, web (джем-версія, знято)]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3333330/You_Are_The_Code/", best: true, note: "ThinkWithGames, EA 07.2025, реліз 18.09.2025; «programming puzzle game, but you can't type»: ходиш готовими рядками й виконуєш їх, жуки зʼїдають код; 150 рівнів, undo, Workshop; знімки редактора з Goal / Output / Variables"}
  - {kind: itch, url: "https://thinkwithgames.itch.io/youarethecode", note: "джем-версія GMTK 2023 (#110 з 6700); коментарі гравців"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=You+Are+The+Code+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 45
mechanics: [command-program, step-execution, keyboard-controls, enemy-patrol, undo-redo, undo-unlimited, restart-level, sequential-levels, level-select, level-unlock, in-game-editor, level-exchange, game-screen, +player-is-pointer, +execute-line, +jump-labels, +output-match-goal, +code-eating-bugs, +nested-level-folders, +variables-panel, +gem-gate, +slow-motion-toggle, +workshop-sharing]
proposes: ["+trigger:exec(cmd)", "+effect:append_output(x)", "+effect:erase_char", "+effect:enter_nested", "+cond:output_equals_goal", "+role:code-line", "+ui:variables-panel", "+ui:breadcrumb-path", "+feature:slow-motion", "+axis:control"]
author: opus
date: 2026-11-23
---

# You Are The Code — код не пишеш: ти вказівник інструкцій, ходиш готовими рядками й виконуєш їх, поки жуки зʼїдають символи

## Суть
Програмістський пазл без клавіатури для набору: на екрані — пронумеровані рядки власної мови (`output 9`, `goto low`, `store $a = $output`, `enter level$a`), праворуч — Goal і Output. Гравець — курсор-рядок: ходить угору-вниз і запускає поточний рядок, щоб Output збігся з Goal. Кожен крок курсора вгору чи вниз дає хід **жукам**, які повзуть рядками й зʼїдають символи коду; іноді це на руку — зʼїдена цифра робить з `535` число `53`. Виріс із джему GMTK 2023 (тема «ролі навпаки»): ти не пишеш програму, ти нею є.

## Поле і час
- Поле — 1D-список рядків коду (вертикально); кожен рядок — рядок символів, по якому повзуть жуки (червоний пунктир за жуком — зʼїдені символи).
- Рівні — «теки» з шляхом-хлібними крихтами: `home > game > beginning > level4`; `enter level$a` занурює у вкладений рівень, Q — назад на теку вище (`rabbit_hole > level1 > level1 > level1`).
- Час `turn`: «нічого не стається, доки ти не зробиш хід»; таймерів нема. Перемикач сповільнення анімацій — C.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Курсор | player | номер рядка | ходить угору / вниз; запускає поточний рядок |
| Рядок коду | object | текст | виконується, коли курсор на ньому й натиснуто Run; символи може зʼїсти жук |
| Коментар `# …` | static | — | не виконується (на знімку — підказки: `# Lines can be labeled`) |
| Мітка `label x …` | static | імʼя | ціль для `goto`; може нести команду в тому ж рядку |
| Жук | enemy | позиція в рядку | щохід курсора просувається й зʼїдає символ; зʼявляється з частинками |
| Output | container | рядок цифр / тексту | накопичує вивід команд `output` |
| Goal | static | рядок | ціль рівня |
| Змінні `$a`, `$output` | resource | значення | `store` записує; `$output` — поточний вивід; локальні позначені `*` (?) |
| `$Gems` | resource | лічильник | глобальні самоцвіти; потрібні, щоб пройти «вимогу самоцвітів» |
| `$Gl` | resource | значення | глобальна змінна між рівнями (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(up|down)` → ТО `move(cursor, dir)`, `after` → кожен жук `move(bug, along_line)` і `custom: «зʼїдає символ під собою»`.
- КОЛИ `input(run)` → ТО `exec(current_line)`.
- КОЛИ `exec(output X)` → ТО `custom: «дописати X у кінець Output»`.
- КОЛИ `exec(goto L)` → ТО `custom: «курсор переходить на рядок з label L»` (чи рухаються при цьому жуки — (?)).
- КОЛИ `exec(store $v = expr)` → ТО `set_value($v, expr)`; вирази з `+`, `min(…)`, змінними й `$output`.
- КОЛИ `exec(enter levelN)` → ТО `custom: «увійти у вкладений рівень-теку N»`; КОЛИ `input(back_folder)` → ТО вихід на рівень вище.
- КОЛИ `contact(bug, char)` → ТО `custom: «символ стирається»` — команда чи число змінюється або ламається (`outp…`, `53` з `535`).
- КОЛИ `counter(output, ==, goal)` → ТО `win` (?), `counter($Gems, +1)` (?).
- КОЛИ `input(undo)` → ТО `undo(1)` — повертає і жуків, і змінені рядки; КОЛИ `input(reset)` → ТО `restart`.
- Пізніші механіки (25+): `run`, `reload` і `save` над текстом, «line runner bugs», рівні, де гравець «набирає» (експериментальні) — лише назви з патчів (?).
- Перемога: Output = Goal · Поразка: формально нема — глухий кут знімається undo / reset · Рахунок: нема; самоцвіти й теки відкривають прогрес.

## Керування і ввід
- Стрілки / WASD — курсор на рядок вище / нижче; Enter або Space — виконати рядок; Q — тека вгору; Z — undo; R — reset; C (LB на геймпаді) — сповільнення.
- Повна підтримка геймпада, D-pad; режим «лише клавіатура»; курсор миші ховається після 4 с.

## Вікна, меню, HUD
- `game-screen` у стилі CRT-термінала: угорі `custom: «шлях-хлібні крихти теки»`; ліворуч пронумеровані рядки з підсвіткою поточного (`instruction-highlight`); праворуч Goal, Output, Variables (`$Gems`, `$Gl`, локальні з `*`); унизу підказки клавіш «Q-Back a folder · Z-Undo · R-Reset».
- Домашня тека (`home`) як `level-select`: теки-світи (beginning, going_places, variableville, bugtown, rabbit_hole, blackout_curtain, equations, multi_commands, timelines, toolbox, yatc_escape_hatch, Black Hole …) і загальний лічильник монет.
- `settings-window`: CRT-шейдер вимикається, колірні альтернативи, гучність; слоти збереження.
- Workshop: рівні гравців підписуються через Steam і зʼявляються в грі.

## Фічі поза полем
- 150 рівнів (EA — 100+), 25+ механік; Black Hole — 9 рівнів (2026); «вихід з YATC-OS» — фінал.
- `undo` без ліміту, `restart-level`, `+slow-motion`; «Playable without Timed Input».
- `level-editor` (власні рівні) + Steam Workshop (пакети рівнів з гри).
- Досягнення (25 самоцвітів тощо), Steam Cloud, статистика.

## Варіації й родичі
- [human-resource-machine](human-resource-machine.md) — та сама ідея «аватар як вказівник», але програму пишеш; [a-equals-b](a-equals-b.md) — власна мінімальна мова, вивід має збігтися з ціллю.
- [baba-is-you](../thinky/baba-is-you.md) — текст правил як обʼєкти поля, що їх ламають / складають (?) — тут текст ламають жуки.
- [tis-100](tis-100.md), [exapunks](exapunks.md) — асемблер-пазли з «теками» й файлами.
- Осі варіацій: **хто виконує програму** (робот / ти як вказівник); **хто змінює код** (гравець пише / ніхто / вороги стирають); **вивід** (стрічка / регістр / рядок, що має збігтися з ціллю).

## Цікавинки для курсу
- Інтерпретатор міні-мови з мітками, `goto`, змінними й виразами — 🥉.
- Жуки, що стирають символи, і повторний розбір рядка після кожної зміни — 🌳 (стійкий до «зламаних» рядків парсер — 🥉).
- Undo, що відкочує і стан програми, і поле жуків (стек знімків) — 🌳.
- Вкладені рівні як теки (`enter level$a`, Q — назад): стек контекстів — 🥉.
- Перевірка Output = Goal як умова перемоги — ☘️.
- Розвʼязувач: BFS по станах (курсор, позиції жуків, змінні, Output) — 🥇.

## Мапа на каталог
- Є: `command-program` ↔ рядки коду; `step-execution` ↔ рядок за рядком з підсвіткою; `keyboard-controls`; `enemy-patrol` ↔ жуки повзуть рядком; `undo-redo` + `undo-unlimited` ↔ Z; `restart-level` ↔ R; `sequential-levels` + `level-select` + `level-unlock` ↔ теки й самоцвіти; `in-game-editor` + `level-exchange` ↔ редактор і Workshop; `game-screen`.
- **Нема** → пропозиції карток:
  - `+player-is-pointer` «Гравець — вказівник інструкцій» · game-logic/program · 🥉.
  - `+execute-line` «Виконати поточний рядок на вимогу» · game-logic/program · 🌳.
  - `+output-match-goal` «Вивід має збігтися з ціллю» · game-logic/win · ☘️.
  - `+code-eating-bugs` «Вороги стирають символи коду» · entities/interact · 🥉.
  - `+nested-level-folders` «Рівні як вкладені теки» · levels/progression · 🥉.
  - `+variables-panel` · interface/hud · ☘️; `+gem-gate` «Тека відкривається за самоцвіти» · levels/progression · ☘️; `+slow-motion-toggle` · game-logic/difficulty · ☘️.
  - Повтори: `+jump-labels` (HRM), `+workshop-sharing` (A=B).

## Пропозиції до словників
- `+trigger:exec(cmd)` — виконано команду (з 🔥).
- `+effect:append_output(x)` — дописати у вивід; `+effect:erase_char` — стерти символ (жук); `+effect:enter_nested` — увійти у вкладений рівень.
- `+cond:output_equals_goal` — вивід збігся з ціллю.
- `+role:code-line` — рядок програми як сутність поля.
- `+ui:variables-panel` — панель змінних; `+ui:breadcrumb-path` — шлях теки рівня.
- `+feature:slow-motion` — сповільнення анімацій перемикачем.
- `+axis:control` — `direct` над вказівником програми (ні `programmed`, ні рух аватара).

## Джерела
- ⭐ [Steam: You Are The Code](https://store.steampowered.com/app/3333330/You_Are_The_Code/) — опис (navigate and run pre-existing lines, bugs advance on each move up / down, output має збігтися з goal, 150 рівнів, своя мова, move undo, no timed puzzles, Workshop), теги; знімки: `output`, `goto low` / `label low`, `store $a = $output`, `enter level$a`, Goal / Output / Variables, жуки з пунктиром.
- Steam News (ISteamNews API, appid 3333330, 2025–2026): EA і реліз (100+ → 150 рівнів, 25+ механік), теки (blackout_curtain, equations, multi_commands, timelines, toolbox, yatc_escape_hatch), Workshop, сповільнення C / LB, CRT-шейдер, `reload` / `save` / `run`, Black Hole (9 рівнів).
- [itch: You Are The Code](https://thinkwithgames.itch.io/youarethecode) — джем GMTK 2023, #110 з 6700; коментарі: «вимога самоцвітів», «user typing levels» експериментальні, теки bugtown, Math1; сніпет пошуку — керування стрілки / WASD, Enter / Space, Q, Z, R.

## Непевне
- (?) Чи `goto` і запуск рядка теж дають хід жукам, чи лише рух угору / вниз (Steam каже лише про рух).
- (?) Чи жуки переходять між рядками; що буде, коли жук доїсть рядок.
- (?) Як саме нараховуються самоцвіти й що зберігає `$Gl`; що означає `*` перед змінною.
- (?) Чи збіг Output з Goal перевіряється одразу, чи потрібна окрема дія; що буде при перевищенні.
- (?) Як працюють `run`, `reload`, `save` над текстом і «line runner bugs» — лише назви з патчів.
- (?) Steam Deck — зі сторінки itch («works on Linux and Steam Deck»), у магазині Steam платформа — лише Windows.

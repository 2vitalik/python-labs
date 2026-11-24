---
title: One-Armed Bandit
slug: one-armed-bandit
aka: []
family: push-slide
also: [thinky]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2026
platforms: [web]
links:
  - {kind: itch, url: "https://iamshyguy.itch.io/one-armed-bandit", best: true, note: "грати в браузері; Thinky Puzzle Game Jam 6 «Locked Room», 4 вечори, PuzzleScript, рейтинг 4,9 з 31"}
  - {kind: other, url: "https://html-classic.itch.zone/html/18078090/index.html", note: "HTML-експорт (рушій Puzzlescript Plus): повний сирець — обʼєкти, правила, 31 секція рівнів"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=One-Armed+Bandit+puzzlescript+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 75
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, key-and-door, item-pickup, inventory-limit, button-toggle, reach-exit, stairs-levels, level-select, level-unlock, undo-unlimited, restart-level, sequential-levels, +carry-one-item, +single-key-carry, +magnet-pull, +magnet-hold, +grab-or-push, +door-by-delivery, +metal-detector-alarm, +force-through-walls, +ending-cutscene]
proposes: ["+card:grab-or-push", "+card:door-by-delivery", "+card:metal-detector-alarm", "+card:force-through-walls"]
author: opus
date: 2026-11-23
---

# One-Armed Bandit — однорукий злодій несе лише одну річ: порожньою рукою бере, повною штовхає, а двері розрізняють, чим їх відмикають

## Суть
Sokoban-пограбування особняка (Milanvis / iamshyguy, Thinky Puzzle Game Jam 6, тема «Locked Room»). Злодій має одну руку: зайшовши на ключ, магніт чи ящик з порожньою рукою, він їх **бере**, а з повною — **штовхає**. Ключ у руці чи штовхнутий ключ відмикає двері й зникає; є двері, що визнають лише штовхнутий ключ, лише «будь-що в руці», лише магніт чи лише ящик. Магніти тягнуть ключі й злодія з ключем по прямій навіть крізь стіни, а металошукачі піднімають тривогу на ключ і магніт.

## Поле і час
- Квадратна сітка; рівень — кімната особняка, згрупована секціями: Outside, Ground floor 1–8, Basement 1–9, Ascension 0–3, Attic 1–7, Fusebox, Gem (31 секція). Ascension — великі поверхи 31×15.
- Шари: фон · вихід · яма вниз / драбина вгору (переходи) · твердий шар (злодій, стіни, вікна, дах, двері, ключі, магніти, ящики, щитки) · металошукачі · поліція.
- Покроково; притягання магнітом рушій доганяє кадрами `again` (0,1 с) — по клітині за кадр.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Злодій | player | рука: порожня / ключ / магніт / ящик | рух 4 напрямки; порожньою рукою бере, повною штовхає |
| Ключ | object | — | береться або штовхається; відмикає двері чи щиток і зникає |
| Магніт | object | — | береться або штовхається; лежачи або в руці — тягне ключі по прямій |
| Ящик | object | — | береться або штовхається; відкриває ящикові двері |
| Двері звичайні | gate | — | ключ у руці або штовхнутий ключ |
| Двері «Sokoban» | gate | — | лише штовхнутий (чи притягнутий) ключ |
| Двері «Grab» | gate | — | будь-яка річ у руці; річ витрачається |
| Магнітні двері | gate | — | лише штовхнутий магніт |
| Ящикові двері | gate | — | лише штовхнутий ящик |
| Металошукач | hazard | увімк. / вимк. | ключ чи магніт на ньому (у руці теж) → тривога |
| Поліцейський | enemy | — | зʼявляється з тривогою довкола злодія; крізь нього не пройти |
| Щиток (fusebox) | switch | — | ключ у ньому вимикає всі металошукачі |
| Стіна · вікно · дах | static | — | непрохідні |
| Вихід · яма вниз · драбина вгору | static | — | злодій на ньому — рівень пройдено |
| Діамант | object | фінал | ящиком у руці штовхнути його в яму вгору |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(thief, dir)`.
- КОЛИ `contact(thief, key|magnet|box)` → ЯКЩО `state(thief, empty_hand)` → ТО `pickup`, `move(thief, dir)`, `set_state(thief, holding)`.
- КОЛИ `contact(thief, key|magnet|box)` → ЯКЩО `state(thief, holding)` і `free(cell_behind)` → ТО `push`; інакше `block` (магніт у стіну — хід скасовано).
- КОЛИ `contact(thief, door)` → ЯКЩО `has(thief, key)` → ТО `disappear_b`, `take(thief, key)`.
- КОЛИ `contact(key, door|sokoban_door)` → ТО `disappear_both` — штовхнутий або притягнутий ключ.
- КОЛИ `contact(thief, grab_door)` → ЯКЩО `state(thief, holding)` → ТО `disappear_b`, `take(thief, item)`.
- КОЛИ `contact(magnet, magnet_door)` → ТО `disappear_both`; КОЛИ `contact(box, box_door)` → ТО `disappear_both`.
- КОЛИ `contact(key, fusebox)` (штовхнутий або в руці) → ТО `transform(fusebox, keyed_fusebox)`, `set_state(all_detectors, off)`.
- КОЛИ `tick` → ЯКЩО `custom: «магніт або злодій із магнітом на одній лінії, ≥2 клітини, перешкоди між ними не важать»` → ТО `slide(key, to_magnet)` і `slide(thief_with_key, to_magnet)` — по клітині за кадр, до сусідньої клітини або упору.
- КОЛИ `contact(sliding_key, thief)` → ЯКЩО `state(thief, empty_hand)` → ТО `pickup`; інакше `push` (притягнутий ключ штовхає злодія чи ящик).
- КОЛИ `enter(key|magnet|thief_with_key|thief_with_magnet, detector)` → ЯКЩО `state(detector, on)` → ТО `spawn_at(cop, all_4_neighbours(thief))` — злодій оточений, ходити не може (лише undo/restart).
- КОЛИ `enter(thief, exit|hole_down|ladder_up)` → ТО `win`, `next_level`.
- Фінал: КОЛИ `enter(diamond, hole_up)` → ТО `win`, `custom: «катсцена падіння діаманта»`.
- Перемога: дійти до виходу / ями / драбини. · Поразка: формально нема; тривога = глухий кут. · Рахунку нема.

## Керування і ввід
- Стрілки/WASD — крок (з підбиранням або поштовхом); Z — undo; R — рестарт (стандарт PuzzleScript; на сторінці не вказано).
- Окремої дії «покласти» нема: річ із руки зникає лише у дверях чи щитку.

## Вікна, меню, HUD
- `main-menu` (Puzzlescript Plus): Start / Continue / Level Select (?).
- `level-select`: список секцій (Outside, Ground floor-1…, Basement-…, Attic-…, Gem); закриті, доки не дійшов (`level_select_lock`).
- `game-screen`: кімната; стан руки видно спрайтом злодія; HUD нема.
- `end-screen`: катсцена з діамантом і повідомлення «Whoops».
- Переходи: main-menu → level-select / game-screen → (вихід) наступна секція → … → Gem → end-screen.

## Фічі поза полем
- `levels-sequential` + `level-select` із замками (`level-unlock`) за секціями-поверхами (`stairs-levels`: яма вниз, драбина вгору).
- `undo` без ліміту, `restart-level`, `continue`.
- Нема підказок, редактора, рахунку.

## Варіації й родичі
- Родичі: `sokoban`, `block-in-the-lock` (ключі й замки в Sokoban), `magnet-block` (магніти), `kwirk`.
- Осі варіацій:
  - **рука**: бере одну річ, повна — штовхає (OAB) / інвентар без ліміту (`chips-challenge`) / лише штовхання (`sokoban`);
  - **як двері визнають ключ**: у руці / штовхнутий / будь-що в руці / за типом речі;
  - **магніт**: тягне крізь стіни по прямій (OAB) / полюси й злипання (`magnet-block`);
  - **детектор**: тривога на тип речі, вимикач — щиток (OAB) / лінія огляду охоронця.

## Цікавинки для курсу
- Стан руки (порожня / ключ / магніт / ящик) змінює, що робить той самий крок — 🌳.
- Пʼять типів дверей за способом доставки ключа — 🌳 (таблиця взаємодій).
- Магніт: пошук на 4 лініях, притягання по клітині за кадр, ланцюг «ключ штовхає ящик/злодія» — 🥉.
- Металошукач + щиток, що вимикає всі детектори — ☘️.
- Розвʼязувач BFS: стан = позиція + рука + ключі/магніти/ящики + стан детекторів — 🥈.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `impassable-cells`; `key-and-door`; `item-pickup` ↔ взяти річ; `inventory-limit` ↔ одна рука; `button-toggle` ↔ щиток вимикає детектори; `reach-exit`; `stairs-levels` ↔ яма вниз, драбина вгору; `level-select` + `level-unlock`; `undo-unlimited`, `restart-level`, `sequential-levels`.
- **Нема** → пропозиції карток:
  - `+carry-one-item`, `+single-key-carry` (уже пропоновані) — одна річ у руці.
  - `+magnet-pull`, `+magnet-hold` (уже пропоновані) — магніт тягне; магніт у руці теж.
  - `+grab-or-push` «Порожня рука бере, повна — штовхає» · entities/interact · 🌳.
  - `+door-by-delivery` «Двері визнають лише певний спосіб доставки ключа» · entities/interact · 🌳 · слот {modes: held|pushed|any_held|type}.
  - `+metal-detector-alarm` «Детектор на тип речі; тривога блокує гравця» · entities/interact · ☘️.
  - `+force-through-walls` «Сила діє по лінії крізь перешкоди, рух — до упору» · entities/move · 🌳.
  - `+ending-cutscene` — фінальна сцена з діамантом.

## Пропозиції до словників
- Нових слів у реченнях не знадобилось: правила записано `pickup`, `take`, `has`, `state`, `slide`, `spawn_at` і `custom`.
- `+card:grab-or-push`, `+card:door-by-delivery`, `+card:metal-detector-alarm`, `+card:force-through-walls` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: One-Armed Bandit](https://iamshyguy.itch.io/one-armed-bandit) — «Manoeuvre your way through a moguls mansion as a masked marauder missing an arm», Thinky Puzzle Game Jam 6: Locked Room, 4 вечори; коментар розробника: ключ несеш, доки не витратиш.
- [HTML-експорт гри](https://html-classic.itch.zone/html/18078090/index.html) — сирець Puzzlescript Plus: стани злодія (порожньо/ключ/магніт/ящик), правила взяття й поштовху, 5 типів дверей, магніти, детектори, поліція, щиток, умови переходів, секції рівнів.
- YouTube: пошук «One-Armed Bandit puzzlescript gameplay».

## Непевне
- (?) Рік 2026 — з черги й відносної дати «145 days ago»; точної дати не бачив.
- (?) Керування — стандарт PuzzleScript; розробник у коментарях згадує клавішу X, правил дії в сирці нема.
- (?) Магніт тягне «крізь стіни» — висновок з шаблону `[ключ | | ... | магніт]` без перевірки порожнечі; у грі не перевіряв, але закриті ряди магнітів у рівнях Attic-6 і Ascension-3 на це вказують.
- (?) Хто автор: сирець підписаний «Milanvis», сторінка — iamshyguy (схоже, той самий автор під двома іменами).

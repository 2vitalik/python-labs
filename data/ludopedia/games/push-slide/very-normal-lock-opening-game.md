---
title: Very Normal Lock Opening Game
slug: very-normal-lock-opening-game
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
  - {kind: itch, url: "https://tetramouse.itch.io/very-normal-lock-opening-game", best: true, note: "грати в браузері; правило одним абзацом, 10 рівнів, хинти автора в коментарях (rot13)"}
  - {kind: play, url: "https://html-classic.itch.zone/html/18071750/index.html", note: "PuzzleScript-експорт: повний код і 10 рівнів у sourceCode"}
  - {kind: play, url: "https://puzzlescriptnext.polyomino.com/play.html?p=7956a0964d700852b785fe36f5566d47", note: "складніший варіант рівня 9 (PuzzleScript Next, gist)"}
  - {kind: other, url: "https://itch.io/jam/thinky-puzzle-game-jam-6/rate/4712775", note: "Thinky Puzzle Game Jam 6 — сторінка оцінок"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Very+Normal+Lock+Opening+Game+puzzlescript", note: "пошук; геймплей"}
stage: v1
coverage: 80
mechanics: [move-4dir, keyboard-controls, push-object, multi-cell-size, key-and-door, reach-exit, level-select, level-unlock, undo-unlimited, restart-level, sound-effects, +push-chain, +half-cell-move, +lock-splits-open, +direction-dependent-split, +order-matters-push, +self-unlock-twist]
proposes: ["+effect:split", "+cond:aligned", "+card:lock-splits-open", "+card:half-cell-move", "+card:direction-dependent-split"]
author: opus
date: 2026-11-23
---

# Very Normal Lock Opening Game — штовхни ключ у замок (не замок на ключ!) — і замок розʼїжджається навпіл перпендикулярно поштовху; усе живе на сітці половинок

## Суть
PuzzleScript-гра Tetramouse для Thinky Puzzle Game Jam 6, 10 рівнів. Ключі й замки — квадрати 2×2 на сітці **половинок клітини**: якщо штовхнути цілий ключ рівно в цілий замок, ключ зникає, а замок розпадається на дві половинки, що відʼїжджають у боки **перпендикулярно** поштовху. Штовхати замок на ключ — звичайний Sokoban-поштовх, нічого не відчиняється. Кожне натискання рухає гравця на дві половинки, тож обʼєкти можуть застрягати зі зсувом на пів клітини — гравці називають це «not locked into the grid».

## Поле і час
- Логічна сітка — половинки клітини (`sprite_size 4`, кожен обʼєкт 2×2 половинки); рівні від коридору в 13 клітин із нішами над і під ним до кімнат ~6×5.
- Стіни бувають чвертями клітини (код `7` — клітина підлоги з чвертю стіни), тож упори стоять і посеред клітини.
- Шари: фон · службові маркери · підлога · стіна · ціль · гравець · ключі · замки · «мертвий» гравець.
- Хід = натискання → два кроки на пів клітини (другий — через `again`); якщо другий заблокований, гравець і обʼєкти лишаються зі зсувом.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Гравець | player | 2×2 половинки, синій | рухається жорстко, по 2 половинки за натискання; штовхає |
| Стіна | static | ціла або чверть клітини | непрохідна; зупиняє обʼєкт посеред клітини |
| Ціль | static | 2×2, червона | гравець має стати на неї повністю |
| Жовтий ключ | object | 2×2, «цілий» | штовхається; у замок — відчиняє й зникає |
| Жовтий замок | object | 2×2, «цілий» або половинка | штовхається; від ключа розпадається на дві половинки |
| Половинка замка | object | 1×2 або 2×1 | штовхається окремо; відчинити вдруге не можна |
| Синій ключ | object | 2×2 | штовхнутий у гравця — «відчиняє» гравця |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ТО `move(player, dir)` на пів клітини, потім `custom: «ще пів клітини тим самим напрямком»`.
- КОЛИ `contact(player | object, object)` → ЯКЩО `free(cells_ahead)` по всьому ланцюгу → ТО `push` ланцюгом (усі 2×2 — жорсткі); інакше `block` для всього ланцюга.
- КОЛИ `blocked(object)` → ТО `block`, а обʼєкти позаду лишаються там, де встигли (зсув на пів клітини).
- КОЛИ `contact(yellow_key, yellow_lock)` → ЯКЩО `custom: «ключ і замок цілі й вирівняні точно»` і `moving(key, up | down)` → ТО `disappear_a`, `custom: «ліва й права половинки замка відʼїжджають на пів клітини в боки»`.
- КОЛИ `contact(yellow_key, yellow_lock)` → ЯКЩО `custom: «цілі й вирівняні»` і `moving(key, left | right)` → ТО `disappear_a`, `custom: «верхня й нижня половинки розʼїжджаються вгору й униз»`.
- КОЛИ `contact(yellow_lock, yellow_key)` (замок рухається на ключ) → ТО `push` — звичайний поштовх, замок не відчиняється.
- КОЛИ `contact(blue_key, player)` → ТО `disappear_a`, `custom: «гравець розпадається навпіл, як замок, і розштовхує до двох рядів замків»`, `win` (у коді розкритий гравець одразу виграє).
- КОЛИ `all_on(player, goal)` і рух завершено → ТО `win`, `next_level`.
- Перемога: гравець цілком на цілі (або «розкритий» синім ключем). · Поразки нема. · Рахунку нема.

## Керування і ввід
- Стрілки / WASD — крок на клітину (дві половинки); Z — undo; R — рестарт; Esc — меню рівнів (стандарт PuzzleScript).

## Вікна, меню, HUD
- `splash-screen` — назва, автор (стандартний титул PuzzleScript).
- `level-select`: 10 секцій «section 1…10», `level_select_lock` — відкриваються по черзі, можна йти на 2 рівні наперед (`level_select_unlocked_rollover 2`).
- `game-screen`: поле, без HUD.
- `custom-window` — фінальне повідомлення «Thanks for playing this Very Normal Lock Opening Game!».

## Фічі поза полем
- `undo` без ліміту, рестарт; вибір рівня із замком і «запасом» у 2 рівні.
- Звуки: відчинення замка, «відчинення» гравця, поштовх, кінець рівня.
- Окремо — складніший варіант рівня 9 у PuzzleScript Next.

## Варіації й родичі
- Родичі: `push-slide/you-are-key` (ключ — ти сам), `push-slide/block-in-the-lock` (скласти ключ під контур замка), `push-slide/sokoban`, `push-slide/kwirk` (блоки кількох розмірів).
- Осі варіацій:
  - **сітка**: цілі клітини / половинки з упорами посеред клітини;
  - **що робить ключ**: зникає разом із дверима / відчиняє замок, що розпадається на штовхані половинки;
  - **порядок важить**: ключ у замок ≠ замок на ключ;
  - **хто ще «замок»**: лише замки / сам гравець (синій ключ).

## Цікавинки для курсу
- Сітка половинок і «крок = два півкроки», після яких лишається зсув — 🌳.
- Жорсткі тіла 2×2 з ланцюговим поштовхом і зворотним поширенням блокування — 🌳.
- Розпад замка на дві половинки перпендикулярно поштовху, далі — незалежні обʼєкти — 🥉.
- Асиметрія «хто кого штовхає» як правило взаємодії (ключ → замок відчиняє, замок → ключ ні) — ☘️.
- Розвʼязувач для 10 рівнів (BFS по позиціях у половинках) — 🥈.

## Мапа на каталог
- Є: `move-4dir`, `keyboard-controls`; `push-object` + `multi-cell-size` ↔ тіла 2×2; `key-and-door` ↔ ключ і замок; `reach-exit` ↔ ціль; `level-select` + `level-unlock`; `undo-unlimited`, `restart-level`; `sound-effects`.
- **Нема** → пропозиції карток:
  - `+push-chain`, `+half-cell-move` — уже пропоновані.
  - `+lock-splits-open` «Замок розпадається на дві штовхані половинки» · entities/interact · 🥉.
  - `+direction-dependent-split` «Вісь розпаду залежить від напрямку поштовху» · entities/interact · 🌳.
  - `+order-matters-push` «Ефект лише коли A штовхає B, не навпаки» · entities/interact · ☘️.
  - `+self-unlock-twist` — сам гравець виявляється замком (синій ключ).

## Пропозиції до словників
- `+effect:split` — обʼєкт розпадається на частини, що розходяться (уже кандидат корпусу ×5).
- `+cond:aligned` — два багатоклітинні обʼєкти вирівняні точно, без зсуву на пів клітини.
- `+card:lock-splits-open`, `+card:half-cell-move`, `+card:direction-dependent-split` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: Very Normal Lock Opening Game](https://tetramouse.itch.io/very-normal-lock-opening-game) — правило («push the key into the lock»), 10 рівнів, варіант рівня 9, коментарі про пів-клітинні зсуви й хинти автора.
- [PuzzleScript-експорт](https://html-classic.itch.zone/html/18071750/index.html) — повний код: обʼєкти 2×2, «moving twice», поштовх і блокування, відчинення й розпад, синій ключ, win conditions, 10 рівнів.
- [Варіант рівня 9](https://puzzlescriptnext.polyomino.com/play.html?p=7956a0964d700852b785fe36f5566d47) — gist «Level 9 Variant (Puzzlescript Next Script)», 5 липня 2026.
- [Thinky Puzzle Game Jam 6](https://itch.io/jam/thinky-puzzle-game-jam-6/rate/4712775) — джем.
- YouTube: пошук «Very Normal Lock Opening Game puzzlescript».

## Непевне
- (?) Чи розкриття гравця синім ключем — задумана перемога (рядок `[DeadPlayerTL] -> win`) і на якому рівні це трапляється — лише з коду, не грав.
- (?) Розміри рівнів 5–10 не дивився; «6×5» — оцінка за рівнями 2–4.

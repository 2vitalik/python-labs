---
title: Silicon Zeroes
slug: silicon-zeroes
aka: [SZ]
family: program-robots
also: []
klass: cursor
axes:
  field: graph
  time: programmed
  opponent: none
  info: full
  random: none
  goal: state
year: 2017
platforms: [Windows, macOS, Linux]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/684270/", best: true, note: "опис і 5 скриншотів: дошка-граф модулів, памʼять праворуч, тік-слайдер, вибір пазлів на дошці-крейдянці"}
  - {kind: other, url: "https://github.com/PleasingFungus/Silicon-Zeroes/blob/master/community/HOWTO.md", note: "офіційний гайд власних пазлів: 13 типів модулів, тести «початкова памʼять → очікувана», ліміт тіків, MODULEGOAL/TICKGOAL, прапори DELAY/AUTOCLOCK"}
  - {kind: itch, url: "https://pleasingfungus.itch.io/silicon-zeroes", note: "сторінка itch і devlog змін 1.1–1.2 (лідерборди, власні пазли)"}
  - {kind: other, url: "https://www.gamingonlinux.com/2017/10/silicon-zeroes-a-puzzle-game-where-you-end-up-designing-a-cpu-has-linux-support/page=1/", note: "огляд: модулі арифметики, читання й запису памʼяті"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Silicon+Zeroes+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 40
mechanics: [cursor-place, drag-drop-piece, sequential-levels, level-unlock, world-map, level-select, step-execution, rewind, leaderboard, achievements-window, game-screen, end-screen, +word-level-modules, +wire-drawing, +signal-propagation, +memory-test-spec, +io-test-streams, +solution-metrics, +metric-histograms, +ideal-targets, +instruction-decoder, +unstable-nil-values, +propagation-delay, +clock-period, +custom-puzzles, +story-dialogue]
proposes: ["+trigger:inputs_changed(module)", "+cond:stable(module)", "+effect:write_mem(addr, v)", "+effect:read_mem(addr)", "+role:module", "+role:wire", "+window:memory-panel", "+window:puzzle-board", "+ui:tick-slider", "+ui:module-goal", "+feature:custom-puzzle-folder"]
author: opus
date: 2026-11-23
---

# Silicon Zeroes — процесор з модулів рівня слів: суматори, латчі, селектори й памʼять (межа сімʼї, поле — граф)

## Суть
Пазл-кампанія від PleasingFungus (автор Manufactoria): гравець ставить на дошку модулі, що працюють з цілими словами (числа, літери, інструкції), і зʼєднує їх дротами так, щоб памʼять після симуляції збіглась з очікуваною в кожному тесті. Від «зробити, щоб суматор видав 3» гра доходить до конвеєрних процесорів, що виконують інструкції з памʼяті. **Межа сімʼї:** клітини як механіки нема — розташування модулів на папері в клітинку нічого не змінює, важать лише дроти (граф); клітинний родич — [turing-complete](turing-complete.md).

## Поле і час
- Дошка — «папір у клітинку»: модулі ставляться з прилипанням до дрібної сітки (координати в збереженні кратні 16 px), дроти малюються лініями між портами й автоматично ламаються під 45°; позиція на логіку не впливає (`field: graph`).
- Памʼять — окрема панель праворуч: нумеровані слоти (0, 1, 2…), у кожному число, літера (A–Z, пробіл), інструкція (опкод, джерело, ціль, призначення), `?` (невідоме/нестабільне) або `-` (без живлення).
- Час — тіки; тест іде від початкової памʼяті до ліміту тіків, симуляцію можна крутити вперед і назад. Частина пазлів — з затримкою: модулю треба час стабілізуватись після зміни входів (прапор `DELAY`), період такту задає гравець або гра (`AUTOCLOCK`).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Number | source | значення (налаштовується) | постійне число на виході |
| Adder / Subtract / Multiplier | conduit | 2 входи | сума («Sum: The inputs added together») / різниця / добуток |
| Equals | conduit | 2 входи | порівняння → значення-ознака (?) |
| Latch | container | — | запамʼятовує значення раз на тік (туторіал «Time») |
| Register | container | налаштування | регістр зі збереженням за умовою (?) |
| Reader | source | адреса | видає вміст слота памʼяті |
| Writer | sink | адреса, значення | записує значення в слот памʼяті |
| Instruction Decoder | conduit | — | розбирає інструкцію на опкод, джерело, ціль, призначення |
| Input Selector / Output Selector | switch | налаштування | мультиплексор: вибір одного з входів / виходу за керуючим значенням (?) |
| Op Selector | switch | опкоди | вибір гілки за опкодом інструкції (?) |
| Дріт | conduit | колір | переносить значення від виходу до входу; колір тягнеться крізь регістри |
| Слот памʼяті | tile | адреса, значення | перевіряється тестом |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(place)` → ЯКЩО `custom: «тип модуля дозволений у пазлі»` → ТО `place(player, module)`; заздалегідь поставлені модулі недозволених типів — сірі й не видаляються.
- КОЛИ `custom: «змінились входи модуля»` → ТО `custom: «вихід = функція входів»`; ЯКЩО `mode(DELAY)` → ТО `custom: «вихід ? (нестабільний), доки модуль не стабілізується»`.
- КОЛИ `custom: «вхід без живлення»` → ТО `custom: «вихід - (nil)»`.
- КОЛИ `tick` → ТО `custom: «Latch/Register/Writer виконують дію раз на тік»`; Writer — `custom: «memory[адреса] := значення»`.
- КОЛИ `input(test)` → ТО `custom: «симуляція тесту з його початковою памʼяттю»`.
- КОЛИ `custom: «памʼять = очікувана»` → ЯКЩО `counter(ticks, <=, limit)` → ТО `custom: «тест пройдено»`; КОЛИ `counter(ticks, >, limit)` → ТО `custom: «тест провалено»`.
- КОЛИ `all_constraints_met` (усі тести) → ТО `win`, `window(end-screen)`, `unlock(next_puzzles)`.
- Перемога: усі тести пазла (у пізніх — до 50) · Поразка: нема — правиш схему · Рахунок: кількість модулів (дублікати Number не рахуються) і тіки, кожне проти «ideal» пазла; гістограми й лідерборди Steam.

## Керування і ввід
- Перетягнути модуль із палітри на дошку; дроти — від порту до порту; клік по модулю — налаштування (число, опкоди селектора).
- Кнопка «Test» — у симуляцію; тік-слайдер, крок назад/вперед, play/fast-forward; Escape — назад до редагування.

## Вікна, меню, HUD
- `puzzle-board` (custom, `world-map`): шкільна дошка з назвами пазлів крейдою, стрілки залежностей, зірки складності; кілька дошок (Board 1–3) і «Asides».
- `game-screen`: опис пазла з портретом персонажа й червоними правилами / зеленими підказками, `module-goal` (custom: «Modules: 28 (Ideal: 28)»), ліміт тіків, дошка, `memory-panel` (custom: поточна/очікувана памʼять, «TEST 01/50»), `tick-slider` (custom).
- `end-screen`: текст перемоги, метрики проти ideal; `leaderboard` (з 1.1.0); `achievements-window` (Steam).

## Фічі поза полем
- `custom-puzzle-folder`: власні пазли з теки `community/` (метадані, тести, опис, стартові модулі) — з версії 1.2.
- Секретні пазли, сюжет 1960-х у першому стартапі Кремнієвої долини (персонажі Alicia, Carol, Fred, Laszlo, Jack).
- `leaderboard-online`, гістограми, Steam Cloud, досягнення.

## Варіації й родичі
- [turing-complete](turing-complete.md) — те саме «зібрати CPU», але з бітів на клітинній сітці; [manufactoria](manufactoria.md) — попередня гра автора; [tis-100](tis-100.md) — готовий CPU, програма асемблером; [kohctpyktop](kohctpyktop.md) — нижчий рівень (транзистори).
- **Осі варіацій:** одиниця сигналу (біт / слово) · чи має значення розташування (сітка / граф) · модель часу (миттєва / із затримкою стабілізації) · спосіб перевірки (вихідні потоки / знімок памʼяті).

## Цікавинки для курсу
- Dataflow-симулятор графа модулів зі значеннями «число / ? / nil» — 🥉.
- Затримка стабілізації й тактування: коли можна записувати — 🥈.
- Тест «початкова памʼять → очікувана» з лімітом тіків і власним форматом файлу — 🌳.
- Декодер інструкцій + селектор опкодів = мінімальний процесор — 🥇.
- Метрики «модулі / тіки» проти ideal — ☘️.

## Мапа на каталог
- Є: `cursor-place` · `drag-drop-piece` · `sequential-levels` · `level-unlock` · `world-map` (дошка пазлів) · `level-select` · `step-execution` · `rewind` (тест назад) · `leaderboard` · `achievements-window` · `game-screen` · `end-screen`.
- **Нема** → пропозиції карток:
  - `+wire-drawing`, `+signal-propagation`, `+io-test-streams`, `+solution-metrics`, `+metric-histograms` — підтвердження (Turing Complete, TIS-100).
  - `+word-level-modules` «Модулі над словами, не бітами» · 🥉; `+instruction-decoder` · 🌳.
  - `+memory-test-spec` «Тест — знімок памʼяті до/після» · 🌳; `+ideal-targets` · ☘️.
  - `+unstable-nil-values` «Значення ? і nil поряд із числами» · 🌳; `+propagation-delay` · 🥈; `+clock-period` · 🌳.
  - `+custom-puzzles` «Пазли гравців з текстових файлів» · 🥉; `+story-dialogue` · ☘️.

## Пропозиції до словників
- `+trigger:inputs_changed(module)` — змінились входи модуля; `+cond:stable(module)` — модуль стабілізувався.
- `+effect:write_mem(addr, v)`, `+effect:read_mem(addr)` — запис/читання слота памʼяті.
- `+role:module`, `+role:wire` (підтвердження з Turing Complete).
- `+window:memory-panel`, `+window:puzzle-board`; `+ui:tick-slider`, `+ui:module-goal`.
- `+feature:custom-puzzle-folder`.

## Джерела
- ⭐ [Steam: Silicon Zeroes](https://store.steampowered.com/app/684270/) — опис, 70+ пазлів, 5 скриншотів (дошка, памʼять, тік-слайдер, туторіали Multiwiring і Time, дошка пазлів).
- [GitHub: HOWTO власних пазлів](https://github.com/PleasingFungus/Silicon-Zeroes/blob/master/community/HOWTO.md) — 13 типів модулів, формат тестів і значень, ліміти й цілі, прапори; приклад `community/example` (координати модулів, опкоди LDAC/SVAC/ADAC/BAKP/RSTR).
- [itch.io + devlog](https://pleasingfungus.itch.io/silicon-zeroes) — зміни 1.1.0 (лідерборди, ideal, тік-ліміти), 1.1.1, 1.2 (власні пазли).
- [GamingOnLinux](https://www.gamingonlinux.com/2017/10/silicon-zeroes-a-puzzle-game-where-you-end-up-designing-a-cpu-has-linux-support/page=1/) — короткий огляд.
- YouTube: пошук «Silicon Zeroes gameplay».

## Непевне
- (?) Точна семантика Equals, Register, Input/Output Selector, Op Selector — назви з HOWTO, поведінка за аналогією з назвами.
- (?) Чи Writer пише щотіку чи за умовою; як саме задається період такту.
- (?) Чи дроти лише прямі з авторозломом, чи гравець веде їх сам — видно лише на скриншотах.
- (?) Число пазлів: «понад сімдесят» (Steam) плюс додані оновленнями.

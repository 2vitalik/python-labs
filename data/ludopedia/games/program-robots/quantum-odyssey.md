---
title: Quantum Odyssey
slug: quantum-odyssey
aka: [QO]
family: program-robots
also: [thinky]
klass: cursor
axes:
  field: square
  time: programmed
  opponent: none
  info: full
  random: none
  goal: state
year: 2025
platforms: [Windows, macOS, Linux]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/2802710/", best: true, note: "ранній доступ з 29.01.2025: 70+ модулів, 500+ візуальних пазлів, енциклопедія 300+ сторінок, пісочниця, асинхронний PvP, редактор; скриншоти Computation Map і панелі схеми"}
  - {kind: other, url: "https://arxiv.org/abs/2106.07077", note: "стаття розробників (2021): Plinko-дошка, кульки-амплітуди, слоти під Qubit0/Qubit1, гейти H/X/CTRL, ціль — статичні кульки внизу"}
  - {kind: other, url: "https://arxiv.org/abs/2202.07756", note: "огляд квантових ігор, розділ 4.5 Quantum Odyssey: вектор стану в реальному часі, до 5 кубітів, експорт у Qiskit"}
  - {kind: official, url: "https://www.quarksinteractive.com/quantum-odyssey", note: "сторінка гри: приклади рівнів Bell State, Grover, W State з кодом Qiskit і gate_cap"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Quantum+Odyssey+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 45
mechanics: [drag-drop-piece, cursor-place, level-select, level-unlock, world-map, puzzle-select, leaderboard, in-game-editor, editor-window, codex-window, tutorial-window, particles, achievements-window, game-screen, +gate-slot-circuit, +amplitude-balls, +phase-color, +interference-merge, +controlled-gate, +custom-gate-builder, +mystery-gate, +gate-cap, +state-vector-panel, +target-state-match, +solution-metrics, +metric-histograms, +sandbox-mode, +async-hack-pvp, +qiskit-export, +story-dialogue]
proposes: ["+trigger:circuit_changed", "+effect:apply_gate(g, qubits)", "+effect:interfere(a, b)", "+cond:control_bit(q, 1)", "+role:gate", "+role:qubit-line", "+window:computation-map", "+window:state-info", "+window:gate-builder", "+window:metric-histograms", "+ui:reaction-table", "+ui:gate-palette", "+feature:qiskit-export", "+feature:async-pvp"]
author: opus
date: 2026-11-23
---

# Quantum Odyssey — збери квантову схему з гейтів на сітці слотів і доведи кульки-амплітуди до цільового стану

## Суть
Пазл-кампанія з квантових обчислень від Quarks Interactive: гравець перетягує гейти (H, X, CTRL та інші) у слоти під лініями кубітів, а на **Computation Map** у реальному часі видно, як вектор стану тече вниз дошкою, схожою на Plinko. Кожна амплітуда — кулька над бітрядком (00, 01, 10, 11…): розмір — модуль, колір — фаза; коли гілки сходяться, кульки складаються (інтерференція). Пазл розвʼязано, коли кульки на виході збігаються за розміром і кольором із цільовими. Гра — «zachlike»: метрики рішення, гістограми, лідерборди.

## Поле і час
- **Панель схеми** (Circuit): стовпці — кубіти (Qubit 0, Qubit 1…), рядки — слоти кроків; гейт займає слот (CTRL і багатокубітні — кілька стовпців). Це клітинний шар гри: стовпець × крок.
- **Computation Map**: стовпці — усі 2ⁿ бітрядки (для двох кубітів 00/01/10/11) зверху (вхід) і знизу (вихід); між ними шари шляхів — по шару на гейт; шляхи перехрещуються, де гейт змішує бітрядки.
- Розмір: до 5 кубітів (стаття 2021: «limited by the developer to systems of up to 5 quantum bits»), тобто до 32 стовпців карти.
- Час: схема — статична програма; кульки безперервно спавняться на вході й падають, доки пазл не розвʼязано (`time: programmed`, анімація в реальному часі).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Лінія кубіта | zone | номер кубіта | стовпець слотів у панелі схеми |
| Слот | zone | кубіт × крок | вільний або з гейтом |
| Гейт H (Адамар) | gate | 1 кубіт | розгалужує кожен бітрядок на два (суперпозиція); для біта 1 — гілка з фазою −1 |
| Гейт X | gate | 1 кубіт | міняє 0↔1 у біті кубіта: кульки переходять у сусідній стовпець |
| Гейти Y, Z, S, I | gate | 1 кубіт | Z/S змінюють фазу бітрядків з бітом 1 (×−1 / ×i); I — нічого |
| Поворотні гейти (RX π/4 …) | gate | кут | дробовий поворот (видно в палітрі на скриншоті) (?) |
| CTRL | gate | керуючий кубіт | гейт у тому ж кроці діє лише на бітрядки, де керуючий біт = 1 |
| Власний гейт | gate | матриця гравця | збирається в «Create gate» і стає гейтом палітри |
| Гейт «?» | gate | прихований оператор | заданий пазлом (неприбираний); його дію видно лише на карті |
| Кулька (сигіл) | object | модуль, фаза | амплітуда бітрядка; падає шляхами, складається з іншими |
| Цільова кулька | mark | модуль, фаза | статична кулька внизу — опис розвʼязку |
| Шлях | conduit | комплексний множник (колір) | множить амплітуду кульки, що ним іде |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(drag gate → slot)` → ЯКЩО `free(slot)` and `custom: «гейт доступний у пазлі»` → ТО `place(player, gate)`; інакше `block`.
- КОЛИ `custom: «схема змінилась»` → ТО `custom: «перерахувати вектор стану: U_k·…·U_1·|00…0⟩»` і перебудувати шляхи карти.
- КОЛИ `tick` → ТО `spawn_at(ball, input_bitstring)` — у пілоті завжди з 00; кульки `fall` вниз шарами.
- КОЛИ `custom: «кулька проходить шар гейта H на кубіті q»` → ТО `split(ball)` — по гілці в обидва бітрядки (0 і 1 у біті q), модуль ÷√2; гілка 1→1 — `custom: «фаза ×(−1)»`.
- КОЛИ `custom: «шар гейта X на кубіті q»` → ТО `move(ball, bitstring з інвертованим бітом q)`.
- КОЛИ `custom: «шар гейта Z / S на кубіті q»` → ЯКЩО `custom: «біт q = 1»` → ТО `custom: «фаза ×(−1) / ×i»` (зміна кольору).
- КОЛИ `custom: «шар гейта з CTRL»` → ЯКЩО `custom: «керуючий біт = 1»` → ТО `custom: «застосувати гейт»`; інакше кулька йде прямо.
- КОЛИ `custom: «кулька йде шляхом»` → ТО `custom: «амплітуда × комплексне число шляху»` (таблиця «Reactions between paths and sigils — rules of complex number multiplication»).
- КОЛИ `contact(ball, ball)` → ТО `merge(ball, ball, ball)` з `custom: «комплексне додавання: протилежні фази гасяться, однакові — більша кулька»` (таблиця «Reactions from sigil collisions»), `custom: «частинки інтерференції»`.
- КОЛИ `reach(ball, bottom)` → ЯКЩО `custom: «вихід ≠ цільові кульки»` → ТО `disappear(ball)`, і спавн повторюється.
- КОЛИ `custom: «кульки на виході = цільові за розміром і кольором»` → ТО `win`, `custom: «записати рахунок, гейти, час»`, `unlock(next_puzzle)`.
- КОЛИ `counter(gates, >=, gate_cap)` → ТО `block` (?).
- Перемога: вихідний стан = цільовий · Поразка: нема — правиш схему · Рахунок: score, кількість гейтів рішення («total solution gates»), витрачений час; порівняння з гравцями — гістограма й таблиця «Community's best».

## Керування і ввід
- Drag-n-drop гейта з палітри «Gate selection» у слот панелі «Circuit»; сторінки палітри стрілками; «Create gate» — власний гейт.
- Кнопки внизу — номери пазлів модуля; клік по стовпцю/кульці відкриває «State information» з тензором (матрицею кроку) і вектором стану (?).
- Ні клавіатурного руху, ні таймера: чиста робота курсором.

## Вікна, меню, HUD
- `map-window` / `world-map`: карта модулів-вузлів у «космосі», нелінійна кампанія.
- Панель модуля: назва й опис («The Alphabet of Our Universe»), список пазлів із рахунками, кнопка «Start puzzle»; `leaderboard` «Community's best» (гравець, час, гейти, score) і `metric-histograms` «My ranking» з брекетами.
- `game-screen`: `gate-palette` (custom), панель схеми (кубіти × слоти), `computation-map` (custom: дошка з бітрядками вгорі й внизу), `reaction-table` (custom: правила множення й додавання кольорів), HUD «Quanta: n · Gates: n · Awaiting solution».
- `state-info` (custom): тензор і стан поточного кроку; `dialogue-window`: персонаж («Sage of Axioms») пояснює поняття.
- `codex-window`: енциклопедія 300+ сторінок; `gate-builder` (custom): створення власного гейта.
- `editor-window`: редактор пазлів (Steam: «Includes level editor»); пісочниця; PvP-розділ.
- Переходи: карта → модуль → пазл (game-screen) → розвʼязано → наступний пазл модуля.

## Фічі поза полем
- `mode-sandbox`: будь-яка класична чи квантова система, імпорт алгоритму для візуалізації.
- Асинхронний PvP: «зламати» творіння інших гравців; публікація пазлів спільноти (`level-sharing`).
- `leaderboard-online` і гістограми метрик («zachlike»), `achievements`.
- Сюжет і нелінійна кампанія з повністю голосовим (у 2022 — «fully narrated») навчанням; `codex` — енциклопедія.
- Експорт у Qiskit і запуск на IBM QCPU — обіцяно в огляді 2022 (?).

## Варіації й родичі
- У корпусі: [turing-complete](turing-complete.md) (класична схема з вентилів, теж «драбина» понять), [kohctpyktop](kohctpyktop.md), [silicon-zeroes](silicon-zeroes.md); quantum-родичі поза корпусом — Quantum Moves, Hello Quantum, Quantum Flytrap (?).
- Осі варіацій: **що є клітиною** (слот схеми / бітрядок карти) · як показано амплітуду (розмір + колір) · кількість кубітів (1–5) · що дано (вхід і ціль / прихований оператор «?», який треба «відкотити»).

## Цікавинки для курсу
- Симулятор вектора стану для 1–3 кубітів: гейт як матриця 2ⁿ×2ⁿ, крок — множення — 🥈.
- Візуалізація амплітуд кульками: розмір = |a|, колір = фаза (4 кольори для 1, i, −1, −i) — 🥉.
- Інтерференція як злиття кульок у стовпці з комплексним додаванням (гасіння протилежних) — 🥉.
- CTRL-гейт: умова на біт керуючого кубіта — 🌳.
- Перевірка рішення: вихідний вектор ≈ цільовий з допуском — 🌳.
- Пазл «відкоти прихований оператор»: знайти обернений гейт до «?» — 🥇 (пошук у просторі схем).

## Мапа на каталог
- Є: `drag-drop-piece` · `cursor-place` · `level-select` · `level-unlock` · `world-map` · `puzzle-select` · `leaderboard` · `in-game-editor` · `editor-window` · `codex-window` · `tutorial-window` · `particles` (інтерференція) · `achievements-window` · `game-screen`.
- **Нема** → пропозиції карток:
  - `+gate-slot-circuit` «Схема: слоти кубіт × крок» · interface/input · 🌳.
  - `+amplitude-balls` «Амплітуди як кульки над бітрядками» · interface/graphics · 🥉; `+phase-color` · ☘️.
  - `+interference-merge` «Складання амплітуд у стовпці» · game-logic · 🥉.
  - `+controlled-gate` · 🌳; `+custom-gate-builder` · 🥈; `+mystery-gate` «Прихований оператор пазла» · 🌳; `+gate-cap` (?) · ☘️.
  - `+state-vector-panel` «Тензор і вектор стану поточного кроку» · interface/hud · 🌳; `+target-state-match` · 🌳.
  - `+solution-metrics`, `+metric-histograms`, `+sandbox-mode` — підтвердження (TIS-100, Opus Magnum).
  - `+async-hack-pvp` «Зламати рішення іншого гравця» · game-logic/opponent · 🥈; `+qiskit-export` · 🥉; `+story-dialogue` · ☘️.

## Пропозиції до словників
- `+trigger:circuit_changed` — схема змінилась → перерахунок стану.
- `+effect:apply_gate(g, qubits)` — застосувати гейт до вектора стану; `+effect:interfere(a, b)` — комплексне додавання амплітуд.
- `+cond:control_bit(q, 1)` — керуючий біт дорівнює 1.
- `+role:gate`, `+role:qubit-line` — гейт у слоті й лінія кубіта.
- `+window:computation-map`, `+window:state-info`, `+window:gate-builder`, `+window:metric-histograms`.
- `+ui:reaction-table` — таблиці правил множення/додавання кольорів; `+ui:gate-palette`.
- `+feature:qiskit-export`, `+feature:async-pvp`.

## Джерела
- ⭐ [Steam: Quantum Odyssey](https://store.steampowered.com/app/2802710/) — опис, обсяг контенту, режими, 11 скриншотів (панель схеми, Computation Map, таблиці реакцій, карта модулів, лідерборд-гістограма, State information).
- [arXiv 2106.07077](https://arxiv.org/abs/2106.07077) — пілот у школах: Plinko-дошка, кульки падають з 00, розмір/колір, гейти H/X/CTRL у слотах під Qubit0/Qubit1, пазл 11 з гейтом «?», ціль — статичні кульки.
- [arXiv 2202.07756](https://arxiv.org/abs/2202.07756) — розділ 4.5: вектор стану в реальному часі, енциклопедія, плани на Qiskit/мультиплеєр.
- [Quarks Interactive: Quantum Odyssey](https://www.quarksinteractive.com/quantum-odyssey) — приклади рівнів з кодом Qiskit і `gate_cap`.
- YouTube: пошук «Quantum Odyssey gameplay».

## Непевне
- (?) `gate_cap` — ліміт гейтів у пазлі чи лише орієнтир (видно в коді прикладів, не в описі).
- (?) Склад палітри (Y, S, I, RX π/4, «RT 1/2») — прочитано з дрібного скриншота; повний список гейтів не перевірено.
- (?) Скільки кольорів-фаз: таблиці реакцій на скриншоті 4×4 — схоже на 1, i, −1, −i, але поворотні гейти дають інші фази.
- (?) Формула score; чи впливає час на рахунок.
- (?) Вимірювання й шум (є в описі Steam) — чи вносять випадковість у пазли (`random: none` під питанням).
- (?) Рік: публічна альфа — до 2022, ранній доступ Steam — 2025; у шапці — 2025.

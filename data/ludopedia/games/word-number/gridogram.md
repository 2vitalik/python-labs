---
title: Gridogram
slug: gridogram
aka: []
family: word-number
also: []
klass: puzzle
axes:
  field: square
  time: static
  opponent: none
  info: partial
  random: none
  goal: state
year: 2025
platforms: [web]
links:
  - {kind: play, url: "https://www.gridogram.com/", best: true, note: "сама гра: сітка, цитата рисками, «Aim for gold», Give Up, Reset, Show All Words, Vault, анімація how-to-play"}
  - {kind: other, url: "https://www.gridogram.com/blah/playing", note: "як грати: свайп / тап сусідніх літер, золоті й сині слова, нова цитата щодня"}
  - {kind: other, url: "https://www.gridogram.com/blah/words", note: "словник: Wordnik + Wiktionary, які мітки виключають слово, апострофи"}
  - {kind: other, url: "https://www.gridogram.com/blah/competing", note: "швидкість, точність, кількість слів; рейтингу нема"}
  - {kind: other, url: "https://www.gridogram.com/blah/creating", note: "як будують сітку: 4×4 / 5×4, сусідство з діагоналями, без повтору клітини, порожні клітини"}
  - {kind: other, url: "https://www.gridogram.com/blah/schedule", note: "теми цитат за днями тижня"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=gridogram+cracking+the+cryptic", note: "пошук; відео Cracking The Cryptic, на яке посилається гра"}
stage: v1
coverage: 60
mechanics: [daily-puzzle, word-validation, path-drawing, cell-click, swipe-gestures, completion-detection, keep-playing-after-win, share-result, profile-stats, level-bank, puzzle-select, theme-select, game-screen, help-window, about-window, +path-trace-word, +found-words-list, +hidden-quote, +gold-blue-words, +accuracy-score, +give-up-reveal, +blank-cells, +weekday-themes, +word-frequency-chart, +apostrophe-skip]
proposes: ["+cond:path_adjacent8", "+cond:in_quote", "+ui:quote-dashes", "+ui:found-words-list", "+ui:accuracy-meter", "+ui:word-frequency-bars", "+window:archive-window", "+feature:weekday-themes", "+feature:suggest-content", "+card:hidden-quote", "+card:gold-blue-words"]
author: opus
date: 2026-11-23
---

# Gridogram — щоденна цитата схована в сітці літер: веди шляхом по сусідах, золоті слова — з цитати, сині — лише підказка

## Суть
Щоденна веб-головоломка: над сіткою літер (зазвичай 4×4 або 5×4) — цитата, показана рисками, а кожне її слово можна провести шляхом по сусідніх клітинах. Гравець свайпом чи тапами шукає будь-які слова; ті, що є в цитаті, стають **золотими**, решта — **синіми**: вони не в цитаті, але їхнє місце на сітці підказує, де шукати. Ядро — Boggle навпаки: не «знайди якомога більше», а «вгадай саме ці слова», і впізнавання цитати раптом скорочує пошук. Метрики — швидкість, точність (частка золотих серед знайдених до розвʼязку) і кількість слів.

## Поле і час
- Сітка «майже квадратна»: n×n або n×(n−1); найчастіше 4×4 і 5×4, зрідка 5×5, довга цитата може вимагати 6×6.
- Деякі клітини порожні (приклади автора: одна в 4×4, три в 5×4).
- Сусідство з діагоналями: кутова клітина має 3 сусіди, крайова — 5, внутрішня — 8; у межах слова клітину не повторюють.
- Над сіткою — цитата рисками (одна риска на літеру (?)); під сіткою — алфавітний список знайдених слів.
- Час статичний, але швидкість розвʼязання міряється; нова цитата щодня, тема — за днем тижня.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Клітина-літера | tile | літера | вузол шляху; одна клітина може служити кільком словам |
| Порожня клітина | static | — | розриває шляхи |
| Шлях | mark | послідовність сусідніх клітин без повторів | на відпусканні перевіряється як слово |
| Золоте слово | mark | слово з цитати | у списку золотим; відкриває місце в цитаті (?) |
| Синє слово | mark | словникове, не з цитати | у списку синім; позиція на сітці — підказка |
| Цитата | zone | ряди рисок, автор (?) | мета: знайти всі її слова |
| Словник | static | ~183 тис. слів (Wordnik + Wiktionary) | слово без «звичайного» значення у Wiktionary відкидається |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `level_start` → ТО `custom: «сітка літер, цитата рисками»`, `timer(start)`.
- КОЛИ `input(swipe | tap letter)` → ЯКЩО `custom: «клітина — сусід попередньої (8 напрямків), ще не в цьому шляху, не порожня»` → ТО `set_state(tile, selected)`; інакше `block`.
- КОЛИ `input(🗑️)` → ТО `custom: «скинути поточне виділення»`.
- КОЛИ `input(release | submit)` → ЯКЩО `in_dictionary(word)` and `custom: «слово є в цитаті»` → ТО `mark(word, gold)`, `custom: «додати в алфавітний список»`, `reveal(quote word)` (?).
- КОЛИ `input(release | submit)` → ЯКЩО `in_dictionary(word)` and `not custom: «слово в цитаті»` → ТО `mark(word, blue)` — точність падає, якщо цитату ще не розвʼязано.
- КОЛИ `input(release | submit)` → ЯКЩО `not in_dictionary(word)` → ТО `custom: «слово не зараховано»` (?).
- Апострофи: КОЛИ `input(path)` → ЯКЩО `custom: «скорочення чи присвійна форма (you're, life's) є в цитаті»` → ТО `custom: «шлях без апострофа зараховує її»`; `its` і `it's` з цитати відкриваються разом як одне слово.
- Словник: ЯКЩО `custom: «усі англійські значення у Wiktionary позначені obsolete / archaic / dated / informal / nonstandard / misspelling / abbreviation / regional…»` → ТО `custom: «слова нема в словнику»` (gaol, kewl, doco, hafta).
- КОЛИ `custom: «знайдено всі слова цитати»` → ТО `win`, `timer(stop)`, `custom: «точність = частка золотих серед слів, знайдених до розвʼязку»`.
- КОЛИ `after(win)` → ТО `custom: «можна шукати слова далі — лічильник слів X з N»` (рекорд — 574 з 666, 01.11.2025).
- КОЛИ `input(Give Up)` → ТО `reveal(quote)` (?), `custom: «пазл завершено без розвʼязку»`.
- КОЛИ `input(Reset Gridogram)` → ТО `restart`.
- Побудова (інваріант пазла): `custom: «кожне слово цитати проводиться шляхом по сусідах без повтору клітини»`.
- Перемога: уся цитата · Поразки нема (лише Give Up) · Рахунок: ⏱️ швидкість, 🎯 точність, 🔎 кількість слів; рейтингу нема — гравці порівнюються, ділячись результатом.

## Керування і ввід
- Свайп пальцем / мишею по сусідніх літерах або тапи по літерах по черзі.
- Кнопка 🗑️ — скинути виділення; Give Up; Reset Gridogram.
- Перемикач світлої / темної теми (☀️ / 🌙).

## Вікна, меню, HUD
- `game-screen`: `quote-dashes` над сіткою, сітка, `found-words-list` (алфавітний, золоті й сині), заклик «Aim for gold», кнопки 🗑️ / Give Up / Reset.
- `help-window`: анімація how-to-play і посилання на відео Cracking The Cryptic.
- `end-screen` (`custom-window`): ⏱️ / 🎯 / 🔎, «Share today's Gridogram» (Share / Copy).
- `stats-window` (`custom-window`): «Show All Words» — стовпчики, як часто кожне слово знаходили всі гравці, свої — темнішими; графік своїх метрик проти анонімних чужих.
- `puzzle-select` — Vault (архів минулих цитат).
- `about-window` — розділ «Blah»: розклад, змагання, цитати, слова, як створюють сітки; форма «Suggest a quote».
- Переходи: game-screen → (цитата знайдена / Give Up) підсумок → Share або Show All Words; меню: Play Today's · Vault · Blah.

## Фічі поза полем
- `daily-puzzle` з `weekday-themes`: пн — музика, вт — лідери й спорт, ср — будь-що, чт — філософія, релігія, наука, пт — література, сб — кіно й ТБ, нд — приказки.
- `puzzle-bank` (Vault), `share-result` (посилання і копіювання), статистика проти всіх без акаунтів — свідомо без рейтингу.
- `theme-select` (світла / темна); `suggest-content` — форма «Suggest a quote».
- Добір цитат: відомі, без поширених перекручень, з першоджерелом; правопис — як в оригіналі (британський / американський).

## Варіації й родичі
- [boggle.md](boggle.md), [squaredle.md](squaredle.md) — той самий шлях по 8 сусідах; Squaredle теж має обовʼязкові й бонусні слова, але без цитати.
- [nyt-connections.md](nyt-connections.md) (Strands) — шлях по сусідах із прихованою темою; [dropquote.md](dropquote.md), [acrostic.md](acrostic.md) — схована цитата, відновлювана з літер.
- **Осі варіацій:** ціль (усі слова / обовʼязкові / слова цитати) · роль «зайвих» слів (очки / бонус / підказка позицією) · метрика (очки / точність / швидкість) · поле (повна сітка / з порожніми клітинами).

## Цікавинки для курсу
- Шлях по 8 сусідах без повтору + перевірка словником — 🌳.
- Класифікація знайденого: золоте (у цитаті) / синє / не слово; апостроф-правило для скорочень — ☘️.
- Метрика точності «частка золотих до розвʼязку» і продовження гри після перемоги — ☘️.
- Солвер: усі слова сітки (trie + DFS) і частота знаходження кожного слова гравцями — 🥉.
- Генератор: розкласти слова цитати в сітку n×(n−1) так, щоб кожне проводилось шляхом (оцінка через граф сусідства літер, далі пошук з поверненням) — 👑 (автор описує перебір, Glasgow Subgraph Solver і допомогу науковців).

## Мапа на каталог
- Є: `daily-puzzle` · `word-validation` ↔ словник Wordnik + Wiktionary · `path-drawing` + `swipe-gestures` + `cell-click` ↔ свайп / тапи · `completion-detection` · `keep-playing-after-win` ↔ слова після розвʼязку · `share-result` · `profile-stats` ↔ графік проти всіх · `level-bank` + `puzzle-select` ↔ Vault · `theme-select` · `game-screen`, `help-window`, `about-window`.
- **Нема** → пропозиції карток:
  - `+path-trace-word`, `+found-words-list`, `+accuracy-score` — уже пропоновані корпусом (Boggle, Squaredle).
  - `+hidden-quote` «Цитата рисками, яку відкривають знайдені слова» · game-logic/win · 🌳.
  - `+gold-blue-words` «Знайдені слова ділять на цільові й підказкові за позицією» · game-logic/score · ☘️.
  - `+give-up-reveal` «Здатися — показати розвʼязок» · levels/solvability · ☘️.
  - `+blank-cells` «Порожні клітини в сітці слів» · entities/legality · ☘️.
  - `+weekday-themes` «Тема пазла за днем тижня» · levels/bank · ☘️.
  - `+word-frequency-chart` «Як часто кожне слово знаходили інші гравці» · interface/results · 🌳.
  - `+apostrophe-skip` «Скорочення з цитати проводяться без апострофа» · game-logic/constraints · ☘️.

## Пропозиції до словників
- `+cond:path_adjacent8` — шлях по 8-сусідах без повтору клітини (Boggle, Squaredle, Gridogram).
- `+cond:in_quote` — слово належить схованій цитаті.
- `+ui:quote-dashes` · `+ui:found-words-list` · `+ui:accuracy-meter` · `+ui:word-frequency-bars`.
- `+window:archive-window` — архів минулих щоденних пазлів.
- `+feature:weekday-themes` · `+feature:suggest-content` (гравці пропонують контент для пазлів).
- `+card:hidden-quote`, `+card:gold-blue-words` — див. «Мапа на каталог».

## Джерела
- ⭐ [Gridogram](https://www.gridogram.com/) — сама гра: «Find words: swipe or tap letters», «The hidden quote is the dash lines above», «Aim for gold», Give Up / Reset, Show All Words, Share / Copy, Vault, Blah, Suggest a quote, тема.
- [Blah: Playing](https://www.gridogram.com/blah/playing) — правила, золоті й сині слова, рекорди 574 / 666 і 394 / 394.
- [Blah: Words](https://www.gridogram.com/blah/words) — словник ~182 897 слів, Wordnik Wordlist, правило Wiktionary-міток, апострофи.
- [Blah: Competing](https://www.gridogram.com/blah/competing) — ⏱️ / 🎯 / 🔎, без рейтингу й акаунтів, графік проти всіх.
- [Blah: Creating](https://www.gridogram.com/blah/creating) — розміри, сусідство 3 / 5 / 8, без повтору клітини, порожні клітини, граф літер, перебір, Glasgow Subgraph Solver.
- [Blah: Schedule](https://www.gridogram.com/blah/schedule) — теми днів тижня; [Blah: Quotes](https://www.gridogram.com/blah/quotes) — добір цитат і правопис.
- YouTube: пошук «gridogram cracking the cryptic».

## Непевне
- (?) Чи золоте слово одразу вписується у свої риски цитати, чи лише в список — сторінки кажуть «знайди їх в алфавітному списку» і «цитата — риски вгорі».
- (?) Що саме показує Give Up і чи зараховується спроба в метрики.
- (?) Що відбувається з не-словом (зникає мовчки, трясеться?) і чи впливає воно на точність — точність рахується лише серед знайдених слів.
- (?) Рік запуску: перші бачені дати — серпень 2025; точний старт не бачив.
- (?) Чи показується автор цитати після розвʼязку.

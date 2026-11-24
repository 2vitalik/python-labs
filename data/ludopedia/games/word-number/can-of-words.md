---
title: Can of Words
slug: can-of-words
aka: []
family: word-number
also: []
klass: puzzle
axes:
  field: square
  time: realtime
  opponent: none
  info: full
  random: both
  goal: score
year: 2025
platforms: [web, PC, Mac, Linux, Raspberry Pi, PICO-8]
links:
  - {kind: itch, url: "https://werxzy.itch.io/can-of-words", best: true, note: "опис 10 режимів-«супів», seed-и Random/Daily/Seeded, керування клавіатурою й мишею/тачем; веб-демо з двома режимами грається на сторінці"}
  - {kind: play, url: "https://html-classic.itch.zone/html/14943998/can_of_words_html/index.html", note: "веб-демо (PICO-8): Alphabet Soup і Loop Soup; з коду цього картриджа взяті формули очок, генерація й Soupagon"}
  - {kind: itch, url: "https://werxzy.itch.io/can-of-words/devlog", note: "devlog: v1.1 — превʼю слова вгорі, кнопка Review Grid, фікс повтору daily"}
  - {kind: other, url: "https://gamebrain.co/game/can-of-words", note: "агрегатор: дата релізу 11.09.2025"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Can+of+Words+werxzy+pico-8", note: "пошук; геймплей"}
stage: v1
coverage: 60
mechanics: [word-validation, path-drawing, path-cut, cell-click, keyboard-controls, swipe-gestures, time-out, time-bonus, event-points, score-records, save-progress, completion-detection, daily-puzzle, seed-share, weighted-spawn, spawn-random-cell, level-solver, rule-variants, sound-warnings, popup-text, game-pause, mode-select, main-menu, game-screen, pause-menu, end-screen, +path-trace-word, +found-words-list, +word-length-scoring, +reject-sparse-grid, +typed-path-resolve, +loop-any-order, +consume-and-refill, +rising-letter-tower, +letter-crumble, +review-grid, +packed-trie-dictionary]
proposes: ["+cond:path_adjacent8", "+cond:path_adjacent6", "+cond:not_played", "+cond:length", "+trigger:word_found", "+effect:regenerate_board", "+ui:word-preview", "+ui:found-words-ticker", "+ui:timer-bar", "+window:seed-select", "+window:word-list", "+feature:review-grid", "+feature:daily-once", "+card:typed-path-resolve", "+card:reject-sparse-grid"]
author: opus
date: 2026-11-23
---

# Can of Words — Boggle-«суп» у PICO-8: десять варіацій одного ядра «знайди слово по сусідніх літерах за 2 хвилини»

## Суть
Літери-банки плавають у мисці супу; гравець веде шлях по сусідніх банках (або набирає слово з клавіатури), і кожне валідне слово від 3 літер дає очки. Основний режим — класичний Boggle 4×4 на 2 хвилини; решта девʼять «супів» міняють по одному правилу: форма поля (кільце, гекс, вежа), лінія часу (без таймера, +1 с за слово), стабільність поля (літери підміняються, муха закриває, використані зникають), обмеження на довжину. Гра цікава саме як **збірка варіацій однієї механіки**: усі режими — це ті самі «сутності + правила» з одним перемкнутим прапорцем.

## Поле і час
- **Alphabet Soup** (основний): квадрат 4×4, сусідство — 8 напрямків, таймер 2 хв (у коді 7200 кадрів при 60 fps).
- **Loop Soup**: 7 банок по колу; сусідство «кожна з кожною» — літери беруться в будь-якому порядку; кожна літера — не більше 2 копій; 1 хв.
- **Smol Soup**: менша сітка й менше часу (розміри — (?)).
- **Halfabet Soup**: сітка 4×3 і лише половина абетки.
- **Soupagon**: малий гекс із 7 клітин (центр + 6 сусідів, сусідство 6); лише 3-літерні слова, кожне дає +1 с; без seed-а.
- **Fly Soup**: муха в супі закриває частину літер (механіка — (?)).
- **Crumbly Soup**: літери поступово підміняються іншими.
- **Tower Soup**: поле — вежа літер; кожне слово «піднімає» гравця: нижній ряд зникає.
- **Four Soup**: приймаються лише 4-літерні слова.
- **Zen Soup**: без таймера, раунд закінчує сам гравець.
- Шари: миска (тло) + банки-літери (пружна анімація, сортування за глибиною) + лінія поточного шляху. Камера статична, екран PICO-8 128×128.
- Час — real-time (тік = кадр 60 fps); поле статичне, поки гравець не знайде слово (крім Crumbly/Fly — там поле живе саме (?)).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Банка-літера | tile | літера, позиція в сітці / на колі / в гексі | вибирається в шлях; у Soupagon після слова зникає й заміщується новою |
| Банка з Q | tile | — | генератор гарантує, що поруч є U: одна випадкова сусідня банка стає «u» |
| Центральна клітина гекса | tile | голосна a/e/i/o/u | у Soupagon завжди голосна; крайові — з окремого зваженого набору без j/q/x/z |
| Поточний шлях | mark | послідовність банок | лінія й кружки між банками; повернення на вже взяту банку обрізає хвіст |
| Знайдене слово | mark | рядок, довжина | у списку знайдених; повтор не зараховується |
| Список слів сітки | zone | усі слова, які розвʼязувач знайшов у сітці | основа для «Total Words», дострокового фіналу й екрана Word List |
| Муха (Fly Soup) | neutral | — | закриває літери (як саме рухається — (?)) |
| Нижній ряд вежі (Tower Soup) | tile | ряд | зникає після кожного слова |
| Таймер | resource | кадри | спадає щокадру; при < 10 с — звуковий сигнал |

## Правила (КОЛИ → ЯКЩО → ТО)
- Генерація: КОЛИ `level_start` → ТО `custom: «16 літер: група зі зваженим вибором (l o t n r a i s e — 18/33, b h g m p d u c — 9/33, w k v f y — 4/33, q j x z — 2/33), повтор k-ї копії приймається з імовірністю 1.5/(k+1)»`.
- КОЛИ `level_start` → ЯКЩО `custom: «розвʼязувач знайшов у сітці менше N слів (Alphabet Soup — 60, Loop Soup — 40)»` → ТО `custom: «згенерувати сітку наново»`.
- КОЛИ `level_start` → ЯКЩО `occupied(grid, q)` → ТО `set_value(random_neighbour(q), "u")`.
- КОЛИ `input(press can)` → ТО `custom: «почати слово з цієї літери»`.
- КОЛИ `input(drag over can)` → ЯКЩО `custom: «банка не в шляху й сусідня з останньою (8 напрямків; Loop — будь-яка; гекс — 6)»` → ТО `custom: «літера додається в шлях»`, `sound`.
- КОЛИ `input(drag over can in path)` → ТО `custom: «шлях обрізається до цієї банки»`.
- КОЛИ `input(letter key)` → ЯКЩО `custom: «для набраного рядка є шлях по сусідніх банках без повторів»` → ТО `custom: «серед можливих шляхів обрати той, що найдовше збігається з попереднім»`; інакше `block` (літера не додається).
- КОЛИ `input(Backspace)` → ТО `custom: «прибрати останню літеру зі шляху»`.
- КОЛИ `input(release)` або `input(Enter)` → ЯКЩО `custom: «довжина ≥ 3»` і `in_dictionary(word)` і `custom: «слово ще не знайдене»` → ТО `score((len−1)×50)`, `custom: «слово в список і в біжучий рядок унизу»`, `sound`.
- … ЯКЩО `not in_dictionary(word)` → ТО `sound(відмова)` · ЯКЩО слово вже знайдене → ТО `sound(повтор)` (окремий звук); очки не змінюються.
- КОЛИ `counter(found, ==, total_words)` → ТО `score(+залишок таймера в кадрах)`, `game_over` (у режимах з прапорцем `no_early_exit` — не діє).
- КОЛИ `counter(timer, <, 10 s)` → ТО `sound(попередження)` (раз за раунд).
- КОЛИ `counter(timer, ==, 0)` → ТО `game_over`, `window(end-screen)`.
- КОЛИ `game_over` → ЯКЩО `custom: «рахунок більший за рекорд режиму»` → ТО `custom: «зберегти рекорд, корона на екрані підсумку»`, `sound(фанфари)`; ЯКЩО знайдено ≥ 20 слів → інша мелодія фіналу.
- Soupagon: КОЛИ `custom: «знайдено 3-літерне слово»` → ТО `clear(path)`, `spawn_at(tile, порожні клітини гекса)`, `timer(+1 s)`; ЯКЩО `custom: «на полі < 6 можливих 3-літерних слів»` → ТО `custom: «перекинути нові літери ще раз»`.
- Tower Soup: КОЛИ `custom: «знайдено слово»` → ТО `clear(row_bottom)`, `custom: «вежа сідає, гравець піднімається»` (чи додається ряд згори — (?)).
- Crumbly Soup: КОЛИ `timer(every ?)` → ТО `set_value(random tile, random letter)` (темп — (?)).
- Four Soup: ЯКЩО `custom: «довжина ≠ 4»` → ТО `block` (слово не приймається).
- Daily: КОЛИ `input(start daily)` → ЯКЩО `custom: «daily цього режиму сьогодні вже зіграно»` → ТО `block`.
- Перемога: нема — гра на рахунок. · Поразка: нема, раунд закінчує таймер (Zen — сам гравець). · Рахунок: Σ (довжина − 1) × 50 + бонус кадрів за всі знайдені слова; рекорд і daily-рекорд — окремо для кожного режиму.

## Керування і ввід
- **Миша / тач**: натиснути й тримати першу банку → вести по сусідніх → відпустити = подати слово; влучання — коло радіусом 12 px навколо банки. Повернення на взяту банку обрізає слово.
- **Клавіатура**: друкуєш слово, гра сама шукає шлях у сітці (неможлива літера ігнорується); Enter — подати, Backspace — стерти останню; у меню — стрілки + Enter; клавіша «`» — пауза.
- Власний курсор гри ховається, якщо миша не рухалась 5 кадрів або натиснуто клавішу (щоб не заважав на телефоні й при наборі).
- Геймпада нема свідомо: автор вважає, що він програє клавіатурі й погано робить діагоналі.

## Вікна, меню, HUD
- `main-menu` (`mode-select`): карусель банок-режимів — у кожної назва, 2–4 рядки опису («time 2 minutes, 4x4 grid…»), зліва highscore, справа daily-рахунок з датою; гортання свайпом/стрілками; у демо — «банка» з посиланням на повну версію.
- `custom-window` вибір seed-а: Random · Daily · Seeded (ввід 8 шістнадцяткових цифр, показ «XXXX-XXXX»; у Soupagon — «no custom seed options»).
- `game-screen`: миска з банками; `timer-countdown` смугою вгорі; превʼю поточного слова вгорі (v1.1); біжучий рядок знайдених слів унизу; кнопка паузи в куті.
- `pause-menu`: PAUSED — Resume · Give Up.
- `end-screen`: GAME OVER — Score, Words Found, Total Words (прапорець `hide_total_words` ховає), рядок seed / daily / custom, корона за рекорд; кнопки Word List · Review Grid · Exit.
- `custom-window` Word List: сторінки по 7 рядків, Next/Back; знайдені й пропущені слова різним кольором, порядок — довші спершу, далі за абеткою.
- Review Grid (v1.1): повернути погляд на сітку раунду поверх підсумку.
- Переходи: main-menu → seed-вибір → game-screen ⇄ pause-menu → end-screen → Word List / Review Grid → main-menu.

## Фічі поза полем
- `mode-classic` + 9 варіацій-режимів; `rule-variants` у коді — прапорці режиму: `time`, `seedable`, `allow_dupe`, `known_words_only` (слово перевіряється за списком слів сітки, а не словником), `hide_total_words`, `no_score`, `no_early_exit`, власні функції генерації / оновлення / підрахунку.
- `seed-display` + `seed-input` (8 hex-цифр, «поділись із другом»), `daily-puzzle` з однією спробою на день (сітка дня своя для кожного режиму: seed дати XOR номер режиму).
- `stats`: рекорд і daily-рахунок на режим у збереженні картриджа; онлайн-лідерборда нема.
- `sound-toggle`/музика — (?); пауза; веб-демо обмежене двома режимами.

## Варіації й родичі
- Ядро — [boggle.md](boggle.md) (4×4, 8-сусідство, 3+ літери, таймер); онлайн-синхронний родич — [wordament.md](wordament.md) (коментатори порівнюють саме з ним); статичний щоденний — [squaredle.md](squaredle.md).
- Tower Soup — родич [spelltower.md](spelltower.md) (поле, що зникає під словами); Soupagon з гексом — родич [bookworm.md](bookworm.md) (гекс-колонки, заміщення використаних); Loop Soup — анаграма без сітки, як «колесо» в [wordscapes.md](wordscapes.md) і [typeshift.md](typeshift.md).
- **Осі варіацій:** форма сусідства (8 / 6 / кожен з кожним) · доля використаних літер (лишаються / зникають і заміщуються / зникає ряд) · час (таймер / +1 с за слово / без часу) · стабільність поля (статичне / підміна / блокування мухою) · фільтр довжини (≥3 / рівно 3 / рівно 4) · джерело поля (випадкове / daily / seed).

## Цікавинки для курсу
- Розвʼязувач «усі слова в сітці»: DFS по сусідах із обрізанням за префіксом у trie — 🥉 (класика Boggle, основа «Total Words» і Word List).
- Генерація з відкиданням: зважені групи літер + згасання повторів 1.5/(k+1) + «перегенеруй, поки слів < 60» + фікс Q→U — 🥉: імовірності й критерій якості поля.
- Ввід з клавіатури без шляху: знайти всі шляхи для набраного рядка й обрати найближчий до попереднього — 🥉 (неоднозначність і стабільність виділення).
- Словник у 32 КБ картриджа: індекс префіксів + стиснений trie (регістр літери = кінець слова, цифра = відкат на N рівнів) — 🥈.
- Soupagon: використані клітини зникають, порожні заповнюються, гарантія ≥ 6 можливих слів — 🌳.
- Десять режимів як прапорці одного движка (time, allow_dupe, known_words_only…) — 🌳: архітектурний урок «варіанти правил як дані».
- Seed-и: random / daily з дати / custom 8 hex — ☘️.

## Мапа на каталог
- Є: `word-validation` ↔ словник; `path-drawing` + `path-cut` ↔ drag по банках з обрізанням; `cell-click`, `swipe-gestures`, `keyboard-controls` ↔ три способи вводу; `time-out` ↔ 2 хв; `time-bonus` ↔ кадри за всі слова / +1 с у Soupagon; `event-points` ↔ (len−1)×50; `score-records` + `save-progress` ↔ рекорд на режим; `completion-detection` ↔ знайдено всі слова; `daily-puzzle`, `seed-share`; `weighted-spawn` ↔ групи літер; `spawn-random-cell` ↔ заміщення в Soupagon/Crumbly; `level-solver` ↔ пошук усіх слів сітки; `rule-variants` ↔ 10 режимів-прапорців; `sound-warnings` ↔ останні 10 с; `popup-text`, `game-pause`, вікна.
- **Нема** → пропозиції карток:
  - `+path-trace-word` (вже пропонована Boggle/Squaredle) — слово шляхом по сусідах.
  - `+found-words-list`, `+word-length-scoring` (вже пропоновані) — список знайденого, очки від довжини.
  - `+reject-sparse-grid` «Перегенерувати поле, поки в ньому мало розвʼязків» · levels/generation · 🥉 · слот {min_words}.
  - `+typed-path-resolve` «Набране з клавіатури слово → шлях у сітці» · interface/input · 🥉.
  - `+loop-any-order` «Поле без сусідства: кожна літера сусідить з усіма» · entities/state · ☘️.
  - `+consume-and-refill` «Використані клітини зникають, порожні заповнюються» · entities/spawn · 🌳.
  - `+rising-letter-tower` «Слово знімає нижній ряд вежі» · entities/move · 🌳.
  - `+letter-crumble` «Літери поля підміняються з часом» · entities/state · ☘️.
  - `+review-grid` «Подивитись поле раунду після кінця» · interface/results · ☘️.
  - `+packed-trie-dictionary` «Стиснений словник у малій памʼяті» · code/architecture · 🥈.

## Пропозиції до словників
- `+cond:path_adjacent8` / `+cond:path_adjacent6` — наступна літера шляху — сусід попередньої (квадрат / гекс); уже пропонувались Boggle, Squaredle, Bookworm.
- `+cond:not_played` — слово ще не зараховане в цьому раунді.
- `+cond:length` — довжина слова (≥ 3 / рівно 3 / рівно 4).
- `+trigger:word_found` — подано валідне слово (у правилах вище — через `custom`).
- `+effect:regenerate_board` — перегенерувати поле за критерієм якості.
- `+ui:word-preview` — превʼю слова, що складається; `+ui:found-words-ticker` — біжучий рядок знайдених; `+ui:timer-bar` — час смугою.
- `+window:seed-select` — вибір Random / Daily / Seeded перед раундом; `+window:word-list` — сторінки знайдених і пропущених слів.
- `+feature:review-grid` — переглянути поле після кінця; `+feature:daily-once` — daily з однією спробою.
- `+card:typed-path-resolve`, `+card:reject-sparse-grid` — механіки, яких у каталозі нема.

## Джерела
- ⭐ [itch.io: Can of Words](https://werxzy.itch.io/can-of-words) — опис усіх 10 режимів, правило «≥ 3 літери», seed-и, керування; коментарі автора: зважена генерація з порогом ~60 слів, курсор, відмова від геймпада.
- [Веб-демо (PICO-8)](https://html-classic.itch.zone/html/14943998/can_of_words_html/index.html) — картридж розпаковано (PXA-стиснення коду) для читання правил: таблиця режимів (`time 7200/3600`, прапорці), формула очок `(len−1)×50`, бонус залишку часу, генерація зі зваженими групами й порогом 60/40, Q→U, гекс Soupagon (7 клітин, центр-голосна, поріг 6 слів), ввід з клавіатури і drag, екрани GAME OVER / Word List / Review Grid. Код у репо не копіюється.
- [Devlog: v1.1](https://werxzy.itch.io/can-of-words/devlog) — превʼю слова, кнопка Review Grid, фікс повторного daily.
- [GameBrain](https://gamebrain.co/game/can-of-words) — дата релізу 11.09.2025.
- YouTube: пошук «Can of Words werxzy pico-8».

## Непевне
- (?) Механіка мухи у Fly Soup (рух, скільки літер закриває, чи можна прогнати), темп Crumbly Soup, розміри й час Smol Soup, чи додається новий ряд у Tower Soup — у демо цих режимів нема, опис на itch — одним рядком.
- (?) Код Soupagon є в демо-картриджі (функції гекса й заміщення), але сам режим у демо не виставлено; +1 с за слово — з опису itch, у коді не знайдено.
- (?) Які саме режими вмикають `allow_dupe`, `known_words_only`, `no_score`, `no_early_exit` — прапорці є в коді, привʼязка до режимів повної версії не видна (Zen — імовірно `no_score`/без часу).
- (?) Рік: GameBrain — 11.09.2025, v1.1 — 13.09.2025; коментарі з проханням про превʼю слова старші за v1.1, тож реліз міг бути трохи раніше.
- (?) Чи є в повній версії налаштування звуку/музики — у демо окремого вікна налаштувань не видно.

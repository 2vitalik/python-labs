---
title: Tomb of the Bloodletter
slug: tomb-of-the-bloodletter
aka: [TotB, TOTB]
family: word-number
also: [roguelike]
klass: cursor
axes:
  field: graph
  time: turn
  opponent: ai
  info: partial
  random: runtime
  goal: state
year: 2026
platforms: [PC]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3531630/Tomb_of_the_Bloodletter/", best: true, note: "опис: кожна клавіша несе Magick, позиція в слові важить, слово-маршрут поверху, кімнати, 4 персонажі"}
  - {kind: other, url: "https://aftermath.site/tomb-of-the-bloodletter-impressions-review/", note: "огляд: клавіатура внизу, сила/лікування/фурія/щити, підпал клавіш, чорнило, шпигунські літери, Heretic"}
  - {kind: other, url: "https://3rd-strike.com/tomb-of-the-bloodletter-review", note: "огляд: маршрут — слово з 3 літер, далі +1; літера = кімната; одна Magick спрацьовує кілька разів у слові"}
  - {kind: other, url: "https://vulgarknight.com/?p=7826", note: "огляд: Magicks розкидаються на старті раунду, «hillbillies» = 4 шкоди, без таймера, молитва Prophet"}
  - {kind: other, url: "https://rogueliker.com/tomb-of-the-bloodletter-impressions/", note: "огляд: порядок літер підсилює сусідні в слові, вороги вимикають клавіші, дрібнички"}
  - {kind: other, url: "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1828894815560861", note: "новина: Dockhand — слова ≤ 6 літер"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Tomb+of+the+Bloodletter+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [word-validation, keyboard-controls, cell-click, hp-damage, status-effects, run-relics, inventory-items, in-round-upgrades, character-select, permadeath, sequential-levels, stats-window, achievements-window, settings-window, game-screen, main-menu, +word-as-attack, +letter-bound-powers, +word-position-bonus, +letter-sequence-combo, +burning-key-spread, +disabled-letter, +forced-letter, +word-built-map, +self-damage-fury, +power-reroll-for-hp, +word-length-cap]
proposes: ["+cond:at_word_end", "+cond:vowel_count", "+cond:letter_follows", "+effect:shield_strip", "+effect:weaken", "+effect:reroll", "+role:key", "+ui:onscreen-keyboard", "+ui:letter-usage-graph", "+window:route-word", "+window:magick-pick", "+feature:trials-toggle"]
author: opus
date: 2026-11-23
---

# Tomb of the Bloodletter — клавіатура як поле: на клавішах лежать чари, набране слово запускає їх по черзі

## Суть
Роглайк-дуель у підземеллі, де «поле» — екранна клавіатура з 26 клавіш. На початку раунду випадкові клавіші отримують **Magicks** (удар, лікування, фурія, послаблення ворога, зняття щита, шкода собі), і гравець набирає слово: кожна літера з Magick спрацьовує стільки разів, скільки трапляється в слові, а частина чар залежить від **позиції** (кінець слова) чи **послідовності** літер. Те саме слово-ввід керує мапою: на початку поверху гравець набирає слово-маршрут, літери якого стають кімнатами. Межовий випадок сімʼї: сітки в класичному сенсі нема — поле є граф клавіш у розкладці клавіатури.

## Поле і час
- Поле — екранна клавіатура внизу екрана (26 клавіш-літер; розкладка QWERTY — за назвою в черзі й геймплеєм, (?)); над нею — ворог, HP сторін і набране слово.
- Клавіша — вузол зі станом: Magick (або нема), статус (палає з числом, залита чорнилом, змінена ворогом). Сусідство клавіш, імовірно, важить лише для поширення вогню (?).
- Хід = набрати й подати одне слово; потім діє ворог (?). Таймера на слово нема.
- Забіг: 3 зони; поверх = маршрут з кімнат-літер, бій — проти одного ворога з трьох; останній бій забігу — кімната без нагороди (позначена прапором).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Персонаж | player | HP, фурія, стартова колода Magicks, особливість | Adventurer (старт), Heretic, Scholar, Prophet; далі Hothead, Dockhand та ін. |
| Клавіша-літера | tile | літера, Magick, статус | набирається в слово; несе свою Magick |
| Magick | supply | ефект, умова (позиція, послідовність, голосні), ціна при отриманні | спрацьовує за кожне входження літери; одну можна вжити кілька разів в одному слові |
| Колода Magicks | supply | набір (37 у грі) | росте за забіг, «хочеш чи ні»; на старті раунду розкладається на випадкові клавіші |
| Інструмент (tool) | pickup | шкода / ефект | активна річ; лівий клік скасовує вибір |
| Ворог | enemy | HP, щит, унікальний трюк | б'є, накладає статуси, псує клавіші |
| Палаюча клавіша | hazard | число горіння | вжита — ранить гравця; невжита — вогонь поширюється на інші клавіші |
| Клавіша в чорнилі | static | — | вимкнена, літеру не набрати |
| Шпигунська літера | hazard | — | ворог вставляє; не зіграна вчасно — ранить |
| Кімната маршруту | zone | літера, Magick-нагорода | стат, лікування, нова Magick, зміна перекидань |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `level_start` (бій) → ТО `custom: «Magicks з колоди лягають на випадкові клавіші»`.
- КОЛИ `input(type word, Enter)` → ЯКЩО `in_dictionary(word)` → ТО `custom: «для кожної літери слова з Magick — ефект Magick (за кожне входження)»`; інакше `block`.
- Приклад: Magick «1 шкоди» на L → слово «hillbillies» — `damage(enemy, 4)`.
- ЯКЩО `custom: «літера з Magick стоїть у кінці слова»` → ТО `damage(enemy, більше)`.
- ЯКЩО `custom: «літера йде після потрібної іншої»` → ТО `multiplier(k)` до її ефекту.
- ЯКЩО `custom: «у слові забагато голосних»` (прокляття) → ТО `damage(player, n)`.
- Magick фурії: `damage(player, n)`, `counter(fury, +n)`; КОЛИ `custom: «атака гравця»` → ЯКЩО `counter(fury, >, 0)` → ТО `custom: «атака сильніша»`.
- Інші ефекти Magicks: `heal(player, n)`, `custom: «послабити атаку ворога»`, `custom: «зняти очки щита ворога»`.
- КОЛИ `turn_end(player)` → ТО `custom: «хід ворога»` — `damage(player, n)` і/або статуси клавіш (?).
- Ворог-палій: `set_state(key, burning)`; КОЛИ `input(burning key)` → ТО `damage(player, burn)`; КОЛИ `turn_end(player)` → ЯКЩО `state(key, burning)` і клавішу не вжито → ТО `custom: «вогонь перекидається на інші клавіші»`.
- Ворог-чорнило: `set_state(keys, inked)` → ЯКЩО `state(key, inked)` → ТО `block`.
- Шпигунські літери: КОЛИ `turn_end(player)` → ЯКЩО `custom: «шпигунську літеру не зіграно»` → ТО `damage(player, n)` (строк — (?)).
- Witch's eye / dirty mop: `set_value(key, інша літера)`.
- Маршрут: КОЛИ `level_start` (поверх) → ТО `custom: «набрати слово довжини L (перший поверх 3, далі +1)»` → кожна літера — кімната; КОЛИ `enter(player, room)` → ЯКЩО `custom: «на літері кімнати є Magick»` → ТО `choose(стат | лікування | нова Magick | зміна перекидань)`.
- Heretic: `input(reroll power)` → `custom: «перекинути Magick»`, `damage(player, n)`; перша завдана за хід шкода — `heal(player)`. Prophet: молитва — `custom: «перерозподілити Magicks»` ціною шкоди. Dockhand: ЯКЩО `custom: «довжина > 6»` → ТО `block`.
- КОЛИ `hp_zero(enemy)` → ТО `next_level` (наступна кімната) · КОЛИ `hp_zero(player)` → ТО `lose` (забіг заново, Magicks не зберігаються).
- Перемога: здобути Bloodletter — пройти всі зони · Поразка: HP = 0 · Рахунок: нема (досягнення, історія).

## Керування і ввід
- Фізична клавіатура: друкуєш слово, Enter — подати; екранна клавіатура — клік по клавішах (Steam Deck / тач); лівий клік по набраному слову — стерти літеру; лівий клік по інструменту — скасувати.
- F4 / F11 — повноекранний режим.

## Вікна, меню, HUD
- `main-menu` (кнопка Discord), `character-select`.
- `custom-window` слово-маршрут поверху: ввід слова потрібної довжини, кімнати за літерами.
- `game-screen`: ворог, HP гравця й ворога, щит, фурія (?), набране слово, `onscreen-keyboard` з іконками Magicks і числами горіння; Undercover Cop показує вже вжиті літери.
- `upgrade-window`: вибір Magick (менш бажані дають сильніші бонуси, деякі мають ціну).
- `stats-window` History: графік використання літер за всі забіги, використані / невикористані Magicks.
- `achievements-window` (27+, напр. набрати 5 000 символів), `settings-window` («reduce visual noise»), перемикач Trials після розблокування.

## Фічі поза полем
- `unlockables`: персонажі (Hothead — після перемоги всіма чотирма; Dockhand; ще два — пізніше), Trials — пізні виклики з перемикачем.
- `stats` (історія літер), `achievements`; онбординг: перший забіг — завжди ті самі 2 вороги, легші вороги першого поверху.
- Словник оновлюється патчами («new words added»).

## Варіації й родичі
- «Слово = удар»: [bookworm-adventures.md](bookworm-adventures.md), [pronoun-palace.md](pronoun-palace.md), [paperback-adventures.md](paperback-adventures.md), [wordatro.md](wordatro.md), [word-rpg-battlers.md](word-rpg-battlers.md); тут поле — сама клавіатура, а не дошка плиток.
- **Осі варіацій:** де живуть сили (на плитці дошки / на картці / на клавіші) · як рахується спрацювання (раз на слово / за кожне входження / за позицію чи пару літер) · мапа (граф / слово-маршрут) · ціна сили (мана / шкода собі / голосні).

## Цікавинки для курсу
- Ефект за кожне входження літери + умови позиції й послідовності — 🌳: розбір слова як конвеєр правил.
- Слово-маршрут: довжина L, літера → кімната з нагородою — ☘️.
- Палаючі клавіші: вжити й отримати шкоду або дати вогню поширитись — 🌳.
- Розподіл колоди Magicks по 26 клавішах і перекидання за HP — ☘️.
- Графік частоти літер за всі забіги — ☘️.

## Мапа на каталог
- Є: `word-validation`; `keyboard-controls` + `cell-click` ↔ фізична й екранна клавіатура; `hp-damage`; `status-effects` ↔ горіння, чорнило; `run-relics` ↔ колода Magicks забігу; `inventory-items` ↔ інструменти; `in-round-upgrades` ↔ кімнати; `character-select`; `permadeath`; `sequential-levels` ↔ поверхи й зони; `stats-window`, `achievements-window`, `settings-window`, `game-screen`, `main-menu`.
- **Нема** → пропозиції карток:
  - `+word-as-attack` (уже пропонована) — слово як хід бою.
  - `+letter-bound-powers` «Сили привʼязані до літер клавіатури» · entities/state · 🌳.
  - `+word-position-bonus` «Ефект залежить від позиції літери в слові» · game-logic/score · ☘️.
  - `+letter-sequence-combo` «Пара літер у порядку підсилює ефект» · game-logic/score · 🌳.
  - `+burning-key-spread` «Невжита палаюча клавіша поширює вогонь» · entities/state · 🌳.
  - `+disabled-letter`, `+forced-letter` — ворог вимикає літеру / вимагає зіграти літеру · entities/state · ☘️.
  - `+word-built-map` «Маршрут поверху задається словом» · levels/generation · ☘️.
  - `+self-damage-fury` «Шкода собі накопичує фурію» · entities/combat · ☘️.
  - `+power-reroll-for-hp` «Перекинути сили ціною HP» · game-logic/economy · ☘️.
  - `+word-length-cap` «Максимальна довжина слова персонажа» · game-logic/constraints · ☘️.

## Пропозиції до словників
- `+cond:at_word_end` (уже пропонована Wordament) — літера в кінці слова; `+cond:vowel_count` — кількість голосних; `+cond:letter_follows` — літера йде після заданої.
- `+effect:shield_strip` — зняти щит ворога; `+effect:weaken` — послабити атаку ворога; `+effect:reroll` — перекинути розподіл сил.
- `+role:key` — клавіша як клітина поля зі станом.
- `+ui:onscreen-keyboard` — екранна клавіатура-поле; `+ui:letter-usage-graph`.
- `+window:route-word` — ввід слова-маршруту; `+window:magick-pick` — вибір сили з бонусом/ціною.
- `+feature:trials-toggle` — пізні виклики, що вмикаються вручну.

## Джерела
- ⭐ [Steam: Tomb of the Bloodletter](https://store.steampowered.com/app/3531630/Tomb_of_the_Bloodletter/) — опис Magicks (кінець слова, лікування, шкода за голосні), слово-маршрут, кімнати, колода, 4 персонажі; реліз 05.02.2026, Ethan's Secretions / indie.io.
- [Aftermath: impressions](https://aftermath.site/tomb-of-the-bloodletter-impressions-review/) — клавіатура внизу, ефекти Magicks, фурія, підпал, чорнило, шпигунські літери, Heretic.
- [3rd-Strike: review](https://3rd-strike.com/tomb-of-the-bloodletter-review) — маршрут 3 літери і далі +1, літера = кімната, кратні спрацювання.
- [VulgarKnight](https://vulgarknight.com/?p=7826) — Magicks на старті раунду, «hillbillies» = 4, без таймера, Prophet.
- [Rogueliker: impressions](https://rogueliker.com/tomb-of-the-bloodletter-impressions/) — порядок літер, вимкнені клавіші, дрібнички.
- [Steam News API](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3531630&count=40&maxlength=0) — патчноти (37 Magicks, Hothead, Dockhand ≤ 6, Trials, History, інструменти, burn-числа).
- YouTube: пошук «Tomb of the Bloodletter gameplay».

## Непевне
- (?) Розкладка клавіатури (QWERTY — з черги, джерела кажуть лише «keyboard»); чи важить сусідство клавіш, зокрема для поширення вогню.
- (?) Структура ходу: одне слово за хід і чи показує ворог намір; формула фурії, щита, послаблення.
- (?) Скільки клавіш отримують Magicks на раунд, чи «раунд» = бій, чи перерозподіл буває щоходу.
- (?) Як саме працюють ціни Magicks («penitence», «kinship», «wallop», «restraint») і перекидання (rerolls) у кімнатах.
- (?) `info: partial` поставлено за жанром; що бачить гравець про наступну дію ворога — не підтверджено.

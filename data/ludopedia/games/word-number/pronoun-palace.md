---
title: Pronoun Palace
slug: pronoun-palace
aka: []
family: word-number
also: [roguelike]
klass: cursor
axes:
  field: square
  time: turn
  opponent: ai
  info: partial
  random: runtime
  goal: state
year: 2026
platforms: [PC, Mac, Linux]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/3618850/Pronoun_Palace/", best: true, note: "опис: деревʼяні плитки атакують, пластикові захищають; заклинання; 6+ персонажів, 50+ ворогів, 95+ заклинань, 10+ складностей, daily з лідербордом"}
  - {kind: other, url: "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1817483467041683", note: "дев-розсилка «Spells & Spelling!»: до 4 заклинань, заряд літерою, рядок превʼю, Letter Opener, Shift Cipher"}
  - {kind: other, url: "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1818752592130013", note: "«Wildcards, Numbers, & More!»: Freezer, джокер = найсильніша літера, числа-клавіатура телефона, мерехтливі плитки"}
  - {kind: other, url: "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1823191198607918", note: "«Enemies & Shadows»: горіння → вугілля, yuri/yaoi, Urchin (парирування словом ≥ 6), тіні ворогів 1/3, 9 ворогів на акт"}
  - {kind: other, url: "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1835871199308613", note: "оновлення 1.1: gunk, Mood Screw, Shift — крайня ліва плитка ряду"}
  - {kind: other, url: "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1834602721193090", note: "патч 1.0.8: словник = Scrabble + слова > 15 літер мінус архаїзми; без власних назв"}
  - {kind: other, url: "https://godotengine.org/showcase/pronoun-palace/", note: "релізна презентація гри з трейлером"}
stage: v1
coverage: 50
mechanics: [word-validation, hp-damage, status-effects, telegraphed-intents, gravity-fall, next-queue, drag-drop-piece, cell-click, inventory-items, inventory-limit, run-relics, sequential-levels, character-select, difficulty-levels, difficulty-select, daily-puzzle, seed-share, leaderboard, stats-window, codex-window, achievements-window, save-autosave, permadeath, bomb-fuse, move-timer, game-screen, main-menu, end-screen, settings-window, +word-as-attack, +letter-weight-damage, +attack-defense-tiles, +status-tile, +wildcard-tile, +best-wildcard-solve, +keypad-number-tile, +multi-letter-face, +shimmer-tile, +burning-tile, +adjacency-ban-in-word, +letter-charged-spells, +charge-starvation, +word-parry, +enemy-shadow-variant, +mystery-tile-deduction]
proposes: ["+trigger:word_submitted", "+cond:in_dictionary", "+cond:word_length", "+cond:tile_type", "+effect:defense", "+effect:charge_spell", "+effect:shift_letter", "+effect:reroll_board", "+role:spell", "+ui:enemy-intent", "+ui:spell-charges", "+ui:word-builder", "+ui:preview-row", "+window:spell-select", "+window:act-summary", "+window:phonebook", "+feature:daily-run", "+feature:word-report", "+axis:control=drag-to-builder"]
author: opus
date: 2026-11-23
---

# Pronoun Palace — бій правописом на дошці плиток: дерево б'є, пластик захищає, заклинання переписують літери

## Суть
Роглайк-дуель у дусі Bookworm Adventures: на дошці лежать плитки-літери, гравець складає з них слово, і слово стає ходом — **деревʼяні** плитки в ньому б'ють ворога, **пластикові** дають захист. Між словами гравець активує до чотирьох заклинань, які змінюють плитки (зсунути літеру абеткою, прибрати плитку, зробити джокер), а заряджаються заклинання самими літерами зіграних слів. Кожен ворог приносить свій «трюк» на плитках (горіння, отрута, таємні літери, gunk, кислота, плитки, що не можуть стояти поруч), і бій — це пазл навколо цього трюку. Автори свідомо відмовились від пасивних предметів і розгалуженої мапи: глибина — у виборі слова з дошки, а не в білді.

## Поле і час
- **Дошка** — прямокутна сітка плиток (рядки × стовпці); над нею **рядок превʼю** з чергою літер, які впадуть наступними. Використані/прибрані плитки звільняють місце, решта падає вниз, згори доповнюється з превʼю. Розмір дошки — (?) (у Bookworm Adventures 4×4; заклинання Floppy Disk може дати ширшу дошку).
- **Тримач слова** (word builder): ряд поза дошкою, куди перетягуються плитки; поки слово не подане, плитки можна повертати.
- Хід = подати одне слово (або завершити хід без слова); далі ворог виконує показаний намір. Персонаж Addict має **таймер ходу** в реальному часі; у фіналі з ним «haze»-плитки поширюються кожні 15 с (beige) / 10 с (red).
- Забіг: 3 акти; на акт пул із 9 ворогів + бос; фінальний бос — Nobody (свій варіант для кожного персонажа).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Персонаж | player | HP, 1–4 заклинання, особливість | складає слова; Lexicographer — базовий, Child, Jubilist, Addict (таймер), Fisher (риболовля за літерами); Cryptologist — в оновленні |
| Деревʼяна плитка | tile | літера(и), вартість | у поданому слові дає атаку |
| Пластикова плитка | tile | літера(и), вартість | у поданому слові дає захист |
| Заморожена плитка (frozen) | tile | — | рахується і як атака, і як захист; часто ще й джокер |
| Джокер (wildcard) | tile | — | стає **найсильнішою** літерою, з якою слово валідне; заряджає заклинання цією літерою |
| Цукерковий джокер | tile | — | джокер, що лікує |
| Плитка-число | tile | цифра 2–9 | джокер лише з 3–4 літер своєї клавіші телефона |
| Мерехтлива плитка (shimmering) | tile | дві літери | слово має бути валідним з **кожною** комбінацією граней |
| Біграма / триграма / тетраграма | tile | 2–4 літери на грані | дає кілька літер однією плиткою |
| Таємна плитка (mystery) | tile | прихована літера | літеру вгадують за тим, які спроби слів гра визнає валідними |
| Палаюча плитка | tile | — | невикористана до кінця ходу стає вугіллям |
| Вугілля (coal) | tile | — | мертва плитка, у слова не йде |
| Yuri / yaoi | tile | дерево / пластик | yuri і yaoi не можуть стояти поруч у слові; звичайна плитка — буфер |
| Gunk | tile | — | не падає й не дає доповнити клітини під собою |
| Кислота (acid) | hazard | — | випадає з дошки донизу й ранить гравця |
| Бомба | tile | лічильник | вибухає за таймером (персонаж з бомбами — «жонглювання проти годинника») |
| Вічна / незнищенна плитка | tile | — | не зникає при перекиданні дошки / від ефектів |
| Плитка превʼю | tile | черга | падає на дошку, коли звільняється місце |
| Заклинання | supply | ефект, заряд-літера, кількість зарядів | активна дія над плитками; до 4 одночасно |
| Ворог | enemy | HP, намір на хід, трюк | атакує, накладає статуси, змінює дошку; намір видно заздалегідь |
| Тінь ворога (shadow) | enemy | інша палітра й трюк | з шансом 1/3 замінює звичайного; розблоковується |
| Бос | boss | HP, фази | Brutalist (акт 2) обмежує кількість плиток; Nobody — фінал |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(drag tile → builder)` → ТО `custom: «плитка стає наступною літерою слова»`; повернення плитки — `custom: «прибрати з тримача»`.
- КОЛИ `input(submit)` → ЯКЩО `in_dictionary(word)` → ТО `damage(enemy, атака слова — з вартостей деревʼяних плиток (?))`, `custom: «захист від вартостей пластикових плиток»`, `custom: «кожна зіграна літера +1 заряд заклинанням з цією літерою»`; інакше `block` (кнопка подачі сіра).
- КОЛИ `input(submit)` → ЯКЩО `custom: «у слові є джокери»` → ТО `custom: «розвʼязувач обирає найсильнішу валідну конфігурацію джокерів»`.
- КОЛИ `input(submit)` → ЯКЩО `custom: «yuri і yaoi стоять поруч у слові»` → ТО `block`.
- КОЛИ `input(submit)` → ЯКЩО `custom: «є мерехтливі плитки»` і `custom: «хоч одна комбінація граней — не слово»` → ТО `block`.
- КОЛИ `after(submit)` → ТО `disappear(used tiles)`, `fall(tiles)`, `spawn_at(tiles from preview, порожні клітини)`.
- КОЛИ `turn_end(player)` → ЯКЩО `state(tile, burning)` і `custom: «плитку не використано»` → ТО `transform(tile, coal)`.
- КОЛИ `turn_end(player)` → ТО `custom: «ворог виконує показаний намір»`: `damage(player, n − захист)` / `set_state(tiles, status)` / `custom: «змінити дошку»`.
- КОЛИ `custom: «ворог атакує»` → ЯКЩО `custom: «слово виконало умову парирування (Urchin — довжина ≥ 6)»` → ТО `custom: «атака скасована»`.
- КОЛИ `input(cast spell)` → ЯКЩО `counter(charges, >, 0)` → ТО `counter(charges, −1)` + ефект: Letter Opener — `disappear(tile)` (відкриває доступ до превʼю); Shift Cipher — `set_value(tile, сусідня літера абетки ±1)`; Cigarette — `transform(tile, wildcard)`; Candy Cigarette — `transform(tile, candy wildcard)`.
- КОЛИ `custom: «заклинанню бракує зарядів N ходів, а його літери нема на дошці»` → ТО `custom: «літеру заряду примусово поставлено в превʼю»` (spell starvation).
- КОЛИ `enter(acid, below bottom row)` → ТО `damage(player, n)`.
- КОЛИ `timer(turn)` (Addict) → ЯКЩО `timer(==, 0)` → ТО `end_turn` (слово з тримача не подається).
- КОЛИ `hp_zero(enemy)` → ТО `window(spell-select)`, `next_level` (наступний бій) · КОЛИ `hp_zero(boss Nobody)` → ТО `win`.
- КОЛИ `hp_zero(player)` → ТО `lose`, `window(end-screen)` — забіг закінчено.
- Перемога: перемогти фінального боса · Поразка: HP = 0 (забіг з нуля) · Рахунок: у daily — лідерборд; статистика — ходи, серії перемог.

## Керування і ввід
- Миша: перетягнути плитку з дошки в тримач (повернути — назад з тримача, спосіб (?)); кнопка-штамп Submit (сіра, поки слово не можна подати); клік по заклинанню, потім по плитці-цілі (Shift Cipher — лівий/правий бік плитки = −1/+1 літера).
- «Mouse Only Option», повна підтримка геймпада (DualShock/DualSense), «Playable without Timed Input» (крім таймерних персонажів).
- Тап по ворогах/персонажах — дрібні реакції (не механіка).

## Вікна, меню, HUD
- `main-menu`: забіг · daily (кнопка-диск складності стає календарем) · статистика · Phonebook · налаштування; попередження про моди перед daily.
- `character-select` + `difficulty-select`: стрілки персонажа й «clearance» (beige → … → red → … → hazel; 10+ рівнів).
- `game-screen`: дошка + рядок превʼю, тримач слова, кнопка Submit, 4 слоти заклинань з плитками-зарядами, ворог з `hp-bar` і `enemy-intent` (атака, «Crit Tile Chance», «alter board»…), HP і захист гравця, таймер Addict-а.
- `custom-window` spell select: вибір заклинання після бою (опційно «ribbons» — найвища складність, виграна з цим заклинанням).
- `custom-window` continue screen / act summary (час, ходи за бій і акт); `end-screen` забігу.
- `codex-window` Phonebook: записи ворогів і тіней, відкриваються зустріччю.
- `stats-window` (серії перемог, найменше ходів), `leaderboard` daily (SSN-ефекти забігу — у дужках біля запису), `achievements-window`, `settings-window` (монітор, «Timer» / speedrun-таймер, повтор діалогу Nobody, ribbons).
- Переходи: main-menu → character/difficulty → бій ⇄ spell select → … → act summary → наступний акт → фінал → end-screen.

## Фічі поза полем
- `difficulty-presets` (clearance-рівні: напр. на останньому перекидання дошки не дає пластику), `unlockables` (персонажі, заклинання, тіні ворогів, частина — через досягнення).
- `mode-daily` з `leaderboard-online` (фіксований seed, раз на день; спецвипуски), `seed-input` (seeded-забіги поводяться як «усе розблоковано»).
- `autosave` на континью, підсумку акту й виборі заклинання; захищений формат сейвів.
- `stats`, `codex` (Phonebook), `achievements` (93 у Steam), speedrun-таймер забігу в налаштуваннях, `mod-support` (базовий, Workshop — у планах).
- Словник: Scrabble-словник + доповнення для слів > 15 літер мінус архаїзми; власні назви заборонені; гравці надсилають пропущені слова в тред — патчі додають тисячі слів; лайка позначена окремим списком.
- Bomb 9 — приклад SSN-ефекту у записі лідерборда. Eternal 5 відкликали в патчі 1.2.0 і замінили власникам випадковим статусом.

## Варіації й родичі
- Прямий предок — [bookworm-adventures.md](bookworm-adventures.md) (ворог Bookworm/Milkworm — пародія на нього); заряд заклинань і рядок превʼю — з The Legend of Bumbo.
- Інші «слово = удар»: [word-rpg-battlers.md](word-rpg-battlers.md), [paperback-adventures.md](paperback-adventures.md) (колода літер), [beyond-words.md](beyond-words.md), [wordatro.md](wordatro.md); вагу літер — [scrabble.md](scrabble.md).
- Автори прямо протиставляють гру деккбілдерам: «Boggle — пошук розвʼязку серед багатьох невідомих, деккбілдинг — звуження варіантів».
- **Осі варіацій:** роль плитки (лише атака / атака-або-захист за матеріалом / обидва — frozen) · джокер (порожній / найсильніша літера / обмежений клавішею телефона / мерехтливий з двома гранями) · трюк ворога (блок плиток / статус, що «згорає» / заборона сусідства / прихована літера / фізика дошки) · ресурс заклинань (мана / заряд конкретною літерою) · час ходу (без таймера / таймер персонажа).

## Цікавинки для курсу
- Джокер = найсильніша валідна літера: пошук у словнику найкращої заміни для 1–3 джокерів з відсіканням — 🥈 (автори переписали розвʼязувач з «зависає» до мілісекунд).
- Мерехтливі плитки: слово валідне лише якщо валідні всі 2ⁿ комбінації граней, разом із джокерами — 🥇.
- Заряд заклинань літерами слова + «голодування» заряду (примусова літера в превʼю) — 🌳.
- Дерево/пластик/frozen: одна подача рахує атаку й захист за матеріалом плиток — ☘️.
- Статус-плитки з таймером ходу: горіння → вугілля, gunk блокує доповнення, кислота випадає донизу й ранить — 🥉 (взаємодія статусів з гравітацією дошки).
- Заборона сусідства yuri/yaoi у слові й плитки-числа з клавіатури телефона — 🌳.
- Таємна плитка: вивести літеру з того, які слова гра приймає (не подаючи їх) — 🥉.

## Мапа на каталог
- Є: `word-validation` ↔ словник; `hp-damage` ↔ HP обох сторін; `status-effects` ↔ статуси плиток; `telegraphed-intents` ↔ намір ворога; `gravity-fall` + `next-queue` ↔ падіння й превʼю; `drag-drop-piece` + `cell-click` ↔ ввід; `inventory-items` + `inventory-limit` ↔ до 4 заклинань; `run-relics` ↔ набір заклинань забігу; `sequential-levels` ↔ акти й бої; `character-select`, `difficulty-levels`, `difficulty-select`; `daily-puzzle`, `seed-share`, `leaderboard`; `stats-window`, `codex-window` ↔ Phonebook; `achievements-window`; `save-autosave`; `permadeath` ↔ смерть = новий забіг; `bomb-fuse` ↔ бомби; `move-timer` ↔ таймер Addict-а.
- **Нема** → пропозиції карток:
  - `+word-as-attack`, `+letter-weight-damage`, `+status-tile`, `+wildcard-tile`, `+burning-tile`, `+multi-letter-face` — уже пропоновані корпусом.
  - `+attack-defense-tiles` «Матеріал плитки визначає атаку чи захист» · entities/state · ☘️.
  - `+best-wildcard-solve` «Джокер стає найсильнішою валідною літерою» · game-logic/constraints · 🥈.
  - `+keypad-number-tile` «Плитка-цифра = одна з літер клавіші телефона» · entities/state · 🌳.
  - `+shimmer-tile` «Плитка з двома гранями: валідні всі комбінації» · game-logic/constraints · 🥇.
  - `+adjacency-ban-in-word` «Два типи плиток не можуть стояти поруч у слові» · game-logic/constraints · ☘️.
  - `+letter-charged-spells` «Заклинання заряджаються літерами зіграних слів» · game-logic/economy · 🌳 · слот {charge_letter, max}.
  - `+charge-starvation` «Бракує заряду — потрібна літера примусово в черзі» · entities/spawn · 🌳.
  - `+word-parry` «Слово з умовою скасовує атаку ворога» · entities/combat · ☘️.
  - `+enemy-shadow-variant` «Перефарбований ворог з іншим трюком, шанс 1/3» · entities/spawn · ☘️.
  - `+mystery-tile-deduction` «Прихована літера, яку вгадують перевіркою слів» · entities/state · 🥉.

## Пропозиції до словників
- `+trigger:word_submitted` — подано слово (тут — через `input(submit)`).
- `+cond:in_dictionary` — уже 🔥 у корпусі; `+cond:word_length` — довжина слова (парирування Urchin); `+cond:tile_type` — матеріал / статус плитки.
- `+effect:defense` — захист на хід ворога; `+effect:charge_spell` — +N зарядів заклинанню; `+effect:shift_letter` — зсув літери абеткою ±1; `+effect:reroll_board` — перекинути дошку.
- `+role:spell` — активна здібність поза полем із зарядами (не предмет інвентаря).
- `+ui:enemy-intent`, `+ui:spell-charges` (плитки-заряди на краю заклинання), `+ui:word-builder`, `+ui:preview-row`.
- `+window:spell-select`, `+window:act-summary`, `+window:phonebook` (бестіарій у вигляді телефонної книги).
- `+feature:daily-run`, `+feature:word-report` (гравці подають слова до словника).
- `+axis:control=drag-to-builder` — плитки перетягуються в окремий тримач, а не обводяться шляхом.

## Джерела
- ⭐ [Steam: Pronoun Palace](https://store.steampowered.com/app/3618850/Pronoun_Palace/) — опис: дерево/пластик, Shift-заклинання, цукерки, джокери; персонажі (діркопробивач, кілька слів за раз, риба, бомби на час); статуси ворогів (отрута, триграми, великі літери, таємні літери, yuri/yaoi, «heel» довгим словом); 6+ персонажів, 50+ ворогів, 95+ заклинань, 10+ складностей, daily. Дата 04.06.2026; розробники Cadence Petersen і Hazel Fackler.
- [Spells & Spelling!](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1817483467041683) — до 4 заклинань, Letter Opener, Shift Cipher, рядок превʼю, заряд літерою («rebate» → +2 заряди E), Cigarette / Candy Cigarette.
- [Wildcards, Numbers, & More!](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1818752592130013) — Freezer (frozen = атака й захист, 6 шкоди щоходу), джокер = найсильніша літера, числа, мерехтливі плитки, розвʼязувач.
- [Enemies & Shadows](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1823191198607918) — горіння → вугілля, магніти → yuri/yaoi, Urchin (≥ 6 літер скасовує атаку), Lump (категорія слова подвоює атаку й захист), 9 ворогів на акт, тіні 1/3.
- [Piss & Gunk Update 1.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1835871199308613) — gunk, Mood Screw, Expired Ration, Shift — крайня ліва плитка ряду.
- [Patch 1.0.8](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1834602721193090) — склад словника й правила додавання слів; [Release Retrospective](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1835236783567983) — відмова від пасивних предметів і мапи-графа, плани (боси, Workshop); [Cryptids & Cryptography](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1845383656378174) — Big Sister (тіньові плитки → радіоактивні), Cryptologist (ROT13).
- [Steam News API](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3618850&count=100&maxlength=0) — усі патчноти (acid, haze 15/10 с, spell starvation, clearance-рівні, спідран-таймер).
- [Godot Showcase: Pronoun Palace](https://godotengine.org/showcase/pronoun-palace/) — презентація релізу.

## Непевне
- (?) Розмір дошки й чи потрібне сусідство плиток у слові: джерела описують перетягування в тримач і «кутові плитки» в одному слові (Political Compass) — тобто сусідство, ймовірно, не потрібне, як у Bookworm Adventures, але прямо не сказано.
- (?) Точна формула атаки й захисту (сума вартостей? множник довжини?), таблиця вартостей літер, чи накопичується захист між ходами.
- (?) Хто з персонажів пробиває дірки й подає кілька слів за хід (опис Steam не називає імен); у який момент призначають SSN-статус (наприклад, Bomb 9).
- (?) Чи «reroll board» — загальна дія гравця чи лише ефект заклинань (Eightball); назви й порядок усіх clearance-рівнів.
- (?) Правий клік і гарячі клавіші — не перевірено; кількість вікон налаштувань — з патчнотів, не з гри.

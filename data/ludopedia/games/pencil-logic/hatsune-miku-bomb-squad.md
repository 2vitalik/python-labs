---
title: Hatsune Miku Bomb Squad!
slug: hatsune-miku-bomb-squad
aka: [M.I.K.U. Bomb Squad, Munitions Intervention Knowledge Unit]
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
year: 2024
platforms: [Game Boy Color, web]
links:
  - {kind: itch, url: "https://mksf-birdup.itch.io/hatsune-miku-bomb-squad", best: true, note: "опис, 25 пазлів, керування, 4 GIF геймплею (клавіатура бомби, Bomb Manual 03, вибух), гра в браузері й GBC ROM"}
  - {kind: other, url: "https://mksf-birdup.itch.io/hatsune-miku-bomb-squad/comments", note: "коментарі: автор — механіка з пазла Neopets, оригінал 3×3; підказки дедалі уривчастіші; труднощі на 21–23"}
  - {kind: play, url: "https://html-classic.itch.zone/html/11124571/web/index.html", note: "HTML5-збірка (емулятор binjgb); у ній ROM `rom/game.gbc` — з нього прочитано всі тексти навчання й меню"}
  - {kind: other, url: "https://retroachievements.org/game/30725", note: "сторінка досягнень RetroAchievements (лінк з itch)"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Hatsune+Miku+Bomb+Squad+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 55
mechanics: [keyboard-controls, satisfy-constraints, completion-detection, sequential-levels, restart-level, save-progress, save-single-slot, confirm-dialog, pause-menu, game-screen, tutorial-window, background-music, +cycle-digit-click, +submit-check, +partial-pattern-clue, +floating-clue-fragment, +shape-color-attributes, +each-combo-once, +notes-screen-toggle, +text-clue, +fail-and-retry, +story-dialogue]
proposes: ["+cond:matches_fragment(clue, offset)", "+cond:all_symbols_once", "+effect:cycle_value(cell)", "+window:notes-page", "+window:dialogue-window", "+ui:keypad", "+feature:external-achievements", "+card:notes-screen-toggle", "+card:fail-and-retry"]
author: opus
date: 2026-11-23
---

# Hatsune Miku Bomb Squad! — набери код бомби з символів, звіривши клавіатуру з уривками записника

## Суть
Фан-гра для Game Boy Color (GB Studio): Міку з загону M.I.K.U. вчить знешкоджувати бомби. Кожна бомба — клавіатура з клітин (2×2, 2×3, 3×3), у кожну треба поставити символ-фігуру певного кольору так, щоб код вжив **усі доступні символи без повторів** і збігся з нотатками в записнику (кнопка B). Нотатки дедалі неповніші: уривок коду без місця прив'язки, текстова підказка, кілька часткових уривків, які треба скласти разом. 25 пазлів, без таймера; помилка — вибух і повтор рівня.

## Поле і час
- Поле — клавіатура на корпусі бомби: 2×2 (перші бомби), 2×3 («These codes have six different symbols»), 3×3 у фіналі («Three symbols and three colors»); автор пише, що задум був 3×3, як у пазлі Neopets.
- Клітина: «!» (ще не задано) або символ = форма × колір; на GIF видно зірку й серце в рожевому, жовтому й бузковому кольорах; коментатори згадують і ромби та квадрати (?).
- Окремий екран — сторінка записника «BOMB MANUAL NN»: уривки коду (кілька клітин із символами, частина клітин лише кольорові) або рядки тексту.
- Час статичний: нічого не відбувається без вводу; хід — клік по клітині чи по ножицях.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Клавіатура бомби | zone | 2×2 / 2×3 / 3×3 | розвʼязок = символ у кожній клітині, без повторів |
| Клітина-кнопка | mark | «!» або символ | клік — наступний символ по колу |
| Символ | tile | форма × колір | кожен доступний символ — рівно раз |
| Уривок у записнику | zone | k×m клітин; клітина: повний символ / лише колір (?) | має збігтися з частиною клавіатури при якомусь зсуві |
| Текстова нотатка | static | рядок | словесна умова («права колонка — обидві сині») |
| Ножиці на дроті | switch | — | перерізати = здати код на перевірку |
| Бомба | hazard | — | хибний код → вибух |
| Міку | neutral | портрет | наставниця: навчання й сюжет у діалогах |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(A, cell)` → ТО `set_value(cell, next_symbol)` — «Each click cycles to the next symbol» (`+effect:cycle_value`).
- КОЛИ `input(B)` → ТО `window(notes-page)`; ще раз B — назад до бомби («Once you remember the code, then press B to go back to the bomb»); записник можна відкривати скільки завгодно.
- Код вірний, ЯКЩО `unique(keypad)` і `custom: «ужито всі доступні символи»` — «Defusal codes will use all the available symbols and have no repeats».
- Уривок: ЯКЩО `custom: «уривок збігається з частиною клавіатури при якомусь зсуві»` (`+cond:matches_fragment`); у пізніх рівнях уривки перекриваються («top left corner they overlap», рівень 23).
- Колір: для «лише кольорових» клітин уривка — `same(cell, clue, color)`, форма будь-яка (?).
- Текст: ЯКЩО `custom: «справджується словесна нотатка»` («This one is just text? Well, that should still be enough to get by»).
- КОЛИ `input(A, scissors)` → ЯКЩО `not unique(keypad)` → ТО `message(«This code does not use all available symbols. It can't be correct.»)`; чи це скасовує вибух — (?).
- КОЛИ `input(A, scissors)` → ЯКЩО `custom: «код збігся з розвʼязком»` → ТО `win`, `next_level`.
- КОЛИ `input(A, scissors)` → ЯКЩО `custom: «код хибний»` → ТО `custom: «клітини червоніють, сумні обличчя»`, `message(«Uh oh, that wasn't it... Better take cover!»)`, `custom: «вибух»`, `lose`; далі `choose(«Do you want to try that one again?»)` → `restart`.
- Перемога: правильний код на всіх 25 бомбах → підвищення до Special Agent і концерт. · Поразка: лише в межах рівня, повтор необмежений. · Рахунку й таймера нема.

## Керування і ввід
- D-pad (WASD / стрілки) — курсор-рука по клітинах клавіатури й ножицях.
- A (Z / J) — клік: змінити символ у клітині, перерізати дріт, гортати діалог.
- B (X / K) — записник і назад.
- Start (Enter) — меню; Select (правий Shift) — нічого.
- У браузері — та сама клавіатура; на GBC — кнопки консолі.

## Вікна, меню, HUD
- `main-menu` (титул): нова гра / продовжити (?) → `confirm-dialog` «Starting a new game will overwrite any previous save data. Is this ok?» — «Overwrite data».
- `dialogue-window` (кандидат): портрет Міку й рамка тексту — вступ, навчальні репліки перед бомбами, фінал.
- `game-screen`: бомба з клавіатурою, дріт із ножицями, курсор-рука; HUD нема.
- `custom-window` «BOMB MANUAL NN» (кандидат `notes-page`): уривки й текст підказок, діалог-коментар Міку.
- `pause-menu` (Start): Reset Level · Save and Exit → «Save successful. It is now safe to power off.»
- `end-screen` поразки: червона клавіатура з сумними обличчями, вибух, питання про повтор.
- Переходи: титул → діалог → `game-screen` ⇄ записник (B) → ножиці → наступна бомба / вибух → повтор.

## Фічі поза полем
- `levels-sequential`: 25 бомб із навчальними етапами — 4 символи → 6 символів → неповний код («Use context») → лише текст → три кольори → «notes don't have all the info in one place» → «close to what you'll see in the field» → фінальні 3×3.
- `restart-level` (Reset Level у меню) і повтор після вибуху; `undo` не потрібен — клітину перебирають далі по колу.
- `save-slots`: один слот, Save and Exit; нова гра стирає збереження.
- Музика: чиптюн-кавери шести пісень Міку.
- Досягнення — зовнішні, через RetroAchievements (`+feature:external-achievements`).
- Нема пропуску рівня й підказок (просили в коментарях).

## Варіації й родичі
- Автор: «The core mechanic is actually based on a puzzle from Neopets, but since that is always 3x3» — схоже на Mysterious Negg Cave (?).
- [Chocolate Fix](../board-digital/chocolate-fix.md) — те саме ядро: лоток 3×3, 9 поєднань форма × колір, підказки-уривки, де відомо то форму, то колір.
- [Zebra Puzzle](zebra-puzzle.md) — словесні підказки замість уривків.
- **Осі варіацій**: розмір клавіатури (2×2 → 3×3) · атрибути символу (лише форма / форма × колір) · вид підказки (повний код / уривок без прив'язки / текст / кілька уривків, що перекриваються) · ціна помилки (вибух і повтор / ліміт спроб / без перевірки).

## Цікавинки для курсу
- Клітина, що перебирає символи по колу від кліку — ☘️.
- Перевірка «усі символи рівно раз» — ☘️ (множина = повна).
- Збіг уривка з клавіатурою при будь-якому зсуві, з клітинами-«лише колір» — 🌳.
- Розвʼязувач перебором перестановок (3×3 — 9! ≈ 363 тис.) з фільтром уривків — 🥉.
- Генератор: мінімальний набір уривків, що лишає рівно один розвʼязок — 🥇.
- Сцена з діалогами-навчанням між рівнями (портрет + текст посимвольно) — 🌳.

## Мапа на каталог
- Є: `keyboard-controls` ↔ D-pad і A/B; `satisfy-constraints`, `completion-detection` ↔ перевірка коду; `sequential-levels` ↔ 25 бомб; `restart-level` ↔ Reset Level; `save-progress`, `save-single-slot` ↔ Save and Exit; `confirm-dialog` ↔ перезапис збереження; `pause-menu`, `game-screen`, `tutorial-window` ↔ навчальні бомби; `background-music`.
- Перевикористано: `+cycle-digit-click` (Sudo Sweep), `+submit-check` — ножиці як явна перевірка, `+partial-pattern-clue`, `+floating-clue-fragment`, `+shape-color-attributes`, `+each-combo-once` (Chocolate Fix), `+story-dialogue`.
- **Нема** → пропозиції карток:
  - `+notes-screen-toggle` «Підказки на окремому екрані, перемикання кнопкою» · interface/menus · ☘️.
  - `+fail-and-retry` «Помилка — анімація провалу й повтор того самого рівня» · game-logic/lose · ☘️.
  - `+text-clue` «Словесна підказка замість графічної» · game-logic/constraints · ☘️.

## Пропозиції до словників
- `+cond:matches_fragment(clue, offset)` — уривок збігається з полем при якомусь зсуві (вже пропонувала Chocolate Fix).
- `+cond:all_symbols_once` — кожен символ набору стоїть рівно раз (сильніше за `unique`: ще й повнота).
- `+effect:cycle_value(cell)` — значення клітини переходить на наступне по колу.
- `+window:notes-page` — екран записника з підказками, викликаний кнопкою посеред рівня.
- `+window:dialogue-window` — портрет і рамка діалогу (є в ⏳ windows.md без позначки в каталозі; підтверджую вжиток).
- `+ui:keypad` — клавіатура з клітин-кнопок як поле вводу коду.
- `+feature:external-achievements` — досягнення на сторонньому сервісі (RetroAchievements).
- `+card:notes-screen-toggle`, `+card:fail-and-retry` — див. мапу.

## Джерела
- ⭐ [itch.io: Hatsune Miku Bomb Squad!](https://mksf-birdup.itch.io/hatsune-miku-bomb-squad) — опис («25 challenging puzzles», GBC), керування, теги GB Studio, 4 GIF: клавіатура 2×3 з зірками й серцями трьох кольорів, ножиці, вибух із «Uh oh, that wasn't it...», «BOMB MANUAL 03» з уривками й реплікою «Guess I didn't copy down the whole defusal code».
- [Коментарі](https://mksf-birdup.itch.io/hatsune-miku-bomb-squad/comments) — автор про Neopets і 3×3, «hints will become more disjointed», «right hand column is both Blue»; гравці про ротацію на 23, хибну відмову на 21 і 23, повтор без таймера.
- [HTML5-збірка](https://html-classic.itch.zone/html/11124571/web/index.html) — `rom/game.gbc` (512 КБ); рядки ROM: правила кліку й B, «all the available symbols and have no repeats», етапи навчання, меню Reset Level / Save and Exit, діалог перезапису.
- [RetroAchievements](https://retroachievements.org/game/30725) — лінк з опису гри (сторінку не відкривав).

## Непевне
- (?) Точний набір форм і кольорів: на GIF — зірка й серце × 3 кольори; ромби й квадрати — лише зі слів гравців.
- (?) Що означають бузкові клітини без форми в уривку «BOMB MANUAL 03»: «лише колір» чи «цієї частини коду не записано».
- (?) Чи можна уривок повертати: гравець «пробував ротацію на 23» — схоже, ні.
- (?) Чи повідомлення «does not use all available symbols» блокує вибух, чи йде замість нього.
- (?) Що саме є на титулі (Continue / New Game) і чи пропонується перевірка «Maybe double check you have the right code entered first» перед кожним перерізанням.
- (?) Пазл Neopets, на якому заснована механіка, автор не назвав; Negg Cave — моє припущення.

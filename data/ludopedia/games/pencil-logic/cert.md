---
title: CERT
slug: cert
aka: ["CERT: A Puzzle Adventure"]
family: pencil-logic
also: [thinky]
klass: puzzle
axes:
  field: square
  time: static
  opponent: none
  info: full
  random: none
  goal: constraints
year: 2023
platforms: [paper, PDF, web]
links:
  - {kind: itch, url: "https://tjm35.itch.io/cert", best: true, note: "опис, Ludum Dare 54 Compo, два PDF для друку, гра в браузері (pdf.js з пером), коментарі про гілки й словник"}
  - {kind: play, url: "https://html-classic.itch.zone/html/8807195-832755/index.html", note: "книжка в браузері: pdf.js-переглядач з інструментом пера"}
  - {kind: other, url: "https://html-classic.itch.zone/html/8807195-832755/CERT-FacingPages.pdf", note: "сама книжка v1.01: правила читання, усі пазли, словник A–Z, титри"}
  - {kind: other, url: "https://ldjam.com/events/ludum-dare/54/cert", note: "сторінка гри на Ludum Dare 54 (лінк з itch; не відкривав)"}
  - {kind: other, url: "https://itch.io/games-like/2293160/cert", note: "схожі ігри на itch"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=CERT+tjm+puzzle+book", note: "пошук; проходження"}
stage: v1
coverage: 60
mechanics: [polyomino-placement, satisfy-constraints, word-validation, help-window, game-screen, +polyhex-placement, +fixed-orientation-tiles, +no-touch-8, +distinct-count-clue, +shared-piece-pool, +letters-form-word, +print-version, +branching-campaign, +hub-world, +meta-puzzle, +knowledge-gate, +window-holes-readout, +dictionary-page-router, +free-draw-notes]
proposes: ["+cond:in_dictionary", "+cond:no_adjacent8(hole)", "+effect:goto_page(n)", "+role:clue-number", "+window:dictionary-page", "+feature:print-version", "+card:window-holes-readout", "+card:dictionary-page-router"]
author: opus
date: 2026-11-23
---

# CERT — книжка-пазл: вклади металеві фігури в лоток з літерами, прочитай слово в отворах і знайди в словнику, на яку сторінку йти

## Суть
Паперова книга-гра (Thomas Morley, Ludum Dare 54 Compo, 48 годин). На кожному розвороті — лоток із літерами й кілька «металевих» фігур-поліоміно з круглими отворами. Фігури треба вмалювати в лоток без накладання, повороту й дзеркала; літери, що визирають з отворів, складають слово. Слово шукають у словнику наприкінці книжки: правильна стаття каже «(звідки > куди)» — номер наступної сторінки. З хабу розходяться гілки, а уламки, зібрані на кінцях гілок, ведуть до мета-фіналу (теги itch: metroidbrainia).

## Поле і час
- Лоток — квадратна сітка з літерою в кожній клітині: 3×3, 4×4, 5×5, смуга 2×8; на одній сторінці — гексагональний лоток із поліекс-фігурами (`+polyhex-placement`).
- Покривати весь лоток не обовʼязково: на сторінці 30 у лотку 4×4 = 16 клітин, а фігур на 11 клітин; на сторінці 4 — рівно 9 на 9.
- Числа збоку від рядка чи над стовпцем (у гекс-лотку — біля ліній) — скільки **різних** фігур у цій лінії.
- Шари: друкований лоток з літерами → вмальовані гравцем фігури → отвори, крізь які читаються літери.
- Час статичний; «хід» — намалювати чи стерти фігуру олівцем.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Лоток | zone | форма сітки, літери | поле, куди вкладають фігури |
| Клітина лотка | terrain | літера | її читають, якщо над нею отвір |
| Металева фігура | piece | поліоміно / поліекс, фіксована орієнтація | ставиться без накладання, повороту й дзеркала |
| Отвір-коло | mark | на клітині фігури | відкриває літеру під собою |
| Отвір-гекс | mark | на клітині фігури | як коло, але не торкається іншого гекса чи кола навіть кутом |
| Число лінії | static | n | рівно n різних фігур у рядку / стовпці |
| Запас фігур хабу | supply | ~10 фігур на 3 лотки | кожна фігура — рівно в одному з трьох лотків |
| Словник | static | слово → (звідки > куди) | перевіряє відповідь і веде на сторінку |
| Уламок метала й кристала | pickup | 3 шт. на кінцях гілок | частина «більшого обʼєкта» для мета-пазла (?) |
| Закладка | static | значок на кожному розвороті | роль у мета-шарі — (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(draw, piece)` → ЯКЩО `fits(piece, cells)` and `custom: «та сама орієнтація, що в запасі: без повороту й дзеркала»` and `not occupied(cells, piece)` → ТО `place(player, piece)`.
- Усі фігури сторінки мають стояти в лотку: ЯКЩО `custom: «усі фігури розвороту вкладено»`.
- Отвір-гекс: ЯКЩО `custom: «гекс не сусідить з іншим гексом чи колом, навіть по діагоналі»` (`+cond:no_adjacent8`).
- Число лінії: ЯКЩО `count(distinct_piece_in_line, ==, n)` — «different (not necessarily differently shaped) pieces».
- Хаб: ЯКЩО `custom: «кожна фігура спільного запасу — рівно в одному з трьох лотків»`; відповідь кожного лотка можна вводити одразу.
- КОЛИ `all_constraints_met` → ТО `custom: «прочитати літери в отворах зліва направо, потім згори вниз»` → слово («peon … Please read left-to-right, then top-to-bottom»).
- КОЛИ `input(word)` → ЯКЩО `in_dictionary(word)` and `custom: «у статті стоїть (ця сторінка > N)»` → ТО `custom: «перейти на сторінку N»` (`+effect:goto_page`).
- КОЛИ `input(word)` → ЯКЩО `custom: «статті нема, вона без чисел або з іншою сторінкою»` → ТО `message(жарт-стаття)` — відповідь хибна («kwest … I know you know that's not a real word»; «nope … The order of letters is important»).
- Розгалуження: з хабу різні слова ведуть на різні сторінки (back > 32, right > 18, up? > 24, west > 30); «you can always return to the hub later».
- КОЛИ `picked(player, fragment)` на кінці гілки → ТО `give(player, fragment)`; сюжетні підказки до мета: «Seek the spaces between», «The path is scrambled», «There is Always a Fourth Way».
- Мета: КОЛИ `custom: «уламки зібрано»` → ТО `custom: «назвати пароль дверям астероїда»` (age / gae: 33 > 36) (?).
- Перемога: сторінка 28 (Credits) — через finis (37 > 20) і credit / direct (21 > 28) або коротким шляхом x (15 > 28). · Поразки й рахунку нема.

## Керування і ввід
- Папір: олівець і гумка — вмалювати контур фігури в лоток, стерти, перемалювати («erasing my whole page multiple times»).
- Навігація: гортати на номер сторінки зі словника; повертатися на хаб.
- Браузер: pdf.js-переглядач — перо малює поверх сторінки, позначки можна перетягувати; гортання й масштаб — штатні pdf.js.

## Вікна, меню, HUD
(книжка; «вікна» = типи сторінок)
- `help-window` — «STOP! How To Read This Book»: правило слова й словника з прикладом «rain (6 > 17)».
- `game-screen` — розворот «N |: … :| N+1»: сюжетний текст, рамка-підказка з правилом, лоток, фігури, закладка вгорі праворуч.
- `custom-window` словник (кандидат `dictionary-page`): чотири колонки A–D, E–J, K–P, Q–Z з жартівливими визначеннями.
- `end-screen` — сторінка 20 («Congratulations on passing … Certification Program») і 34 («Perhaps you're done for now?»).
- `about-window` — сторінка 28: Credits, подяки thinky-puzzle-games і Penpa+.
- Переходи: правила → 4 → … → хаб 10 ⇄ гілки 18 / 24 / 30 / 32 → мета 33 → 36 → 20 → 28.

## Фічі поза полем
- `print-version`: два PDF — «Facing Pages» для домашнього друку й «Single Pages» для друкарні (буклет A6, без полів під обріз).
- Онлайн-версія з пером замість олівця (`+free-draw-notes`).
- `branching-campaign` + `hub-world`: хаб із кількох лотків і спільним запасом, гілки, повернення на хаб.
- Мета-шар: уламки й фрази-натяки, другий шлях до кінця, що пропускає пазл-два (коментар 15 > 28).
- Перевірка відповіді — лише словником; підказок і розвʼязків у книжці нема (?).
- itch: «color-blind friendly», «high-contrast».

## Варіації й родичі
- [Abdec](../thinky/abdec.md) — паперова книжка з поліоміно в сітках неправильної форми; там правила виводять, тут їх дають у рамках.
- [Pentominous](pentominous.md), [LITS](lits.md), [Statue Park](statue-park.md) — розміщення поліоміно за обмеженнями на папері.
- Механіка «слово → словник → сторінка» — від книг-ігор із розгалуженням і puzzle hunt-ів, де відповідь — слово (?).
- **Осі варіацій**: покриття лотка (повне / часткове) · орієнтація фігур (фіксована / поворот / дзеркало) · отвори (коло / гекс із забороною дотику) · підказки ліній (нема / кількість різних фігур) · запас (свій на лоток / спільний на кілька лотків) · сітка (квадрат / гекс).

## Цікавинки для курсу
- Вкладання фігур без повороту з перевіркою накладання — ☘️.
- Читання літер під отворами в порядку «рядок за рядком» → слово — ☘️.
- Словник-маршрутизатор: `dict[word] = (from, to)`, жарт-статті для хибних слів — ☘️.
- Обмеження «гекс не торкається гекса чи кола навіть кутом» на квадратній і гекс-сітці — 🌳.
- Розвʼязувач exact-cover-подібним перебором зі спільним запасом на три лотки — 🥈.
- Граф сторінок книжки (хаб, гілки, мета, короткий шлях) як дані + перевірка досяжності кінця — 🌳.

## Мапа на каталог
- Є: `polyomino-placement` ↔ фігури в лотку; `satisfy-constraints` ↔ правила рамок; `word-validation` ↔ словник у кінці книжки; `help-window` ↔ «How To Read This Book»; `game-screen` ↔ розворот.
- Перевикористано: `+polyhex-placement`, `+fixed-orientation-tiles`, `+no-touch-8`, `+distinct-count-clue`, `+shared-piece-pool`, `+letters-form-word`, `+print-version`, `+branching-campaign`, `+hub-world`, `+meta-puzzle`, `+knowledge-gate`, `+free-draw-notes`.
- **Нема** → пропозиції карток:
  - `+window-holes-readout` «Відповідь — літери поля під отворами фігур» · game-logic/constraints · ☘️.
  - `+dictionary-page-router` «Словник: слово → (звідки > куди), хибні слова — жарт-статті» · levels/progression · ☘️.

## Пропозиції до словників
- `+cond:in_dictionary` — слово є в словнику (є в 🔥 conditions.md як «нове», у словник коду не потрапило — підтверджую).
- `+cond:no_adjacent8(hole)` — заборона дотику навіть кутом (варіант `no_adjacent`).
- `+effect:goto_page(n)` — перейти на сторінку / вузол сюжетного графа.
- `+role:clue-number` — число на краю лінії як окрема сутність (зараз `static`).
- `+window:dictionary-page` — сторінка-словник як вікно перевірки відповіді.
- `+feature:print-version` — версія для друку (PDF розворотами / буклетом).
- `+card:window-holes-readout`, `+card:dictionary-page-router` — див. мапу.

## Джерела
- ⭐ [itch.io: CERT](https://tjm35.itch.io/cert) — «explorable puzzle book … classic deduction-based paper puzzles», LD54 Compo (8 місце Innovation), PDF Facing / Single Pages, коментарі про гілки, закладки, сторінку 34 і шлях 15 > 28.
- [PDF книжки v1.01](https://html-classic.itch.zone/html/8807195-832755/CERT-FacingPages.pdf) — текст правил читання, рамки з правилами (фігури без повороту й дзеркала; гекс-отвори; числа ліній; спільний запас хабу), словник A–Z, титри; рендер сторінок 4, 10, 18, 30, 36, 38 — лотки й фігури.
- [Браузерна версія](https://html-classic.itch.zone/html/8807195-832755/index.html) — pdf.js-переглядач, що відкриває той самий PDF.

## Непевне
- (?) Роль закладок на кожному розвороті й «будинків» з коментаря Shymain — мета-механіку до кінця не розібрав.
- (?) Як складаються три уламки й чому пароль саме age / gae; «the spaces between» може означати сторінки між розворотами.
- (?) Чи кожен лоток має єдиний розвʼязок — книжка цього не обіцяє; перевірка лише через словник.
- (?) Що значить клітина «?» у лотку YOUR / PALE / CAR? на хабі.
- (?) Сторінку Ludum Dare не відкривав; місце «8th for Innovation» — з опису itch.

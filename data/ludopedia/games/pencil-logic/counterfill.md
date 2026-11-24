---
title: Counterfill
slug: counterfill
aka: [CounterFill]
family: pencil-logic
also: [thinky]
klass: puzzle
axes:
  field: square
  time: static
  opponent: none
  info: partial
  random: none
  goal: constraints
year: 2025
platforms: [PDF, paper]
links:
  - {kind: itch, url: "https://permatemp.itch.io/counterfill", best: true, note: "безкоштовний PDF (10 сторінок), опис: «PDF puzzle book where I may (or may not) have dropped paint all over it», 20 пазлів, рекомендація — Kami web PDF viewer"}
  - {kind: other, url: "https://itch.io/t/4659443/discussion-spoilers", note: "гілка обговорення зі спойлерами"}
  - {kind: other, url: "https://itch.io/games-like/3345327/counterfill", note: "схожі ігри на itch"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Counterfill+permatemp+puzzle", note: "пошук"}
stage: v1
coverage: 45
mechanics: [path-drawing, move-limit, satisfy-constraints, markup-validity, sequential-levels, visited-trail, +rule-discovery, +obscured-rules, +obscured-grid, +exact-path-length, +checkpoint-cell, +edge-tick-clue, +chapter-concepts, +pdf-puzzle-book, +no-validation]
proposes: ["+cond:path_length", "+card:exact-path-length", "+card:obscured-rules", "+card:obscured-grid", "+card:chapter-concepts", "+feature:pdf-puzzle-book", "+axis:rules=discovered"]
author: opus
date: 2026-11-23
---

# Counterfill — проведи лінію від старту до фінішу рівно за стільки ходів, скільки каже номер пазла, а правила під фарбою віднови сам

## Суть
Паперова книжка-пазл від Permatemp (PDF, Inkscape, лютий 2025): 20 задач на сітках клітин, де треба провести лінію від кожного старту ● до фінішу ○. Половину правил і легенди залито червоною «фарбою»; уцілілі рядки кажуть, що в кожного пазла є лічильник ходів, усі ходи треба використати, а розвʼязок єдиний. Решту — що означають ▲, △ і риски на межах — гравець виводить сам, спираючись на єдиність. Натхнення за словами автора — 12 Word Searches, Bobogram і [Understand](../thinky/understand.md).

## Поле і час
- Квадратні сітки довільної форми (поліоміно з клітин), від 1×2 до приблизно 10×8 клітин (розміри — з вигляду сторінок).
- Символи в клітинах: ● старт, ○ фініш, ▲ чорний трикутник, △ порожній трикутник; короткі риски поперек межі двох клітин.
- Номер пазла в рамці біля сітки = лічильник ходів: «THE MOVE COUNTERS ARE THE NUMBERS 1-50 CONSECUTIVELY. THEY HAVE BEEN GIVEN FOR CONVENIENCE».
- Червоні плями — частина гри: закривають правила, легенду, заголовки й частини сіток (розділ UNCOVERED, сторінка з наліпкою на пазлі 19).
- Статичний пазл; хід = крок лінії в сусідню клітину (висновок із пазлів 1–4, де номер = довжина найкоротшого шляху).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Клітина | zone | частина сітки | лінія входить і виходить |
| Старт ● | static | — | початок лінії («● - START» у легенді) |
| Фініш ○ | static | — | кінець лінії |
| Лінія | mark | довжина в ходах | ланцюг сусідніх клітин від ● до ○ |
| Лічильник ходів | static | n = номер пазла | довжина лінії має дорівнювати n |
| ▲ | static | — | значення в легенді залито; за пазлами 5–6 — клітина, через яку лінія мусить пройти (?) |
| △ | static | — | зʼявляється в розділі ANTIMATTER; значення не названо (?) |
| Риска на межі | static | — | у легенді «– - PA…» (залито); за пазлами 3–4 — межа, яку лінія перетинає (?) |
| Фарба | static | форма плями | ховає текст і клітини; під нею розвʼязок теж єдиний |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(draw, cell)` → ЯКЩО `custom: «клітина сусідня з кінцем лінії»` → ТО `mark(cell, line)`, `counter(moves, +1)` (цифрова версія; на папері — олівцем).
- Обмеження: `path_exists(start, end)` для кожної пари ● → ○ («DRAW A LINE FROM EVERY START TO END»).
- Обмеження: `counter(moves, ==, n)` — n = номер пазла; «YOU MUST USE ALL OF THE MOVES», тобто не менше й не більше (`custom: «точна довжина шляху»`).
- Обмеження: `custom: «розвʼязок єдиний»` — це й інструмент: де правило невідоме, вибирають тлумачення, за якого розвʼязок один.
- Обмеження (?): `custom: «лінія проходить через кожну ▲»` — узгоджується з пазлами 5–6, де лише такий шлях має потрібну довжину.
- Обмеження (?): `custom: «риска на межі — місце, де лінія перетинає межу»` — у пазлі 4 риски позначають один із багатьох найкоротших шляхів.
- Розділ STALLING (13): старт і фініш поруч, а ходів 13 — `custom: «лінія мусить блукати»`.
- Розділ ANTIMATTER (14–16): `custom: «порожній трикутник △ — протилежність ▲»` (?).
- Розділ UNCOVERED (17): `custom: «частину сітки закрито фарбою — форму поля відновлюють»`.
- Розділ UNENDING (18): багато фінішів ○ і трикутників у великій сітці; як читати кілька фінішів — (?).
- КОЛИ `all_constraints_met` → ТО `win` — перевіряє сам гравець; гра не валідує.
- Перемога: усі 20 пазлів. · Поразки нема. · Рахунку нема (у фіналі жартівливе «Current Brain Accumulation = 3»).

## Керування і ввід
- Папір: друк або PDF-переглядач з малюванням; автор радить Kami web PDF viewer.
- Розвʼязувати по порядку, але можна пропускати.
- (цифрова версія) Drag по сусідніх клітинах — лінія; лічильник ходів поруч із номером.

## Вікна, меню, HUD
- Сторінки книжки: обкладинка (сама — сітка з літерами COUNTERFILL, ● і △) → RULES (правила й легенда під фарбою) → CONCEPTS (1–7) → APPLICATIONS (8–12) → STALLING (13) → ANTIMATTER (14–16) → UNCOVERED (17) → UNENDING (18) → сторінка з жовтою наліпкою «COUNTERFILL» і рукописною нумерацією 1–18 поверх пазла 19 → FIN (подяка й натхнення).
- (цифрова версія) `help-window` — сторінка RULES; `puzzle-select` — розділи-сторінки; `game-screen` — сітка з номером-лічильником.

## Фічі поза полем
- Нема перевірки, підказок, undo: PDF-книжка (`+pdf-puzzle-book`).
- Прогресія — розділи-концепти: кожна сторінка вводить один символ чи ідею й закріплює її.
- Тег itch «discovery»: правила — частина розвʼязку.

## Варіації й родичі
- [Understand](../thinky/understand.md) — правила символів відкриваються з відгуку гри; тут відгуку нема, лише єдиність.
- [Hidato](hidato.md), [Zahlenlabyrinth](zahlenlabyrinth.md) — шлях заданої довжини через усі клітини; [Signpost](signpost.md) — шлях з порядком.
- [Domino Lockpicking Company](domino-lockpicking-company.md), [Loopmaker](loopmaker.md), [Stencil Revamped](stencil-revamped.md) — інші PDF/картинки з правилами, що відновлює гравець.
- **Осі варіацій**: як сховано правила (немає / фарба поверх тексту / лише символи без легенди) · хто перевіряє (гра / сам гравець) · довжина шляху (вільна / ≤ n / рівно n) · символи-маршрут (обовʼязкові клітини, заборонені, межі).

## Цікавинки для курсу
- Шлях рівно з n кроків між двома клітинами з обовʼязковими клітинами — пошук з поверненням і відсіканням за відстанню — 🥉.
- Розвʼязувач, що перевіряє єдиність і показує, яке тлумачення символу дає один розвʼязок, — 🥈.
- Генератор пазлів «рівно n ходів» з унікальним розвʼязком — 🥇.
- «Фарба» поверх сітки: маска клітин, невідома частина поля, розвʼязок з невідомою формою — 🥈.
- Лічильник ходів у HUD і перевірка точної довжини — ☘️.

## Мапа на каталог
- Є: `path-drawing` ↔ лінія по сусідніх клітинах; `move-limit` ↔ лічильник ходів (тут — рівно n, не «до нуля»); `visited-trail` ↔ лінія як слід; `satisfy-constraints`, `markup-validity`; `sequential-levels` ↔ розділи по порядку.
- **Нема** → пропозиції карток:
  - `+exact-path-length` «Шлях рівно з n кроків» · game-logic/constraints · 🌳.
  - `+obscured-rules` «Частину правил і легенди сховано, їх відновлюють» · game-logic/constraints · ☘️.
  - `+obscured-grid` «Частину поля закрито — форма невідома» · game-logic/constraints · 🥉.
  - `+chapter-concepts` «Кожен розділ вводить один символ» · levels/progression · ☘️.
  - `+checkpoint-cell`, `+edge-tick-clue`, `+rule-discovery`, `+pdf-puzzle-book`, `+no-validation` — повтори з корпусу.

## Пропозиції до словників
- `+cond:path_length(a, op, n)` — довжина шляху порівняно з n (Counterfill, Hidato, Zahlenlabyrinth).
- `+card:exact-path-length`, `+card:obscured-rules`, `+card:obscured-grid`, `+card:chapter-concepts` — див. мапу.
- `+feature:pdf-puzzle-book` — гра як PDF-книжка без перевірки.
- `+axis:rules=discovered` — правила гравець відновлює сам (повтор Understand, Islands of Insight).

## Джерела
- ⭐ [itch.io: Counterfill](https://permatemp.itch.io/counterfill) — опис, 20 пазлів, єдиний розвʼязок, натхнення, тег discovery; сам PDF (`CounterFill.pdf`, 10 сторінок, Inkscape, створено 21.02.2025) завантажено й переглянуто посторінково: правила, легенда, усі розділи.
- [Discussion (Spoilers)](https://itch.io/t/4659443/discussion-spoilers) — гілка обговорення (не читав).
- YouTube: [пошук](https://www.youtube.com/results?search_query=Counterfill+permatemp+puzzle).

## Непевне
- (?) Значення ▲, △ і рисок на межах — легенду залито, а в PDF під фарбою тексту теж нема; тлумачення вище — висновок з перших пазлів.
- (?) Чи може лінія заходити в клітину двічі.
- (?) Правило каже «лічильники 1-50», а пазлів 20 (номери 1–19 на сторінках, двадцятий — імовірно, обкладинка); розбіжність може бути частиною загадки.
- (?) Як працюють кілька фінішів у UNENDING і наліпка з цифрами 1–18 над пазлом 19.
- (?) Розміри сіток — з вигляду сторінок, не з тексту.

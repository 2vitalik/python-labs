---
title: Stencil Revamped
slug: stencil-revamped
aka: [Stencil]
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
year: 2025
platforms: [PC (архів файлів: PDF, PNG, JPEG, MOV, TXT)]
links:
  - {kind: itch, url: "https://hutt3.itch.io/stencil-revamped", best: true, note: "безкоштовний архів 34 МБ; опис: переосмислення пустельної зони з абстрактними логічними пазлами, порядок розвʼязку, підказки; коментар про другий розвʼязок у 5.3"}
  - {kind: other, url: "https://hutthutthuttspuzzledump.blogspot.com/2025/06/the-making-of-stencil-revamped.html", note: "«The Making of Stencil Revamped» (9.06.2025): оригінал на Scratch, папки з паролями, ввід звужено до зафарбованих клітин, розділи й метапазли"}
  - {kind: other, url: "https://itch.io/games-like/3519694/stencil-revamped", note: "схожі ігри на itch"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Stencil+Revamped+hutt3+puzzle", note: "пошук"}
stage: v1
coverage: 35
mechanics: [cell-click, satisfy-constraints, markup-validity, sequential-levels, help-window, +rule-discovery, +symbol-language-rules, +rules-panel, +multi-grid-set, +cell-coloring, +obscured-rules, +folder-dialogue-tree, +folder-hint-system, +meta-puzzle, +no-validation, +story-text-files, +cylinder-grid]
proposes: ["+cond:rule_strip", "+card:symbol-language-rules", "+card:multi-grid-set", "+card:folder-dialogue-tree", "+card:folder-hint-system", "+feature:hint-tree", "+axis:rules=discovered", "+axis:field=tube (5. Forest)"]
author: opus
date: 2026-11-23
---

# Stencil Revamped — розшифруй мову символів у смужці правил і зафарбуй клітини так, щоб кожна зафарбована клітина набору її виконувала

## Суть
Архів-пазл від hutt3 (2025): папка `Explore` з шістьма зонами-теками, де лежать фото, малюнки й відео сіток із правилами, записаними символами, і текстові «зустрічі» з персонажами-авторами пазлів. Гравець лише зафарбовує клітини, а головна загадка — що означають символи: «A project in which understanding the ruleset is a puzzle in of itself». Ключ — посібник «A Complete Guide to the Symbols in Stencil Revamped», але його залито синім чорнилом з протеклих ручок. Підказки — окрема тека-«аванпост», де відповідь обирають, відкриваючи вкладені папки з реплік.

## Поле і час
- Пазл = «набір»: угорі смужка правила з клітин-символів, нижче кілька сіток різного розміру (у 2.1 — чотири, у 4.1 — три), часом звʼязаних ланцюжками (зона Cells).
- Ввід — лише зафарбовані клітини (автор: «narrow down the input method to only shaded squares»); частину клітин зафарбовано заздалегідь (?).
- Кожна зона — свій носій і стиль: олівець на папері в клітинку (Cells), цифрові малюнки в болоті (Marsh), фото й відео (Forest), PDF і зображення кабінетів (Headquarters).
- Forest: сітки намальовано довкола предметів — «both loop six cells»: смужка правила 2 клітини заввишки, пазл 7, по колу 6 клітин (поле-циліндр).
- Статичний пазл; часу нема. Офіційно пазлів 180 — «nice round number in our digit system» (у шістковій це 500); 29 — у посібнику.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Клітина сітки | mark | порожня / зафарбована | гравець зафарбовує |
| Смужка правила | static | ряд символів | читається зліва направо; «The rule applies to every shaded square in the set» |
| Символи: крапки (цифри), X, ∞, ромби, «квадрат з лініями», ліво/право, «балки», коробка | static | сенс — відкрити | слова мови правил; посібник: «Dots and the X», «Squares with Lines Sticking Out», «Matryoshka Diamonds», «Left, Right», «Beams», «That Infinity Thing» |
| Набір сіток | zone | кілька сіток | правило діє на всі сітки набору |
| Ланцюжок між сітками | static | — | у Cells — «chains to enforce the rules on others» (?) |
| Посібник | static | 10 сторінок PDF, практичні вправи | вчить символів через арифметику; більшість залито чорнилом |
| Персонаж | neutral | псевдонім (Ed Idgitle, Andrew Ropins, Celia Bailey…) | автор зони; репліки — натяки на правила |
| Аванпост | static | дерево тек | вибір теки = репліка; текстовий файл = відповідь-підказка |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(click, cell)` → ТО `paint(cell, shaded)` (цифрова версія; в оригіналі — у будь-якому редакторі чи на папері).
- Обмеження: `custom: «смужка правила справджується для кожної зафарбованої клітини набору»`.
- Обмеження: `custom: «розвʼязок єдиний»` — позначка в посібнику: «There's always only one solution to every puzzle»; знайдені другі розвʼязки автор прибирав оновленнями.
- Практика 6 посібника: `custom: «постав рівно n зафарбованих клітин так, щоб виконалось правило ■∞•■»` — у звичайних пазлах квоти нема («typically there's no quota»).
- Посібник: `custom: «крапки — цифри; числа записуються не в десятковій системі»` — практика «визнач, якими символами записати 17, 64, 1078».
- Посібник: `custom: «“квадрат з лініями” стоїть між двома числами»` — вправа «Determine what symbol should go between each pair» (порівняння, ?).
- Посібник: `custom: «ромб у ромбі — вкладене значення»`, `custom: «X — подібне до крапок»` (?).
- Headquarters: `custom: «пазли-мешапи й метапазли з кількох зон»`; символ «коробка» — «too new for the guide», стосується горизонтальних і вертикальних «балок» разом.
- КОЛИ `input(open, folder)` (аванпост) → ТО `message(hint)` — відповідь персонажа.
- КОЛИ `all_constraints_met` → ТО `win` — гра не перевіряє.
- Перемога: розвʼязати набори всіх зон і метапазли. · Поразки нема. · Рахунку нема.

## Керування і ввід
- Відкриваєш файли в теках ОС; зафарбовуєш у будь-якому редакторі чи на роздруку (серед «Digital Mediums» у credits — «your operating system»).
- Аванпост: навігація теками — «I want a hint about / a type of symbol Ed would call / the X.txt»; можна чемно відмовитись («I don't need a hint at the moment / Thank you for the offer.txt»).
- Рекомендований порядок — за номерами зон, але можна будь-який.

## Вікна, меню, HUD
- (цифрова версія) `custom-window` «файловий провідник»: `Explore` → 1. Schoolhouse (guide.pdf) → 2. Cells (2.1–2.6) → 3. [Area Under Construction] (3.1–3.6) → 4. Marsh (4.1–4.6) → 5. Forest (5.1–5.6, із них два відео) → 6. Headquarters (Office A–F, Office D — підтека).
- `help-window` — посібник символів із чекліст-сторінкою практичних вправ.
- `+window:hint-tree` — аванпост; глибше в дереві — приховані X. Storeroom і Mechanical Room.
- Текстові «encounter»-файли кожної зони — `dialogue-window`.
- `credits.txt`, `changelog.txt` — версії й подяки тим, хто знайшов другі розвʼязки.

## Фічі поза полем
- Підказки — `+folder-hint-system`: питання як шлях до файла; є й підказки до прихованих символів.
- Історія: персонажі-автори з псевдонімами, кожен веде свою зону й стиль; натяки в іменах (анаграми).
- Оновлення прибирали другі розвʼязки (2.5, 2.6, 5.3); автор планує нові пазли через перебірний розвʼязувач у Snap.
- Без перевірки й збереження: архів файлів.

## Варіації й родичі
- Оригінал Stencil (Scratch, серпень 2023): прогрес за паролями до тек, близько 14 ідей, половина — про зафарбовування.
- [Understand](../thinky/understand.md), [Islands of Insight](../thinky/islands-of-insight.md) — сітки з правилами, які відкриває гравець; [The Artisan of Glimmith](the-artisan-of-glimmith.md) — картки правил на сітці.
- [Counterfill](counterfill.md), [The Domino Lockpicking Company](domino-lockpicking-company.md), [loopmaker](loopmaker.md) — правила сховано чи пошкоджено.
- [Nurikabe](nurikabe.md), [Heyawake](heyawake.md) — класичне зафарбовування з явними правилами.
- **Осі варіацій**: як дано правила (текстом / символами з посібником / символами без посібника) · носій (папір / цифрове / фото / відео на циліндрі) · одна сітка чи набір під одним правилом · підказки (нема / дерево тек / персонажі).

## Цікавинки для курсу
- Мова правил: парсер смужки символів зліва направо в предикат над зафарбованою клітиною — 🥈.
- Перевірка набору сіток одним правилом і пошук другого розвʼязку перебором — 🥉.
- Дерево підказок як файлова система: генерувати теки й файли з YAML-діалогу — 🌳.
- Поле-циліндр: сусідство з обгортанням по одній осі — ☘️.
- Генератор пазлів, де правило — формула з DSL, а розвʼязок єдиний, — 👑.

## Мапа на каталог
- Є: `cell-click` ↔ зафарбувати клітину; `satisfy-constraints`, `markup-validity`; `sequential-levels` ↔ зони по номерах; `help-window` ↔ посібник.
- **Нема** → пропозиції карток:
  - `+symbol-language-rules` «Правила записано символьною мовою, яку треба вивчити» · game-logic/constraints · 🥈.
  - `+multi-grid-set` «Одне правило на кілька сіток набору» · game-logic/constraints · 🌳.
  - `+folder-dialogue-tree` «Діалог як дерево тек і файлів» · support/docs · 🌳.
  - `+folder-hint-system` «Підказки — вибір шляху в теках» · support/docs · ☘️.
  - `+rules-panel`, `+cell-coloring`, `+obscured-rules`, `+meta-puzzle`, `+no-validation`, `+rule-discovery`, `+story-text-files`, `+cylinder-grid` — повтори й дрібні.

## Пропозиції до словників
- `+cond:rule_strip(cell)` — смужка символів-правила справджується для клітини.
- `+card:symbol-language-rules`, `+card:multi-grid-set`, `+card:folder-dialogue-tree`, `+card:folder-hint-system` — див. мапу.
- `+feature:hint-tree` — підказки обирають шляхом у дереві реплік.
- `+axis:rules=discovered` · `+axis:field=tube` для зони Forest (лишено `square`, бо решта зон пласкі).

## Джерела
- ⭐ [itch.io: Stencil Revamped](https://hutt3.itch.io/stencil-revamped) — опис і коментарі; архів (`stencil revamped.zip`, 140 файлів) завантажено: прочитано credits, changelog, encounter-файли, частину аванпоста; переглянуто guide.pdf і пазли 2.1, 4.1.
- [The Making of Stencil Revamped](https://hutthutthuttspuzzledump.blogspot.com/2025/06/the-making-of-stencil-revamped.html) — історія, ввід зафарбовуванням, зони, метапазли, натхнення (Case, Rise, rule induction PDF, канал #paper-has-puzzle сервера Baba Is You).
- YouTube: [пошук](https://www.youtube.com/results?search_query=Stencil+Revamped+hutt3+puzzle).

## Непевне
- (?) Сенс символів — навмисно не розшифровував; описи — назви з посібника й підказок.
- (?) Чи зафарбовані на картинках клітини — дані підказки, а гравець додає решту (так у практиці 6 посібника), чи частина сіток — розвʼязані приклади.
- (?) Роль ланцюжків між сітками в Cells.
- (?) Цифри в шістковій системі — висновок з «180 … nice round number in our digit system».

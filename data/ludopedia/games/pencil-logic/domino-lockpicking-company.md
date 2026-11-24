---
title: The Domino Lockpicking Company
slug: domino-lockpicking-company
aka: [Domino Lockpicking Company]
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
platforms: [PDF, paper]
links:
  - {kind: itch, url: "https://garth-sidious.itch.io/domino-lockpicking-company", best: true, note: "безкоштовні PDF: книжка v1.2 (11 сторінок) і розвʼязок іспиту; опис, коментарі автора про кілька розвʼязків і «вгадування»"}
  - {kind: other, url: "https://itch.io/games-like/3515514/domino-lockpicking-company", note: "схожі ігри на itch"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Domino+Lockpicking+Company+puzzle", note: "пошук"}
stage: v1
coverage: 40
mechanics: [satisfy-constraints, markup-validity, line-sum-clue, sequential-levels, +rule-discovery, +negative-examples, +straight-line-cover, +cell-hit-count, +eliminator-pick-number, +add-token, +unknown-cell-values, +guessing-marker, +chapter-concepts, +pdf-puzzle-book, +no-validation, +final-exam-puzzle]
proposes: ["+cond:hit_count", "+effect:eliminate_value", "+card:negative-examples", "+card:straight-line-cover", "+card:cell-hit-count", "+card:guessing-marker", "+card:final-exam-puzzle", "+feature:pdf-puzzle-book", "+axis:rules=discovered"]
author: opus
date: 2026-11-23
---

# The Domino Lockpicking Company — прокресли прямі лінії через «доміно-замки» так, щоб кожна клітина отримала стільки ліній, скільки в ній очок

## Суть
Паперова книжка-співбесіда від Garth (garth-sidious, PDF, липень 2025): щоб отримати роботу в компанії зломщиків доміно-замків, треба пройти всі замки книжки й скласти іспит на останній сторінці. Замок — фігура з клітин-половинок доміно з очками; над ним — риски (скільки ліній провести) і спецсимволи. Правил словами майже нема: гравець виводить їх із прикладів, зокрема з замків, позначених Ø «unopenable», — контрприкладів, яких відкрити не можна. Натхнення — 12 Word Searches; 30–60 хвилин.

## Поле і час
- Замок — поліоміно з квадратних клітин; у клітині 1–6 очок (як на доміно) або `?`.
- Над замком: риски `|` (кількість ліній), Ø (замок не відкривається), ● (елімінатор), ∇ (острів), ⊕ (розвʼязок є, але потребує вгадування).
- З розділу UNKNOWNS — числа збоку рядків і над стовпцями.
- 10 розділів-сторінок: INTRO, LINES, DUALITY, NUMBERS, ELIMINATION, COMBINATION, ISLANDS, MULTIPLICITY, UNKNOWNS, CLARIFICATION і EXAM; на сторінці 6–12 замків.
- Статичний пазл; хід = провести лінію олівцем.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Клітина з очками | tile | 1–6 очок | вимагає стільки ліній, скільки очок (?) |
| Клітина `?` | tile | невідоме число | значення виводять із сум рядка й стовпця |
| Лінія | mark | пряма | проходить крізь клітини рядка чи стовпця |
| Риски `|` | static | n | провести рівно n ліній |
| Ø | static | — | «This symbol means the lock is unopenable» — приклад, який не розвʼязується |
| Елімінатор ● | static | кількість ● | «To use an eliminator you must pick a number» |
| Острів ∇ | static | кількість ∇ | «Islands hold the power of addition»; у розвʼязку іспиту ∇ вписано в клітину |
| ⊕ | static | — | «a solution exists but requires guessing» |
| Число збоку | static | n | обмеження на рядок / стовпець (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(draw, line)` → ТО `mark(cells, line)` (папір; цифрова версія — drag по рядку чи стовпцю).
- Обмеження: `counter(lines, ==, n)` — n = кількість рисок над замком (приклад: «||» — дві лінії, вертикальна й горизонтальна).
- Обмеження (з прикладів): `custom: «лінія пряма — по рядку або стовпцю»`.
- Обмеження (з прикладів DUALITY / NUMBERS, ?): `custom: «через кожну клітину проходить стільки ліній, скільки в ній очок»`.
- Обмеження (з Ø-прикладів, ?): `custom: «лінія перетинає щонайменше дві клітини»` — одноклітинні замки з `|` позначено Ø.
- КОЛИ `input(pick, number)` → ЯКЩО `count(eliminator, >=, 1)` → ТО `choose(number)`, `custom: «клітини з цим числом вибувають з вимог»` (?); у розвʼязку іспиту біля ● обведено «2».
- Кілька ● — кілька чисел; Ø-приклад «●●●● на трьох різних клітинах» підказує, що числа різні й мають бути на полі (?).
- КОЛИ `input(place, island)` → ТО `custom: «острів у клітині додає до неї»` (?) — «power of addition».
- Обмеження UNKNOWNS: `sum(row|col, n)` — число збоку — сума очок рядка чи стовпця (?).
- Ø: `custom: «замок неможливо відкрити»` — контрприклад, що звужує тлумачення правил.
- ⊕: `custom: «розвʼязок є, але без вгадування не знайти»`; «all locks without these symbols can be picked without guessing».
- КОЛИ `all_constraints_met` (іспит) → ТО `win` — «show the interviewer»; перевірка — окремий PDF з розвʼязком іспиту.
- Перемога: розвʼязаний іспит. · Поразки нема. · Рахунку нема.

## Керування і ввід
- Олівець і папір або друк; на складних замках автор радить ручку й папір.
- Розвʼязувати по порядку, але можна пропускати; для проходження потрібен лише правильний іспит.

## Вікна, меню, HUD
- Сторінка 1: «JOB INTERVIEW FOR THE DOMINO LOCKPICKING COMPANY», зміст і приклад-замок з розвʼязком.
- Сторінки розділів: замки в рамках, сині картки з поясненням символу чи цитатою-жартом («John Lockpick, Inventor of Lockpicking»).
- Сторінка 10: межові замки — «●∇», «||∇∇» і порожній — «null case, already solved» (відповідь автора в коментарях).
- EXAM: замок `|||∇●` 4×4 з `?` і сумами 9 / 10 / 5.
- (цифрова версія) `puzzle-select` — розділи; `help-window` — сині картки символів; `game-screen` — замок з рисками й лічильником ліній.

## Фічі поза полем
- PDF без перевірки (`+pdf-puzzle-book`); окремий PDF з розвʼязком іспиту.
- Розділи-концепти: кожен вводить символ чи ідею (`+chapter-concepts`).
- Автор визнає кілька розвʼязків у частині замків (не плутати з вгадуванням) і планує цифрову версію з жорсткішими правилами.

## Варіації й родичі
- [Kakuro](kakuro.md), [Survo Puzzle](survo-puzzle.md) — суми в рядках і стовпцях; [Hashiwokakero](hashiwokakero.md) — число = кількість мостів, тут — кількість ліній крізь клітину.
- [Dominosa](dominosa.md) — доміно-сітка, але інша задача (розбиття на доміно).
- [Counterfill](counterfill.md), [Loopmaker](loopmaker.md), [Stencil Revamped](stencil-revamped.md) — правила відкриває гравець; [Zendo](../hidden-deduction/zendo.md) — індукція правила з прикладів і контрприкладів.
- **Осі варіацій**: як дано правила (словами / прикладами / прикладами й контрприкладами Ø) · чи гарантовано єдиний розвʼязок · модифікатори (елімінатор, острів, невідомі) · перевірка (сам / PDF-відповідь).

## Цікавинки для курсу
- Перевірка «кількість ліній крізь клітину = очки» для прямих ліній на поліоміно — 🌳.
- Розвʼязувач перебором ліній з модифікаторами ● і ∇ і з невідомими `?` під суми рядків — 🥈.
- Класифікатор замків «відкривається / Ø / ⊕» — пошук усіх розвʼязків і перевірка, чи вистачає дедукції без вгадування, — 🥇.
- Індукція правил: які тлумачення символів сумісні з усіма прикладами й контрприкладами книжки — 👑.

## Мапа на каталог
- Є: `satisfy-constraints`, `markup-validity`; `line-sum-clue` ↔ суми рядків і стовпців у UNKNOWNS; `sequential-levels` ↔ розділи по порядку.
- **Нема** → пропозиції карток:
  - `+negative-examples` «Пазли-контрприклади Ø, що не розвʼязуються» · game-logic/constraints · ☘️.
  - `+straight-line-cover` «Покрити клітини прямими лініями» · game-logic/constraints · 🌳.
  - `+cell-hit-count` «Скільки ліній проходить крізь клітину = її число» · game-logic/constraints · 🌳.
  - `+guessing-marker` «Позначка: розвʼязок потребує вгадування» · levels/solvability · 🥇.
  - `+final-exam-puzzle` «Фінальний пазл-іспит з усіма символами» · levels/progression · ☘️.
  - `+eliminator-pick-number`, `+add-token`, `+unknown-cell-values`, `+rule-discovery`, `+chapter-concepts`, `+pdf-puzzle-book`, `+no-validation` — повтори й дрібні.

## Пропозиції до словників
- `+cond:hit_count(cell, op, n)` — кількість ліній крізь клітину порівняно з n.
- `+effect:eliminate_value(n)` — усі клітини зі значенням n вибувають з перевірки.
- `+card:negative-examples`, `+card:straight-line-cover`, `+card:cell-hit-count`, `+card:guessing-marker`, `+card:final-exam-puzzle` — див. мапу.
- `+feature:pdf-puzzle-book` · `+axis:rules=discovered`.

## Джерела
- ⭐ [itch.io: The Domino Lockpicking Company](https://garth-sidious.itch.io/domino-lockpicking-company) — опис, коментарі (null case, кілька розвʼязків ≠ вгадування, виправлення іспиту); PDF v1.2 (11 сторінок, 14.07.2025) і розвʼязок іспиту завантажено й переглянуто посторінково.
- YouTube: [пошук](https://www.youtube.com/results?search_query=Domino+Lockpicking+Company+puzzle).

## Непевне
- (?) Точний сенс елімінатора ●, острова ∇ і чисел збоку — книжка навмисно не каже; формулювання вище — висновок із прикладів і розвʼязку іспиту, власного повного розвʼязку не робив.
- (?) Чи може лінія виходити за межі замка (у розвʼязку іспиту лінії продовжено за рамку).
- (?) Кількість замків — близько 60 за підрахунком сторінок.

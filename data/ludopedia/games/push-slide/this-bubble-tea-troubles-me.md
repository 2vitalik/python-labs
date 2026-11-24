---
title: This Bubble Tea Troubles Me
slug: this-bubble-tea-troubles-me
aka: [Bubble Tea]
family: push-slide
also: [thinky]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: collect
year: 2025
platforms: [web, mobile]
links:
  - {kind: itch, url: "https://scottg.itch.io/bubble-tea", best: true, note: "грати в браузері (і з телефона); керування, підказка про «найвужче розташування льоду», коментарі гравців"}
  - {kind: play, url: "https://html-classic.itch.zone/html/15700114/index.html", note: "PuzzleScript-експорт: повний код правил і рівня в sourceCode"}
  - {kind: other, url: "https://confoundingcalendar.itch.io/", note: "Confounding Calendar 2025 — адвент-календар однорівневих пазлів"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=This+Bubble+Tea+Troubles+Me+puzzlescript", note: "пошук; геймплей"}
stage: v1
coverage: 80
mechanics: [move-4dir, keyboard-controls, swipe-gestures, push-object, multi-cell-size, gravity-fall, collect-all, undo-unlimited, restart-level, sound-effects, background-music, +push-chain, +buoyant-rise, +liquid-level, +straw-extend-retract, +rigid-avatar-column, +sink-when-unsupported, +single-level-puzzle]
proposes: ["+effect:float", "+effect:retract", "+effect:extend", "+cond:supported", "+card:buoyant-rise", "+card:liquid-level", "+card:straw-extend-retract"]
author: opus
date: 2026-11-23
---

# This Bubble Tea Troubles Me — соломинка в склянці: висунь, засунь, посунь убік, щоб розштовхати лід, який спливає, і висмоктати всі кульки тапіоки

## Суть
Однорівневий PuzzleScript-пазл scottg для Confounding Calendar 2025. Гравець — **соломинка**, що звисає з краю склянки: її можна висувати глибше, втягувати й рухати вбік, штовхаючи кубики льоду. Лід — три «плюси» з пʼяти клітин, які **спливають** у чаї до поверхні або до соломинки, а кульки тапіоки лежать на дні й падають під вагою. Кожна висмоктана кулька знижує рівень чаю на рядок — і лід над поверхнею осідає. Мета — висмоктати всі кульки; ключ, за підказкою автора, — найвужча вежа з льоду.

## Поле і час
- Один рівень 9×15: склянка зі стінами, зверху три рядки повітря, нижче — чай, на дні — 7 кульок тапіоки (5 у нижньому ряду, по одній у кутах вище).
- Шари (collision layers): фон · чай · поверхня чаю · соломинка (кінчик / тіло) · стіни, соломинка, тапіока, лід · службові маркери (рух, спливання, «не тоне», перемога).
- Хід = одна дія соломинки; далі ланцюг `again`-кроків: кульки падають, лід спливає, кулька летить соломинкою вгору (realtime 0.2 с).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Соломинка | player | стовпчик від верхньої стіни до кінчика | вниз — висувається на 1, вгору — втягується на 1, убік — зсувається цілою |
| Кінчик соломинки | player | нижня клітина | торкнувся кульки згори — висмоктує її |
| Стіна склянки | static | — | непрохідна |
| Чай | terrain | рівень (верхній рядок) | лід у ньому спливає; рядок зникає з кожною кулькою |
| Тапіока (boba) | object | — | падає, доки під нею порожньо; штовхається |
| Кулька в соломинці | projectile | — | летить угору тілом соломинки й зникає біля стіни |
| Лід 1 / 2 / 3 | object | «плюс» із 5 клітин, свій колір | рухається цілим; спливає в чаї; над чаєм без опори — тоне |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(down)` → ЯКЩО `free(cell_below_tip)` → ТО `move(straw, down)`, `custom: «тіло добудовується до верхньої стіни»` (соломинка висувається).
- КОЛИ `input(up)` → ТО `custom: «верхній сегмент біля стіни зникає»` — соломинка втягується на 1.
- КОЛИ `input(left | right)` → ЯКЩО `custom: «кожен сегмент соломинки може зсунутись»` → ТО `move(straw, dir)` цілою; інакше `block` (звук «не можна»).
- КОЛИ `contact(straw, boba | ice)` → ЯКЩО `free(cells_ahead)` → ТО `push` ланцюгом; лід зсувається всіма 5 клітинами разом; інакше `block`.
- КОЛИ `input(down)` → ЯКЩО `occupied(cell_below_tip, boba)` → ТО `transform(boba, boba_in_straw)`, `sound(slurp)`, `custom: «верхній рядок чаю зникає»`.
- КОЛИ `tick` → ТО `move(boba_in_straw, up)`; КОЛИ `contact(boba_in_straw, wall)` → ТО `disappear_a`.
- КОЛИ `after(move)` → ЯКЩО `free(cell_below_boba)` → ТО `fall(boba)`.
- КОЛИ `after(move)` → ЯКЩО `cell(ice, tea)` і `custom: «над льодом ще чай, а не соломинка чи плавучий лід»` → ТО `custom: «лід спливає на 1, жорстко всіма клітинами»`; лід під плавучим льодом теж вважається плавучим.
- КОЛИ `after(move)` → ЯКЩО `custom: «клітина льоду над рівнем чаю»` і `not supported(ice)` (не стоїть на дні чи на тапіоці) → ТО `move(ice, down)` — тоне на 1, з повтором.
- КОЛИ `all_gone(boba)` → ТО `custom: «допити решту чаю»`, мелодія з 9 нот, `message(«You win! Thanks for playing!»)`, `win`.
- Перемога: висмоктано всі кульки. · Поразки нема (глухий кут — undo / рестарт). · Рахунку нема.

## Керування і ввід
- Стрілки або свайп — дія соломинки; свайп з утриманням — повтор (інтервал 0,14 с).
- Z або U — undo; R — рестарт; Space / Enter — старт; X або тап — далі в повідомленні.

## Вікна, меню, HUD
- `splash-screen`: назва гри шрифтом Upheaval, «Space or Return — Start Game».
- `game-screen`: склянка, без HUD.
- `custom-window` — повідомлення PuzzleScript «You win! Thanks for playing!».
- Переходи: титул → склянка → (усі кульки) повідомлення.

## Фічі поза полем
- `undo` без ліміту (стандарт PuzzleScript), рестарт.
- Музика (mp3) і звуки: висмоктування, «не можна», ноти мелодії перемоги.
- Мобільне керування свайпами; підказка на сторінці гри під спойлером.
- У коді закоментовано ще два рівні — розминку й бонусний.

## Варіації й родичі
- Родичі: `push-slide/sokoban` (штовхання), `dig-gravity/boulder-dash` (падіння під вагою), `thinky/snakebird` (тіло-стовпчик, що штовхає), `push-slide/a-slugs-dream`.
- Осі варіацій:
  - **аватар**: точка / стовпчик від краю, що висувається й втягується (соломинка);
  - **гравітація**: униз для всього / за типом — тапіока тоне, лід спливає (`gravity: per-type`);
  - **рівень рідини**: сталий / знижується з кожною зібраною кулькою, змінюючи, що плаває.

## Цікавинки для курсу
- Соломинка-стовпчик: висунути / втягнути / зсунути цілим, жорстко — 🌳.
- Гравітація за типом: кульки падають, лід спливає до поверхні або до перешкоди зверху — 🥉.
- Рівень рідини, що знижується, і лід, який тоне, коли втратив воду під собою — 🥉.
- Жорсткі «плюси» з 5 клітин, що штовхають один одного ланцюгом — 🌳.
- PuzzleScript-прийом «спершу поширити рух, потім поширити перешкоди назад, тоді рухати лише можливе» — 🥉.
- Розвʼязувач одного рівня (BFS по станах соломинки, льоду, кульок і рівня чаю) — 🥈.

## Мапа на каталог
- Є: `move-4dir`, `keyboard-controls`, `swipe-gestures`; `push-object` + `multi-cell-size` ↔ лід-плюси; `gravity-fall` ↔ тапіока; `collect-all` ↔ усі кульки; `undo-unlimited`, `restart-level`; `sound-effects`, `background-music`.
- **Нема** → пропозиції карток:
  - `+push-chain`, `+buoyant-rise`, `+liquid-level` — уже пропоновані.
  - `+straw-extend-retract` «Аватар-стовпчик від краю: висунути, втягнути, зсунути» · entities/move · 🌳.
  - `+rigid-avatar-column` «Аватар з кількох клітин рухається лише цілим» · entities/move · ☘️.
  - `+sink-when-unsupported` «Над рідиною без опори — тоне» · entities/move · 🌳.
  - `+single-level-puzzle` — уся гра — один рівень.

## Пропозиції до словників
- `+effect:float` — обʼєкт спливає в рідині на 1 (лід).
- `+effect:retract` / `+effect:extend` — втягнути / висунути тіло аватара (соломинка).
- `+cond:supported` — обʼєкт має опору знизу (дно, тапіока); уже кандидат з корпусу.
- `+card:buoyant-rise`, `+card:liquid-level`, `+card:straw-extend-retract` — див. «Мапа на каталог».

## Джерела
- ⭐ [itch.io: This Bubble Tea Troubles Me](https://scottg.itch.io/bubble-tea) — опис («one-level puzzle», Confounding Calendar), керування, підказка, коментарі (тапіоку можна котити дном — ключ).
- [PuzzleScript-експорт](https://html-classic.itch.zone/html/15700114/index.html) — повний код: обʼєкти, шари, правила (соломинка, висмоктування, падіння, спливання, «NoSink»), рівень 9×15, дві закоментовані версії рівня.
- [Confounding Calendar](https://confoundingcalendar.itch.io/) — джем-календар.
- YouTube: пошук «This Bubble Tea Troubles Me puzzlescript».

## Непевне
- (?) Точна дата публікації — грудень 2025 за джемом і віком коментарів.
- (?) Автор у коді лишив нотатки «можуть бути дивні взаємодії, коли тапіока лежить на льоду» — поведінка в таких станах може відрізнятися від описаної.

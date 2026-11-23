---
title: Tapa Sink
slug: tapa-sink
aka: []
family: pencil-logic
also: []
klass: puzzle
axes:
  field: square
  time: realtime
  opponent: none
  info: partial
  random: none
  goal: constraints
year: 2024
platforms: [web]
links:
  - {kind: itch, url: "https://bonpsi.itch.io/tapa-sink", best: true, note: "сторінка гри: опис (частково зачорнений █), повне керування, грати в браузері (Unity WebGL)"}
  - {kind: other, url: "https://itch.io/jam/thinky-puzzle-game-jam-4/rate/2807387", note: "заявка на Thinky Puzzle Game Jam 4"}
  - {kind: other, url: "https://bonpsi.itch.io/tapa-sink/devlog", note: "devlog 5–6 липня 2024: лічильники Flow / Egress / Det. Res., «0»-підказки, «неможливі позиції»"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=tapa+sink+bonpsi", note: "пошук"}
stage: v1
coverage: 35
mechanics: [infinite-field, player-camera, field-scaling, cell-click, keyboard-controls, dot-mark, markup-validity, +cell-shade-toggle, +no-2x2-check, +ring-run-clue, +light-radius, +zoom-limited-pan, +indirect-feedback-meter]
proposes: ["+ui:feedback-meter", "+feature:redacted-lore", "+card:zoom-limited-pan", "+card:indirect-feedback-meter"]
author: opus
date: 2026-11-23
---

# Tapa Sink — розвʼязуй Tapa на сітці без краю, яку видно лише у світлі прожектора субмарини

## Суть
Джемова гра (Thinky Puzzle Game Jam 4, липень 2024): гравець «занурюється» субмариною над величезною Tapa-сіткою і ставить позначки filled / empty за правилами Tapa (`tapa`). Сітку видно лише в променях Ultralight; субмарина — це камера: її рухають, піднімають і опускають. Опис навмисно зачорнений (█), мета не названа прямо; зворотний звʼязок — не «правильно/неправильно», а лорні лічильники Flow, Egress і Det. Res. Для корпусу цікаве поєднання: пазл-розмітка + нескінченне поле + обмежена видимість + керована камера.

## Поле і час
- Квадратна Tapa-сітка; краю не знайдено («It has been suggested the grid is infinite»); чи вона справді нескінченна й чи генерується на льоту — (?).
- Камера = субмарина: панорамування й «глибина» — відстань до дошки, тобто масштаб огляду (?): E підводить ближче («DO NOT make contact with the board»), Q віддаляє («DO NOT loiter beyond the limit border»).
- Мала глибина (далеко від дошки) уповільнює рух — «щоб не охопити всю сітку».
- Видимість: сітку видно лише під Ultralight; «світло ховає стільки ж, скільки відкриває».
- Час: камера й лічильники живуть у реальному часі; клітинки змінюються лише від позначок гравця.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Субмарина | player | позиція, глибина | рух камери; не можна торкатись дошки й «перетягувати» субмарину |
| Ultralight | switch | увімк / вимк | лише в його світлі видно сітку |
| Клітинка | mark | unknown / filled / empty | ЛКМ — filled, ПКМ — empty; сітка дозволяє будь-яку позначку |
| Tapa-підказка | static | числа серій у кільці з 8 сусідів | як у `tapa` |
| Підказка «0» | static | — | не впливає на лічильник Det. Res. (devlog) |
| Межа глибини | static | верх — дошка, низ — «limit border» | за неї не можна/не варто виходити (?) |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(left_click | hold, cell)` → ТО `mark(cell, filled)`.
- КОЛИ `input(right_click | hold, cell)` → ТО `mark(cell, empty)`.
- КОЛИ `pattern(block2x2)` із filled → ЯКЩО `not no_2x2(filled)` → ТО `custom: «Egress failure»` — наслідок зачорнений (?) (Tapa-заборона 2×2).
- КОЛИ `input(W/A/S/D | left+right drag | Ctrl+mouse)` → ТО `camera(pan)`; ЯКЩО `custom: «мала глибина»` → ТО `speed(sub, −)`.
- КОЛИ `input(E | scroll_up)` → ТО `camera(zoom_in)` (глибина +).
- КОЛИ `input(Q | scroll_down)` → ТО `camera(zoom_out)` (глибина −).
- КОЛИ `input(L)` → ТО `custom: «перемкнути Ultralight»`, `reveal(cells_in_light)`; вимкнено → `hide(grid)`.
- КОЛИ `custom: «підказку виконано»` → ЯКЩО `custom: «підказка не 0»` → ТО `counter(det_res, +)` (?) — виведено з devlog «'0' Tapas no longer effect Det. Res. meter».
- Правильні розвʼязки ведуть у «high Flow state»; великий Flow → Ingress → «Ingress message will speak to you» (?).
- Перемога: не названа; гравці згадують «% tracker» (коментар) (?).
- Як перевіряються підказки й звʼязність стіни на сітці без краю — невідомо (?).

## Керування і ввід
- ЛКМ (або утримання) — filled; ПКМ (або утримання) — empty.
- Рух субмарини: W/A/S/D · ЛКМ+ПКМ разом · Ctrl + рух миші.
- Глибина: E / колесо вгору — глибше; Q / колесо вниз — мілкіше.
- L — Ultralight.

## Вікна, меню, HUD
- `game-screen`: вигляд із субмарини на освітлену ділянку сітки; HUD — лічильники Flow, Egress, Det. Res. (`+ui:feedback-meter`); «% tracker» (?).
- Меню, пауза, екран кінця — не описані (?).
- Переходи — (?).

## Фічі поза полем
- Лорна подача: опис, назви devlog-ів і частина тексту зачорнені, патчноути написано як звіти дослідників (`+feature:redacted-lore`).
- Undo, рестарт, збереження — не згадані (?).

## Варіації й родичі
- `tapa` — базові правила (серії в кільці, звʼязна стіна, без 2×2).
- `hidden-deduction/minesweeper-infinite` — інший пазл на нескінченному полі.
- **Осі варіацій**: поле (скінченне / нескінченне) · видимість (усе / вікно камери / лише світло) · зворотний звʼязок (кнопка Check / підсвітка помилок / лорні лічильники) · чи сказано мету.

## Цікавинки для курсу
- Нескінченна сітка як словник `(x, y) → клітинка` з лінивою генерацією — 🥉 (картка `infinite-field`).
- Камера з панорамуванням і зумом; швидкість панорамування залежить від масштабу — 📎.
- Маска видимості «лише у світлі»: рендер лише клітинок у радіусі — 📎.
- Локальна перевірка Tapa-підказок у видимому вікні й лічильник виконаних — 📎.
- Звʼязність стіни на нескінченній сітці: що взагалі перевіряти — 🥇 (потребує власного рішення, не лише BFS).

## Мапа на каталог
- Є: `infinite-field` ↔ сітка без краю; `player-camera` ↔ субмарина-вʼюпорт; `field-scaling` ↔ глибина як масштаб; `cell-click`, `keyboard-controls`, `dot-mark` ↔ empty; `markup-validity` ↔ Egress failure на 2×2.
- Перевикористано: `+cell-shade-toggle`, `+no-2x2-check`, `+ring-run-clue` (Tapa), `+light-radius`.
- **Нема** → пропозиції карток:
  - `+zoom-limited-pan` «Швидкість панорамування залежить від масштабу» · interface/render · 📎.
  - `+indirect-feedback-meter` «Лічильник-метафора замість прямої перевірки розвʼязку» · interface/hud · 📎.

## Пропозиції до словників
- `+ui:feedback-meter` — шкала прогресу/стану, що непрямо показує якість розвʼязку.
- `+feature:redacted-lore` — опис і патчноути як частина вигадки, з навмисно прихованим текстом.
- `+card:zoom-limited-pan`, `+card:indirect-feedback-meter` — див. мапу.

## Джерела
- ⭐ [itch.io: Tapa Sink](https://bonpsi.itch.io/tapa-sink) — опис (частково █), керування з поясненнями, «grid is infinite», Ultralight, 2×2 → Egress, Thinky-Games-Jam-4, грати в браузері.
- [Заявка на Thinky Puzzle Game Jam 4](https://itch.io/jam/thinky-puzzle-game-jam-4/rate/2807387) — «Once submerged, solve the █████ Tapa grid», коментар про «% tracker».
- [Devlog](https://bonpsi.itch.io/tapa-sink/devlog) — п'ять записів 5–6 липня 2024: Det. Res. увімкнено, «0»-підказки не впливають на Det. Res., Flow meter, Egress meter, «ілюзія неможливих Tapa-позицій».
- YouTube: [пошук «tapa sink bonpsi»](https://www.youtube.com/results?search_query=tapa+sink+bonpsi).

## Непевне
- (?) Мета, умова завершення й що саме рахують Flow, Egress, Det. Res. — опис зачорнений; тлумачення лічильників — моє.
- (?) Чи сітка справді нескінченна й процедурна (`random` поставлено `none` умовно).
- (?) «Глибина» як масштаб огляду — тлумачення фраз «не торкатись дошки» й «на малій глибині рух уповільнено».
- (?) Наслідки Egress failure, торкання дошки й виходу за «limit border».
- (?) Гру не запускав: усе — зі сторінки, devlog і коментарів.

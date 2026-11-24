---
title: Inner Tao
slug: inner-tao
aka: []
family: thinky
also: [push-slide]
klass: avatar
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2021
platforms: [PC (Windows)]
links:
  - {kind: steam, url: "https://store.steampowered.com/app/1115870/Inner_Tao/", best: true, note: "трейлер і 6 скриншотів (рівні «Two ways», «Know the white», «Stand firm», «Uprooted», «Never full», хаб із номерами); вихід 12.04.2021, досягнення, Steam Cloud, геймпад"}
  - {kind: itch, url: "https://le-slo.itch.io/inner-tao", note: "Lucas Le Slo і Sergi Sabater; GameMaker, клавіатура/геймпад, EN/ES, сесія ≈ пів години; коментар про файл рівня EditorText4.txt"}
  - {kind: other, url: "https://thinkygames.com/games/inner-tao", note: "Thinky Games: правила (дві кулі, зони інь/ян, мітки, перефарбування кулі зоною) — знайдено пошуком, у фетчі 403"}
  - {kind: other, url: "https://www.bontegames.com/2021/04/inner-tao-download-paid.html", note: "Bart Bonte: «pushing black and white items into place and switching between black and white worlds»"}
  - {kind: other, url: "https://gamebrain.co/game/inner-tao", note: "відгуки: «Sokoban-like with a simple, novel mechanic», персонажі привʼязані до кольору, ящики міняють колір"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Inner+Tao+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 35
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, all-on-targets, cell-transform, party-switch, world-map, sequential-levels, save-progress, background-music, +zone-bound-avatar, +zone-recolor-on-push, +dual-zone-board]
proposes: ["+card:zone-bound-avatar", "+card:zone-recolor-on-push", "+card:dual-zone-board"]
author: opus
date: 2026-11-23
---

# Inner Tao — Sokoban на дошці інь-ян: дві кулі ходять лише протилежним кольором, а куля-вантаж перефарбовується, перетинаючи межу

## Суть
Кожен рівень — дошка, поділена на чорні (інь) і білі (ян) зони з плавними межами, на підлозі — мітки. Гравець веде дві кулі: чорний «Місяць» і біле «Сонце»; кожна може ходити лише зоною протилежного кольору. Кулі-вантажі завжди контрастні до зони, де лежать: у чорній — білі, а виштовхнуті в білу — стають чорними й переходять «у відання» іншої кулі. Рівень пройдено, коли на кожній мітці стоїть вантаж. Медитативна подача (назви рівнів — алюзії на Дао де цзін, музика), але складність висока.

## Поле і час
- Квадратна сітка всередині фігурної дошки з заокругленими краями; клітина має колір зони (чорний/білий). У рівні «Never full» видно отвір у дошці (?).
- Покроково: хід = крок однієї кулі; без часу й випадковості.
- Окремі рівні — кожен на одному екрані; хаб — така сама дошка з номерами рівнів (скриншот з числами 7–11) (?).

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Чорний Місяць (інь) | player | колір: чорний | ходить лише білою зоною; штовхає вантажі (?) |
| Біле Сонце (ян) | player | колір: білий | ходить лише чорною зоною; штовхає вантажі (?) |
| Куля-вантаж | object | колір = протилежний зоні | штовхається; переходячи межу зон, міняє колір |
| Зона інь / ян | zone | колір | дозволяє рух лише кулі протилежного кольору; перефарбовує вантаж |
| Мітка | mark | — | ціль: на ній має стояти вантаж |
| Край дошки | static | — | непрохідний |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next)` і `custom: «клітина next — зона протилежного кольору до активної кулі»` → ТО `move(active_ball, dir)`; інакше `block`.
- КОЛИ `input(switch)` → ТО `custom: «хід переходить до іншої кулі»` — кулі ходять по черзі; чи це окрема кнопка — (?).
- КОЛИ `contact(ball, orb)` → ЯКЩО `free(cell_behind)` → ТО `push` (?).
- КОЛИ `enter(orb, yang_zone)` → ТО `set_state(orb, yin)` (стає чорним); КОЛИ `enter(orb, yin_zone)` → ТО `set_state(orb, yang)` (стає білим).
- КОЛИ `all_on(orb, mark)` → ТО `win`, `next_level`.
- Перемога: на кожній мітці вантаж. · Поразки нема (?). · Рахунку нема.

## Керування і ввід
- Клавіатура або геймпад (повна підтримка контролера в Steam).
- Стрілки — крок активної кулі; перемикання між кулями, undo, рестарт — є в більшості Sokoban, але в джерелах не названі (?).

## Вікна, меню, HUD
- `game-screen` — дошка по центру кольорового тла (колір тла свій у кожного рівня), над нею — назва рівня; HUD майже нема.
- `map-window` / `level-select` — хаб-дошка з номерами рівнів (?).
- `main-menu`, `settings-window` — (?), не бачено.

## Фічі поза полем
- `world-map`-хаб (?), `levels-sequential`; `achievements` і `cloud-save` (Steam).
- `localization`: англійська, іспанська.
- Рівні, ймовірно, зберігаються текстовими файлами (`EditorText4.txt` у коментарі гравця) — вбудованого редактора не заявлено (?).
- Наголос на саундтреку (`background-music`).

## Варіації й родичі
- Родичі: `thinky/two-worlds` і `thinky/toodee-and-topdee` (два світи / дві форми на одному полі), `thinky/mirror-isles` (відображення), Sokoban як база.
- **Осі варіацій:** хто штовхає — один аватар / два з поділом поля за кольором (тут); колір вантажу — фіксований / залежить від зони (тут); ціль — усі вантажі на мітках (тут) / аватар на виході.

## Цікавинки для курсу
- Прохідність клітини залежить від пари «колір кулі × колір зони» — ☘️.
- Вантаж, що міняє колір (а з ним і «власника») на межі зон, — 🌳.
- Дві кулі з поділом поля: координація двох агентів через спільні вантажі — 🥉.
- Розвʼязувач BFS по станах (дві кулі + вантажі з кольорами) — 🥇.

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object` ↔ вантажі; `impassable-cells` ↔ зона «не свого» кольору для кулі; `all-on-targets` ↔ мітки; `cell-transform` ↔ зона перефарбовує вантаж; `party-switch` ↔ дві кулі по черзі; `world-map` ↔ хаб; `sequential-levels`; `save-progress` ↔ Steam Cloud; `background-music`.
- **Нема** → пропозиції карток:
  - `+zone-bound-avatar` «Аватар ходить лише зоною свого типу» · entities/legality · ☘️.
  - `+zone-recolor-on-push` «Вантаж міняє колір за зоною» · entities/interact · 🌳.
  - `+dual-zone-board` «Поле з двох взаємодоповнювальних зон» · entities/state · 🌳.

## Пропозиції до словників
- `+card:zone-bound-avatar`, `+card:zone-recolor-on-push`, `+card:dual-zone-board` — див. «Мапа на каталог».

## Джерела
- ⭐ [Steam: Inner Tao](https://store.steampowered.com/app/1115870/Inner_Tao/) — опис, трейлер, скриншоти рівнів і хабу, дата 12.04.2021, досягнення, Steam Cloud, контролер.
- [Thinky Games](https://thinkygames.com/games/inner-tao) — правила: дві кулі, зони інь/ян, мітки, кулі ходять лише протилежною зоною, вантаж перефарбовується зоною, перемога — усі мітки зайняті (текст знайдено через пошук; сторінка у фетчі — 403).
- [itch.io](https://le-slo.itch.io/inner-tao) — розробники, GameMaker, ввід, мови, коментар про файл рівня.
- [bontegames](https://www.bontegames.com/2021/04/inner-tao-download-paid.html) — відповідь Bart Bonte про чорні й білі предмети та перемикання світів; гравець на 16-му рівні каже, що гра складна.
- [gamebrain](https://gamebrain.co/game/inner-tao) — зведення відгуків.

## Непевне
- (?) Хто може штовхати вантаж (будь-яка куля чи лише та, в чиїй зоні він лежить) і чи можна штовхнути вантаж за межу так, щоб куля лишилась на своєму боці, — не перевірено.
- (?) Як перемикаються кулі, чи є undo/рестарт і їхні клавіші — джерела не кажуть.
- (?) Кількість рівнів і будова хабу — лише зі скриншотів.
- (?) Отвір у дошці («Never full») і роль малих символів інь-ян на скриншотах — не розшифровано.

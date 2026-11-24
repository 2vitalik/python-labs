---
title: X-It (Zonked)
slug: x-it
aka: [Zonked, X-It!, X-It Again]
family: push-slide
also: []
klass: avatar
axes:
  field: square
  time: realtime
  opponent: none
  info: full
  random: none
  goal: state
year: 1994
platforms: [Amiga, MS-DOS, Windows (X-It Again, 2006)]
links:
  - {kind: wiki, url: "https://en.wikipedia.org/wiki/X-It", best: true, note: "правила коротко: блоки з вагою, ями, лід, тягові промені й телепорти, 3 життя, паролі, бонус-етапи, 120 рівнів у 8 кораблях; огляди"}
  - {kind: other, url: "https://www.everygamegoing.com/larticle/X-It-Again-000/30391", note: "огляд фанатського ремейку X-It Again: Bill, телепорти, ключі, вибухівка з таймером, клавіші, бонус-раунди"}
  - {kind: other, url: "https://dazeland.com/en/Amiga/X-It.html", note: "огляд Amiga: телепорти, перемикачі, бомби, слизька підлога, ліміт часу, вид 3/4"}
  - {kind: other, url: "https://retro-replay.com/db/dos/x-it", note: "огляд DOS: блок у ямі — міст, лід, 3 життя"}
  - {kind: other, url: "https://amr.abime.net/review_979", note: "Amiga Magazine Rack: огляд Amiga Power 47 та оцінки інших журналів"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=X-It+Psygnosis+Amiga+gameplay", note: "пошук; геймплей"}
stage: v1
coverage: 50
mechanics: [move-4dir, keyboard-controls, push-object, impassable-cells, fill-hole, inertia-slide, floor-types, teleport, key-and-door, bomb-fuse, button-toggle, reach-exit, time-out, environment-death, player-death, skip-level, level-password, sequential-levels, game-pause, music-toggle, score-records, +bonus-stage, +lives-and-continues, +tractor-beam, +ice-pass-through, +block-types]
proposes: ["+card:tractor-beam", "+card:ice-pass-through", "+card:lives-and-continues", "+card:block-types"]
author: opus
date: 2026-11-23
---

# X-It — заштовхай блоки в ями, щоб прокласти Біллу шлях до виходу, поки не скінчився час

## Суть
Sokoban-подібна головоломка з видом згори (DDI / Psygnosis, 1994): Білла викрали прибульці, і на кожному рівні корабля він має дійти до виходу. Шлях перегороджують ями: блок, заштовхнутий у яму, засипає її й стає мостом, а сам Білл у яму падає й втрачає життя. Блоки мають різну вагу й властивості, лід змушує блок ковзати, тягові промені й телепорти допомагають переставляти блоки; над усім — ліміт часу.

## Поле і час
- Квадратна сітка-арена зі стінами; вид згори в проєкції 3/4 (оглядачі скаржились на дрібні обʼєкти).
- Шари: підлога (звичайна / яма / лід / вихід) + обʼєкти (Білл, блоки, стовпи, предмети).
- Час — real-time: таймер рівня йде, кінець часу коштує життя; рух Білла — клітинами (?).
- 120 рівнів у 8 кораблях (15 на корабель — арифметика, не перевірено), кожен корабель зі своїми перешкодами; між рівнями — бонус-етап.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Білл | player | 3 життя | рух 4 напрямки, штовхає блоки, бере предмети |
| Блок | object | тип: вага й властивості (?) | зсувається на 1, якщо за ним вільно; у ямі засипає її |
| Нерухомий блок | static | — | не штовхається |
| Стовп | static | — | непрохідний |
| Яма | hazard | — | Білл падає → втрата життя; блок падає → засипає |
| Засипана яма | terrain | — | міст, звичайна підлога |
| Лід | terrain | — | блок на льоду не зупиняється, доки не мине лід |
| Тяговий промінь | pickup | — | допомагає рухати блоки (?) |
| Телепорт | terrain | пара (?) | переносить (блок чи Білла — ?) |
| Ключ і двері | gate | — | двері відкриваються ключем (X-It Again; в оригіналі — ?) |
| Вибухівка | object | таймер, ставиться дією | вибухає за таймером, руйнує (?) |
| Перемикач | switch | — | змінює стан чогось на рівні (?) |
| Вихід | static | — | кінець рівня |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(dir)` → ЯКЩО `free(next_cell)` → ТО `move(bill, dir)`.
- КОЛИ `contact(bill, block)` → ЯКЩО `free(cell_behind)` → ТО `push`; інакше `block`.
- КОЛИ `contact(bill, fixed_block|pillar)` → ТО `block`.
- КОЛИ `enter(block, hole)` → ТО `disappear(block)`, `set_cell(hole, floor)` — яма стає мостом.
- КОЛИ `enter(bill, hole)` → ТО `lives(-1)`, `restart`.
- КОЛИ `enter(block, ice)` → ТО `slide(block, dir)` — ковзає, доки не мине лід.
- КОЛИ `contact(bill, tractor_beam)` → ТО `pickup`; застосування — `custom: «зрушити блок променем»` (?).
- КОЛИ `enter(a, teleport)` → ТО `teleport(a, pair)` (?).
- КОЛИ `input(action)` → ЯКЩО `has(bill, explosive)` → ТО `place(bill, explosive)`, `timer(start)`; КОЛИ `counter(fuse, ==, 0)` → ТО `explode(area)` (X-It Again; форма вибуху — ?).
- КОЛИ `contact(bill, door)` → ЯКЩО `has(bill, key)` → ТО `disappear(door)`; інакше `block` (X-It Again).
- КОЛИ `reach(bill, exit)` → ТО `win`, `message(password)`, `next_level`.
- КОЛИ `counter(time_left, ==, 0)` → ТО `lives(-1)`, `restart`.
- КОЛИ `input(skip)` → ТО `lives(-1)`, `next_level`.
- КОЛИ `counter(lives, ==, 0)` → ЯКЩО `custom: «лишились continue (5)»` → ТО `custom: «витратити continue»`; інакше `game_over`.
- КОЛИ `level_end` → ТО `custom: «бонус-етап»` (між рівнями; у ремейку — раунд «cave-flier» наприкінці світу).
- Перемога: Білл на виході. · Поразка: яма, час, пропуск рівня — мінус життя; без життів і continue — кінець гри. · Рахунок: таблиця рекордів (у ремейку — за серію рівнів поспіль).

## Керування і ввід
- Оригінал: джойстик або клавіатура (?); M вимикає музику (огляд Amiga).
- X-It Again: стрілки / WASD — рух; Space — дія (поставити таймер вибухівки); P — пауза; Enter — вибір у меню; Esc — вийти з рівня; Q — вийти з гри; геймпада нема.

## Вікна, меню, HUD
- `main-menu` — гра, пароль (?).
- `level-password` — ввести пароль, отриманий після рівня, щоб грати з нього.
- `game-screen`: арена; HUD — `timer-countdown`, `lives`, `level-number` (?).
- `pause-menu` — пауза (P у ремейку).
- `custom-window` — бонус-етап між рівнями.
- `game-over-continue` — continue після втрати всіх життів (?).
- `leaderboard` — таблиця рекордів.
- Переходи: main-menu → game-screen → (вихід) пароль + бонус-етап → наступний рівень; (життя 0) → continue / кінець гри.

## Фічі поза полем
- `levels-sequential` 120 рівнів у 8 кораблях; паролі як збереження прогресу.
- `skip-level` ціною життя.
- Бонус-етапи між рівнями.
- `leaderboard-local`; X-It Again — `autosave` прогресу.
- `music-toggle`.

## Варіації й родичі
- X-It Again (2006, Jay Parker / Puzzlehouse, Windows, безкоштовно) — ремейк з усіма 120 рівнями й бонус-раундами; огляд описує 6 світів по 15 рівнів, що не сходиться зі 120 (?).
- Родичі: `sokoban`; Anarchy (1987) — Wikipedia порівнює саме з ним; `kwirk` (блок засипає дірку); `adventures-of-lolo`; `pokemon-overworld-puzzles` (лід, валуни в ями).
- Осі варіацій:
  - **що робить блок у ямі**: засипає й зникає (Kwirk, X-It) / стає мостом-підлогою (Chip's Challenge — у воді) / застрягає;
  - **лід**: ковзає гравець (Pokémon) / ковзає лише блок до кінця льоду (X-It);
  - **тиск часу**: нема (Sokoban) / таймер рівня з втратою життя (X-It);
  - **помилка**: undo (сучасні) / життя й continue (X-It).

## Цікавинки для курсу
- Яма засипається блоком, гравець у яму падає — 🌳 (картка `fill-hole` є).
- Лід, на якому блок ковзає до першої клітини без льоду — ☘️ (варіант `inertia-slide` з іншою умовою зупинки).
- Типи блоків з вагою й властивостями як таблиця параметрів — 🌳.
- Життя + continue + пропуск рівня ціною життя — ☘️.
- Пароль рівня як прогресія — ☘️.
- Вибухівка з таймером дії — 🥉 (картка `bomb-fuse`).

## Мапа на каталог
- Є: `move-4dir` + `keyboard-controls`; `push-object`; `impassable-cells` ↔ стовпи, нерухомі блоки; `fill-hole` ↔ блок у ямі; `inertia-slide` + `floor-types` ↔ лід; `teleport`; `key-and-door`; `bomb-fuse`; `button-toggle` ↔ перемикачі (?); `reach-exit`; `time-out`; `environment-death` + `player-death` ↔ падіння в яму; `skip-level`; `level-password`; `sequential-levels`; `game-pause`; `music-toggle`; `score-records`.
- **Нема** → пропозиції карток:
  - `+bonus-stage` (уже пропонована) — бонус-етап між рівнями.
  - `+lives-and-continues` «Життя на рівні + обмежені continue на гру» · game-logic/lose · ☘️ · слоти {lives: 3, continues: 5}.
  - `+tractor-beam` «Предмет-промінь рухає обʼєкт на відстані» · entities/interact · 🌳 — механіка не перевірена.
  - `+ice-pass-through` «Лід: обʼєкт ковзає, доки не мине лід» · entities/move · ☘️ — дитина `inertia-slide`.
  - `+block-types` «Типи блоків з вагою й властивостями» · entities/state · 🌳 · слот {types}.

## Пропозиції до словників
- Нових слів у реченнях не знадобилось: `lives`, `terrain`, `level-password`, `game-over-continue` уже є у словниках (⏳).
- `+card:tractor-beam` · `+card:ice-pass-through` · `+card:lives-and-continues` · `+card:block-types` — див. «Мапа на каталог».

## Джерела
- ⭐ [Wikipedia: X-It](https://en.wikipedia.org/wiki/X-It) — геймплей (блоки з вагою, ями, лід, тягові промені, телепорти, ліміт часу), 120 рівнів у 8 кораблях, паролі, бонус-етапи, 3 життя і 5 continue, Zonked, DDI/Psygnosis, X-It Again.
- [Everygamegoing: огляд X-It Again](https://www.everygamegoing.com/larticle/X-It-Again-000/30391) — Bill і вихід, ями, телепорти, ключі, вибухівка з таймером, клавіші, 120 рівнів, бонус-раунди, автозбереження, таблиця рекордів.
- [Dazeland: X-It (Amiga)](https://dazeland.com/en/Amiga/X-It.html) — телепорти, перемикачі, бомби, слизька підлога, ліміт часу, вид 3/4, M — музика.
- [Retro Replay: X-It (DOS)](https://retro-replay.com/db/dos/x-it) — блок у ямі як міст, лід, 3 життя (огляд неточний: аватар «стрілка або крапка»).
- [Amiga Magazine Rack](https://amr.abime.net/review_979) — оцінки журналів (Amiga Power 80 %, Amiga Format 79 %).
- YouTube: пошук «X-It Psygnosis Amiga gameplay».

## Непевне
- (?) Що саме дає «вага» блока: Wikipedia каже лише «кожен блок має свою вагу й властивості»; які типи блоків є, не знайшов — мануал (PDF на retro-commodore.eu) не відкрився.
- (?) Як працюють тяговий промінь і телепорти — Wikipedia називає їх предметами, що «допомагають рухати блоки»; чи телепорт переносить Білла, не знаю.
- (?) Ключі й вибухівку названо лише в огляді ремейку; перемикачі й бомби — в огляді Amiga, без деталей.
- (?) 5 continue на гру (Wikipedia) чи 5 спроб на екран (Retro Replay) — джерела розходяться.
- (?) 6 світів × 15 (огляд ремейку) проти 8 кораблів і 120 рівнів (Wikipedia).
- (?) Рух Білла клітинами чи плавний — не перевірено; HUD оригіналу не бачив.

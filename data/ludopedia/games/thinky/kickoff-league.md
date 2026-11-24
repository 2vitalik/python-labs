---
title: Kickoff League
slug: kickoff-league
aka: [Kickoff, "Kickoff - Match of the Day"]
family: thinky
also: [chess-abstract]
klass: figure
axes:
  field: square
  time: turn
  opponent: none
  info: full
  random: none
  goal: state
year: 2025
platforms: [web]
links:
  - {kind: official, url: "https://kickoffleague.com/", best: true, note: "щоденний матч, таблиця ліги, минулі чемпіони; правила — How to Play на сторінці гри"}
  - {kind: play, url: "https://kickoffleague.com/play", note: "матч дня; вікно How to Play: MOVE / KICK, не можна MOVE двічі поспіль, 4 типи гравців = 4 шахові фігури"}
  - {kind: other, url: "https://kickoffleague.com/game/js/data.js", note: "відкритий JS гри: ролі, патерни передач, поле 7×10, ворота поза полем"}
  - {kind: other, url: "https://www.producthunt.com/products/kickoff-league", note: "Product Hunt: футбол + шахи, бонус-пазл за ідеальні голи, Pixi.js і C#"}
  - {kind: youtube, url: "https://www.youtube.com/results?search_query=Kickoff+League+daily+soccer+puzzle", note: "пошук; геймплей"}
stage: v1
coverage: 75
mechanics: [piece-move-patterns, legal-move-highlight, reachable-highlight, cell-click, move-counter, undo-unlimited, restart-level, daily-puzzle, share-result, save-progress, profile-stats, sequential-levels, tutorial-window, help-window, end-screen, +ball-pass, +move-then-kick, +first-in-line-target, +perfect-rating, +bonus-stage, +fictional-league-meta]
proposes: ["+effect:pass_ball", "+cond:first_in_line", "+trigger:dead_end", "+ui:kick-counter-vs-par", "+window:match-summary", "+feature:fictional-league", "+card:move-then-kick", "+card:first-in-line-target"]
author: opus
date: 2026-11-23
---

# Kickoff League — щоденний футбольний пазл: доведи мʼяч у ворота, рухаючи й пасуючи гравцями, що ходять як шахові фігури

## Суть
Кожен день — матч вигаданої ліги; кожен гол цього матчу — окремий пазл, який треба «відтворити». На полі 7×10 стоять обидві команди й суддя; мʼяч у одного гравця атакувальної команди. Гравець з мʼячем може **піти** (MOVE) або **віддати пас / вдарити** (KICK) — і те, і те за патерном своєї ролі: нападник як слон, півзахисник як кінь, захисник як тура, воротар як король. Не можна рухатися двічі поспіль; суперники й суддя стоять на місці й перекривають лінії. Мета — забити, а «ідеальний» гол — за мінімальну кількість ударів.

## Поле і час
- Квадратна сітка 7 стовпців × 10 рядів (константи `COLS = 7`, `ROWS = 10` у коді); ворота — окрема клітина поза полем по центру краю (стовпець 3, рядок −1 і рядок 10).
- Кожна команда атакує свої ворота: до списку клітин для передач додано лише ворота суперника.
- Шари: розмітка поля → фішки гравців обох команд і судді → мʼяч → підсвітки (стрілки передач, зелені кола руху).
- Хід = одна дія (MOVE або KICK); часу на рішення нема, таймер — лише опційний (параметр сторінки) для поділу результатом.
- Пазли матчу йдуть по черзі за хвилинами голів; позиції всіх фішок задано для кожного голу окремо.

## Сутності
| Сутність | Роль | Параметри | Поведінка |
|---|---|---|---|
| Нападник (ATK) | piece | слон | рух і пас по діагоналях на будь-яку відстань до першої фішки |
| Півзахисник (MID) | piece | кінь | рух і пас Г-стрибком, перестрибує фішки |
| Захисник (DEF) | piece | тура | рух і пас по горизонталі й вертикалі до першої фішки |
| Воротар (GKP) | piece | король | рух і пас на 1 клітину у 8 напрямках |
| Мʼяч | object | лічильник ударів | завжди в активного гравця; на мʼячі видно число ударів — зелене до оптимуму, червоне понад |
| Гравець суперника | enemy | роль, позиція | нерухомий; перша фішка на лінії — зупиняє і рух, і пас у цей бік |
| Суддя | neutral | — | нерухомий, без патерну; так само перекриває лінії |
| Ворота | static | клітина поза полем | ціль удару; зайти у ворота не можна |

## Правила (КОЛИ → ЯКЩО → ТО)
- КОЛИ `input(click_cell)` → ЯКЩО `state(carrier, can_move)` і `free(cell)` і `custom: «клітина на лінії патерну до першої фішки (кінь — клітина стрибка)»` → ТО `move(carrier, cell)`, `set_state(carrier, moved)`.
- КОЛИ `after(move)` → ТО `custom: «наступна дія того ж гравця — лише KICK»` («You can't MOVE twice in a row»).
- КОЛИ `input(click_teammate)` → ЯКЩО `custom: «партнер — перша фішка на лінії патерну активного гравця»` → ТО `custom: «мʼяч переходить до партнера»`, `counter(kicks, +1)`; новий власник мʼяча знову може рухатися.
- КОЛИ `custom: «першою на лінії стоїть фішка суперника чи суддя»` → ТО `block` — у цей бік ні руху далі неї, ні паса.
- КОЛИ `input(click_net)` → ЯКЩО `custom: «ворота — перша ціль на лінії патерну активного гравця»` → ТО `counter(kicks, +1)`, `win` — гол; автором голу в підсумку матчу стає той, хто бив.
- КОЛИ `no_moves(carrier)` (нема ні ходу, ні паса) → ТО `custom: «глухий кут — підказка й блимання кнопки undo»`.
- КОЛИ `win` → ЯКЩО `counter(kicks, <=, optimal)` → ТО `set_state(goal, perfect)` ⭐; інакше гол просто розвʼязано.
- КОЛИ `custom: «усі голи матчу ідеальні»` → ТО `unlock(bonus_goal)` — «The Forbidden Finish», складніший необовʼязковий пазл.
- КОЛИ `input(undo)` → ТО `undo` (без ліміту); КОЛИ `counter(kicks, >=, 10)` → ТО `custom: «зʼявляється кнопка скидання»`.
- Перемога: мʼяч у воротах · Поразка: нема · Рахунок: кількість ударів (рухи не рахуються) проти оптимуму; голу зберігається найкращий результат.

## Керування і ввід
- Миша або тач: клік на зелене коло — MOVE активного гравця; клік на підсвіченого партнера чи ворота — KICK.
- Стрілки показують усі лінії патерну активного гравця; валідні передачі — окремим шаром, невалідні — приглушено.
- Кнопки undo і скидання; кнопка «How to Play» у меню будь-коли.

## Вікна, меню, HUD
- `main-menu` (головна сторінка) — матч дня з рахунком, загальна статистика (Goals Played / Goals Solved / Perfect Goals), таблиця ліги до й після сьогоднішнього матчу; меню: Today's Match, Standings, Past Champs, How to Play, Discord.
- `help-window` — How to Play: MOVE, KICK, «can't MOVE twice in a row», UNDO, 4 ролі = 4 фігури; `tutorial-window` — навчальний пазл «Tutorial Puzzle».
- `custom-window` перед матчем — «Today's match is between … and …».
- `custom-window` перед голом — «Goal N of M», опис моменту, складність, кількість ударів ідеального голу, кнопка «Solve Goal N».
- `game-screen` — поле 7×10 з фішками; HUD: табло з рахунком матчу, `move-counter` («N OF M KICKS»), картка гравця, `legal-move-highlight`, опційний таймер.
- `end-screen` після голу — удари проти ідеалу, коментарний рядок («… puts … in front …»), «Next Goal» / «Match Summary».
- `custom-window` Match Summary — усі голи з хвилинами, авторами й ударами, кнопка поділитися; бонус «The Forbidden Finish».
- Окремі сторінки: Past Champs, розклад сезону, сторінки 8 команд.
- Переходи: головна → матч → (гол) підсумок голу → наступний гол → … → підсумок матчу → (усі ідеальні) бонус.

## Фічі поза полем
- `daily-puzzle`: новий матч щодня опівночі за центральним часом США; сезон триває рівно місяць, 8 команд, таблиця й чемпіони.
- `share-result`: рядок «Kickoff League 🏆⭐ (дата)» + по рядку на гол з ⚽ за кожен удар і ⭐ за ідеальний; час — якщо все ідеально і швидко.
- `stars-rating`-подібна оцінка: гол розвʼязано / ідеальний; `undo` без ліміту; `autosave` рішення кожного голу в браузері з поверненням до першого нерозвʼязаного.
- `stats` — лічильники голів зіграних, розвʼязаних, ідеальних; `bonus-objectives` — бонус-пазл за повний ідеальний матч.

## Варіації й родичі
- Шахові задачі «мат за N» і шахові головоломки на одну фігуру; у корпусі — `thinky/mad-queens` (шахові ходи як пазл) і сімʼя `chess-abstract`.
- Football-подібні абстрактні ігри з пасами за лінією (Blood Bowl — `tactics/blood-bowl` — тактичний родич з пасами).
- **Осі варіацій:** хто ходить — одна фігура (класичні шахові задачі) / естафета власника мʼяча (тут); чи рахуються рухи — так / лише удари (тут); суперник — нерухомі перешкоди (тут) / відповідає ходом; патерн руху = патерн передачі (тут) / різні.

## Цікавинки для курсу
- Патерни ходів як промені до першої фішки (тура, слон, король, кінь) — 🌳 (`piece-move-patterns` у мінімумі).
- Чергування «рух → лише удар» як прапорець стану `can_move` — ☘️.
- Пас = перехід активної фігури: обхід графа «хто кому може віддати» — 🌳.
- Розвʼязувач на мінімум ударів: 0-1 BFS (рух — вага 0, удар — 1) по станах (власник, позиції переміщених, can_move) — 🥈.
- Генератор щоденних голів з відомим оптимумом і різною складністю — 🥇.
- Рядок поділитися з емодзі й таблиця ліги з очками, різницею й місцями — ☘️ / 🌳.

## Мапа на каталог
- Є: `piece-move-patterns` ↔ 4 ролі-фігури; `legal-move-highlight` + `reachable-highlight` ↔ стрілки й кола; `cell-click` ↔ ввід; `move-counter` ↔ «N OF M KICKS»; `undo-unlimited` + `restart-level`; `daily-puzzle` + `share-result` + `save-progress` + `profile-stats`; `sequential-levels` ↔ голи матчу; `tutorial-window` + `help-window`; `end-screen` ↔ підсумок голу.
- **Нема** → пропозиції карток:
  - `+ball-pass` (вже пропонована) — передача мʼяча партнерові.
  - `+move-then-kick` «Після руху — лише передача» · game-logic/opponent · ☘️.
  - `+first-in-line-target` «Ціль — перша фішка на промені; чужа перекриває» · entities/legality · 🌳.
  - `+perfect-rating` (вже пропонована) — ідеальний гол за мінімумом ударів.
  - `+bonus-stage` (вже пропонована) — «The Forbidden Finish» за всі ідеальні.
  - `+fictional-league-meta` «Вигадана ліга як мета-шар щоденних пазлів» · levels/progression · 🌳 · слоти {teams: 8, season: month}.

## Пропозиції до словників
- `+effect:pass_ball` — мʼяч (активна роль) переходить до іншої фішки.
- `+cond:first_in_line` — ціль — перша фішка на промені патерну.
- `+trigger:dead_end` — у активної фігури нема жодної дії (підказка undo).
- `+ui:kick-counter-vs-par` — лічильник дій із кольором відносно оптимуму (на самому мʼячі).
- `+window:match-summary` — підсумок дня: усі пазли з результатами й кнопкою поділитися.
- `+feature:fictional-league` — щоденні пазли вбудовано в сезон вигаданої ліги з таблицею.
- `+card:move-then-kick`, `+card:first-in-line-target` — див. «Мапу на каталог».

## Джерела
- ⭐ [kickoffleague.com](https://kickoffleague.com/) — головна з матчем дня, статистикою й таблицею; [сторінка гри](https://kickoffleague.com/play) — How to Play дослівно.
- [Код гри: data.js](https://kickoffleague.com/game/js/data.js) і сусідні `passer.js`, `main.js`, `saver.js`, `sharing.js` — патерни, перекриття першою фішкою, заборона руху двічі, ворота, лічильник ударів, статуси «розвʼязано / ідеально», формат поділитися, бонус.
- [Product Hunt](https://www.producthunt.com/products/kickoff-league) — автори (Matt Rix і Owen), «soccer and chess», бонус-пазл, Pixi.js + C#/Razor.
- YouTube: [пошук «Kickoff League daily soccer puzzle»](https://www.youtube.com/results?search_query=Kickoff+League+daily+soccer+puzzle).

## Непевне
- (?) У `data.js` біля воротаря рядок-опис «Passes like a Queen», а тип передачі — `KING`; How to Play каже «King» — описано як король.
- (?) Як саме генеруються голи й оптимум (генератор згадано в коментарі коду) і чи результат гравця впливає на таблицю — схоже, що ні: рахунок матчу заданий наперед.
- (?) Точна дата запуску — лише «2025» (копірайт і Product Hunt); у коді є ще тип передачі `HOP8DIR` (стрибок на 2 у 8 напрямках), який жодна роль не вживає.
